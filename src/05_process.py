"""Task 4b: processed copy. Short side -> 256 (Lanczos), EXIF-orientation applied, RGB, JPEG q95.
processed/images/<dataset>/<mapped_class>/<sha256[:16]>.jpg ; processed/splits/*.csv rewritten; zip."""
import hashlib, json, shutil, zipfile
from concurrent.futures import ThreadPoolExecutor
import pandas as pd
from PIL import Image, ImageOps
from config import ROOT, OUT, DATASETS

P = ROOT / "processed"
if P.exists(): shutil.rmtree(P)
(P / "splits").mkdir(parents=True)

frames = {d: pd.read_csv(OUT / "splits" / f"{d}.csv") for d in DATASETS}
allf = pd.concat(frames.values(), ignore_index=True)
allf["new_rel"] = [f"images/{d}/{c}/{s[:16]}.jpg" for d, c, s in zip(allf.dataset, allf.mapped_class, allf.sha256)]
assert allf.new_rel.is_unique, "name collision"

def proc(src, dst):
    out = P / dst; out.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(ROOT / src) as im:
        im = ImageOps.exif_transpose(im).convert("RGB")
        w, h = im.size; s = 256 / min(w, h)
        im = im.resize((max(1, round(w * s)), max(1, round(h * s))), Image.LANCZOS)
        im.save(out, "JPEG", quality=95)
    return out.stat().st_size

with ThreadPoolExecutor(8) as ex:
    sizes = list(ex.map(proc, allf.relative_path, allf.new_rel))
print("images written:", len(sizes))

lines = []
for d in DATASETS:
    s = allf[allf.dataset == d].copy()
    s = s.rename(columns={"relative_path": "source_path"}).rename(columns={"new_rel": "relative_path"})
    s = s[["relative_path", "dataset", "mapped_class", "split", "group_id", "dup_group_id", "background", "sha256", "source_path"]]
    f = P / "splits" / f"{d}.csv"; s.to_csv(f, index=False)
    lines.append(f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.name}")
(P / "splits" / "checksums.txt").write_text("\n".join(lines) + "\n")
for f in ["label_map.json", "data_manifest.csv", "class_matrix.md"]:
    shutil.copy(OUT / f, P / f)

z = ROOT / "processed.zip"
if z.exists(): z.unlink()
with zipfile.ZipFile(z, "w", zipfile.ZIP_STORED) as zf:  # JPEGs don't compress; store
    for f in sorted(P.rglob("*")):
        if f.is_file(): zf.write(f, f.relative_to(ROOT))
print(f"processed.zip: {z.stat().st_size/1e6:.1f} MB; sha256 {hashlib.sha256(z.read_bytes()).hexdigest()}")
