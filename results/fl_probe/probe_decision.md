# FL stability probe

## (a) fedavg (BN), lr 0.01

| round | loss bd5 | loss dhan_shomadhan | loss hasan_bf | loss riceleafbd | loss sethy | steps skipped | steps clipped (mean over clients) |
|---|---|---|---|---|---|---|---|
| 1 | 1.2447 | 2.5450 | 2.1284 | 1.6820 | 0.6938 | 2.5% | 99.8% |
| 2 | 0.6098 | 1.7454 | 1.5457 | 0.9337 | 0.2498 | 0.0% | 97.4% |
| 3 | 0.4763 | 1.6738 | 1.4499 | 0.8114 | 0.1802 | 0.0% | 95.0% |
| 4 | 0.3909 | 1.6716 | 1.4008 | 0.8238 | 0.1298 | 0.0% | 89.5% |
| 5 | 0.2911 | 1.5872 | 1.2854 | 0.7330 | 0.0943 | 0.0% | 83.8% |
| 6 | 0.2690 | 1.5184 | 1.2982 | 0.6946 | 0.0753 | 0.0% | 81.3% |
| 7 | 0.2500 | 1.5476 | 1.2419 | 0.7295 | 0.0674 | 0.0% | 80.6% |
| 8 | 0.2259 | 1.6207 | 1.2330 | 0.7110 | 0.0611 | 0.0% | 77.0% |
| 9 | 0.2201 | 1.7370 | 1.4509 | 0.8244 | 0.0647 | 0.0% | 80.2% |
| 10 | 0.2101 | 1.8820 | 1.3894 | 0.8723 | 0.0440 | 0.0% | 76.5% |

In-federation macro-F1 at round 10: **0.6023** [0.5430, 0.6256], chance 0.240. Per client: bd5 0.6930, dhan_shomadhan 0.3477, hasan_bf 0.4285, riceleafbd 0.6845, sethy 0.8578.
**LEARNS**: macro-F1 0.6023 [0.5430, 0.6256] vs chance 0.240; loss falling for every client

## (b) fedavg_frozenbn, lr 0.01

| round | loss bd5 | loss dhan_shomadhan | loss hasan_bf | loss riceleafbd | loss sethy | steps skipped | steps clipped (mean over clients) |
|---|---|---|---|---|---|---|---|
| 1 | 1.3663 | 1.7939 | 1.8623 | 1.1812 | 1.0385 | 1.7% | 79.8% |
| 2 | 0.8789 | 1.3156 | 1.4352 | 1.1801 | 0.6451 | 0.0% | 87.5% |
| 3 | 0.6039 | 1.2786 | 1.1398 | 0.8896 | 0.4426 | 0.0% | 91.6% |
| 4 | 0.4976 | 1.2251 | 1.1357 | 0.7202 | 0.3731 | 0.0% | 92.8% |
| 5 | 0.4267 | 1.2212 | 1.0648 | 0.6819 | 0.2654 | 0.0% | 90.7% |
| 6 | 0.3754 | 1.1136 | 0.9549 | 0.5669 | 0.2014 | 0.0% | 85.3% |
| 7 | 0.3104 | 1.1794 | 1.0380 | 0.5386 | 0.1311 | 0.0% | 78.9% |
| 8 | 0.2299 | 1.1272 | 0.9892 | 0.5024 | 0.0832 | 0.0% | 77.5% |
| 9 | 0.1924 | 1.1885 | 1.0329 | 0.5153 | 0.0671 | 0.0% | 73.6% |
| 10 | 0.1840 | 1.2975 | 1.1169 | 0.5487 | 0.0582 | 0.0% | 73.0% |

In-federation macro-F1 at round 10: **0.6567** [0.6059, 0.6791], chance 0.240. Per client: bd5 0.8404, dhan_shomadhan 0.3471, hasan_bf 0.4547, riceleafbd 0.7628, sethy 0.8785.
**LEARNS**: macro-F1 0.6567 [0.6059, 0.6791] vs chance 0.240; loss falling for every client

## (c) fedavg_frozenbn, lr 0.001 (diagnostic only)

| round | loss bd5 | loss dhan_shomadhan | loss hasan_bf | loss riceleafbd | loss sethy | steps skipped | steps clipped (mean over clients) |
|---|---|---|---|---|---|---|---|
| 1 | 1.0799 | 2.1354 | 2.0620 | 1.5126 | 0.6776 | 2.1% | 100.0% |
| 2 | 0.7064 | 1.2831 | 1.3900 | 0.8014 | 0.3493 | 0.0% | 99.8% |
| 3 | 0.4894 | 1.2684 | 1.3807 | 0.7435 | 0.2765 | 0.0% | 99.6% |
| 4 | 0.4195 | 1.3264 | 1.3562 | 0.6765 | 0.2202 | 0.0% | 100.0% |
| 5 | 0.4165 | 1.2770 | 1.2620 | 0.6732 | 0.1665 | 0.0% | 99.0% |
| 6 | 0.3709 | 1.2797 | 1.2917 | 0.6547 | 0.1462 | 0.0% | 98.4% |
| 7 | 0.3270 | 1.3035 | 1.3724 | 0.6586 | 0.1317 | 0.0% | 98.0% |
| 8 | 0.2923 | 1.4068 | 1.4198 | 0.6438 | 0.0971 | 0.0% | 96.9% |
| 9 | 0.3265 | 1.5752 | 1.5218 | 0.6915 | 0.0999 | 0.0% | 97.1% |
| 10 | 0.3591 | 1.8668 | 1.6934 | 0.7470 | 0.0833 | 0.0% | 95.7% |

In-federation macro-F1 at round 10: **0.5799** [0.5268, 0.6083], chance 0.240. Per client: bd5 0.8211, dhan_shomadhan 0.2418, hasan_bf 0.3642, riceleafbd 0.6718, sethy 0.8006.
**LEARNS**: macro-F1 0.5799 [0.5268, 0.6083] vs chance 0.240; loss falling for every client

## (d) fedavg + GN, lr 0.01

| round | loss bd5 | loss dhan_shomadhan | loss hasan_bf | loss riceleafbd | loss sethy | steps skipped | steps clipped (mean over clients) |
|---|---|---|---|---|---|---|---|
| 1 | 2.6792 | 4.4338 | 3.8953 | 2.8751 | 2.3894 | 0.8% | 99.7% |
| 2 | 1.5960 | 1.9825 | 2.2558 | 1.6804 | 1.1830 | 0.0% | 94.7% |
| 3 | 1.6233 | 1.5983 | 1.6547 | 1.4091 | 0.9971 | 0.0% | 86.1% |
| 4 | 1.3202 | 1.4379 | 1.6927 | 1.4458 | 0.8441 | 0.0% | 76.5% |
| 5 | 1.1550 | 1.5543 | 1.4816 | 1.3948 | 0.6960 | 0.4% | 75.7% |
| 6 | 1.0053 | 1.3637 | 1.5443 | 1.2194 | 0.5938 | 0.0% | 80.8% |
| 7 | 0.7915 | 1.3224 | 1.5017 | 1.1394 | 0.4933 | 0.0% | 80.8% |
| 8 | 0.7597 | 1.3566 | 1.5538 | 1.0883 | 0.3969 | 0.0% | 83.6% |
| 9 | 0.7053 | 1.3981 | 1.5747 | 1.1508 | 0.3441 | 0.0% | 87.0% |
| 10 | 0.7553 | 1.6062 | 1.7313 | 1.2369 | 0.3360 | 0.0% | 86.6% |

In-federation macro-F1 at round 10: **0.3651** [0.3089, 0.3992], chance 0.240. Per client: bd5 0.4877, dhan_shomadhan 0.2753, hasan_bf 0.1821, riceleafbd 0.2271, sethy 0.6533.
**LEARNS**: macro-F1 0.3651 [0.3089, 0.3992] vs chance 0.240; loss falling for every client

## Decision

Decision rule:
- Frozen BN stays in the study only if (b) learns at lr 0.01.
- If only (c) works, frozen BN is dropped and reported in the paper as "unstable with ImageNet statistics on MobileNetV2".
- GN stays in the infed plan as a control, unless it is still at chance at round 10.

How it is measured: chance: mean over clients of 1 / (number of classes of the client), about the macro-F1 of random guessing. - above chance: lower end of the 95% CI of the in-federation mean macro-F1 (standard variant, last round) > chance. - loss falling: last-round training loss below the round-1 loss for every client. - learns = finished, loss falling and above chance.

Result:
- (a) BN + clipping: healthy. Training works with clipping; this is not a comparison with an unclipped run.
- Frozen BN: KEEP. (b) learns at lr 0.01.
- GN: KEEP in infed as a control, above chance at the last round.
