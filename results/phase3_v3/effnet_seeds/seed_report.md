# Federated results over training seeds

v3 split. Macro-F1 after the last round. `±` is the standard deviation over training seeds (n-1); a value without `±` has one seed.
Differences are A minus B with the same seed. The CI is the paired bootstrap over test groups for one seed at a time.

Folders: `results/results_fl_effnet_a/fl_out`, `results/results_fl_effnet_b/fl_out`, `results/fl_v3_effnet_seeds/s1/fl_out`

**Runs that did not finish normally:**

- infed__fedavg_frozenbn__bn__efficientnet_b0__w-images__s0: aborted. non-finite training loss in round 1, client sethy
- loco-dhan_shomadhan__fedavg_frozenbn__bn__efficientnet_b0__w-images__s1: aborted. non-finite training loss in round 6, client sethy

## In federation, standard

| method | seeds | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MEAN |
|---|---|---|---|---|---|---|---|
| fedavg | 2 | 0.653 ± 0.005 | 0.422 ± 0.032 | 0.540 ± 0.037 | 0.804 ± 0.069 | 0.826 ± 0.054 | 0.649 ± 0.025 |
| fedbn | 2 | 0.972 ± 0.010 | 0.671 ± 0.024 | 0.657 ± 0.046 | 0.937 ± 0.010 | 0.920 ± 0.032 | 0.831 ± 0.007 |
| fedavg_frozenbn | 1 | 0.995 | 0.761 | 0.741 | 0.889 | 0.919 | 0.861 |

## In federation, oracle

| method | seeds | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MEAN |
|---|---|---|---|---|---|---|---|
| fedavg | 2 | 0.658 ± 0.002 | 0.449 ± 0.003 | 0.570 ± 0.038 | 0.837 ± 0.056 | 0.870 ± 0.046 | 0.677 ± 0.028 |
| fedbn | 2 | 0.977 ± 0.009 | 0.758 ± 0.057 | 0.716 ± 0.022 | 0.945 ± 0.004 | 0.949 ± 0.043 | 0.869 ± 0.001 |
| fedavg_frozenbn | 1 | 0.993 | 0.791 | 0.763 | 0.942 | 0.954 | 0.889 |

## In federation, em

| method | seeds | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MEAN |
|---|---|---|---|---|---|---|---|
| fedavg | 2 | 0.585 ± 0.033 | 0.405 ± 0.083 | 0.513 ± 0.064 | 0.825 ± 0.043 | 0.808 ± 0.051 | 0.627 ± 0.022 |
| fedbn | 2 | 0.976 ± 0.011 | 0.675 ± 0.041 | 0.663 ± 0.045 | 0.943 ± 0.005 | 0.932 ± 0.038 | 0.838 ± 0.005 |
| fedavg_frozenbn | 1 | 0.996 | 0.715 | 0.744 | 0.909 | 0.905 | 0.854 |

## In federation, standard: paired differences of the mean

| A − B | mean ± sd | A higher in | each seed: difference [95% CI over test groups] |
|---|---|---|---|
| fedbn − fedavg | +0.182 ± 0.018 | 2 of 2 | s0: +0.1696 [+0.1295,+0.2153]; s1: +0.1950 [+0.1500,+0.2351] |
| fedavg_frozenbn − fedavg | +0.229 | 1 of 1 | s1: +0.2294 [+0.1887,+0.2724] |
| fedbn − fedavg_frozenbn | -0.034 | 0 of 1 | s1: -0.0345 [-0.0695,-0.0062] |

### Per test set, standard: mean ± sd of the difference (seeds whose CI is above 0 / below 0)

| A − B | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy |
|---|---|---|---|---|---|
| fedbn − fedavg | +0.318 ± 0.005 (2/0) | +0.249 ± 0.008 (2/0) | +0.117 ± 0.009 (0/0) | +0.133 ± 0.079 (2/0) | +0.094 ± 0.022 (2/0) |
| fedavg_frozenbn − fedavg | +0.338 (1/0) | +0.316 (1/0) | +0.227 (1/0) | +0.135 (1/0) | +0.131 (1/0) |
| fedbn − fedavg_frozenbn | -0.016 (0/0) | -0.073 (0/0) | -0.116 (0/1) | +0.055 (1/0) | -0.022 (0/0) |

## In federation, oracle: paired differences of the mean

| A − B | mean ± sd | A higher in | each seed: difference [95% CI over test groups] |
|---|---|---|---|
| fedbn − fedavg | +0.192 ± 0.029 | 2 of 2 | s0: +0.1716 [+0.1315,+0.2116]; s1: +0.2126 [+0.1673,+0.2530] |
| fedavg_frozenbn − fedavg | +0.232 | 1 of 1 | s1: +0.2315 [+0.1980,+0.2764] |
| fedbn − fedavg_frozenbn | -0.019 | 0 of 1 | s1: -0.0190 [-0.0554,+0.0049] |

### Per test set, oracle: mean ± sd of the difference (seeds whose CI is above 0 / below 0)

| A − B | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy |
|---|---|---|---|---|---|
| fedbn − fedavg | +0.319 ± 0.011 (2/0) | +0.308 ± 0.054 (2/0) | +0.146 ± 0.017 (0/0) | +0.109 ± 0.060 (2/0) | +0.078 ± 0.003 (2/0) |
| fedavg_frozenbn − fedavg | +0.336 (1/0) | +0.340 (1/0) | +0.220 (1/0) | +0.145 (1/0) | +0.117 (1/0) |
| fedbn − fedavg_frozenbn | -0.009 (0/0) | +0.006 (0/0) | -0.061 (0/0) | +0.006 (0/0) | -0.036 (0/0) |

## Leave one client out (LOCO), standard

| method | seeds | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MEAN |
|---|---|---|---|---|---|---|---|
| fedavg | 2 | 0.290 ± 0.061 | 0.281 ± 0.040 | 0.334 ± 0.004 | 0.367 ± 0.000 | 0.436 ± 0.001 | 0.342 ± 0.021 |
| fedbn | 2 | 0.374 ± 0.022 | 0.305 ± 0.038 | 0.348 ± 0.020 | 0.327 ± 0.076 | 0.405 ± 0.034 | 0.352 ± 0.030 |
| fedavg_frozenbn | 2 | 0.339 ± 0.020 | 0.286 | 0.364 ± 0.005 | 0.669 ± 0.038 | 0.573 ± 0.011 | 0.440 |
| fedavg (AdaBN) | 2 | 0.273 ± 0.003 | 0.321 ± 0.003 | 0.273 ± 0.017 | 0.401 ± 0.020 | 0.437 ± 0.017 | 0.341 ± 0.004 |
| fedbn (AdaBN) | 2 | 0.257 ± 0.041 | 0.305 ± 0.022 | 0.289 ± 0.012 | 0.410 ± 0.029 | 0.434 ± 0.009 | 0.339 ± 0.009 |
| fedavg_frozenbn (AdaBN) | 2 | 0.189 ± 0.023 | 0.277 | 0.267 ± 0.056 | 0.412 ± 0.045 | 0.278 ± 0.031 | 0.285 |

## Leave one client out (LOCO), oracle

| method | seeds | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MEAN |
|---|---|---|---|---|---|---|---|
| fedavg | 2 | 0.298 ± 0.056 | 0.299 ± 0.014 | 0.359 ± 0.013 | 0.411 ± 0.011 | 0.474 ± 0.003 | 0.368 ± 0.015 |
| fedbn | 2 | 0.384 ± 0.015 | 0.318 ± 0.041 | 0.398 ± 0.001 | 0.359 ± 0.083 | 0.436 ± 0.046 | 0.379 ± 0.037 |
| fedavg_frozenbn | 2 | 0.356 ± 0.031 | 0.306 | 0.413 ± 0.025 | 0.718 ± 0.037 | 0.599 ± 0.022 | 0.475 |
| fedavg (AdaBN) | 2 | 0.318 ± 0.015 | 0.349 ± 0.007 | 0.298 ± 0.016 | 0.495 ± 0.029 | 0.478 ± 0.022 | 0.388 ± 0.009 |
| fedbn (AdaBN) | 2 | 0.301 ± 0.051 | 0.329 ± 0.022 | 0.308 ± 0.016 | 0.485 ± 0.038 | 0.477 ± 0.016 | 0.380 ± 0.013 |
| fedavg_frozenbn (AdaBN) | 2 | 0.231 ± 0.029 | 0.323 | 0.289 ± 0.057 | 0.481 ± 0.043 | 0.329 ± 0.041 | 0.331 |

## Leave one client out (LOCO), em

| method | seeds | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MEAN |
|---|---|---|---|---|---|---|---|
| fedavg | 2 | 0.156 ± 0.065 | 0.257 ± 0.044 | 0.273 ± 0.038 | 0.310 ± 0.021 | 0.414 ± 0.015 | 0.282 ± 0.031 |
| fedbn | 2 | 0.330 ± 0.038 | 0.283 ± 0.055 | 0.298 ± 0.002 | 0.274 ± 0.079 | 0.356 ± 0.035 | 0.308 ± 0.026 |
| fedavg_frozenbn | 2 | 0.196 ± 0.143 | 0.298 | 0.340 ± 0.003 | 0.672 ± 0.044 | 0.548 ± 0.023 | 0.388 |
| fedavg (AdaBN) | 2 | 0.288 ± 0.004 | 0.327 ± 0.018 | 0.268 ± 0.022 | 0.404 ± 0.027 | 0.437 ± 0.017 | 0.345 ± 0.002 |
| fedbn (AdaBN) | 2 | 0.272 ± 0.050 | 0.309 ± 0.014 | 0.285 ± 0.008 | 0.414 ± 0.019 | 0.432 ± 0.002 | 0.342 ± 0.010 |
| fedavg_frozenbn (AdaBN) | 2 | 0.184 ± 0.027 | 0.277 | 0.231 ± 0.069 | 0.402 ± 0.047 | 0.261 ± 0.025 | 0.275 |

## Leave one client out (LOCO), standard: paired differences of the mean

| A − B | mean ± sd | A higher in | each seed: difference [95% CI over test groups] |
|---|---|---|---|
| fedbn − fedavg | +0.010 ± 0.009 | 2 of 2 | s0: +0.0039 [-0.0119,+0.0208]; s1: +0.0166 [+0.0014,+0.0316] |
| fedavg_frozenbn − fedavg | +0.114 | 1 of 1 | s0: +0.1136 [+0.0947,+0.1332] |
| fedavg_frozenbn − fedbn | +0.110 | 1 of 1 | s0: +0.1097 [+0.0890,+0.1295] |
| fedavg (AdaBN) − fedavg | -0.001 ± 0.017 | 1 of 2 | s0: +0.0115 [-0.0077,+0.0299]; s1: -0.0127 [-0.0370,+0.0079] |
| fedbn (AdaBN) − fedbn | -0.013 ± 0.021 | 1 of 2 | s0: +0.0021 [-0.0205,+0.0217]; s1: -0.0275 [-0.0483,-0.0102] |
| fedavg_frozenbn (AdaBN) − fedavg_frozenbn | -0.155 | 0 of 1 | s0: -0.1553 [-0.1766,-0.1358] |

### Per test set, standard: mean ± sd of the difference (seeds whose CI is above 0 / below 0)

| A − B | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy |
|---|---|---|---|---|---|
| fedbn − fedavg | +0.084 ± 0.038 (2/0) | +0.023 ± 0.002 (1/0) | +0.014 ± 0.024 (0/0) | -0.039 ± 0.076 (0/1) | -0.031 ± 0.033 (0/1) |
| fedavg_frozenbn − fedavg | +0.049 ± 0.041 (1/0) | +0.033 (1/0) | +0.030 ± 0.009 (0/0) | +0.303 ± 0.038 (2/0) | +0.137 ± 0.012 (2/0) |
| fedavg_frozenbn − fedbn | -0.035 ± 0.002 (0/0) | +0.008 (0/0) | +0.016 ± 0.015 (0/0) | +0.342 ± 0.038 (2/0) | +0.168 ± 0.045 (2/0) |
| fedavg (AdaBN) − fedavg | -0.017 ± 0.057 (0/1) | +0.040 ± 0.044 (1/0) | -0.061 ± 0.020 (0/1) | +0.034 ± 0.020 (0/0) | +0.001 ± 0.015 (0/0) |
| fedbn (AdaBN) − fedbn | -0.116 ± 0.019 (0/2) | +0.000 ± 0.060 (1/1) | -0.059 ± 0.008 (0/2) | +0.083 ± 0.047 (1/0) | +0.029 ± 0.026 (1/0) |
| fedavg_frozenbn (AdaBN) − fedavg_frozenbn | -0.150 ± 0.043 (0/2) | -0.009 (0/0) | -0.097 ± 0.050 (0/2) | -0.257 ± 0.007 (0/2) | -0.295 ± 0.042 (0/2) |

## Leave one client out (LOCO), oracle: paired differences of the mean

| A − B | mean ± sd | A higher in | each seed: difference [95% CI over test groups] |
|---|---|---|---|
| fedbn − fedavg | +0.011 ± 0.022 | 1 of 2 | s0: -0.0050 [-0.0209,+0.0111]; s1: +0.0265 [+0.0107,+0.0413] |
| fedavg_frozenbn − fedavg | +0.118 | 1 of 1 | s0: +0.1175 [+0.0979,+0.1357] |
| fedavg_frozenbn − fedbn | +0.122 | 1 of 1 | s0: +0.1225 [+0.1015,+0.1414] |
| fedavg (AdaBN) − fedavg | +0.019 ± 0.006 | 2 of 2 | s0: +0.0238 [+0.0042,+0.0412]; s1: +0.0148 [-0.0096,+0.0349] |
| fedbn (AdaBN) − fedbn | +0.001 ± 0.024 | 1 of 2 | s0: +0.0181 [-0.0054,+0.0382]; s1: -0.0159 [-0.0376,+0.0018] |
| fedavg_frozenbn (AdaBN) − fedavg_frozenbn | -0.144 | 0 of 1 | s0: -0.1444 [-0.1648,-0.1251] |

### Per test set, oracle: mean ± sd of the difference (seeds whose CI is above 0 / below 0)

| A − B | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy |
|---|---|---|---|---|---|
| fedbn − fedavg | +0.086 ± 0.041 (2/0) | +0.019 ± 0.027 (1/0) | +0.039 ± 0.012 (1/0) | -0.052 ± 0.094 (0/1) | -0.038 ± 0.043 (0/1) |
| fedavg_frozenbn − fedavg | +0.058 ± 0.025 (1/0) | +0.017 (0/0) | +0.054 ± 0.038 (1/0) | +0.307 ± 0.048 (2/0) | +0.125 ± 0.024 (2/0) |
| fedavg_frozenbn − fedbn | -0.028 ± 0.015 (0/0) | +0.017 (0/0) | +0.015 ± 0.026 (0/0) | +0.358 ± 0.045 (2/0) | +0.163 ± 0.067 (2/0) |
| fedavg (AdaBN) − fedavg | +0.019 ± 0.041 (1/0) | +0.050 ± 0.021 (2/0) | -0.061 ± 0.029 (0/1) | +0.083 ± 0.040 (2/0) | +0.004 ± 0.019 (0/0) |
| fedbn (AdaBN) − fedbn | -0.083 ± 0.035 (0/2) | +0.011 ± 0.063 (1/1) | -0.090 ± 0.017 (0/2) | +0.126 ± 0.045 (2/0) | +0.042 ± 0.030 (1/0) |
| fedavg_frozenbn (AdaBN) − fedavg_frozenbn | -0.125 ± 0.060 (0/2) | +0.017 (0/0) | -0.124 ± 0.032 (0/2) | -0.236 ± 0.006 (0/2) | -0.270 ± 0.063 (0/2) |
