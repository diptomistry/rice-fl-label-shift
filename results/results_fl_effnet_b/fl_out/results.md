# Federated results

Macro-F1 after the last round [95% CI from 1,000 resamples of test groups]. One training seed per row. standard / oracle / em are defined in label_shift.py; adabn and em use all unlabelled test images.

## Leave one client out (LOCO)

| held out | method | norm | model | weights | seed | BN at test time | standard | oracle | em | images / groups | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|
| hasan_bf | fedavg | bn | efficientnet_b0 | images | 0 | global | 0.3315 [0.2790–0.3779] | 0.3500 [0.2961–0.3971] | 0.2458 [0.2018–0.2862] | 1130 / 198 | 129.832 |
| hasan_bf | fedavg | bn | efficientnet_b0 | images | 0 | adabn | 0.2851 [0.2337–0.3289] | 0.3093 [0.2624–0.3490] | 0.2833 [0.2318–0.3251] | 1130 / 198 | 129.832 |
| hasan_bf | fedbn | bn | efficientnet_b0 | images | 0 | client_avg | 0.3626 [0.3048–0.4099] | 0.3976 [0.3427–0.4440] | 0.2991 [0.2477–0.3464] | 1130 / 198 | 127.143 |
| hasan_bf | fedbn | bn | efficientnet_b0 | images | 0 | adabn | 0.2976 [0.2467–0.3413] | 0.3197 [0.2740–0.3591] | 0.2909 [0.2398–0.3339] | 1130 / 198 | 127.143 |
| hasan_bf | fedavg_frozenbn | bn | efficientnet_b0 | images | 0 | imagenet | 0.3675 [0.3173–0.4088] | 0.4306 [0.3827–0.4702] | 0.3428 [0.2956–0.3803] | 1130 / 198 | 128.487 |
| hasan_bf | fedavg_frozenbn | bn | efficientnet_b0 | images | 0 | adabn | 0.3067 [0.2617–0.3447] | 0.3296 [0.2832–0.3691] | 0.2802 [0.2354–0.3168] | 1130 / 198 | 128.487 |
| riceleafbd | fedavg | bn | efficientnet_b0 | images | 0 | global | 0.3667 [0.3225–0.4096] | 0.4189 [0.3757–0.4570] | 0.2947 [0.2589–0.3330] | 1427 / 919 | 129.832 |
| riceleafbd | fedavg | bn | efficientnet_b0 | images | 0 | adabn | 0.3868 [0.3321–0.4341] | 0.4740 [0.4177–0.5203] | 0.3848 [0.3317–0.4318] | 1427 / 919 | 129.832 |
| riceleafbd | fedbn | bn | efficientnet_b0 | images | 0 | client_avg | 0.2737 [0.2389–0.3157] | 0.3011 [0.2648–0.3442] | 0.2181 [0.1878–0.2536] | 1427 / 919 | 127.143 |
| riceleafbd | fedbn | bn | efficientnet_b0 | images | 0 | adabn | 0.3896 [0.3260–0.4417] | 0.4584 [0.3951–0.5076] | 0.4003 [0.3356–0.4510] | 1427 / 919 | 127.143 |
| riceleafbd | fedavg_frozenbn | bn | efficientnet_b0 | images | 0 | imagenet | 0.6422 [0.6003–0.6811] | 0.6914 [0.6505–0.7269] | 0.6406 [0.5912–0.6816] | 1427 / 919 | 128.487 |
| riceleafbd | fedavg_frozenbn | bn | efficientnet_b0 | images | 0 | adabn | 0.3801 [0.3458–0.4072] | 0.4509 [0.4141–0.4807] | 0.3696 [0.3330–0.4002] | 1427 / 919 | 128.487 |
| sethy | fedavg | bn | efficientnet_b0 | images | 0 | global | 0.4351 [0.3892–0.4756] | 0.4722 [0.4289–0.5124] | 0.4242 [0.3801–0.4633] | 4794 / 255 | 129.832 |
| sethy | fedavg | bn | efficientnet_b0 | images | 0 | adabn | 0.4249 [0.3838–0.4630] | 0.4630 [0.4180–0.5072] | 0.4256 [0.3860–0.4618] | 4794 / 255 | 129.832 |
| sethy | fedbn | bn | efficientnet_b0 | images | 0 | client_avg | 0.3810 [0.3337–0.4259] | 0.4033 [0.3523–0.4507] | 0.3308 [0.2837–0.3849] | 4794 / 255 | 127.143 |
| sethy | fedbn | bn | efficientnet_b0 | images | 0 | adabn | 0.4278 [0.3842–0.4669] | 0.4660 [0.4192–0.5077] | 0.4309 [0.3881–0.4681] | 4794 / 255 | 127.143 |
| sethy | fedavg_frozenbn | bn | efficientnet_b0 | images | 0 | imagenet | 0.5807 [0.5306–0.6255] | 0.6139 [0.5650–0.6587] | 0.5645 [0.5041–0.6154] | 4794 / 255 | 128.487 |
| sethy | fedavg_frozenbn | bn | efficientnet_b0 | images | 0 | adabn | 0.2559 [0.2164–0.2929] | 0.2996 [0.2582–0.3402] | 0.2436 [0.2085–0.2802] | 4794 / 255 | 128.487 |

Mean over held-out datasets, only for settings with at least two:

| method | norm | model | weights | seed | BN at test time | held-out sets | standard | oracle | em |
|---|---|---|---|---|---|---|---|---|---|
| fedavg | bn | efficientnet_b0 | images | 0 | global | 3 | 0.3778 | 0.4137 | 0.3215 |
| fedavg | bn | efficientnet_b0 | images | 0 | adabn | 3 | 0.3656 | 0.4155 | 0.3646 |
| fedbn | bn | efficientnet_b0 | images | 0 | client_avg | 3 | 0.3391 | 0.3673 | 0.2827 |
| fedbn | bn | efficientnet_b0 | images | 0 | adabn | 3 | 0.3716 | 0.4147 | 0.3740 |
| fedavg_frozenbn | bn | efficientnet_b0 | images | 0 | imagenet | 3 | 0.5301 | 0.5786 | 0.5160 |
| fedavg_frozenbn | bn | efficientnet_b0 | images | 0 | adabn | 3 | 0.3142 | 0.3601 | 0.2978 |
