# Results index

One folder per Kaggle run: `results/<run_name>/`, holding that run's `out/` folder unchanged.
Files inside a run folder are never edited. Never put numbers from different split versions in one table.

| run_name | split | LODO tested on | label to use |
|---|---|---|---|
| `baseline_v2_split` | `outputs/splits/` (v2) | held-out dataset's test split only | **v2 split (partially leaky)** |
| `baseline_v3_split` | `outputs/splits_v3/` (v3) | all images of the held-out dataset | **v3 split** (in_dataset + LODO + strict test) |
| `cv5_v3_split` | 5 group-aware folds over all v3 images; the split column is not used | – (no LODO) | **v3 cv5** |
| `pooled_v3_split` | `outputs/splits_v3/` (v3) | – (one model trained on all 5 datasets, tested on each test split) | **v3 split** (pooled + strict test) |
| `label_shift_v3` | `outputs/splits_v3/` (v3) | all images of the held-out dataset | **v3 split**. Not a Kaggle run: `src/10_label_shift.py` re-scores the LODO checkpoints of `baseline_v3_split`; holds the logits |
| `fl_smoke` | `outputs/splits_v3/` (v3) | all images of BD5 | **speed test only, not a result**: 3 rounds, no gradient clipping. fedavg_frozenbn diverged |
| `fl_probe` | `outputs/splits_v3/` (v3) | – (in federation) | **stability probe, not a result**: 10 rounds, clipping 5.0. Decision: keep frozen BN and GN |
| `fl_clipcheck` | `outputs/splits_v3/` (v3) | – (in federation) | **stability probe, not a result**: 10 rounds, fedavg at clipping 0 and 20, frozen BN at 20. Decision (rule 2): keep clipping 5.0 |
| `fl_v3_infed` | `outputs/splits_v3/` (v3) | – (in federation: each client's own test split) | **v3 split, federated**: 7 runs, 100 rounds, clipping 5.0, seed 0. Files are in `results/fl_out/` inside the run folder |
| `fl_v3_loco` | `outputs/splits_v3/` (v3) | all images of the held-out dataset | **v3 split, federated LOCO**: 15 runs (fedavg, fedbn, fedavg_frozenbn x 5 held-out datasets), 100 rounds, clipping 5.0, seed 0. Files are in `results (1)/fl_out/` inside the run folder |
| `fl_out_central` | `outputs/splits_v3/` (v3) | pooled: each dataset's test split; LODO: all images of the held-out dataset | **v3 split, centralised reference** (`--method central`, same recipe as FL): pooled + 5 LODO, seed 0, global BN and AdaBN |
| `fl_v3_central_seeds` | `outputs/splits_v3/` (v3) | pooled: each dataset's test split; LODO: all images of the held-out dataset | **v3 split, centralised reference, seeds 1 and 2** (`kaggle/run_central_seeds.ipynb`, same settings as `fl_out_central`): 12 runs, all finished, 4.54 GPU h. Results in `fl_out/` |
| `fl_out_rice-seeds-infed` | `outputs/splits_v3/` (v3) | – (in federation) | **v3 split, federated, seeds 1 and 2**: local, fedbn, fedavg_frozenbn, fedavg |
| `fl_out_loco_s1` | `outputs/splits_v3/` (v3) | all images of the held-out dataset | **v3 split, federated LOCO, seed 1**: fedavg, fedbn, fedavg_frozenbn x 5 |
| `fl_out_seeds_loco_s2` | `outputs/splits_v3/` (v3) | all images of the held-out dataset | **v3 split, federated LOCO, seed 2**: as seed 1 |
| `fl_v3_seed_summary` | – | – | **Not a Kaggle run**: `src/fl_seed_report.py` over `fl_v3_infed`, `fl_v3_loco` and the four folders above (mean ± sd over seeds, paired differences) |
| `paper` | v3 only | – | **Not a Kaggle run**: tables and figures made by `src/paper_assets.py` from `outputs/` and the folders above. Rerun after new runs arrive |
| `_backups` | – | – | **Not a run**: `before_central_seeds/` holds `fl_v3_seed_summary` and `paper` as they were before the central seeds 1-2 arrived. `paper_drafts_2026-12-24/` holds `paper/main.tex` and `paper/response_to_reviewers.md` as they were before the Phase 3 update and before the review numbering |
| `posthoc_v3` | `outputs/splits_v3/` (v3) | as in the source runs | **Not a Kaggle run, no training**: mock-review Phase 2 analyses on this Mac from saved predictions and checkpoints. `src/13_posthoc_metrics.py` (CPU): group-balanced macro-F1, LOCO calibration and EM priors, chance baselines, group sizes, per-class F1 and confusion, steps and communication. `src/12_posthoc_bn.py` (MPS inference, float32): FedBN unseen-client BN policies and FedAvg with pooled BN statistics, 3 seeds |
| `results_fl_effnet_a` | `outputs/splits_v3/` (v3) | in federation: client test splits; LOCO: all images of the held-out dataset | **v3 split, Phase 3, EfficientNet-B0, seed 0, image weights**: in federation fedavg, fedbn, fedavg_frozenbn; LOCO bd5 and dhan_shomadhan × 3 methods. 8 of 9 finished; infed fedavg_frozenbn aborted (non-finite training loss in round 1, client sethy). Exploratory, one seed |
| `results_fl_effnet_b` | `outputs/splits_v3/` (v3) | all images of the held-out dataset | **v3 split, Phase 3, EfficientNet-B0, seed 0, image weights**: LOCO hasan_bf, riceleafbd, sethy × 3 methods. 9 of 9 finished. Exploratory, one seed |
| `fl_out_fl_groupweight` | `outputs/splits_v3/` (v3) | as in `fl_v3_infed` / `fl_v3_loco` | **v3 split, Phase 3, MobileNetV2, client weights by group count (`--weight groups`)**: in federation fedavg, fedbn × seeds 0-2; LOCO 5 holdouts × fedavg, fedbn, fedavg_frozenbn, seed 0. 21 of 21 finished |
| `fl_v3_groupweight_seeds` | `outputs/splits_v3/` (v3) | all images of the held-out dataset | **v3 split, Phase 3, MobileNetV2, client weights by group count (`--weight groups`)**: LOCO 5 holdouts × fedavg, fedbn, fedavg_frozenbn, seeds 1 (`s1/`) and 2 (`s2/`). 30 of 30 finished; 5.48 + 5.58 GPU h |
| `fl_v3_mixstyle` | `outputs/splits_v3/` (v3) | in federation: client test splits; LOCO: all images of the held-out dataset | **v3 split, pre-ESWA, MobileNetV2, image weights**: fedavg_mixstyle (MixStyle after timm stages 1 to 3, p 0.5, alpha 0.1), in federation and LOCO × 5 holdouts, seeds 0, 1, 2. 18 of 18 finished, 7.56 GPU h |
| `fl_v3_effnet_seeds/s1` | `outputs/splits_v3/` (v3) | as above | **v3 split, pre-ESWA, EfficientNet-B0, seed 1, image weights**: in federation and LOCO × fedavg, fedbn, fedavg_frozenbn. 17 of 18 finished; LOCO dhan_shomadhan fedavg_frozenbn aborted (non-finite training loss in round 6, client sethy). In-federation frozen BN trained (it aborted at seed 0). 8.84 GPU h. Seed 2 not run |
| `phase3_v3` | – | – | **Not a Kaggle run**: `src/fl_seed_report.py` over the folders above (`groupweight/`: `fl_out_fl_groupweight` + `fl_v3_groupweight_seeds/s1` + `s2`; `effnet/`: the two EfficientNet folders; `mixstyle/`: the seven image-weight MobileNetV2 folders of `fl_v3_seed_summary` + `fl_v3_mixstyle`; `effnet_seeds/`: the two EfficientNet folders + `fl_v3_effnet_seeds/s1`). Every score was recomputed from the saved predictions and matched |

Suggested name for the next run: `baseline_v3_split_noBD5`.
Add a row here for every new run.
