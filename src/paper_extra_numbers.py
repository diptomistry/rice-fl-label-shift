#!/usr/bin/env python
"""Extra numbers quoted in the paper that are not in results/paper/ tables. Reads saved Kaggle outputs only.

Writes results/paper/extra_clip_stats.csv   share of training steps whose gradient was clipped, per setting and method
       results/paper/extra_central_bd5.csv  centralised LOCO on BD5 (global BN): recall per class and seed
       results/paper/extra_run_status.csv   number of runs per setting and status

Usage: python src/paper_extra_numbers.py
"""
import glob
from pathlib import Path
import pandas as pd

R = Path(__file__).resolve().parents[1] / "results"
FOLDERS = ["fl_v3_infed", "fl_v3_loco", "fl_out_central", "fl_v3_central_seeds", "fl_out_rice-seeds-infed",
           "fl_out_loco_s1", "fl_out_seeds_loco_s2"]


def files(pattern):
    out = []
    for d in FOLDERS:
        out += [f for f in glob.glob(str(R / d / "**" / pattern), recursive=True) if "dry_run" not in f]
    return sorted(set(out))


rows = []
for f in files("rounds/*.csv"):
    d = pd.read_csv(f); run = Path(f).stem
    if len(d) < 100:
        continue
    parts = run.split("__"); method = parts[1] + ("+gn" if parts[2] == "gn" else "")
    cc = [c for c in d.columns if c.startswith("clipped_pct_")]; sk = [c for c in d.columns if c.startswith("skipped_pct_")]
    rows.append(dict(setting="loco" if parts[0].startswith("loco") else "infed", method=method, run=run,
                     clipped_pct_all_rounds=d[cc].values.mean(), clipped_pct_rounds_1_10=d[cc].values[:10].mean(),
                     clipped_pct_rounds_91_100=d[cc].values[-10:].mean(), skipped_pct_all_rounds=d[sk].values.mean()))
r = pd.DataFrame(rows)
s = r.groupby(["setting", "method"]).agg(runs=("run", "size"), clipped_pct_all_rounds=("clipped_pct_all_rounds", "mean"),
                                          clipped_pct_rounds_1_10=("clipped_pct_rounds_1_10", "mean"),
                                          clipped_pct_rounds_91_100=("clipped_pct_rounds_91_100", "mean"),
                                          skipped_pct_all_rounds=("skipped_pct_all_rounds", "mean")).round(1).reset_index()
s.to_csv(R / "paper" / "extra_clip_stats.csv", index=False)
print(s.to_string(index=False))

rows = []
for f in files("fl_preds/loco-bd5__central__*__bd5__global.csv"):
    seed = int(Path(f).stem.split("__")[-3].lstrip("s")); p = pd.read_csv(f)
    for c, g in p.groupby("mapped_class"):
        rows.append(dict(seed=seed, true_class=c, n=len(g), recall=(g.pred_standard == c).mean(),
                         share_predicted_blast=(g.pred_standard == "Blast").mean()))
b = pd.DataFrame(rows).sort_values(["true_class", "seed"]).round(3)
b.to_csv(R / "paper" / "extra_central_bd5.csv", index=False)
print(b.to_string(index=False))

st = []
for f in files("results_fl.csv"):
    d = pd.read_csv(f); st.append(d.groupby("run_id").agg(status=("status", "first"), setting=("setting", "first"), method=("method", "first")))
st = pd.concat(st); st = st[~st.index.duplicated()]
c = st.groupby(["setting", "status"]).size().rename("runs").reset_index()
c.to_csv(R / "paper" / "extra_run_status.csv", index=False)
print(c.to_string(index=False), "\ntotal runs:", len(st))
