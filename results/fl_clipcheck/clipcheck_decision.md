# Gradient-clipping check

## Run 1: fedavg, clip 0 (off)

Training loss, with the share of steps clipped in brackets:

| round | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | steps skipped |
|---|---|---|---|---|---|---|
| 1 | 1.0572 (0%) | 2.2168 (0%) | 1.8693 (0%) | 1.2179 (0%) | 0.6509 (0%) | 2.1% |
| 2 | 0.4961 (0%) | 1.3130 (0%) | 1.1264 (0%) | 0.7279 (0%) | 0.2461 (0%) | 0.0% |
| 3 | 0.3973 (0%) | 1.3157 (0%) | 1.0648 (0%) | 0.7042 (0%) | 0.1455 (0%) | 0.0% |
| 4 | 0.3513 (0%) | 1.2255 (0%) | 1.0791 (0%) | 0.6274 (0%) | 0.1423 (0%) | 0.0% |
| 5 | 0.2639 (0%) | 1.2432 (0%) | 0.9495 (0%) | 0.5525 (0%) | 0.0907 (0%) | 0.0% |
| 6 | 0.2598 (0%) | 1.1201 (0%) | 0.9206 (0%) | 0.5093 (0%) | 0.0819 (0%) | 0.0% |
| 7 | 0.2399 (0%) | 1.2216 (0%) | 0.9384 (0%) | 0.5062 (0%) | 0.0694 (0%) | 0.0% |
| 8 | 0.2482 (0%) | 1.1925 (0%) | 0.9150 (0%) | 0.5270 (0%) | 0.0669 (0%) | 0.0% |
| 9 | 0.2233 (0%) | 1.2579 (0%) | 0.9011 (0%) | 0.5673 (0%) | 0.0678 (0%) | 0.0% |
| 10 | 0.2122 (0%) | 1.2831 (0%) | 0.9927 (0%) | 0.5839 (0%) | 0.0658 (0%) | 0.0% |
| **mean** | 0.0% clipped, grad norm 6.7 | 0.0% clipped, grad norm 12.8 | 0.0% clipped, grad norm 10.7 | 0.0% clipped, grad norm 8.4 | 0.0% clipped, grad norm 4.0 | |

In-federation macro-F1 at round 10: **0.5880** [0.5397, 0.6107], chance 0.240. Per client: bd5 0.5745, dhan_shomadhan 0.3340, hasan_bf 0.5057, riceleafbd 0.6980, sethy 0.8279.
**TRAINS**; loss lower in the last round than in round 1 for every client.

## Run 2: fedavg, clip 20

Training loss, with the share of steps clipped in brackets:

| round | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | steps skipped |
|---|---|---|---|---|---|---|
| 1 | 1.2909 (44%) | 2.1796 (100%) | 1.8006 (44%) | 1.3884 (55%) | 0.6453 (10%) | 2.1% |
| 2 | 0.5186 (2%) | 1.3262 (15%) | 1.1590 (0%) | 0.7450 (0%) | 0.2308 (0%) | 0.0% |
| 3 | 0.3788 (2%) | 1.3271 (0%) | 1.0881 (0%) | 0.6463 (0%) | 0.1523 (0%) | 0.0% |
| 4 | 0.3131 (0%) | 1.2590 (0%) | 1.0022 (0%) | 0.5991 (0%) | 0.1263 (0%) | 0.0% |
| 5 | 0.2574 (0%) | 1.2146 (0%) | 0.9903 (0%) | 0.5995 (0%) | 0.0741 (0%) | 0.0% |
| 6 | 0.2402 (0%) | 1.1744 (0%) | 0.9252 (0%) | 0.5638 (0%) | 0.0707 (0%) | 0.0% |
| 7 | 0.2018 (2%) | 1.1241 (0%) | 0.9000 (0%) | 0.5335 (0%) | 0.0670 (0%) | 0.0% |
| 8 | 0.2206 (0%) | 1.2030 (0%) | 0.9604 (0%) | 0.5441 (0%) | 0.0588 (0%) | 0.0% |
| 9 | 0.2002 (2%) | 1.1500 (0%) | 0.8825 (0%) | 0.5494 (0%) | 0.0728 (0%) | 0.0% |
| 10 | 0.1929 (2%) | 1.3245 (0%) | 1.0175 (0%) | 0.6242 (0%) | 0.0622 (0%) | 0.0% |
| **mean** | 5.3% clipped, grad norm 7.4 | 11.5% clipped, grad norm 13.6 | 4.4% clipped, grad norm 10.3 | 5.5% clipped, grad norm 8.9 | 1.0% clipped, grad norm 3.8 | |

In-federation macro-F1 at round 10: **0.5778** [0.5239, 0.6039], chance 0.240. Per client: bd5 0.5710, dhan_shomadhan 0.2867, hasan_bf 0.4822, riceleafbd 0.7384, sethy 0.8108.
**TRAINS**; loss lower in the last round than in round 1 for every client.

## Run 3: fedavg_frozenbn, clip 20

Training loss, with the share of steps clipped in brackets:

| round | bd5 | dhan_shomadhan | hasan_bf | riceleafbd | sethy | steps skipped |
|---|---|---|---|---|---|---|
| 1 | 1.6105 (9%) | 1.9508 (25%) | 1.8780 (12%) | 3.1362 (59%) | 1.4645 (3%) | 2.1% |
| 2 | 1.3763 (0%) | 1.3840 (0%) | 1.6096 (0%) | 1.3788 (0%) | 1.3808 (0%) | 0.0% |
| 3 | 1.3746 (0%) | 1.3836 (0%) | 1.6117 (0%) | 1.3832 (0%) | 1.3800 (0%) | 0.0% |
| 4 | 1.3756 (0%) | 1.3850 (0%) | 1.6128 (0%) | 1.3841 (0%) | 1.3796 (0%) | 0.0% |
| 5 | 1.3760 (0%) | 1.3864 (0%) | 1.6158 (0%) | 1.3878 (0%) | 1.3797 (0%) | 0.0% |
| 6 | 1.3770 (0%) | 1.3873 (0%) | 1.6176 (0%) | 1.3915 (0%) | 1.3796 (0%) | 0.0% |
| 7 | 1.3787 (0%) | 1.3889 (0%) | 1.6198 (0%) | 1.3942 (0%) | 1.3796 (0%) | 0.0% |
| 8 | 1.3800 (0%) | 1.3900 (0%) | 1.6221 (0%) | 1.3976 (0%) | 1.3796 (0%) | 0.0% |
| 9 | 1.3813 (0%) | 1.3912 (0%) | 1.6235 (0%) | 1.4007 (0%) | 1.3796 (0%) | 0.0% |
| 10 | 1.3823 (0%) | 1.3918 (0%) | 1.6245 (0%) | 1.4025 (0%) | 1.3797 (0%) | 0.0% |
| **mean** | 0.9% clipped, grad norm 0.9 | 2.5% clipped, grad norm 2.8 | 1.2% clipped, grad norm 1.6 | 5.9% clipped, grad norm 4.0 | 0.3% clipped, grad norm 0.6 | |

In-federation macro-F1 at round 10: **0.0477** [0.0342, 0.0615], chance 0.240. Per client: bd5 0.0000, dhan_shomadhan 0.0000, hasan_bf 0.0373, riceleafbd 0.1020, sethy 0.0993.
**DOES NOT TRAIN**; loss lower in the last round than in round 1 for every client.

## Decision

Decision rule:
1. Run 2 is about equal to run 1 (macro-F1 within 0.02) AND run 3 trains: use clip 20 for ALL methods, whatever the share of clipped steps. Report the clipped-step % per client in the paper. (The earlier condition "under 20% of steps clipped" was dropped on 2026-12-16, before these runs were seen.)
2. Run 3 blows up at 20: keep clip 5.0 for all methods and document that clipping is active on most steps (it is equal for all methods).
3. Run 1 is clearly better than both clipped fedavg runs and frozen BN only trains at 5.0: drop frozen BN, use clip 0 or 20 for the rest.
4. Run 3 trains and run 2 is more than 0.02 better than run 1 (clipping helps): use clip 20 for all methods.
5. Run 3 trains and run 1 is more than 0.02 better than run 2 (clipping hurts): use clip 0 for all methods and drop fedavg_frozenbn (report it as needing clipping to train with ImageNet BN statistics on MobileNetV2).
(Rules 4 and 5 were added on 2026-12-16, before these runs were seen.)

How it is measured:
- trains = finished, training loss of round 10 below round 1 for every client, and lower end of the 95% CI of the mean macro-F1 above chance (mean over clients of 1 / number of classes). Anything else counts as blowing up.
- clipped-step %: share over all rounds, for each client.
- clearly better = more than 0.02 higher. "Both clipped fedavg runs" = run 2 and the clip-5.0 probe run (0.6023, results/fl_probe).
- Rule 3 is checked before rule 2, because it is the more specific one. Under rule 3 the rest uses clip 0, since run 2 is then worse than run 1.
- An aborted run counts as macro-F1 0. Only a fedavg run that itself fails to train can leave a case that no rule covers; it is then reported, not decided.

Result:
- Run 2 minus run 1: -0.0102 (limit ±0.02).
- Steps clipped in run 2, per client: bd5 5%, dhan_shomadhan 12%, hasan_bf 4%, riceleafbd 5%, sethy 1%.
- Run 3 does not train at clip 20. For reference, clip 5.0 gave fedavg 0.6023 and frozen BN 0.6567.
- **RULE 2: keep clip 5.0 for all methods** and document that clipping is active on most steps. Set CLIP = 5.0.
