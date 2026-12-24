#!/usr/bin/env python
"""Post-hoc analyses from saved predictions (no training, no GPU). Mock-review Phase 2 c to f.

Usage: python src/13_posthoc_metrics.py            (from rice_fl/)
Inputs : results/<fl run folders>/results_fl.csv + fl_preds/ (same list as fl_seed_report.RUNS),
         results/baseline_v3_split/out/{results_baseline.csv,preds/}, processed_v3/splits/*.csv, outputs/v3/strict_exclude.csv (sift20 rows)
Outputs: results/posthoc_v3/
  c) group_balanced_scores.csv, group_balanced.md
     Group-balanced macro-F1: every test image is weighted by 1 / (number of scored test images in its group), so every
     group counts once. Scored classes and predictions are exactly those of the reported scores (checked: the unweighted
     score recomputed here must equal the stored one).
  d) loco_calibration.csv, loco_em_prior.csv, loco_calibration.md
     LOCO, standard labels: ECE (15 equal-width bins on the top probability) and multi-class Brier score (sum over the
     six classes, mean over images) of the softmax over the classes the model was trained on; also after EM prior
     correction. EM-estimated vs true held-out prior: total variation (TV) distance, next to TV(training prior, true).
  e) chance_baselines.csv, chance_baselines.md
     Expected macro-F1 of predictors that ignore the image, per test set and setting, scored like the models
     (classes present in the test set and predictable by the model). Random predictors: mean over 1,000 draws.
  f) group_sizes.csv, per_class_f1.csv, confusion.csv, confusion.md, steps_comm.csv, steps_comm.md
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from sklearn.metrics import f1_score

ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "src"))
import fl_seed_report as FR  # noqa: E402

OUT = ROOT / "results" / "posthoc_v3"; OUT.mkdir(parents=True, exist_ok=True)
C, X, D = FR.C, FR.X, FR.D
NAME = dict(bd5="BD5", dhan_shomadhan="Dhan-Shomadhan", hasan_bf="Hasan B&F", riceleafbd="RiceLeafBD", sethy="Sethy")
MAIN = ["central", "local", "fedbn", "fedavg_frozenbn", "fedavg"]
SPL = {d: pd.read_csv(ROOT / "processed_v3" / "splits" / f"{d}.csv") for d in D}
STRICT = pd.read_csv(ROOT / "outputs" / "v3" / "strict_exclude.csv")
BS = 32


def gb_f1(y, yp, groups, scored, per_class=False):
    """Macro-F1 with weight 1/group size (group size counted among the given images)."""
    _, inv, cnt = np.unique(groups, return_inverse=True, return_counts=True); w = 1.0 / cnt[inv]
    f = f1_score(y, yp, labels=scored, average=None, zero_division=0, sample_weight=w)
    return f if per_class else float(np.mean(f))


def softmax(z):
    z = z - z.max(1, keepdims=True); e = np.exp(z); return e / e.sum(1, keepdims=True)


def ece(p, y, bins=15):
    conf, pred = p.max(1), p.argmax(1); acc = (pred == y).astype(float); e = 0.0
    edges = np.linspace(0, 1, bins + 1)
    for lo, hi in zip(edges[:-1], edges[1:]):
        m = (conf > lo) & (conf <= hi)
        if m.any(): e += m.mean() * abs(acc[m].mean() - conf[m].mean())
    return float(e)


def brier(p, y): return float(((p - np.eye(len(C))[y]) ** 2).sum(1).mean())


def tv(p, q): return 0.5 * float(np.abs(np.asarray(p, float) - np.asarray(q, float)).sum())


def prior(frame): return frame.mapped_class.map(X).value_counts(normalize=True).reindex(range(len(C)), fill_value=0).to_numpy()


def train(names): return pd.concat([SPL[d][SPL[d].split == "train"] for d in names], ignore_index=True)


def msd(x):
    x = [v for v in x if v == v]; return f"{np.mean(x):.3f} ± {np.std(x, ddof=1):.3f}" if len(x) > 1 else (f"{x[0]:.3f}" if x else "")


# ---------------- load FL rows and predictions once ----------------
R = FR.load([str(ROOT / p) for p in FR.RUNS]); R = R[(R.status != "aborted") & (R.test_set != "MEAN")].copy()
PRED = {}
def preds(q):
    k = (q.dir, q.run_id, q.test_set, q.bn)
    if k not in PRED: PRED[k] = pd.read_csv(Path(q.dir) / "fl_preds" / f"{q.run_id}__{q.test_set}__{q.bn}.csv")
    return PRED[k]


# ---------------- c) group-balanced macro-F1 ----------------
rows = []
for q in R.itertuples():
    p = preds(q); scored = sorted(X[c] for c in json.loads(q.per_class_F1)); y = p.mapped_class.map(X).to_numpy(); k = np.isin(y, scored)
    yp = p["pred_" + q.variant].map(X).to_numpy()
    f = f1_score(y[k], yp[k], labels=scored, average="macro", zero_division=0); assert abs(f - float(q.macro_F1)) < 1e-6, q.run_id
    rows.append(dict(source="fl", setting=q.setting, method=q.name, variant=q.variant, test_set=q.test_set, seed=int(q.seed),
                     macro_F1=f, gb_macro_F1=gb_f1(y[k], yp[k], p.group_id.to_numpy()[k], scored), n_images=int(k.sum()), n_groups=int(p.group_id[k].nunique())))
B = pd.read_csv(ROOT / "results" / "baseline_v3_split" / "out" / "results_baseline.csv")
strict_paths = set(STRICT.relative_path[STRICT.sift20.astype(str) == "True"])
ST = pd.read_csv(ROOT / "results" / "baseline_v3_split" / "out" / "results_strict.csv"); ST = ST[ST.strict_test == "sift20"].set_index("run_id")
for q in B.itertuples():
    f = ROOT / "results" / "baseline_v3_split" / "out" / "preds" / f"{q.run_id}__{q.test_set}.csv"
    p = pd.read_csv(f); scored = sorted(X[c] for c in q.classes_scored.split("|")); y = p.mapped_class.map(X).to_numpy(); k = np.isin(y, scored)
    yp = p.pred.map(X).to_numpy(); fm = f1_score(y[k], yp[k], labels=scored, average="macro", zero_division=0); assert abs(fm - q.macro_F1) < 1e-6, q.run_id
    rows.append(dict(source="baseline", setting=q.exp, method="baseline", variant="standard", test_set=q.test_set, seed=0, macro_F1=fm,
                     gb_macro_F1=gb_f1(y[k], yp[k], p.group_id.to_numpy()[k], scored), n_images=int(k.sum()), n_groups=int(p.group_id[k].nunique())))
    if q.exp == "in_dataset":
        ks = k & ~p.relative_path.isin(strict_paths).to_numpy()
        fs = f1_score(y[ks], yp[ks], labels=scored, average="macro", zero_division=0); assert abs(fs - ST.macro_F1[q.run_id]) < 1e-6, q.run_id
        rows.append(dict(source="baseline", setting="in_dataset_strict", method="baseline", variant="standard", test_set=q.test_set, seed=0,
                         macro_F1=fs,
                         gb_macro_F1=gb_f1(y[ks], yp[ks], p.group_id.to_numpy()[ks], scored), n_images=int(ks.sum()), n_groups=int(p.group_id[ks].nunique())))
G = pd.DataFrame(rows); G.to_csv(OUT / "group_balanced_scores.csv", index=False)

L = ["# Group-balanced macro-F1 (mock review 2c)", "", "Each test image weighted by 1 / (size of its group among the scored test images), so each group counts once.",
     "Image-weighted = the score reported in the paper (recomputed here and checked). Mean ± sd over training seeds.", ""]
b = G[G.source == "baseline"]
L += ["## Table 2 analogue: centralised baseline (one seed)", "", "| Test set | In-dataset (image) | In-dataset (group-bal.) | Strict (image) | Strict (group-bal.) | LODO (image) | LODO (group-bal.) |", "|---|---|---|---|---|---|---|"]
for d in D + ["MEAN"]:
    cell = []
    for s in ("in_dataset", "in_dataset_strict", "lodo"):
        x = b[(b.setting == s)] if d == "MEAN" else b[(b.setting == s) & (b.test_set == d)]
        cell += [f"{x.macro_F1.mean():.3f}", f"{x.gb_macro_F1.mean():.3f}"] if len(x) else ["", ""]
    L.append(f"| {NAME.get(d, d)} | " + " | ".join(cell) + " |")
f = G[G.source == "fl"]
def table(setting, variant, methods, title):
    out = [f"## {title}", "", "| Method | " + " | ".join(NAME[d] for d in D) + " | Mean (group-bal.) | Mean (image) |", "|---|" + "---|" * (len(D) + 2)]
    for m in methods:
        x = f[(f.setting == setting) & (f.method == m) & (f.variant == variant)]
        if x.empty: continue
        per = [msd(x[x.test_set == d].sort_values("seed").gb_macro_F1.tolist()) for d in D]
        mg = x.groupby("seed").filter(lambda z: z.test_set.nunique() == len(D)).groupby("seed")
        out.append(f"| {m} | " + " | ".join(per) + f" | {msd(mg.gb_macro_F1.mean().tolist())} | {msd(mg.macro_F1.mean().tolist())} |")
    return out + [""]
L += [""] + table("infed", "standard", MAIN, "Table 3 analogue: in federation, standard labels")
L += table("infed", "oracle", MAIN, "In federation, oracle label set")
L += table("loco", "standard", ["central", "fedbn", "fedavg_frozenbn", "fedavg"], "Table 4 analogue: LOCO, standard labels")
L += table("loco", "oracle", ["central", "fedbn", "fedavg_frozenbn", "fedavg"], "LOCO, oracle label set")
L += table("loco", "em", ["central", "fedbn", "fedavg_frozenbn", "fedavg"], "LOCO, EM prior correction")
L += table("loco", "standard", ["central (AdaBN)", "fedbn (AdaBN)", "fedavg_frozenbn (AdaBN)", "fedavg (AdaBN)"], "LOCO, AdaBN, standard labels")
(OUT / "group_balanced.md").write_text("\n".join(L) + "\n")


# ---------------- d) LOCO calibration and EM prior ----------------
cal, emr = [], []
for q in R[(R.setting == "loco") & (R.variant == "standard")].itertuples():
    p = preds(q); h = q.test_set; tr = train([d for d in D if d != h]); pi = prior(tr); mc = np.flatnonzero(pi > 0)
    z = p[[f"logit_{c}" for c in C]].to_numpy(float); zz = np.full_like(z, -np.inf); zz[:, mc] = z[:, mc]; P = softmax(zz)
    y = p.mapped_class.map(X).to_numpy(); assert (P.argmax(1) == p.pred_standard.map(X).to_numpy()).all(), q.run_id
    em = R[(R.run_id == q.run_id) & (R.test_set == h) & (R.bn == q.bn) & (R.variant == "em")]; qem = np.array(json.loads(em.em_prior.iloc[0]))
    Pe = P.copy(); Pe[:, mc] *= qem[mc] / pi[mc]; Pe /= Pe.sum(1, keepdims=True)
    agree = float((Pe.argmax(1) == p.pred_em.map(X).to_numpy()).mean())
    true = prior(p)
    cal.append(dict(method=q.name, test_set=h, seed=int(q.seed), ece=ece(P, y), brier=brier(P, y), ece_em=ece(Pe, y), brier_em=brier(Pe, y),
                    accuracy=float((P.argmax(1) == y).mean()), mean_conf=float(P.max(1).mean()), em_pred_agreement=agree))
    emr.append(dict(method=q.name, test_set=h, seed=int(q.seed), tv_em_true=tv(qem, true), tv_train_true=tv(pi, true), tv_pred_true=tv(np.bincount(P.argmax(1), minlength=len(C)) / len(y), true),
                    true_prior=json.dumps([round(float(v), 4) for v in true]), em_prior=json.dumps([round(float(v), 4) for v in qem]), train_prior=json.dumps([round(float(v), 4) for v in pi])))
CA, EM = pd.DataFrame(cal), pd.DataFrame(emr); CA.to_csv(OUT / "loco_calibration.csv", index=False); EM.to_csv(OUT / "loco_em_prior.csv", index=False)
L = ["# LOCO calibration and EM prior estimates (mock review 2d)", "", "Standard labels; softmax over the classes of the four training clients. ECE: 15 equal-width bins of the top probability.",
     "Brier: sum over six classes of (p - onehot)^2, mean over images. EM columns: the same after EM prior correction (posteriors rescaled by q/pi).",
     f"em_pred_agreement (EM argmax recomputed here vs stored EM predictions): min {CA.em_pred_agreement.min():.4f}.", "", "Mean ± sd over seeds; Mean = mean over the five held-out datasets per seed.", ""]
for col, title in (("ece", "ECE"), ("brier", "Brier"), ("ece_em", "ECE after EM"), ("brier_em", "Brier after EM"), ("mean_conf", "Mean top probability"), ("accuracy", "Accuracy")):
    L += [f"## {title}", "", "| Method | " + " | ".join(NAME[d] for d in D) + " | Mean |", "|---|" + "---|" * (len(D) + 1)]
    for m in dict.fromkeys(CA.method):
        x = CA[CA.method == m]; L.append(f"| {m} | " + " | ".join(msd(x[x.test_set == d].sort_values('seed')[col].tolist()) for d in D) + f" | {msd(x.groupby('seed')[col].mean().tolist())} |")
    L.append("")
L += ["## EM-estimated vs true held-out prior (TV distance)", "", "| Method | Held out | TV(train prior, true) | TV(EM prior, true) | TV(predicted class share, true) |", "|---|---|---|---|---|"]
for (m, d), x in EM.groupby(["method", "test_set"], sort=False):
    L.append(f"| {m} | {NAME[d]} | {x.tv_train_true.iloc[0]:.3f} | {msd(x.sort_values('seed').tv_em_true.tolist())} | {msd(x.sort_values('seed').tv_pred_true.tolist())} |")
L += ["", "True held-out priors (Healthy, BLB, BrownSpot, Blast, Tungro, SheathBlight):", ""] + [f"- {NAME[d]}: {EM[EM.test_set == d].true_prior.iloc[0]}" for d in D]
(OUT / "loco_calibration.md").write_text("\n".join(L) + "\n")


# ---------------- e) chance baselines ----------------
rng = np.random.default_rng(0); ch = []
def chance(y, model_cls, pi_train, setting, d, draws=1000):
    present = sorted(set(y.tolist())); scored = [c for c in present if c in model_cls]; k = np.isin(y, scored); y = y[k]; n = len(y)
    def mf(yp): return float(f1_score(y, yp, labels=scored, average="macro", zero_division=0))
    def rand(qv): return float(np.mean([mf(rng.choice(len(C), n, p=qv)) for _ in range(draws)]))
    u_model = np.zeros(len(C)); u_model[model_cls] = 1 / len(model_cls); u_test = np.zeros(len(C)); u_test[scored] = 1 / len(scored)
    true = np.bincount(y, minlength=len(C)) / n
    ch.append(dict(setting=setting, test_set=d, n_images=n, n_scored_classes=len(scored), one_over_k=1 / len(scored),
                   uniform_model_classes=rand(u_model), uniform_test_classes=rand(u_test), train_prior_random=rand(pi_train),
                   train_majority=mf(np.full(n, int(np.argmax(pi_train)))), train_majority_class=C[int(np.argmax(pi_train))],
                   test_majority=mf(np.full(n, int(np.argmax(true)))), test_majority_class=C[int(np.argmax(true))]))
for d in D:
    te = SPL[d][SPL[d].split == "test"]; y = te.mapped_class.map(X).to_numpy()
    own = prior(train([d])); chance(y, list(np.flatnonzero(own > 0)), own, "in_dataset / local", d)
    pool = prior(train(D)); chance(y, list(np.flatnonzero(pool > 0)), pool, "in_federation (shared model)", d)
    yl = SPL[d].mapped_class.map(X).to_numpy(); tr = prior(train([x for x in D if x != d])); chance(yl, list(np.flatnonzero(tr > 0)), tr, "loco / lodo (whole dataset)", d)
CH = pd.DataFrame(ch); CH.to_csv(OUT / "chance_baselines.csv", index=False)
L = ["# Chance baselines (mock review 2e)", "", "Expected macro-F1 of predictors that ignore the image, scored like the models: classes present in the test set and predictable by the model.",
     "Random columns: mean over 1,000 random draws (seed 0). Training prior: the training class prior of the model (own client, pooled five, or pooled four).",
     "Train majority: always the most frequent training class. Test majority: always the most frequent test class (uses test labels; reference only).", ""]
for s, x in CH.groupby("setting", sort=False):
    L += [f"## {s}", "", "| Test set | Images | Scored classes | 1/K | Uniform (model classes) | Uniform (test classes) | Training-prior random | Train majority | Test majority |", "|---|---|---|---|---|---|---|---|---|"]
    for r in x.itertuples():
        L.append(f"| {NAME[r.test_set]} | {r.n_images} | {r.n_scored_classes} | {r.one_over_k:.3f} | {r.uniform_model_classes:.3f} | {r.uniform_test_classes:.3f} | {r.train_prior_random:.3f} | {r.train_majority:.3f} ({r.train_majority_class}) | {r.test_majority:.3f} ({r.test_majority_class}) |")
    L += [f"| Mean | | | {x.one_over_k.mean():.3f} | {x.uniform_model_classes.mean():.3f} | {x.uniform_test_classes.mean():.3f} | {x.train_prior_random.mean():.3f} | {x.train_majority.mean():.3f} | {x.test_majority.mean():.3f} |", ""]
(OUT / "chance_baselines.md").write_text("\n".join(L) + "\n")


# ---------------- f) group sizes, per-class F1, confusion, steps and communication ----------------
gs = []
for d in D:
    for part, fr in (("all", SPL[d]), ("test", SPL[d][SPL[d].split == "test"])):
        for c, x in fr.groupby("mapped_class"):
            n = x.group_id.value_counts()
            gs.append(dict(dataset=d, part=part, cls=c, images=len(x), groups=len(n), min=int(n.min()), median=float(n.median()), max=int(n.max()), largest_share=float(n.max() / len(x))))
GS = pd.DataFrame(gs); GS.to_csv(OUT / "group_sizes.csv", index=False)

pc, cm_rows = [], []
for q in R[(R.variant == "standard") & (R.name.isin(MAIN))].itertuples():
    for c, v in json.loads(q.per_class_F1).items(): pc.append(dict(setting=q.setting, method=q.name, test_set=q.test_set, seed=int(q.seed), cls=c, f1=v))
    p = preds(q); y, yp = p.mapped_class.map(X).to_numpy(), p.pred_standard.map(X).to_numpy(); M = np.zeros((len(C), len(C)), int); np.add.at(M, (y, yp), 1)
    for i in range(len(C)):
        if M[i].sum(): cm_rows.append(dict(setting=q.setting, method=q.name, test_set=q.test_set, seed=int(q.seed), true=C[i], **{f"pred_{C[j]}": int(M[i, j]) for j in range(len(C))}))
PC, CM = pd.DataFrame(pc), pd.DataFrame(cm_rows); PC.to_csv(OUT / "per_class_f1.csv", index=False); CM.to_csv(OUT / "confusion.csv", index=False)
L = ["# Per-class F1 and confusion matrices (mock review 2f)", "", "Standard labels. Per-class F1: mean ± sd over seeds. Confusion: rows = true class, counts summed over the three seeds, shown as row percentages.", ""]
for s in ("infed", "loco"):
    for d in D:
        L += [f"## {s}, {NAME[d]}", "", "Per-class F1:", "", "| Method | " + " | ".join(C) + " |", "|---|" + "---|" * len(C)]
        for m in MAIN:
            x = PC[(PC.setting == s) & (PC.method == m) & (PC.test_set == d)]
            if len(x): L.append(f"| {m} | " + " | ".join(msd(x[x.cls == c].sort_values('seed').f1.tolist()) or "n/a" for c in C) + " |")
        L.append("")
        for m in MAIN:
            x = CM[(CM.setting == s) & (CM.method == m) & (CM.test_set == d)]
            if x.empty: continue
            S = x.groupby("true", sort=False)[[f"pred_{c}" for c in C]].sum().reindex([c for c in C if c in set(x.true)])
            L += [f"Confusion, {m} (row %):", "", "| True \\ Pred | " + " | ".join(C) + " | n |", "|---|" + "---|" * (len(C) + 1)]
            for t, r in S.iterrows(): L.append(f"| {t} | " + " | ".join(f"{100 * v / r.sum():.1f}" for v in r) + f" | {int(r.sum())} |")
            L.append("")
(OUT / "confusion.md").write_text("\n".join(L) + "\n")

sc = []
u = R.drop_duplicates("run_id")
for q in u.itertuples():
    clients = [x for x in D if x != q.holdout] if q.setting == "loco" else D
    sizes = [int((SPL[x].split == "train").sum()) for x in clients]
    per_round = int(np.ceil(sum(sizes) / BS)) if q.method == "central" else int(sum(np.ceil(n / BS) for n in sizes))
    sc.append(dict(setting=q.setting, holdout=q.holdout, method=q.name.replace(" (AdaBN)", ""), seed=int(q.seed), clients=len(clients), train_images=sum(sizes),
                   steps_per_round=per_round, steps_total=per_round * int(q.rounds_done), comm_MB_round=float(q.comm_MB_round)))
SC = pd.DataFrame(sc).drop_duplicates(["setting", "holdout", "method"]).drop(columns="seed"); SC.to_csv(OUT / "steps_comm.csv", index=False)
L = ["# Optimizer steps and communication (mock review 2f)", "", f"Batch size {BS}; the last partial batch of each client counts as a step. Federated: sum over clients of ceil(n_k/32) per round;",
     "centralised: ceil(N/32) per epoch. Communication: comm_MB_round from results_fl.csv (upload + download of the shared float tensors, all clients).", "",
     "| Setting | Held out | Method | Clients | Train images | Steps per round | Steps total | MB per round |", "|---|---|---|---|---|---|---|---|"]
for r in SC.sort_values(["setting", "holdout", "method"]).itertuples():
    L.append(f"| {r.setting} | {NAME.get(r.holdout, '') if r.holdout else ''} | {r.method} | {r.clients} | {r.train_images} | {r.steps_per_round} | {r.steps_total} | {r.comm_MB_round:.1f} |")
L += ["", "## Group sizes (images per group), all images", "", "| Dataset | Class | Images | Groups | Min | Median | Max | Largest share |", "|---|---|---|---|---|---|---|---|"]
for r in GS[GS.part == "all"].itertuples(): L.append(f"| {NAME[r.dataset]} | {r.cls} | {r.images} | {r.groups} | {r.min} | {r.median:g} | {r.max} | {r.largest_share:.3f} |")
L += ["", "## Group sizes, test split", "", "| Dataset | Class | Images | Groups | Min | Median | Max |", "|---|---|---|---|---|---|---|"]
for r in GS[GS.part == "test"].itertuples(): L.append(f"| {NAME[r.dataset]} | {r.cls} | {r.images} | {r.groups} | {r.min} | {r.median:g} | {r.max} |")
(OUT / "steps_comm.md").write_text("\n".join(L) + "\n")
print("wrote", *sorted(p.name for p in OUT.iterdir()))


# ---------------- compact summaries for the paper (appendix tables) ----------------
L = ["# Compact summaries for the paper appendix", ""]
# LOCO calibration and prior estimates: mean over held-out datasets, then mean ± sd over seeds
L += ["## LOCO calibration and prior estimates (mean over the five held-out datasets; mean ± sd over seeds)", "",
      "| Method | Accuracy | Mean top prob. | ECE | Brier | ECE after EM | TV(train prior, true) | TV(EM prior, true) |", "|---|---|---|---|---|---|---|---|"]
for m in dict.fromkeys(CA.method):
    x = CA[CA.method == m].groupby("seed").mean(numeric_only=True); e = EM[EM.method == m].groupby("seed").mean(numeric_only=True)
    L.append(f"| {m} | {msd(x.accuracy.tolist())} | {msd(x.mean_conf.tolist())} | {msd(x.ece.tolist())} | {msd(x.brier.tolist())} | {msd(x.ece_em.tolist())} | {e.tv_train_true.mean():.3f} | {msd(e.tv_em_true.tolist())} |")
n_closer = (EM.tv_em_true < EM.tv_train_true); L += ["", f"EM prior closer to the true prior than the training prior: {int(n_closer.sum())} of {len(EM)} (method, dataset, seed) cases.",
     *[f"- {m}: {int(n_closer[EM.method == m].sum())} of {int((EM.method == m).sum())}" for m in dict.fromkeys(EM.method)], ""]
# group sizes per dataset
L += ["## Group sizes per dataset (all images)", "", "| Dataset | Images | Groups | Min | Median | Max | Test groups |", "|---|---|---|---|---|---|---|"]
for d in D:
    n = SPL[d].group_id.value_counts(); nt = SPL[d][SPL[d].split == "test"].group_id.nunique()
    L.append(f"| {NAME[d]} | {len(SPL[d])} | {len(n)} | {int(n.min())} | {float(n.median()):g} | {int(n.max())} | {nt} |")
# LOCO per-class F1, seed means
L += ["", "## LOCO per-class F1 (standard labels, mean over seeds)", "", "| Held out | Class | " + " | ".join(["central", "fedbn", "fedavg_frozenbn", "fedavg"]) + " |", "|---|---|---|---|---|---|"]
for d in D:
    for c in C:
        cells = [PC[(PC.setting == "loco") & (PC.method == m) & (PC.test_set == d) & (PC.cls == c)].f1 for m in ["central", "fedbn", "fedavg_frozenbn", "fedavg"]]
        if all(len(v) for v in cells): L.append(f"| {NAME[d]} | {c} | " + " | ".join(f"{v.mean():.3f}" for v in cells) + " |")
(OUT / "paper_summaries.md").write_text("\n".join(L) + "\n")
print("wrote paper_summaries.md")
