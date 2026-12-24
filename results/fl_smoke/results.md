# Federated results

Macro-F1 after the last round [95% CI from 1,000 resamples of test groups]. One training seed per row. standard / oracle / em are defined in label_shift.py; adabn and em use all unlabelled test images.

## In federation, standard

| method | norm | model | weights | seed | mean over clients | worst client | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local | bn | mobilenetv2_100 | images | 0 | 0.7472 [0.6926–0.7727] | dhan_shomadhan 0.5138 | 0.9064 [0.8359–0.9459] | 0.5138 [0.4393–0.5880] | 0.5157 [0.3036–0.6090] | 0.8825 [0.8336–0.9263] | 0.9174 [0.8319–0.9871] | 0.0 |
| fedprox mu=0.01 | bn | mobilenetv2_100 | images | 0 | 0.4422 [0.3785–0.4725] | dhan_shomadhan 0.1423 | 0.3923 [0.2888–0.4847] | 0.1423 [0.0835–0.2046] | 0.4214 [0.2020–0.5072] | 0.4838 [0.3957–0.5592] | 0.7714 [0.6628–0.8717] | 90.627 |
| scaffold | bn | mobilenetv2_100 | images | 0 | 0.4949 [0.4441–0.5237] | dhan_shomadhan 0.2364 | 0.5891 [0.4674–0.6743] | 0.2364 [0.1669–0.3061] | 0.2917 [0.1489–0.3548] | 0.5814 [0.4937–0.6581] | 0.7759 [0.6771–0.8622] | 179.889 |
| fedavg | gn | mobilenetv2_100 | images | 0 | 0.0477 [0.0342–0.0615] | bd5 0.0000 | 0.0000 [0.0000–0.0000] | 0.0000 [0.0000–0.0000] | 0.0373 [0.0074–0.0831] | 0.1020 [0.0780–0.1240] | 0.0993 [0.0435–0.1495] | 89.262 |
| fedavg_frozenbn | bn | mobilenetv2_100 | images | 0 | 0.0554 [0.0410–0.0734] | riceleafbd 0.0000 | 0.0957 [0.0401–0.1630] | 0.1207 [0.0936–0.1444] | 0.0606 [0.0157–0.1198] | 0.0000 [0.0000–0.0000] | 0.0000 [0.0000–0.0000] | 89.262 |

## In federation, oracle

| method | norm | model | weights | seed | mean over clients | worst client | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local | bn | mobilenetv2_100 | images | 0 | 0.7472 [0.6926–0.7727] | dhan_shomadhan 0.5138 | 0.9064 [0.8359–0.9459] | 0.5138 [0.4393–0.5880] | 0.5157 [0.3036–0.6090] | 0.8825 [0.8336–0.9263] | 0.9174 [0.8319–0.9871] | 0.0 |
| fedprox mu=0.01 | bn | mobilenetv2_100 | images | 0 | 0.5085 [0.4439–0.5405] | dhan_shomadhan 0.1730 | 0.4817 [0.3657–0.5735] | 0.1730 [0.1070–0.2411] | 0.4633 [0.2474–0.5467] | 0.6268 [0.5472–0.6990] | 0.7976 [0.6917–0.8934] | 90.627 |
| scaffold | bn | mobilenetv2_100 | images | 0 | 0.5477 [0.4911–0.5792] | dhan_shomadhan 0.3076 | 0.6382 [0.5072–0.7258] | 0.3076 [0.2326–0.3770] | 0.3393 [0.2013–0.4375] | 0.6494 [0.5706–0.7223] | 0.8040 [0.7094–0.8848] | 179.889 |
| fedavg | gn | mobilenetv2_100 | images | 0 | 0.0848 [0.0660–0.1074] | hasan_bf 0.0373 | 0.1170 [0.0687–0.1876] | 0.0686 [0.0445–0.0938] | 0.0373 [0.0074–0.0831] | 0.1020 [0.0780–0.1240] | 0.0993 [0.0435–0.1495] | 89.262 |
| fedavg_frozenbn | bn | mobilenetv2_100 | images | 0 | 0.0958 [0.0779–0.1182] | hasan_bf 0.0606 | 0.0957 [0.0401–0.1630] | 0.1207 [0.0936–0.1444] | 0.0606 [0.0157–0.1198] | 0.1053 [0.0803–0.1292] | 0.0967 [0.0514–0.1478] | 89.262 |

## In federation, em

| method | norm | model | weights | seed | mean over clients | worst client | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local | bn | mobilenetv2_100 | images | 0 | 0.7373 [0.6837–0.7598] | dhan_shomadhan 0.4926 | 0.9041 [0.8313–0.9428] | 0.4926 [0.4322–0.5514] | 0.5137 [0.3051–0.6000] | 0.8774 [0.8291–0.9218] | 0.8986 [0.8172–0.9667] | 0.0 |
| fedprox mu=0.01 | bn | mobilenetv2_100 | images | 0 | 0.3390 [0.2871–0.3692] | dhan_shomadhan 0.1162 | 0.2388 [0.1671–0.3509] | 0.1162 [0.0674–0.1702] | 0.3694 [0.1737–0.4269] | 0.2317 [0.1624–0.2923] | 0.7388 [0.6347–0.8389] | 90.627 |
| scaffold | bn | mobilenetv2_100 | images | 0 | 0.4219 [0.3697–0.4617] | dhan_shomadhan 0.1943 | 0.4090 [0.2977–0.5121] | 0.1943 [0.1307–0.2664] | 0.3029 [0.1848–0.4185] | 0.4278 [0.3418–0.5087] | 0.7757 [0.6629–0.8716] | 179.889 |
| fedavg | gn | mobilenetv2_100 | images | 0 | 0.0501 [0.0347–0.0692] | dhan_shomadhan 0.0000 | 0.1170 [0.0687–0.1876] | 0.0000 [0.0000–0.0000] | 0.0558 [0.0084–0.1099] | 0.0779 [0.0477–0.1084] | 0.0000 [0.0000–0.0000] | 89.262 |
| fedavg_frozenbn | bn | mobilenetv2_100 | images | 0 | 0.0554 [0.0410–0.0734] | riceleafbd 0.0000 | 0.0957 [0.0401–0.1630] | 0.1207 [0.0936–0.1444] | 0.0606 [0.0157–0.1198] | 0.0000 [0.0000–0.0000] | 0.0000 [0.0000–0.0000] | 89.262 |

## Leave one client out (LOCO)

| held out | method | norm | model | weights | seed | BN at test time | standard | oracle | em | images / groups | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bd5 | fedavg | bn | mobilenetv2_100 | images | 0 | global | 0.2146 [0.1813–0.2462] | 0.2250 [0.1911–0.2566] | 0.0947 [0.0719–0.1211] | 2664.0 / 329 | 72.501 |
| bd5 | fedavg | bn | mobilenetv2_100 | images | 0 | adabn | 0.2293 [0.1940–0.2584] | 0.2973 [0.2608–0.3252] | 0.1887 [0.1540–0.2202] | 2664.0 / 329 | 72.501 |
| bd5 | fedbn | bn | mobilenetv2_100 | images | 0 | client_avg | 0.3642 [0.3186–0.3954] | 0.4266 [0.3775–0.4570] | 0.1979 [0.1625–0.2348] | 2664.0 / 329 | 70.318 |
| bd5 | fedbn | bn | mobilenetv2_100 | images | 0 | adabn | 0.2463 [0.2107–0.2776] | 0.3257 [0.2823–0.3589] | 0.1998 [0.1669–0.2352] | 2664.0 / 329 | 70.318 |

Mean over held-out datasets, only for settings with at least two:

| method | norm | model | weights | seed | BN at test time | held-out sets | standard | oracle | em |
|---|---|---|---|---|---|---|---|---|---|
