"""Label-shift decomposition of the v3 LODO results. No training: the Kaggle checkpoints are evaluated once, and the
logits (not saved by train_baseline.py) are stored. -> results/label_shift_v3/{logits/*.csv, label_shift.csv, label_shift.md}"""
import json, sys
import numpy as np, pandas as pd, torch, timm
from pathlib import Path
from sklearn.metrics import f1_score
R = Path(__file__).resolve().parent.parent; B = R / "results/baseline_v3_split/out"; D = R / "processed_v3"; O = R / "results/label_shift_v3"
(O / "logits").mkdir(parents=True, exist_ok=True); dev = "mps" if torch.backends.mps.is_available() else "cpu"
sys.argv = ["x", "--data_root", str(D), "--out_dir", "/tmp/label_shift_unused", "--device", dev, "--workers", "0"]
import train_baseline as TB
from label_shift import predict_variants, boot_f1, ci, VARIANTS
C, K = TB.CLASSES, 6; res = pd.read_csv(B / "results_baseline.csv").set_index("run_id"); rows = []; names = list(TB.SPLITS)
for d in names:
    te = TB.SPLITS[d]; f = O / "logits" / f"lodo_all__{d}.csv"
    if not f.exists():
        m = timm.create_model("mobilenetv2_100", pretrained=False, num_classes=K).to(dev)
        m.load_state_dict(torch.load(B / "ckpt" / f"lodo_all__{d}_best.pt", map_location=dev)); m.eval()
        with torch.no_grad(): z = torch.cat([m(x.to(dev)).float().cpu() for x, _ in TB.loader(te, False)]).numpy()
        te[["relative_path", "group_id", "mapped_class"]].assign(**{f"logit_{c}": z[:, i] for i, c in enumerate(C)}).to_csv(f, index=False)
    q = pd.read_csv(f); assert (q.relative_path.values == te.relative_path.values).all(); z = q[[f"logit_{c}" for c in C]].to_numpy()
    y = q.mapped_class.map(TB.CIDX).to_numpy(); tr = TB.subset([x for x in names if x != d], "train").mapped_class.value_counts().reindex(C, fill_value=0).to_numpy()
    scored = sorted(set(y)); P, info = predict_variants(z, np.flatnonzero(tr), scored, tr); g = q.group_id.to_numpy(); S = boot_f1(y, P, g, scored, K)
    kag = pd.read_csv(B / "preds" / f"lodo_all__{d}__{d}.csv").set_index("relative_path").pred.reindex(q.relative_path).map(TB.CIDX).to_numpy()
    assert (np.abs(np.array(ci(S["standard"])) - [TB.score(y, P["standard"], set(C), g)[c] for c in ("ci95_low", "ci95_high")]) < 1e-12).all()
    r = dict(dataset=d, n_images=len(q), n_groups=q.group_id.nunique(), in_dataset=res.macro_F1[f"in_dataset__{d}"], kaggle_lodo=res.macro_F1[f"lodo_all__{d}"], preds_differ_from_kaggle=int((kag != P["standard"]).sum()))
    for v in VARIANTS:
        r[v] = f1_score(y, P[v], labels=scored, average="macro", zero_division=0); r[f"{v}_low"], r[f"{v}_high"] = ci(S[v]); r[f"{v}_acc"] = (y == P[v]).mean()
        r[f"{v}_per_class"] = json.dumps({C[c]: round(float(s), 3) for c, s in zip(scored, f1_score(y, P[v], labels=scored, average=None, zero_division=0))})
    for v in ("oracle", "em"): r[f"{v}_gain"] = r[v] - r["standard"]; r[f"{v}_gain_low"], r[f"{v}_gain_high"] = ci(S[v] - S["standard"])
    r["gap"] = r["in_dataset"] - r["standard"]
    r["em_iter"], r["em_converged"] = info["em_iter"], info["em_converged"]; t = np.bincount(y, minlength=K) / len(y)
    for n, p in (("train_prior", tr / tr.sum()), ("true_prior", t), ("em_prior", info["em_prior"])): r[n] = json.dumps({c: round(float(x), 3) for c, x in zip(C, p)})
    r["tv_train_true"] = .5 * np.abs(tr / tr.sum() - t).sum(); r["tv_em_true"] = .5 * np.abs(info["em_prior"] - t).sum(); rows.append(r)
T = pd.DataFrame(rows); T.to_csv(O / "label_shift.csv", index=False); F = lambda r, v: f"{r[v]:.4f} [{r[v+'_low']:.4f}, {r[v+'_high']:.4f}]"
L = ["# Label-shift decomposition of LODO (v3 split, all images of the held-out dataset)", "",
     "No retraining. Logits were recomputed from the saved Kaggle checkpoints. 95% CI: paired bootstrap over groups, 1,000 resamples. The EM prior is estimated once on the full held-out set, not per resample.", "",
     "| held out | images / groups | (1) standard | (2) oracle label set | (3) EM prior-corrected | (2)-(1) | (3)-(1) | in_dataset - (1) | share of gap from label set |", "|---|---|---|---|---|---|---|---|---|"]
L += [f"| {r.dataset} | {r.n_images} / {r.n_groups} | {F(r,'standard')} | {F(r,'oracle')} | {F(r,'em')} | {F(r,'oracle_gain')} | {F(r,'em_gain')} | {r.gap:.4f} | {r.oracle_gain/r.gap:.1%} |" for _, r in T.iterrows()]
M = T[["standard", "oracle", "em", "oracle_gain", "em_gain", "gap"]].mean(); L += [f"| **mean** | | {M.standard:.4f} | {M.oracle:.4f} | {M.em:.4f} | {M.oracle_gain:.4f} | {M.em_gain:.4f} | {M.gap:.4f} | {M.oracle_gain/M.gap:.1%} |", "",
     "## Priors", "", "TV = total-variation distance to the true held-out prior. Lower is closer.", "", "| held out | TV training prior | TV EM estimate | true | EM estimate | EM iterations |", "|---|---|---|---|---|---|"]
L += [f"| {r.dataset} | {r.tv_train_true:.3f} | {r.tv_em_true:.3f} | {r.true_prior} | {r.em_prior} | {r.em_iter}{'' if r.em_converged else ' (not converged)'} |" for r in T.itertuples()]
L += ["", "## Per-class F1", "", "| held out | standard | oracle | EM |", "|---|---|---|---|"] + [f"| {r.dataset} | {r.standard_per_class} | {r.oracle_per_class} | {r.em_per_class} |" for r in T.itertuples()]
(O / "label_shift.md").write_text("\n".join(L) + "\n"); print("\n".join(L)); print(T[["dataset", "kaggle_lodo", "standard", "preds_differ_from_kaggle", "oracle_acc", "standard_acc", "em_acc"]].to_string())
