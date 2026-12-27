# Federated results

Macro-F1 after the last round [95% CI from 1,000 resamples of test groups]. One training seed per row. standard / oracle / em are defined in label_shift.py; adabn and em use all unlabelled test images.

## Leave one client out (LOCO)

| held out | method | norm | model | weights | seed | BN at test time | standard | oracle | em | images / groups | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bd5 | fedavg | bn | mobilenetv2_100 | groups | 2 | global | 0.3919 [0.3468–0.4325] | 0.4035 [0.3591–0.4455] | 0.2477 [0.2094–0.2837] | 2664 / 329 | 72.501 |
| bd5 | fedavg | bn | mobilenetv2_100 | groups | 2 | adabn | 0.3365 [0.2980–0.3626] | 0.3693 [0.3258–0.3984] | 0.3315 [0.2963–0.3594] | 2664 / 329 | 72.501 |
| bd5 | fedbn | bn | mobilenetv2_100 | groups | 2 | client_avg | 0.4659 [0.4190–0.5018] | 0.4675 [0.4207–0.5014] | 0.2531 [0.2109–0.2843] | 2664 / 329 | 70.318 |
| bd5 | fedbn | bn | mobilenetv2_100 | groups | 2 | adabn | 0.3294 [0.2886–0.3568] | 0.3384 [0.2944–0.3659] | 0.3113 [0.2678–0.3371] | 2664 / 329 | 70.318 |
| bd5 | fedavg_frozenbn | bn | mobilenetv2_100 | groups | 2 | imagenet | 0.3565 [0.3162–0.3983] | 0.3834 [0.3432–0.4245] | 0.1889 [0.1565–0.2213] | 2664 / 329 | 71.41 |
| bd5 | fedavg_frozenbn | bn | mobilenetv2_100 | groups | 2 | adabn | 0.3296 [0.2948–0.3604] | 0.3396 [0.3041–0.3728] | 0.2418 [0.2053–0.2790] | 2664 / 329 | 71.41 |
| dhan_shomadhan | fedavg | bn | mobilenetv2_100 | groups | 2 | global | 0.3265 [0.3007–0.3508] | 0.3412 [0.3122–0.3682] | 0.2892 [0.2674–0.3089] | 884 / 749 | 72.501 |
| dhan_shomadhan | fedavg | bn | mobilenetv2_100 | groups | 2 | adabn | 0.3146 [0.2851–0.3458] | 0.3422 [0.3127–0.3710] | 0.3267 [0.2966–0.3564] | 884 / 749 | 72.501 |
| dhan_shomadhan | fedbn | bn | mobilenetv2_100 | groups | 2 | client_avg | 0.2980 [0.2700–0.3259] | 0.3023 [0.2741–0.3312] | 0.3003 [0.2773–0.3206] | 884 / 749 | 70.318 |
| dhan_shomadhan | fedbn | bn | mobilenetv2_100 | groups | 2 | adabn | 0.3153 [0.2847–0.3464] | 0.3418 [0.3119–0.3711] | 0.3268 [0.2965–0.3568] | 884 / 749 | 70.318 |
| dhan_shomadhan | fedavg_frozenbn | bn | mobilenetv2_100 | groups | 2 | imagenet | 0.2734 [0.2477–0.3004] | 0.2981 [0.2733–0.3267] | 0.3028 [0.2788–0.3284] | 884 / 749 | 71.41 |
| dhan_shomadhan | fedavg_frozenbn | bn | mobilenetv2_100 | groups | 2 | adabn | 0.2957 [0.2642–0.3243] | 0.3000 [0.2691–0.3281] | 0.2785 [0.2512–0.3036] | 884 / 749 | 71.41 |
| hasan_bf | fedavg | bn | mobilenetv2_100 | groups | 2 | global | 0.2783 [0.2332–0.3196] | 0.3209 [0.2734–0.3640] | 0.2397 [0.1907–0.2848] | 1130 / 198 | 72.501 |
| hasan_bf | fedavg | bn | mobilenetv2_100 | groups | 2 | adabn | 0.2358 [0.1950–0.2748] | 0.2630 [0.2234–0.3024] | 0.2177 [0.1764–0.2597] | 1130 / 198 | 72.501 |
| hasan_bf | fedbn | bn | mobilenetv2_100 | groups | 2 | client_avg | 0.2727 [0.2316–0.3114] | 0.2860 [0.2450–0.3239] | 0.2386 [0.2002–0.2730] | 1130 / 198 | 70.318 |
| hasan_bf | fedbn | bn | mobilenetv2_100 | groups | 2 | adabn | 0.2233 [0.1828–0.2589] | 0.2335 [0.1898–0.2712] | 0.2220 [0.1825–0.2568] | 1130 / 198 | 70.318 |
| hasan_bf | fedavg_frozenbn | bn | mobilenetv2_100 | groups | 2 | imagenet | 0.3539 [0.3031–0.3941] | 0.3979 [0.3476–0.4374] | 0.3497 [0.2986–0.3934] | 1130 / 198 | 71.41 |
| hasan_bf | fedavg_frozenbn | bn | mobilenetv2_100 | groups | 2 | adabn | 0.1959 [0.1538–0.2357] | 0.2066 [0.1657–0.2463] | 0.1313 [0.1014–0.1594] | 1130 / 198 | 71.41 |
| riceleafbd | fedavg | bn | mobilenetv2_100 | groups | 2 | global | 0.4765 [0.4275–0.5198] | 0.5058 [0.4574–0.5481] | 0.4190 [0.3703–0.4653] | 1427 / 919 | 72.501 |
| riceleafbd | fedavg | bn | mobilenetv2_100 | groups | 2 | adabn | 0.4030 [0.3415–0.4522] | 0.5035 [0.4376–0.5530] | 0.4237 [0.3560–0.4785] | 1427 / 919 | 72.501 |
| riceleafbd | fedbn | bn | mobilenetv2_100 | groups | 2 | client_avg | 0.4987 [0.4469–0.5551] | 0.5104 [0.4556–0.5661] | 0.3943 [0.3480–0.4449] | 1427 / 919 | 70.318 |
| riceleafbd | fedbn | bn | mobilenetv2_100 | groups | 2 | adabn | 0.4417 [0.3855–0.4887] | 0.5226 [0.4689–0.5677] | 0.4326 [0.3657–0.4857] | 1427 / 919 | 70.318 |
| riceleafbd | fedavg_frozenbn | bn | mobilenetv2_100 | groups | 2 | imagenet | 0.5956 [0.5613–0.6251] | 0.6542 [0.6219–0.6813] | 0.5932 [0.5538–0.6281] | 1427 / 919 | 71.41 |
| riceleafbd | fedavg_frozenbn | bn | mobilenetv2_100 | groups | 2 | adabn | 0.1944 [0.1654–0.2184] | 0.3940 [0.3658–0.4171] | 0.1048 [0.0799–0.1264] | 1427 / 919 | 71.41 |
| sethy | fedavg | bn | mobilenetv2_100 | groups | 2 | global | 0.4736 [0.4253–0.5229] | 0.5092 [0.4626–0.5545] | 0.4162 [0.3672–0.4658] | 4794 / 255 | 72.501 |
| sethy | fedavg | bn | mobilenetv2_100 | groups | 2 | adabn | 0.4523 [0.4105–0.4897] | 0.5075 [0.4631–0.5494] | 0.4386 [0.4013–0.4719] | 4794 / 255 | 72.501 |
| sethy | fedbn | bn | mobilenetv2_100 | groups | 2 | client_avg | 0.4281 [0.3718–0.4766] | 0.4655 [0.4109–0.5138] | 0.3919 [0.3396–0.4414] | 4794 / 255 | 70.318 |
| sethy | fedbn | bn | mobilenetv2_100 | groups | 2 | adabn | 0.4403 [0.3978–0.4840] | 0.4998 [0.4507–0.5474] | 0.4394 [0.3963–0.4821] | 4794 / 255 | 70.318 |
| sethy | fedavg_frozenbn | bn | mobilenetv2_100 | groups | 2 | imagenet | 0.5549 [0.5052–0.6052] | 0.5657 [0.5132–0.6182] | 0.5239 [0.4676–0.5753] | 4794 / 255 | 71.41 |
| sethy | fedavg_frozenbn | bn | mobilenetv2_100 | groups | 2 | adabn | 0.3298 [0.2866–0.3717] | 0.4576 [0.4160–0.5028] | 0.1933 [0.1533–0.2284] | 4794 / 255 | 71.41 |

Mean over held-out datasets, only for settings with at least two:

| method | norm | model | weights | seed | BN at test time | held-out sets | standard | oracle | em |
|---|---|---|---|---|---|---|---|---|---|
| fedavg | bn | mobilenetv2_100 | groups | 2 | global | 5 | 0.3894 | 0.4161 | 0.3224 |
| fedavg | bn | mobilenetv2_100 | groups | 2 | adabn | 5 | 0.3485 | 0.3971 | 0.3476 |
| fedbn | bn | mobilenetv2_100 | groups | 2 | client_avg | 5 | 0.3927 | 0.4063 | 0.3157 |
| fedbn | bn | mobilenetv2_100 | groups | 2 | adabn | 5 | 0.3500 | 0.3872 | 0.3464 |
| fedavg_frozenbn | bn | mobilenetv2_100 | groups | 2 | imagenet | 5 | 0.4269 | 0.4599 | 0.3917 |
| fedavg_frozenbn | bn | mobilenetv2_100 | groups | 2 | adabn | 5 | 0.2691 | 0.3395 | 0.1899 |
