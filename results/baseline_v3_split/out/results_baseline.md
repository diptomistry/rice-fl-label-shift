# Baseline results

95% CI: bootstrap over test groups, 1,000 resamples. It is unreliable where a class has few groups.

| exp | train_sets | test_set | tested on | macro_F1 | 95% CI | accuracy | n_test | test groups | fewest groups in a class | excluded | classes_scored |
|---|---|---|---|---|---|---|---|---|---|---|---|
| in_dataset | bd5 | bd5 | test split | 0.9505 | 0.9134–0.9681 | 0.9466 | 393 | 47 | 3 | 0 | Healthy, Blast, Tungro, SheathBlight |
| in_dataset | dhan_shomadhan | dhan_shomadhan | test split | 0.6574 | 0.5644–0.7457 | 0.6818 | 132 | 115 | 19 | 0 | BrownSpot, Blast, Tungro, SheathBlight |
| in_dataset | hasan_bf | hasan_bf | test split | 0.5658 | 0.3686–0.6372 | 0.5892 | 185 | 32 | 6 | 0 | Healthy, BLB, BrownSpot, Blast, SheathBlight |
| in_dataset | riceleafbd | riceleafbd | test split | 0.8875 | 0.8423–0.9257 | 0.8769 | 195 | 147 | 19 | 0 | Healthy, BLB, BrownSpot, Tungro |
| in_dataset | sethy | sethy | test split | 0.9248 | 0.8472–0.9762 | 0.9308 | 751 | 38 | 5 | 0 | BLB, BrownSpot, Blast, Tungro |
| lodo | dhan_shomadhan+hasan_bf+riceleafbd+sethy | bd5 | all | 0.3149 | 0.2603–0.3487 | 0.3119 | 2664 | 329 | 18 | 0 | Healthy, Blast, Tungro, SheathBlight |
| lodo | bd5+hasan_bf+riceleafbd+sethy | dhan_shomadhan | all | 0.3644 | 0.3342–0.3931 | 0.3552 | 884 | 749 | 121 | 0 | BrownSpot, Blast, Tungro, SheathBlight |
| lodo | bd5+dhan_shomadhan+riceleafbd+sethy | hasan_bf | all | 0.1609 | 0.1170–0.1954 | 0.1319 | 1130 | 198 | 31 | 0 | Healthy, BLB, BrownSpot, Blast, SheathBlight |
| lodo | bd5+dhan_shomadhan+hasan_bf+sethy | riceleafbd | all | 0.3745 | 0.3299–0.4194 | 0.3322 | 1427 | 919 | 98 | 0 | Healthy, BLB, BrownSpot, Tungro |
| lodo | bd5+dhan_shomadhan+hasan_bf+riceleafbd | sethy | all | 0.4709 | 0.4305–0.5069 | 0.5296 | 4794 | 255 | 36 | 0 | BLB, BrownSpot, Blast, Tungro |

- mean in_dataset macro-F1: 0.7972 (n=5)
- mean lodo macro-F1: 0.3371 (n=5)
- **mean gap = mean(in_dataset) − mean(lodo) = 0.4601**

| dataset | in_dataset | lodo | gap |
|---|---|---|---|
| bd5 | 0.9505 | 0.3149 | 0.6356 |
| dhan_shomadhan | 0.6574 | 0.3644 | 0.2929 |
| hasan_bf | 0.5658 | 0.1609 | 0.4049 |
| riceleafbd | 0.8875 | 0.3745 | 0.5130 |
| sethy | 0.9248 | 0.4709 | 0.4539 |

## Source-style check (in_dataset, same model, test split by filename style)

| dataset | source_style | n | class counts | macro_F1 | 95% CI | accuracy | per_class_F1 | skipped |
|---|---|---|---|---|---|---|---|---|
| riceleafbd | facebook | 141 | {"BrownSpot": 52, "BLB": 50, "Tungro": 39} | 0.8227 | 0.7548–0.8823 | 0.8298 | {"BLB": 0.7755, "BrownSpot": 0.9608, "Tungro": 0.7317} | - |
| riceleafbd | camera | 54 | {"Healthy": 36, "Tungro": 18} | 1.0000 | 1.0000–1.0000 | 1.0000 | {"Healthy": 1.0, "Tungro": 1.0} | - |

## Strict-test sensitivity (same models and predictions, flagged test images removed)

| exp | dataset | removed | normal macro_F1 | strict macro_F1 | 95% CI | images left | groups left | fewest groups in a class | classes lost |
|---|---|---|---|---|---|---|---|---|---|
| in_dataset | bd5 | sift20: 21 | 0.9505 | 0.9472 | 0.9018–0.9655 | 372 | 41 | 3 | - |
| in_dataset | bd5 | sift20_time30: 186 | 0.9505 | 0.9410 | 0.8697–0.9773 | 207 | 19 | 3 | - |
| in_dataset | dhan_shomadhan | sift20: 0 | 0.6574 | 0.6574 | 0.5644–0.7457 | 132 | 115 | 19 | - |
| in_dataset | dhan_shomadhan | sift20_time30: 77 | 0.6574 | 0.5755 | 0.4188–0.6997 | 55 | 49 | 11 | - |
| in_dataset | hasan_bf | sift20: 0 | 0.5658 | 0.5658 | 0.3686–0.6372 | 185 | 32 | 6 | - |
| in_dataset | hasan_bf | sift20_time30: 38 | 0.5658 | 0.5110 | 0.3097–0.6991 | 147 | 24 | 1 | - |
| in_dataset | riceleafbd | sift20: 3 | 0.8875 | 0.8873 | 0.8404–0.9253 | 192 | 146 | 18 | - |
| in_dataset | riceleafbd | sift20_time30: 45 | 0.8875 | 0.8714 | 0.8157–0.9161 | 150 | 124 | 3 | - |
| in_dataset | sethy | sift20: 23 | 0.9248 | 0.9230 | 0.8400–0.9756 | 728 | 38 | 5 | - |
| in_dataset | sethy | sift20_time30: 23 | 0.9248 | 0.9230 | 0.8400–0.9756 | 728 | 38 | 5 | - |
