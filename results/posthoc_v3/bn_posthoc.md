# Post-hoc BN analyses (mock review 2a, 2b)

Seeds [0, 1, 2]. float32 inference on MPS (Apple GPU). Mean ± sd over seeds. See the docstring of src/12_posthoc_bn.py for definitions.

Check against stored scores: max |stored - recomputed| macro-F1 = 0.0099; min standard-label prediction agreement = 0.9848.

## a) FedBN, LOCO: BN state for the unseen client

### standard labels

| Policy | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | Mean |
|---|---|---|---|---|---|---|
| client_avg | 0.382 ± 0.106 | 0.329 ± 0.088 | 0.323 ± 0.073 | 0.428 ± 0.068 | 0.438 ± 0.025 | 0.380 ± 0.006 |
| ensemble | 0.388 ± 0.103 | 0.341 ± 0.035 | 0.304 ± 0.075 | 0.413 ± 0.087 | 0.435 ± 0.017 | 0.376 ± 0.010 |
| nearest | 0.388 ± 0.122 | 0.319 ± 0.058 | 0.302 ± 0.020 | 0.310 ± 0.019 | 0.406 ± 0.010 | 0.345 ± 0.037 |
| adabn (stored) | 0.328 ± 0.010 | 0.298 ± 0.026 | 0.262 ± 0.014 | 0.362 ± 0.031 | 0.444 ± 0.017 | 0.339 ± 0.003 |
| fedavg global (stored) | 0.375 ± 0.032 | 0.331 ± 0.051 | 0.315 ± 0.023 | 0.453 ± 0.037 | 0.421 ± 0.025 | 0.379 ± 0.006 |
| best single (uses labels) | 0.426 ± 0.074 | 0.344 ± 0.036 | 0.314 ± 0.039 | 0.448 ± 0.072 | 0.493 ± 0.023 | 0.405 ± 0.004 |
| worst single (uses labels) | 0.288 ± 0.111 | 0.249 ± 0.066 | 0.219 ± 0.021 | 0.287 ± 0.022 | 0.285 ± 0.042 | 0.266 ± 0.007 |

### oracle labels

| Policy | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | Mean |
|---|---|---|---|---|---|---|
| client_avg | 0.389 ± 0.100 | 0.358 ± 0.064 | 0.343 ± 0.065 | 0.475 ± 0.063 | 0.477 ± 0.025 | 0.408 ± 0.007 |
| ensemble | 0.390 ± 0.102 | 0.351 ± 0.040 | 0.326 ± 0.065 | 0.460 ± 0.088 | 0.489 ± 0.027 | 0.403 ± 0.004 |
| nearest | 0.400 ± 0.118 | 0.386 ± 0.033 | 0.348 ± 0.025 | 0.387 ± 0.059 | 0.512 ± 0.005 | 0.407 ± 0.032 |
| adabn (stored) | 0.353 ± 0.004 | 0.354 ± 0.028 | 0.282 ± 0.011 | 0.437 ± 0.029 | 0.503 ± 0.004 | 0.386 ± 0.004 |
| fedavg global (stored) | 0.388 ± 0.024 | 0.350 ± 0.050 | 0.345 ± 0.009 | 0.520 ± 0.026 | 0.465 ± 0.034 | 0.413 ± 0.007 |
| best single (uses labels) | 0.434 ± 0.069 | 0.387 ± 0.032 | 0.354 ± 0.035 | 0.501 ± 0.047 | 0.533 ± 0.023 | 0.442 ± 0.003 |
| worst single (uses labels) | 0.295 ± 0.116 | 0.258 ± 0.069 | 0.239 ± 0.026 | 0.336 ± 0.042 | 0.332 ± 0.061 | 0.292 ± 0.019 |

### em labels

| Policy | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | Mean |
|---|---|---|---|---|---|---|
| client_avg | 0.258 ± 0.095 | 0.320 ± 0.117 | 0.227 ± 0.071 | 0.395 ± 0.085 | 0.417 ± 0.047 | 0.323 ± 0.019 |
| ensemble | 0.191 ± 0.084 | 0.243 ± 0.049 | 0.184 ± 0.030 | 0.259 ± 0.041 | 0.278 ± 0.056 | 0.231 ± 0.001 |
| nearest | 0.349 ± 0.121 | 0.316 ± 0.081 | 0.249 ± 0.014 | 0.246 ± 0.022 | 0.363 ± 0.019 | 0.305 ± 0.040 |
| adabn (stored) | 0.321 ± 0.027 | 0.307 ± 0.029 | 0.260 ± 0.012 | 0.358 ± 0.031 | 0.447 ± 0.014 | 0.339 ± 0.005 |
| fedavg global (stored) | 0.275 ± 0.013 | 0.326 ± 0.037 | 0.254 ± 0.037 | 0.419 ± 0.085 | 0.385 ± 0.039 | 0.332 ± 0.006 |
| best single (uses labels) | 0.382 ± 0.064 | 0.345 ± 0.054 | 0.260 ± 0.032 | 0.443 ± 0.078 | 0.420 ± 0.053 | 0.370 ± 0.018 |
| worst single (uses labels) | 0.161 ± 0.096 | 0.191 ± 0.066 | 0.186 ± 0.020 | 0.231 ± 0.042 | 0.218 ± 0.084 | 0.197 ± 0.009 |

Paired differences vs client_avg (A minus B, same seed; CI = paired group bootstrap):

| A | Variant | Test set | Mean diff ± sd | Seeds CI above / below 0 |
|---|---|---|---|---|
| single:dhan_shomadhan | standard | bd5 | -0.026 ± 0.079 | 1 / 2 |
| single:hasan_bf | standard | bd5 | 0.013 ± 0.081 | 1 / 1 |
| single:riceleafbd | standard | bd5 | -0.063 ± 0.096 | 0 / 2 |
| single:sethy | standard | bd5 | -0.026 ± 0.045 | 0 / 1 |
| ensemble | standard | bd5 | 0.006 ± 0.022 | 1 / 0 |
| nearest | standard | bd5 | 0.006 ± 0.016 | 0 / 0 |
| adabn (stored) | standard | bd5 | -0.054 ± 0.112 | 1 / 2 |
| fedavg global (stored) | standard | bd5 | -0.008 ± 0.132 | 1 / 1 |
| single:dhan_shomadhan | oracle | bd5 | -0.020 ± 0.071 | 0 / 2 |
| single:hasan_bf | oracle | bd5 | 0.009 ± 0.072 | 1 / 1 |
| single:riceleafbd | oracle | bd5 | -0.066 ± 0.099 | 0 / 2 |
| single:sethy | oracle | bd5 | -0.017 ± 0.046 | 0 / 1 |
| ensemble | oracle | bd5 | 0.001 ± 0.023 | 0 / 0 |
| nearest | oracle | bd5 | 0.011 ± 0.023 | 0 / 0 |
| adabn (stored) | oracle | bd5 | -0.036 ± 0.103 | 1 / 1 |
| fedavg global (stored) | oracle | bd5 | -0.001 ± 0.123 | 1 / 1 |
| single:dhan_shomadhan | em | bd5 | -0.036 ± 0.072 | 1 / 2 |
| single:hasan_bf | em | bd5 | -0.000 ± 0.110 | 1 / 2 |
| single:riceleafbd | em | bd5 | -0.048 ± 0.092 | 1 / 2 |
| single:sethy | em | bd5 | 0.069 ± 0.111 | 2 / 0 |
| ensemble | em | bd5 | -0.066 ± 0.018 | 0 / 3 |
| nearest | em | bd5 | 0.091 ± 0.090 | 3 / 0 |
| adabn (stored) | em | bd5 | 0.063 ± 0.083 | 2 / 0 |
| fedavg global (stored) | em | bd5 | 0.017 ± 0.095 | 2 / 1 |
| single:bd5 | standard | dhan_shomadhan | 0.013 ± 0.065 | 1 / 1 |
| single:hasan_bf | standard | dhan_shomadhan | -0.058 ± 0.165 | 1 / 1 |
| single:riceleafbd | standard | dhan_shomadhan | -0.045 ± 0.123 | 1 / 2 |
| single:sethy | standard | dhan_shomadhan | -0.021 ± 0.068 | 1 / 1 |
| ensemble | standard | dhan_shomadhan | 0.012 ± 0.082 | 1 / 1 |
| nearest | standard | dhan_shomadhan | -0.009 ± 0.053 | 1 / 1 |
| adabn (stored) | standard | dhan_shomadhan | -0.031 ± 0.100 | 1 / 1 |
| fedavg global (stored) | standard | dhan_shomadhan | 0.002 ± 0.042 | 1 / 1 |
| single:bd5 | oracle | dhan_shomadhan | 0.019 ± 0.026 | 1 / 0 |
| single:hasan_bf | oracle | dhan_shomadhan | -0.086 ± 0.138 | 0 / 1 |
| single:riceleafbd | oracle | dhan_shomadhan | -0.065 ± 0.090 | 0 / 2 |
| single:sethy | oracle | dhan_shomadhan | 0.013 ± 0.056 | 2 / 1 |
| ensemble | oracle | dhan_shomadhan | -0.007 ± 0.047 | 1 / 1 |
| nearest | oracle | dhan_shomadhan | 0.027 ± 0.032 | 2 / 0 |
| adabn (stored) | oracle | dhan_shomadhan | -0.005 ± 0.070 | 1 / 1 |
| fedavg global (stored) | oracle | dhan_shomadhan | -0.009 ± 0.017 | 0 / 0 |
| single:bd5 | em | dhan_shomadhan | 0.025 ± 0.077 | 1 / 1 |
| single:hasan_bf | em | dhan_shomadhan | -0.099 ± 0.197 | 1 / 1 |
| single:riceleafbd | em | dhan_shomadhan | -0.052 ± 0.109 | 1 / 2 |
| single:sethy | em | dhan_shomadhan | -0.015 ± 0.080 | 1 / 2 |
| ensemble | em | dhan_shomadhan | -0.078 ± 0.164 | 1 / 2 |
| nearest | em | dhan_shomadhan | -0.004 ± 0.068 | 1 / 2 |
| adabn (stored) | em | dhan_shomadhan | -0.013 ± 0.137 | 1 / 1 |
| fedavg global (stored) | em | dhan_shomadhan | 0.005 ± 0.081 | 1 / 1 |
| single:bd5 | standard | hasan_bf | -0.049 ± 0.054 | 0 / 1 |
| single:dhan_shomadhan | standard | hasan_bf | -0.100 ± 0.055 | 0 / 3 |
| single:riceleafbd | standard | hasan_bf | -0.021 ± 0.053 | 0 / 1 |
| single:sethy | standard | hasan_bf | -0.060 ± 0.046 | 0 / 2 |
| ensemble | standard | hasan_bf | -0.018 ± 0.009 | 0 / 0 |
| nearest | standard | hasan_bf | -0.021 ± 0.053 | 0 / 1 |
| adabn (stored) | standard | hasan_bf | -0.060 ± 0.078 | 0 / 2 |
| fedavg global (stored) | standard | hasan_bf | -0.007 ± 0.053 | 1 / 1 |
| single:bd5 | oracle | hasan_bf | -0.052 ± 0.073 | 0 / 1 |
| single:dhan_shomadhan | oracle | hasan_bf | -0.096 ± 0.041 | 0 / 3 |
| single:riceleafbd | oracle | hasan_bf | 0.005 ± 0.046 | 1 / 0 |
| single:sethy | oracle | hasan_bf | -0.060 ± 0.042 | 0 / 2 |
| ensemble | oracle | hasan_bf | -0.017 ± 0.028 | 0 / 1 |
| nearest | oracle | hasan_bf | 0.005 ± 0.046 | 1 / 0 |
| adabn (stored) | oracle | hasan_bf | -0.061 ± 0.066 | 0 / 2 |
| fedavg global (stored) | oracle | hasan_bf | 0.002 ± 0.065 | 1 / 1 |
| single:bd5 | em | hasan_bf | -0.005 ± 0.021 | 0 / 0 |
| single:dhan_shomadhan | em | hasan_bf | -0.032 ± 0.059 | 0 / 1 |
| single:riceleafbd | em | hasan_bf | 0.022 ± 0.066 | 1 / 0 |
| single:sethy | em | hasan_bf | -0.014 ± 0.027 | 0 / 1 |
| ensemble | em | hasan_bf | -0.043 ± 0.050 | 0 / 2 |
| nearest | em | hasan_bf | 0.022 ± 0.066 | 1 / 0 |
| adabn (stored) | em | hasan_bf | 0.033 ± 0.081 | 2 / 1 |
| fedavg global (stored) | em | hasan_bf | 0.027 ± 0.040 | 2 / 0 |
| single:bd5 | standard | riceleafbd | -0.060 ± 0.027 | 0 / 2 |
| single:dhan_shomadhan | standard | riceleafbd | -0.042 ± 0.079 | 1 / 2 |
| single:hasan_bf | standard | riceleafbd | -0.117 ± 0.086 | 0 / 2 |
| single:sethy | standard | riceleafbd | -0.033 ± 0.072 | 0 / 1 |
| ensemble | standard | riceleafbd | -0.015 ± 0.021 | 0 / 1 |
| nearest | standard | riceleafbd | -0.117 ± 0.086 | 0 / 2 |
| adabn (stored) | standard | riceleafbd | -0.066 ± 0.079 | 0 / 2 |
| fedavg global (stored) | standard | riceleafbd | 0.025 ± 0.074 | 1 / 1 |
| single:bd5 | oracle | riceleafbd | -0.067 ± 0.036 | 0 / 2 |
| single:dhan_shomadhan | oracle | riceleafbd | -0.067 ± 0.076 | 0 / 2 |
| single:hasan_bf | oracle | riceleafbd | -0.087 ± 0.121 | 1 / 2 |
| single:sethy | oracle | riceleafbd | -0.013 ± 0.064 | 1 / 1 |
| ensemble | oracle | riceleafbd | -0.015 ± 0.026 | 0 / 1 |
| nearest | oracle | riceleafbd | -0.087 ± 0.121 | 1 / 2 |
| adabn (stored) | oracle | riceleafbd | -0.037 ± 0.067 | 0 / 1 |
| fedavg global (stored) | oracle | riceleafbd | 0.045 ± 0.065 | 1 / 0 |
| single:bd5 | em | riceleafbd | -0.088 ± 0.022 | 0 / 3 |
| single:dhan_shomadhan | em | riceleafbd | -0.054 ± 0.129 | 1 / 2 |
| single:hasan_bf | em | riceleafbd | -0.148 ± 0.078 | 0 / 3 |
| single:sethy | em | riceleafbd | -0.021 ± 0.101 | 1 / 1 |
| ensemble | em | riceleafbd | -0.135 ± 0.056 | 0 / 3 |
| nearest | em | riceleafbd | -0.148 ± 0.078 | 0 / 3 |
| adabn (stored) | em | riceleafbd | -0.036 ± 0.091 | 1 / 2 |
| fedavg global (stored) | em | riceleafbd | 0.024 ± 0.126 | 2 / 1 |
| single:bd5 | standard | sethy | -0.153 ± 0.030 | 0 / 3 |
| single:dhan_shomadhan | standard | sethy | -0.059 ± 0.018 | 0 / 3 |
| single:hasan_bf | standard | sethy | -0.032 ± 0.033 | 0 / 1 |
| single:riceleafbd | standard | sethy | 0.055 ± 0.013 | 1 / 0 |
| ensemble | standard | sethy | -0.003 ± 0.013 | 0 / 0 |
| nearest | standard | sethy | -0.032 ± 0.033 | 0 / 1 |
| adabn (stored) | standard | sethy | 0.006 ± 0.028 | 0 / 0 |
| fedavg global (stored) | standard | sethy | -0.017 ± 0.014 | 0 / 1 |
| single:bd5 | oracle | sethy | -0.145 ± 0.051 | 0 / 3 |
| single:dhan_shomadhan | oracle | sethy | -0.061 ± 0.027 | 0 / 2 |
| single:hasan_bf | oracle | sethy | 0.035 ± 0.020 | 2 / 0 |
| single:riceleafbd | oracle | sethy | 0.053 ± 0.027 | 1 / 0 |
| ensemble | oracle | sethy | 0.012 ± 0.015 | 0 / 0 |
| nearest | oracle | sethy | 0.035 ± 0.020 | 2 / 0 |
| adabn (stored) | oracle | sethy | 0.026 ± 0.026 | 2 / 0 |
| fedavg global (stored) | oracle | sethy | -0.012 ± 0.011 | 0 / 0 |
| single:bd5 | em | sethy | -0.199 ± 0.081 | 0 / 3 |
| single:dhan_shomadhan | em | sethy | -0.093 ± 0.053 | 0 / 3 |
| single:hasan_bf | em | sethy | -0.054 ± 0.061 | 0 / 1 |
| single:riceleafbd | em | sethy | 0.001 ± 0.039 | 0 / 0 |
| ensemble | em | sethy | -0.139 ± 0.042 | 0 / 3 |
| nearest | em | sethy | -0.054 ± 0.061 | 0 / 1 |
| adabn (stored) | em | sethy | 0.030 ± 0.046 | 1 / 0 |
| fedavg global (stored) | em | sethy | -0.033 ± 0.011 | 0 / 2 |

Mean over test sets of the paired difference:

| A | Variant | Mean diff ± sd |
|---|---|---|
| adabn (stored) | em | 0.015 ± 0.022 |
| adabn (stored) | oracle | -0.023 ± 0.008 |
| adabn (stored) | standard | -0.041 ± 0.004 |
| ensemble | em | -0.092 ± 0.018 |
| ensemble | oracle | -0.005 ± 0.007 |
| ensemble | standard | -0.004 ± 0.015 |
| fedavg global (stored) | em | 0.008 ± 0.025 |
| fedavg global (stored) | oracle | 0.005 ± 0.013 |
| fedavg global (stored) | standard | -0.001 ± 0.005 |
| nearest | em | -0.019 ± 0.052 |
| nearest | oracle | -0.002 ± 0.029 |
| nearest | standard | -0.035 ± 0.032 |

## b) FedAvg, LOCO: pooled BN statistics

### standard labels

| Policy | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | Mean |
|---|---|---|---|---|---|---|
| global (recomputed) | 0.375 ± 0.031 | 0.330 ± 0.050 | 0.316 ± 0.022 | 0.452 ± 0.037 | 0.421 ± 0.024 | 0.379 ± 0.006 |
| pooled | 0.451 ± 0.045 | 0.260 ± 0.023 | 0.279 ± 0.013 | 0.484 ± 0.035 | 0.402 ± 0.026 | 0.375 ± 0.011 |

### oracle labels

| Policy | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | Mean |
|---|---|---|---|---|---|---|
| global (recomputed) | 0.388 ± 0.023 | 0.349 ± 0.050 | 0.346 ± 0.009 | 0.520 ± 0.026 | 0.464 ± 0.034 | 0.413 ± 0.008 |
| pooled | 0.471 ± 0.034 | 0.276 ± 0.044 | 0.340 ± 0.013 | 0.539 ± 0.026 | 0.431 ± 0.036 | 0.411 ± 0.017 |

### em labels

| Policy | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | Mean |
|---|---|---|---|---|---|---|
| global (recomputed) | 0.275 ± 0.014 | 0.324 ± 0.037 | 0.254 ± 0.037 | 0.419 ± 0.087 | 0.385 ± 0.039 | 0.331 ± 0.006 |
| pooled | 0.358 ± 0.056 | 0.237 ± 0.008 | 0.242 ± 0.007 | 0.481 ± 0.051 | 0.355 ± 0.055 | 0.335 ± 0.014 |

Paired differences vs global (recomputed) (A minus B, same seed; CI = paired group bootstrap):

| A | Variant | Test set | Mean diff ± sd | Seeds CI above / below 0 |
|---|---|---|---|---|
| pooled | standard | bd5 | 0.076 ± 0.029 | 3 / 0 |
| pooled | oracle | bd5 | 0.084 ± 0.025 | 3 / 0 |
| pooled | em | bd5 | 0.083 ± 0.051 | 3 / 0 |
| pooled | standard | dhan_shomadhan | -0.071 ± 0.029 | 0 / 3 |
| pooled | oracle | dhan_shomadhan | -0.073 ± 0.007 | 0 / 3 |
| pooled | em | dhan_shomadhan | -0.087 ± 0.044 | 0 / 3 |
| pooled | standard | hasan_bf | -0.037 ± 0.019 | 0 / 2 |
| pooled | oracle | hasan_bf | -0.006 ± 0.019 | 0 / 1 |
| pooled | em | hasan_bf | -0.012 ± 0.034 | 0 / 2 |
| pooled | standard | riceleafbd | 0.031 ± 0.029 | 1 / 0 |
| pooled | oracle | riceleafbd | 0.019 ± 0.028 | 1 / 0 |
| pooled | em | riceleafbd | 0.063 ± 0.047 | 2 / 0 |
| pooled | standard | sethy | -0.018 ± 0.005 | 0 / 0 |
| pooled | oracle | sethy | -0.034 ± 0.002 | 0 / 2 |
| pooled | em | sethy | -0.029 ± 0.016 | 0 / 2 |

Mean over test sets of the paired difference:

| A | Variant | Mean diff ± sd |
|---|---|---|
| pooled | em | 0.004 ± 0.017 |
| pooled | oracle | -0.002 ± 0.010 |
| pooled | standard | -0.004 ± 0.005 |

## b) FedAvg, in federation: pooled BN statistics

### standard labels

| Policy | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | Mean |
|---|---|---|---|---|---|---|
| global (recomputed) | 0.733 ± 0.059 | 0.416 ± 0.021 | 0.543 ± 0.056 | 0.807 ± 0.030 | 0.835 ± 0.048 | 0.667 ± 0.030 |
| pooled | 0.698 ± 0.014 | 0.333 ± 0.003 | 0.509 ± 0.057 | 0.805 ± 0.005 | 0.805 ± 0.005 | 0.630 ± 0.010 |
| own stats | 0.978 ± 0.003 | 0.678 ± 0.075 | 0.632 ± 0.033 | 0.868 ± 0.006 | 0.896 ± 0.007 | 0.810 ± 0.010 |

### oracle labels

| Policy | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | Mean |
|---|---|---|---|---|---|---|
| global (recomputed) | 0.736 ± 0.068 | 0.457 ± 0.039 | 0.611 ± 0.045 | 0.861 ± 0.025 | 0.945 ± 0.009 | 0.722 ± 0.026 |
| pooled | 0.700 ± 0.022 | 0.360 ± 0.021 | 0.636 ± 0.023 | 0.869 ± 0.006 | 0.879 ± 0.011 | 0.689 ± 0.005 |
| own stats | 0.981 ± 0.003 | 0.685 ± 0.067 | 0.724 ± 0.033 | 0.917 ± 0.007 | 0.969 ± 0.016 | 0.855 ± 0.007 |

### em labels

| Policy | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | Mean |
|---|---|---|---|---|---|---|
| global (recomputed) | 0.652 ± 0.097 | 0.370 ± 0.018 | 0.516 ± 0.074 | 0.820 ± 0.043 | 0.759 ± 0.086 | 0.623 ± 0.038 |
| pooled | 0.684 ± 0.045 | 0.274 ± 0.010 | 0.475 ± 0.056 | 0.804 ± 0.010 | 0.752 ± 0.052 | 0.598 ± 0.015 |
| own stats | 0.977 ± 0.001 | 0.662 ± 0.073 | 0.603 ± 0.019 | 0.902 ± 0.005 | 0.882 ± 0.006 | 0.806 ± 0.013 |

Paired differences vs global (recomputed) (A minus B, same seed; CI = paired group bootstrap):

| A | Variant | Test set | Mean diff ± sd | Seeds CI above / below 0 |
|---|---|---|---|---|
| pooled | standard | bd5 | -0.035 ± 0.058 | 0 / 1 |
| own stats | standard | bd5 | 0.244 ± 0.056 | 3 / 0 |
| pooled | oracle | bd5 | -0.036 ± 0.056 | 0 / 1 |
| own stats | oracle | bd5 | 0.245 ± 0.068 | 3 / 0 |
| pooled | em | bd5 | 0.032 ± 0.094 | 1 / 0 |
| own stats | em | bd5 | 0.325 ± 0.097 | 3 / 0 |
| pooled | standard | dhan_shomadhan | -0.082 ± 0.018 | 0 / 1 |
| own stats | standard | dhan_shomadhan | 0.263 ± 0.083 | 3 / 0 |
| pooled | oracle | dhan_shomadhan | -0.098 ± 0.059 | 0 / 2 |
| own stats | oracle | dhan_shomadhan | 0.228 ± 0.106 | 2 / 0 |
| pooled | em | dhan_shomadhan | -0.096 ± 0.009 | 0 / 3 |
| own stats | em | dhan_shomadhan | 0.293 ± 0.062 | 3 / 0 |
| pooled | standard | hasan_bf | -0.034 ± 0.015 | 0 / 0 |
| own stats | standard | hasan_bf | 0.089 ± 0.023 | 1 / 0 |
| pooled | oracle | hasan_bf | 0.025 ± 0.027 | 0 / 0 |
| own stats | oracle | hasan_bf | 0.113 ± 0.044 | 2 / 0 |
| pooled | em | hasan_bf | -0.042 ± 0.041 | 0 / 1 |
| own stats | em | hasan_bf | 0.087 ± 0.055 | 2 / 0 |
| pooled | standard | riceleafbd | -0.002 ± 0.027 | 0 / 0 |
| own stats | standard | riceleafbd | 0.061 ± 0.029 | 2 / 0 |
| pooled | oracle | riceleafbd | 0.008 ± 0.026 | 0 / 0 |
| own stats | oracle | riceleafbd | 0.057 ± 0.029 | 2 / 0 |
| pooled | em | riceleafbd | -0.016 ± 0.046 | 0 / 1 |
| own stats | em | riceleafbd | 0.083 ± 0.042 | 2 / 0 |
| pooled | standard | sethy | -0.030 ± 0.047 | 0 / 1 |
| own stats | standard | sethy | 0.061 ± 0.050 | 2 / 0 |
| pooled | oracle | sethy | -0.065 ± 0.020 | 0 / 2 |
| own stats | oracle | sethy | 0.024 ± 0.021 | 1 / 0 |
| pooled | em | sethy | -0.006 ± 0.039 | 0 / 0 |
| own stats | em | sethy | 0.123 ± 0.081 | 2 / 0 |

Mean over test sets of the paired difference:

| A | Variant | Mean diff ± sd |
|---|---|---|
| own stats | em | 0.182 ± 0.050 |
| own stats | oracle | 0.133 ± 0.033 |
| own stats | standard | 0.144 ± 0.040 |
| pooled | em | -0.026 ± 0.023 |
| pooled | oracle | -0.033 ± 0.026 |
| pooled | standard | -0.037 ± 0.022 |

## Nearest client chosen (rule: mean KL of BN-input Gaussians)

| holdout        |   seed | chosen     |   kl_dhan_shomadhan |   kl_hasan_bf |   kl_riceleafbd |   kl_sethy |   kl_bd5 |
|:---------------|-------:|:-----------|--------------------:|--------------:|----------------:|-----------:|---------:|
| bd5            |      0 | riceleafbd |              0.4109 |        0.4497 |          0.3986 |     0.4042 | nan      |
| dhan_shomadhan |      0 | bd5        |            nan      |        0.4083 |          0.2899 |     0.2030 |   0.1914 |
| hasan_bf       |      0 | riceleafbd |              0.1547 |      nan      |          0.0348 |     0.0837 |   0.3829 |
| riceleafbd     |      0 | hasan_bf   |              0.2028 |        0.0665 |        nan      |     0.1253 |   0.4445 |
| sethy          |      0 | hasan_bf   |              0.1129 |        0.0296 |          0.0366 |   nan      |   0.2433 |
| bd5            |      1 | sethy      |              0.6659 |        0.6820 |          0.6678 |     0.4837 | nan      |
| dhan_shomadhan |      1 | sethy      |            nan      |        0.2290 |          0.2386 |     0.1815 |   0.1888 |
| hasan_bf       |      1 | riceleafbd |              0.1560 |      nan      |          0.0395 |     0.0883 |   0.3995 |
| riceleafbd     |      1 | hasan_bf   |              0.2130 |        0.0631 |        nan      |     0.1176 |   0.4288 |
| sethy          |      1 | hasan_bf   |              0.1073 |        0.0285 |          0.0388 |   nan      |   0.2208 |
| bd5            |      2 | sethy      |              0.5037 |        0.4993 |          0.4427 |     0.4381 | nan      |
| dhan_shomadhan |      2 | sethy      |            nan      |        0.1782 |          0.1717 |     0.1677 |   0.1689 |
| hasan_bf       |      2 | riceleafbd |              0.1431 |      nan      |          0.0306 |     0.1030 |   0.4041 |
| riceleafbd     |      2 | hasan_bf   |              0.1993 |        0.0735 |        nan      |     0.1334 |   0.4765 |
| sethy          |      2 | hasan_bf   |              0.1114 |        0.0284 |          0.0354 |   nan      |   0.2584 |

