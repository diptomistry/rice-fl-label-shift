# Federated results

Macro-F1 after the last round [95% CI from 1,000 resamples of test groups]. One training seed per row. standard / oracle / em are defined in label_shift.py; adabn and em use all unlabelled test images.

## Leave one client out (LOCO)

| held out | method | norm | model | weights | seed | BN at test time | standard | oracle | em | images / groups | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bd5 | fedavg | bn | mobilenetv2_100 | images | 1 | global | 0.3531 [0.3178–0.3833] | 0.3797 [0.3443–0.4096] | 0.2600 [0.2204–0.2987] | 2664 / 329 | 72.501 |
| bd5 | fedavg | bn | mobilenetv2_100 | images | 1 | adabn | 0.3339 [0.2944–0.3654] | 0.3477 [0.3060–0.3822] | 0.3595 [0.3210–0.3904] | 2664 / 329 | 72.501 |
| bd5 | fedbn | bn | mobilenetv2_100 | images | 1 | client_avg | 0.3747 [0.3344–0.4080] | 0.3827 [0.3417–0.4174] | 0.2255 [0.1939–0.2598] | 2664 / 329 | 70.318 |
| bd5 | fedbn | bn | mobilenetv2_100 | images | 1 | adabn | 0.3200 [0.2758–0.3539] | 0.3551 [0.3075–0.3929] | 0.3409 [0.2958–0.3779] | 2664 / 329 | 70.318 |
| bd5 | fedavg_frozenbn | bn | mobilenetv2_100 | images | 1 | imagenet | 0.4006 [0.3608–0.4431] | 0.4033 [0.3631–0.4459] | 0.2664 [0.2273–0.3109] | 2664 / 329 | 71.41 |
| bd5 | fedavg_frozenbn | bn | mobilenetv2_100 | images | 1 | adabn | 0.2674 [0.2279–0.2979] | 0.2851 [0.2453–0.3184] | 0.1617 [0.1313–0.1915] | 2664 / 329 | 71.41 |
| dhan_shomadhan | fedavg | bn | mobilenetv2_100 | images | 1 | global | 0.3065 [0.2781–0.3310] | 0.3271 [0.2968–0.3521] | 0.3021 [0.2744–0.3272] | 884 / 749 | 72.501 |
| dhan_shomadhan | fedavg | bn | mobilenetv2_100 | images | 1 | adabn | 0.3165 [0.2846–0.3440] | 0.3541 [0.3233–0.3814] | 0.3149 [0.2823–0.3458] | 884 / 749 | 72.501 |
| dhan_shomadhan | fedbn | bn | mobilenetv2_100 | images | 1 | client_avg | 0.2614 [0.2329–0.2892] | 0.3395 [0.3108–0.3667] | 0.2226 [0.2009–0.2433] | 884 / 749 | 70.318 |
| dhan_shomadhan | fedbn | bn | mobilenetv2_100 | images | 1 | adabn | 0.3263 [0.2915–0.3584] | 0.3852 [0.3523–0.4170] | 0.3411 [0.3061–0.3757] | 884 / 749 | 70.318 |
| dhan_shomadhan | fedavg_frozenbn | bn | mobilenetv2_100 | images | 1 | imagenet | 0.2591 [0.2333–0.2858] | 0.2930 [0.2658–0.3213] | 0.2797 [0.2577–0.2989] | 884 / 749 | 71.41 |
| dhan_shomadhan | fedavg_frozenbn | bn | mobilenetv2_100 | images | 1 | adabn | 0.2246 [0.1928–0.2561] | 0.3129 [0.2792–0.3422] | 0.1365 [0.1107–0.1624] | 884 / 749 | 71.41 |
| hasan_bf | fedavg | bn | mobilenetv2_100 | images | 1 | global | 0.3132 [0.2574–0.3579] | 0.3355 [0.2801–0.3829] | 0.2645 [0.2169–0.3050] | 1130 / 198 | 72.501 |
| hasan_bf | fedavg | bn | mobilenetv2_100 | images | 1 | adabn | 0.2693 [0.2232–0.3092] | 0.3064 [0.2568–0.3468] | 0.2530 [0.2034–0.2940] | 1130 / 198 | 72.501 |
| hasan_bf | fedbn | bn | mobilenetv2_100 | images | 1 | client_avg | 0.3461 [0.2885–0.3980] | 0.3638 [0.3020–0.4179] | 0.2149 [0.1737–0.2547] | 1130 / 198 | 70.318 |
| hasan_bf | fedbn | bn | mobilenetv2_100 | images | 1 | adabn | 0.2766 [0.2235–0.3208] | 0.2944 [0.2411–0.3369] | 0.2700 [0.2192–0.3136] | 1130 / 198 | 70.318 |
| hasan_bf | fedavg_frozenbn | bn | mobilenetv2_100 | images | 1 | imagenet | 0.3732 [0.3141–0.4281] | 0.4189 [0.3611–0.4753] | 0.3444 [0.2849–0.4003] | 1130 / 198 | 71.41 |
| hasan_bf | fedavg_frozenbn | bn | mobilenetv2_100 | images | 1 | adabn | 0.2016 [0.1627–0.2386] | 0.2060 [0.1682–0.2410] | 0.1669 [0.1326–0.2011] | 1130 / 198 | 71.41 |
| riceleafbd | fedavg | bn | mobilenetv2_100 | images | 1 | global | 0.4895 [0.4412–0.5370] | 0.5459 [0.4986–0.5936] | 0.4994 [0.4480–0.5494] | 1427 / 919 | 72.501 |
| riceleafbd | fedavg | bn | mobilenetv2_100 | images | 1 | adabn | 0.3296 [0.2853–0.3722] | 0.4220 [0.3757–0.4655] | 0.3242 [0.2774–0.3679] | 1427 / 919 | 72.501 |
| riceleafbd | fedbn | bn | mobilenetv2_100 | images | 1 | client_avg | 0.4719 [0.4209–0.5214] | 0.5192 [0.4655–0.5658] | 0.4427 [0.3944–0.4862] | 1427 / 919 | 70.318 |
| riceleafbd | fedbn | bn | mobilenetv2_100 | images | 1 | adabn | 0.3295 [0.2841–0.3712] | 0.4128 [0.3658–0.4545] | 0.3271 [0.2805–0.3690] | 1427 / 919 | 70.318 |
| riceleafbd | fedavg_frozenbn | bn | mobilenetv2_100 | images | 1 | imagenet | 0.6206 [0.5841–0.6578] | 0.7031 [0.6701–0.7370] | 0.6226 [0.5860–0.6611] | 1427 / 919 | 71.41 |
| riceleafbd | fedavg_frozenbn | bn | mobilenetv2_100 | images | 1 | adabn | 0.3299 [0.2902–0.3709] | 0.3766 [0.3380–0.4169] | 0.2599 [0.2269–0.2930] | 1427 / 919 | 71.41 |
| sethy | fedavg | bn | mobilenetv2_100 | images | 1 | global | 0.3961 [0.3561–0.4361] | 0.4368 [0.3937–0.4782] | 0.3640 [0.3145–0.4080] | 4794 / 255 | 72.501 |
| sethy | fedavg | bn | mobilenetv2_100 | images | 1 | adabn | 0.4299 [0.3900–0.4687] | 0.4975 [0.4535–0.5377] | 0.4418 [0.4014–0.4787] | 4794 / 255 | 72.501 |
| sethy | fedbn | bn | mobilenetv2_100 | images | 1 | client_avg | 0.4231 [0.3803–0.4623] | 0.4617 [0.4166–0.5030] | 0.4023 [0.3460–0.4508] | 4794 / 255 | 70.318 |
| sethy | fedbn | bn | mobilenetv2_100 | images | 1 | adabn | 0.4250 [0.3811–0.4638] | 0.4997 [0.4581–0.5389] | 0.4307 [0.3896–0.4677] | 4794 / 255 | 70.318 |
| sethy | fedavg_frozenbn | bn | mobilenetv2_100 | images | 1 | imagenet | 0.4751 [0.4242–0.5252] | 0.5342 [0.4796–0.5866] | 0.3963 [0.3418–0.4467] | 4794 / 255 | 71.41 |
| sethy | fedavg_frozenbn | bn | mobilenetv2_100 | images | 1 | adabn | 0.2434 [0.2026–0.2768] | 0.3654 [0.3235–0.4054] | 0.1705 [0.1411–0.2032] | 4794 / 255 | 71.41 |

Mean over held-out datasets, only for settings with at least two:

| method | norm | model | weights | seed | BN at test time | held-out sets | standard | oracle | em |
|---|---|---|---|---|---|---|---|---|---|
| fedavg | bn | mobilenetv2_100 | images | 1 | global | 5 | 0.3717 | 0.4050 | 0.3380 |
| fedavg | bn | mobilenetv2_100 | images | 1 | adabn | 5 | 0.3358 | 0.3855 | 0.3387 |
| fedbn | bn | mobilenetv2_100 | images | 1 | client_avg | 5 | 0.3754 | 0.4134 | 0.3016 |
| fedbn | bn | mobilenetv2_100 | images | 1 | adabn | 5 | 0.3355 | 0.3894 | 0.3420 |
| fedavg_frozenbn | bn | mobilenetv2_100 | images | 1 | imagenet | 5 | 0.4257 | 0.4705 | 0.3819 |
| fedavg_frozenbn | bn | mobilenetv2_100 | images | 1 | adabn | 5 | 0.2534 | 0.3092 | 0.1791 |
