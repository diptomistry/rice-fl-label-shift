# Compact summaries for the paper appendix

## LOCO calibration and prior estimates (mean over the five held-out datasets; mean ± sd over seeds)

| Method | Accuracy | Mean top prob. | ECE | Brier | ECE after EM | TV(train prior, true) | TV(EM prior, true) |
|---|---|---|---|---|---|---|---|
| fedavg | 0.354 ± 0.015 | 0.771 ± 0.008 | 0.418 ± 0.012 | 1.018 ± 0.025 | 0.466 ± 0.018 | 0.375 | 0.393 ± 0.041 |
| fedavg (AdaBN) | 0.298 ± 0.009 | 0.759 ± 0.003 | 0.462 ± 0.010 | 1.085 ± 0.015 | 0.473 ± 0.011 | 0.375 | 0.300 ± 0.007 |
| fedbn | 0.360 ± 0.015 | 0.757 ± 0.019 | 0.397 ± 0.020 | 0.981 ± 0.025 | 0.465 ± 0.027 | 0.375 | 0.412 ± 0.018 |
| fedbn (AdaBN) | 0.294 ± 0.004 | 0.761 ± 0.012 | 0.468 ± 0.011 | 1.099 ± 0.012 | 0.478 ± 0.013 | 0.375 | 0.298 ± 0.014 |
| fedavg_frozenbn | 0.379 ± 0.010 | 0.766 ± 0.006 | 0.387 ± 0.009 | 0.961 ± 0.023 | 0.453 ± 0.023 | 0.375 | 0.392 ± 0.021 |
| fedavg_frozenbn (AdaBN) | 0.248 ± 0.014 | 0.776 ± 0.019 | 0.528 ± 0.019 | 1.198 ± 0.028 | 0.624 ± 0.076 | 0.375 | 0.555 ± 0.117 |
| central | 0.321 ± 0.014 | 0.828 ± 0.007 | 0.507 ± 0.019 | 1.134 ± 0.029 | 0.523 ± 0.017 | 0.375 | 0.397 ± 0.046 |
| central (AdaBN) | 0.248 ± 0.021 | 0.809 ± 0.002 | 0.562 ± 0.019 | 1.244 ± 0.034 | 0.571 ± 0.021 | 0.375 | 0.396 ± 0.013 |

EM prior closer to the true prior than the training prior: 62 of 120 (method, dataset, seed) cases.
- fedavg: 7 of 15
- fedavg (AdaBN): 10 of 15
- fedbn: 7 of 15
- fedbn (AdaBN): 15 of 15
- fedavg_frozenbn: 8 of 15
- fedavg_frozenbn (AdaBN): 2 of 15
- central: 7 of 15
- central (AdaBN): 6 of 15

## Group sizes per dataset (all images)

| Dataset | Images | Groups | Min | Median | Max | Test groups |
|---|---|---|---|---|---|---|
| BD5 | 2664 | 329 | 1 | 2 | 217 | 47 |
| Dhan-Shomadhan | 884 | 749 | 1 | 1 | 7 | 115 |
| Hasan B&F | 1130 | 198 | 1 | 4 | 53 | 32 |
| RiceLeafBD | 1427 | 919 | 1 | 1 | 94 | 147 |
| Sethy | 4794 | 255 | 4 | 12 | 166 | 38 |

## LOCO per-class F1 (standard labels, mean over seeds)

| Held out | Class | central | fedbn | fedavg_frozenbn | fedavg |
|---|---|---|---|---|---|
| BD5 | Healthy | 0.140 | 0.468 | 0.175 | 0.485 |
| BD5 | Blast | 0.357 | 0.193 | 0.093 | 0.150 |
| BD5 | Tungro | 0.499 | 0.379 | 0.755 | 0.393 |
| BD5 | SheathBlight | 0.271 | 0.492 | 0.369 | 0.471 |
| Dhan-Shomadhan | BrownSpot | 0.145 | 0.096 | 0.136 | 0.086 |
| Dhan-Shomadhan | Blast | 0.149 | 0.321 | 0.144 | 0.364 |
| Dhan-Shomadhan | Tungro | 0.706 | 0.651 | 0.641 | 0.660 |
| Dhan-Shomadhan | SheathBlight | 0.245 | 0.249 | 0.189 | 0.212 |
| Hasan B&F | Healthy | 0.321 | 0.509 | 0.796 | 0.597 |
| Hasan B&F | BLB | 0.103 | 0.215 | 0.327 | 0.211 |
| Hasan B&F | BrownSpot | 0.483 | 0.338 | 0.320 | 0.321 |
| Hasan B&F | Blast | 0.096 | 0.222 | 0.238 | 0.156 |
| Hasan B&F | SheathBlight | 0.030 | 0.332 | 0.137 | 0.292 |
| RiceLeafBD | Healthy | 0.714 | 0.420 | 0.739 | 0.529 |
| RiceLeafBD | BLB | 0.186 | 0.337 | 0.475 | 0.376 |
| RiceLeafBD | BrownSpot | 0.493 | 0.518 | 0.649 | 0.412 |
| RiceLeafBD | Tungro | 0.344 | 0.434 | 0.692 | 0.494 |
| Sethy | BLB | 0.532 | 0.210 | 0.318 | 0.156 |
| Sethy | BrownSpot | 0.687 | 0.669 | 0.821 | 0.681 |
| Sethy | Blast | 0.136 | 0.196 | 0.213 | 0.227 |
| Sethy | Tungro | 0.567 | 0.675 | 0.574 | 0.620 |
