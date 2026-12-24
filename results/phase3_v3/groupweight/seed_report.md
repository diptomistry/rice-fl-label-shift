# Federated results over training seeds

v3 split. Macro-F1 after the last round. `±` is the standard deviation over training seeds (n-1); a value without `±` has one seed.
Differences are A minus B with the same seed. The CI is the paired bootstrap over test groups for one seed at a time.

Folders: `../results/fl_out_fl_groupweight`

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
| fedavg | 1 | 0.567 | 0.325 | 0.323 | 0.364 | 0.508 | 0.417 |
| fedbn | 1 | 0.329 | 0.344 | 0.261 | 0.374 | 0.485 | 0.359 |
| fedavg (AdaBN) | 1 | 0.343 | 0.275 | 0.237 | 0.358 | 0.449 | 0.332 |
| fedbn (AdaBN) | 1 | 0.320 | 0.307 | 0.248 | 0.343 | 0.488 | 0.341 |
| fedavg_frozenbn | 1 | 0.380 | 0.250 | 0.347 | 0.609 | 0.516 | 0.420 |
| fedavg_frozenbn (AdaBN) | 1 | 0.278 | 0.248 | 0.223 | 0.248 | 0.327 | 0.265 |

## Leave one client out (LOCO), oracle

| method | seeds | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MEAN |
|---|---|---|---|---|---|---|---|
| fedavg | 1 | 0.575 | 0.359 | 0.344 | 0.416 | 0.539 | 0.447 |
| fedbn | 1 | 0.330 | 0.370 | 0.296 | 0.419 | 0.508 | 0.385 |
| fedavg (AdaBN) | 1 | 0.370 | 0.308 | 0.278 | 0.442 | 0.504 | 0.380 |
| fedbn (AdaBN) | 1 | 0.350 | 0.338 | 0.273 | 0.435 | 0.523 | 0.384 |
| fedavg_frozenbn | 1 | 0.390 | 0.269 | 0.372 | 0.666 | 0.518 | 0.443 |
| fedavg_frozenbn (AdaBN) | 1 | 0.390 | 0.272 | 0.220 | 0.328 | 0.353 | 0.313 |

## Leave one client out (LOCO), em

| method | seeds | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MEAN |
|---|---|---|---|---|---|---|---|
| fedavg | 1 | 0.556 | 0.358 | 0.288 | 0.324 | 0.469 | 0.399 |
| fedbn | 1 | 0.126 | 0.390 | 0.221 | 0.310 | 0.372 | 0.284 |
| fedavg (AdaBN) | 1 | 0.340 | 0.297 | 0.226 | 0.362 | 0.447 | 0.334 |
| fedbn (AdaBN) | 1 | 0.319 | 0.331 | 0.236 | 0.351 | 0.478 | 0.343 |
| fedavg_frozenbn | 1 | 0.296 | 0.293 | 0.350 | 0.604 | 0.431 | 0.395 |
| fedavg_frozenbn (AdaBN) | 1 | 0.225 | 0.250 | 0.198 | 0.188 | 0.234 | 0.219 |

## Leave one client out (LOCO), standard: paired differences of the mean

| A − B | mean ± sd | A higher in | each seed: difference [95% CI over test groups] |
|---|---|---|---|
| fedbn − fedavg | -0.059 | 0 of 1 | s0: -0.0588 [-0.0744,-0.0416] |
| fedavg_frozenbn − fedavg | +0.003 | 1 of 1 | s0: +0.0030 [-0.0132,+0.0207] |
| fedavg_frozenbn − fedbn | +0.062 | 1 of 1 | s0: +0.0618 [+0.0457,+0.0801] |
| fedavg (AdaBN) − fedavg | -0.085 | 0 of 1 | s0: -0.0853 [-0.1064,-0.0657] |
| fedbn (AdaBN) − fedbn | -0.018 | 0 of 1 | s0: -0.0175 [-0.0379,+0.0000] |
| fedavg_frozenbn (AdaBN) − fedavg_frozenbn | -0.156 | 0 of 1 | s0: -0.1557 [-0.1786,-0.1351] |

### Per test set, standard: mean ± sd of the difference (seeds whose CI is above 0 / below 0)

| A − B | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy |
|---|---|---|---|---|---|
| fedbn − fedavg | -0.238 (0/1) | +0.019 (0/0) | -0.062 (0/1) | +0.011 (0/0) | -0.023 (0/0) |
| fedavg_frozenbn − fedavg | -0.187 (0/1) | -0.075 (0/1) | +0.024 (0/0) | +0.246 (1/0) | +0.007 (0/0) |
| fedavg_frozenbn − fedbn | +0.051 (1/0) | -0.094 (0/1) | +0.086 (1/0) | +0.235 (1/0) | +0.031 (0/0) |
| fedavg (AdaBN) − fedavg | -0.225 (0/1) | -0.050 (0/1) | -0.086 (0/1) | -0.006 (0/0) | -0.060 (0/1) |
| fedbn (AdaBN) − fedbn | -0.009 (0/0) | -0.037 (0/1) | -0.014 (0/0) | -0.031 (0/0) | +0.003 (0/0) |
| fedavg_frozenbn (AdaBN) − fedavg_frozenbn | -0.102 (0/1) | -0.002 (0/0) | -0.124 (0/1) | -0.361 (0/1) | -0.189 (0/1) |

## Leave one client out (LOCO), oracle: paired differences of the mean

| A − B | mean ± sd | A higher in | each seed: difference [95% CI over test groups] |
|---|---|---|---|
| fedbn − fedavg | -0.062 | 0 of 1 | s0: -0.0620 [-0.0782,-0.0455] |
| fedavg_frozenbn − fedavg | -0.004 | 0 of 1 | s0: -0.0036 [-0.0220,+0.0146] |
| fedavg_frozenbn − fedbn | +0.058 | 1 of 1 | s0: +0.0583 [+0.0402,+0.0773] |
| fedavg (AdaBN) − fedavg | -0.066 | 0 of 1 | s0: -0.0662 [-0.0871,-0.0471] |
| fedbn (AdaBN) − fedbn | -0.001 | 0 of 1 | s0: -0.0010 [-0.0225,+0.0177] |
| fedavg_frozenbn (AdaBN) − fedavg_frozenbn | -0.130 | 0 of 1 | s0: -0.1303 [-0.1518,-0.1095] |

### Per test set, oracle: mean ± sd of the difference (seeds whose CI is above 0 / below 0)

| A − B | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy |
|---|---|---|---|---|---|
| fedbn − fedavg | -0.245 (0/1) | +0.011 (0/0) | -0.048 (0/1) | +0.003 (0/0) | -0.031 (0/0) |
| fedavg_frozenbn − fedavg | -0.185 (0/1) | -0.090 (0/1) | +0.028 (0/0) | +0.249 (1/0) | -0.020 (0/0) |
| fedavg_frozenbn − fedbn | +0.060 (1/0) | -0.101 (0/1) | +0.076 (1/0) | +0.246 (1/0) | +0.010 (0/0) |
| fedavg (AdaBN) − fedavg | -0.205 (0/1) | -0.051 (0/1) | -0.066 (0/1) | +0.025 (0/0) | -0.034 (0/1) |
| fedbn (AdaBN) − fedbn | +0.020 (0/0) | -0.032 (0/0) | -0.023 (0/0) | +0.015 (0/0) | +0.015 (0/0) |
| fedavg_frozenbn (AdaBN) − fedavg_frozenbn | +0.000 (0/0) | +0.003 (0/0) | -0.152 (0/1) | -0.338 (0/1) | -0.165 (0/1) |

## Seeds not available

- loco fedavg held out bd5: no seed 1, 2
- loco fedavg held out dhan_shomadhan: no seed 1, 2
- loco fedavg held out hasan_bf: no seed 1, 2
- loco fedavg held out riceleafbd: no seed 1, 2
- loco fedavg held out sethy: no seed 1, 2
- loco fedavg_frozenbn held out bd5: no seed 1, 2
- loco fedavg_frozenbn held out dhan_shomadhan: no seed 1, 2
- loco fedavg_frozenbn held out hasan_bf: no seed 1, 2
- loco fedavg_frozenbn held out riceleafbd: no seed 1, 2
- loco fedavg_frozenbn held out sethy: no seed 1, 2
- loco fedbn held out bd5: no seed 1, 2
- loco fedbn held out dhan_shomadhan: no seed 1, 2
- loco fedbn held out hasan_bf: no seed 1, 2
- loco fedbn held out riceleafbd: no seed 1, 2
- loco fedbn held out sethy: no seed 1, 2
