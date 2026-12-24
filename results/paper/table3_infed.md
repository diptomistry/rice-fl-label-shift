# Table 3. In federation: macro-F1 on each client's own test split, mean ± sd over training seeds (v3 split)

| Labels | Method | Seeds | BD5 | Dhan-Shomadhan | Hasan B&F | RiceLeafBD | Sethy | Mean |
|---|---|---|---|---|---|---|---|---|
| standard | Centralised | 3 | 0.995 ± 0.002 | 0.819 ± 0.015 | 0.766 ± 0.016 | 0.952 ± 0.006 | 0.970 ± 0.020 | 0.900 ± 0.001 |
| standard | Local only | 3 | 0.981 ± 0.004 | 0.805 ± 0.009 | 0.721 ± 0.052 | 0.951 ± 0.020 | 0.962 ± 0.024 | 0.884 ± 0.010 |
| standard | FedBN | 3 | 0.975 ± 0.016 | 0.718 ± 0.039 | 0.727 ± 0.038 | 0.892 ± 0.008 | 0.917 ± 0.010 | 0.846 ± 0.003 |
| standard | FedAvg, frozen BN | 3 | 0.976 ± 0.001 | 0.638 ± 0.027 | 0.691 ± 0.028 | 0.868 ± 0.009 | 0.796 ± 0.031 | 0.794 ± 0.015 |
| standard | SCAFFOLD (1 seed) | 1 | 0.670† | 0.599† | 0.538† | 0.841† | 0.785† | 0.686† |
| standard | FedProx (μ = 0.01) (1 seed) | 1 | 0.669† | 0.403† | 0.621† | 0.787† | 0.848† | 0.666† |
| standard | FedAvg | 3 | 0.735 ± 0.060 | 0.421 ± 0.019 | 0.539 ± 0.057 | 0.808 ± 0.029 | 0.835 ± 0.048 | 0.668 ± 0.029 |
| standard | FedAvg + GN (1 seed) | 1 | 0.955† | 0.324† | 0.447† | 0.637† | 0.736† | 0.620† |
| oracle | Centralised | 3 | 0.995 ± 0.002 | 0.823 ± 0.020 | 0.767 ± 0.017 | 0.953 ± 0.004 | 0.972 ± 0.019 | 0.902 ± 0.003 |
| oracle | Local only | 3 | 0.981 ± 0.004 | 0.805 ± 0.009 | 0.721 ± 0.052 | 0.951 ± 0.020 | 0.962 ± 0.024 | 0.884 ± 0.010 |
| oracle | FedBN | 3 | 0.976 ± 0.014 | 0.750 ± 0.026 | 0.745 ± 0.020 | 0.940 ± 0.002 | 0.977 ± 0.005 | 0.878 ± 0.001 |
| oracle | FedAvg, frozen BN | 3 | 0.978 ± 0.002 | 0.646 ± 0.029 | 0.709 ± 0.026 | 0.934 ± 0.014 | 0.952 ± 0.012 | 0.844 ± 0.015 |
| oracle | SCAFFOLD (1 seed) | 1 | 0.679† | 0.605† | 0.633† | 0.895† | 0.925† | 0.748† |
| oracle | FedProx (μ = 0.01) (1 seed) | 1 | 0.668† | 0.428† | 0.634† | 0.864† | 0.953† | 0.710† |
| oracle | FedAvg | 3 | 0.736 ± 0.071 | 0.460 ± 0.035 | 0.607 ± 0.047 | 0.861 ± 0.025 | 0.945 ± 0.009 | 0.722 ± 0.026 |
| oracle | FedAvg + GN (1 seed) | 1 | 0.961† | 0.397† | 0.557† | 0.828† | 0.862† | 0.721† |

- standard: the model may predict any class in its training data (union of the clients' classes; own classes for Local only). oracle: predictions restricted to the client's own classes.
- Mean: mean over the five clients, computed per seed. ± is the standard deviation over training seeds (n − 1). † one seed: no ± available.
- Recipe for every row: MobileNetV2 (ImageNet), SGD lr 0.01, momentum 0.9, cosine over 100 rounds (Centralised: 100 epochs), 1 local epoch, batch 32, gradient clipping at norm 5.0, last round reported.
- Centralised: one model on all clients' pooled training images; its loss masks only classes absent from the pool.
