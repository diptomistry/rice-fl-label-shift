# Federated results over training seeds

v3 split. Macro-F1 after the last round. `±` is the standard deviation over training seeds (n-1); a value without `±` has one seed.
Differences are A minus B with the same seed. The CI is the paired bootstrap over test groups for one seed at a time.

Folders: `results/fl_out_fl_groupweight`, `results/fl_v3_groupweight_seeds/s1/fl_out`, `results/fl_v3_groupweight_seeds/s2/fl_out`

## In federation, standard

| method | seeds | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MEAN |
|---|---|---|---|---|---|---|---|
| fedavg | 3 | 0.606 ± 0.058 | 0.619 ± 0.053 | 0.597 ± 0.033 | 0.880 ± 0.009 | 0.778 ± 0.040 | 0.696 ± 0.030 |
| fedbn | 3 | 0.975 ± 0.006 | 0.755 ± 0.037 | 0.684 ± 0.021 | 0.925 ± 0.021 | 0.905 ± 0.031 | 0.849 ± 0.008 |

## In federation, oracle

| method | seeds | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MEAN |
|---|---|---|---|---|---|---|---|
| fedavg | 3 | 0.621 ± 0.046 | 0.665 ± 0.054 | 0.646 ± 0.041 | 0.910 ± 0.012 | 0.871 ± 0.011 | 0.743 ± 0.027 |
| fedbn | 3 | 0.982 ± 0.001 | 0.808 ± 0.017 | 0.711 ± 0.027 | 0.948 ± 0.005 | 0.969 ± 0.014 | 0.884 ± 0.002 |

## In federation, em

| method | seeds | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MEAN |
|---|---|---|---|---|---|---|---|
| fedavg | 3 | 0.511 ± 0.040 | 0.533 ± 0.105 | 0.565 ± 0.055 | 0.898 ± 0.024 | 0.739 ± 0.043 | 0.649 ± 0.042 |
| fedbn | 3 | 0.984 ± 0.003 | 0.735 ± 0.045 | 0.696 ± 0.023 | 0.944 ± 0.011 | 0.924 ± 0.027 | 0.857 ± 0.011 |

## In federation, standard: paired differences of the mean

| A − B | mean ± sd | A higher in | each seed: difference [95% CI over test groups] |
|---|---|---|---|
| fedbn − fedavg | +0.153 ± 0.037 | 3 of 3 | s0: +0.1573 [+0.1154,+0.2006]; s1: +0.1134 [+0.0800,+0.1470]; s2: +0.1878 [+0.1448,+0.2309] |

### Per test set, standard: mean ± sd of the difference (seeds whose CI is above 0 / below 0)

| A − B | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy |
|---|---|---|---|---|---|
| fedbn − fedavg | +0.369 ± 0.051 (3/0) | +0.136 ± 0.071 (2/0) | +0.086 ± 0.014 (0/0) | +0.045 ± 0.012 (2/0) | +0.127 ± 0.066 (2/0) |

## In federation, oracle: paired differences of the mean

| A − B | mean ± sd | A higher in | each seed: difference [95% CI over test groups] |
|---|---|---|---|
| fedbn − fedavg | +0.141 ± 0.027 | 3 of 3 | s0: +0.1491 [+0.1116,+0.1962]; s1: +0.1104 [+0.0692,+0.1455]; s2: +0.1632 [+0.1193,+0.2073] |

### Per test set, oracle: mean ± sd of the difference (seeds whose CI is above 0 / below 0)

| A − B | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy |
|---|---|---|---|---|---|
| fedbn − fedavg | +0.361 ± 0.046 (3/0) | +0.143 ± 0.070 (2/0) | +0.065 ± 0.017 (0/0) | +0.038 ± 0.011 (3/0) | +0.097 ± 0.024 (3/0) |

## Leave one client out (LOCO), standard

| method | seeds | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MEAN |
|---|---|---|---|---|---|---|---|
| fedavg | 3 | 0.489 ± 0.089 | 0.343 ± 0.031 | 0.300 ± 0.022 | 0.446 ± 0.072 | 0.463 ± 0.052 | 0.408 ± 0.016 |
| fedbn | 3 | 0.408 ± 0.071 | 0.307 ± 0.033 | 0.259 ± 0.015 | 0.472 ± 0.088 | 0.428 ± 0.057 | 0.375 ± 0.017 |
| fedavg (AdaBN) | 3 | 0.342 ± 0.006 | 0.315 ± 0.041 | 0.239 ± 0.004 | 0.379 ± 0.023 | 0.441 ± 0.017 | 0.343 ± 0.009 |
| fedbn (AdaBN) | 3 | 0.311 ± 0.023 | 0.321 ± 0.019 | 0.238 ± 0.013 | 0.387 ± 0.050 | 0.458 ± 0.027 | 0.343 ± 0.006 |
| fedavg_frozenbn | 3 | 0.374 ± 0.015 | 0.266 ± 0.014 | 0.345 ± 0.010 | 0.586 ± 0.029 | 0.529 ± 0.022 | 0.420 ± 0.007 |
| fedavg_frozenbn (AdaBN) | 3 | 0.278 ± 0.052 | 0.265 ± 0.026 | 0.207 ± 0.014 | 0.236 ± 0.037 | 0.305 ± 0.040 | 0.258 ± 0.015 |

## Leave one client out (LOCO), oracle

| method | seeds | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MEAN |
|---|---|---|---|---|---|---|---|
| fedavg | 3 | 0.498 ± 0.087 | 0.372 ± 0.039 | 0.334 ± 0.012 | 0.485 ± 0.060 | 0.504 ± 0.038 | 0.438 ± 0.020 |
| fedbn | 3 | 0.411 ± 0.072 | 0.332 ± 0.034 | 0.292 ± 0.005 | 0.499 ± 0.074 | 0.456 ± 0.057 | 0.398 ± 0.012 |
| fedavg (AdaBN) | 3 | 0.372 ± 0.005 | 0.348 ± 0.044 | 0.273 ± 0.009 | 0.472 ± 0.031 | 0.492 ± 0.024 | 0.392 ± 0.010 |
| fedbn (AdaBN) | 3 | 0.332 ± 0.022 | 0.349 ± 0.016 | 0.259 ± 0.022 | 0.470 ± 0.047 | 0.502 ± 0.020 | 0.382 ± 0.006 |
| fedavg_frozenbn | 3 | 0.391 ± 0.008 | 0.284 ± 0.015 | 0.379 ± 0.016 | 0.652 ± 0.016 | 0.541 ± 0.024 | 0.449 ± 0.009 |
| fedavg_frozenbn (AdaBN) | 3 | 0.326 ± 0.071 | 0.310 ± 0.044 | 0.212 ± 0.008 | 0.343 ± 0.045 | 0.385 ± 0.063 | 0.315 ± 0.023 |

## Leave one client out (LOCO), em

| method | seeds | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MEAN |
|---|---|---|---|---|---|---|---|
| fedavg | 3 | 0.437 ± 0.166 | 0.341 ± 0.045 | 0.251 ± 0.033 | 0.412 ± 0.084 | 0.409 ± 0.065 | 0.370 ± 0.041 |
| fedbn | 3 | 0.213 ± 0.075 | 0.340 ± 0.046 | 0.213 ± 0.030 | 0.416 ± 0.118 | 0.362 ± 0.037 | 0.309 ± 0.022 |
| fedavg (AdaBN) | 3 | 0.338 ± 0.005 | 0.337 ± 0.047 | 0.226 ± 0.008 | 0.384 ± 0.034 | 0.434 ± 0.016 | 0.344 ± 0.008 |
| fedbn (AdaBN) | 3 | 0.304 ± 0.019 | 0.342 ± 0.023 | 0.235 ± 0.012 | 0.388 ± 0.041 | 0.453 ± 0.022 | 0.344 ± 0.002 |
| fedavg_frozenbn | 3 | 0.267 ± 0.068 | 0.297 ± 0.005 | 0.347 ± 0.006 | 0.571 ± 0.048 | 0.483 ± 0.047 | 0.393 ± 0.002 |
| fedavg_frozenbn (AdaBN) | 3 | 0.207 ± 0.047 | 0.232 ± 0.057 | 0.158 ± 0.036 | 0.169 ± 0.057 | 0.201 ± 0.030 | 0.193 ± 0.024 |

## Leave one client out (LOCO), standard: paired differences of the mean

| A − B | mean ± sd | A higher in | each seed: difference [95% CI over test groups] |
|---|---|---|---|
| fedbn − fedavg | -0.033 ± 0.033 | 1 of 3 | s0: -0.0588 [-0.0744,-0.0416]; s1: -0.0449 [-0.0635,-0.0270]; s2: +0.0033 [-0.0124,+0.0189] |
| fedavg_frozenbn − fedavg | +0.012 ± 0.023 | 2 of 3 | s0: +0.0030 [-0.0132,+0.0207]; s1: -0.0048 [-0.0266,+0.0140]; s2: +0.0375 [+0.0182,+0.0580] |
| fedavg_frozenbn − fedbn | +0.045 ± 0.015 | 3 of 3 | s0: +0.0618 [+0.0457,+0.0801]; s1: +0.0401 [+0.0178,+0.0627]; s2: +0.0342 [+0.0137,+0.0562] |
| fedavg (AdaBN) − fedavg | -0.065 ± 0.022 | 0 of 3 | s0: -0.0853 [-0.1064,-0.0657]; s1: -0.0693 [-0.0907,-0.0510]; s2: -0.0409 [-0.0589,-0.0237] |
| fedbn (AdaBN) − fedbn | -0.032 ± 0.013 | 0 of 3 | s0: -0.0175 [-0.0379,+0.0000]; s1: -0.0348 [-0.0527,-0.0169]; s2: -0.0427 [-0.0616,-0.0255] |
| fedavg_frozenbn (AdaBN) − fedavg_frozenbn | -0.162 ± 0.009 | 0 of 3 | s0: -0.1557 [-0.1786,-0.1351]; s1: -0.1721 [-0.1950,-0.1483]; s2: -0.1578 [-0.1796,-0.1376] |

### Per test set, standard: mean ± sd of the difference (seeds whose CI is above 0 / below 0)

| A − B | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy |
|---|---|---|---|---|---|
| fedbn − fedavg | -0.081 ± 0.156 (1/2) | -0.037 ± 0.060 (0/2) | -0.041 ± 0.031 (0/2) | +0.026 ± 0.018 (1/0) | -0.035 ± 0.011 (0/2) |
| fedavg_frozenbn − fedavg | -0.115 ± 0.076 (0/2) | -0.077 ± 0.025 (0/3) | +0.045 ± 0.027 (1/0) | +0.140 ± 0.097 (3/0) | +0.067 ± 0.053 (2/0) |
| fedavg_frozenbn − fedbn | -0.034 ± 0.081 (1/1) | -0.040 ± 0.047 (0/1) | +0.086 ± 0.005 (3/0) | +0.114 ± 0.113 (2/0) | +0.101 ± 0.062 (2/0) |
| fedavg (AdaBN) − fedavg | -0.146 ± 0.085 (0/3) | -0.028 ± 0.020 (0/1) | -0.062 ± 0.022 (0/3) | -0.067 ± 0.059 (0/2) | -0.022 ± 0.037 (0/1) |
| fedbn (AdaBN) − fedbn | -0.096 ± 0.075 (0/2) | +0.015 ± 0.051 (1/1) | -0.021 ± 0.025 (0/1) | -0.086 ± 0.073 (0/2) | +0.030 ± 0.038 (1/0) |
| fedavg_frozenbn (AdaBN) − fedavg_frozenbn | -0.096 ± 0.067 (0/2) | -0.001 ± 0.023 (0/0) | -0.138 ± 0.018 (0/3) | -0.350 ± 0.057 (0/3) | -0.224 ± 0.035 (0/3) |

## Leave one client out (LOCO), oracle: paired differences of the mean

| A − B | mean ± sd | A higher in | each seed: difference [95% CI over test groups] |
|---|---|---|---|
| fedbn − fedavg | -0.040 ± 0.027 | 0 of 3 | s0: -0.0620 [-0.0782,-0.0455]; s1: -0.0489 [-0.0678,-0.0310]; s2: -0.0098 [-0.0254,+0.0051] |
| fedavg_frozenbn − fedavg | +0.011 ± 0.028 | 1 of 3 | s0: -0.0036 [-0.0220,+0.0146]; s1: -0.0071 [-0.0284,+0.0124]; s2: +0.0438 [+0.0252,+0.0632] |
| fedavg_frozenbn − fedbn | +0.051 ± 0.008 | 3 of 3 | s0: +0.0583 [+0.0402,+0.0773]; s1: +0.0418 [+0.0195,+0.0654]; s2: +0.0535 [+0.0327,+0.0750] |
| fedavg (AdaBN) − fedavg | -0.047 ± 0.025 | 0 of 3 | s0: -0.0662 [-0.0871,-0.0471]; s1: -0.0549 [-0.0774,-0.0353]; s2: -0.0190 [-0.0380,-0.0016] |
| fedbn (AdaBN) − fedbn | -0.016 ± 0.014 | 0 of 3 | s0: -0.0010 [-0.0225,+0.0177]; s1: -0.0275 [-0.0460,-0.0076]; s2: -0.0191 [-0.0371,-0.0019] |
| fedavg_frozenbn (AdaBN) − fedavg_frozenbn | -0.134 ± 0.016 | 0 of 3 | s0: -0.1303 [-0.1518,-0.1095]; s1: -0.1522 [-0.1747,-0.1273]; s2: -0.1203 [-0.1426,-0.0999] |

### Per test set, oracle: mean ± sd of the difference (seeds whose CI is above 0 / below 0)

| A − B | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy |
|---|---|---|---|---|---|
| fedbn − fedavg | -0.087 ± 0.154 (1/2) | -0.039 ± 0.051 (0/2) | -0.042 ± 0.007 (0/2) | +0.014 ± 0.018 (0/0) | -0.047 ± 0.019 (0/2) |
| fedavg_frozenbn − fedavg | -0.108 ± 0.083 (0/2) | -0.088 ± 0.043 (0/3) | +0.045 ± 0.027 (1/0) | +0.167 ± 0.075 (3/0) | +0.038 ± 0.051 (2/0) |
| fedavg_frozenbn − fedbn | -0.020 ± 0.074 (1/1) | -0.048 ± 0.049 (0/2) | +0.087 ± 0.022 (3/0) | +0.153 ± 0.089 (3/0) | +0.085 ± 0.068 (2/0) |
| fedavg (AdaBN) − fedavg | -0.126 ± 0.086 (0/2) | -0.024 ± 0.026 (0/1) | -0.060 ± 0.005 (0/3) | -0.012 ± 0.044 (0/1) | -0.011 ± 0.020 (0/1) |
| fedbn (AdaBN) − fedbn | -0.079 ± 0.086 (0/2) | +0.017 ± 0.042 (2/0) | -0.033 ± 0.017 (0/1) | -0.029 ± 0.074 (0/1) | +0.046 ± 0.038 (1/0) |
| fedavg_frozenbn (AdaBN) − fedavg_frozenbn | -0.064 ± 0.077 (0/2) | +0.026 ± 0.040 (1/0) | -0.168 ± 0.021 (0/3) | -0.309 ± 0.042 (0/3) | -0.157 ± 0.045 (0/3) |
