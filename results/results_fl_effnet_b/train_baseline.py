#!/usr/bin/env python
"""Go/no-go centralized baseline: in_dataset, pooled, lodo (leave-one-dataset-out).

Usage (Kaggle):
  python train_baseline.py --data_root /kaggle/input/<name>/processed --out_dir /kaggle/working/out --exp all
Local sanity check (no training):
  python train_baseline.py --data_root ../processed --out_dir /tmp/x --dry_run --no_pretrained --device cpu

data_root must contain splits/<dataset>.csv with columns
  relative_path (relative to data_root), dataset, mapped_class, split, group_id[, background, source_style]
Datasets are discovered from splits/*.csv, so the same script runs on processed/ and processed_noBD5/.

Scoring rules
- Head has 6 outputs (CLASSES). Logits of classes absent from the run's TRAINING data are masked to -inf
  (train, val and test).
- classes_scored = classes present in the test set AND in the training set. Test images whose true class
  is absent from training cannot be predicted (masked) and are excluded from scoring; their number is
  reported as n_test_excluded. macro_F1 = unweighted mean F1 over classes_scored; accuracy on the same images.
- --lodo_test: "all" (default) tests a held-out dataset on ALL its images (its train+val+test splits), which is valid
  because none of them is seen in training or early stopping. "split" uses only its test split. The two settings have
  different run ids (lodo_all__*, lodo__*), so their results never mix. The LODO-vs-in_dataset gap with "all"
  compares different image sets of the same dataset; use "split" for a like-for-like gap.
- 95% CI: percentile bootstrap over test GROUPS (group_id), 1,000 resamples, because images in a group are
  copies or burst shots of one scene. A resample that misses a class averages F1 over the classes it has.
  The CI covers test-sampling error only, not training-seed variance. With few groups in a class
  (see min_groups_per_class) it is unreliable.
- --one_per_group: every training group contributes one random image (--seed, default 0). Val and test stay
  complete. Output goes to <out_dir>/one_per_group/ so it never mixes with the default runs.
- --cv5: in_dataset only, 5-fold StratifiedGroupKFold (group_id, shuffled, --seed) over ALL images of each dataset;
  the split column is ignored. Fold k is the test set, fold k+1 is validation, the other three train (about
  60/20/20), so every image is tested exactly once. Reports mean +/- sd (n-1) of the fold macro-F1 scores, and
  the macro-F1 of the pooled out-of-fold predictions with a group bootstrap CI. The folds share training
  images, so the sd is not a standard error. Output goes to <out_dir>/cv5/.
- Source-shortcut check: for in_dataset runs on a dataset with a source_style column (riceleafbd), test
  macro-F1 is also reported separately on facebook-style and camera-style images, same trained model and
  same scoring, classes_scored = classes present in that subset. Subsets with <2 scored classes are skipped.
- --strict_test {sift20,sift20_time30}: sensitivity analysis for in_dataset and pooled. The normal metrics are unchanged;
  the same predictions are also scored on the test split minus the images flagged in --strict_csv (strict_exclude.csv).
  sift20 drops images with a >=20-inlier SIFT match in train/val. sift20_time30 reports that AND a second row that also
  drops images with a same-class train/val photo <=30 s apart. Needs no retraining: rerun with the flag on a finished
  --out_dir. Output: results_strict.csv and a section in results_baseline.md. LODO is unaffected; not valid with --cv5,
  because the flags belong to the fixed split. If a class has no image left, macro-F1 covers fewer classes ("classes_lost").
- Early stopping on val macro-F1 (scored the same way on the val split), patience 5, max 20 epochs.
"""
import argparse, json, os, random, time
from pathlib import Path
import numpy as np, pandas as pd, torch, torch.nn as nn
from PIL import Image
from sklearn.metrics import f1_score
from sklearn.model_selection import StratifiedGroupKFold
from torch.utils.data import Dataset, DataLoader
import torchvision.transforms as T

CLASSES = ["Healthy", "BLB", "BrownSpot", "Blast", "Tungro", "SheathBlight"]
CIDX = {c: i for i, c in enumerate(CLASSES)}
MEAN, STD = (0.485, 0.456, 0.406), (0.229, 0.224, 0.225)

p = argparse.ArgumentParser()
p.add_argument("--data_root", required=True)
p.add_argument("--out_dir", required=True)
p.add_argument("--exp", default="all", choices=["in_dataset", "pooled", "lodo", "all"])
p.add_argument("--model", default="mobilenetv2_100")
p.add_argument("--epochs", type=int, default=20)
p.add_argument("--patience", type=int, default=5)
p.add_argument("--batch_size", type=int, default=64)
p.add_argument("--lr", type=float, default=3e-4)
p.add_argument("--wd", type=float, default=1e-4)
p.add_argument("--seed", type=int, default=0)
p.add_argument("--workers", type=int, default=4)
p.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
p.add_argument("--no_pretrained", action="store_true", help="random init (only for offline dry runs)")
p.add_argument("--dry_run", action="store_true", help="load 2 batches per split + 1 forward pass, no training")
p.add_argument("--one_per_group", action="store_true", help="train on one random image per group_id (default: all images)")
p.add_argument("--cv5", action="store_true", help="in_dataset with 5-fold group-aware CV; ignores --exp and the split column")
p.add_argument("--lodo_test", default="all", choices=["split", "all"], help="LODO test images: whole held-out dataset or its test split")
p.add_argument("--strict_test", default="none", choices=["none", "sift20", "sift20_time30"], help="also score in_dataset/pooled without flagged test images")
p.add_argument("--strict_csv", default="", help="strict_exclude.csv (default: <data_root>/strict_exclude.csv)")
args = p.parse_args()
if args.strict_test != "none" and args.cv5: p.error("--strict_test flags belong to the fixed split and cannot be used with --cv5")

import timm  # noqa: E402

ROOT = Path(args.data_root); OUT = Path(args.out_dir)
if args.one_per_group: OUT = OUT / "one_per_group"
if args.cv5: OUT = OUT / "cv5"
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "logs").mkdir(exist_ok=True); (OUT / "ckpt").mkdir(exist_ok=True)
(OUT / "preds").mkdir(exist_ok=True)
RES_CSV = OUT / "results_baseline.csv"
STYLE_CSV = OUT / "results_source_style.csv"
STRICT_CSV = OUT / "results_strict.csv"
STYLES = ["facebook", "camera"]
CI_COLS = ["ci95_low", "ci95_high", "n_test_groups", "min_groups_per_class"]


def seed_all(s):
    random.seed(s); np.random.seed(s); torch.manual_seed(s); torch.cuda.manual_seed_all(s)
    torch.backends.cudnn.benchmark = False; torch.backends.cudnn.deterministic = True


def count_bn():
    for name in ["mobilenetv2_100", "efficientnet_b0"]:
        m = timm.create_model(name, pretrained=False)
        n = sum(isinstance(x, nn.BatchNorm2d) for x in m.modules())
        print(f"[bn-count] {name}: nn.BatchNorm2d layers = {n} "
              f"(incl. subclasses; timm BatchNormAct2d subclasses BatchNorm2d)")


SPLITS = {f.stem: pd.read_csv(f) for f in sorted((ROOT / "splits").glob("*.csv"))}
DATASETS = sorted(SPLITS)
print("datasets:", DATASETS)
STRICT = None
if args.strict_test != "none":
    STRICT = pd.read_csv(args.strict_csv or ROOT / "strict_exclude.csv"); STRICT = STRICT[STRICT.dataset.isin(DATASETS)]
    _te = {q for d in DATASETS for q in SPLITS[d].relative_path[SPLITS[d].split == "test"]}
    assert len(STRICT) and set(STRICT.relative_path) <= _te, "strict_exclude.csv does not belong to this split"


class ImgDS(Dataset):
    def __init__(self, df, tf):
        self.p = [str(ROOT / r) for r in df.relative_path]; self.y = [CIDX[c] for c in df.mapped_class]; self.tf = tf
    def __len__(self): return len(self.p)
    def __getitem__(self, i):
        with Image.open(self.p[i]) as im:
            return self.tf(im.convert("RGB")), self.y[i]


TF_TRAIN = T.Compose([T.RandomResizedCrop(224), T.RandomHorizontalFlip(), T.ToTensor(), T.Normalize(MEAN, STD)])
TF_EVAL = T.Compose([T.Resize(256), T.CenterCrop(224), T.ToTensor(), T.Normalize(MEAN, STD)])


def subset(names, split):
    df = pd.concat([SPLITS[n][SPLITS[n].split == split] for n in names], ignore_index=True)
    if split == "train" and args.one_per_group:
        df = df.groupby(["dataset", "group_id"], sort=True).sample(n=1, random_state=args.seed).reset_index(drop=True)
    return df


def loader(df, train):
    g = torch.Generator(); g.manual_seed(args.seed)
    return DataLoader(ImgDS(df, TF_TRAIN if train else TF_EVAL), batch_size=args.batch_size, shuffle=train,
                      num_workers=args.workers, pin_memory=args.device == "cuda", drop_last=False, generator=g,
                      worker_init_fn=lambda w: np.random.seed(args.seed + w))


def make_model():
    return timm.create_model(args.model, pretrained=not args.no_pretrained, num_classes=len(CLASSES))


def mask_vec(train_classes, device):
    m = torch.full((len(CLASSES),), float("-inf"), device=device)
    for c in train_classes: m[CIDX[c]] = 0.0
    return m


@torch.no_grad()
def predict(model, dl, mask):
    model.eval(); ys, ps = [], []
    for x, y in dl:
        x = x.to(args.device, non_blocking=True)
        with torch.autocast("cuda", dtype=torch.float16, enabled=args.device == "cuda"):
            lo = model(x).float() + mask
        ps.append(lo.argmax(1).cpu()); ys.append(y)
    return torch.cat(ys).numpy(), torch.cat(ps).numpy()


def group_ci(y, yp, groups, scored, reps=1000):
    """Percentile 95% CI of macro-F1: resample groups with replacement, sum their confusion matrices."""
    u, g = np.unique(groups, return_inverse=True); k = len(CLASSES)
    cm = np.zeros((len(u), k, k)); np.add.at(cm, (g, y, yp), 1)
    w = np.random.default_rng(args.seed).multinomial(len(u), np.full(len(u), 1 / len(u)), size=reps)
    C = np.tensordot(w, cm, axes=1)                       # reps x true x pred
    sup, pred = C.sum(2)[:, scored], C.sum(1)[:, scored]; tp = np.einsum("rii->ri", C)[:, scored]
    f1 = np.where(sup > 0, 2 * tp / np.maximum(sup + pred, 1), np.nan)
    lo, hi = np.nanpercentile(np.nanmean(f1, axis=1), [2.5, 97.5])
    return dict(ci95_low=float(lo), ci95_high=float(hi), n_test_groups=len(u),
                min_groups_per_class=min(len(np.unique(g[y == c])) for c in scored))


def score(y, yp, train_classes, groups=None):
    present = sorted(set(y.tolist()))
    scored = [c for c in present if CLASSES[c] in train_classes]
    keep = np.isin(y, scored)
    y2, p2 = y[keep], yp[keep]
    f1s = f1_score(y2, p2, labels=scored, average=None, zero_division=0) if len(scored) else []
    ci = group_ci(y2, p2, np.asarray(groups)[keep], scored) if groups is not None and len(scored) else {}
    return dict(ci, macro_F1=float(np.mean(f1s)) if len(scored) else float("nan"),
                accuracy=float((y2 == p2).mean()) if keep.any() else float("nan"),
                per_class_F1={CLASSES[c]: round(float(f), 4) for c, f in zip(scored, f1s)},
                classes_scored=[CLASSES[c] for c in scored], n_test=int(keep.sum()),
                n_test_excluded=int((~keep).sum()))


def style_subsets(te, train_classes):
    """Yield (style, boolean row mask, class counts, skip reason or None) for a test frame with source_style."""
    for st in STYLES:
        m = (te.source_style == st).to_numpy()
        cnt = te.mapped_class[m].value_counts().to_dict()
        n = sum(c in train_classes for c in cnt)
        yield st, m, cnt, None if n >= 2 else f"only {n} scored class(es) in subset, macro-F1 needs >=2"


def report_styles(run_id, ds, te, y, yp, train_classes):
    """Overwrites STYLE_CSV: only one in_dataset run has source_style, and a rerun must not duplicate rows."""
    rows = []
    for st, m, cnt, why in style_subsets(te, train_classes):
        base = dict(run_id=run_id, test_set=ds, source_style=st, n_images=int(m.sum()), class_counts=json.dumps(cnt))
        if why:
            print(f"  [source_style] {ds}/{st}: SKIPPED, {why}; n={int(m.sum())} classes={cnt}")
            rows.append(dict(base, macro_F1=float("nan"), accuracy=float("nan"), per_class_F1="", skipped=why)); continue
        s = score(y[m], yp[m], train_classes, te.group_id.to_numpy()[m])
        print(f"  [source_style] {ds}/{st}: macroF1={s['macro_F1']:.4f} "
              f"[{s['ci95_low']:.4f}, {s['ci95_high']:.4f}] acc={s['accuracy']:.4f} n={s['n_test']} classes={cnt}")
        rows.append(dict(base, macro_F1=s["macro_F1"], **{k: s[k] for k in CI_COLS}, accuracy=s["accuracy"],
                         per_class_F1=json.dumps(s["per_class_F1"]), skipped=""))
    pd.DataFrame(rows).to_csv(STYLE_CSV, index=False)


def done_runs():
    if not RES_CSV.exists(): return set()
    r = pd.read_csv(RES_CSV); return set(r.run_id)


def append(rows):
    df = pd.DataFrame(rows)
    df.to_csv(RES_CSV, mode="a", header=not RES_CSV.exists(), index=False)


def run(run_id, exp, train_sets, test_sets, test_all=False):
    """Train on train_sets (train split; val = their val splits); evaluate best model on each test set's test split."""
    if run_id in done_runs():
        print(f"[skip] {run_id} already in results"); return
    seed_all(args.seed)
    tr, va = subset(train_sets, "train"), subset(train_sets, "val")
    train_classes = sorted(set(tr.mapped_class), key=CIDX.get)
    mask = mask_vec(train_classes, args.device)
    model = make_model().to(args.device)
    opt = torch.optim.AdamW(model.parameters(), lr=args.lr, weight_decay=args.wd)
    scaler = torch.amp.GradScaler("cuda", enabled=args.device == "cuda")
    crit = nn.CrossEntropyLoss()
    dl_tr, dl_va = loader(tr, True), loader(va, False)
    ck_last, ck_best = OUT / "ckpt" / f"{run_id}_last.pt", OUT / "ckpt" / f"{run_id}_best.pt"
    log_path = OUT / "logs" / f"{run_id}.csv"
    start, best, bad = 0, -1.0, 0
    if ck_last.exists():  # resume mid-run
        s = torch.load(ck_last, map_location=args.device, weights_only=False)
        model.load_state_dict(s["model"]); opt.load_state_dict(s["opt"]); scaler.load_state_dict(s["scaler"])
        start, best, bad = s["epoch"] + 1, s["best"], s["bad"]
        torch.set_rng_state(s["rng"].cpu()); print(f"[resume] {run_id} from epoch {start}")
    print(f"[run] {run_id}: train={train_sets} n_train={len(tr)} n_val={len(va)} classes={train_classes}")
    for ep in range(start, args.epochs):
        if bad >= args.patience: break
        model.train(); t0 = time.time(); tl, n = 0.0, 0
        for x, y in dl_tr:
            x, y = x.to(args.device, non_blocking=True), y.to(args.device, non_blocking=True)
            opt.zero_grad(set_to_none=True)
            with torch.autocast("cuda", dtype=torch.float16, enabled=args.device == "cuda"):
                loss = crit(model(x).float() + mask, y)
            scaler.scale(loss).backward(); scaler.step(opt); scaler.update()
            tl += loss.item() * len(y); n += len(y)
        yv, pv = predict(model, dl_va, mask); sv = score(yv, pv, train_classes)
        improved = sv["macro_F1"] > best
        if improved: best, bad = sv["macro_F1"], 0; torch.save(model.state_dict(), ck_best)
        else: bad += 1
        row = dict(epoch=ep, train_loss=tl / max(n, 1), val_macro_F1=sv["macro_F1"], val_acc=sv["accuracy"],
                   best=best, bad=bad, sec=round(time.time() - t0, 1))
        pd.DataFrame([row]).to_csv(log_path, mode="a", header=not log_path.exists(), index=False)
        print(f"  ep{ep:02d} loss={row['train_loss']:.4f} valF1={sv['macro_F1']:.4f} acc={sv['accuracy']:.4f} "
              f"{'*' if improved else ''} ({row['sec']}s)", flush=True)
        torch.save(dict(model=model.state_dict(), opt=opt.state_dict(), scaler=scaler.state_dict(), epoch=ep,
                        best=best, bad=bad, rng=torch.get_rng_state()), ck_last)
    model.load_state_dict(torch.load(ck_best, map_location=args.device))
    rows = []
    for ts in test_sets:
        assert not (test_all and ts in train_sets)
        te = SPLITS[ts] if test_all else SPLITS[ts][SPLITS[ts].split == "test"]
        y, yp = predict(model, loader(te, False), mask)
        s = score(y, yp, train_classes, te.group_id.to_numpy())
        te[["relative_path", "group_id", "mapped_class"]].assign(pred=[CLASSES[i] for i in yp]).to_csv(
            OUT / "preds" / f"{run_id}__{ts}.csv", index=False)
        if exp == "in_dataset" and "source_style" in te.columns:
            report_styles(run_id, ts, te, y, yp, train_classes)
        rows.append(dict(run_id=run_id, exp=exp, train_sets="+".join(train_sets), test_set=ts, test_images="all" if test_all else "test split",
                         macro_F1=s["macro_F1"], **{k: s.get(k, float("nan")) for k in CI_COLS},
                         accuracy=s["accuracy"], per_class_F1=json.dumps(s["per_class_F1"]),
                         n_train=len(tr), n_test=s["n_test"], n_test_excluded=s["n_test_excluded"],
                         classes_scored="|".join(s["classes_scored"]), best_val_macro_F1=best))
        print(f"  [test] {ts}: macroF1={s['macro_F1']:.4f} "
              f"[{s.get('ci95_low', float('nan')):.4f}, {s.get('ci95_high', float('nan')):.4f}] acc={s['accuracy']:.4f} "
              f"n_images={s['n_test']} n_groups={s.get('n_test_groups')} scored={s['classes_scored']}")
    append(rows)
    ck_last.unlink(missing_ok=True)


def strict_levels():
    """(name, set of excluded test paths) for each strict level to report."""
    yield "sift20", set(STRICT.relative_path[STRICT.sift20])
    if args.strict_test == "sift20_time30": yield "sift20_time30", set(STRICT.relative_path[STRICT.sift20 | STRICT.time30])


def strict_report():
    """Rescore the saved predictions of every finished in_dataset/pooled run without the flagged images."""
    if STRICT is None or not RES_CSV.exists(): return
    rows = []
    for x in pd.read_csv(RES_CSV).itertuples():
        if x.exp not in ("in_dataset", "pooled"): continue
        q = pd.read_csv(OUT / "preds" / f"{x.run_id}__{x.test_set}.csv"); sp = SPLITS[x.test_set]
        assert set(q.relative_path) == set(sp.relative_path[sp.split == "test"]), f"{x.run_id}: predictions are from another split"
        cls = x.classes_scored.split("|")
        for name, drop in strict_levels():
            k = q[~q.relative_path.isin(drop)]
            s = score(k.mapped_class.map(CIDX).to_numpy(), k.pred.map(CIDX).to_numpy(), cls, k.group_id.to_numpy())
            rows.append(dict(run_id=x.run_id, exp=x.exp, test_set=x.test_set, strict_test=name, macro_F1_normal=x.macro_F1,
                             macro_F1=s["macro_F1"], **{c: s.get(c, float("nan")) for c in CI_COLS}, accuracy=s["accuracy"],
                             per_class_F1=json.dumps(s["per_class_F1"]), n_images=s["n_test"], n_removed=len(q) - len(k),
                             classes_lost="|".join(c for c in cls if c not in s["classes_scored"])))
    if rows: pd.DataFrame(rows).to_csv(STRICT_CSV, index=False)


def summarize():
    if not RES_CSV.exists(): return
    r = pd.read_csv(RES_CSV)
    L = ["# Baseline results" + (" (one training image per group)" if args.one_per_group else ""), "",
         "95% CI: bootstrap over test groups, 1,000 resamples. It is unreliable where a class has few groups.", "",
         "| exp | train_sets | test_set | tested on | macro_F1 | 95% CI | accuracy | n_test | test groups | fewest groups in a class | excluded | classes_scored |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for x in r.itertuples():
        L.append(f"| {x.exp} | {x.train_sets} | {x.test_set} | {x.test_images} | {x.macro_F1:.4f} | {x.ci95_low:.4f}–{x.ci95_high:.4f} | "
                 f"{x.accuracy:.4f} | {x.n_test} | {x.n_test_groups:.0f} | {x.min_groups_per_class:.0f} | "
                 f"{x.n_test_excluded} | {x.classes_scored.replace('|', ', ')} |")
    ind = r[r.exp == "in_dataset"].set_index("test_set").macro_F1
    L0 = r[(r.exp == "lodo") & (r.test_images == ("all" if args.lodo_test == "all" else "test split"))]
    lodo = L0.set_index("test_set").macro_F1
    L += ["", f"- mean in_dataset macro-F1: {ind.mean():.4f} (n={len(ind)})",
          f"- mean lodo macro-F1: {lodo.mean():.4f} (n={len(lodo)})",
          f"- **mean gap = mean(in_dataset) − mean(lodo) = {ind.mean() - lodo.mean():.4f}**" if len(ind) and len(lodo) else "- gap: incomplete"]
    common = ind.index.intersection(lodo.index)
    if len(common):
        L += ["", "| dataset | in_dataset | lodo | gap |", "|---|---|---|---|"]
        L += [f"| {d} | {ind[d]:.4f} | {lodo[d]:.4f} | {ind[d]-lodo[d]:.4f} |" for d in common]
    if STYLE_CSV.exists():
        L += ["", "## Source-style check (in_dataset, same model, test split by filename style)", "",
              "| dataset | source_style | n | class counts | macro_F1 | 95% CI | accuracy | per_class_F1 | skipped |",
              "|---|---|---|---|---|---|---|---|---|"]
        for x in pd.read_csv(STYLE_CSV, keep_default_na=False).itertuples():
            f = lambda v: f"{float(v):.4f}" if v != "" else "-"
            L.append(f"| {x.test_set} | {x.source_style} | {x.n_images} | {x.class_counts} | {f(x.macro_F1)} | "
                     f"{f(getattr(x, 'ci95_low', ''))}–{f(getattr(x, 'ci95_high', ''))} | "
                     f"{f(x.accuracy)} | {x.per_class_F1 or '-'} | {x.skipped or '-'} |")
    if STRICT is not None and STRICT_CSV.exists():
        L += ["", "## Strict-test sensitivity (same models and predictions, flagged test images removed)", "",
              "| exp | dataset | removed | normal macro_F1 | strict macro_F1 | 95% CI | images left | groups left | fewest groups in a class | classes lost |",
              "|---|---|---|---|---|---|---|---|---|---|"]
        for x in pd.read_csv(STRICT_CSV, keep_default_na=False).itertuples():
            L.append(f"| {x.exp} | {x.test_set} | {x.strict_test}: {x.n_removed} | {x.macro_F1_normal:.4f} | {x.macro_F1:.4f} | "
                     f"{x.ci95_low:.4f}–{x.ci95_high:.4f} | {x.n_images} | {x.n_test_groups} | {x.min_groups_per_class} | {x.classes_lost.replace('|', ', ') or '-'} |")
    (OUT / "results_baseline.md").write_text("\n".join(L) + "\n"); print("\n".join(L))


def cv_folds(d):
    """Fold number 0-4 for every row of dataset d."""
    df = SPLITS[d]; fold = np.full(len(df), -1)
    for k, (_, te) in enumerate(StratifiedGroupKFold(5, shuffle=True, random_state=args.seed).split(df, df.mapped_class, df.group_id)):
        fold[te] = k
    assert (fold >= 0).all() and (pd.Series(fold).groupby(df.group_id.to_numpy()).nunique() == 1).all()
    return fold


def use_fold(d, fold, k):
    SPLITS[d]["split"] = np.where(fold == k, "test", np.where(fold == (k + 1) % 5, "val", "train"))


def run_cv5():
    for d in DATASETS:
        fold = cv_folds(d)
        for k in range(5):
            use_fold(d, fold, k); run(f"cv5__{d}__fold{k}", "in_dataset_cv5", [d], [d])
    summarize_cv5()


def summarize_cv5():
    r = pd.read_csv(RES_CSV)
    L = ["# 5-fold group-aware cross-validation (in_dataset)", "",
         "| dataset | folds | macro_F1 mean ± sd | fold scores | pooled macro_F1 | pooled 95% CI | groups | fewest groups in a class |",
         "|---|---|---|---|---|---|---|---|"]
    for d in DATASETS:
        x = r[r.test_set == d]
        if x.empty: continue
        p = pd.concat([pd.read_csv(OUT / "preds" / f"{i}__{d}.csv") for i in x.run_id])
        s = score(p.mapped_class.map(CIDX).to_numpy(), p.pred.map(CIDX).to_numpy(), set(p.mapped_class), p.group_id.to_numpy())
        L.append(f"| {d} | {len(x)} | {x.macro_F1.mean():.4f} ± {x.macro_F1.std(ddof=1):.4f} | "
                 f"{', '.join(f'{v:.4f}' for v in x.macro_F1)} | {s['macro_F1']:.4f} | {s['ci95_low']:.4f}–{s['ci95_high']:.4f} | "
                 f"{s['n_test_groups']} | {s['min_groups_per_class']} |")
    (OUT / "results_cv5.md").write_text("\n".join(L) + "\n"); print("\n".join(L))


def dry_run():
    print(f"[dry-run] device={args.device} pretrained={not args.no_pretrained} "
          f"one_per_group={args.one_per_group}")
    model = make_model().to(args.device).eval()
    if args.cv5:
        for d in DATASETS:
            fold = cv_folds(d)
            for k in range(5):
                use_fold(d, fold, k); tr, va, te = (subset([d], x) for x in ("train", "val", "test"))
                g = te.groupby("mapped_class").group_id.nunique()
                print(f"  {d}/fold{k}: n={len(tr)}/{len(va)}/{len(te)} test groups={te.group_id.nunique()} per class={g.to_dict()}")
                assert set(te.mapped_class) == set(va.mapped_class) == set(tr.mapped_class), "class missing from a fold"
    for d in DATASETS if not args.cv5 else []:
        te = SPLITS[d] if args.lodo_test == "all" else subset([d], "test"); tr = set(subset([x for x in DATASETS if x != d], "train").mapped_class)
        k = te[te.mapped_class.isin(tr)]
        print(f"  [lodo {args.lodo_test}] held out {d}: n_images={len(k)} n_groups={k.group_id.nunique()} excluded={len(te) - len(k)}")
    for name, drop in strict_levels() if STRICT is not None else []:
        for d in DATASETS:
            te = subset([d], "test"); k = te[~te.relative_path.isin(drop)]; g = k.groupby("mapped_class").group_id.nunique()
            print(f"  [strict {name}] {d}: {len(te)} -> {len(k)} images, {te.group_id.nunique()} -> {k.group_id.nunique()} groups, "
                  f"groups per class={g.to_dict()} classes lost={sorted(set(te.mapped_class) - set(k.mapped_class))}")
    for d in DATASETS:
        for sp in ["train", "val", "test"]:
            df = subset([d], sp)
            dl = loader(df, sp == "train")
            for b, (x, y) in enumerate(dl):
                if b == 0:
                    with torch.no_grad():
                        out = model(x.to(args.device)) + mask_vec(sorted(set(df.mapped_class)), args.device)
                    print(f"  {d}/{sp}: n={len(df)} groups={df.group_id.nunique()} batch={tuple(x.shape)} logits={tuple(out.shape)} "
                          f"finite_cols={int(torch.isfinite(out[0]).sum())} y[:8]={y[:8].tolist()}")
                if b == 1: break
        if "source_style" in SPLITS[d].columns:
            te = SPLITS[d][SPLITS[d].split == "test"]
            for st, m, cnt, why in style_subsets(te, set(SPLITS[d][SPLITS[d].split == "train"].mapped_class)):
                print(f"  [source_style] {d}/test/{st}: n={int(m.sum())} classes={cnt} -> "
                      f"{'SKIP: ' + why if why else 'will be scored'}")
    print("[dry-run] OK — stopping before training.")


if __name__ == "__main__":
    count_bn()
    if args.dry_run:
        dry_run(); raise SystemExit
    if args.cv5:
        run_cv5(); raise SystemExit
    exps = ["in_dataset", "pooled", "lodo"] if args.exp == "all" else [args.exp]
    for e in exps:
        if e == "in_dataset":
            for d in DATASETS: run(f"in_dataset__{d}", e, [d], [d])
        elif e == "pooled":
            run("pooled__all", e, DATASETS, DATASETS)
        elif e == "lodo":
            al = args.lodo_test == "all"
            for d in DATASETS: run(f"lodo_all__{d}" if al else f"lodo__{d}", e, [x for x in DATASETS if x != d], [d], al)
    strict_report(); summarize()
