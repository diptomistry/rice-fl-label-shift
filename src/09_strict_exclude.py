"""v3 test images with a possible leftover link to training or validation. Reads v3 outputs only; changes no split or zip.
One row per test image with at least one flag:
  sift20  a same-class match with >= 20 SIFT inliers in train or val of the same dataset (03c_local_features.py)
  time30  a same-class photo in train or val taken <= 30 s apart, any camera. False where time is unknown: all of Sethy,
          RiceLeafBD files without EXIF.
-> outputs/v3/strict_exclude.csv and an identical copy for Kaggle, kaggle/strict_exclude_v3/strict_exclude.csv"""
import shutil
import numpy as np, pandas as pd
from config import ROOT, OUT, DATASETS
V = OUT / "v3"; m = pd.read_csv(V / "groups_v3.csv", keep_default_na=False); m["t"] = pd.to_datetime(m.t.replace("", None))
m.loc[m.dataset == "sethy", "t"] = pd.NaT
P = pd.concat([pd.read_csv(ROOT / "processed_v3" / "splits" / f"{d}.csv") for d in DATASETS]).set_index("sha256")
m["split"] = m.sha256.map(P.split); m["path"] = m.sha256.map(P.relative_path); assert m.split.notna().all()
L = pd.concat([pd.read_csv(V / n) for n in ("local_matches.csv", "local_matches_sethy_full.csv")])
L = pd.concat([L, L.rename(columns={"i": "j", "j": "i"})]); s = m.split.to_numpy()
L = L[(L.inliers >= 20) & (s[L.i] == "test") & (s[L.j] != "test")]
m["max_inliers"] = L.groupby("i").inliers.max().reindex(m.index).fillna(0).astype(int); m["sift20"] = m.max_inliers >= 20
m["gap"] = np.nan
for _, k in m[m.t.notna()].groupby(["dataset", "mapped_class"]):
    o = k[k.split != "test"].t
    for i, t in k[k.split == "test"].t.items(): m.loc[i, "gap"] = (o - t).abs().min().total_seconds()
m["time30"] = m.gap <= 30
te = m[m.split == "test"]
x = te[te.sift20 | te.time30].rename(columns={"relative_path": "source_path", "path": "relative_path", "max_inliers": "max_sift_inliers_20plus", "gap": "seconds_to_nearest"})
x = x[["relative_path", "dataset", "mapped_class", "group_id", "sift20", "time30", "max_sift_inliers_20plus", "seconds_to_nearest", "sha256"]].sort_values(["dataset", "relative_path"])
x.to_csv(V / "strict_exclude.csv", index=False)
K = ROOT / "kaggle" / "strict_exclude_v3"; K.mkdir(exist_ok=True); shutil.copy(V / "strict_exclude.csv", K / "strict_exclude.csv")
for d in DATASETS:
    q = te[te.dataset == d]
    print(d, f"test {len(q)}/{q.group_id.nunique()}g", f"sift20 {q.sift20.sum()} time30 {q.time30.sum()} (known time {q.t.notna().sum()}) either {(q.sift20 | q.time30).sum()}")
    for n, w in (("sift20", q.sift20), ("sift20_time30", q.sift20 | q.time30)):
        r = q[~w]; print("   ", n, f"left {len(r)}/{r.group_id.nunique()}g", {c: f"{(r.mapped_class == c).sum()}/{r.group_id[r.mapped_class == c].nunique()}g" for c in sorted(set(q.mapped_class))})
    print("    images in a group with a sift20 image:", int(q.group_id.isin(q.group_id[q.sift20]).sum()))
