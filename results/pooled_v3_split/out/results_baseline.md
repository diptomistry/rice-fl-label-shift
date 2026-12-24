# Baseline results

95% CI: bootstrap over test groups, 1,000 resamples. It is unreliable where a class has few groups.

| exp | train_sets | test_set | tested on | macro_F1 | 95% CI | accuracy | n_test | test groups | fewest groups in a class | excluded | classes_scored |
|---|---|---|---|---|---|---|---|---|---|---|---|
| pooled | bd5+dhan_shomadhan+hasan_bf+riceleafbd+sethy | bd5 | test split | 1.0000 | 1.0000–1.0000 | 1.0000 | 393 | 47 | 3 | 0 | Healthy, Blast, Tungro, SheathBlight |
| pooled | bd5+dhan_shomadhan+hasan_bf+riceleafbd+sethy | dhan_shomadhan | test split | 0.6791 | 0.5788–0.7646 | 0.6894 | 132 | 115 | 19 | 0 | BrownSpot, Blast, Tungro, SheathBlight |
| pooled | bd5+dhan_shomadhan+hasan_bf+riceleafbd+sethy | hasan_bf | test split | 0.6658 | 0.4074–0.7484 | 0.7027 | 185 | 32 | 6 | 0 | Healthy, BLB, BrownSpot, Blast, SheathBlight |
| pooled | bd5+dhan_shomadhan+hasan_bf+riceleafbd+sethy | riceleafbd | test split | 0.9181 | 0.8770–0.9533 | 0.9026 | 195 | 147 | 19 | 0 | Healthy, BLB, BrownSpot, Tungro |
| pooled | bd5+dhan_shomadhan+hasan_bf+riceleafbd+sethy | sethy | test split | 0.9224 | 0.8547–0.9666 | 0.9308 | 751 | 38 | 5 | 0 | BLB, BrownSpot, Blast, Tungro |

- mean in_dataset macro-F1: nan (n=0)
- mean lodo macro-F1: nan (n=0)
- gap: incomplete

## Strict-test sensitivity (same models and predictions, flagged test images removed)

| exp | dataset | removed | normal macro_F1 | strict macro_F1 | 95% CI | images left | groups left | fewest groups in a class | classes lost |
|---|---|---|---|---|---|---|---|---|---|
| pooled | bd5 | sift20: 21 | 1.0000 | 1.0000 | 1.0000–1.0000 | 372 | 41 | 3 | - |
| pooled | bd5 | sift20_time30: 186 | 1.0000 | 1.0000 | 1.0000–1.0000 | 207 | 19 | 3 | - |
| pooled | dhan_shomadhan | sift20: 0 | 0.6791 | 0.6791 | 0.5788–0.7646 | 132 | 115 | 19 | - |
| pooled | dhan_shomadhan | sift20_time30: 77 | 0.6791 | 0.5643 | 0.4117–0.6983 | 55 | 49 | 11 | - |
| pooled | hasan_bf | sift20: 0 | 0.6658 | 0.6658 | 0.4074–0.7484 | 185 | 32 | 6 | - |
| pooled | hasan_bf | sift20_time30: 38 | 0.6658 | 0.5893 | 0.3341–0.8108 | 147 | 24 | 1 | - |
| pooled | riceleafbd | sift20: 3 | 0.9181 | 0.9175 | 0.8764–0.9520 | 192 | 146 | 18 | - |
| pooled | riceleafbd | sift20_time30: 45 | 0.9181 | 0.9122 | 0.8639–0.9488 | 150 | 124 | 3 | - |
| pooled | sethy | sift20: 23 | 0.9224 | 0.9204 | 0.8507–0.9648 | 728 | 38 | 5 | - |
| pooled | sethy | sift20_time30: 23 | 0.9224 | 0.9204 | 0.8507–0.9648 | 728 | 38 | 5 | - |
