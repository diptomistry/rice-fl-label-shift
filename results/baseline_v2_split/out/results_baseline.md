# Baseline results

95% CI: bootstrap over test groups, 1,000 resamples. It is unreliable where a class has few groups.

| exp | train_sets | test_set | macro_F1 | 95% CI | accuracy | n_test | test groups | fewest groups in a class | excluded | classes_scored |
|---|---|---|---|---|---|---|---|---|---|---|
| in_dataset | bd5 | bd5 | 0.9522 | 0.9112–0.9812 | 0.9451 | 401 | 63 | 3 | 0 | Healthy, Blast, Tungro, SheathBlight |
| in_dataset | dhan_shomadhan | dhan_shomadhan | 0.6607 | 0.5588–0.7483 | 0.6894 | 132 | 114 | 19 | 0 | BrownSpot, Blast, Tungro, SheathBlight |
| in_dataset | hasan_bf | hasan_bf | 0.5565 | 0.4324–0.6424 | 0.5769 | 156 | 32 | 3 | 0 | Healthy, BLB, BrownSpot, Blast, SheathBlight |
| in_dataset | riceleafbd | riceleafbd | 0.9079 | 0.8593–0.9475 | 0.9048 | 210 | 172 | 18 | 0 | Healthy, BLB, BrownSpot, Tungro |
| in_dataset | sethy | sethy | 0.9116 | 0.8255–0.9710 | 0.9178 | 742 | 43 | 7 | 0 | BLB, BrownSpot, Blast, Tungro |
| pooled | bd5+dhan_shomadhan+hasan_bf+riceleafbd+sethy | bd5 | 0.9522 | 0.9010–0.9781 | 0.9476 | 401 | 63 | 3 | 0 | Healthy, Blast, Tungro, SheathBlight |
| pooled | bd5+dhan_shomadhan+hasan_bf+riceleafbd+sethy | dhan_shomadhan | 0.7907 | 0.7060–0.8610 | 0.8030 | 132 | 114 | 19 | 0 | BrownSpot, Blast, Tungro, SheathBlight |
| pooled | bd5+dhan_shomadhan+hasan_bf+riceleafbd+sethy | hasan_bf | 0.6254 | 0.5039–0.7383 | 0.6218 | 156 | 32 | 3 | 0 | Healthy, BLB, BrownSpot, Blast, SheathBlight |
| pooled | bd5+dhan_shomadhan+hasan_bf+riceleafbd+sethy | riceleafbd | 0.9275 | 0.8921–0.9576 | 0.9190 | 210 | 172 | 18 | 0 | Healthy, BLB, BrownSpot, Tungro |
| pooled | bd5+dhan_shomadhan+hasan_bf+riceleafbd+sethy | sethy | 0.9336 | 0.8622–0.9834 | 0.9286 | 742 | 43 | 7 | 0 | BLB, BrownSpot, Blast, Tungro |
| lodo | dhan_shomadhan+hasan_bf+riceleafbd+sethy | bd5 | 0.3610 | 0.2574–0.4124 | 0.3416 | 401 | 63 | 3 | 0 | Healthy, Blast, Tungro, SheathBlight |
| lodo | bd5+hasan_bf+riceleafbd+sethy | dhan_shomadhan | 0.3080 | 0.2418–0.3658 | 0.3485 | 132 | 114 | 19 | 0 | BrownSpot, Blast, Tungro, SheathBlight |
| lodo | bd5+dhan_shomadhan+riceleafbd+sethy | hasan_bf | 0.2274 | 0.1090–0.3357 | 0.1667 | 156 | 32 | 3 | 0 | Healthy, BLB, BrownSpot, Blast, SheathBlight |
| lodo | bd5+dhan_shomadhan+hasan_bf+sethy | riceleafbd | 0.3747 | 0.2976–0.4525 | 0.3381 | 210 | 172 | 18 | 0 | Healthy, BLB, BrownSpot, Tungro |
| lodo | bd5+dhan_shomadhan+hasan_bf+riceleafbd | sethy | 0.5564 | 0.4580–0.6527 | 0.5660 | 742 | 43 | 7 | 0 | BLB, BrownSpot, Blast, Tungro |

- mean in_dataset macro-F1: 0.7978 (n=5)
- mean lodo macro-F1: 0.3655 (n=5)
- **mean gap = mean(in_dataset) − mean(lodo) = 0.4323**

| dataset | in_dataset | lodo | gap |
|---|---|---|---|
| bd5 | 0.9522 | 0.3610 | 0.5912 |
| dhan_shomadhan | 0.6607 | 0.3080 | 0.3527 |
| hasan_bf | 0.5565 | 0.2274 | 0.3291 |
| riceleafbd | 0.9079 | 0.3747 | 0.5332 |
| sethy | 0.9116 | 0.5564 | 0.3553 |

## Source-style check (in_dataset, same model, test split by filename style)

| dataset | source_style | n | class counts | macro_F1 | 95% CI | accuracy | per_class_F1 | skipped |
|---|---|---|---|---|---|---|---|---|
| riceleafbd | facebook | 142 | {"BrownSpot": 53, "BLB": 49, "Tungro": 40} | 0.8894 | 0.8320–0.9369 | 0.8944 | {"BLB": 0.8687, "BrownSpot": 0.9533, "Tungro": 0.8462} | - |
| riceleafbd | camera | 66 | {"Healthy": 36, "Tungro": 30} | 0.9242 | 0.8072–1.0000 | 0.9242 | {"Healthy": 0.9254, "Tungro": 0.9231} | - |
