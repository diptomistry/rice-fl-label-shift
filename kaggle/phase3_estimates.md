# Phase 3 notebooks: contents and GPU-hour estimates (prepared 2026-12-21, NOT launched)

Built with `python kaggle/build_notebook_fl.py <plan>`. All runs use the v3 recipe: 100 rounds, clip 5.0, SGD lr 0.01, last round reported. Every notebook stops cleanly at 10.5 h and resumes when its own output is attached.

| Notebook | Plan | Runs | Extra arguments | Estimate (T4) | Unpack to |
|---|---|---|---|---|---|
| `run_fl_groupweight.ipynb` | groupweight | 21: in federation fedavg, fedbn x seeds 0, 1, 2; LOCO fedavg, fedbn, fedavg_frozenbn x 5 holdouts, seed 0 | `--weight groups` | **8.7 h** | `results/fl_v3_groupweight/` |
| `run_fl_effnet_a.ipynb` | effnet_a | 9: in federation fedavg, fedbn, fedavg_frozenbn; LOCO the same 3 for BD5 and Dhan-Shomadhan; seed 0 | `--weight images --model efficientnet_b0` | **6.9 h** (5.9 to 7.6) | `results/fl_v3_effnet/part_a/` |
| `run_fl_effnet_b.ipynb` | effnet_b | 9: LOCO fedavg, fedbn, fedavg_frozenbn for Hasan B&F, RiceLeafBD, Sethy; seed 0 | as above | **6.0 h** (5.2 to 6.7) | `results/fl_v3_effnet/part_b/` |

Total: about 21.6 GPU h (8.7 + 6.9 + 6.0).

## How the estimates were made

**MobileNetV2 hours per run** are the `hours` column of the finished Kaggle runs (training plus evaluation), as means over seeds:
- in federation: fedavg 0.538 (one slow run at 0.765), fedbn 0.460, fedavg_frozenbn 0.446
- LOCO, mean over the three methods: BD5 0.362, Dhan-Shomadhan 0.427, Hasan B&F 0.418, RiceLeafBD 0.404, Sethy 0.292

**Group weights** change only the averaging weights, so the cost is the same as MobileNetV2:
- in federation: 3 x 0.538 + 3 x 0.460 = 2.99 h
- LOCO: 5.71 h
- total: 8.70 h

**EfficientNet-B0 factor.** CPU dry runs on this Mac (FedAvg, in federation, identical batches) gave these training seconds per round:

| Round | MobileNetV2 | EfficientNet-B0 | Ratio |
|---|---|---|---|
| 1 | 338.98 | 524.81 | 1.55 |
| 2 | 219.04 | 393.14 | 1.79 |

We used 1.8, with a range of 1.55 to 2.0. The CPU was shared with other jobs, so these timings are noisy; the GPU ratio may differ.
- Part A: (0.538 + 0.460 + 0.446 + 1.086 + 1.280) x 1.8 = 3.81 x 1.8 = 6.9 h
- Part B: (1.253 + 1.212 + 0.877) x 1.8 = 3.34 x 1.8 = 6.0 h
- Together, about 12.9 h. That is more than 10.5 h, so the EfficientNet runs are split in two parts.

Communication per round from the dry runs:

| Model | In federation | LOCO |
|---|---|---|
| EfficientNet-B0, FedAvg | 162.3 MB | |
| EfficientNet-B0, FedBN | 158.9 MB | 127.1 MB |
| EfficientNet-B0, frozen BN | 160.6 MB | 128.5 MB |
| MobileNetV2, FedAvg | 90.6 MB | |

## Dry runs (CPU, `--dry_run`: 2 rounds, 2 batches per client, few test images)

All of these exited with code 0, with no abort, NaN or collapse message:
- EfficientNet-B0: fedavg, fedbn and fedavg_frozenbn in federation; fedbn and fedavg_frozenbn LOCO BD5
- group weights: fedavg and fedbn in federation; fedavg_frozenbn LOCO BD5

The largest share of predictions in one class was 0.29 to 0.75, against a collapse threshold of 0.95.

A dry run cannot show collapse: the collapse check needs two evaluations 10 rounds apart. Watch frozen BN on EfficientNet-B0 in the first 20 rounds. (In the clip check, frozen BN on MobileNetV2 did not train at a clip of 20.)

## Actual hours of the Phase 3 runs (added 2026-12-24)

| Folder | Runs | GPU hours | Estimate |
|---|---|---|---|
| `results/fl_out_fl_groupweight` | 21 of 21 finished | 8.25 | 8.7 |
| `results/results_fl_effnet_a` | 8 of 9 finished (in-federation frozen BN aborted in round 1) | 4.08 | 6.9 |
| `results/results_fl_effnet_b` | 9 of 9 finished | 4.26 | 6.0 |

On the GPU, EfficientNet-B0 took about 1.25 times the MobileNetV2 hours, not 1.8.

## Group weights, LOCO seeds 1 and 2 (prepared 2026-12-24, NOT launched)

| Notebook | Plan | Runs | Extra arguments | Estimate (T4) | Suggested unpack folder |
|---|---|---|---|---|---|
| `run_fl_groupweight_seeds_s1.ipynb` | groupweight_seeds_s1 | 15: LOCO fedavg, fedbn, fedavg_frozenbn x 5 holdouts, seed 1 | `--weight groups` | **5.5 h** | `results/fl_out_groupweight_loco_s1/` |
| `run_fl_groupweight_seeds_s2.ipynb` | groupweight_seeds_s2 | 15: the same, seed 2 | `--weight groups` | **5.5 h** | `results/fl_out_groupweight_loco_s2/` |

Total: about 11.1 GPU h. The estimate is the measured `hours` of the 15 LOCO runs of `fl_out_fl_groupweight` (seed 0): BD5 1.052, Dhan-Shomadhan 1.244, Hasan B&F 1.213, RiceLeafBD 1.176, Sethy 0.847, sum 5.53 h per seed. Two seeds in one notebook (11.1 h) would pass the 10.5 h limit, so there is one notebook per seed; they can run at the same time. The embedded `fl_sim.py` is identical to the one that ran the Phase 3 notebooks.
