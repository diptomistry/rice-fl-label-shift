# Federated results

Macro-F1 after the last round [95% CI from 1,000 resamples of test groups]. One training seed per row. standard / oracle / em are defined in label_shift.py; adabn and em use all unlabelled test images.

## Leave one client out (LOCO)

| held out | method | norm | model | weights | seed | BN at test time | standard | oracle | em | images / groups | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bd5 | fedavg | bn | mobilenetv2_100 | images | 2 | global | 0.4115 [0.3652–0.4488] | 0.4147 [0.3676–0.4516] | 0.2856 [0.2520–0.3175] | 2664 / 329 | 72.501 |
| bd5 | fedavg | bn | mobilenetv2_100 | images | 2 | adabn | 0.3426 [0.2986–0.3777] | 0.3714 [0.3218–0.4064] | 0.3385 [0.3057–0.3632] | 2664 / 329 | 72.501 |
| bd5 | fedbn | bn | mobilenetv2_100 | images | 2 | client_avg | 0.2800 [0.2427–0.3155] | 0.2921 [0.2532–0.3280] | 0.1821 [0.1492–0.2152] | 2664 / 329 | 70.318 |
| bd5 | fedbn | bn | mobilenetv2_100 | images | 2 | adabn | 0.3387 [0.2998–0.3695] | 0.3550 [0.3157–0.3855] | 0.2899 [0.2561–0.3224] | 2664 / 329 | 70.318 |
| bd5 | fedavg_frozenbn | bn | mobilenetv2_100 | images | 2 | imagenet | 0.3230 [0.2889–0.3527] | 0.3327 [0.2956–0.3687] | 0.2478 [0.2146–0.2787] | 2664 / 329 | 71.41 |
| bd5 | fedavg_frozenbn | bn | mobilenetv2_100 | images | 2 | adabn | 0.3004 [0.2678–0.3252] | 0.3111 [0.2775–0.3370] | 0.2135 [0.1796–0.2462] | 2664 / 329 | 71.41 |
| dhan_shomadhan | fedavg | bn | mobilenetv2_100 | images | 2 | global | 0.2971 [0.2741–0.3214] | 0.3155 [0.2902–0.3414] | 0.3066 [0.2831–0.3294] | 884 / 749 | 72.501 |
| dhan_shomadhan | fedavg | bn | mobilenetv2_100 | images | 2 | adabn | 0.2942 [0.2612–0.3215] | 0.3354 [0.3054–0.3626] | 0.2930 [0.2641–0.3219] | 884 / 749 | 72.501 |
| dhan_shomadhan | fedbn | bn | mobilenetv2_100 | images | 2 | client_avg | 0.2938 [0.2668–0.3207] | 0.3051 [0.2782–0.3327] | 0.2872 [0.2633–0.3088] | 884 / 749 | 70.318 |
| dhan_shomadhan | fedbn | bn | mobilenetv2_100 | images | 2 | adabn | 0.2754 [0.2450–0.3056] | 0.3306 [0.2990–0.3583] | 0.2876 [0.2572–0.3163] | 884 / 749 | 70.318 |
| dhan_shomadhan | fedavg_frozenbn | bn | mobilenetv2_100 | images | 2 | imagenet | 0.3242 [0.2924–0.3553] | 0.3481 [0.3172–0.3787] | 0.3548 [0.3251–0.3880] | 884 / 749 | 71.41 |
| dhan_shomadhan | fedavg_frozenbn | bn | mobilenetv2_100 | images | 2 | adabn | 0.3218 [0.2926–0.3511] | 0.3299 [0.3008–0.3601] | 0.2857 [0.2563–0.3144] | 884 / 749 | 71.41 |
| hasan_bf | fedavg | bn | mobilenetv2_100 | images | 2 | global | 0.3389 [0.2848–0.3931] | 0.3526 [0.2993–0.4037] | 0.2846 [0.2366–0.3302] | 1130 / 198 | 72.501 |
| hasan_bf | fedavg | bn | mobilenetv2_100 | images | 2 | adabn | 0.2488 [0.2044–0.2895] | 0.2826 [0.2392–0.3223] | 0.2158 [0.1745–0.2565] | 1130 / 198 | 72.501 |
| hasan_bf | fedbn | bn | mobilenetv2_100 | images | 2 | client_avg | 0.3825 [0.3208–0.4420] | 0.3960 [0.3353–0.4541] | 0.3040 [0.2411–0.3650] | 1130 / 198 | 70.318 |
| hasan_bf | fedbn | bn | mobilenetv2_100 | images | 2 | adabn | 0.2481 [0.2103–0.2855] | 0.2724 [0.2304–0.3083] | 0.2466 [0.2091–0.2831] | 1130 / 198 | 70.318 |
| hasan_bf | fedavg_frozenbn | bn | mobilenetv2_100 | images | 2 | imagenet | 0.3674 [0.3181–0.4123] | 0.4269 [0.3787–0.4721] | 0.2735 [0.2326–0.3117] | 1130 / 198 | 71.41 |
| hasan_bf | fedavg_frozenbn | bn | mobilenetv2_100 | images | 2 | adabn | 0.2299 [0.1891–0.2656] | 0.2445 [0.2036–0.2812] | 0.1351 [0.1012–0.1681] | 1130 / 198 | 71.41 |
| riceleafbd | fedavg | bn | mobilenetv2_100 | images | 2 | global | 0.4164 [0.3665–0.4733] | 0.4948 [0.4418–0.5511] | 0.3296 [0.2853–0.3795] | 1427 / 919 | 72.501 |
| riceleafbd | fedavg | bn | mobilenetv2_100 | images | 2 | adabn | 0.3776 [0.3275–0.4199] | 0.4756 [0.4172–0.5220] | 0.3656 [0.3127–0.4093] | 1427 / 919 | 72.501 |
| riceleafbd | fedbn | bn | mobilenetv2_100 | images | 2 | client_avg | 0.4615 [0.4112–0.5104] | 0.5026 [0.4546–0.5479] | 0.4441 [0.3910–0.4952] | 1427 / 919 | 70.318 |
| riceleafbd | fedbn | bn | mobilenetv2_100 | images | 2 | adabn | 0.3906 [0.3408–0.4308] | 0.4699 [0.4153–0.5165] | 0.3883 [0.3386–0.4304] | 1427 / 919 | 70.318 |
| riceleafbd | fedavg_frozenbn | bn | mobilenetv2_100 | images | 2 | imagenet | 0.6334 [0.5948–0.6647] | 0.7292 [0.6951–0.7556] | 0.6269 [0.5886–0.6590] | 1427 / 919 | 71.41 |
| riceleafbd | fedavg_frozenbn | bn | mobilenetv2_100 | images | 2 | adabn | 0.2114 [0.1806–0.2386] | 0.4189 [0.3861–0.4467] | 0.0669 [0.0502–0.0857] | 1427 / 919 | 71.41 |
| sethy | fedavg | bn | mobilenetv2_100 | images | 2 | global | 0.4451 [0.3974–0.4911] | 0.5030 [0.4531–0.5541] | 0.4295 [0.3811–0.4758] | 4794 / 255 | 72.501 |
| sethy | fedavg | bn | mobilenetv2_100 | images | 2 | adabn | 0.4639 [0.4181–0.5051] | 0.5358 [0.4837–0.5822] | 0.4752 [0.4333–0.5130] | 4794 / 255 | 72.501 |
| sethy | fedbn | bn | mobilenetv2_100 | images | 2 | client_avg | 0.4668 [0.4246–0.5101] | 0.5056 [0.4562–0.5535] | 0.4699 [0.4224–0.5173] | 4794 / 255 | 70.318 |
| sethy | fedbn | bn | mobilenetv2_100 | images | 2 | adabn | 0.4477 [0.4044–0.4857] | 0.5018 [0.4534–0.5498] | 0.4541 [0.4113–0.4916] | 4794 / 255 | 70.318 |
| sethy | fedavg_frozenbn | bn | mobilenetv2_100 | images | 2 | imagenet | 0.4885 [0.4395–0.5366] | 0.5660 [0.5122–0.6172] | 0.4224 [0.3686–0.4725] | 4794 / 255 | 71.41 |
| sethy | fedavg_frozenbn | bn | mobilenetv2_100 | images | 2 | adabn | 0.3307 [0.2882–0.3706] | 0.4836 [0.4388–0.5314] | 0.2121 [0.1723–0.2474] | 4794 / 255 | 71.41 |

Mean over held-out datasets, only for settings with at least two:

| method | norm | model | weights | seed | BN at test time | held-out sets | standard | oracle | em |
|---|---|---|---|---|---|---|---|---|---|
| fedavg | bn | mobilenetv2_100 | images | 2 | global | 5 | 0.3818 | 0.4161 | 0.3272 |
| fedavg | bn | mobilenetv2_100 | images | 2 | adabn | 5 | 0.3454 | 0.4002 | 0.3376 |
| fedbn | bn | mobilenetv2_100 | images | 2 | client_avg | 5 | 0.3769 | 0.4003 | 0.3375 |
| fedbn | bn | mobilenetv2_100 | images | 2 | adabn | 5 | 0.3401 | 0.3859 | 0.3333 |
| fedavg_frozenbn | bn | mobilenetv2_100 | images | 2 | imagenet | 5 | 0.4273 | 0.4806 | 0.3851 |
| fedavg_frozenbn | bn | mobilenetv2_100 | images | 2 | adabn | 5 | 0.2788 | 0.3576 | 0.1826 |
