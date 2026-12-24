# Table 2. Centralised baseline (MobileNetV2, AdamW, early stopping on validation): within a dataset vs leave one dataset out (v3 split)

| Test dataset | In-dataset macro-F1 [95% CI] | Test groups | Strict test (sift20) [95% CI] | Strict test groups (images removed) | LODO macro-F1 [95% CI] | LODO test groups | Gap (in-dataset − LODO) |
|---|---|---|---|---|---|---|---|
| BD5 | 0.950 [0.913–0.968] | 47 | 0.947 [0.902–0.965] | 41 (21) | 0.315 [0.260–0.349] | 329 | 0.636 |
| Dhan-Shomadhan | 0.657 [0.564–0.746] | 115 | 0.657 [0.564–0.746] | 115 (0) | 0.364 [0.334–0.393] | 749 | 0.293 |
| Hasan B&F | 0.566 [0.369–0.637] | 32 | 0.566 [0.369–0.637] | 32 (0) | 0.161 [0.117–0.195] | 198 | 0.405 |
| RiceLeafBD | 0.887 [0.842–0.926] | 147 | 0.887 [0.840–0.925] | 146 (3) | 0.374 [0.330–0.419] | 919 | 0.513 |
| Sethy | 0.925 [0.847–0.976] | 38 | 0.923 [0.840–0.976] | 38 (23) | 0.471 [0.430–0.507] | 255 | 0.454 |
| Mean | 0.797 |  | 0.796 |  | 0.337 |  | 0.460 |

- In-dataset: trained on the dataset's training split, tested on its test split. LODO: trained on the other four datasets, tested on all images of the held-out dataset.
- Strict test (sift20): the same in-dataset predictions, scored without test images that have a same-class match of ≥ 20 SIFT inliers in training or validation.
- 95% CI: 1,000 bootstrap resamples of test groups. One training seed.
- This recipe differs from the federated runs (Tables 3 and 4: SGD, 100 epochs, cosine, no early stopping); compare federated methods with the centralised row in those tables, not with this table.
