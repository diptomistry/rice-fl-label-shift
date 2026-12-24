# Optimizer steps and communication (mock review 2f)

Batch size 32; the last partial batch of each client counts as a step. Federated: sum over clients of ceil(n_k/32) per round;
centralised: ceil(N/32) per epoch. Communication: comm_MB_round from results_fl.csv (upload + download of the shared float tensors, all clients).

| Setting | Held out | Method | Clients | Train images | Steps per round | Steps total | MB per round |
|---|---|---|---|---|---|---|---|
| infed |  | central | 5 | 7574 | 237 | 23700 | 0.0 |
| infed |  | fedavg | 5 | 7574 | 239 | 23900 | 90.6 |
| infed |  | fedavg+gn | 5 | 7574 | 239 | 23900 | 89.3 |
| infed |  | fedavg_frozenbn | 5 | 7574 | 239 | 23900 | 89.3 |
| infed |  | fedbn | 5 | 7574 | 239 | 23900 | 87.9 |
| infed |  | fedprox mu=0.01 | 5 | 7574 | 239 | 23900 | 90.6 |
| infed |  | local | 5 | 7574 | 239 | 23900 | 0.0 |
| infed |  | scaffold | 5 | 7574 | 239 | 23900 | 179.9 |
| loco | BD5 | central | 4 | 5715 | 179 | 17900 | 0.0 |
| loco | BD5 | fedavg | 4 | 5715 | 180 | 18000 | 72.5 |
| loco | BD5 | fedavg_frozenbn | 4 | 5715 | 180 | 18000 | 71.4 |
| loco | BD5 | fedbn | 4 | 5715 | 180 | 18000 | 70.3 |
| loco | Dhan-Shomadhan | central | 4 | 6954 | 218 | 21800 | 0.0 |
| loco | Dhan-Shomadhan | fedavg | 4 | 6954 | 219 | 21900 | 72.5 |
| loco | Dhan-Shomadhan | fedavg_frozenbn | 4 | 6954 | 219 | 21900 | 71.4 |
| loco | Dhan-Shomadhan | fedbn | 4 | 6954 | 219 | 21900 | 70.3 |
| loco | Hasan B&F | central | 4 | 6775 | 212 | 21200 | 0.0 |
| loco | Hasan B&F | fedavg | 4 | 6775 | 214 | 21400 | 72.5 |
| loco | Hasan B&F | fedavg_frozenbn | 4 | 6775 | 214 | 21400 | 71.4 |
| loco | Hasan B&F | fedbn | 4 | 6775 | 214 | 21400 | 70.3 |
| loco | RiceLeafBD | central | 4 | 6537 | 205 | 20500 | 0.0 |
| loco | RiceLeafBD | fedavg | 4 | 6537 | 206 | 20600 | 72.5 |
| loco | RiceLeafBD | fedavg_frozenbn | 4 | 6537 | 206 | 20600 | 71.4 |
| loco | RiceLeafBD | fedbn | 4 | 6537 | 206 | 20600 | 70.3 |
| loco | Sethy | central | 4 | 4315 | 135 | 13500 | 0.0 |
| loco | Sethy | fedavg | 4 | 4315 | 137 | 13700 | 72.5 |
| loco | Sethy | fedavg_frozenbn | 4 | 4315 | 137 | 13700 | 71.4 |
| loco | Sethy | fedbn | 4 | 4315 | 137 | 13700 | 70.3 |

## Group sizes (images per group), all images

| Dataset | Class | Images | Groups | Min | Median | Max | Largest share |
|---|---|---|---|---|---|---|---|
| BD5 | Blast | 720 | 18 | 5 | 18.5 | 217 | 0.301 |
| BD5 | Healthy | 827 | 83 | 1 | 5 | 53 | 0.064 |
| BD5 | SheathBlight | 623 | 166 | 1 | 1 | 36 | 0.058 |
| BD5 | Tungro | 494 | 62 | 1 | 2 | 63 | 0.128 |
| Dhan-Shomadhan | Blast | 268 | 222 | 1 | 1 | 4 | 0.015 |
| Dhan-Shomadhan | BrownSpot | 139 | 121 | 1 | 1 | 5 | 0.036 |
| Dhan-Shomadhan | SheathBlight | 283 | 253 | 1 | 1 | 3 | 0.011 |
| Dhan-Shomadhan | Tungro | 194 | 153 | 1 | 1 | 7 | 0.036 |
| Hasan B&F | BLB | 179 | 38 | 1 | 2 | 19 | 0.106 |
| Hasan B&F | Blast | 270 | 48 | 1 | 4 | 25 | 0.093 |
| Hasan B&F | BrownSpot | 260 | 31 | 1 | 4 | 53 | 0.204 |
| Hasan B&F | Healthy | 154 | 42 | 1 | 2 | 13 | 0.084 |
| Hasan B&F | SheathBlight | 267 | 39 | 1 | 5 | 28 | 0.105 |
| RiceLeafBD | BLB | 334 | 280 | 1 | 1 | 4 | 0.012 |
| RiceLeafBD | BrownSpot | 347 | 284 | 1 | 1 | 21 | 0.061 |
| RiceLeafBD | Healthy | 252 | 98 | 1 | 1 | 23 | 0.091 |
| RiceLeafBD | Tungro | 494 | 257 | 1 | 1 | 94 | 0.190 |
| Sethy | BLB | 1326 | 62 | 6 | 24 | 102 | 0.077 |
| Sethy | Blast | 960 | 68 | 12 | 12 | 48 | 0.050 |
| Sethy | BrownSpot | 1200 | 89 | 6 | 12 | 36 | 0.030 |
| Sethy | Tungro | 1308 | 36 | 4 | 28 | 166 | 0.127 |

## Group sizes, test split

| Dataset | Class | Images | Groups | Min | Median | Max |
|---|---|---|---|---|---|---|
| BD5 | Blast | 108 | 5 | 5 | 19 | 37 |
| BD5 | Healthy | 120 | 14 | 2 | 6 | 24 |
| BD5 | SheathBlight | 93 | 25 | 1 | 1 | 25 |
| BD5 | Tungro | 72 | 3 | 23 | 24 | 25 |
| Dhan-Shomadhan | Blast | 41 | 35 | 1 | 1 | 2 |
| Dhan-Shomadhan | BrownSpot | 21 | 19 | 1 | 1 | 2 |
| Dhan-Shomadhan | SheathBlight | 42 | 38 | 1 | 1 | 2 |
| Dhan-Shomadhan | Tungro | 28 | 23 | 1 | 1 | 2 |
| Hasan B&F | BLB | 19 | 6 | 1 | 2 | 7 |
| Hasan B&F | Blast | 38 | 8 | 1 | 4 | 11 |
| Hasan B&F | BrownSpot | 65 | 6 | 1 | 3 | 53 |
| Hasan B&F | Healthy | 30 | 6 | 1 | 2 | 12 |
| Hasan B&F | SheathBlight | 33 | 6 | 1 | 4.5 | 11 |
| RiceLeafBD | BLB | 50 | 41 | 1 | 1 | 3 |
| RiceLeafBD | BrownSpot | 52 | 44 | 1 | 1 | 4 |
| RiceLeafBD | Healthy | 36 | 19 | 1 | 1 | 5 |
| RiceLeafBD | Tungro | 57 | 43 | 1 | 1 | 4 |
| Sethy | BLB | 186 | 10 | 6 | 12 | 36 |
| Sethy | Blast | 144 | 11 | 12 | 12 | 24 |
| Sethy | BrownSpot | 180 | 12 | 12 | 12 | 36 |
| Sethy | Tungro | 241 | 5 | 19 | 28 | 138 |
