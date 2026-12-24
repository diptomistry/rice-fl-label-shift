# Federated results

Macro-F1 after the last round [95% CI from 1,000 resamples of test groups]. One training seed per row. standard / oracle / em are defined in label_shift.py; adabn and em use all unlabelled test images.

## In federation, standard

| method | norm | model | weights | seed | mean over clients | worst client | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| central | bn | mobilenetv2_100 | images | 1 | 0.9013 [0.8394–0.9210] | hasan_bf 0.7749 | 0.9928 [0.9764–1.0000] | 0.8285 [0.7543–0.8956] | 0.7749 [0.5161–0.8545] | 0.9529 [0.9206–0.9802] | 0.9574 [0.9094–0.9854] | 0.0 |
| central (AdaBN) | bn | mobilenetv2_100 | images | 1 | 0.7205 [0.6661–0.7395] | dhan_shomadhan 0.4826 | 0.7624 [0.6647–0.8101] | 0.4826 [0.3874–0.5661] | 0.5975 [0.4075–0.6642] | 0.8789 [0.8344–0.9191] | 0.8810 [0.8127–0.9422] | 0.0 |
| central | bn | mobilenetv2_100 | images | 2 | 0.8993 [0.8540–0.9187] | hasan_bf 0.7475 | 0.9972 [0.9876–1.0000] | 0.8011 [0.7233–0.8751] | 0.7475 [0.5289–0.8351] | 0.9572 [0.9233–0.9844] | 0.9933 [0.9802–0.9988] | 0.0 |
| central (AdaBN) | bn | mobilenetv2_100 | images | 2 | 0.7044 [0.6522–0.7262] | dhan_shomadhan 0.4984 | 0.7435 [0.6360–0.7983] | 0.4984 [0.4048–0.5792] | 0.5954 [0.4291–0.6659] | 0.7796 [0.7123–0.8371] | 0.9051 [0.8305–0.9609] | 0.0 |

## In federation, oracle

| method | norm | model | weights | seed | mean over clients | worst client | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| central | bn | mobilenetv2_100 | images | 1 | 0.9044 [0.8518–0.9257] | hasan_bf 0.7785 | 0.9928 [0.9764–1.0000] | 0.8376 [0.7634–0.9061] | 0.7785 [0.5630–0.8584] | 0.9529 [0.9206–0.9802] | 0.9602 [0.9139–0.9878] | 0.0 |
| central (AdaBN) | bn | mobilenetv2_100 | images | 1 | 0.7574 [0.6958–0.7762] | dhan_shomadhan 0.5032 | 0.7978 [0.6851–0.8468] | 0.5032 [0.4111–0.5818] | 0.6590 [0.4515–0.7370] | 0.9288 [0.8893–0.9626] | 0.8981 [0.8306–0.9532] | 0.0 |
| central | bn | mobilenetv2_100 | images | 2 | 0.8991 [0.8542–0.9183] | hasan_bf 0.7475 | 0.9972 [0.9876–1.0000] | 0.8000 [0.7256–0.8734] | 0.7475 [0.5289–0.8351] | 0.9573 [0.9240–0.9852] | 0.9933 [0.9802–0.9988] | 0.0 |
| central (AdaBN) | bn | mobilenetv2_100 | images | 2 | 0.7281 [0.6713–0.7515] | dhan_shomadhan 0.5096 | 0.7715 [0.6457–0.8263] | 0.5096 [0.4161–0.5916] | 0.6169 [0.4369–0.6887] | 0.8227 [0.7603–0.8756] | 0.9199 [0.8413–0.9695] | 0.0 |

## In federation, em

| method | norm | model | weights | seed | mean over clients | worst client | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| central | bn | mobilenetv2_100 | images | 1 | 0.9010 [0.8462–0.9231] | hasan_bf 0.7760 | 0.9912 [0.9718–1.0000] | 0.8246 [0.7548–0.8920] | 0.7760 [0.5485–0.8561] | 0.9529 [0.9206–0.9802] | 0.9604 [0.9112–0.9893] | 0.0 |
| central (AdaBN) | bn | mobilenetv2_100 | images | 1 | 0.7311 [0.6715–0.7509] | dhan_shomadhan 0.4920 | 0.7781 [0.6670–0.8304] | 0.4920 [0.3991–0.5777] | 0.6034 [0.4033–0.6743] | 0.8884 [0.8430–0.9286] | 0.8936 [0.8263–0.9485] | 0.0 |
| central | bn | mobilenetv2_100 | images | 2 | 0.9045 [0.8580–0.9258] | hasan_bf 0.7695 | 0.9950 [0.9842–1.0000] | 0.8075 [0.7334–0.8818] | 0.7695 [0.5429–0.8613] | 0.9573 [0.9240–0.9852] | 0.9933 [0.9805–0.9985] | 0.0 |
| central (AdaBN) | bn | mobilenetv2_100 | images | 2 | 0.7208 [0.6654–0.7440] | dhan_shomadhan 0.5100 | 0.7873 [0.6738–0.8345] | 0.5100 [0.4200–0.5881] | 0.5941 [0.4155–0.6771] | 0.7936 [0.7300–0.8501] | 0.9190 [0.8339–0.9712] | 0.0 |

## Leave one client out (LOCO)

| held out | method | norm | model | weights | seed | BN at test time | standard | oracle | em | images / groups | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bd5 | central | bn | mobilenetv2_100 | images | 1 | global | 0.3108 [0.2639–0.3426] | 0.3262 [0.2767–0.3609] | 0.3064 [0.2577–0.3388] | 2664.0 / 329 | 0.0 |
| bd5 | central | bn | mobilenetv2_100 | images | 1 | adabn | 0.2070 [0.1702–0.2316] | 0.2718 [0.2228–0.3006] | 0.1910 [0.1557–0.2140] | 2664.0 / 329 | 0.0 |
| dhan_shomadhan | central | bn | mobilenetv2_100 | images | 1 | global | 0.3093 [0.2787–0.3359] | 0.3306 [0.2994–0.3585] | 0.3097 [0.2798–0.3386] | 884.0 / 749 | 0.0 |
| dhan_shomadhan | central | bn | mobilenetv2_100 | images | 1 | adabn | 0.2544 [0.2267–0.2799] | 0.2744 [0.2493–0.2989] | 0.2505 [0.2232–0.2752] | 884.0 / 749 | 0.0 |
| hasan_bf | central | bn | mobilenetv2_100 | images | 1 | global | 0.1768 [0.1230–0.2169] | 0.2085 [0.1570–0.2473] | 0.1671 [0.1124–0.2075] | 1130.0 / 198 | 0.0 |
| hasan_bf | central | bn | mobilenetv2_100 | images | 1 | adabn | 0.1906 [0.1441–0.2373] | 0.2169 [0.1678–0.2629] | 0.1848 [0.1390–0.2306] | 1130.0 / 198 | 0.0 |
| riceleafbd | central | bn | mobilenetv2_100 | images | 1 | global | 0.4343 [0.3861–0.4866] | 0.4821 [0.4322–0.5335] | 0.3914 [0.3460–0.4417] | 1427.0 / 919 | 0.0 |
| riceleafbd | central | bn | mobilenetv2_100 | images | 1 | adabn | 0.3293 [0.2941–0.3652] | 0.4357 [0.3916–0.4762] | 0.3096 [0.2774–0.3450] | 1427.0 / 919 | 0.0 |
| sethy | central | bn | mobilenetv2_100 | images | 1 | global | 0.4476 [0.3980–0.5003] | 0.4652 [0.4154–0.5159] | 0.4357 [0.3852–0.4910] | 4794.0 / 255 | 0.0 |
| sethy | central | bn | mobilenetv2_100 | images | 1 | adabn | 0.3877 [0.3421–0.4353] | 0.4658 [0.4193–0.5158] | 0.3979 [0.3535–0.4449] | 4794.0 / 255 | 0.0 |
| bd5 | central | bn | mobilenetv2_100 | images | 2 | global | 0.4506 [0.4077–0.4838] | 0.4653 [0.4199–0.4987] | 0.4867 [0.4448–0.5180] | 2664.0 / 329 | 0.0 |
| bd5 | central | bn | mobilenetv2_100 | images | 2 | adabn | 0.2277 [0.1946–0.2552] | 0.2904 [0.2426–0.3248] | 0.2208 [0.1889–0.2493] | 2664.0 / 329 | 0.0 |
| dhan_shomadhan | central | bn | mobilenetv2_100 | images | 2 | global | 0.3017 [0.2716–0.3270] | 0.3276 [0.2983–0.3558] | 0.3030 [0.2718–0.3299] | 884.0 / 749 | 0.0 |
| dhan_shomadhan | central | bn | mobilenetv2_100 | images | 2 | adabn | 0.2967 [0.2673–0.3272] | 0.3260 [0.2958–0.3569] | 0.2979 [0.2685–0.3265] | 884.0 / 749 | 0.0 |
| hasan_bf | central | bn | mobilenetv2_100 | images | 2 | global | 0.2352 [0.1881–0.2801] | 0.2924 [0.2411–0.3414] | 0.2027 [0.1530–0.2499] | 1130.0 / 198 | 0.0 |
| hasan_bf | central | bn | mobilenetv2_100 | images | 2 | adabn | 0.2078 [0.1622–0.2493] | 0.2568 [0.2095–0.3037] | 0.1997 [0.1547–0.2408] | 1130.0 / 198 | 0.0 |
| riceleafbd | central | bn | mobilenetv2_100 | images | 2 | global | 0.4193 [0.3762–0.4632] | 0.4642 [0.4195–0.5088] | 0.3904 [0.3481–0.4338] | 1427.0 / 919 | 0.0 |
| riceleafbd | central | bn | mobilenetv2_100 | images | 2 | adabn | 0.4020 [0.3672–0.4349] | 0.5276 [0.4949–0.5565] | 0.3779 [0.3439–0.4084] | 1427.0 / 919 | 0.0 |
| sethy | central | bn | mobilenetv2_100 | images | 2 | global | 0.4759 [0.4280–0.5220] | 0.4949 [0.4420–0.5428] | 0.4564 [0.4015–0.5105] | 4794.0 / 255 | 0.0 |
| sethy | central | bn | mobilenetv2_100 | images | 2 | adabn | 0.4421 [0.3928–0.4853] | 0.4947 [0.4443–0.5407] | 0.4557 [0.4069–0.4987] | 4794.0 / 255 | 0.0 |

Mean over held-out datasets, only for settings with at least two:

| method | norm | model | weights | seed | BN at test time | held-out sets | standard | oracle | em |
|---|---|---|---|---|---|---|---|---|---|
| central | bn | mobilenetv2_100 | images | 1 | global | 5 | 0.3357 | 0.3625 | 0.3220 |
| central | bn | mobilenetv2_100 | images | 1 | adabn | 5 | 0.2738 | 0.3329 | 0.2668 |
| central | bn | mobilenetv2_100 | images | 2 | global | 5 | 0.3765 | 0.4089 | 0.3678 |
| central | bn | mobilenetv2_100 | images | 2 | adabn | 5 | 0.3152 | 0.3791 | 0.3104 |
