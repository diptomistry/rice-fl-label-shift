# Federated results

Macro-F1 after the last round [95% CI from 1,000 resamples of test groups]. One training seed per row. standard / oracle / em are defined in label_shift.py; adabn and em use all unlabelled test images.

## In federation, standard

| method | norm | model | weights | seed | mean over clients | worst client | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fedavg clip=0 | bn | mobilenetv2_100 | images | 0 | 0.5880 [0.5397–0.6107] | dhan_shomadhan 0.3340 | 0.5745 [0.4543–0.6215] | 0.3340 [0.2512–0.4115] | 0.5057 [0.3637–0.5580] | 0.6980 [0.6329–0.7539] | 0.8279 [0.7640–0.8803] | 90.627 |
| fedavg clip=20 | bn | mobilenetv2_100 | images | 0 | 0.5778 [0.5239–0.6039] | dhan_shomadhan 0.2867 | 0.5710 [0.4508–0.6412] | 0.2867 [0.2159–0.3680] | 0.4822 [0.3016–0.5611] | 0.7384 [0.6684–0.7915] | 0.8108 [0.7067–0.8891] | 90.627 |
| fedavg_frozenbn clip=20 | bn | mobilenetv2_100 | images | 0 | 0.0477 [0.0342–0.0615] | bd5 0.0000 | 0.0000 [0.0000–0.0000] | 0.0000 [0.0000–0.0000] | 0.0373 [0.0074–0.0831] | 0.1020 [0.0780–0.1240] | 0.0993 [0.0435–0.1495] | 89.262 |

## In federation, oracle

| method | norm | model | weights | seed | mean over clients | worst client | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fedavg clip=0 | bn | mobilenetv2_100 | images | 0 | 0.6343 [0.5884–0.6574] | dhan_shomadhan 0.3610 | 0.5947 [0.4682–0.6448] | 0.3610 [0.2892–0.4282] | 0.5264 [0.3793–0.5787] | 0.7958 [0.7332–0.8439] | 0.8936 [0.8292–0.9404] | 90.627 |
| fedavg clip=20 | bn | mobilenetv2_100 | images | 0 | 0.6476 [0.5932–0.6742] | dhan_shomadhan 0.3937 | 0.5922 [0.4761–0.6675] | 0.3937 [0.3194–0.4773] | 0.5587 [0.3797–0.6431] | 0.7956 [0.7271–0.8491] | 0.8976 [0.8084–0.9628] | 90.627 |
| fedavg_frozenbn clip=20 | bn | mobilenetv2_100 | images | 0 | 0.0848 [0.0660–0.1074] | hasan_bf 0.0373 | 0.1170 [0.0687–0.1876] | 0.0686 [0.0445–0.0938] | 0.0373 [0.0074–0.0831] | 0.1020 [0.0780–0.1240] | 0.0993 [0.0435–0.1495] | 89.262 |

## In federation, em

| method | norm | model | weights | seed | mean over clients | worst client | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fedavg clip=0 | bn | mobilenetv2_100 | images | 0 | 0.5655 [0.5199–0.5948] | dhan_shomadhan 0.3135 | 0.5287 [0.4254–0.5990] | 0.3135 [0.2340–0.3970] | 0.4848 [0.3377–0.5461] | 0.6691 [0.6043–0.7265] | 0.8315 [0.7601–0.8911] | 90.627 |
| fedavg clip=20 | bn | mobilenetv2_100 | images | 0 | 0.5288 [0.4770–0.5577] | dhan_shomadhan 0.1839 | 0.4385 [0.3004–0.4960] | 0.1839 [0.1118–0.2498] | 0.4730 [0.2987–0.5573] | 0.7443 [0.6759–0.7977] | 0.8041 [0.6994–0.8812] | 90.627 |
| fedavg_frozenbn clip=20 | bn | mobilenetv2_100 | images | 0 | 0.0501 [0.0347–0.0692] | dhan_shomadhan 0.0000 | 0.1170 [0.0687–0.1876] | 0.0000 [0.0000–0.0000] | 0.0558 [0.0084–0.1099] | 0.0779 [0.0477–0.1084] | 0.0000 [0.0000–0.0000] | 89.262 |

