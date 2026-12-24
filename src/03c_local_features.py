"""v3 step 1: local-feature matching of all same-dataset, same-class image pairs that are not yet in one group.
SIFT is rotation/scale invariant; image b is also tried mirrored. Stage 1 (GPU): the 400 strongest RootSIFT keypoints,
mutual nearest neighbours passing the 0.8 ratio test, keep pairs with >= STAGE1 matches. Stage 2 (CPU): 1000 keypoints,
0.8 ratio test, one-to-one, RANSAC homography (6 px at 600 px long side). Writes every stage-2 pair with >= 8 inliers.
Agreement: inliers alone also fire on two different leaves held over the same patch of ground. So a is warped onto b and
agree = share of textured overlap pixels whose local correlation (15 px window at 300 px long side) exceeds 0.5.
Same leaf: the whole overlap agrees. Same ground, other leaf: only part of it does.
Sethy: up to 3 images per photo (its copies are already grouped); all images elsewhere.
With argument "sethy_full": sethy only, every image, skipping pairs already linked by local_matches.csv (>= 30 inliers)
-> outputs/v3/local_matches_sethy_full.csv. Default -> outputs/v3/local_matches.csv (i, j = row numbers in manifest_final.csv)"""
import sys, time
from concurrent.futures import ThreadPoolExecutor
import cv2, numpy as np, pandas as pd, torch
from config import ROOT, OUT, DATASETS
STAGE1, K1, K2, REPS = 10, 400, 1000, 3
cv2.setNumThreads(1); dev = "mps" if torch.backends.mps.is_available() else "cpu"
V = OUT / "v3"; V.mkdir(exist_ok=True)
m = pd.read_csv(OUT / "groups_10s.csv", keep_default_na=False); gid = pd.factorize(m.group_id)[0]
def components(edges, n):
    p = np.arange(n)
    def f(z):
        while p[z] != z: p[z] = p[p[z]]; z = p[z]
        return z
    for a, b in edges: p[f(a)] = f(b)
    return np.array([f(z) for z in range(n)])
_e = pd.read_csv(OUT / "group_edges_10s.csv"); photo = components(_e.loc[_e.rule.isin(["existing", "orient", "samenum"]), ["i", "j"]].to_numpy(), len(m))

IMG = {}
def agreement(i, j, flip, H):
    """H maps a -> b at 600 px long side. Returns (agree, overlap share of the smaller image)."""
    a, b = IMG[i], IMG[j]; b = cv2.flip(b, 1) if flip else b; Z = np.diag([.5, .5, 1.0]); Hs = Z @ H @ np.linalg.inv(Z); sz = b.shape[::-1]
    w = cv2.warpPerspective(a, Hs, sz, flags=cv2.INTER_LINEAR).astype(np.float32); ok = cv2.erode(cv2.warpPerspective(np.full_like(a, 255), Hs, sz), np.ones((9, 9), np.uint8)) > 250
    b = b.astype(np.float32); f = lambda x: cv2.blur(x, (15, 15)); ma, mb = f(w), f(b); va, vb = f(w * w) - ma * ma, f(b * b) - mb * mb
    c = (f(w * b) - ma * mb) / np.sqrt(np.maximum(va * vb, 1e-3)); t = ok & (np.maximum(va, vb) > 36)
    area = abs(np.linalg.det(Hs[:2, :2])) * a.size
    return (float((c[t] > .5).mean()) if t.sum() > 400 else 0.0), float(ok.sum() / max(min(area, b.size), 1))

FULL = "sethy_full" in sys.argv; DEST = V / ("local_matches_sethy_full.csv" if FULL else "local_matches.csv")
if FULL:
    _l = pd.read_csv(V / "local_matches.csv"); _g = m.groupby("group_id").indices
    gid = components([(v[0], x) for v in _g.values() for x in v[1:]] + _l.loc[_l.inliers >= 30, ["i", "j"]].to_numpy().tolist(), len(m))

def feats(i):
    g = cv2.imread(str(ROOT / m.relative_path[i]), cv2.IMREAD_GRAYSCALE); s = 600 / max(g.shape)   # imread applies EXIF rotation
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
    if len(a[1]) < 8 or len(b[1]) < 8: return 0, None
    best = {}
    for x, y in cv2.BFMatcher(cv2.NORM_L2).knnMatch(root(a[1]), root(b[1]), k=2):
        if x.distance < .8 * y.distance and (x.trainIdx not in best or x.distance < best[x.trainIdx].distance): best[x.trainIdx] = x
    q = list(best.values())
    if len(q) < 8: return 0, None
    H, k = cv2.findHomography(a[0][[x.queryIdx for x in q]], b[0][[x.trainIdx for x in q]], cv2.RANSAC, 6.0, maxIters=2000, confidence=.995)
    return (int(k.sum()), H) if H is not None and .05 < abs(np.linalg.det(H[:2, :2])) < 20 else (0, None)

def match(i, j, F):
    n, H, f = max((inliers(F[i][0], F[j][f]) + (f,) for f in (0, 1)), key=lambda z: z[0])
    return (n, f) + (agreement(i, j, f, H) if n >= 8 else (0.0, 0.0))

def main():

    rows = []
    for d in (["sethy"] if FULL else DATASETS):
        t0 = time.time(); ix = np.flatnonzero(m.dataset == d)
        if d == "sethy" and not FULL: ix = ix[pd.Series(photo[ix]).groupby(photo[ix]).cumcount().to_numpy() < REPS]
        with ThreadPoolExecutor(8) as ex: F = dict(zip(ix, ex.map(feats, ix)))
        cand = []; npairs = 0
        for c in sorted(set(m.mapped_class[ix])):
            z = ix[m.mapped_class.values[ix] == c]; n = len(z)
            D = np.zeros((n, 2, K1, 128), np.float16)
            for a, i in enumerate(z):
                for f in (0, 1): x = root(F[i][f][1][:K1]); D[a, f, :len(x)] = x
            D = torch.from_numpy(D).to(dev); B = 48
            for a in range(n):
                js = np.arange(a + 1, n); js = js[gid[z[js]] != gid[z[a]]]; npairs += len(js)
                for s in range(0, len(js), B):
                    jj = js[s:s + B]; hit = torch.zeros(len(jj), device=dev)
                    for f in (0, 1):
                        sim = (D[a, 0].float() @ D[jj, f].float().flatten(0, 1).T).view(K1, len(jj), K1).transpose(0, 1)  # b x K1 x K1
                        top, arg = sim.topk(2, dim=2); ratio = (2 - 2 * top[..., 0]).clamp(min=0) < .64 * (2 - 2 * top[..., 1]).clamp(min=0)
                        mutual = sim.argmax(1).gather(1, arg[..., 0]) == torch.arange(K1, device=dev)
                        hit = torch.maximum(hit, (ratio & mutual & (top[..., 0] > 0)).sum(1).float())
                    h = hit.cpu().numpy(); cand += [(z[a], z[b], int(v)) for b, v in zip(jj, h) if v >= STAGE1]
            del D
        t1 = time.time(); print(f"{d}: {npairs} pairs, {len(cand)} stage-2 candidates, {t1-t0:.0f}s", flush=True)
        with ThreadPoolExecutor(8) as ex:
            r = list(ex.map(lambda p: match(p[0], p[1], F), cand))
        rows += [(i, j, d, v, *q) for (i, j, v), q in zip(cand, r) if q[0] >= 8]; IMG.clear()
        print(f"{d}: stage 2 {time.time()-t1:.0f}s, >=8 inliers: {sum(q[0] >= 8 for q in r)}", flush=True)
        pd.DataFrame(rows, columns=["i", "j", "dataset", "stage1", "inliers", "mirrored", "agree", "overlap"]).to_csv(DEST, index=False)
    print("done")

if __name__ == "__main__": main()
