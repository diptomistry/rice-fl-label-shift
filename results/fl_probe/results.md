# Federated results

Macro-F1 after the last round [95% CI from 1,000 resamples of test groups]. One training seed per row. standard / oracle / em are defined in label_shift.py; adabn and em use all unlabelled test images.

## In federation, standard

| method | norm | model | weights | seed | mean over clients | worst client | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fedavg | bn | mobilenetv2_100 | images | 0 | 0.6023 [0.5430–0.6256] | dhan_shomadhan 0.3477 | 0.6930 [0.5865–0.7477] | 0.3477 [0.2659–0.4305] | 0.4285 [0.2292–0.4944] | 0.6845 [0.6117–0.7462] | 0.8578 [0.7749–0.9205] | 90.627 |
| fedavg_frozenbn | bn | mobilenetv2_100 | images | 0 | 0.6567 [0.6059–0.6791] | dhan_shomadhan 0.3471 | 0.8404 [0.7418–0.8963] | 0.3471 [0.2642–0.4285] | 0.4547 [0.2803–0.5098] | 0.7628 [0.7012–0.8198] | 0.8785 [0.7740–0.9538] | 89.262 |
| fedavg_frozenbn lr=0.001 | bn | mobilenetv2_100 | images | 0 | 0.5799 [0.5268–0.6083] | dhan_shomadhan 0.2418 | 0.8211 [0.7391–0.8674] | 0.2418 [0.1664–0.3181] | 0.3642 [0.1949–0.4421] | 0.6718 [0.5979–0.7404] | 0.8006 [0.7018–0.8814] | 89.262 |
| fedavg | gn | mobilenetv2_100 | images | 0 | 0.3651 [0.3089–0.3992] | hasan_bf 0.1821 | 0.4877 [0.3101–0.5746] | 0.2753 [0.1991–0.3403] | 0.1821 [0.0942–0.2732] | 0.2271 [0.1660–0.2888] | 0.6533 [0.5352–0.7599] | 89.262 |

## In federation, oracle

| method | norm | model | weights | seed | mean over clients | worst client | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fedavg | bn | mobilenetv2_100 | images | 0 | 0.6423 [0.5791–0.6660] | dhan_shomadhan 0.3589 | 0.6944 [0.5922–0.7430] | 0.3589 [0.2794–0.4319] | 0.4877 [0.2730–0.5598] | 0.7565 [0.6912–0.8137] | 0.9137 [0.8302–0.9719] | 90.627 |
| fedavg_frozenbn | bn | mobilenetv2_100 | images | 0 | 0.6975 [0.6513–0.7236] | dhan_shomadhan 0.4115 | 0.9081 [0.8306–0.9566] | 0.4115 [0.3227–0.4933] | 0.4791 [0.3644–0.5455] | 0.7998 [0.7401–0.8513] | 0.8890 [0.7760–0.9769] | 89.262 |
| fedavg_frozenbn lr=0.001 | bn | mobilenetv2_100 | images | 0 | 0.6266 [0.5747–0.6533] | dhan_shomadhan 0.2766 | 0.8770 [0.7928–0.9218] | 0.2766 [0.1972–0.3558] | 0.3974 [0.2187–0.4742] | 0.7546 [0.6837–0.8174] | 0.8274 [0.7260–0.9058] | 89.262 |
| fedavg | gn | mobilenetv2_100 | images | 0 | 0.4163 [0.3622–0.4516] | hasan_bf 0.1861 | 0.5389 [0.3772–0.6294] | 0.3028 [0.2223–0.3679] | 0.1861 [0.0989–0.2779] | 0.3625 [0.2906–0.4300] | 0.6913 [0.5666–0.8013] | 89.262 |

## In federation, em

| method | norm | model | weights | seed | mean over clients | worst client | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | MB/round |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| fedavg | bn | mobilenetv2_100 | images | 0 | 0.5608 [0.5096–0.5838] | dhan_shomadhan 0.2790 | 0.6192 [0.5281–0.6828] | 0.2790 [0.2186–0.3357] | 0.4479 [0.2687–0.5090] | 0.6576 [0.5867–0.7182] | 0.8001 [0.7139–0.8670] | 90.627 |
| fedavg_frozenbn | bn | mobilenetv2_100 | images | 0 | 0.6322 [0.5819–0.6556] | hasan_bf 0.3051 | 0.8629 [0.7830–0.9038] | 0.3416 [0.2546–0.4223] | 0.3051 [0.1530–0.3780] | 0.7857 [0.7187–0.8388] | 0.8656 [0.7444–0.9518] | 89.262 |
| fedavg_frozenbn lr=0.001 | bn | mobilenetv2_100 | images | 0 | 0.5370 [0.4898–0.5628] | dhan_shomadhan 0.0546 | 0.8171 [0.7301–0.8776] | 0.0546 [0.0195–0.0985] | 0.3382 [0.1797–0.4040] | 0.6488 [0.5748–0.7152] | 0.8263 [0.7268–0.9023] | 89.262 |
| fedavg | gn | mobilenetv2_100 | images | 0 | 0.1492 [0.1223–0.1690] | riceleafbd 0.0000 | 0.3185 [0.1952–0.4101] | 0.1207 [0.0936–0.1444] | 0.0606 [0.0157–0.1198] | 0.0000 [0.0000–0.0000] | 0.2463 [0.2363–0.2484] | 89.262 |

