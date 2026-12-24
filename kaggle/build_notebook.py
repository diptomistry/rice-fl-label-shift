"""Build run_baseline_v3.ipynb (v3 splits). run_baseline.ipynb is the frozen v2 notebook; this script no longer writes it.
Rebuild from ../src/train_baseline.py (run after any change to the script)."""
import json
from pathlib import Path
H = Path(__file__).resolve().parent
script = (H.parent / "src" / "train_baseline.py").read_text()
md = lambda s: ("markdown", s)
code = lambda s: ("code", s)
cells = [
md("""# Rice leaf disease: centralized go/no-go baseline
Runs on the **v3 splits** (`processed_v3`). Pick the runs with `CONFIG` in the first code cell. Training uses `train_baseline.py`, which is written out by a cell below.

Before running: **Accelerator = GPU T4 x2**, **Internet = On**, and the data attached with **Add Input**."""),
code("""DATA_ROOT = "/kaggle/input/rice-fl-processed-v3/processed_v3"   # folder that contains splits/ and images/
OUT_DIR = "/kaggle/working/out"
CONFIG = "main"
CONFIGS = {
    "main":       ["--exp in_dataset", "--exp lodo --lodo_test all"],   # 10 trainings with 5 datasets
    "cv5":        ["--cv5"],                                            # in_dataset, 5-fold group CV: 25 trainings
    "main+cv5":   ["--exp in_dataset", "--exp lodo --lodo_test all", "--cv5"],
    "pooled":     ["--exp pooled"],                                     # 1 training
    "lodo_split": ["--exp lodo --lodo_test split"],                     # LODO on the test split only: 5 trainings
}
ONE_PER_GROUP = False   # True: train on one random image per group; results go to out/one_per_group/
STRICT_TEST = "sift20_time30"   # also score in_dataset/pooled without flagged test images: "none", "sift20" or "sift20_time30" (reports both)"""),
code("""# Find the data (Kaggle sometimes nests the folder differently) and verify it
import glob, hashlib, os
import pandas as pd
if not os.path.isdir(f"{DATA_ROOT}/splits"):
    found = sorted({os.path.dirname(os.path.dirname(f)) for f in glob.glob("/kaggle/input/**/splits/riceleafbd.csv", recursive=True)})
    assert len(found) == 1, f"Set DATA_ROOT by hand. Candidates: {found}"
    DATA_ROOT = found[0]
print("DATA_ROOT =", DATA_ROOT)
for line in open(f"{DATA_ROOT}/splits/checksums.txt"):
    h, name = line.split()
    assert hashlib.sha256(open(f"{DATA_ROOT}/splits/{name}", "rb").read()).hexdigest() == h, f"checksum mismatch: {name}"
    s = pd.read_csv(f"{DATA_ROOT}/splits/{name}")
    missing = sum(not os.path.exists(f"{DATA_ROOT}/{p}") for p in s.relative_path)
    assert missing == 0, f"{name}: {missing} images missing"
    print(f"{name}: checksum OK, {len(s)} images present")
# Optional second input: strict_exclude.csv
found = sorted(glob.glob("/kaggle/input/**/strict_exclude.csv", recursive=True))
assert len(found) <= 1, f"More than one strict_exclude.csv attached: {found}"
STRICT_CSV = found[0] if found and STRICT_TEST != "none" else None
print("strict test:", f"{STRICT_TEST} from {STRICT_CSV}" if STRICT_CSV else "OFF" + ("" if found else " (strict_exclude.csv not attached)"))"""),
code("""try:
    import timm
except ImportError:
    %pip install -q timm
    import timm
import torch
print("timm", timm.__version__, "| torch", torch.__version__)
assert torch.cuda.is_available(), "No GPU: set Accelerator to GPU T4 x2 in the right panel"
print("GPU:", [torch.cuda.get_device_name(i) for i in range(torch.cuda.device_count())], "(the script uses one)")"""),
code("%%writefile /kaggle/working/train_baseline.py\n" + script),
code("""EXTRA = "--one_per_group" if ONE_PER_GROUP else ""
exit_code = 0
for ARGS in CONFIGS[CONFIG]:
    STRICT = f'--strict_test {STRICT_TEST} --strict_csv "{STRICT_CSV}"' if STRICT_CSV and "--cv5" not in ARGS else ""
    print("=" * 20, ARGS, EXTRA, STRICT, flush=True)
    !python /kaggle/working/train_baseline.py --data_root "{DATA_ROOT}" --out_dir "{OUT_DIR}" {ARGS} --workers 4 {EXTRA} {STRICT}
    exit_code = exit_code or _exit_code
print("exit code:", exit_code)"""),
code("""md_files = sorted(glob.glob(f"{OUT_DIR}/**/results_*.md", recursive=True))
for f in md_files: print(f, open(f).read(), sep="\\n")
if not md_files: print("No results yet: see the error above")"""),
code("""import shutil
from IPython.display import FileLink, display
os.chdir("/kaggle/working")
shutil.make_archive("/kaggle/working/out", "zip", root_dir=os.path.dirname(OUT_DIR), base_dir=os.path.basename(OUT_DIR))
print(f"out.zip: {os.path.getsize('/kaggle/working/out.zip')/1e6:.1f} MB")
display(FileLink("out.zip"))
assert exit_code == 0, "Training failed. Finished runs are kept in out/; re-run the training cell to continue.\""""),
]
nb = dict(nbformat=4, nbformat_minor=5, metadata=dict(kernelspec=dict(display_name="Python 3", language="python", name="python3"),
          language_info=dict(name="python")), cells=[])
for i, (t, s) in enumerate(cells):
    c = dict(cell_type=t, id=f"cell-{i}", metadata={}, source=s.splitlines(keepends=True))
    if t == "code": c.update(execution_count=None, outputs=[])
    nb["cells"].append(c)
(H / "run_baseline_v3.ipynb").write_text(json.dumps(nb, indent=1, ensure_ascii=False) + "\n")
print("wrote", H / "run_baseline_v3.ipynb")
