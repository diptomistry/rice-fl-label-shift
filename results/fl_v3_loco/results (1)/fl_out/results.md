# Federated results

Macro-F1 after the last round [95% CI from 1,000 resamples of test groups]. One training seed per row. standard / oracle / em are defined in label_shift.py; adabn and em use all unlabelled test images.

## Leave one client out (LOCO)

| held out | method | norm | model | weights | seed | BN at test time | standard | oracle | em | images / groups | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bd5 | fedavg | bn | mobilenetv2_100 | images | 0 | global | 0.3600 [0.3088–0.4082] | 0.3683 [0.3172–0.4192] | 0.2796 [0.2316–0.3213] | 2664 / 329 | 72.501 |
| bd5 | fedavg | bn | mobilenetv2_100 | images | 0 | adabn | 0.3080 [0.2692–0.3384] | 0.3447 [0.3037–0.3767] | 0.3106 [0.2759–0.3403] | 2664 / 329 | 72.501 |
| dhan_shomadhan | fedavg | bn | mobilenetv2_100 | images | 0 | global | 0.3889 [0.3563–0.4195] | 0.4070 [0.3748–0.4365] | 0.3683 [0.3383–0.3966] | 884 / 749 | 72.501 |
| dhan_shomadhan | fedavg | bn | mobilenetv2_100 | images | 0 | adabn | 0.3401 [0.3074–0.3685] | 0.3805 [0.3478–0.4117] | 0.3412 [0.3083–0.3749] | 884 / 749 | 72.501 |
| hasan_bf | fedavg | bn | mobilenetv2_100 | images | 0 | global | 0.2938 [0.2373–0.3429] | 0.3463 [0.2872–0.3990] | 0.2125 [0.1680–0.2594] | 1130 / 198 | 72.501 |
| hasan_bf | fedavg | bn | mobilenetv2_100 | images | 0 | adabn | 0.2621 [0.2118–0.3065] | 0.3070 [0.2560–0.3514] | 0.2712 [0.2181–0.3187] | 1130 / 198 | 72.501 |
| riceleafbd | fedavg | bn | mobilenetv2_100 | images | 0 | global | 0.4528 [0.4157–0.4838] | 0.5200 [0.4855–0.5496] | 0.4272 [0.3915–0.4589] | 1427 / 919 | 72.501 |
| riceleafbd | fedavg | bn | mobilenetv2_100 | images | 0 | adabn | 0.3670 [0.3140–0.4143] | 0.4548 [0.4044–0.4967] | 0.3696 [0.3139–0.4191] | 1427 / 919 | 72.501 |
| sethy | fedavg | bn | mobilenetv2_100 | images | 0 | global | 0.4210 [0.3805–0.4592] | 0.4541 [0.4120–0.4907] | 0.3604 [0.3211–0.4006] | 4794 / 255 | 72.501 |
| sethy | fedavg | bn | mobilenetv2_100 | images | 0 | adabn | 0.4808 [0.4397–0.5174] | 0.5400 [0.4946–0.5784] | 0.4807 [0.4413–0.5144] | 4794 / 255 | 72.501 |
| bd5 | fedbn | bn | mobilenetv2_100 | images | 0 | client_avg | 0.4937 [0.4549–0.5247] | 0.4933 [0.4548–0.5239] | 0.3647 [0.3095–0.4120] | 2664 / 329 | 70.318 |
| bd5 | fedbn | bn | mobilenetv2_100 | images | 0 | adabn | 0.3260 [0.2865–0.3600] | 0.3483 [0.3082–0.3797] | 0.3325 [0.2970–0.3655] | 2664 / 329 | 70.318 |
| dhan_shomadhan | fedbn | bn | mobilenetv2_100 | images | 0 | client_avg | 0.4330 [0.4017–0.4629] | 0.4338 [0.4039–0.4641] | 0.4521 [0.4213–0.4817] | 884 / 749 | 70.318 |
| dhan_shomadhan | fedbn | bn | mobilenetv2_100 | images | 0 | adabn | 0.2921 [0.2621–0.3210] | 0.3452 [0.3142–0.3737] | 0.2935 [0.2637–0.3195] | 884 / 749 | 70.318 |
| hasan_bf | fedbn | bn | mobilenetv2_100 | images | 0 | client_avg | 0.2409 [0.1897–0.2847] | 0.2713 [0.2202–0.3214] | 0.1620 [0.1255–0.2001] | 1130 / 198 | 70.318 |
| hasan_bf | fedbn | bn | mobilenetv2_100 | images | 0 | adabn | 0.2614 [0.2117–0.3043] | 0.2797 [0.2316–0.3237] | 0.2629 [0.2136–0.3044] | 1130 / 198 | 70.318 |
| riceleafbd | fedbn | bn | mobilenetv2_100 | images | 0 | client_avg | 0.3483 [0.3201–0.3714] | 0.4012 [0.3737–0.4249] | 0.2970 [0.2704–0.3272] | 1427 / 919 | 70.318 |
| riceleafbd | fedbn | bn | mobilenetv2_100 | images | 0 | adabn | 0.3657 [0.3047–0.4172] | 0.4293 [0.3637–0.4790] | 0.3592 [0.3001–0.4062] | 1427 / 919 | 70.318 |
| sethy | fedbn | bn | mobilenetv2_100 | images | 0 | client_avg | 0.4225 [0.3794–0.4647] | 0.4644 [0.4178–0.5090] | 0.3800 [0.3336–0.4250] | 4794 / 255 | 70.318 |
| sethy | fedbn | bn | mobilenetv2_100 | images | 0 | adabn | 0.4587 [0.4181–0.4982] | 0.5074 [0.4612–0.5496] | 0.4570 [0.4182–0.4928] | 4794 / 255 | 70.318 |
| bd5 | fedavg_frozenbn | bn | mobilenetv2_100 | images | 0 | imagenet | 0.3198 [0.2830–0.3588] | 0.3230 [0.2854–0.3614] | 0.1379 [0.1093–0.1693] | 2664 / 329 | 71.41 |
| bd5 | fedavg_frozenbn | bn | mobilenetv2_100 | images | 0 | adabn | 0.3100 [0.2698–0.3467] | 0.4355 [0.3932–0.4698] | 0.2956 [0.2548–0.3321] | 2664 / 329 | 71.41 |
| dhan_shomadhan | fedavg_frozenbn | bn | mobilenetv2_100 | images | 0 | imagenet | 0.2491 [0.2227–0.2744] | 0.2756 [0.2489–0.3020] | 0.2507 [0.2245–0.2765] | 884 / 749 | 71.41 |
| dhan_shomadhan | fedavg_frozenbn | bn | mobilenetv2_100 | images | 0 | adabn | 0.2364 [0.2056–0.2665] | 0.2632 [0.2324–0.2917] | 0.2570 [0.2240–0.2862] | 884 / 749 | 71.41 |
| hasan_bf | fedavg_frozenbn | bn | mobilenetv2_100 | images | 0 | imagenet | 0.3506 [0.2982–0.3996] | 0.4126 [0.3600–0.4620] | 0.2955 [0.2505–0.3379] | 1130 / 198 | 71.41 |
| hasan_bf | fedavg_frozenbn | bn | mobilenetv2_100 | images | 0 | adabn | 0.2540 [0.2079–0.2939] | 0.2585 [0.2124–0.2976] | 0.2406 [0.1981–0.2779] | 1130 / 198 | 71.41 |
| riceleafbd | fedavg_frozenbn | bn | mobilenetv2_100 | images | 0 | imagenet | 0.6624 [0.6277–0.6901] | 0.7359 [0.7052–0.7608] | 0.6740 [0.6402–0.7014] | 1427 / 919 | 71.41 |
| riceleafbd | fedavg_frozenbn | bn | mobilenetv2_100 | images | 0 | adabn | 0.3125 [0.2736–0.3516] | 0.3755 [0.3257–0.4208] | 0.1997 [0.1697–0.2315] | 1427 / 919 | 71.41 |
| sethy | fedavg_frozenbn | bn | mobilenetv2_100 | images | 0 | imagenet | 0.4806 [0.4240–0.5358] | 0.5165 [0.4585–0.5733] | 0.3960 [0.3396–0.4485] | 4794 / 255 | 71.41 |
| sethy | fedavg_frozenbn | bn | mobilenetv2_100 | images | 0 | adabn | 0.3357 [0.2911–0.3787] | 0.3588 [0.3111–0.4033] | 0.2552 [0.2189–0.2905] | 4794 / 255 | 71.41 |

Mean over held-out datasets, only for settings with at least two:

| method | norm | model | weights | seed | BN at test time | held-out sets | standard | oracle | em |
|---|---|---|---|---|---|---|---|---|---|
| fedavg | bn | mobilenetv2_100 | images | 0 | global | 5 | 0.3833 | 0.4191 | 0.3296 |
| fedavg | bn | mobilenetv2_100 | images | 0 | adabn | 5 | 0.3516 | 0.4054 | 0.3547 |
| fedbn | bn | mobilenetv2_100 | images | 0 | client_avg | 5 | 0.3877 | 0.4128 | 0.3312 |
| fedbn | bn | mobilenetv2_100 | images | 0 | adabn | 5 | 0.3408 | 0.3820 | 0.3410 |
| fedavg_frozenbn | bn | mobilenetv2_100 | images | 0 | imagenet | 5 | 0.4125 | 0.4527 | 0.3508 |
| fedavg_frozenbn | bn | mobilenetv2_100 | images | 0 | adabn | 5 | 0.2897 | 0.3383 | 0.2496 |
