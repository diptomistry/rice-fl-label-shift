# Federated results

Macro-F1 after the last round [95% CI from 1,000 resamples of test groups]. One training seed per row. standard / oracle / em are defined in label_shift.py; adabn and em use all unlabelled test images.

## In federation, standard

| method | norm | model | weights | seed | mean over clients | worst client | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fedavg_mixstyle | bn | mobilenetv2_100 | images | 0 | 0.6779 [0.6232–0.7100] | dhan_shomadhan 0.4815 | 0.6146 [0.5169–0.6833] | 0.4815 [0.3828–0.5714] | 0.6284 [0.4397–0.7107] | 0.8411 [0.7839–0.8854] | 0.8238 [0.7238–0.9003] | 90.627 |
| fedavg_mixstyle | bn | mobilenetv2_100 | images | 1 | 0.6986 [0.6300–0.7229] | dhan_shomadhan 0.5036 | 0.6818 [0.5598–0.7586] | 0.5036 [0.4014–0.5848] | 0.6073 [0.3637–0.6911] | 0.8387 [0.7829–0.8834] | 0.8619 [0.7829–0.9279] | 90.627 |
| fedavg_mixstyle | bn | mobilenetv2_100 | images | 2 | 0.6444 [0.5841–0.6721] | dhan_shomadhan 0.3132 | 0.6702 [0.5458–0.7418] | 0.3132 [0.2294–0.3918] | 0.5939 [0.3784–0.7142] | 0.8211 [0.7578–0.8701] | 0.8235 [0.7400–0.8914] | 90.627 |

## In federation, oracle

| method | norm | model | weights | seed | mean over clients | worst client | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fedavg_mixstyle | bn | mobilenetv2_100 | images | 0 | 0.7255 [0.6706–0.7552] | dhan_shomadhan 0.5151 | 0.6299 [0.5367–0.6930] | 0.5151 [0.4226–0.6032] | 0.6720 [0.4759–0.7548] | 0.8845 [0.8360–0.9263] | 0.9262 [0.8304–0.9851] | 90.627 |
| fedavg_mixstyle | bn | mobilenetv2_100 | images | 1 | 0.7630 [0.7039–0.7830] | dhan_shomadhan 0.6068 | 0.7432 [0.6471–0.8030] | 0.6068 [0.5074–0.6961] | 0.6280 [0.4008–0.7059] | 0.8665 [0.8120–0.9107] | 0.9705 [0.9270–0.9983] | 90.627 |
| fedavg_mixstyle | bn | mobilenetv2_100 | images | 2 | 0.6992 [0.6444–0.7266] | dhan_shomadhan 0.3453 | 0.7210 [0.5993–0.7886] | 0.3453 [0.2535–0.4238] | 0.5981 [0.4365–0.7245] | 0.8586 [0.8002–0.9069] | 0.9728 [0.9313–0.9981] | 90.627 |

## In federation, em

| method | norm | model | weights | seed | mean over clients | worst client | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fedavg_mixstyle | bn | mobilenetv2_100 | images | 0 | 0.6156 [0.5656–0.6523] | bd5 0.4302 | 0.4302 [0.3420–0.5726] | 0.4487 [0.3563–0.5434] | 0.5705 [0.3699–0.6637] | 0.8660 [0.8164–0.9102] | 0.7625 [0.6542–0.8465] | 90.627 |
| fedavg_mixstyle | bn | mobilenetv2_100 | images | 1 | 0.6563 [0.5881–0.6817] | dhan_shomadhan 0.4281 | 0.6254 [0.5137–0.7121] | 0.4281 [0.3539–0.4928] | 0.5982 [0.3448–0.6889] | 0.8551 [0.8013–0.8976] | 0.7749 [0.6883–0.8514] | 90.627 |
| fedavg_mixstyle | bn | mobilenetv2_100 | images | 2 | 0.5554 [0.4969–0.5843] | dhan_shomadhan 0.2297 | 0.5301 [0.4118–0.6156] | 0.2297 [0.1635–0.2850] | 0.5059 [0.3116–0.6049] | 0.8432 [0.7831–0.8920] | 0.6681 [0.5814–0.7333] | 90.627 |

## Leave one client out (LOCO)

| held out | method | norm | model | weights | seed | BN at test time | standard | oracle | em | images / groups | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bd5 | fedavg_mixstyle | bn | mobilenetv2_100 | images | 0 | global | 0.4130 [0.3724–0.4521] | 0.4241 [0.3823–0.4623] | 0.1946 [0.1610–0.2268] | 2664.0 / 329 | 72.501 |
| bd5 | fedavg_mixstyle | bn | mobilenetv2_100 | images | 0 | adabn | 0.2964 [0.2572–0.3323] | 0.3400 [0.3023–0.3730] | 0.3357 [0.2907–0.3772] | 2664.0 / 329 | 72.501 |
| dhan_shomadhan | fedavg_mixstyle | bn | mobilenetv2_100 | images | 0 | global | 0.3557 [0.3271–0.3850] | 0.3889 [0.3594–0.4173] | 0.3375 [0.3098–0.3654] | 884.0 / 749 | 72.501 |
| dhan_shomadhan | fedavg_mixstyle | bn | mobilenetv2_100 | images | 0 | adabn | 0.3574 [0.3283–0.3861] | 0.3835 [0.3537–0.4124] | 0.3673 [0.3371–0.3965] | 884.0 / 749 | 72.501 |
| hasan_bf | fedavg_mixstyle | bn | mobilenetv2_100 | images | 0 | global | 0.2959 [0.2394–0.3431] | 0.3501 [0.2941–0.3988] | 0.2128 [0.1679–0.2604] | 1130.0 / 198 | 72.501 |
| hasan_bf | fedavg_mixstyle | bn | mobilenetv2_100 | images | 0 | adabn | 0.3451 [0.2854–0.3886] | 0.3725 [0.3152–0.4182] | 0.3355 [0.2728–0.3800] | 1130.0 / 198 | 72.501 |
| riceleafbd | fedavg_mixstyle | bn | mobilenetv2_100 | images | 0 | global | 0.5165 [0.4765–0.5528] | 0.5816 [0.5435–0.6170] | 0.4768 [0.4394–0.5104] | 1427.0 / 919 | 72.501 |
| riceleafbd | fedavg_mixstyle | bn | mobilenetv2_100 | images | 0 | adabn | 0.4953 [0.4377–0.5374] | 0.5595 [0.5035–0.6032] | 0.5063 [0.4444–0.5539] | 1427.0 / 919 | 72.501 |
| sethy | fedavg_mixstyle | bn | mobilenetv2_100 | images | 0 | global | 0.4675 [0.4192–0.5168] | 0.5005 [0.4481–0.5521] | 0.4003 [0.3518–0.4470] | 4794.0 / 255 | 72.501 |
| sethy | fedavg_mixstyle | bn | mobilenetv2_100 | images | 0 | adabn | 0.5736 [0.5288–0.6144] | 0.6144 [0.5680–0.6523] | 0.5510 [0.5055–0.5900] | 4794.0 / 255 | 72.501 |
| bd5 | fedavg_mixstyle | bn | mobilenetv2_100 | images | 1 | global | 0.3555 [0.3178–0.3916] | 0.3705 [0.3312–0.4074] | 0.2775 [0.2387–0.3172] | 2664.0 / 329 | 72.501 |
| bd5 | fedavg_mixstyle | bn | mobilenetv2_100 | images | 1 | adabn | 0.3430 [0.2970–0.3794] | 0.3850 [0.3333–0.4239] | 0.3586 [0.3185–0.3914] | 2664.0 / 329 | 72.501 |
| dhan_shomadhan | fedavg_mixstyle | bn | mobilenetv2_100 | images | 1 | global | 0.3503 [0.3173–0.3817] | 0.3786 [0.3466–0.4097] | 0.3187 [0.2938–0.3420] | 884.0 / 749 | 72.501 |
| dhan_shomadhan | fedavg_mixstyle | bn | mobilenetv2_100 | images | 1 | adabn | 0.3039 [0.2760–0.3314] | 0.3268 [0.2984–0.3551] | 0.2961 [0.2689–0.3234] | 884.0 / 749 | 72.501 |
| hasan_bf | fedavg_mixstyle | bn | mobilenetv2_100 | images | 1 | global | 0.3628 [0.3166–0.3981] | 0.4203 [0.3639–0.4705] | 0.2874 [0.2537–0.3161] | 1130.0 / 198 | 72.501 |
| hasan_bf | fedavg_mixstyle | bn | mobilenetv2_100 | images | 1 | adabn | 0.3574 [0.2969–0.4036] | 0.4083 [0.3440–0.4575] | 0.3220 [0.2739–0.3650] | 1130.0 / 198 | 72.501 |
| riceleafbd | fedavg_mixstyle | bn | mobilenetv2_100 | images | 1 | global | 0.5361 [0.5041–0.5664] | 0.5686 [0.5385–0.5975] | 0.4994 [0.4688–0.5287] | 1427.0 / 919 | 72.501 |
| riceleafbd | fedavg_mixstyle | bn | mobilenetv2_100 | images | 1 | adabn | 0.4470 [0.4090–0.4879] | 0.5251 [0.4864–0.5642] | 0.4328 [0.3924–0.4750] | 1427.0 / 919 | 72.501 |
| sethy | fedavg_mixstyle | bn | mobilenetv2_100 | images | 1 | global | 0.4701 [0.4322–0.5118] | 0.4920 [0.4480–0.5373] | 0.4117 [0.3601–0.4587] | 4794.0 / 255 | 72.501 |
| sethy | fedavg_mixstyle | bn | mobilenetv2_100 | images | 1 | adabn | 0.5093 [0.4639–0.5529] | 0.5650 [0.5194–0.6066] | 0.5199 [0.4718–0.5625] | 4794.0 / 255 | 72.501 |
| bd5 | fedavg_mixstyle | bn | mobilenetv2_100 | images | 2 | global | 0.3891 [0.3536–0.4213] | 0.4525 [0.4075–0.4912] | 0.3505 [0.3061–0.3928] | 2664.0 / 329 | 72.501 |
| bd5 | fedavg_mixstyle | bn | mobilenetv2_100 | images | 2 | adabn | 0.3114 [0.2699–0.3446] | 0.3634 [0.3201–0.3960] | 0.3234 [0.2879–0.3536] | 2664.0 / 329 | 72.501 |
| dhan_shomadhan | fedavg_mixstyle | bn | mobilenetv2_100 | images | 2 | global | 0.3032 [0.2740–0.3270] | 0.3590 [0.3299–0.3868] | 0.2943 [0.2680–0.3160] | 884.0 / 749 | 72.501 |
| dhan_shomadhan | fedavg_mixstyle | bn | mobilenetv2_100 | images | 2 | adabn | 0.3042 [0.2748–0.3325] | 0.3486 [0.3195–0.3783] | 0.3086 [0.2792–0.3359] | 884.0 / 749 | 72.501 |
| hasan_bf | fedavg_mixstyle | bn | mobilenetv2_100 | images | 2 | global | 0.3298 [0.2798–0.3774] | 0.3882 [0.3343–0.4392] | 0.2284 [0.1823–0.2713] | 1130.0 / 198 | 72.501 |
| hasan_bf | fedavg_mixstyle | bn | mobilenetv2_100 | images | 2 | adabn | 0.3220 [0.2773–0.3623] | 0.3862 [0.3328–0.4287] | 0.3104 [0.2637–0.3516] | 1130.0 / 198 | 72.501 |
| riceleafbd | fedavg_mixstyle | bn | mobilenetv2_100 | images | 2 | global | 0.4068 [0.3594–0.4509] | 0.4599 [0.4144–0.4995] | 0.3482 [0.3032–0.3940] | 1427.0 / 919 | 72.501 |
| riceleafbd | fedavg_mixstyle | bn | mobilenetv2_100 | images | 2 | adabn | 0.4514 [0.3919–0.4988] | 0.5366 [0.4780–0.5829] | 0.4533 [0.3899–0.5030] | 1427.0 / 919 | 72.501 |
| sethy | fedavg_mixstyle | bn | mobilenetv2_100 | images | 2 | global | 0.4860 [0.4455–0.5253] | 0.5204 [0.4788–0.5617] | 0.4897 [0.4445–0.5323] | 4794.0 / 255 | 72.501 |
| sethy | fedavg_mixstyle | bn | mobilenetv2_100 | images | 2 | adabn | 0.5340 [0.4894–0.5757] | 0.5909 [0.5450–0.6350] | 0.5347 [0.4928–0.5753] | 4794.0 / 255 | 72.501 |

Mean over held-out datasets, only for settings with at least two:

| method | norm | model | weights | seed | BN at test time | held-out sets | standard | oracle | em |
|---|---|---|---|---|---|---|---|---|---|
| fedavg_mixstyle | bn | mobilenetv2_100 | images | 0 | global | 5 | 0.4097 | 0.4490 | 0.3244 |
| fedavg_mixstyle | bn | mobilenetv2_100 | images | 0 | adabn | 5 | 0.4135 | 0.4540 | 0.4192 |
| fedavg_mixstyle | bn | mobilenetv2_100 | images | 1 | global | 5 | 0.4150 | 0.4460 | 0.3589 |
| fedavg_mixstyle | bn | mobilenetv2_100 | images | 1 | adabn | 5 | 0.3921 | 0.4420 | 0.3859 |
| fedavg_mixstyle | bn | mobilenetv2_100 | images | 2 | global | 5 | 0.3830 | 0.4360 | 0.3422 |
| fedavg_mixstyle | bn | mobilenetv2_100 | images | 2 | adabn | 5 | 0.3846 | 0.4451 | 0.3861 |
