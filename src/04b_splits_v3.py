"""v3 groups and splits. Never touches outputs/splits, processed/ or their zips.
group_id (v3) = v2 group_id (groups_10s.csv) merged over every local-feature match with >= 30 RANSAC inliers
(same leaf OR same spot, 03c_local_features.py). Split: StratifiedGroupKFold(20), 14/3/3 folds, seed 0, as in 04_splits.py.
Approved exceptions to the 20%-of-a-class limit (2026-12-16): bd5/Blast (the 217-image group is pinned to train; the
other Blast groups are assigned by exhaustive search, see assign_pinned) and hasan_bf/BrownSpot (standard splitter).
-> outputs/v3/groups_v3.csv, outputs/v3/group_report_v3.json, outputs/splits_v3/*.csv + checksums.txt"""
import hashlib, json, sys
from itertools import product
import numpy as np, pandas as pd
from sklearn.model_selection import StratifiedGroupKFold
from config import OUT, DATASETS
V, MIN_INLIERS = OUT / "v3", 30
ALLOWED = {("bd5", "Blast"), ("hasan_bf", "BrownSpot")}
m = pd.read_csv(OUT / "groups_10s.csv", keep_default_na=False).rename(columns={"group_id": "group_id_v2"})
p = np.arange(len(m))
def f(z):
    while p[z] != z: p[z] = p[p[z]]; z = p[z]
    return z
for v in m.groupby("group_id_v2").indices.values():
    for i in v[1:]: p[f(i)] = f(v[0])
e = pd.concat([pd.read_csv(V / n) for n in ("local_matches.csv", "local_matches_sethy_full.csv")]); e = e[e.inliers >= MIN_INLIERS]
for i, j in e[["i", "j"]].to_numpy(): p[f(i)] = f(j)
root = np.array([f(z) for z in range(len(m))]); order = {r: k for k, r in enumerate(pd.unique(root))}
m["group_id"] = [f"H{order[r]:05d}" for r in root]

rep, trip = {}, []
for d in DATASETS:
    k = m[m.dataset == d]; c = {}
    for cl, y in k.groupby("mapped_class"):
        v = y.group_id.value_counts(); c[cl] = dict(images=len(y), groups=len(v), largest=int(v.max()), share=round(v.max() / len(y), 4))
        if v.max() > .2 * len(y) and (d, cl) not in ALLOWED: trip.append(f"{d}/{cl}: {v.max()} of {len(y)} ({v.max()/len(y):.1%})")
    rep[d] = dict(new_links=int((e.dataset == d).sum()), groups_v2=int(k.group_id_v2.nunique()), groups_v3=int(k.group_id.nunique()), classes=c)
(V / "group_report_v3.json").write_text(json.dumps(rep, indent=1)); m.to_csv(V / "groups_v3.csv", index=False); print(json.dumps(rep))
if trip: print("GATE TRIPPED, not splitting:", trip); sys.exit(2)

def assign_pinned(sizes):
    """Largest group -> train. Others: keep >= 3 groups in val and in test, then minimise the summed distance of val and
    test from 15% of the images; ties -> most groups in the smaller of val/test, then val/test image balance."""
    s = sizes.sort_values(ascending=False); big, rest = s.index[0], s.iloc[1:]; n, t = s.sum(), .15 * s.sum(); best = None
    A = np.array(list(product((0, 1, 2), repeat=len(rest))), dtype=np.int8) if len(rest) <= 14 else None
    if A is None:  # 3^17 is 129 million: search in blocks
        head = np.array(list(product((0, 1, 2), repeat=len(rest) - 12)), dtype=np.int8); tail = np.array(list(product((0, 1, 2), repeat=12)), dtype=np.int8)
        blocks = (np.hstack([np.repeat(h[None], len(tail), 0), tail]) for h in head)
    else: blocks = [A]
    w = rest.to_numpy()
    for B in blocks:
        va, te = (B == 1) @ w, (B == 2) @ w; nv, nt = (B == 1).sum(1), (B == 2).sum(1); ok = np.flatnonzero((nv >= 3) & (nt >= 3))
        if not len(ok): continue
        key = np.stack([abs(va - te), -np.minimum(nv, nt), np.round(abs(va - t) + abs(te - t), 6)])[:, ok]; i = np.lexsort(key)[0]
        cand = (key[2][i], key[1][i], key[0][i], tuple(B[ok[i]]))
        if best is None or cand < best: best = cand
    return {big: "train", **{g: ("train", "val", "test")[a] for g, a in zip(rest.index, best[3])}}

m["split"] = ""; FOLD = ["train"] * 14 + ["val"] * 3 + ["test"] * 3
for d in DATASETS:
    s = m[(m.dataset == d) & ~((m.dataset == "bd5") & (m.mapped_class == "Blast"))]
    for k, (_, te) in enumerate(StratifiedGroupKFold(20, shuffle=True, random_state=0).split(s, s.mapped_class, s.group_id)): m.loc[s.index[te], "split"] = FOLD[k]
b = m[(m.dataset == "bd5") & (m.mapped_class == "Blast")]; assert not set(b.group_id) & set(m.drop(b.index).group_id)
m.loc[b.index, "split"] = b.group_id.map(assign_pinned(b.group_id.value_counts().sort_index()))
assert m.split.isin(FOLD).all()
for g in ("group_id", "group_id_v2", "dup_group_id"): assert (m.groupby(g).split.nunique() == 1).all(), g
D = OUT / "splits_v3"; D.mkdir(exist_ok=True); lines = []
for d in DATASETS:
    q = D / f"{d}.csv"; m[m.dataset == d][["relative_path", "dataset", "mapped_class", "split", "group_id", "dup_group_id", "background", "sha256"]].sort_values("relative_path").to_csv(q, index=False)
    lines.append(f"{hashlib.sha256(q.read_bytes()).hexdigest()}  {d}.csv")
(D / "checksums.txt").write_text("\n".join(lines) + "\n")
t = m.groupby(["dataset", "mapped_class", "split"]).agg(i=("sha256", "size"), g=("group_id", "nunique")).unstack(fill_value=0); print(t.to_string())
