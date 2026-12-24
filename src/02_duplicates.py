"""Task 2: exact + near duplicates (pHash<=6 AND CLIP cosine>=0.95), within and across datasets.
Outputs: outputs/cache/{phash.npy,clip.npy}, outputs/duplicates.csv (all edges),
outputs/manifest_dedup.csv (manifest + dup_group_id + keep flag), outputs/dup_examples.png,
outputs/dedup_stats.json (numbers used in dedup_report.md)."""
import json, os
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd, torch, imagehash, open_clip
from PIL import Image, ImageOps, ImageDraw
from config import ROOT, OUT, SEED

PH_T, CLIP_T = 6, 0.95
CLIP_ARCH, CLIP_PRE = "ViT-B-32", "laion2b_s34b_b79k"
cache = OUT / "cache"; cache.mkdir(exist_ok=True)
man = pd.read_csv(OUT / "data_manifest.csv")
paths = man.relative_path.tolist()
N = len(paths)

def load(rp):
    with Image.open(ROOT / rp) as im:
        im = ImageOps.exif_transpose(im).convert("RGB")
        im.thumbnail((512, 512), Image.LANCZOS)
        return im

device = "mps" if torch.backends.mps.is_available() else "cpu"
if not (cache / "clip.npy").exists():
    model, _, preprocess = open_clip.create_model_and_transforms(CLIP_ARCH, pretrained=CLIP_PRE)
    model = model.to(device).eval()
    ph = np.zeros((N, 64), dtype=np.uint8); emb = np.zeros((N, 512), dtype=np.float32)
    B = 64
    with ThreadPoolExecutor(8) as ex:
        for s in range(0, N, B):
            ims = list(ex.map(load, paths[s:s + B]))
            for j, im in enumerate(ims):
                ph[s + j] = imagehash.phash(im).hash.flatten().astype(np.uint8)
            x = torch.stack([preprocess(im) for im in ims]).to(device)
            with torch.no_grad():
                f = model.encode_image(x).float()
                f = f / f.norm(dim=-1, keepdim=True)
            emb[s:s + B] = f.cpu().numpy()
            if (s // B) % 20 == 0: print(f"{s}/{N}", flush=True)
    np.save(cache / "phash.npy", ph); np.save(cache / "clip.npy", emb)
ph = np.load(cache / "phash.npy"); emb = np.load(cache / "clip.npy")

# ---- pairwise edges (chunked) ----
phb = torch.from_numpy(ph.astype(np.float32)); E = torch.from_numpy(emb)
edges = []
C = 1024
for s in range(0, N, C):
    a = phb[s:s + C]
    ham = a @ (1 - phb).T + (1 - a) @ phb.T          # Hamming distance
    cos = E[s:s + C] @ E.T
    m = (ham <= PH_T) | (cos >= CLIP_T)
    ii, jj = torch.nonzero(m, as_tuple=True)
    ii = ii + s
    keep = ii < jj
    for i, j in zip(ii[keep].tolist(), jj[keep].tolist()):
        edges.append((i, j, int(ham[i - s, j]), float(cos[i - s, j])))
ed = pd.DataFrame(edges, columns=["i", "j", "phash_hamming", "clip_cosine"])
sha = man.sha256.values
ed["exact"] = sha[ed.i] == sha[ed.j]
ed["phash_hit"] = ed.phash_hamming <= PH_T
ed["clip_hit"] = ed.clip_cosine >= CLIP_T
ed["near_dup"] = ed.phash_hit & ed.clip_hit          # protocol: BOTH criteria
for side in ["i", "j"]:
    ed[f"dataset_{side}"] = man.dataset.values[ed[side]]
    ed[f"path_{side}"] = man.relative_path.values[ed[side]]
    ed[f"class_{side}"] = man.original_class.values[ed[side]]
    ed[f"bg_{side}"] = man.background.fillna("").values[ed[side]]
ed["scope"] = np.where(ed.dataset_i == ed.dataset_j, "within", "cross")
# exact duplicates are also edges even if (impossible) hashes disagree
ed.to_csv(OUT / "duplicates.csv", index=False)

# ---- groups: connected components over (exact OR near_dup) edges ----
parent = list(range(N))
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]; x = parent[x]
    return x
for i, j in ed.loc[ed.exact | ed.near_dup, ["i", "j"]].itertuples(index=False):
    ri, rj = find(i), find(j)
    if ri != rj: parent[ri] = rj
roots = [find(i) for i in range(N)]
gid = {r: k for k, r in enumerate(sorted(set(roots)))}
man["dup_group_id"] = [f"g{gid[r]:05d}" for r in roots]
man["group_size"] = man.groupby("dup_group_id").relative_path.transform("size")
man["group_n_datasets"] = man.groupby("dup_group_id").dataset.transform("nunique")
# keep one representative per exact-duplicate set inside a dataset (first by path order)
man["keep"] = ~man.duplicated(subset=["dataset", "sha256"], keep="first")
man.to_csv(OUT / "manifest_dedup.csv", index=False)

# ---- stats ----
def cnt(df): return {k: int(v) for k, v in df.items()}
stats = dict(
    clip_model=f"{CLIP_ARCH}/{CLIP_PRE}", device=device, n_images=N,
    edges_union=len(ed),
    exact_pairs=cnt(ed[ed.exact].groupby(["scope"]).size()),
    phash_only=int((ed.phash_hit & ~ed.clip_hit).sum()), clip_only=int((~ed.phash_hit & ed.clip_hit).sum()),
    both=int(ed.near_dup.sum()),
    both_by_pair={f"{a}|{b}": int(v) for (a, b), v in ed[ed.near_dup].groupby(["dataset_i", "dataset_j"]).size().items()},
    clip_only_by_pair={f"{a}|{b}": int(v) for (a, b), v in ed[~ed.phash_hit & ed.clip_hit].groupby(["dataset_i", "dataset_j"]).size().items()},
    phash_only_by_pair={f"{a}|{b}": int(v) for (a, b), v in ed[ed.phash_hit & ~ed.clip_hit].groupby(["dataset_i", "dataset_j"]).size().items()},
    exact_removed_within=cnt((~man.keep).groupby(man.dataset).sum()),
    images_in_multi_groups=cnt(man[man.group_size > 1].groupby("dataset").size()),
    n_groups=int(man.dup_group_id.nunique()),
    cross_dataset_groups=int(man[man.group_n_datasets > 1].dup_group_id.nunique()),
    label_conflict_edges_within=int(((ed.exact | ed.near_dup) & (ed.scope == "within") & (ed.class_i != ed.class_j)).sum()),
)
# Dhan-Shomadhan field vs white: best cross-background match per field image
d = man.index[man.dataset == "dhan_shomadhan"]
f_idx = [i for i in d if man.background[i] == "field"]; w_idx = [i for i in d if man.background[i] == "white"]
S = emb[f_idx] @ emb[w_idx].T
Hf = ph[f_idx].astype(np.int16); Hw = ph[w_idx].astype(np.int16)
H = (Hf[:, None, :] != Hw[None, :, :]).sum(-1)
stats["dhan_field_to_white"] = dict(
    n_field=len(f_idx), n_white=len(w_idx),
    max_cos_per_field_quantiles=[float(q) for q in np.quantile(S.max(1), [0, .25, .5, .75, .95, 1])],
    min_hamming_per_field_quantiles=[float(q) for q in np.quantile(H.min(1), [0, .25, .5, .75, 1])],
    n_field_with_white_cos_ge_095=int((S.max(1) >= CLIP_T).sum()),
    n_field_with_white_ham_le_6=int((H.min(1) <= PH_T).sum()))
# within-background reference: field->field and white->white max cosine (excluding self)
for name, idx in [("field_to_field", f_idx), ("white_to_white", w_idx)]:
    M = emb[idx] @ emb[idx].T; np.fill_diagonal(M, -1)
    stats[f"dhan_{name}_max_cos_quantiles"] = [float(q) for q in np.quantile(M.max(1), [0, .25, .5, .75, .95, 1])]
json.dump(stats, open(OUT / "dedup_stats.json", "w"), indent=2)
print(json.dumps(stats, indent=2))

# ---- dup_examples.png: 20 near-dup (both criteria, non-exact) pairs; cross-dataset first ----
nd = ed[ed.near_dup & ~ed.exact].copy()
rng = np.random.default_rng(SEED)
cross = nd[nd.scope == "cross"]; within = nd[nd.scope == "within"]
pick = pd.concat([cross.sample(min(10, len(cross)), random_state=SEED),
                  within.sample(min(20 - min(10, len(cross)), len(within)), random_state=SEED)])
T = 220
canvas = Image.new("RGB", (2 * (2 * T + 20), 10 * (T + 40)), "white")
dr = ImageDraw.Draw(canvas)
for k, r in enumerate(pick.itertuples()):
    x0 = (k % 2) * (2 * T + 20); y0 = (k // 2) * (T + 40)
    for m, p in enumerate([r.path_i, r.path_j]):
        im = load(p); im.thumbnail((T, T)); canvas.paste(im, (x0 + m * T, y0 + 30))
    dr.text((x0 + 2, y0 + 2), f"{r.dataset_i}/{r.class_i[:12]} | {r.dataset_j}/{r.class_j[:12]}", fill="black")
    dr.text((x0 + 2, y0 + 15), f"ham={r.phash_hamming} cos={r.clip_cosine:.3f}", fill="red")
canvas.save(OUT / "dup_examples.png")
print("examples:", len(pick), "(cross:", min(10, len(cross)), ")")
