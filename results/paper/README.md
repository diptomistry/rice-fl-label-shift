# Paper assets

Made by `src/paper_assets.py` from `outputs/` and `results/` (v3 split only). Rerun it after new runs arrive; do not edit these files by hand.

Federated and centralised folders used:
- `results/fl_v3_infed/results/fl_out`
- `results/fl_v3_loco/results (1)/fl_out`
- `results/fl_out_central`
- `results/fl_v3_central_seeds/fl_out`
- `results/fl_out_rice-seeds-infed`
- `results/fl_out_loco_s1`
- `results/fl_out_seeds_loco_s2`
- `results/fl_v3_mixstyle/fl_out`

Methods with fewer than 3 seeds (marked † or "(n seeds)"):
- SCAFFOLD (infed): 1 seed(s)
- FedProx (μ = 0.01) (infed): 1 seed(s)
- FedAvg + GN (infed): 1 seed(s)

| File | Content |
|---|---|
| table1_datasets.md / .csv | Datasets |
| table2_baseline.md / .csv | Baseline in-dataset vs LODO, strict test |
| table3_infed.md / .csv (+ _long.csv) | In federation, mean ± sd over seeds |
| table4_loco.md / .csv (+ _long.csv) | LOCO, mean ± sd, oracle / AdaBN / EM changes |
| fig1_pipeline_spec.md | Leakage-control pipeline (text spec + Mermaid draft) |
| fig2_infed_vs_loco.png / .pdf / .csv | In federation vs LOCO per method |
| fig3_loco_differences.png / .pdf / .csv | Per-dataset LOCO differences across seeds |
