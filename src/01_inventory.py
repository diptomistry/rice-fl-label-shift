"""Task 1: inventory -> outputs/data_manifest.csv, outputs/corrupt_files.csv, sample grids."""
import hashlib, random, sys
import pandas as pd
from PIL import Image, ImageOps
from config import ROOT, OUT, DATASETS, IMG_EXT, SEED

rows, bad = [], []
for key, d in DATASETS.items():
    base = ROOT / d["image_root"]
    files = sorted(p for p in base.rglob("*") if p.is_file() and p.suffix.lower() in IMG_EXT)
    for p in files:
        rel_in = p.relative_to(base).parts
        if d["layout"] == "background/class":
            bg_raw, cls = rel_in[0], rel_in[1]
            background = "field" if "field" in bg_raw.lower() else ("white" if "white" in bg_raw.lower() else "unknown")
        else:
            cls, background = rel_in[0], ""
        data = p.read_bytes()
        sha = hashlib.sha256(data).hexdigest()
        try:
            with Image.open(p) as im:
                im.verify()
            with Image.open(p) as im:
                im.load()
                w, h = im.size
                mode = im.mode
                exif_orient = im.getexif().get(0x0112, 1)
        except Exception as e:  # unreadable / corrupt
            bad.append(dict(dataset=key, relative_path=str(p.relative_to(ROOT)), error=repr(e)))
            continue
        rows.append(dict(dataset=key, doi=d["doi"], original_class=cls.strip(), background=background,
                         relative_path=str(p.relative_to(ROOT)), width=w, height=h, mode=mode,
                         exif_orientation=exif_orient, file_size=len(data), sha256=sha))
    print(key, "files:", len(files), file=sys.stderr)

df = pd.DataFrame(rows)
df.to_csv(OUT / "data_manifest.csv", index=False)
pd.DataFrame(bad, columns=["dataset", "relative_path", "error"]).to_csv(OUT / "corrupt_files.csv", index=False)
print("manifest rows:", len(df), "corrupt:", len(bad))

# 4x4 sample grids (seeded); Dhan-Shomadhan: 8 field + 8 white
rng = random.Random(SEED)
def grid(paths, title, out):
    tiles = []
    for rp in paths:
        with Image.open(ROOT / rp) as im:
            im = ImageOps.exif_transpose(im).convert("RGB")
            im.thumbnail((256, 256))
            t = Image.new("RGB", (256, 256), "black"); t.paste(im, ((256 - im.width)//2, (256 - im.height)//2))
            tiles.append(t)
    G = Image.new("RGB", (1024, 1024), "black")
    for i, t in enumerate(tiles[:16]):
        G.paste(t, ((i % 4) * 256, (i // 4) * 256))
    G.save(out, quality=90)

for key in DATASETS:
    sub = df[df.dataset == key]
    if key == "dhan_shomadhan":
        paths = rng.sample(list(sub[sub.background == "field"].relative_path), 8) + \
                rng.sample(list(sub[sub.background == "white"].relative_path), 8)
    else:
        paths = rng.sample(list(sub.relative_path), 16)
    grid(paths, key, OUT / "samples" / f"{key}_grid.jpg")
print("grids saved")
