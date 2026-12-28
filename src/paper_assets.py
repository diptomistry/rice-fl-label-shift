#!/usr/bin/env python
"""Paper tables and figures -> results/paper/. Run from rice_fl/: .venv/bin/python src/paper_assets.py

Every number is read from files under outputs/ and results/; nothing is typed in by hand except the capture-type and licence
text of Table 1, which is quoted from outputs/summary_table.md and outputs/dataset_caveats.md. Rerun after new seeds arrive:
the federated and centralised numbers come from fl_seed_report.py (the folders in its RUNS list that exist), and a method with
fewer than 3 seeds is marked. All results are on the v3 split; v2 results are not used.
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, str(Path(__file__).parent))
import fl_seed_report as SR

OUT = Path("results/paper"); OUT.mkdir(parents=True, exist_ok=True)
D = ["bd5", "dhan_shomadhan", "hasan_bf", "riceleafbd", "sethy"]
DN = dict(bd5="BD5", dhan_shomadhan="Dhan-Shomadhan", hasan_bf="Hasan B&F", riceleafbd="RiceLeafBD", sethy="Sethy", MEAN="Mean")
FULL = dict(bd5="RiceLeafDisease-BD5", dhan_shomadhan="Dhan-Shomadhan", hasan_bf="Hasan B&F", riceleafbd="RiceLeafBD", sethy="Sethy")
MN = {"central": "Centralised", "local": "Local only", "fedbn": "FedBN", "fedavg_frozenbn": "FedAvg, frozen BN", "scaffold": "SCAFFOLD",
      "fedprox mu=0.01": "FedProx (μ = 0.01)", "fedavg": "FedAvg", "fedavg+gn": "FedAvg + GN", "fedavg_mixstyle": "FedAvg + MixStyle"}
FULL_SEEDS = 3
INK, INK2, GRID, BLUE, ORANGE = "#191919", "#666666", "#e5e5e5", "#257de0", "#f47230"   # dataviz reference palette, light mode
notes = []


def md_table(df):
    cols = list(df.columns); return "\n".join(["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)] + ["| " + " | ".join(str(v) for v in r) + " |" for r in df.itertuples(index=False)])


def write(name, title, df, foot):
    df.to_csv(OUT / f"{name}.csv", index=False); (OUT / f"{name}.md").write_text(f"# {title}\n\n{md_table(df)}\n\n" + "\n".join(f"- {x}" for x in foot) + "\n")


ci = lambda f, lo, hi: f"{f:.3f} [{lo:.3f}–{hi:.3f}]"

# ---------------- Table 1: datasets ----------------
raw = pd.read_csv("outputs/data_manifest.csv"); lm = json.load(open("outputs/label_map.json"))["datasets"]; ded = json.load(open("outputs/dedup_stats.json"))
sp = pd.concat([pd.read_csv(f"outputs/splits_v3/{d}.csv") for d in D], ignore_index=True)
CAPTURE = dict(  # outputs/dataset_caveats.md section 1, outputs/summary_table.md
    riceleafbd="Field, natural background; BLB and Brown Spot files are Facebook downloads, Healthy files phone photos",
    dhan_shomadhan="Field (whole plants) and detached leaves on white paper",
    bd5="Detached leaves on a plain white or bluish-white background (the description says field conditions)",
    hasan_bf="Mostly field; a minority on plain backgrounds",
    sethy="Mixed field close-ups, leaves on fabric, hand-held; contains augmented copies and at least two web images")
LIC = dict(bd5="CC BY 4.0 (licence file in the archive)")
rows = []
for d in D:
    s = sp[sp.dataset == d]; dropped = sorted(k for k, v in lm[d]["map"].items() if v == "DROP")
    rows.append({"Dataset": FULL[d], "DOI": lm[d]["doi"], "Files in archive": f"{(raw.dataset == d).sum():,}", "Exact copies removed": f"{ded['exact_removed_within'][d]:,}",
                 "Images used": f"{len(s):,}", "Independent groups": f"{s.group_id.nunique():,}",
                 "Classes used (images)": "; ".join(f"{c} {n}" for c, n in s.mapped_class.value_counts().sort_index().items()),
                 "Source classes dropped": ", ".join(dropped) or "–", "Capture": CAPTURE[d], "Licence": LIC.get(d, "CC BY 4.0 per the Mendeley Data API; no licence file in the archive, confirm on the dataset page")})
t1 = pd.DataFrame(rows)
t1.loc[len(t1)] = {"Dataset": "Total", "DOI": "", "Files in archive": f"{len(raw):,}", "Exact copies removed": f"{sum(ded['exact_removed_within'].values()):,}", "Images used": f"{len(sp):,}",
                   "Independent groups": f"{sp.groupby('dataset').group_id.nunique().sum():,}", "Classes used (images)": "6 target classes", "Source classes dropped": "", "Capture": "", "Licence": ""}
write("table1_datasets", "Table 1. Datasets", t1, [
    "Images used: after exact deduplication within a dataset, mapping to the 6 target classes and removal of label-conflict groups (outputs/splits_v3/).",
    "Independent groups: v3 groups (copies, rotated and flipped copies, burst shots and SIFT same-leaf matches, ≥ 30 inliers). Splits and confidence intervals use groups.",
    "BD5: cite version 2 (10.17632/sjkptpgv79.2). Its archive holds 3,150 images; the published description states 2,545 (dataset_caveats.md, section 7).",
    "Hasan B&F: only the 'Original Images' archive was used; the augmented archive was not extracted.",
    "Licences other than BD5 have not been checked against files on disk; confirm on each Mendeley page before submission."])

# ---------------- Table 2: baseline in-dataset vs LODO ----------------
b = pd.read_csv("results/baseline_v3_split/out/results_baseline.csv"); st = pd.read_csv("results/baseline_v3_split/out/results_strict.csv")
rows = []
for d in D:
    i = b[(b.exp == "in_dataset") & (b.test_set == d)].iloc[0]; s = st[(st.test_set == d) & (st.strict_test == "sift20")].iloc[0]; l = b[(b.exp == "lodo") & (b.test_set == d)].iloc[0]
    assert abs(s.macro_F1_normal - i.macro_F1) < 1e-9
    rows.append({"Test dataset": DN[d], "In-dataset macro-F1 [95% CI]": ci(i.macro_F1, i.ci95_low, i.ci95_high), "Test groups": int(i.n_test_groups),
                 "Strict test (sift20) [95% CI]": ci(s.macro_F1, s.ci95_low, s.ci95_high), "Strict test groups (images removed)": f"{int(s.n_test_groups)} ({int(s.n_removed)})",
                 "LODO macro-F1 [95% CI]": ci(l.macro_F1, l.ci95_low, l.ci95_high), "LODO test groups": int(l.n_test_groups), "Gap (in-dataset − LODO)": f"{i.macro_F1 - l.macro_F1:.3f}",
                 "_i": i.macro_F1, "_s": s.macro_F1, "_l": l.macro_F1})
t2 = pd.DataFrame(rows); m = t2[["_i", "_s", "_l"]].mean()
t2.loc[len(t2)] = {"Test dataset": "Mean", "In-dataset macro-F1 [95% CI]": f"{m._i:.3f}", "Test groups": "", "Strict test (sift20) [95% CI]": f"{m._s:.3f}", "Strict test groups (images removed)": "",
                   "LODO macro-F1 [95% CI]": f"{m._l:.3f}", "LODO test groups": "", "Gap (in-dataset − LODO)": f"{m._i - m._l:.3f}"}
write("table2_baseline", "Table 2. Centralised baseline (MobileNetV2, AdamW, early stopping on validation): within a dataset vs leave one dataset out (v3 split)", t2.drop(columns=["_i", "_s", "_l"]), [
    "In-dataset: trained on the dataset's training split, tested on its test split. LODO: trained on the other four datasets, tested on all images of the held-out dataset.",
    "Strict test (sift20): the same in-dataset predictions, scored without test images that have a same-class match of ≥ 20 SIFT inliers in training or validation.",
    "95% CI: 1,000 bootstrap resamples of test groups. One training seed.",
    "This recipe differs from the federated runs (Tables 3 and 4: SGD, 100 epochs, cosine, no early stopping); compare federated methods with the centralised row in those tables, not with this table."])

# ---------------- seed-level scores (federated and centralised) ----------------
runs = [d for d in SR.RUNS + ["results/fl_v3_mixstyle"] if Path(d).is_dir()]; r = SR.load(runs); S, B = SR.collect(r)
seeds = lambda s, n, v, d: {k[4]: S[k] for k in S if k[:4] == (s, n, v, d)}
nseeds = lambda s, n: len(seeds(s, n, "standard", "MEAN"))


def ms(x, digits=3):
    v = list(x.values()); return "–" if not v else f"{np.mean(v):.{digits}f} ± {np.std(v, ddof=1):.{digits}f}" if len(v) > 1 else f"{v[0]:.{digits}f}†"


def label(n, s):
    k = nseeds(s, n); return MN.get(n, n) + ("" if k >= FULL_SEEDS else f" ({k} seed{'s' if k > 1 else ''})")


# ---------------- Table 3: in federation ----------------
order = ["central", "local", "fedbn", "fedavg_frozenbn", "scaffold", "fedprox mu=0.01", "fedavg", "fedavg+gn"]
names = [n for n in order if nseeds("infed", n)]; rows, csv = [], []
for v in ("standard", "oracle"):
    for n in names:
        rows.append({"Labels": v, "Method": label(n, "infed"), "Seeds": nseeds("infed", n), **{DN[d]: ms(seeds("infed", n, v, d)) for d in D + ["MEAN"]}})
        for d in D + ["MEAN"]:
            x = seeds("infed", n, v, d); csv.append(dict(labels=v, method=n, test_set=d, n_seeds=len(x), mean=np.mean(list(x.values())), sd=np.std(list(x.values()), ddof=1) if len(x) > 1 else np.nan, seeds=" ".join(map(str, sorted(x))), scores=" ".join(f"{x[k]:.4f}" for k in sorted(x))))
t3 = pd.DataFrame(rows); write("table3_infed", "Table 3. In federation: macro-F1 on each client's own test split, mean ± sd over training seeds (v3 split)", t3, [
    "standard: the model may predict any class in its training data (union of the clients' classes; own classes for Local only). oracle: predictions restricted to the client's own classes.",
    "Mean: mean over the five clients, computed per seed. ± is the standard deviation over training seeds (n − 1)." + (" † one seed: no ± available." if any("†" in str(c) for c in t3.values.ravel()) else ""),
    "Recipe for every row: MobileNetV2 (ImageNet), SGD lr 0.01, momentum 0.9, cosine over 100 rounds (Centralised: 100 epochs), 1 local epoch, batch 32, gradient clipping at norm 5.0, last round reported.",
    "Centralised: one model on all clients' pooled training images; its loss masks only classes absent from the pool."])
(OUT / "table3_infed_long.csv").write_text(pd.DataFrame(csv).to_csv(index=False))

# ---------------- Table 4: LOCO ----------------
own = ["central", "fedavg", "fedbn", "fedavg_frozenbn"]; rows, csv = [], []
for n in [x for x in own if nseeds("loco", x)]:
    row = {"Method": label(n, "loco"), "Seeds": nseeds("loco", n), **{DN[d]: ms(seeds("loco", n, "standard", d)) for d in D + ["MEAN"]}}
    for col, (a, v) in {"Δ oracle": (n, "oracle"), "Δ AdaBN": (n + " (AdaBN)", "standard"), "Δ EM": (n, "em")}.items():
        x, y = seeds("loco", a, v, "MEAN"), seeds("loco", n, "standard", "MEAN"); k = sorted(set(x) & set(y)); row[col] = ms({s: x[s] - y[s] for s in k}) if k else "–"
        row[col] = row[col] if row[col] == "–" or row[col].startswith("-") else "+" + row[col]
    rows.append(row)
    for d in D + ["MEAN"]:
        for v, a in (("standard", n), ("oracle", n), ("em", n), ("adabn", n + " (AdaBN)")):
            x = seeds("loco", a, "standard" if v == "adabn" else v, d); csv.append(dict(variant=v, method=n, held_out=d, n_seeds=len(x), mean=np.mean(list(x.values())) if x else np.nan, sd=np.std(list(x.values()), ddof=1) if len(x) > 1 else np.nan, scores=" ".join(f"{x[k]:.4f}" for k in sorted(x))))
t4 = pd.DataFrame(rows); write("table4_loco", "Table 4. Leave one client out: macro-F1 on all images of the held-out dataset, mean ± sd over training seeds (v3 split)", t4, [
    "Trained on the other four datasets (Centralised: pooled; others: federated with four clients), tested on every image of the held-out dataset. Standard labels; BN at test time as trained: server statistics (FedAvg, Centralised), the clients' weighted average (FedBN), ImageNet statistics (frozen BN).",
    "Δ columns: change of the mean over held-out datasets, computed per seed (same model), mean ± sd over seeds. Δ oracle: predictions restricted to the held-out dataset's classes. Δ AdaBN: BN statistics re-estimated on the unlabelled held-out images. Δ EM: EM prior correction on the unlabelled held-out images. AdaBN and EM use all test images without labels.",
    ("† one seed: no ± available. " if any("†" in str(c) for c in t4.values.ravel()) else "") + "Chance level of macro-F1: 0.25 (0.20 for Hasan B&F).",
    "Same recipe as Table 3."])
(OUT / "table4_loco_long.csv").write_text(pd.DataFrame(csv).to_csv(index=False))

# ---------------- figures ----------------
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2, "text.color": INK, "axes.spines.top": False, "axes.spines.right": False})


def save(fig, name):
    for ext in ("png", "pdf"): fig.savefig(OUT / f"{name}.{ext}", dpi=300, bbox_inches="tight")
    plt.close(fig)


# Fig 2: in federation vs LOCO per method
meth = [n for n in ["central", "local", "fedbn", "fedavg_frozenbn", "fedavg_mixstyle", "fedavg"] if nseeds("infed", n)]
fig, ax = plt.subplots(figsize=(7.2, 3.4)); off = 0.17
for j, (s, col, lab) in enumerate((("infed", BLUE, "In federation (own test split)"), ("loco", ORANGE, "Held-out dataset (LOCO)"))):
    for i, n in enumerate(meth):
        x = seeds(s, n, "standard", "MEAN")
        if not x: continue
        v = np.array(list(x.values())); xi = i + (off if j else -off); one = len(v) < FULL_SEEDS
        ax.scatter(np.full(len(v), xi) + np.linspace(-0.04, 0.04, len(v)), v, s=14, color=col, alpha=0.45, linewidths=0, zorder=2)
        if len(v) > 1: ax.errorbar(xi, v.mean(), yerr=v.std(ddof=1), color=col, capsize=3, lw=1.5, zorder=3)
        ax.scatter([xi], [v.mean()], s=46, facecolor="white" if one else col, edgecolor=col, linewidths=1.6, zorder=4, label=lab if n == next(m for m in meth if seeds(s, m, "standard", "MEAN")) else None)
ax.axhline(0.24, color=INK2, lw=0.8, ls=(0, (3, 3)), zorder=1); ax.text(len(meth) - 0.5, 0.245, "chance ≈ 0.24", ha="right", va="bottom", color=INK2, fontsize=7.5)
ax.set_xticks(range(len(meth)), [MN[n].replace(", ", ",\n").replace(" + ", " +\n") + ("" if nseeds("infed", n) >= FULL_SEEDS else f"\n({nseeds('infed', n)} seed{'s' if nseeds('infed', n) > 1 else ''})") for n in meth])
ax.set_ylabel("Macro-F1, mean over datasets"); ax.set_ylim(0, 1); ax.yaxis.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True)
ax.legend(frameon=False, loc="upper right", fontsize=8)
ax.text(0, -0.30, "Small dots: one training seed. Large dot and bar: mean ± sd over seeds. Hollow: fewer than 3 seeds. Local only has no LOCO setting.\nThe two settings use different test images (own test split vs every image of the held-out dataset).", transform=ax.transAxes, fontsize=7, color=INK2, va="top")
save(fig, "fig2_infed_vs_loco")

# Fig 3: per-dataset LOCO differences
comp = [("fedavg_frozenbn", "fedavg", "FedAvg, frozen BN − FedAvg", BLUE), ("fedbn", "fedavg", "FedBN − FedAvg", ORANGE)]
fig, ax = plt.subplots(figsize=(6.6, 3.2)); sets = D + ["MEAN"]
for j, (a, bb, lab, col) in enumerate(comp):
    for i, d in enumerate(sets):
        x, y = seeds("loco", a, "standard", d), seeds("loco", bb, "standard", d); k = sorted(set(x) & set(y)); v = np.array([x[s] - y[s] for s in k]); xi = i + (0.17 if j else -0.17)
        ax.scatter(np.full(len(v), xi), v, s=16, color=col, alpha=0.5, linewidths=0, zorder=2)
        if len(v) > 1: ax.errorbar(xi, v.mean(), yerr=v.std(ddof=1), color=col, capsize=3, lw=1.5, zorder=3)
        ax.scatter([xi], [v.mean()], s=40, color=col, marker="D" if d == "MEAN" else "o", zorder=4, label=lab if i == 0 else None)
ax.axhline(0, color=INK2, lw=0.8, zorder=1); ax.axvline(len(D) - 0.5, color=GRID, lw=0.8)
ax.set_xticks(range(len(sets)), [DN[d].replace("Dhan-", "Dhan-\n") for d in sets]); ax.set_ylabel("Difference in macro-F1\non the held-out dataset"); ax.yaxis.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True)
ax.legend(frameon=False, loc="upper left", fontsize=8)
ax.text(0, -0.2, f"Same-seed differences (small dots: one seed each, {len(k)} seeds); large marker and bar: mean ± sd over seeds. Mean: over the five held-out datasets.", transform=ax.transAxes, fontsize=7, color=INK2, va="top")
save(fig, "fig3_loco_differences")
pd.DataFrame([dict(comparison=lab, held_out=d, seed=s, diff=seeds("loco", a, "standard", d)[s] - seeds("loco", bb, "standard", d)[s]) for a, bb, lab, _ in comp for d in sets for s in sorted(set(seeds("loco", a, "standard", d)) & set(seeds("loco", bb, "standard", d)))]).to_csv(OUT / "fig3_loco_differences.csv", index=False)
pd.DataFrame([dict(method=n, setting=s, seed=k, macro_F1=v) for n in meth for s in ("infed", "loco") for k, v in sorted(seeds(s, n, "standard", "MEAN").items())]).to_csv(OUT / "fig2_infed_vs_loco.csv", index=False)

# ---------------- Fig 1: text spec ----------------
lk = json.load(open("outputs/v3/leakage_check_v3.json")); g = json.load(open("outputs/v3/group_report_v3.json")); ex = pd.read_csv("outputs/v3/strict_exclude.csv")
cross = sum(v[k]["pairs"] for d in D for v in [lk[d]["v3"]] for k in v if k.startswith("sift30_")); n_exact = sum(ded["exact_removed_within"].values())
spec = f"""# Fig. 1 (specification): leakage-control pipeline

A left-to-right flow of boxes. Counts in each box come from the files named under it; regenerate them with src/paper_assets.py.

1. **Five public datasets** — {len(raw):,} files ({', '.join(f"{FULL[d]} {(raw.dataset == d).sum():,}" for d in D)}). Source: outputs/data_manifest.csv.
2. **Exact deduplication within each dataset** (sha256) — {n_exact:,} copies removed ({', '.join(f"{DN[d]} {ded['exact_removed_within'][d]:,}" for d in D)}); {len(raw) - n_exact:,} images left. No image is shared between datasets. Source: outputs/dedup_stats.json.
3. **Label harmonisation** — map to 6 classes (Healthy, BLB, Brown Spot, Blast, Tungro, Sheath Blight); drop source classes outside them; drop duplicate groups with conflicting labels — {len(sp):,} images. Source: outputs/label_map.json, outputs/manifest_final.csv.
4. **Grouping (union of links within a dataset)** — side branch with four link types:
   a. near-duplicates: pHash ≤ 6 AND CLIP cosine ≥ 0.95, in any of 8 rotations/flips;
   b. burst shots: same class, same camera, ≤ 10 s apart (EXIF or file-name time);
   c. Sethy series rules (same number in different series; neighbouring numbers with CLIP ≥ 0.95);
   d. same leaf or spot: SIFT local features, also mirrored, ≥ 30 RANSAC inliers (same class).
   Result: {sp.groupby('dataset').group_id.nunique().sum():,} independent groups ({', '.join(f"{DN[d]} {g[d]['groups_v3']:,}" for d in D)}). Source: outputs/v3/group_report_v3.json.
5. **Group-aware split** — 70/15/15, stratified by class, seed 0: {(sp.split == 'train').sum():,} / {(sp.split == 'val').sum():,} / {(sp.split == 'test').sum():,} images. No group crosses splits. Source: outputs/splits_v3/.
6. **Verification** — SIFT pairs ≥ 30 inliers across splits: {cross} (all datasets, test–train, val–train, test–val). Source: outputs/v3/leakage_check_v3.json.
7. **Strict-test sensitivity (scoring only, no retraining)** — {int(ex.sift20.sum())} test images flagged sift20 (same-class match ≥ 20 inliers in train/val) and {int(ex.time30.sum())} flagged time30 (same-class photo ≤ 30 s apart); scored with and without them (Table 2). Source: outputs/v3/strict_exclude.csv.
8. **Evaluation** (two outputs from box 5): within a dataset (test split) and leave one dataset out (all images of the held-out dataset); 95% CIs by bootstrap over test groups.

Mermaid draft:

```mermaid
flowchart LR
  A["5 datasets\\n{len(raw):,} files"] --> B["Exact dedup\\n−{n_exact:,}"] --> C["6-class mapping,\\nconflicts removed\\n{len(sp):,} images"] --> D["Groups\\n{sp.groupby('dataset').group_id.nunique().sum():,}"] --> E["Group-aware split\\n70/15/15"] --> F["Leakage check\\n{cross} SIFT≥30 pairs across splits"] --> G["In-dataset and LODO\\nevaluation, group CIs"]
  L1["pHash+CLIP, 8 orientations"] --> D
  L2["Burst ≤ 10 s"] --> D
  L3["SIFT ≥ 30 inliers"] --> D
  F --> H["Strict test:\\nsift20 / time30 flags"]
```
"""
(OUT / "fig1_pipeline_spec.md").write_text(spec)

# ---------------- index ----------------
miss = [f"{MN.get(n, n)} ({s}): {nseeds(s, n)} seed(s)" for s in ("infed", "loco") for n in order if 0 < nseeds(s, n) < FULL_SEEDS]
(OUT / "README.md").write_text("# Paper assets\n\nMade by `src/paper_assets.py` from `outputs/` and `results/` (v3 split only). Rerun it after new runs arrive; do not edit these files by hand.\n\n"
    + "Federated and centralised folders used:\n" + "".join(f"- `{d}`\n" for d in SR.find(runs))
    + "\nMethods with fewer than 3 seeds (marked † or \"(n seeds)\"):\n" + "".join(f"- {m}\n" for m in miss)
    + "\n| File | Content |\n|---|---|\n| table1_datasets.md / .csv | Datasets |\n| table2_baseline.md / .csv | Baseline in-dataset vs LODO, strict test |\n| table3_infed.md / .csv (+ _long.csv) | In federation, mean ± sd over seeds |\n| table4_loco.md / .csv (+ _long.csv) | LOCO, mean ± sd, oracle / AdaBN / EM changes |\n| fig1_pipeline_spec.md | Leakage-control pipeline (text spec + Mermaid draft) |\n| fig2_infed_vs_loco.png / .pdf / .csv | In federation vs LOCO per method |\n| fig3_loco_differences.png / .pdf / .csv | Per-dataset LOCO differences across seeds |\n")
print("\n".join(sorted(p.name for p in OUT.iterdir())))
