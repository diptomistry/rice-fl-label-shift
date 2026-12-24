"""Leakage check of v2 (outputs/splits) against v3 (outputs/splits_v3). Read-only on splits.
1. time: test/val images with a same-class train image within 5/10/30 s (Sethy has no usable times).
2. visual: pairs with pHash<=6 AND CLIP>=0.95 over 8 rotations/flips, any class, inside a dataset and across datasets.
3. SIFT: local-feature pairs (same dataset and class, 03c_local_features.py) with >=30 inliers; 8-29 reported as residual.
-> outputs/v3/leakage_check_v3.json"""
import json
import numpy as np, pandas as pd, torch
from config import OUT, DATASETS
V = OUT / "v3"; m = pd.read_csv(V / "groups_v3.csv", keep_default_na=False); m["t"] = pd.to_datetime(m.t.replace("", None))
PH = torch.from_numpy(np.load(OUT / "cache" / "orient_phash.npy").astype(np.float32)); EM = torch.from_numpy(np.load(OUT / "cache" / "orient_clip.npy"))
L = pd.concat([pd.read_csv(V / n) for n in ("local_matches.csv", "local_matches_sethy_full.csv")])
PAIRS = [("test", "train"), ("val", "train"), ("test", "val")]

def visual(a, b):
    hit = torch.zeros(len(a), len(b), dtype=torch.bool)
    for k in range(8):
        h = PH[a, 0] @ (1 - PH[b, k]).T + (1 - PH[a, 0]) @ PH[b, k].T
        hit |= (h <= 6) & (EM[a, 0] @ EM[b, k].T >= 0.95)
    return dict(pairs=int(hit.sum()), images=int(hit.any(1).sum()))

res = {}
for tag, folder in (("v2", "splits"), ("v3", "splits_v3")):
    sp = pd.concat([pd.read_csv(OUT / folder / f"{d}.csv") for d in DATASETS]).set_index("sha256").split
    s = m.sha256.map(sp); assert s.notna().all()
    for d in DATASETS:
        k = m[m.dataset == d]; ix = {x: k.index[s[k.index] == x].to_numpy() for x in ("train", "val", "test")}
        r = {"n": {x: len(v) for x, v in ix.items()}}
        for a, b in PAIRS:
            A, B = m.loc[ix[a]], m.loc[ix[b]]; A, B = A[A.t.notna()], B[B.t.notna()]
            if len(A) and d != "sethy":
                gap = np.array([(B.t[B.mapped_class == q.mapped_class] - q.t).abs().min().total_seconds() for q in A.itertuples()])
                r[f"time_{a}_{b}"] = dict(n_with_time=len(A), **{f"within_{w}s": int((gap <= w).sum()) for w in (5, 10, 30)})
            r[f"visual_{a}_{b}"] = visual(ix[a], ix[b])
            q = L[L.dataset == d]; si, sj = s[q.i].to_numpy(), s[q.j].to_numpy(); x = ((si == a) & (sj == b)) | ((si == b) & (sj == a))
            for name, w in (("sift30", q.inliers >= 30), ("sift8_29", q.inliers.between(8, 29))):
                y = q[x & w.to_numpy()]; im = np.where(s[y.i].to_numpy() == a, y.i, y.j); r[f"{name}_{a}_{b}"] = dict(pairs=len(y), images=len(set(im)))
        res.setdefault(d, {})[tag] = r
X = {}
for n, d in enumerate(DATASETS):
    for e in list(DATASETS)[n + 1:]: X[f"{d}~{e}"] = visual(m.index[m.dataset == d].to_numpy(), m.index[m.dataset == e].to_numpy())
res["cross_dataset_visual"] = X
(V / "leakage_check_v3.json").write_text(json.dumps(res, indent=1))
for d, r in res.items():
    for t in r: print(d, t, json.dumps(r[t]))
bad = [(d, k, v) for d in DATASETS for k, v in res[d]["v3"].items() if (k.startswith(("visual", "sift30")) and v["pairs"]) or (k.startswith("time") and v["within_10s"])]
print("V3 CHECK", "FAILED" if bad else "PASSED", bad)
