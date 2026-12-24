"""Shared configuration. Datasets are identified by DOI; folder names are only locations."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]          # .../rice_fl
OUT = ROOT / "outputs"
SEED = 0

# key -> dict(doi, image root relative to ROOT, how to read class/background from path parts)
# Raw archives were extracted (read-only sources untouched) into ROOT/extracted/<folder>/.
DATASETS = {
    "riceleafbd": dict(doi="10.17632/kx9rx8p2mz.1", folder="riceleafbd_kx9rx8p2mz",
                       image_root="extracted/riceleafbd_kx9rx8p2mz/Original Images", layout="class"),
    "dhan_shomadhan": dict(doi="10.17632/znsxdctwtt.1", folder="Dhan-Shomadhan",
                           image_root="Dhan-Shomadhan", layout="background/class"),
    "bd5": dict(doi="10.17632/sjkptpgv79.2", folder="bd5_sjkptpgv79",
                image_root="extracted/bd5_sjkptpgv79/RiceLeafBD", layout="class"),
    "hasan_bf": dict(doi="10.17632/hx6f852hw4.2", folder="hasan_bf_hx6f852hw4",
                     image_root="extracted/hasan_bf_hx6f852hw4/Original Images", layout="class"),
    "sethy": dict(doi="10.17632/fwcj7stb8r.2", folder="sethy_fwcj7stb8r",
                  image_root="extracted/sethy_fwcj7stb8r/Rice Leaf Disease Images", layout="class"),
}
EXPECTED = {"riceleafbd": 1555, "dhan_shomadhan": 1106, "bd5": 2545, "hasan_bf": 1701, "sethy": 5932}
IMG_EXT = {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff", ".webp"}
TARGET_CLASSES = ["Healthy", "BLB", "BrownSpot", "Blast", "Tungro", "SheathBlight"]
