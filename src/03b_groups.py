"""Leakage-safe groups for splitting. Report only: this script never writes splits.
Links (always within one dataset):
  existing    same dup_group_id from 02_duplicates.py (exact, or pHash<=6 AND CLIP>=0.95, upright)
  orient      pHash<=6 AND CLIP>=0.95 for the same one of 8 orientations
  burst       same original class, same camera model (or model missing), capture times <= WINDOW s apart;
              hasan_bf ignores the camera model, because two phones shot the same leaves at the same time
  samenum     sethy only: same class and same number in different series (BLAST1_157 / BLAST9_157),
              except TUNGRO5 and brownspot_orig/_rotated: numbered independently (2% and 8% of same-number pairs match)
  consec      no usable timestamp: same class and series, numbers differ by <=2, AND CLIP>=0.95 in some orientation
Capture time: EXIF DateTimeOriginal, then DateTime, then a timestamp in the file name (bd5 has no EXIF).
Sethy times are ignored: its EXIF times are file-edit times (72 photos per series share 4 values in 3 s).
GATES (exit code 2): any sethy group > 50 images, except the four Tungro groups approved on 2026-12-15 (166, 100, 77, 61); any group holding > 20% of a class in its dataset.
-> outputs/groups_<WINDOW>s.csv, outputs/group_edges_<WINDOW>s.csv, outputs/group_report_<WINDOW>s.json"""
import json, re, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd, torch
from PIL import Image
from config import ROOT, OUT, DATASETS

W = int(sys.argv[1]) if len(sys.argv) > 1 else 10
SETHY_APPROVED = [166, 100, 77, 61]
PH_T, CLIP_T, SETHY_MAX, CLASS_MAX = 6, 0.95, 50, 0.20
m = pd.read_csv(OUT / "manifest_final.csv", keep_default_na=False); N = len(m)
assert (OUT / "cache" / "orient_sha.txt").read_text().split() == m.sha256.tolist(), "stale orientation cache"
PH = np.load(OUT / "cache" / "orient_phash.npy"); EM = np.load(OUT / "cache" / "orient_clip.npy")
m["fn"] = m.relative_path.str.rsplit("/", n=1).str[-1]

def exif(p):
    with Image.open(ROOT / p) as im: e = im.getexif()
    c = lambda v: str(v or "").replace("\0", "").strip()
    return c(e.get_ifd(0x8769).get(36867)) or c(e.get(306)), c(e.get(272))
with ThreadPoolExecutor(8) as ex: m[["exif_time", "model"]] = list(ex.map(exif, m.relative_path))
facebook = m.fn.str.contains(r"_n\s*(?:\(\d+\))*\.(?:jpg|png)$")
def name_time(s):
    g = re.search(r"(20\d{6})_?(\d{6})", s)
    return pd.to_datetime(g[1] + g[2], format="%Y%m%d%H%M%S", errors="coerce") if g else pd.NaT
m["t"] = pd.to_datetime(m.exif_time.replace("", None), format="%Y:%m:%d %H:%M:%S", errors="coerce")
m["t"] = m.t.fillna(m.fn.map(name_time).where(~facebook))
m.loc[m.dataset == "sethy", "t"] = pd.NaT
m["series"] = m.fn.str.replace(r"\d+(?=\D*$)", "#", regex=True).str.lower()
uuid = m.fn.str.match(r"^[0-9a-f]{8}-[0-9a-f]{4}-")
m["num"] = pd.to_numeric(m.fn.str.extract(r"(\d+)(?=\D*$)")[0].where(~facebook & ~uuid & ~m.dataset.eq("bd5") & ~m.t.notna() | m.dataset.isin(["hasan_bf", "dhan_shomadhan"])))

def visual(ia, ib):
    """min pHash distance and CLIP cosine for index arrays, best over orientations (joint flag uses one orientation)."""
    ham = (PH[ia, 0][:, None] != PH[ib]).sum(-1); cos = np.einsum("nd,nkd->nk", EM[ia, 0], EM[ib])
    return ham.min(1), cos.max(1), ((ham <= PH_T) & (cos >= CLIP_T)).any(1)

E = []  # (i, j, rule)
for _, g in m.groupby("dup_group_id"): E += [(g.index[0], i, "existing") for i in g.index[1:]]
for d in DATASETS:
    ix = np.flatnonzero(m.dataset == d); a = torch.from_numpy(PH[ix, 0].astype(np.float32)); ea = torch.from_numpy(EM[ix, 0]); hit = torch.zeros(len(ix), len(ix), dtype=torch.bool)
    for k in range(8):
        b = torch.from_numpy(PH[ix, k].astype(np.float32))
        hit |= ((a @ (1 - b).T + (1 - a) @ b.T) <= PH_T) & ((ea @ torch.from_numpy(EM[ix, k]).T) >= CLIP_T)
    i, j = torch.nonzero(torch.triu(hit | hit.T, 1), as_tuple=True); E += [(ix[x], ix[y], "orient") for x, y in zip(i.tolist(), j.tolist())]
x = m[m.t.notna()].sort_values("t")
for (d, _), g in x.groupby(["dataset", "original_class"]):
    t = g.t.values; mod = np.full(len(g), "") if d == "hasan_bf" else g.model.values; idx = g.index.values
    for p in range(len(g)):
        q = p + 1
        while q < len(g) and (t[q] - t[p]) <= np.timedelta64(W, "s"):
            if mod[p] == mod[q] or not mod[p] or not mod[q]: E.append((idx[p], idx[q], "burst"))
            q += 1
s = m[(m.dataset == "sethy") & m.num.notna()].copy()
s["fam"] = np.where(s.series.str.startswith("brownspot_"), "orig/rotated", "numbered")
same = [(g.index[i], g.index[j]) for _, g in s.groupby(["original_class", "fam", "num"]) for i in range(len(g)) for j in range(i + 1, len(g))]
no_t = m[m.t.isna() & m.num.notna()].sort_values("num"); con = []
for _, g in no_t.groupby(["dataset", "original_class", "series"]):
    v, idx = g.num.values, g.index.values
    for p in range(len(g)):
        for q in range(p + 1, len(g)):
            if v[q] - v[p] > 2: break
            if v[q] > v[p]: con.append((idx[p], idx[q]))
diag = {}
def describe(pairs, name):
    if not pairs: return np.array([], bool), None
    ia, ib = map(np.array, zip(*pairs)); h, c, both = visual(ia, ib)
    diag[name] = dict(pairs=len(pairs), phash_le6_and_clip=round(float(both.mean()), 3), clip_ge_095=round(float((c >= CLIP_T).mean()), 3),
                      ham_median=float(np.median(h)), clip_quantiles_1_5_50=[round(float(z), 3) for z in np.quantile(c, [.01, .05, .5])])
    return both, c
both_s, cs = describe(same, "sethy same-number pairs")
for cl, fam in s.groupby(["original_class", "fam"]).groups:
    sub = [p for p in same if m.original_class[p[0]] == cl and s.fam[p[0]] == fam]; describe(sub, f"  same-number {cl} {fam}")
both_c, cc = describe(con, "consecutive pairs")
rng = np.random.default_rng(0); sx = s.index.values
rp = [(a, b) for a, b in zip(rng.choice(sx, 8000), rng.choice(sx, 8000)) if m.original_class[a] == m.original_class[b] and m.num[a] != m.num[b]]; describe(rp, "control: random sethy same-class pairs")
own = m.series.str.startswith(("tungro5", "brownspot_")).values
E += [(a, b, "samenum") for a, b in same if not own[a] and not own[b]]
E += [(a, b, "consec") for (a, b), c in zip(con, cc if cc is not None else []) if c >= CLIP_T]
ed = pd.DataFrame(E, columns=["i", "j", "rule"]); assert (m.dataset.values[ed.i] == m.dataset.values[ed.j]).all()

def comps(edges):
    par = np.arange(N)
    def f(z):
        while par[z] != z: par[z] = par[par[z]]; z = par[z]
        return z
    for a, b in edges[["i", "j"]].to_numpy(): par[f(a)] = f(b)
    return np.array([f(z) for z in range(N)])
root = comps(ed); order = {r: k for k, r in enumerate(pd.unique(root))}; m["group_id"] = [f"G{order[r]:05d}" for r in root]

rep = dict(window_s=W, pair_diagnostics=diag, datasets={}, gates=[])
for d in DATASETS:
    k = m[m.dataset == d]; vc = k.group_id.value_counts(); sub = ed[m.dataset.values[ed.i] == d]
    r = dict(images=len(k), pct_time=round(100 * k.t.notna().mean(), 1), pct_number=round(100 * k.num.notna().mean(), 1),
             groups_before=int(k.dup_group_id.nunique()), groups_after=len(vc), largest=int(vc.max()), mixed_class_groups=int((k.groupby("group_id").mapped_class.nunique() > 1).sum()), rules={}, classes={})
    for rule, e in sub.groupby("rule"):
        one = pd.Series(comps(e))[k.index].value_counts()
        r["rules"][rule] = dict(pairs=len(e), images_linked=len(set(e.i) | set(e.j)), largest_group_by_rule_alone=int(one.max()))
    for c, y in k.groupby("mapped_class"):
        z = y.group_id.value_counts(); r["classes"][c] = dict(images=len(y), groups=len(z), largest=int(z.max()), largest_pct=round(100 * z.max() / len(y), 1))
        if z.max() > CLASS_MAX * len(y): rep["gates"].append(f"{d}/{c}: largest group {z.max()} of {len(y)} images ({100*z.max()/len(y):.1f}%) > 20%")
    if d == "sethy" and vc[vc > SETHY_MAX].tolist() not in ([], SETHY_APPROVED): rep["gates"].append(f"sethy: {int((vc > SETHY_MAX).sum())} group(s) > {SETHY_MAX} images, largest {vc.max()}")
    rep["datasets"][d] = r
m.drop(columns=["fn"]).to_csv(OUT / f"groups_{W}s.csv", index=False); ed.to_csv(OUT / f"group_edges_{W}s.csv", index=False)
(OUT / f"group_report_{W}s.json").write_text(json.dumps(rep, indent=1)); print(json.dumps(rep, indent=1))
if rep["gates"]: print("\nGATE TRIPPED, do not split:\n  " + "\n  ".join(rep["gates"])); sys.exit(2)
