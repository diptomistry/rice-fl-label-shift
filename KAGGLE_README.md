# Running the go/no-go baseline on Kaggle

## v3 split (use this for new runs)

| File | Size | sha256 |
|---|---|---|
| `processed_v3.zip` | 325.6 MB | `03a2e53b2aed38385cc3d4d7d20095abd1ff036f25307c85df6313d4ca8f6f01` |
| `processed_v3_noBD5.zip` | 289.8 MB | `03a2b5eec12aa00eb274866d4a92c9cdd05a470ad2d8dec86f9f56bac4949362` |

1. Upload `processed_v3.zip` as a new private dataset titled `rice-fl-processed-v3`. Attach it to the notebook.
   - For the strict-test analysis, also upload `kaggle/strict_exclude_v3/strict_exclude.csv` as its own small private dataset (for example `rice-fl-strict-v3`) and attach it too. The notebook finds it. Keep the file name.
2. Import `kaggle/run_baseline_v3.ipynb`. Accelerator **GPU T4 x2**, Internet **On**.
3. Choose `CONFIG` in the first code cell: `main` (in-dataset + LODO on the whole held-out dataset, 10 trainings), `cv5` (5-fold group CV, 25 trainings), `main+cv5`, `pooled` (1) or `lodo_split` (LODO on the test split only, 5).
   - `STRICT_TEST = "sift20_time30"` (default) reports two extra results for in-dataset and pooled runs: without sift20 images, and without sift20 or time30 images. The first data cell must print `strict test: sift20_time30 from ...`; `OFF` means the file is not attached. It has no effect on `cv5` or LODO.
   - Output: `results_strict.csv` and a section in `results_baseline.md`.
4. **Save Version → Save & Run All**.
5. Unpack the output into `results/<run_name>/` (for example `results/baseline_v3_split/out/`) and add a row to `results/README.md`.

## Federated learning (`kaggle/run_fl.ipynb`)

1. Import `kaggle/run_fl.ipynb`, attach `rice-fl-processed-v3`, set **GPU T4 x2** and Internet **On**. `strict_exclude.csv` is not used here.
2. `PLAN = "clipcheck"` (done; decision: `CLIP = 5.0`, the default plan is now `infed`): 3 runs of 10 rounds, about 12 minutes. It ends with a decision on the clipping limit (also in `fl_clipcheck/clipcheck_decision.md`). Set `CLIP` in the first code cell; `infed` and `loco` both use it. `PLAN = "probe"` (done): 4 runs of 10 rounds, about 15 minutes. The output ends with a decision on frozen BN and GN (also in `fl_probe/probe_decision.md`). Set `KEEP_FROZENBN` and `KEEP_GN` in the first code cell accordingly. `PLAN = "smoke"` is the older 3-round speed test.
3. Then `PLAN = "infed"` (7 runs) with **Save & Run All**, and `kaggle/run_fl_loco.ipynb` (`PLAN = "loco"`, 15 runs) as a separate notebook with the same inputs and settings.
   All methods use the same gradient clipping (`CLIP`). A run is aborted if more than half of the optimizer steps in a round are skipped; `results.md` lists it with the reason, and the notebook continues with the next run.
   Collapse check (every method, every 10 rounds): if more than 95% of the predictions are one class, or (`infed` only) macro-F1 is below chance, in two evaluations in a row, the run stops, its scores at that round are saved, and it is marked `collapsed` with the reason. The notebook continues with the next run.
4. If it stops at the time limit (`NOT COMPLETE`), attach that version's output with **Add Input → Notebook Output** and run again. It continues from the last checkpoint.
   **After the first pass** (same inputs and settings, one notebook per session; GPU hours estimated from the first pass):

   | notebook | runs | about | unpack into |
   |---|---|---|---|
   | `run_central.ipynb` | centralised reference: pooled + 5 leave-one-dataset-out, seed 0 | 2.5 h | `results/fl_v3_central/` |
   | `run_fl_seeds_infed.ipynb` | local, fedbn, fedavg_frozenbn, fedavg; seeds 1 and 2 | 3.7 h | `results/fl_v3_seeds_infed/` |
   | `run_fl_seeds_loco_s1.ipynb` | fedavg, fedbn, fedavg_frozenbn x 5 held-out datasets; seed 1 | 5.9 h | `results/fl_v3_seeds_loco_s1/` |
   | `run_fl_seeds_loco_s2.ipynb` | the same, seed 2 | 5.9 h | `results/fl_v3_seeds_loco_s2/` |
   | `run_central_seeds.ipynb` | centralised reference, pooled + 5 LODO, seeds 1 and 2 | 4.9 h | `results/fl_v3_central_seeds/` |

   Then combine all seeds locally: `.venv/bin/python src/fl_seed_report.py` (finds the folders in its `RUNS` list, at any depth; writes `results/fl_v3_seed_summary/`), and rebuild the paper assets: `.venv/bin/python src/paper_assets.py` (writes `results/paper/`) (mean ± sd over seeds, paired differences per seed, paired bootstrap per seed).
5. Unpack `fl_out.zip` into `results/fl_v3_probe/`, `results/fl_v3_infed/` or `results/fl_v3_loco/` and add a row to `results/README.md`.

After changing `src/fl_sim.py`, `src/label_shift.py` or `src/train_baseline.py`, run `python3 kaggle/build_notebook_fl.py <plan>` for `central`, `seeds_infed`, `seeds_loco_s1` and `seeds_loco_s2`. Do not rebuild `infed` (`run_fl.ipynb`) or `loco` (`run_fl_loco.ipynb`): those notebooks hold the scripts the first pass ran with.

Never mix these with v2 results. Everything below describes the older v2 run, whose results are "v2 split (partially leaky)".

---

# v2 split (partially leaky)

Use the notebook `kaggle/run_baseline.ipynb`. It contains `train_baseline.py` inline and runs three experiments: in-dataset, pooled, and leave-one-dataset-out (LODO). The model is MobileNetV2 (timm, ImageNet-pretrained), seed 0.

**Upload `processed.zip`.** The BD5 files were verified as version 2 as published, so BD5 stays in. `processed_noBD5.zip` is the same data without BD5, for a sensitivity run.

| File | Size | sha256 |
|---|---|---|
| `processed.zip` | 325.5 MB | `9b75b7d7d8f7fb305b77463ba16ac73d4a705a507383e94fdd3712b8b636da85` |
| `processed_noBD5.zip` | 289.8 MB | `3e022188d63da00bfd54be3d7b80505cce662d6b959afbf78edd4e6ad66ed90d` |

## 1. Upload the data
1. Go to https://www.kaggle.com/datasets → **New Dataset**.
2. Drag in `rice_fl/processed.zip`. Kaggle unzips it.
3. Set the title to `rice-fl-processed`, keep it **Private**, and click **Create**.
4. Wait until processing finishes. The expected path is `/kaggle/input/rice-fl-processed/processed/`. If Kaggle nests it differently, the notebook finds it.

## 2. Import the notebook
1. **Code → New Notebook**, then **File → Import Notebook** and choose `rice_fl/kaggle/run_baseline.ipynb`.
2. **Add Input → Your Datasets →** `rice-fl-processed`. Attach only one of the two datasets.
3. **Session options → Accelerator → GPU T4 x2**. The script uses one GPU.
4. **Internet → On**. It is needed for the ImageNet weights. Kaggle requires a phone-verified account for this.

## 3. Run
1. Run the first four code cells by hand. They should print five "checksum OK" lines and the GPU name.
2. Then use **Save Version → Save & Run All (Commit)**. It runs in the background and keeps the output.

The full run is 11 trainings (5 in-dataset, 1 pooled, 5 LODO), each up to 20 epochs with early stopping. The time has not been measured. To gauge it, set `EXP = "in_dataset"` first and read the seconds per epoch in the log.

**Resuming.** Finished runs listed in `out/results_baseline.csv` are skipped, and an interrupted run continues from `out/ckpt/<run>_last.pt`. This works only while `/kaggle/working/out` still exists. A new session starts empty.

## 4. Run without BD5 (optional)
Upload `processed_noBD5.zip` as a second dataset, attach it instead of the first, and set `DATA_ROOT` to its `processed_noBD5` folder. Nothing else changes. This gives 9 trainings.

## Confidence intervals and the one-image-per-group option
- Every macro-F1 comes with a 95% CI from 1,000 bootstrap resamples of test **groups**. BD5 Blast and Hasan Brown Spot have only 3 test groups each, so do not rely on the intervals for those two datasets.
- `ONE_PER_GROUP = True` (flag `--one_per_group`, off by default) trains on one random image per group. Validation and test stay complete. Results go to `out/one_per_group/`.

## 5. Download results
`/kaggle/working/out/` contains:
- `results_baseline.csv`: exp, train_sets, test_set, macro_F1, ci95_low, ci95_high, n_test_groups, min_groups_per_class, accuracy, per_class_F1 (JSON), n_test, n_test_excluded, classes_scored, best_val_macro_F1
- `results_source_style.csv`: RiceLeafBD in-dataset macro-F1 on Facebook-style and camera-style test images
- `results_baseline.md`: summary table and **mean gap = mean(in_dataset) − mean(lodo)**
- `preds/<run>__<test_set>.csv`: prediction for every test image, with its group
- `logs/<run>.csv`: per-epoch metrics
- `ckpt/<run>_best.pt`: best weights (≈9 MB each)

The last cell packs everything into `/kaggle/working/out.zip`. After a commit, download it from the version's **Output** tab.

## Changing the script
Edit `src/train_baseline.py`, then run `python3 kaggle/build_notebook.py` to rebuild the notebook.

## Local sanity check (already done on the Mac; no training)
```bash
.venv/bin/python src/train_baseline.py --data_root processed --out_dir /tmp/dry \
    --dry_run --no_pretrained --device cpu --workers 0
```
