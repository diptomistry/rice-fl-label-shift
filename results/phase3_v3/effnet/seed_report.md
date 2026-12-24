# Federated results over training seeds

v3 split. Macro-F1 after the last round. `±` is the standard deviation over training seeds (n-1); a value without `±` has one seed.
Differences are A minus B with the same seed. The CI is the paired bootstrap over test groups for one seed at a time.

Folders: `../results/results_fl_effnet_a/fl_out`, `../results/results_fl_effnet_b/fl_out`

**Runs that did not finish normally:**

- infed__fedavg_frozenbn__bn__efficientnet_b0__w-images__s0: aborted. non-finite training loss in round 1, client sethy

## In federation, standard

| method | seeds | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MEAN |
|---|---|---|---|---|---|---|---|
| fedavg | 1 | 0.650 | 0.399 | 0.566 | 0.853 | 0.864 | 0.666 |
| fedbn | 1 | 0.964 | 0.654 | 0.689 | 0.930 | 0.943 | 0.836 |

## In federation, oracle

| method | seeds | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MEAN |
|---|---|---|---|---|---|---|---|
| fedavg | 1 | 0.660 | 0.447 | 0.597 | 0.876 | 0.903 | 0.697 |
| fedbn | 1 | 0.971 | 0.718 | 0.732 | 0.942 | 0.979 | 0.868 |

## In federation, em

| method | seeds | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MEAN |
|---|---|---|---|---|---|---|---|
| fedavg | 1 | 0.608 | 0.346 | 0.558 | 0.856 | 0.844 | 0.643 |
| fedbn | 1 | 0.968 | 0.646 | 0.695 | 0.940 | 0.958 | 0.841 |

## In federation, standard: paired differences of the mean

| A − B | mean ± sd | A higher in | each seed: difference [95% CI over test groups] |
|---|---|---|---|
| fedbn − fedavg | +0.170 | 1 of 1 | s0: +0.1696 [+0.1295,+0.2153] |

### Per test set, standard: mean ± sd of the difference (seeds whose CI is above 0 / below 0)

| A − B | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy |
|---|---|---|---|---|---|
| fedbn − fedavg | +0.315 (1/0) | +0.255 (1/0) | +0.123 (0/0) | +0.077 (1/0) | +0.079 (1/0) |

## In federation, oracle: paired differences of the mean

| A − B | mean ± sd | A higher in | each seed: difference [95% CI over test groups] |
|---|---|---|---|
| fedbn − fedavg | +0.172 | 1 of 1 | s0: +0.1716 [+0.1315,+0.2116] |

### Per test set, oracle: mean ± sd of the difference (seeds whose CI is above 0 / below 0)

| A − B | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy |
|---|---|---|---|---|---|
| fedbn − fedavg | +0.311 (1/0) | +0.270 (1/0) | +0.134 (0/0) | +0.066 (1/0) | +0.076 (1/0) |

## Leave one client out (LOCO), standard

| method | seeds | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MEAN |
|---|---|---|---|---|---|---|---|
| fedavg | 1 | 0.247 | 0.253 | 0.331 | 0.367 | 0.435 | 0.327 |
| fedbn | 1 | 0.358 | 0.278 | 0.363 | 0.274 | 0.381 | 0.331 |
| fedavg_frozenbn | 1 | 0.325 | 0.286 | 0.368 | 0.642 | 0.581 | 0.440 |
| fedavg (AdaBN) | 1 | 0.271 | 0.323 | 0.285 | 0.387 | 0.425 | 0.338 |
| fedbn (AdaBN) | 1 | 0.228 | 0.321 | 0.298 | 0.390 | 0.428 | 0.333 |
| fedavg_frozenbn (AdaBN) | 1 | 0.205 | 0.277 | 0.307 | 0.380 | 0.256 | 0.285 |

## Leave one client out (LOCO), oracle

| method | seeds | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MEAN |
|---|---|---|---|---|---|---|---|
| fedavg | 1 | 0.259 | 0.289 | 0.350 | 0.419 | 0.472 | 0.358 |
| fedbn | 1 | 0.373 | 0.289 | 0.398 | 0.301 | 0.403 | 0.353 |
| fedavg_frozenbn | 1 | 0.334 | 0.306 | 0.431 | 0.691 | 0.614 | 0.475 |
| fedavg (AdaBN) | 1 | 0.307 | 0.354 | 0.309 | 0.474 | 0.463 | 0.382 |
| fedbn (AdaBN) | 1 | 0.265 | 0.345 | 0.320 | 0.458 | 0.466 | 0.371 |
| fedavg_frozenbn (AdaBN) | 1 | 0.252 | 0.323 | 0.330 | 0.451 | 0.300 | 0.331 |

## Leave one client out (LOCO), em

| method | seeds | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MEAN |
|---|---|---|---|---|---|---|---|
| fedavg | 1 | 0.110 | 0.227 | 0.246 | 0.295 | 0.424 | 0.260 |
| fedbn | 1 | 0.357 | 0.244 | 0.299 | 0.218 | 0.331 | 0.290 |
| fedavg_frozenbn | 1 | 0.095 | 0.298 | 0.343 | 0.641 | 0.564 | 0.388 |
| fedavg (AdaBN) | 1 | 0.285 | 0.340 | 0.283 | 0.385 | 0.426 | 0.344 |
| fedbn (AdaBN) | 1 | 0.237 | 0.319 | 0.291 | 0.400 | 0.431 | 0.336 |
| fedavg_frozenbn (AdaBN) | 1 | 0.203 | 0.277 | 0.280 | 0.370 | 0.244 | 0.275 |

## Leave one client out (LOCO), standard: paired differences of the mean

| A − B | mean ± sd | A higher in | each seed: difference [95% CI over test groups] |
|---|---|---|---|
| fedbn − fedavg | +0.004 | 1 of 1 | s0: +0.0039 [-0.0119,+0.0208] |
| fedavg_frozenbn − fedavg | +0.114 | 1 of 1 | s0: +0.1136 [+0.0947,+0.1332] |
| fedavg_frozenbn − fedbn | +0.110 | 1 of 1 | s0: +0.1097 [+0.0890,+0.1295] |
| fedavg (AdaBN) − fedavg | +0.012 | 1 of 1 | s0: +0.0115 [-0.0077,+0.0299] |
| fedbn (AdaBN) − fedbn | +0.002 | 1 of 1 | s0: +0.0021 [-0.0205,+0.0217] |
| fedavg_frozenbn (AdaBN) − fedavg_frozenbn | -0.155 | 0 of 1 | s0: -0.1553 [-0.1766,-0.1358] |

### Per test set, standard: mean ± sd of the difference (seeds whose CI is above 0 / below 0)

| A − B | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy |
|---|---|---|---|---|---|
| fedbn − fedavg | +0.111 (1/0) | +0.025 (1/0) | +0.031 (0/0) | -0.093 (0/1) | -0.054 (0/1) |
| fedavg_frozenbn − fedavg | +0.078 (1/0) | +0.033 (1/0) | +0.036 (0/0) | +0.275 (1/0) | +0.146 (1/0) |
| fedavg_frozenbn − fedbn | -0.033 (0/0) | +0.008 (0/0) | +0.005 (0/0) | +0.368 (1/0) | +0.200 (1/0) |
| fedavg (AdaBN) − fedavg | +0.023 (0/0) | +0.071 (1/0) | -0.046 (0/0) | +0.020 (0/0) | -0.010 (0/0) |
| fedbn (AdaBN) − fedbn | -0.130 (0/1) | +0.043 (1/0) | -0.065 (0/1) | +0.116 (1/0) | +0.047 (1/0) |
| fedavg_frozenbn (AdaBN) − fedavg_frozenbn | -0.120 (0/1) | -0.009 (0/0) | -0.061 (0/1) | -0.262 (0/1) | -0.325 (0/1) |

## Leave one client out (LOCO), oracle: paired differences of the mean

| A − B | mean ± sd | A higher in | each seed: difference [95% CI over test groups] |
|---|---|---|---|
| fedbn − fedavg | -0.005 | 0 of 1 | s0: -0.0050 [-0.0209,+0.0111] |
| fedavg_frozenbn − fedavg | +0.118 | 1 of 1 | s0: +0.1175 [+0.0979,+0.1357] |
| fedavg_frozenbn − fedbn | +0.122 | 1 of 1 | s0: +0.1225 [+0.1015,+0.1414] |
| fedavg (AdaBN) − fedavg | +0.024 | 1 of 1 | s0: +0.0238 [+0.0042,+0.0412] |
| fedbn (AdaBN) − fedbn | +0.018 | 1 of 1 | s0: +0.0181 [-0.0054,+0.0382] |
| fedavg_frozenbn (AdaBN) − fedavg_frozenbn | -0.144 | 0 of 1 | s0: -0.1444 [-0.1648,-0.1251] |

### Per test set, oracle: mean ± sd of the difference (seeds whose CI is above 0 / below 0)

| A − B | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy |
|---|---|---|---|---|---|
| fedbn − fedavg | +0.114 (1/0) | +0.000 (0/0) | +0.048 (1/0) | -0.118 (0/1) | -0.069 (0/1) |
| fedavg_frozenbn − fedavg | +0.076 (1/0) | +0.017 (0/0) | +0.081 (1/0) | +0.273 (1/0) | +0.142 (1/0) |
| fedavg_frozenbn − fedbn | -0.039 (0/0) | +0.017 (0/0) | +0.033 (0/0) | +0.390 (1/0) | +0.211 (1/0) |
| fedavg (AdaBN) − fedavg | +0.048 (1/0) | +0.065 (1/0) | -0.041 (0/0) | +0.055 (1/0) | -0.009 (0/0) |
| fedbn (AdaBN) − fedbn | -0.108 (0/1) | +0.056 (1/0) | -0.078 (0/1) | +0.157 (1/0) | +0.063 (1/0) |
| fedavg_frozenbn (AdaBN) − fedavg_frozenbn | -0.083 (0/1) | +0.017 (0/0) | -0.101 (0/1) | -0.240 (0/1) | -0.314 (0/1) |
