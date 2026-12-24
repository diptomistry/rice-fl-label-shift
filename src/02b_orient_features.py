"""pHash and CLIP features of every final image in all 8 orientations (4 rotations x optional flip).
Same loading, models and settings as 02_duplicates.py. Order = outputs/manifest_final.csv rows.
-> outputs/cache/orient_phash.npy (N,8,64 uint8), orient_clip.npy (N,8,512 float32, normalised), orient_sha.txt"""
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd, torch, imagehash, open_clip
from PIL import Image, ImageOps
from config import ROOT, OUT

man = pd.read_csv(OUT / "manifest_final.csv"); N = len(man); R = Image.Transpose
OPS = [None, R.ROTATE_90, R.ROTATE_180, R.ROTATE_270, R.FLIP_LEFT_RIGHT, R.FLIP_TOP_BOTTOM, R.TRANSPOSE, R.TRANSVERSE]
model, _, pre = open_clip.create_model_and_transforms("ViT-B-32", pretrained="laion2b_s34b_b79k")
dev = "mps" if torch.backends.mps.is_available() else "cpu"; model = model.to(dev).eval()

def one(rp):
    with Image.open(ROOT / rp) as im:
        im = ImageOps.exif_transpose(im).convert("RGB"); im.thumbnail((512, 512), Image.LANCZOS)
    v = [im if o is None else im.transpose(o) for o in OPS]
    return np.stack([imagehash.phash(x).hash.flatten() for x in v]).astype(np.uint8), torch.stack([pre(x) for x in v])

ph, em = np.zeros((N, 8, 64), np.uint8), np.zeros((N, 8, 512), np.float32); B = 32
with ThreadPoolExecutor(8) as ex:
    for s in range(0, N, B):
        out = list(ex.map(one, man.relative_path[s:s + B])); ph[s:s + B] = np.stack([a for a, _ in out])
        with torch.no_grad(): f = model.encode_image(torch.cat([b for _, b in out]).to(dev)).float()
        em[s:s + B] = (f / f.norm(dim=-1, keepdim=True)).cpu().numpy().reshape(len(out), 8, 512)
        if (s // B) % 40 == 0: print(f"{s}/{N}", flush=True)
np.save(OUT / "cache" / "orient_phash.npy", ph); np.save(OUT / "cache" / "orient_clip.npy", em)
(OUT / "cache" / "orient_sha.txt").write_text("\n".join(man.sha256)); print("done")
