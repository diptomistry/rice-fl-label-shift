"""Cross-dataset leakage check on the final 10,899 images (rows of outputs/manifest_final.csv), every pair of images from
two different datasets, any class and same class.

Stage "global": rotation-aware pHash + CLIP (cached by 02b_orient_features.py: 8 orientations, ViT-B-32 laion2b_s34b_b79k,
  pHash = imagehash.phash, 64 bits, image thumbnailed to 512 px). Image i upright against image j in each of the 8
  orientations; per pair: min Hamming, max cosine, and whether one orientation has Hamming <= 6 AND cosine >= 0.95
  (the within-dataset near-duplicate rule). -> outputs/v3/cross_dataset/global_pairs.csv (pairs with cosine >= 0.90 or
  Hamming <= 10) and global_summary.json.
Stage "sift": the same two-stage SIFT matching as 03c_local_features.py (RootSIFT, image b also mirrored).
  Stage 1 (MPS/CPU): 400 strongest keypoints, mutual nearest neighbours passing the 0.8 ratio test; pairs with >= 10 such
  matches go to stage 2. Stage 2 (CPU): 1000 keypoints, ratio test, one-to-one, RANSAC homography (6 px at 600 px long
  side), plus the 03c "agree" score. Every image of every dataset is used (no subsampling).
  -> outputs/v3/cross_dataset/sift_pairs.csv (stage-2 pairs with >= 8 inliers) and sift_summary.json.
Stage "sheet": contact sheet of the 20 cross-dataset pairs with the most inliers (and of the global top 20 by cosine).

Usage: python src/11_cross_dataset.py global | sift | sheet
"""
import json, sys, time
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd

sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from config import ROOT, OUT, DATASETS

D = OUT / "v3" / "cross_dataset"; D.mkdir(parents=True, exist_ok=True)
m = pd.read_csv(OUT / "manifest_final.csv"); N = len(m)
assert (m.sha256.values == np.array((OUT / "cache" / "orient_sha.txt").read_text().split("\n"))).all()
NAMES = list(DATASETS); dsi = m.dataset.map({d: i for i, d in enumerate(NAMES)}).to_numpy(); cls = m.mapped_class.to_numpy()


def stage_global():
    ph = np.load(OUT / "cache" / "orient_phash.npy"); em = np.load(OUT / "cache" / "orient_clip.npy")
    bits = np.packbits(ph, axis=2).view(">u8")[..., 0]                        # N x 8 uint64
    rows, t = [], time.time(); n_pairs = 0; n_nd = 0; n_clip = 0; n_ph = 0; n_nd_same = 0
    for i in range(N):
        js = np.flatnonzero(dsi > dsi[i])                                      # each cross-dataset pair once
        if not len(js): continue
        n_pairs += len(js)
        ham = np.bitwise_count(bits[i, 0] ^ bits[js]).astype(np.int16)        # len(js) x 8
        cos = em[js] @ em[i, 0]                                                # len(js) x 8
        nd = ((ham <= 6) & (cos >= 0.95)).any(1); hmin, cmax = ham.min(1), cos.max(1)
        n_nd += int(nd.sum()); n_clip += int((cmax >= 0.95).sum()); n_ph += int((hmin <= 6).sum()); n_nd_same += int((nd & (cls[js] == cls[i])).sum())
        keep = (cmax >= 0.90) | (hmin <= 10)
        rows += [(i, j, NAMES[dsi[i]], NAMES[dsi[j]], cls[i], cls[j], int(h), round(float(c), 4), bool(x)) for j, h, c, x in zip(js[keep], hmin[keep], cmax[keep], nd[keep])]
        if i % 2000 == 0: print(f"{i}/{N} {time.time()-t:.0f}s", flush=True)
    df = pd.DataFrame(rows, columns=["i", "j", "dataset_i", "dataset_j", "class_i", "class_j", "phash_min_hamming", "clip_max_cos", "near_dup"])
    df.to_csv(D / "global_pairs.csv", index=False)
    s = dict(cross_dataset_pairs=n_pairs, near_dup_pairs=n_nd, near_dup_pairs_same_class=n_nd_same, clip_ge_095_pairs=n_clip,
             clip_ge_095_same_class=int(((df.clip_max_cos >= 0.95) & (df.class_i == df.class_j)).sum()), phash_le_6_pairs=n_ph,
             clip_ge_095_phash_range=[int(df.phash_min_hamming[df.clip_max_cos >= 0.95].min()), int(df.phash_min_hamming[df.clip_max_cos >= 0.95].max())] if n_clip else None,
             clip_ge_095_by_dataset_pair=df[df.clip_max_cos >= 0.95].groupby(["dataset_i", "dataset_j"]).size().rename("n").reset_index().to_dict("records"),
             min_phash_hamming_any_pair=int(df.phash_min_hamming.min()) if len(df) else None, max_clip_cos_any_pair=float(df.clip_max_cos.max()) if len(df) else None)
    (D / "global_summary.json").write_text(json.dumps(s, indent=1)); print(json.dumps(s, indent=1))


# ---------------- SIFT (same settings as 03c_local_features.py) ----------------
STAGE1, K1, K2 = 10, 400, 1000
IMG = {}


def feats(i):
    import cv2
    g = cv2.imread(str(ROOT / m.relative_path[i]), cv2.IMREAD_GRAYSCALE); s = 600 / max(g.shape)
    g = cv2.resize(g, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC); out = []
    IMG[i] = cv2.resize(g, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)
    for im in (g, cv2.flip(g, 1)):
        k, d = cv2.SIFT_create(nfeatures=K2, contrastThreshold=0.02).detectAndCompute(im, None)
        if d is None: out.append((np.zeros((0, 2), np.float32), np.zeros((0, 128), np.uint8))); continue
        o = np.argsort([-p.response for p in k])[:K2]
        out.append((np.float32([k[x].pt for x in o]), d[o].astype(np.uint8)))
    return out


def root(d):
    d = d.astype(np.float32); return np.sqrt(d / np.maximum(d.sum(1, keepdims=True), 1e-9))


def inliers(a, b):
    import cv2
    if len(a[1]) < 8 or len(b[1]) < 8: return 0, None
    best = {}
    for x, y in cv2.BFMatcher(cv2.NORM_L2).knnMatch(root(a[1]), root(b[1]), k=2):
        if x.distance < .8 * y.distance and (x.trainIdx not in best or x.distance < best[x.trainIdx].distance): best[x.trainIdx] = x
    q = list(best.values())
    if len(q) < 8: return 0, None
    H, k = cv2.findHomography(a[0][[x.queryIdx for x in q]], b[0][[x.trainIdx for x in q]], cv2.RANSAC, 6.0, maxIters=2000, confidence=.995)
    return (int(k.sum()), H) if H is not None and .05 < abs(np.linalg.det(H[:2, :2])) < 20 else (0, None)


def agreement(i, j, flip, H):
    import cv2
    a, b = IMG[i], IMG[j]; b = cv2.flip(b, 1) if flip else b; Z = np.diag([.5, .5, 1.0]); Hs = Z @ H @ np.linalg.inv(Z); sz = b.shape[::-1]
    w = cv2.warpPerspective(a, Hs, sz, flags=cv2.INTER_LINEAR).astype(np.float32); ok = cv2.erode(cv2.warpPerspective(np.full_like(a, 255), Hs, sz), np.ones((9, 9), np.uint8)) > 250
    b = b.astype(np.float32); f = lambda x: cv2.blur(x, (15, 15)); ma, mb = f(w), f(b); va, vb = f(w * w) - ma * ma, f(b * b) - mb * mb
    c = (f(w * b) - ma * mb) / np.sqrt(np.maximum(va * vb, 1e-3)); t = ok & (np.maximum(va, vb) > 36)
    area = abs(np.linalg.det(Hs[:2, :2])) * a.size
    return (float((c[t] > .5).mean()) if t.sum() > 400 else 0.0), float(ok.sum() / max(min(area, b.size), 1))


def match(i, j, F):
    n, H, f = max((inliers(F[i][0], F[j][f]) + (f,) for f in (0, 1)), key=lambda z: z[0])
    return (n, f) + (agreement(i, j, f, H) if n >= 8 else (0.0, 0.0))


def stage_sift():
    import cv2, torch
    cv2.setNumThreads(1); dev = "mps" if torch.backends.mps.is_available() else "cpu"
    t0 = time.time()
    with ThreadPoolExecutor(8) as ex: F = dict(zip(range(N), ex.map(feats, range(N))))
    print(f"features {time.time()-t0:.0f}s", flush=True)
    Dk = np.zeros((N, 2, K1, 128), np.float16)
    for i in range(N):
        for f in (0, 1): x = root(F[i][f][1][:K1]); Dk[i, f, :len(x)] = x
    Dk = torch.from_numpy(Dk).to(dev); cand = []; npairs = 0; B = 256; t1 = time.time()
    for a in range(N):
        js = np.flatnonzero(dsi > dsi[a]); npairs += len(js)
        for s in range(0, len(js), B):
            jj = js[s:s + B]; hit = torch.zeros(len(jj), device=dev); jt = torch.from_numpy(jj).to(dev)
            for f in (0, 1):
                sim = (Dk[a, 0] @ Dk[jt, f].flatten(0, 1).T).float().view(K1, len(jj), K1).transpose(0, 1)
                top, arg = sim.topk(2, dim=2); ratio = (2 - 2 * top[..., 0]).clamp(min=0) < .64 * (2 - 2 * top[..., 1]).clamp(min=0)
                mutual = sim.argmax(1).gather(1, arg[..., 0]) == torch.arange(K1, device=dev)
                hit = torch.maximum(hit, (ratio & mutual & (top[..., 0] > 0)).sum(1).float())
            h = hit.cpu().numpy(); cand += [(a, int(b), int(v)) for b, v in zip(jj, h) if v >= STAGE1]
        if a % 500 == 0: print(f"stage 1: anchor {a}/{N}, {npairs} pairs, {len(cand)} candidates, {time.time()-t1:.0f}s", flush=True)
    del Dk
    print(f"stage 1 done: {npairs} pairs, {len(cand)} candidates, {time.time()-t1:.0f}s", flush=True)
    pd.DataFrame(cand, columns=["i", "j", "stage1"]).to_csv(D / "sift_stage1.csv", index=False)
    t2 = time.time()
    with ThreadPoolExecutor(8) as ex: r = list(ex.map(lambda p: match(p[0], p[1], F), cand))
    rows = [(i, j, NAMES[dsi[i]], NAMES[dsi[j]], cls[i], cls[j], v, *q) for (i, j, v), q in zip(cand, r) if q[0] >= 8]
    df = pd.DataFrame(rows, columns=["i", "j", "dataset_i", "dataset_j", "class_i", "class_j", "stage1", "inliers", "mirrored", "agree", "overlap"])
    df.to_csv(D / "sift_pairs.csv", index=False); print(f"stage 2 {time.time()-t2:.0f}s", flush=True)
    same = df.class_i == df.class_j
    s = dict(cross_dataset_pairs=npairs, stage1_candidates=len(cand), stage2_ge8=len(df),
             **{f"ge{t}_{w}": int(((df.inliers >= t) & (same if w == "same_class" else True)).sum()) for t in (20, 30) for w in ("any_class", "same_class")},
             ge20_by_dataset_pair=df[df.inliers >= 20].groupby(["dataset_i", "dataset_j"]).size().rename("n").reset_index().to_dict("records"),
             max_inliers=int(df.inliers.max()) if len(df) else 0)
    (D / "sift_summary.json").write_text(json.dumps(s, indent=1)); print(json.dumps(s, indent=1))


def stage_sheet():
    from PIL import Image, ImageDraw, ImageOps
    def tile(i, side=220):
        with Image.open(ROOT / m.relative_path[i]) as im:
            im = ImageOps.exif_transpose(im).convert("RGB"); im.thumbnail((side, side)); c = Image.new("RGB", (side, side), "white"); c.paste(im, ((side - im.width) // 2, (side - im.height) // 2)); return c
    for name, f, key, lab in (("sift", "sift_pairs.csv", "inliers", lambda r: f"{r.inliers} inliers{' (mirrored)' if r.mirrored else ''}, agree {r.agree:.2f}"),
                              ("global", "global_pairs.csv", "clip_max_cos", lambda r: f"CLIP {r.clip_max_cos:.3f}, pHash {r.phash_min_hamming}"),
                              ("phash", "global_pairs.csv", "phash_min_hamming", lambda r: f"pHash {r.phash_min_hamming}, CLIP {r.clip_max_cos:.3f}")):
        p = D / f
        if not p.exists(): continue
        df = pd.read_csv(p); df = (df[df.phash_min_hamming <= 6].sort_values(key) if name == "phash" else df.sort_values(key, ascending=False)).head(24 if name == "phash" else 20)
        if not len(df): continue
        W, Hh = 2 * 220 + 30, 220 + 44; sheet = Image.new("RGB", (2 * W, Hh * ((len(df) + 1) // 2)), "white"); d = ImageDraw.Draw(sheet)
        for k, r in enumerate(df.itertuples()):
            x, y = (k % 2) * W, (k // 2) * Hh
            sheet.paste(tile(r.i), (x + 5, y + 4)); sheet.paste(tile(r.j), (x + 5 + 225, y + 4))
            d.text((x + 5, y + 226), f"{k+1}. {r.dataset_i}/{r.class_i} vs {r.dataset_j}/{r.class_j}", fill="black"); d.text((x + 5, y + 238), lab(r), fill="black")
        sheet.save(D / f"top20_{name}.jpg", quality=90); print("wrote", D / f"top20_{name}.jpg")


if __name__ == "__main__":
    {"global": stage_global, "sift": stage_sift, "sheet": stage_sheet}[sys.argv[1]]()
