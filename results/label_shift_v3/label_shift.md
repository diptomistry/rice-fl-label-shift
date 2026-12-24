# Label-shift decomposition of LODO (v3 split, all images of the held-out dataset)

No retraining. Logits were recomputed from the saved Kaggle checkpoints. 95% CI: paired bootstrap over groups, 1,000 resamples. The EM prior is estimated once on the full held-out set, not per resample.

| held out | images / groups | (1) standard | (2) oracle label set | (3) EM prior-corrected | (2)-(1) | (3)-(1) | in_dataset - (1) | share of gap from label set |
|---|---|---|---|---|---|---|---|---|
| bd5 | 2664 / 329 | 0.3147 [0.2612, 0.3479] | 0.3684 [0.3085, 0.4049] | 0.3138 [0.2579, 0.3500] | 0.0538 [0.0374, 0.0694] | -0.0009 [-0.0239, 0.0234] | 0.6358 | 8.5% |
| dhan_shomadhan | 884 / 749 | 0.3631 [0.3306, 0.3908] | 0.3802 [0.3465, 0.4111] | 0.3617 [0.3311, 0.3922] | 0.0171 [0.0013, 0.0338] | -0.0014 [-0.0226, 0.0215] | 0.2943 | 5.8% |
| hasan_bf | 1130 / 198 | 0.1598 [0.1167, 0.1942] | 0.2170 [0.1721, 0.2541] | 0.1508 [0.1031, 0.1848] | 0.0572 [0.0342, 0.0817] | -0.0090 [-0.0265, 0.0085] | 0.4060 | 14.1% |
| riceleafbd | 1427 / 919 | 0.3717 [0.3275, 0.4171] | 0.4338 [0.3877, 0.4821] | 0.2755 [0.2336, 0.3202] | 0.0621 [0.0459, 0.0802] | -0.0962 [-0.1187, -0.0703] | 0.5157 | 12.0% |
| sethy | 4794 / 255 | 0.4711 [0.4305, 0.5074] | 0.4808 [0.4405, 0.5181] | 0.4320 [0.3815, 0.4797] | 0.0098 [0.0031, 0.0176] | -0.0391 [-0.0669, -0.0045] | 0.4537 | 2.2% |
| **mean** | | 0.3361 | 0.3760 | 0.3067 | 0.0400 | -0.0293 | 0.4611 | 8.7% |

## Priors

TV = total-variation distance to the true held-out prior. Lower is closer.

| held out | TV training prior | TV EM estimate | true | EM estimate | EM iterations |
|---|---|---|---|---|---|
| bd5 | 0.512 | 0.383 | {"Healthy": 0.31, "BLB": 0.0, "BrownSpot": 0.0, "Blast": 0.27, "Tungro": 0.185, "SheathBlight": 0.234} | {"Healthy": 0.0, "BLB": 0.053, "BrownSpot": 0.017, "Blast": 0.545, "Tungro": 0.113, "SheathBlight": 0.272} | 32 |
| dhan_shomadhan | 0.337 | 0.241 | {"Healthy": 0.0, "BLB": 0.0, "BrownSpot": 0.157, "Blast": 0.303, "Tungro": 0.219, "SheathBlight": 0.32} | {"Healthy": 0.084, "BLB": 0.068, "BrownSpot": 0.035, "Blast": 0.184, "Tungro": 0.289, "SheathBlight": 0.341} | 26 |
| hasan_bf | 0.260 | 0.581 | {"Healthy": 0.136, "BLB": 0.158, "BrownSpot": 0.23, "Blast": 0.239, "Tungro": 0.0, "SheathBlight": 0.236} | {"Healthy": 0.168, "BLB": 0.133, "BrownSpot": 0.144, "Blast": 0.001, "Tungro": 0.55, "SheathBlight": 0.004} | 81 |
| riceleafbd | 0.366 | 0.445 | {"Healthy": 0.177, "BLB": 0.234, "BrownSpot": 0.243, "Blast": 0.0, "Tungro": 0.346, "SheathBlight": 0.0} | {"Healthy": 0.046, "BLB": 0.226, "BrownSpot": 0.489, "Blast": 0.062, "Tungro": 0.04, "SheathBlight": 0.137} | 35 |
| sethy | 0.398 | 0.320 | {"Healthy": 0.0, "BLB": 0.277, "BrownSpot": 0.25, "Blast": 0.2, "Tungro": 0.273, "SheathBlight": 0.0} | {"Healthy": 0.0, "BLB": 0.437, "BrownSpot": 0.408, "Blast": 0.0, "Tungro": 0.153, "SheathBlight": 0.002} | 37 |

## Per-class F1

| held out | standard | oracle | EM |
|---|---|---|---|
| bd5 | {"Healthy": 0.012, "Blast": 0.399, "Tungro": 0.551, "SheathBlight": 0.297} | {"Healthy": 0.012, "Blast": 0.458, "Tungro": 0.586, "SheathBlight": 0.418} | {"Healthy": 0.0, "Blast": 0.43, "Tungro": 0.439, "SheathBlight": 0.386} |
| dhan_shomadhan | {"BrownSpot": 0.137, "Blast": 0.328, "Tungro": 0.665, "SheathBlight": 0.322} | {"BrownSpot": 0.174, "Blast": 0.343, "Tungro": 0.594, "SheathBlight": 0.409} | {"BrownSpot": 0.099, "Blast": 0.276, "Tungro": 0.627, "SheathBlight": 0.446} |
| hasan_bf | {"Healthy": 0.285, "BLB": 0.067, "BrownSpot": 0.365, "Blast": 0.07, "SheathBlight": 0.013} | {"Healthy": 0.227, "BLB": 0.292, "BrownSpot": 0.453, "Blast": 0.102, "SheathBlight": 0.012} | {"Healthy": 0.351, "BLB": 0.031, "BrownSpot": 0.372, "Blast": 0.0, "SheathBlight": 0.0} |
| riceleafbd | {"Healthy": 0.428, "BLB": 0.199, "BrownSpot": 0.579, "Tungro": 0.281} | {"Healthy": 0.427, "BLB": 0.353, "BrownSpot": 0.6, "Tungro": 0.356} | {"Healthy": 0.201, "BLB": 0.228, "BrownSpot": 0.536, "Tungro": 0.137} |
| sethy | {"BLB": 0.547, "BrownSpot": 0.708, "Blast": 0.04, "Tungro": 0.589} | {"BLB": 0.583, "BrownSpot": 0.705, "Blast": 0.049, "Tungro": 0.586} | {"BLB": 0.586, "BrownSpot": 0.677, "Blast": 0.0, "Tungro": 0.465} |
