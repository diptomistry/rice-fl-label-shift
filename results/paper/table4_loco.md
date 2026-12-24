# Table 4. Leave one client out: macro-F1 on all images of the held-out dataset, mean ± sd over training seeds (v3 split)

| Method | Seeds | BD5 | Dhan-Shomadhan | Hasan B&F | RiceLeafBD | Sethy | Mean | Δ oracle | Δ AdaBN | Δ EM |
|---|---|---|---|---|---|---|---|---|---|---|
| Centralised | 3 | 0.317 ± 0.131 | 0.311 ± 0.011 | 0.207 ± 0.029 | 0.434 ± 0.015 | 0.480 ± 0.035 | 0.350 ± 0.023 | +0.032 ± 0.005 | -0.058 ± 0.006 | -0.014 ± 0.006 |
| FedAvg | 3 | 0.375 ± 0.032 | 0.331 ± 0.051 | 0.315 ± 0.023 | 0.453 ± 0.037 | 0.421 ± 0.025 | 0.379 ± 0.006 | +0.034 ± 0.001 | -0.035 ± 0.003 | -0.047 ± 0.012 |
| FedBN | 3 | 0.383 ± 0.107 | 0.329 ± 0.091 | 0.323 ± 0.074 | 0.427 ± 0.069 | 0.437 ± 0.025 | 0.380 ± 0.007 | +0.029 ± 0.008 | -0.041 ± 0.005 | -0.057 ± 0.017 |
| FedAvg, frozen BN | 3 | 0.348 ± 0.046 | 0.277 ± 0.041 | 0.364 ± 0.012 | 0.639 ± 0.021 | 0.481 ± 0.007 | 0.422 ± 0.008 | +0.046 ± 0.007 | -0.148 ± 0.025 | -0.049 ± 0.011 |

- Trained on the other four datasets (Centralised: pooled; others: federated with four clients), tested on every image of the held-out dataset. Standard labels; BN at test time as trained: server statistics (FedAvg, Centralised), the clients' weighted average (FedBN), ImageNet statistics (frozen BN).
- Δ columns: change of the mean over held-out datasets, computed per seed (same model), mean ± sd over seeds. Δ oracle: predictions restricted to the held-out dataset's classes. Δ AdaBN: BN statistics re-estimated on the unlabelled held-out images. Δ EM: EM prior correction on the unlabelled held-out images. AdaBN and EM use all test images without labels.
- Chance level of macro-F1: 0.25 (0.20 for Hasan B&F).
- Same recipe as Table 3.
