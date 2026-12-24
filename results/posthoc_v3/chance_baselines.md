# Chance baselines (mock review 2e)

Expected macro-F1 of predictors that ignore the image, scored like the models: classes present in the test set and predictable by the model.
Random columns: mean over 1,000 random draws (seed 0). Training prior: the training class prior of the model (own client, pooled five, or pooled four).
Train majority: always the most frequent training class. Test majority: always the most frequent test class (uses test labels; reference only).

## in_dataset / local

| Test set | Images | Scored classes | 1/K | Uniform (model classes) | Uniform (test classes) | Training-prior random | Train majority | Test majority |
|---|---|---|---|---|---|---|---|---|
| BD5 | 393 | 4 | 0.250 | 0.246 | 0.247 | 0.249 | 0.117 (Healthy) | 0.117 (Healthy) |
| Dhan-Shomadhan | 132 | 4 | 0.250 | 0.245 | 0.244 | 0.248 | 0.121 (SheathBlight) | 0.121 (SheathBlight) |
| Hasan B&F | 185 | 5 | 0.200 | 0.191 | 0.191 | 0.192 | 0.061 (SheathBlight) | 0.104 (BrownSpot) |
| RiceLeafBD | 195 | 4 | 0.250 | 0.247 | 0.246 | 0.247 | 0.113 (Tungro) | 0.113 (Tungro) |
| Sethy | 751 | 4 | 0.250 | 0.247 | 0.248 | 0.248 | 0.099 (BLB) | 0.121 (Tungro) |
| Mean | | | 0.240 | 0.235 | 0.235 | 0.237 | 0.102 | 0.115 |

## in_federation (shared model)

| Test set | Images | Scored classes | 1/K | Uniform (model classes) | Uniform (test classes) | Training-prior random | Train majority | Test majority |
|---|---|---|---|---|---|---|---|---|
| BD5 | 393 | 4 | 0.250 | 0.198 | 0.249 | 0.187 | 0.077 (Tungro) | 0.117 (Healthy) |
| Dhan-Shomadhan | 132 | 4 | 0.250 | 0.196 | 0.242 | 0.195 | 0.087 (Tungro) | 0.121 (SheathBlight) |
| Hasan B&F | 185 | 5 | 0.200 | 0.174 | 0.191 | 0.168 | 0.000 (Tungro) | 0.104 (BrownSpot) |
| RiceLeafBD | 195 | 4 | 0.250 | 0.199 | 0.247 | 0.202 | 0.113 (Tungro) | 0.113 (Tungro) |
| Sethy | 751 | 4 | 0.250 | 0.198 | 0.247 | 0.216 | 0.121 (Tungro) | 0.121 (Tungro) |
| Mean | | | 0.240 | 0.193 | 0.235 | 0.194 | 0.080 | 0.115 |

## loco / lodo (whole dataset)

| Test set | Images | Scored classes | 1/K | Uniform (model classes) | Uniform (test classes) | Training-prior random | Train majority | Test majority |
|---|---|---|---|---|---|---|---|---|
| BD5 | 2664 | 4 | 0.250 | 0.198 | 0.248 | 0.154 | 0.000 (BrownSpot) | 0.118 (Healthy) |
| Dhan-Shomadhan | 884 | 4 | 0.250 | 0.196 | 0.244 | 0.193 | 0.090 (Tungro) | 0.121 (SheathBlight) |
| Hasan B&F | 1130 | 5 | 0.200 | 0.179 | 0.198 | 0.168 | 0.000 (Tungro) | 0.077 (Blast) |
| RiceLeafBD | 1427 | 4 | 0.250 | 0.197 | 0.247 | 0.193 | 0.000 (Blast) | 0.129 (Tungro) |
| Sethy | 4794 | 4 | 0.250 | 0.199 | 0.249 | 0.181 | 0.083 (Blast) | 0.108 (BLB) |
| Mean | | | 0.240 | 0.194 | 0.237 | 0.178 | 0.035 | 0.111 |

