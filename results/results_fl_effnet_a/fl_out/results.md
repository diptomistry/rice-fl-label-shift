# Federated results

Macro-F1 after the last round [95% CI from 1,000 resamples of test groups]. One training seed per row. standard / oracle / em are defined in label_shift.py; adabn and em use all unlabelled test images.

## Aborted runs (no score)

| run | reason |
|---|---|
| infed__fedavg_frozenbn__bn__efficientnet_b0__w-images__s0 | non-finite training loss in round 1, client sethy |

## In federation, standard

| method | norm | model | weights | seed | mean over clients | worst client | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fedavg | bn | efficientnet_b0 | images | 0 | 0.6663 [0.6098–0.6922] | dhan_shomadhan 0.3988 | 0.6498 [0.5511–0.7101] | 0.3988 [0.3128–0.4781] | 0.5659 [0.3586–0.6564] | 0.8527 [0.7978–0.8954] | 0.8643 [0.7844–0.9167] | 162.29 |
| fedbn | bn | efficientnet_b0 | images | 0 | 0.8359 [0.7819–0.8634] | dhan_shomadhan 0.6536 | 0.9644 [0.9386–0.9840] | 0.6536 [0.5524–0.7465] | 0.6891 [0.4533–0.7918] | 0.9297 [0.8921–0.9611] | 0.9429 [0.8926–0.9787] | 158.929 |

## In federation, oracle

| method | norm | model | weights | seed | mean over clients | worst client | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fedavg | bn | efficientnet_b0 | images | 0 | 0.6966 [0.6418–0.7278] | dhan_shomadhan 0.4472 | 0.6599 [0.5614–0.7165] | 0.4472 [0.3615–0.5308] | 0.5972 [0.4028–0.6980] | 0.8759 [0.8257–0.9203] | 0.9027 [0.8122–0.9588] | 162.29 |
| fedbn | bn | efficientnet_b0 | images | 0 | 0.8682 [0.8193–0.8916] | dhan_shomadhan 0.7177 | 0.9706 [0.9410–0.9922] | 0.7177 [0.6201–0.8083] | 0.7315 [0.5238–0.8167] | 0.9424 [0.9022–0.9749] | 0.9789 [0.9410–0.9977] | 158.929 |

## In federation, em

| method | norm | model | weights | seed | mean over clients | worst client | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fedavg | bn | efficientnet_b0 | images | 0 | 0.6426 [0.5853–0.6712] | dhan_shomadhan 0.3465 | 0.6083 [0.5009–0.6856] | 0.3465 [0.2688–0.4204] | 0.5582 [0.3491–0.6489] | 0.8555 [0.8024–0.8986] | 0.8444 [0.7521–0.9013] | 162.29 |
| fedbn | bn | efficientnet_b0 | images | 0 | 0.8415 [0.7852–0.8689] | dhan_shomadhan 0.6458 | 0.9681 [0.9406–0.9895] | 0.6458 [0.5435–0.7365] | 0.6951 [0.4561–0.8021] | 0.9399 [0.8997–0.9718] | 0.9584 [0.9098–0.9905] | 158.929 |

## Leave one client out (LOCO)

| held out | method | norm | model | weights | seed | BN at test time | standard | oracle | em | images / groups | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bd5 | fedavg | bn | efficientnet_b0 | images | 0 | global | 0.2474 [0.2092–0.2798] | 0.2587 [0.2199–0.2913] | 0.1099 [0.0842–0.1381] | 2664.0 / 329 | 129.832 |
| bd5 | fedavg | bn | efficientnet_b0 | images | 0 | adabn | 0.2709 [0.2308–0.3036] | 0.3068 [0.2646–0.3380] | 0.2852 [0.2453–0.3192] | 2664.0 / 329 | 129.832 |
| bd5 | fedbn | bn | efficientnet_b0 | images | 0 | client_avg | 0.3582 [0.3129–0.3953] | 0.3730 [0.3267–0.4112] | 0.3573 [0.3119–0.4009] | 2664.0 / 329 | 127.143 |
| bd5 | fedbn | bn | efficientnet_b0 | images | 0 | adabn | 0.2282 [0.1920–0.2595] | 0.2655 [0.2279–0.2969] | 0.2372 [0.1991–0.2732] | 2664.0 / 329 | 127.143 |
| bd5 | fedavg_frozenbn | bn | efficientnet_b0 | images | 0 | imagenet | 0.3250 [0.2911–0.3611] | 0.3343 [0.2985–0.3740] | 0.0948 [0.0720–0.1209] | 2664.0 / 329 | 128.487 |
| bd5 | fedavg_frozenbn | bn | efficientnet_b0 | images | 0 | adabn | 0.2053 [0.1773–0.2317] | 0.2518 [0.2217–0.2761] | 0.2032 [0.1739–0.2309] | 2664.0 / 329 | 128.487 |
| dhan_shomadhan | fedavg | bn | efficientnet_b0 | images | 0 | global | 0.2527 [0.2273–0.2792] | 0.2890 [0.2621–0.3174] | 0.2265 [0.2030–0.2516] | 884.0 / 749 | 129.832 |
| dhan_shomadhan | fedavg | bn | efficientnet_b0 | images | 0 | adabn | 0.3233 [0.2915–0.3538] | 0.3544 [0.3242–0.3834] | 0.3397 [0.3075–0.3696] | 884.0 / 749 | 129.832 |
| dhan_shomadhan | fedbn | bn | efficientnet_b0 | images | 0 | client_avg | 0.2778 [0.2496–0.3056] | 0.2890 [0.2622–0.3168] | 0.2444 [0.2200–0.2693] | 884.0 / 749 | 127.143 |
| dhan_shomadhan | fedbn | bn | efficientnet_b0 | images | 0 | adabn | 0.3207 [0.2868–0.3510] | 0.3451 [0.3139–0.3727] | 0.3192 [0.2875–0.3490] | 884.0 / 749 | 127.143 |
| dhan_shomadhan | fedavg_frozenbn | bn | efficientnet_b0 | images | 0 | imagenet | 0.2862 [0.2558–0.3129] | 0.3060 [0.2761–0.3347] | 0.2981 [0.2693–0.3249] | 884.0 / 749 | 128.487 |
| dhan_shomadhan | fedavg_frozenbn | bn | efficientnet_b0 | images | 0 | adabn | 0.2773 [0.2448–0.3091] | 0.3225 [0.2891–0.3530] | 0.2769 [0.2431–0.3057] | 884.0 / 749 | 128.487 |

Mean over held-out datasets, only for settings with at least two:

| method | norm | model | weights | seed | BN at test time | held-out sets | standard | oracle | em |
|---|---|---|---|---|---|---|---|---|---|
| fedavg | bn | efficientnet_b0 | images | 0 | global | 2 | 0.2501 | 0.2738 | 0.1682 |
| fedavg | bn | efficientnet_b0 | images | 0 | adabn | 2 | 0.2971 | 0.3306 | 0.3124 |
| fedbn | bn | efficientnet_b0 | images | 0 | client_avg | 2 | 0.3180 | 0.3310 | 0.3008 |
| fedbn | bn | efficientnet_b0 | images | 0 | adabn | 2 | 0.2744 | 0.3053 | 0.2782 |
| fedavg_frozenbn | bn | efficientnet_b0 | images | 0 | imagenet | 2 | 0.3056 | 0.3202 | 0.1964 |
| fedavg_frozenbn | bn | efficientnet_b0 | images | 0 | adabn | 2 | 0.2413 | 0.2872 | 0.2401 |
