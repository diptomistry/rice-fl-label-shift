# Per-class F1 and confusion matrices (mock review 2f)

Standard labels. Per-class F1: mean ± sd over seeds. Confusion: rows = true class, counts summed over the three seeds, shown as row percentages.

## infed, BD5

Per-class F1:

| Method | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight |
|---|---|---|---|---|---|---|
| central | 0.992 ± 0.004 | n/a | n/a | 0.994 ± 0.005 | 0.995 ± 0.004 | 1.000 ± 0.000 |
| local | 0.976 ± 0.003 | n/a | n/a | 0.978 ± 0.012 | 0.980 ± 0.017 | 0.989 ± 0.005 |
| fedbn | 0.971 ± 0.015 | n/a | n/a | 0.951 ± 0.028 | 0.989 ± 0.010 | 0.989 ± 0.011 |
| fedavg_frozenbn | 0.966 ± 0.004 | n/a | n/a | 0.955 ± 0.000 | 1.000 ± 0.000 | 0.984 ± 0.009 |
| fedavg | 0.878 ± 0.018 | n/a | n/a | 0.443 ± 0.159 | 0.906 ± 0.034 | 0.714 ± 0.052 |

Confusion, central (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| Healthy | 98.6 | 0.0 | 0.0 | 0.8 | 0.6 | 0.0 | 360 |
| Blast | 0.3 | 0.0 | 0.0 | 99.7 | 0.0 | 0.0 | 324 |
| Tungro | 0.0 | 0.0 | 0.0 | 0.0 | 100.0 | 0.0 | 216 |
| SheathBlight | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 100.0 | 279 |

Confusion, local (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| Healthy | 98.1 | 0.0 | 0.0 | 0.0 | 1.9 | 0.0 | 360 |
| Blast | 3.1 | 0.0 | 0.0 | 95.7 | 0.0 | 1.2 | 324 |
| Tungro | 0.0 | 0.0 | 0.0 | 0.0 | 100.0 | 0.0 | 216 |
| SheathBlight | 0.0 | 0.0 | 0.0 | 0.0 | 0.7 | 99.3 | 279 |

Confusion, fedbn (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| Healthy | 97.8 | 0.8 | 0.0 | 0.6 | 0.8 | 0.0 | 360 |
| Blast | 4.0 | 1.9 | 0.9 | 91.7 | 0.3 | 1.2 | 324 |
| Tungro | 0.0 | 0.0 | 0.0 | 0.0 | 100.0 | 0.0 | 216 |
| SheathBlight | 0.0 | 0.0 | 0.0 | 0.4 | 0.4 | 99.3 | 279 |

Confusion, fedavg_frozenbn (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| Healthy | 94.2 | 0.3 | 0.0 | 5.6 | 0.0 | 0.0 | 360 |
| Blast | 0.9 | 0.6 | 0.0 | 97.2 | 0.0 | 1.2 | 324 |
| Tungro | 0.0 | 0.0 | 0.0 | 0.0 | 100.0 | 0.0 | 216 |
| SheathBlight | 0.0 | 0.0 | 1.4 | 0.4 | 0.0 | 98.2 | 279 |

Confusion, fedavg (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| Healthy | 94.7 | 0.3 | 0.6 | 3.1 | 0.0 | 1.4 | 360 |
| Blast | 17.0 | 17.6 | 0.0 | 34.0 | 1.5 | 29.9 | 324 |
| Tungro | 1.4 | 4.2 | 0.0 | 0.5 | 86.1 | 7.9 | 216 |
| SheathBlight | 6.5 | 1.4 | 0.4 | 12.5 | 1.1 | 78.1 | 279 |

## infed, Dhan-Shomadhan

Per-class F1:

| Method | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight |
|---|---|---|---|---|---|---|
| central | n/a | n/a | 0.737 ± 0.009 | 0.835 ± 0.030 | 0.780 ± 0.023 | 0.924 ± 0.038 |
| local | n/a | n/a | 0.763 ± 0.057 | 0.814 ± 0.024 | 0.722 ± 0.041 | 0.922 ± 0.006 |
| fedbn | n/a | n/a | 0.695 ± 0.101 | 0.642 ± 0.051 | 0.707 ± 0.069 | 0.827 ± 0.027 |
| fedavg_frozenbn | n/a | n/a | 0.559 ± 0.078 | 0.673 ± 0.033 | 0.647 ± 0.024 | 0.674 ± 0.084 |
| fedavg | n/a | n/a | 0.235 ± 0.074 | 0.491 ± 0.036 | 0.631 ± 0.062 | 0.326 ± 0.117 |

Confusion, central (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| BrownSpot | 0.0 | 3.2 | 77.8 | 6.3 | 4.8 | 7.9 | 63 |
| Blast | 0.0 | 0.0 | 9.8 | 84.6 | 4.1 | 1.6 | 123 |
| Tungro | 0.0 | 3.6 | 10.7 | 13.1 | 71.4 | 1.2 | 84 |
| SheathBlight | 0.0 | 1.6 | 0.0 | 5.6 | 1.6 | 91.3 | 126 |

Confusion, local (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| BrownSpot | 0.0 | 0.0 | 79.4 | 14.3 | 4.8 | 1.6 | 63 |
| Blast | 0.0 | 0.0 | 4.9 | 85.4 | 6.5 | 3.3 | 123 |
| Tungro | 0.0 | 0.0 | 10.7 | 20.2 | 67.9 | 1.2 | 84 |
| SheathBlight | 0.0 | 0.0 | 2.4 | 3.2 | 4.8 | 89.7 | 126 |

Confusion, fedbn (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| BrownSpot | 1.6 | 15.9 | 63.5 | 17.5 | 0.0 | 1.6 | 63 |
| Blast | 11.4 | 14.6 | 6.5 | 60.2 | 4.1 | 3.3 | 123 |
| Tungro | 0.0 | 11.9 | 2.4 | 20.2 | 60.7 | 4.8 | 84 |
| SheathBlight | 8.7 | 7.1 | 1.6 | 4.0 | 3.2 | 75.4 | 126 |

Confusion, fedavg_frozenbn (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| BrownSpot | 0.0 | 19.0 | 42.9 | 20.6 | 9.5 | 7.9 | 63 |
| Blast | 0.0 | 14.6 | 4.1 | 66.7 | 10.6 | 4.1 | 123 |
| Tungro | 0.0 | 8.3 | 1.2 | 21.4 | 65.5 | 3.6 | 84 |
| SheathBlight | 4.8 | 23.0 | 0.0 | 6.3 | 9.5 | 56.3 | 126 |

Confusion, fedavg (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| BrownSpot | 0.0 | 20.6 | 17.5 | 38.1 | 12.7 | 11.1 | 63 |
| Blast | 5.7 | 17.9 | 3.3 | 58.5 | 12.2 | 2.4 | 123 |
| Tungro | 1.2 | 10.7 | 8.3 | 16.7 | 61.9 | 1.2 | 84 |
| SheathBlight | 11.9 | 12.7 | 4.0 | 46.8 | 3.2 | 21.4 | 126 |

## infed, Hasan B&F

Per-class F1:

| Method | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight |
|---|---|---|---|---|---|---|
| central | 0.936 ± 0.032 | 0.506 ± 0.026 | 0.899 ± 0.011 | 0.661 ± 0.040 | n/a | 0.825 ± 0.037 |
| local | 0.936 ± 0.014 | 0.475 ± 0.042 | 0.848 ± 0.046 | 0.550 ± 0.124 | n/a | 0.795 ± 0.045 |
| fedbn | 0.972 ± 0.010 | 0.486 ± 0.123 | 0.886 ± 0.022 | 0.538 ± 0.074 | n/a | 0.751 ± 0.032 |
| fedavg_frozenbn | 0.989 ± 0.020 | 0.385 ± 0.105 | 0.887 ± 0.011 | 0.568 ± 0.054 | n/a | 0.625 ± 0.057 |
| fedavg | 0.942 ± 0.016 | 0.245 ± 0.082 | 0.687 ± 0.085 | 0.380 ± 0.072 | n/a | 0.441 ± 0.104 |

Confusion, central (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| Healthy | 97.8 | 0.0 | 2.2 | 0.0 | 0.0 | 0.0 | 90 |
| BLB | 0.0 | 63.2 | 0.0 | 31.6 | 0.0 | 5.3 | 57 |
| BrownSpot | 0.0 | 6.2 | 82.6 | 9.2 | 2.1 | 0.0 | 195 |
| Blast | 8.8 | 15.8 | 0.0 | 64.9 | 0.0 | 10.5 | 114 |
| SheathBlight | 0.0 | 19.2 | 0.0 | 0.0 | 0.0 | 80.8 | 99 |

Confusion, local (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| Healthy | 97.8 | 0.0 | 2.2 | 0.0 | 0.0 | 0.0 | 90 |
| BLB | 0.0 | 59.6 | 1.8 | 29.8 | 0.0 | 8.8 | 57 |
| BrownSpot | 0.0 | 8.7 | 77.4 | 13.3 | 0.0 | 0.5 | 195 |
| Blast | 8.8 | 18.4 | 5.3 | 53.5 | 0.0 | 14.0 | 114 |
| SheathBlight | 0.0 | 15.2 | 1.0 | 3.0 | 0.0 | 80.8 | 99 |

Confusion, fedbn (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| Healthy | 96.7 | 0.0 | 2.2 | 0.0 | 0.0 | 1.1 | 90 |
| BLB | 0.0 | 49.1 | 0.0 | 21.1 | 28.1 | 1.8 | 57 |
| BrownSpot | 0.5 | 1.0 | 81.5 | 7.2 | 7.7 | 2.1 | 195 |
| Blast | 0.9 | 12.3 | 2.6 | 48.2 | 20.2 | 15.8 | 114 |
| SheathBlight | 0.0 | 13.1 | 0.0 | 9.1 | 3.0 | 74.7 | 99 |

Confusion, fedavg_frozenbn (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| Healthy | 97.8 | 0.0 | 1.1 | 0.0 | 0.0 | 1.1 | 90 |
| BLB | 0.0 | 47.4 | 0.0 | 31.6 | 21.1 | 0.0 | 57 |
| BrownSpot | 0.0 | 0.5 | 80.5 | 4.6 | 14.4 | 0.0 | 195 |
| Blast | 0.0 | 18.4 | 0.9 | 51.8 | 16.7 | 12.3 | 114 |
| SheathBlight | 0.0 | 34.3 | 0.0 | 7.1 | 6.1 | 52.5 | 99 |

Confusion, fedavg (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| Healthy | 97.8 | 0.0 | 0.0 | 1.1 | 0.0 | 1.1 | 90 |
| BLB | 0.0 | 29.8 | 0.0 | 8.8 | 61.4 | 0.0 | 57 |
| BrownSpot | 4.1 | 6.2 | 52.8 | 19.0 | 17.4 | 0.5 | 195 |
| Blast | 0.9 | 15.8 | 0.0 | 35.1 | 42.1 | 6.1 | 114 |
| SheathBlight | 0.0 | 34.3 | 0.0 | 10.1 | 24.2 | 31.3 | 99 |

## infed, RiceLeafBD

Per-class F1:

| Method | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight |
|---|---|---|---|---|---|---|
| central | 1.000 ± 0.000 | 0.925 ± 0.007 | 0.955 ± 0.006 | n/a | 0.929 ± 0.011 | n/a |
| local | 1.000 ± 0.000 | 0.905 ± 0.048 | 0.961 ± 0.010 | n/a | 0.938 ± 0.034 | n/a |
| fedbn | 0.986 ± 0.000 | 0.746 ± 0.021 | 0.930 ± 0.002 | n/a | 0.906 ± 0.011 | n/a |
| fedavg_frozenbn | 0.991 ± 0.008 | 0.685 ± 0.012 | 0.898 ± 0.026 | n/a | 0.898 ± 0.013 | n/a |
| fedavg | 0.938 ± 0.026 | 0.610 ± 0.076 | 0.818 ± 0.054 | n/a | 0.865 ± 0.031 | n/a |

Confusion, central (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| Healthy | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 108 |
| BLB | 0.0 | 90.0 | 2.7 | 0.0 | 6.7 | 0.7 | 150 |
| BrownSpot | 0.0 | 1.3 | 94.2 | 0.0 | 4.5 | 0.0 | 156 |
| Tungro | 0.0 | 2.9 | 0.6 | 0.6 | 95.3 | 0.6 | 171 |

Confusion, local (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| Healthy | 100.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 108 |
| BLB | 0.0 | 89.3 | 2.0 | 0.0 | 8.7 | 0.0 | 150 |
| BrownSpot | 0.0 | 3.8 | 94.9 | 0.0 | 1.3 | 0.0 | 156 |
| Tungro | 0.0 | 3.5 | 0.6 | 0.0 | 95.9 | 0.0 | 171 |

Confusion, fedbn (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| Healthy | 97.2 | 0.0 | 0.0 | 0.0 | 0.0 | 2.8 | 108 |
| BLB | 0.0 | 65.3 | 0.7 | 6.0 | 4.0 | 24.0 | 150 |
| BrownSpot | 0.0 | 2.6 | 89.1 | 5.1 | 2.6 | 0.6 | 156 |
| Tungro | 0.0 | 6.4 | 1.8 | 2.3 | 87.7 | 1.8 | 171 |

Confusion, fedavg_frozenbn (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| Healthy | 99.1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.9 | 108 |
| BLB | 0.7 | 56.7 | 0.0 | 6.0 | 8.0 | 28.7 | 150 |
| BrownSpot | 0.0 | 3.2 | 82.1 | 10.3 | 3.8 | 0.6 | 156 |
| Tungro | 0.0 | 4.7 | 0.6 | 4.7 | 90.1 | 0.0 | 171 |

Confusion, fedavg (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| Healthy | 98.1 | 0.0 | 0.0 | 0.9 | 0.0 | 0.9 | 108 |
| BLB | 4.0 | 50.7 | 1.3 | 7.3 | 10.7 | 26.0 | 150 |
| BrownSpot | 3.8 | 5.1 | 71.2 | 10.9 | 7.1 | 1.9 | 156 |
| Tungro | 0.0 | 8.2 | 1.2 | 1.8 | 88.3 | 0.6 | 171 |

## infed, Sethy

Per-class F1:

| Method | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight |
|---|---|---|---|---|---|---|
| central | n/a | 0.961 ± 0.025 | 0.981 ± 0.015 | 0.954 ± 0.034 | 0.986 ± 0.006 | n/a |
| local | n/a | 0.946 ± 0.034 | 0.971 ± 0.022 | 0.934 ± 0.053 | 0.998 ± 0.004 | n/a |
| fedbn | n/a | 0.865 ± 0.043 | 0.961 ± 0.037 | 0.845 ± 0.013 | 0.998 ± 0.004 | n/a |
| fedavg_frozenbn | n/a | 0.688 ± 0.018 | 0.966 ± 0.000 | 0.535 ± 0.144 | 0.995 ± 0.001 | n/a |
| fedavg | n/a | 0.722 ± 0.118 | 0.973 ± 0.003 | 0.665 ± 0.075 | 0.979 ± 0.007 | n/a |

Confusion, central (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| BLB | 0.0 | 94.8 | 0.2 | 1.4 | 3.6 | 0.0 | 558 |
| BrownSpot | 0.0 | 0.9 | 98.1 | 0.9 | 0.0 | 0.0 | 540 |
| Blast | 0.0 | 2.1 | 2.3 | 94.0 | 0.0 | 1.6 | 432 |
| Tungro | 0.0 | 0.0 | 0.0 | 0.0 | 100.0 | 0.0 | 723 |

Confusion, local (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| BLB | 0.0 | 92.1 | 1.6 | 6.3 | 0.0 | 0.0 | 558 |
| BrownSpot | 0.0 | 1.3 | 98.3 | 0.2 | 0.2 | 0.0 | 540 |
| Blast | 0.0 | 1.6 | 3.2 | 94.7 | 0.5 | 0.0 | 432 |
| Tungro | 0.0 | 0.0 | 0.0 | 0.0 | 100.0 | 0.0 | 723 |

Confusion, fedbn (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| BLB | 1.6 | 77.4 | 0.0 | 3.9 | 0.0 | 17.0 | 558 |
| BrownSpot | 4.4 | 0.2 | 93.0 | 0.0 | 0.0 | 2.4 | 540 |
| Blast | 0.9 | 1.4 | 0.5 | 76.9 | 0.7 | 19.7 | 432 |
| Tungro | 0.0 | 0.0 | 0.0 | 0.0 | 100.0 | 0.0 | 723 |

Confusion, fedavg_frozenbn (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| BLB | 0.0 | 52.5 | 0.0 | 5.0 | 1.3 | 41.2 | 558 |
| BrownSpot | 0.0 | 0.0 | 93.3 | 0.0 | 0.0 | 6.7 | 540 |
| Blast | 0.0 | 0.2 | 0.0 | 39.8 | 0.0 | 60.0 | 432 |
| Tungro | 0.0 | 0.0 | 0.0 | 0.0 | 100.0 | 0.0 | 723 |

Confusion, fedavg (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| BLB | 0.7 | 58.6 | 0.4 | 2.0 | 3.8 | 34.6 | 558 |
| BrownSpot | 0.0 | 0.0 | 97.2 | 0.7 | 0.0 | 2.0 | 540 |
| Blast | 0.7 | 0.9 | 2.8 | 51.9 | 0.0 | 43.8 | 432 |
| Tungro | 0.0 | 1.2 | 0.0 | 0.1 | 98.6 | 0.0 | 723 |

## loco, BD5

Per-class F1:

| Method | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight |
|---|---|---|---|---|---|---|
| central | 0.140 ± 0.183 | n/a | n/a | 0.357 ± 0.047 | 0.499 ± 0.253 | 0.271 ± 0.075 |
| fedbn | 0.468 ± 0.139 | n/a | n/a | 0.193 ± 0.091 | 0.379 ± 0.285 | 0.492 ± 0.054 |
| fedavg_frozenbn | 0.175 ± 0.180 | n/a | n/a | 0.093 ± 0.065 | 0.755 ± 0.094 | 0.369 ± 0.010 |
| fedavg | 0.485 ± 0.189 | n/a | n/a | 0.150 ± 0.061 | 0.393 ± 0.104 | 0.471 ± 0.017 |

Confusion, central (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| Healthy | 9.4 | 3.8 | 2.6 | 57.9 | 14.1 | 12.2 | 2481 |
| Blast | 6.0 | 16.5 | 5.6 | 48.5 | 9.3 | 14.2 | 2160 |
| Tungro | 0.1 | 3.7 | 4.3 | 37.9 | 51.5 | 2.6 | 1482 |
| SheathBlight | 1.3 | 15.6 | 14.1 | 41.3 | 5.4 | 22.2 | 1869 |

Confusion, fedbn (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| Healthy | 37.2 | 3.1 | 0.2 | 30.2 | 2.9 | 26.4 | 2481 |
| Blast | 15.6 | 7.6 | 0.1 | 18.1 | 4.5 | 54.0 | 2160 |
| Tungro | 1.8 | 2.6 | 0.8 | 15.4 | 32.0 | 47.5 | 1482 |
| SheathBlight | 4.9 | 2.9 | 0.2 | 12.6 | 4.7 | 74.6 | 1869 |

Confusion, fedavg_frozenbn (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| Healthy | 11.4 | 1.0 | 0.1 | 4.9 | 1.2 | 81.3 | 2481 |
| Blast | 5.1 | 2.5 | 1.6 | 6.8 | 2.4 | 81.7 | 2160 |
| Tungro | 0.0 | 0.7 | 1.4 | 8.8 | 65.0 | 24.0 | 1482 |
| SheathBlight | 0.6 | 1.0 | 2.3 | 23.4 | 0.2 | 72.6 | 1869 |

Confusion, fedavg (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| Healthy | 42.3 | 1.0 | 2.4 | 32.2 | 3.1 | 19.0 | 2481 |
| Blast | 20.6 | 5.6 | 2.2 | 14.0 | 4.9 | 52.7 | 2160 |
| Tungro | 1.3 | 6.0 | 2.6 | 14.6 | 29.1 | 46.4 | 1482 |
| SheathBlight | 6.8 | 4.8 | 0.7 | 16.4 | 2.1 | 69.1 | 1869 |

## loco, Dhan-Shomadhan

Per-class F1:

| Method | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight |
|---|---|---|---|---|---|---|
| central | n/a | n/a | 0.145 ± 0.017 | 0.149 ± 0.052 | 0.706 ± 0.016 | 0.245 ± 0.092 |
| fedbn | n/a | n/a | 0.096 ± 0.016 | 0.321 ± 0.166 | 0.651 ± 0.036 | 0.249 ± 0.219 |
| fedavg_frozenbn | n/a | n/a | 0.136 ± 0.111 | 0.144 ± 0.010 | 0.641 ± 0.003 | 0.189 ± 0.042 |
| fedavg | n/a | n/a | 0.086 ± 0.086 | 0.364 ± 0.029 | 0.660 ± 0.050 | 0.212 ± 0.193 |

Confusion, central (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| BrownSpot | 1.4 | 23.7 | 13.2 | 3.8 | 7.0 | 50.8 | 417 |
| Blast | 7.6 | 18.2 | 24.0 | 11.7 | 8.2 | 30.3 | 804 |
| Tungro | 6.0 | 9.8 | 7.7 | 2.1 | 65.6 | 8.8 | 582 |
| SheathBlight | 26.1 | 10.1 | 4.5 | 34.0 | 2.7 | 22.5 | 849 |

Confusion, fedbn (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| BrownSpot | 1.9 | 13.9 | 7.2 | 21.6 | 13.9 | 41.5 | 417 |
| Blast | 7.2 | 19.5 | 10.1 | 31.3 | 18.2 | 13.7 | 804 |
| Tungro | 2.1 | 11.2 | 6.9 | 5.0 | 68.9 | 6.0 | 582 |
| SheathBlight | 18.8 | 16.1 | 6.0 | 31.3 | 5.7 | 22.0 | 849 |

Confusion, fedavg_frozenbn (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| BrownSpot | 1.4 | 7.0 | 12.5 | 10.8 | 10.3 | 58.0 | 417 |
| Blast | 10.3 | 9.6 | 18.0 | 11.2 | 27.5 | 23.4 | 804 |
| Tungro | 2.7 | 4.1 | 3.8 | 1.9 | 73.9 | 13.6 | 582 |
| SheathBlight | 14.8 | 20.4 | 5.3 | 35.1 | 7.8 | 16.6 | 849 |

Confusion, fedavg (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| BrownSpot | 2.4 | 10.6 | 7.9 | 32.1 | 16.5 | 30.5 | 417 |
| Blast | 5.8 | 13.4 | 11.7 | 35.4 | 26.6 | 7.0 | 804 |
| Tungro | 1.5 | 5.8 | 7.6 | 3.1 | 77.7 | 4.3 | 582 |
| SheathBlight | 25.3 | 10.4 | 6.2 | 35.7 | 6.1 | 16.3 | 849 |

## loco, Hasan B&F

Per-class F1:

| Method | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight |
|---|---|---|---|---|---|---|
| central | 0.321 ± 0.069 | 0.103 ± 0.033 | 0.483 ± 0.032 | 0.096 ± 0.063 | n/a | 0.030 ± 0.016 |
| fedbn | 0.509 ± 0.107 | 0.215 ± 0.142 | 0.338 ± 0.071 | 0.222 ± 0.082 | n/a | 0.332 ± 0.011 |
| fedavg_frozenbn | 0.796 ± 0.027 | 0.327 ± 0.005 | 0.320 ± 0.005 | 0.238 ± 0.026 | n/a | 0.137 ± 0.043 |
| fedavg | 0.597 ± 0.054 | 0.211 ± 0.131 | 0.321 ± 0.031 | 0.156 ± 0.073 | n/a | 0.292 ± 0.034 |

Confusion, central (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| Healthy | 23.4 | 13.2 | 3.7 | 20.1 | 18.2 | 21.4 | 462 |
| BLB | 1.9 | 12.3 | 7.3 | 0.6 | 78.0 | 0.0 | 537 |
| BrownSpot | 6.0 | 1.9 | 46.9 | 8.5 | 35.6 | 1.0 | 780 |
| Blast | 1.7 | 15.3 | 28.5 | 6.3 | 47.7 | 0.5 | 810 |
| SheathBlight | 3.6 | 56.3 | 10.9 | 3.7 | 23.7 | 1.7 | 801 |

Confusion, fedbn (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| Healthy | 50.2 | 9.7 | 1.9 | 12.3 | 4.1 | 21.6 | 462 |
| BLB | 8.2 | 27.4 | 1.3 | 3.7 | 45.4 | 14.0 | 537 |
| BrownSpot | 12.9 | 8.3 | 22.7 | 5.1 | 16.4 | 34.5 | 780 |
| Blast | 2.8 | 20.9 | 8.0 | 16.0 | 25.4 | 26.8 | 810 |
| SheathBlight | 3.6 | 28.5 | 0.4 | 14.1 | 17.1 | 36.3 | 801 |

Confusion, fedavg_frozenbn (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| Healthy | 72.7 | 7.6 | 7.4 | 0.6 | 3.9 | 7.8 | 462 |
| BLB | 0.7 | 48.8 | 4.1 | 3.2 | 41.2 | 2.0 | 537 |
| BrownSpot | 4.5 | 4.7 | 25.0 | 9.7 | 20.4 | 35.6 | 780 |
| Blast | 0.1 | 16.4 | 22.3 | 15.8 | 26.2 | 19.1 | 810 |
| SheathBlight | 0.9 | 74.4 | 0.6 | 4.4 | 8.2 | 11.5 | 801 |

Confusion, fedavg (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| Healthy | 60.8 | 8.7 | 1.3 | 8.4 | 3.7 | 17.1 | 462 |
| BLB | 5.6 | 26.1 | 4.1 | 2.4 | 56.6 | 5.2 | 537 |
| BrownSpot | 11.5 | 8.2 | 22.4 | 8.6 | 17.8 | 31.4 | 780 |
| Blast | 3.2 | 17.9 | 11.2 | 10.7 | 37.0 | 19.9 | 810 |
| SheathBlight | 5.6 | 35.0 | 2.4 | 7.7 | 21.3 | 28.0 | 801 |

## loco, RiceLeafBD

Per-class F1:

| Method | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight |
|---|---|---|---|---|---|---|
| central | 0.714 ± 0.044 | 0.186 ± 0.029 | 0.493 ± 0.038 | n/a | 0.344 ± 0.068 | n/a |
| fedbn | 0.420 ± 0.317 | 0.337 ± 0.024 | 0.518 ± 0.048 | n/a | 0.434 ± 0.031 | n/a |
| fedavg_frozenbn | 0.739 ± 0.031 | 0.475 ± 0.069 | 0.649 ± 0.021 | n/a | 0.692 ± 0.047 | n/a |
| fedavg | 0.529 ± 0.123 | 0.376 ± 0.044 | 0.412 ± 0.034 | n/a | 0.494 ± 0.161 | n/a |

Confusion, central (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| Healthy | 59.7 | 12.8 | 13.2 | 1.7 | 0.1 | 12.4 | 756 |
| BLB | 2.2 | 14.0 | 26.0 | 15.6 | 6.3 | 35.9 | 1002 |
| BrownSpot | 0.7 | 6.1 | 61.3 | 13.6 | 5.0 | 13.4 | 1041 |
| Tungro | 1.8 | 13.4 | 37.0 | 13.6 | 22.5 | 11.7 | 1482 |

Confusion, fedbn (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| Healthy | 41.1 | 45.5 | 2.4 | 2.4 | 1.9 | 6.7 | 756 |
| BLB | 9.0 | 43.1 | 6.7 | 9.1 | 4.0 | 28.1 | 1002 |
| BrownSpot | 5.5 | 16.4 | 42.9 | 10.9 | 4.0 | 20.3 | 1041 |
| Tungro | 5.9 | 41.7 | 9.8 | 4.7 | 29.6 | 8.3 | 1482 |

Confusion, fedavg_frozenbn (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| Healthy | 64.2 | 5.4 | 1.2 | 2.2 | 6.0 | 21.0 | 756 |
| BLB | 2.9 | 43.1 | 2.8 | 5.7 | 10.7 | 34.8 | 1002 |
| BrownSpot | 0.7 | 6.5 | 55.0 | 23.3 | 5.8 | 8.6 | 1041 |
| Tungro | 2.3 | 17.7 | 7.7 | 7.9 | 60.5 | 3.8 | 1482 |

Confusion, fedavg (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| Healthy | 46.6 | 20.4 | 8.9 | 5.4 | 3.0 | 15.7 | 756 |
| BLB | 4.1 | 44.5 | 5.2 | 12.2 | 6.1 | 27.9 | 1002 |
| BrownSpot | 4.8 | 21.4 | 30.9 | 15.6 | 7.2 | 20.1 | 1041 |
| Tungro | 7.0 | 37.6 | 5.5 | 6.2 | 37.7 | 6.1 | 1482 |

## loco, Sethy

Per-class F1:

| Method | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight |
|---|---|---|---|---|---|---|
| central | n/a | 0.532 ± 0.022 | 0.687 ± 0.032 | 0.136 ± 0.048 | 0.567 ± 0.101 | n/a |
| fedbn | n/a | 0.210 ± 0.035 | 0.669 ± 0.041 | 0.196 ± 0.025 | 0.675 ± 0.058 | n/a |
| fedavg_frozenbn | n/a | 0.318 ± 0.037 | 0.821 ± 0.038 | 0.213 ± 0.020 | 0.574 ± 0.044 | n/a |
| fedavg | n/a | 0.156 ± 0.049 | 0.681 ± 0.024 | 0.227 ± 0.045 | 0.620 ± 0.075 | n/a |

Confusion, central (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| BLB | 3.5 | 46.6 | 7.6 | 22.5 | 10.9 | 8.9 | 3978 |
| BrownSpot | 3.8 | 4.2 | 80.4 | 5.7 | 3.1 | 2.8 | 3600 |
| Blast | 1.9 | 17.6 | 43.6 | 11.4 | 8.0 | 17.6 | 2880 |
| Tungro | 2.1 | 12.0 | 9.3 | 12.8 | 47.6 | 16.3 | 3924 |

Confusion, fedbn (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| BLB | 5.3 | 14.2 | 3.7 | 44.4 | 7.2 | 25.3 | 3978 |
| BrownSpot | 7.7 | 1.1 | 67.9 | 18.6 | 0.7 | 4.1 | 3600 |
| Blast | 2.5 | 7.0 | 29.1 | 21.5 | 2.4 | 37.5 | 2880 |
| Tungro | 7.3 | 14.9 | 7.1 | 8.8 | 56.2 | 5.7 | 3924 |

Confusion, fedavg_frozenbn (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| BLB | 0.4 | 23.3 | 1.7 | 25.7 | 4.8 | 44.2 | 3978 |
| BrownSpot | 1.2 | 1.1 | 83.1 | 10.1 | 0.1 | 4.4 | 3600 |
| Blast | 0.2 | 4.0 | 19.0 | 19.1 | 0.4 | 57.3 | 2880 |
| Tungro | 1.7 | 19.9 | 2.3 | 8.8 | 42.5 | 24.9 | 3924 |

Confusion, fedavg (row %):

| True \ Pred | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | n |
|---|---|---|---|---|---|---|---|
| BLB | 7.6 | 10.0 | 3.8 | 43.7 | 8.4 | 26.5 | 3978 |
| BrownSpot | 10.7 | 0.8 | 67.1 | 16.7 | 0.6 | 4.2 | 3600 |
| Blast | 2.1 | 4.0 | 21.9 | 25.3 | 1.4 | 45.3 | 2880 |
| Tungro | 10.2 | 15.6 | 7.6 | 9.7 | 49.8 | 7.1 | 3924 |

