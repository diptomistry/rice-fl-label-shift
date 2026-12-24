"""Leakage check of the old (outputs/splits_v1_leaky) and current (outputs/splits) splits. Read-only on splits.
1. time: % of test images with a same-class train image (any camera) within 5/10/30 s. Sethy has no usable times.
2. visual: test-train pairs with pHash<=6 AND CLIP>=0.95, upright and over 8 rotations/flips, recomputed from features.
-> outputs/leakage_check.json, outputs/samples/postfix_<dataset>.jpg (10 random test images, top; nearest train image
   by CLIP over 8 orientations, below)"""
import json
import numpy as np, pandas as pd, torch
from PIL import Image, ImageDraw, ImageOps
from config import ROOT, OUT, DATASETS
m = pd.read_csv(OUT / "groups_10s.csv", keep_default_na=False); m["t"] = pd.to_datetime(m.t.replace("", None))
PH = torch.from_numpy(np.load(OUT / "cache" / "orient_phash.npy").astype(np.float32)); EM = torch.from_numpy(np.load(OUT / "cache" / "orient_clip.npy"))

def sims(a, b):
    """pHash distance and CLIP cosine, shape (8 orientations, len(a), len(b))"""
    h = torch.stack([PH[a, 0] @ (1 - PH[b, k]).T + (1 - PH[a, 0]) @ PH[b, k].T for k in range(8)])
    return h, torch.stack([EM[a, 0] @ EM[b, k].T for k in range(8)])

res = {}
for tag, folder in [("before", "splits_v1_leaky"), ("after", "splits")]:
    for d in DATASETS:
        sp = pd.read_csv(OUT / folder / f"{d}.csv").set_index("sha256").split
        k = m[m.dataset == d]; s = k.sha256.map(sp); assert s.notna().all()
        ix = {x: k.index[s == x].to_numpy() for x in ("train", "val", "test")}
        r = dict(n_test=len(ix["test"]))
        tr, te = m.loc[ix["train"]], m.loc[ix["test"]]; tr, te = tr[tr.t.notna()], te[te.t.notna()]
        if len(te):
            gap = np.array([(tr.t[tr.mapped_class == q.mapped_class] - q.t).abs().min().total_seconds() for q in te.itertuples()])
            r["time"] = dict(n_test_with_time=len(te), **{f"within_{w}s": int((gap <= w).sum()) for w in (5, 10, 30)})
        for a, b in [("test", "train"), ("val", "train"), ("test", "val")]:
            h, c = sims(ix[a], ix[b]); hit = (h <= 6) & (c >= 0.95)
            r[f"visual_{a}_{b}"] = dict(upright_pairs=int(hit[0].sum()), upright_images=int(hit[0].any(1).sum()),
                                        any_orientation_pairs=int(hit.any(0).sum()), any_orientation_images=int(hit.any(0).any(1).sum()))
            if tag == "after" and (a, b) == ("test", "train"):
                best = c.max(0).values; r["nearest_train_clip_quantiles_50_90_100"] = [round(float(q), 3) for q in np.quantile(best.max(1).values, [.5, .9, 1])]
                G = Image.new("RGB", (10 * 200, 2 * 200 + 20), "white"); dr = ImageDraw.Draw(G)
                for n, i in enumerate(np.random.default_rng(0).choice(len(ix[a]), 10, replace=False)):
                    j = int(best[i].argmax())
                    for y, p in enumerate((ix[a][i], ix[b][j])):
                        with Image.open(ROOT / m.relative_path[p]) as im:
                            im = ImageOps.exif_transpose(im).convert("RGB"); im.thumbnail((198, 198)); G.paste(im, (n * 200, 20 + y * 200))
                    dr.text((n * 200 + 2, 4), f"{m.mapped_class[ix[a][i]]}/{m.mapped_class[ix[b][j]]} cos {best[i, j]:.3f}", fill="black")
                G.save(OUT / "samples" / f"postfix_{d}.jpg", quality=92)
        res.setdefault(d, {})[tag] = r
(OUT / "leakage_check.json").write_text(json.dumps(res, indent=1))
for d, r in res.items():
    for tag in r: print(d, tag, json.dumps(r[tag]))
