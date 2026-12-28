# Federated results

Macro-F1 after the last round [95% CI from 1,000 resamples of test groups]. One training seed per row. standard / oracle / em are defined in label_shift.py; adabn and em use all unlabelled test images.

## Aborted runs (no score)

| run | reason |
|---|---|
| loco-dhan_shomadhan__fedavg_frozenbn__bn__efficientnet_b0__w-images__s1 | non-finite training loss in round 6, client sethy |

## In federation, standard

| method | norm | model | weights | seed | mean over clients | worst client | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fedavg | bn | efficientnet_b0 | images | 1 | 0.6314 [0.5750–0.6639] | dhan_shomadhan 0.4444 | 0.6566 [0.5343–0.7362] | 0.4444 [0.3728–0.5062] | 0.5137 [0.3587–0.6194] | 0.7547 [0.6918–0.8090] | 0.7875 [0.6612–0.8725] | 162.29 |
| fedbn | bn | efficientnet_b0 | images | 1 | 0.8263 [0.7740–0.8476] | hasan_bf 0.6242 | 0.9788 [0.9509–0.9952] | 0.6876 [0.5976–0.7712] | 0.6242 [0.4274–0.6943] | 0.9441 [0.9119–0.9719] | 0.8970 [0.8095–0.9563] | 158.929 |
| fedavg_frozenbn | bn | efficientnet_b0 | images | 1 | 0.8608 [0.8149–0.8821] | hasan_bf 0.7405 | 0.9945 [0.9753–1.0000] | 0.7605 [0.6843–0.8263] | 0.7405 [0.5511–0.8221] | 0.8894 [0.8453–0.9282] | 0.9189 [0.8350–0.9740] | 160.609 |

## In federation, oracle

| method | norm | model | weights | seed | mean over clients | worst client | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fedavg | bn | efficientnet_b0 | images | 1 | 0.6572 [0.6021–0.6906] | dhan_shomadhan 0.4513 | 0.6571 [0.5318–0.7353] | 0.4513 [0.3831–0.5109] | 0.5429 [0.3969–0.6771] | 0.7974 [0.7367–0.8495] | 0.8374 [0.7164–0.9243] | 162.29 |
| fedbn | bn | efficientnet_b0 | images | 1 | 0.8698 [0.8230–0.8907] | hasan_bf 0.7011 | 0.9838 [0.9559–0.9976] | 0.7976 [0.7196–0.8636] | 0.7011 [0.5091–0.7781] | 0.9482 [0.9148–0.9778] | 0.9183 [0.8447–0.9688] | 158.929 |
| fedavg_frozenbn | bn | efficientnet_b0 | images | 1 | 0.8887 [0.8566–0.9127] | hasan_bf 0.7626 | 0.9928 [0.9722–1.0000] | 0.7914 [0.7187–0.8575] | 0.7626 [0.6323–0.8436] | 0.9424 [0.9033–0.9744] | 0.9545 [0.8637–1.0000] | 160.609 |

## In federation, em

| method | norm | model | weights | seed | mean over clients | worst client | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fedavg | bn | efficientnet_b0 | images | 1 | 0.6121 [0.5560–0.6506] | dhan_shomadhan 0.4632 | 0.5623 [0.4122–0.6785] | 0.4632 [0.3925–0.5276] | 0.4683 [0.3170–0.6079] | 0.7950 [0.7352–0.8469] | 0.7718 [0.6399–0.8677] | 162.29 |
| fedbn | bn | efficientnet_b0 | images | 1 | 0.8343 [0.7789–0.8558] | hasan_bf 0.6316 | 0.9838 [0.9559–0.9976] | 0.7044 [0.6073–0.7861] | 0.6316 [0.4224–0.7008] | 0.9469 [0.9144–0.9757] | 0.9051 [0.8226–0.9610] | 158.929 |
| fedavg_frozenbn | bn | efficientnet_b0 | images | 1 | 0.8536 [0.8064–0.8781] | dhan_shomadhan 0.7148 | 0.9956 [0.9759–1.0000] | 0.7148 [0.6268–0.7961] | 0.7440 [0.5561–0.8282] | 0.9090 [0.8690–0.9464] | 0.9047 [0.8244–0.9598] | 160.609 |

## Leave one client out (LOCO)

| held out | method | norm | model | weights | seed | BN at test time | standard | oracle | em | images / groups | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bd5 | fedavg | bn | efficientnet_b0 | images | 1 | global | 0.3331 [0.2973–0.3617] | 0.3380 [0.3032–0.3664] | 0.2021 [0.1724–0.2293] | 2664.0 / 329 | 129.832 |
| bd5 | fedavg | bn | efficientnet_b0 | images | 1 | adabn | 0.2754 [0.2338–0.3023] | 0.3285 [0.2828–0.3582] | 0.2915 [0.2521–0.3174] | 2664.0 / 329 | 129.832 |
| bd5 | fedbn | bn | efficientnet_b0 | images | 1 | client_avg | 0.3896 [0.3491–0.4276] | 0.3949 [0.3548–0.4331] | 0.3032 [0.2662–0.3422] | 2664.0 / 329 | 127.143 |
| bd5 | fedbn | bn | efficientnet_b0 | images | 1 | adabn | 0.2866 [0.2389–0.3206] | 0.3371 [0.2886–0.3713] | 0.3074 [0.2636–0.3402] | 2664.0 / 329 | 127.143 |
| bd5 | fedavg_frozenbn | bn | efficientnet_b0 | images | 1 | imagenet | 0.3531 [0.3057–0.3993] | 0.3777 [0.3237–0.4268] | 0.2969 [0.2615–0.3324] | 2664.0 / 329 | 128.487 |
| bd5 | fedavg_frozenbn | bn | efficientnet_b0 | images | 1 | adabn | 0.1731 [0.1477–0.1946] | 0.2104 [0.1814–0.2332] | 0.1648 [0.1404–0.1910] | 2664.0 / 329 | 128.487 |
| dhan_shomadhan | fedavg | bn | efficientnet_b0 | images | 1 | global | 0.3096 [0.2805–0.3361] | 0.3093 [0.2804–0.3364] | 0.2884 [0.2630–0.3115] | 884.0 / 749 | 129.832 |
| dhan_shomadhan | fedavg | bn | efficientnet_b0 | images | 1 | adabn | 0.3185 [0.2877–0.3510] | 0.3445 [0.3157–0.3722] | 0.3140 [0.2834–0.3444] | 884.0 / 749 | 129.832 |
| dhan_shomadhan | fedbn | bn | efficientnet_b0 | images | 1 | client_avg | 0.3314 [0.3054–0.3553] | 0.3472 [0.3216–0.3722] | 0.3224 [0.2967–0.3470] | 884.0 / 749 | 127.143 |
| dhan_shomadhan | fedbn | bn | efficientnet_b0 | images | 1 | adabn | 0.2890 [0.2616–0.3162] | 0.3136 [0.2866–0.3397] | 0.2991 [0.2700–0.3279] | 884.0 / 749 | 127.143 |
| hasan_bf | fedavg | bn | efficientnet_b0 | images | 1 | global | 0.3366 [0.2785–0.3768] | 0.3681 [0.3077–0.4074] | 0.2993 [0.2461–0.3378] | 1130.0 / 198 | 129.832 |
| hasan_bf | fedavg | bn | efficientnet_b0 | images | 1 | adabn | 0.2615 [0.2079–0.3085] | 0.2869 [0.2355–0.3303] | 0.2520 [0.1985–0.3006] | 1130.0 / 198 | 129.832 |
| hasan_bf | fedbn | bn | efficientnet_b0 | images | 1 | client_avg | 0.3340 [0.2815–0.3753] | 0.3991 [0.3469–0.4439] | 0.2968 [0.2462–0.3458] | 1130.0 / 198 | 127.143 |
| hasan_bf | fedbn | bn | efficientnet_b0 | images | 1 | adabn | 0.2810 [0.2254–0.3303] | 0.2965 [0.2432–0.3462] | 0.2792 [0.2247–0.3286] | 1130.0 / 198 | 127.143 |
| hasan_bf | fedavg_frozenbn | bn | efficientnet_b0 | images | 1 | imagenet | 0.3602 [0.3087–0.4022] | 0.3955 [0.3422–0.4421] | 0.3379 [0.2845–0.3808] | 1130.0 / 198 | 128.487 |
| hasan_bf | fedavg_frozenbn | bn | efficientnet_b0 | images | 1 | adabn | 0.2280 [0.1795–0.2672] | 0.2488 [0.1972–0.2875] | 0.1820 [0.1415–0.2177] | 1130.0 / 198 | 128.487 |
| riceleafbd | fedavg | bn | efficientnet_b0 | images | 1 | global | 0.3666 [0.3247–0.4137] | 0.4034 [0.3608–0.4526] | 0.3250 [0.2829–0.3759] | 1427.0 / 919 | 129.832 |
| riceleafbd | fedavg | bn | efficientnet_b0 | images | 1 | adabn | 0.4154 [0.3690–0.4554] | 0.5150 [0.4725–0.5513] | 0.4230 [0.3745–0.4653] | 1427.0 / 919 | 129.832 |
| riceleafbd | fedbn | bn | efficientnet_b0 | images | 1 | client_avg | 0.3812 [0.3478–0.4146] | 0.4178 [0.3867–0.4501] | 0.3303 [0.2977–0.3676] | 1427.0 / 919 | 127.143 |
| riceleafbd | fedbn | bn | efficientnet_b0 | images | 1 | adabn | 0.4312 [0.3861–0.4654] | 0.5118 [0.4732–0.5419] | 0.4267 [0.3827–0.4615] | 1427.0 / 919 | 127.143 |
| riceleafbd | fedavg_frozenbn | bn | efficientnet_b0 | images | 1 | imagenet | 0.6963 [0.6516–0.7259] | 0.7440 [0.7017–0.7764] | 0.7029 [0.6630–0.7330] | 1427.0 / 919 | 128.487 |
| riceleafbd | fedavg_frozenbn | bn | efficientnet_b0 | images | 1 | adabn | 0.4437 [0.4064–0.4723] | 0.5120 [0.4745–0.5411] | 0.4353 [0.4013–0.4612] | 1427.0 / 919 | 128.487 |
| sethy | fedavg | bn | efficientnet_b0 | images | 1 | global | 0.4367 [0.3941–0.4758] | 0.4760 [0.4327–0.5157] | 0.4035 [0.3559–0.4455] | 4794.0 / 255 | 129.832 |
| sethy | fedavg | bn | efficientnet_b0 | images | 1 | adabn | 0.4483 [0.4130–0.4833] | 0.4937 [0.4527–0.5358] | 0.4491 [0.4154–0.4813] | 4794.0 / 255 | 129.832 |
| sethy | fedbn | bn | efficientnet_b0 | images | 1 | client_avg | 0.4293 [0.3880–0.4724] | 0.4681 [0.4205–0.5129] | 0.3810 [0.3362–0.4241] | 4794.0 / 255 | 127.143 |
| sethy | fedbn | bn | efficientnet_b0 | images | 1 | adabn | 0.4399 [0.3906–0.4827] | 0.4887 [0.4392–0.5345] | 0.4334 [0.3873–0.4748] | 4794.0 / 255 | 127.143 |
| sethy | fedavg_frozenbn | bn | efficientnet_b0 | images | 1 | imagenet | 0.5655 [0.5183–0.6156] | 0.5833 [0.5345–0.6302] | 0.5316 [0.4826–0.5827] | 4794.0 / 255 | 128.487 |
| sethy | fedavg_frozenbn | bn | efficientnet_b0 | images | 1 | adabn | 0.3005 [0.2550–0.3399] | 0.3579 [0.3176–0.3972] | 0.2783 [0.2396–0.3111] | 4794.0 / 255 | 128.487 |

Mean over held-out datasets, only for settings with at least two:

| method | norm | model | weights | seed | BN at test time | held-out sets | standard | oracle | em |
|---|---|---|---|---|---|---|---|---|---|
| fedavg | bn | efficientnet_b0 | images | 1 | global | 5 | 0.3565 | 0.3790 | 0.3037 |
| fedavg | bn | efficientnet_b0 | images | 1 | adabn | 5 | 0.3438 | 0.3937 | 0.3459 |
| fedbn | bn | efficientnet_b0 | images | 1 | client_avg | 5 | 0.3731 | 0.4054 | 0.3268 |
| fedbn | bn | efficientnet_b0 | images | 1 | adabn | 5 | 0.3455 | 0.3895 | 0.3492 |
| fedavg_frozenbn | bn | efficientnet_b0 | images | 1 | imagenet | 4 | 0.4938 | 0.5251 | 0.4673 |
| fedavg_frozenbn | bn | efficientnet_b0 | images | 1 | adabn | 4 | 0.2863 | 0.3323 | 0.2651 |
