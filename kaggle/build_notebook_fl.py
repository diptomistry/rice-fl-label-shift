"""Build the federated-learning notebooks from ../src/*.py. Usage: build_notebook_fl.py <plan>, one notebook per call.
Run again after any change to the embedded scripts. `infed` (run_fl.ipynb) and `loco` (run_fl_loco.ipynb) are the first pass, already run on
Kaggle: rebuilding them replaces the scripts they ran with."""
import json, sys
from pathlib import Path
H = Path(__file__).resolve().parent
md = lambda s: ("markdown", s)
code = lambda s: ("code", s)
# Notebooks made after the first pass: file name, title, seeds, configurations (Python source).
HOLD = 'for h in ("bd5", "dhan_shomadhan", "hasan_bf", "riceleafbd", "sethy")'
LOCO3 = f'[f"--method {{m}} --holdout {{h}} --seed {{s}}" for s in SEEDS {HOLD} for m in ("fedavg", "fedbn", "fedavg_frozenbn")]'
NEW = dict(
    central=("run_central.ipynb", "centralised reference", [0], f'[f"--method central --seed {{s}}" for s in SEEDS] + [f"--method central --holdout {{h}} --seed {{s}}" for s in SEEDS {HOLD}]'),
    central_seeds=("run_central_seeds.ipynb", "centralised reference, seeds 1 and 2", [1, 2], f'[f"--method central --seed {{s}}" for s in SEEDS] + [f"--method central --holdout {{h}} --seed {{s}}" for s in SEEDS {HOLD}]'),
    seeds_infed=("run_fl_seeds_infed.ipynb", "more seeds, in federation", [1, 2], '[f"--method {m} --seed {s}" for s in SEEDS for m in ("local", "fedbn", "fedavg_frozenbn", "fedavg")]'),
    seeds_loco_s1=("run_fl_seeds_loco_s1.ipynb", "more seeds, LOCO, seed 1", [1], LOCO3),
    seeds_loco_s2=("run_fl_seeds_loco_s2.ipynb", "more seeds, LOCO, seed 2", [2], LOCO3),
    # Mock-review Phase 3. Optional 5th item: extra arguments for every run (default "--weight images").
    groupweight=("run_fl_groupweight.ipynb", "client weights by training groups", [0, 1, 2],
                 f'[f"--method {{m}} --seed {{s}}" for s in SEEDS for m in ("fedavg", "fedbn")] + [f"--method {{m}} --holdout {{h}} --seed 0" {HOLD} for m in ("fedavg", "fedbn", "fedavg_frozenbn")]',
                 "--weight groups"),
    # EfficientNet-B0 is estimated at about 12.7 GPU h in one notebook (1.8 x the MobileNetV2 hours), so it is split in two.
    effnet_a=("run_fl_effnet_a.ipynb", "EfficientNet-B0 backbone, part A (in federation; LOCO BD5 and Dhan-Shomadhan)", [0],
              '[f"--method {m} --seed 0" for m in ("fedavg", "fedbn", "fedavg_frozenbn")] + [f"--method {m} --holdout {h} --seed 0" for h in ("bd5", "dhan_shomadhan") for m in ("fedavg", "fedbn", "fedavg_frozenbn")]',
              "--weight images --model efficientnet_b0"),
    effnet_b=("run_fl_effnet_b.ipynb", "EfficientNet-B0 backbone, part B (LOCO Hasan B&F, RiceLeafBD and Sethy)", [0],
              '[f"--method {m} --holdout {h} --seed 0" for h in ("hasan_bf", "riceleafbd", "sethy") for m in ("fedavg", "fedbn", "fedavg_frozenbn")]',
              "--weight images --model efficientnet_b0"),
    # Group weights, LOCO seeds 1 and 2. One seed of LOCO took 5.53 GPU h on Kaggle (groupweight, seed 0), so the two seeds are
    # two notebooks of about 5.5 h each, below the 10.5 h limit.
    groupweight_seeds_s1=("run_fl_groupweight_seeds_s1.ipynb", "client weights by training groups, LOCO, seed 1", [1], LOCO3, "--weight groups"),
    groupweight_seeds_s2=("run_fl_groupweight_seeds_s2.ipynb", "client weights by training groups, LOCO, seed 2", [2], LOCO3, "--weight groups"),
    # Pre-ESWA plan. MixStyle: FedAvg + MixStyle, in federation and LOCO, seeds 0 to 2. Estimate about 7.6 GPU h (fedavg hours + 5%).
    mixstyle=("run_fl_mixstyle.ipynb", "FedAvg + MixStyle, in federation and LOCO, seeds 0 to 2", [0, 1, 2],
              f'[f"--method fedavg_mixstyle --seed {{s}}" for s in SEEDS] + [f"--method fedavg_mixstyle --holdout {{h}} --seed {{s}}" for s in SEEDS {HOLD}]'),
    # EfficientNet-B0 seeds 1 and 2: one seed took 8.34 GPU h on Kaggle (effnet_a + effnet_b), so one notebook per seed.
    effnet_seeds_s1=("run_fl_effnet_seeds_s1.ipynb", "EfficientNet-B0 backbone, in federation and LOCO, seed 1", [1],
                     '[f"--method {m} --seed {s}" for s in SEEDS for m in ("fedavg", "fedbn", "fedavg_frozenbn")] + ' + LOCO3, "--weight images --model efficientnet_b0"),
    effnet_seeds_s2=("run_fl_effnet_seeds_s2.ipynb", "EfficientNet-B0 backbone, in federation and LOCO, seed 2", [2],
                     '[f"--method {m} --seed {s}" for s in SEEDS for m in ("fedavg", "fedbn", "fedavg_frozenbn")] + ' + LOCO3, "--weight images --model efficientnet_b0"))
PLAN_ARG = sys.argv[1] if len(sys.argv) == 2 else ""; assert PLAN_ARG in {"infed", "loco", *NEW}, f"usage: build_notebook_fl.py {{infed,loco,{','.join(NEW)}}}. infed and loco overwrite the notebooks of the first pass"
NAME = NEW[PLAN_ARG][0] if PLAN_ARG in NEW else {"infed": "run_fl.ipynb", "loco": "run_fl_loco.ipynb"}[PLAN_ARG]


def first_cell():
    _, _, seeds, configs, *extra = NEW[PLAN_ARG]; extra = extra[0] if extra else "--weight images"
    return code(f"""import time
SESSION_START = time.time()
DATA_ROOT = "/kaggle/input/rice-fl-processed-v3/processed_v3"
OUT_DIR = "/kaggle/working/fl_out"
PLAN = "{PLAN_ARG}"
MAX_HOURS = 10.5        # stop cleanly after this long; Kaggle ends a session at 12 h
CLIP = 5.0              # max gradient norm for every run, as in the first pass
COMMON = f"--rounds 100 --clip {{CLIP}} {extra}"
SEEDS = {seeds}
CONFIGS = {configs}
print(len(CONFIGS), "runs"); print("\\n".join(CONFIGS))""")


cells = [
md("""# Rice leaf disease: federated learning, TITLE_HERE
Runs `fl_sim.py` on `processed_v3`, one configuration after another. Results go to `/kaggle/working/fl_out`.

Before running: **Accelerator = GPU T4 x2** (one GPU is used), **Internet = On**, and `rice-fl-processed-v3` attached.

**To continue in a new session:** attach the output of the previous version of this notebook with **Add Input → Notebook Output**. Finished runs are skipped and an interrupted run continues from its last checkpoint."""),
first_cell() if PLAN_ARG in NEW else code("""import time
SESSION_START = time.time()
DATA_ROOT = "/kaggle/input/rice-fl-processed-v3/processed_v3"
OUT_DIR = "/kaggle/working/fl_out"
PLAN = "infed"          # "clipcheck" (3 runs of 10 rounds, done), "probe" (4 runs of 10 rounds, done), "smoke" (7 runs of 3 rounds), "infed" (7 runs), "loco" (15) or "all" (22)
MAX_HOURS = 10.5        # stop cleanly after this long; Kaggle ends a session at 12 h
CLIP = 5.0              # max gradient norm for EVERY method in infed and LOCO; 0 = off. Set by the clipcheck decision (rule 2: keep 5.0)
COMMON = f"--seed 0 --rounds 100 --weight images --clip {CLIP}"
KEEP_FROZENBN = True    # set by the probe decision: False removes fedavg_frozenbn from infed and LOCO
KEEP_GN = True          # set by the probe decision: False removes fedavg+gn from infed
INFED = ["--method local", "--method fedavg", "--method fedprox --mu 0.01", "--method scaffold", "--method fedbn", "--method fedavg --norm gn", "--method fedavg_frozenbn"]
LOCO = [f"{m} --holdout {h}" for m in ("--method fedavg", "--method fedbn", "--method fedavg_frozenbn")   # fedavg+gn left out of LOCO to stay within about 13 GPU hours
        for h in ("bd5", "dhan_shomadhan", "hasan_bf", "riceleafbd", "sethy")]
SMOKE = [f"{c} --rounds 3 --eval_every 3" for c in ("--method local", "--method fedprox --mu 0.01", "--method scaffold", "--method fedavg --norm gn", "--method fedavg_frozenbn", "--method fedavg --holdout bd5", "--method fedbn --holdout bd5")]
if not KEEP_FROZENBN: INFED, LOCO = ([c for c in x if "frozenbn" not in c] for x in (INFED, LOCO))
if not KEEP_GN: INFED = [c for c in INFED if "--norm gn" not in c]
PROBE = [f"{c} --rounds 10" for c in ("--method fedavg --clip 5", "--method fedavg_frozenbn --clip 5", "--method fedavg_frozenbn --lr 0.001 --clip 5", "--method fedavg --norm gn --clip 5")]
CLIPCHECK = [f"{c} --rounds 10" for c in ("--method fedavg --clip 0", "--method fedavg --clip 20", "--method fedavg_frozenbn --clip 20")]
CONFIGS = {"clipcheck": CLIPCHECK, "probe": PROBE, "smoke": SMOKE, "infed": INFED, "loco": LOCO, "all": INFED + LOCO}[PLAN]
if PLAN in ("clipcheck", "probe", "smoke"): OUT_DIR = f"/kaggle/working/fl_{PLAN}"   # never mixed with real results
print(len(CONFIGS), "runs")"""),
code("""# Find and verify the data
import glob, hashlib, os, shutil
import pandas as pd
if not os.path.isdir(f"{DATA_ROOT}/splits"):
    found = sorted({os.path.dirname(os.path.dirname(f)) for f in glob.glob("/kaggle/input/**/splits/riceleafbd.csv", recursive=True)})
    assert len(found) == 1, f"Set DATA_ROOT by hand. Candidates: {found}"
    DATA_ROOT = found[0]
print("DATA_ROOT =", DATA_ROOT)
for line in open(f"{DATA_ROOT}/splits/checksums.txt"):
    h, name = line.split()
    assert hashlib.sha256(open(f"{DATA_ROOT}/splits/{name}", "rb").read()).hexdigest() == h, f"checksum mismatch: {name}"
    s = pd.read_csv(f"{DATA_ROOT}/splits/{name}"); missing = sum(not os.path.exists(f"{DATA_ROOT}/{p}") for p in s.relative_path)
    assert missing == 0, f"{name}: {missing} images missing"
    print(f"{name}: checksum OK, {len(s)} images present")
# Continue from an earlier session, if its output is attached
old = sorted(d for d in glob.glob("/kaggle/input/**/fl_out", recursive=True) if os.path.isdir(d))
assert len(old) <= 1, f"Attach only one previous output: {old}"
if old and not os.path.exists(OUT_DIR): shutil.copytree(old[0], OUT_DIR); print("continuing from", old[0])
else: print("no earlier output copied")"""),
code("""try:
    import timm
except ImportError:
    %pip install -q timm
    import timm
import torch
print("timm", timm.__version__, "| torch", torch.__version__)
assert torch.cuda.is_available(), "No GPU: set Accelerator to GPU T4 x2 in the right panel"
print("GPU:", torch.cuda.get_device_name(0))"""),
*[code(f"%%writefile /kaggle/working/{n}\n" + (H.parent / "src" / n).read_text()) for n in ("train_baseline.py", "label_shift.py", "fl_sim.py", "fl_probe_report.py", "fl_clipcheck_report.py")],
code("""DEADLINE = SESSION_START + MAX_HOURS * 3600
failed, aborted, collapsed, stopped = [], [], [], False
for i, ARGS in enumerate(CONFIGS):
    print("=" * 20, f"{i + 1}/{len(CONFIGS)}", ARGS, flush=True)
    !python /kaggle/working/fl_sim.py --data_root "{DATA_ROOT}" --out_dir "{OUT_DIR}" {COMMON} {ARGS} --workers 4 --deadline {DEADLINE}
    if _exit_code == 3: stopped = True; break
    if _exit_code == 4: aborted.append(ARGS)
    elif _exit_code == 5: collapsed.append(ARGS)
    elif _exit_code: failed.append(ARGS)
print("failed:", failed or "none", "| aborted as unstable:", aborted or "none", "| collapsed:", collapsed or "none", "| stopped by time limit:", stopped)"""),
code("""if os.path.exists(f"{OUT_DIR}/results.md"): print(open(f"{OUT_DIR}/results.md").read())
else: print("No finished run yet")
if PLAN in ("clipcheck", "probe") and not stopped:
    !python /kaggle/working/fl_{PLAN}_report.py "{OUT_DIR}"
if PLAN == "smoke":
    for f in sorted(glob.glob(f"{OUT_DIR}/rounds/*.csv")):
        x = pd.read_csv(f); print(f"{os.path.basename(f)[:-4]}: training seconds per round {x.train_sec.tolist()}, with evaluation {x.sec.tolist()}")"""),
code("""from IPython.display import FileLink, display
os.chdir("/kaggle/working")
shutil.make_archive("/kaggle/working/fl_out", "zip", root_dir=os.path.dirname(OUT_DIR), base_dir=os.path.basename(OUT_DIR))
print(f"fl_out.zip: {os.path.getsize('/kaggle/working/fl_out.zip')/1e6:.1f} MB"); display(FileLink("fl_out.zip"))
if stopped: print("NOT COMPLETE: run again with this version's output attached.")
assert not failed, f"These runs failed: {failed}\""""),
]
nb = dict(nbformat=4, nbformat_minor=5, metadata=dict(kernelspec=dict(display_name="Python 3", language="python", name="python3"), language_info=dict(name="python")), cells=[])
for i, (t, s) in enumerate(cells):
    c = dict(cell_type=t, id=f"cell-{i}", metadata={}, source=s.splitlines(keepends=True))
    if t == "code": c.update(execution_count=None, outputs=[])
    nb["cells"].append(c)
nb["cells"][0]["source"] = [x.replace("TITLE_HERE", NEW[PLAN_ARG][1] if PLAN_ARG in NEW else "first pass") for x in nb["cells"][0]["source"]]
if PLAN_ARG in NEW: nb["cells"] = [c for c in nb["cells"] if not any(x in c["source"][0] for x in ("fl_probe_report", "fl_clipcheck_report"))]
F = H / NAME; text = json.dumps(nb, indent=1, ensure_ascii=False) + "\n"
if PLAN_ARG == "loco": old = 'PLAN = \\"infed\\" '; assert text.count(old) == 1; text = text.replace(old, 'PLAN = \\"loco\\"  ')   # the only difference
F.write_text(text); print("wrote", F)
