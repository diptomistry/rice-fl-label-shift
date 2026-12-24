# Federated results

Macro-F1 after the last round [95% CI from 1,000 resamples of test groups]. One training seed per row. standard / oracle / em are defined in label_shift.py; adabn and em use all unlabelled test images.

## In federation, standard

| method | norm | model | weights | seed | mean over clients | worst client | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| central | bn | mobilenetv2_100 | images | 0 | 0.9007 [0.8467–0.9215] | hasan_bf 0.7744 | 0.9956 [0.9799–1.0000] | 0.8268 [0.7457–0.8986] | 0.7744 [0.5385–0.8588] | 0.9460 [0.9131–0.9750] | 0.9606 [0.9078–0.9883] | 0.0 |
| central (AdaBN) | bn | mobilenetv2_100 | images | 0 | 0.6943 [0.6367–0.7216] | dhan_shomadhan 0.4903 | 0.7546 [0.6530–0.8125] | 0.4903 [0.4027–0.5736] | 0.5004 [0.3144–0.5905] | 0.8305 [0.7746–0.8766] | 0.8955 [0.7946–0.9570] | 0.0 |

## In federation, oracle

| method | norm | model | weights | seed | mean over clients | worst client | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| central | bn | mobilenetv2_100 | images | 0 | 0.9023 [0.8480–0.9233] | hasan_bf 0.7744 | 0.9956 [0.9799–1.0000] | 0.8314 [0.7498–0.9021] | 0.7744 [0.5385–0.8588] | 0.9487 [0.9156–0.9764] | 0.9611 [0.9078–0.9889] | 0.0 |
| central (AdaBN) | bn | mobilenetv2_100 | images | 0 | 0.7250 [0.6645–0.7506] | dhan_shomadhan 0.4802 | 0.7763 [0.6665–0.8389] | 0.4802 [0.3956–0.5633] | 0.5705 [0.3778–0.6523] | 0.8893 [0.8439–0.9292] | 0.9089 [0.8144–0.9666] | 0.0 |

## In federation, em

| method | norm | model | weights | seed | mean over clients | worst client | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| central | bn | mobilenetv2_100 | images | 0 | 0.8994 [0.8423–0.9204] | hasan_bf 0.7732 | 0.9956 [0.9799–1.0000] | 0.8226 [0.7383–0.8942] | 0.7732 [0.5301–0.8582] | 0.9487 [0.9156–0.9764] | 0.9568 [0.8933–0.9905] | 0.0 |
| central (AdaBN) | bn | mobilenetv2_100 | images | 0 | 0.7078 [0.6493–0.7338] | hasan_bf 0.5002 | 0.7799 [0.6755–0.8376] | 0.5026 [0.4146–0.5827] | 0.5002 [0.3153–0.5961] | 0.8495 [0.7952–0.8938] | 0.9065 [0.8042–0.9658] | 0.0 |

## Leave one client out (LOCO)

| held out | method | norm | model | weights | seed | BN at test time | standard | oracle | em | images / groups | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bd5 | central | bn | mobilenetv2_100 | images | 0 | global | 0.1889 [0.1411–0.2211] | 0.2289 [0.1721–0.2663] | 0.1435 [0.0840–0.1864] | 2664.0 / 329 | 0.0 |
| bd5 | central | bn | mobilenetv2_100 | images | 0 | adabn | 0.1782 [0.1494–0.1981] | 0.2397 [0.1990–0.2691] | 0.1574 [0.1297–0.1756] | 2664.0 / 329 | 0.0 |
| dhan_shomadhan | central | bn | mobilenetv2_100 | images | 0 | global | 0.3232 [0.2940–0.3487] | 0.3354 [0.3075–0.3605] | 0.3334 [0.3055–0.3602] | 884.0 / 749 | 0.0 |
| dhan_shomadhan | central | bn | mobilenetv2_100 | images | 0 | adabn | 0.2817 [0.2555–0.3086] | 0.3078 [0.2781–0.3352] | 0.2943 [0.2679–0.3217] | 884.0 / 749 | 0.0 |
| hasan_bf | central | bn | mobilenetv2_100 | images | 0 | global | 0.2081 [0.1585–0.2462] | 0.2580 [0.2098–0.2944] | 0.1977 [0.1435–0.2391] | 1130.0 / 198 | 0.0 |
| hasan_bf | central | bn | mobilenetv2_100 | images | 0 | adabn | 0.2052 [0.1617–0.2462] | 0.2289 [0.1842–0.2671] | 0.1871 [0.1451–0.2253] | 1130.0 / 198 | 0.0 |
| riceleafbd | central | bn | mobilenetv2_100 | images | 0 | global | 0.4493 [0.4158–0.4822] | 0.5099 [0.4781–0.5430] | 0.4120 [0.3779–0.4440] | 1427.0 / 919 | 0.0 |
| riceleafbd | central | bn | mobilenetv2_100 | images | 0 | adabn | 0.3779 [0.3357–0.4202] | 0.5248 [0.4873–0.5540] | 0.3473 [0.3069–0.3862] | 1427.0 / 919 | 0.0 |
| sethy | central | bn | mobilenetv2_100 | images | 0 | global | 0.5177 [0.4710–0.5605] | 0.5377 [0.4914–0.5803] | 0.4986 [0.4418–0.5467] | 4794.0 / 255 | 0.0 |
| sethy | central | bn | mobilenetv2_100 | images | 0 | adabn | 0.3900 [0.3439–0.4327] | 0.4720 [0.4218–0.5194] | 0.3995 [0.3534–0.4434] | 4794.0 / 255 | 0.0 |

Mean over held-out datasets, only for settings with at least two:

| method | norm | model | weights | seed | BN at test time | held-out sets | standard | oracle | em |
|---|---|---|---|---|---|---|---|---|---|
| central | bn | mobilenetv2_100 | images | 0 | global | 5 | 0.3374 | 0.3740 | 0.3170 |
| central | bn | mobilenetv2_100 | images | 0 | adabn | 5 | 0.2866 | 0.3546 | 0.2771 |
