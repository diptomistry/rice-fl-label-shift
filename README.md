# Federated rice leaf disease recognition across public datasets

Code, splits and results for the paper *Local normalisation helps participants, not newcomers: federated rice leaf disease
recognition across heterogeneous public datasets* (`paper/main.tex`, supplement `paper/supplementary.tex`).

The study treats five public rice leaf disease datasets as federated learning (FL) clients:
- It removes exact copies and groups related photographs (near-duplicates, rotated or flipped copies, burst shots and
  same-leaf photographs) into 2,450 independent groups.
- It builds group-aware 70/15/15 splits.
- It compares FedAvg, FedBN, FedAvg with frozen BN, local training and a centralised model in two settings: inside the
  federation (each client's own test split) and leave one client out (LOCO: all images of a dataset that took no part
  in training).
- It also tests AdaBN and EM prior correction, and runs sensitivity checks with group-based client weights and
  EfficientNet-B0.

All reported results use the **v3 split** (`outputs/splits_v3/`). Older v2 results are kept for the record and labelled
"v2 split (partially leaky)". They never appear in the paper.

## Repository layout

| Path | Contents |
|---|---|
| `src/` | All scripts (data pipeline, FL simulator, reports, paper assets) |
| `kaggle/` | Notebook builders and the notebooks that ran on Kaggle GPUs; `KAGGLE_README.md` (top level) explains how to run them |
| `outputs/` | Manifests, duplicate and group reports, split files (`splits_v3/` is the one used), leakage checks, cross-dataset check |
| `results/` | One folder per Kaggle run, kept as downloaded; summaries and post-hoc analyses; `results/README.md` indexes every folder |
| `paper/` | LaTeX sources, bibliography, figures and the compiled PDFs |
| `STEP2_RUN_LOG.md` | Dated log of the data pipeline decisions |

Not in the repository (see `.gitignore`):
- the raw downloads, `extracted/`, `processed*/` and their zips
- model checkpoints (`*.pt`)
- the feature cache `outputs/cache/`
- the virtual environment

The checkpoints are needed only by `src/10_label_shift.py` and `src/12_posthoc_bn.py`. Every other table can be rebuilt
from the saved predictions in `results/`.

## 1. Download the data

Download each dataset from Mendeley Data by its DOI. Their licences are described in "Data and licences" below.

| Key | Dataset | DOI (version used) | Put the download in | Archive to extract |
|---|---|---|---|---|
| `bd5` | RiceLeafDisease-BD5 | [10.17632/sjkptpgv79.2](https://doi.org/10.17632/sjkptpgv79.2) | `bd5_sjkptpgv79/` | `RiceLeafDisease-BD5.rar` |
| `dhan_shomadhan` | Dhan-Shomadhan | [10.17632/znsxdctwtt.1](https://doi.org/10.17632/znsxdctwtt.1) | `Dhan-Shomadhan/` | none (already unpacked) |
| `hasan_bf` | Hasan B&F | [10.17632/hx6f852hw4.2](https://doi.org/10.17632/hx6f852hw4.2) | `hasan_bf_hx6f852hw4/` | `Original/Original Images.zip` only |
| `riceleafbd` | RiceLeafBD | [10.17632/kx9rx8p2mz.1](https://doi.org/10.17632/kx9rx8p2mz.1) | `riceleafbd_kx9rx8p2mz/` | `Original Images.zip` |
| `sethy` | Sethy | [10.17632/fwcj7stb8r.2](https://doi.org/10.17632/fwcj7stb8r.2) | `sethy_fwcj7stb8r/` | `Rice Leaf Disease Images.7z` |

Extract each archive into its own folder under `extracted/` and leave the raw folders unchanged:

```bash
bsdtar -xf "bd5_sjkptpgv79/RiceLeafDisease-BD5.rar"              -C extracted/bd5_sjkptpgv79/
bsdtar -xf "hasan_bf_hx6f852hw4/Original/Original Images.zip"    -C extracted/hasan_bf_hx6f852hw4/
bsdtar -xf "riceleafbd_kx9rx8p2mz/Original Images.zip"           -C extracted/riceleafbd_kx9rx8p2mz/
bsdtar -xf "sethy_fwcj7stb8r/Rice Leaf Disease Images.7z"        -C extracted/sethy_fwcj7stb8r/
```

The image roots that the scripts expect are listed in `src/config.py`. `src/01_inventory.py` checks the file counts.

## 2. Environment

The local analyses used Python 3.12 with these packages:

```
torch==2.15.0 torchvision==0.29.2 timm==1.0.32 open_clip_torch==4.3.0 ImageHash==5.0.3
opencv-python-headless==5.1.0.95 numpy==2.5.5 pandas==3.1.2 scikit-learn==1.10.0 scipy==1.18.1
pillow==13.0.0 matplotlib==3.11.2 networkx==3.7
```

```bash
python3.12 -m venv .venv
.venv/bin/pip install torch==2.15.0 torchvision==0.29.2 timm==1.0.32 open_clip_torch==4.3.0 ImageHash==5.0.3 \
    opencv-python-headless==5.1.0.95 numpy==2.5.5 pandas==3.1.2 scikit-learn==1.10.0 scipy==1.18.1 \
    pillow==13.0.0 matplotlib==3.11.2 networkx==3.7
```

All training ran on Kaggle (GPU T4) with the packages of the Kaggle image. The Kaggle timm version was not recorded.
The pretrained weights were `timm/mobilenetv2_100.ra_in1k` and `timm/efficientnet_b0.ra_in1k`. Run every command below
from this folder (`rice_fl/`).

## 3. Reproduce the results, in order

### 3.1 Data pipeline (local, CPU or MPS)

| Step | Command | Writes |
|---|---|---|
| 1 | `.venv/bin/python src/01_inventory.py` | `outputs/data_manifest.csv`, `outputs/corrupt_files.csv`, sample grids |
| 2 | `.venv/bin/python src/02_duplicates.py` | exact and near-duplicate edges, `outputs/manifest_dedup.csv`, `outputs/dedup_stats.json`, feature cache |
| 3 | `.venv/bin/python src/03_labels.py` | `outputs/label_map.json`, `outputs/class_matrix.md`, `outputs/manifest_final.csv` |
| 4 | `.venv/bin/python src/02b_orient_features.py` | pHash and CLIP features in 8 orientations (`outputs/cache/`) |
| 5 | `.venv/bin/python src/03b_groups.py 10` and `src/03b_groups.py 30` | `outputs/groups_10s.csv`, `outputs/groups_30s.csv` and reports |
| 6 | `.venv/bin/python src/04_splits.py` | v2 splits `outputs/splits/` (superseded by step 12) |
| 7 | `.venv/bin/python src/05_process.py` | `processed/` (short side 256 px) and `processed.zip` |
| 8 | `.venv/bin/python src/06_priors.py` | `outputs/priors.md` |
| 9 | `.venv/bin/python src/07_finalize.py` | label decisions, `processed_noBD5/`, zips |
| 10 | `.venv/bin/python src/08_verify_splits.py` | `outputs/leakage_check.json` (v2 checks) |
| 11 | `.venv/bin/python src/03c_local_features.py` | same-leaf SIFT and RANSAC matches `outputs/v3/local_matches.csv` (stage 1 uses the GPU or MPS if present) |
| 12 | `.venv/bin/python src/04b_splits_v3.py` | v3 groups and **v3 splits** `outputs/splits_v3/` (Table 1 groups, Section 3.2) |
| 13 | `.venv/bin/python src/07b_finalize_v3.py` | `processed_v3/`, `processed_v3.zip` (the Kaggle input) |
| 14 | `.venv/bin/python src/06_priors.py --splits splits_v3 --out v3/priors_v3.md` | v3 class priors |
| 15 | `.venv/bin/python src/08b_verify_v3.py` | `outputs/v3/leakage_check_v3.json` (Section 3.2) |
| 16 | `.venv/bin/python src/09_strict_exclude.py` | `outputs/v3/strict_exclude.csv` and its Kaggle copy (strict column of Table 2) |
| 17 | `.venv/bin/python src/11_cross_dataset.py global`, then `sift`, then `sheet` | cross-dataset checks `outputs/v3/cross_dataset/` (Section 3.2) |

Step 17 compares 42 million image pairs and takes many hours on a laptop.

### 3.2 Training (Kaggle GPU)

Upload `processed_v3.zip` as a private Kaggle dataset, then run the notebooks as `KAGGLE_README.md` describes. After any
change to `src/fl_sim.py`, `src/label_shift.py` or `src/train_baseline.py`, rebuild a notebook with
`python3 kaggle/build_notebook_fl.py <plan>`. Unpack each output into the `results/` folder named below.

| Notebook | Runs | Output folder | Used for |
|---|---|---|---|
| `run_baseline_v3.ipynb`, CONFIG `main+cv5` and `pooled` | single-dataset, pooled and leave-one-dataset-out baseline; 5-fold CV | `baseline_v3_split/`, `cv5_v3_split/`, `pooled_v3_split/` | Table 2, Supplementary Table S4 |
| `run_fl.ipynb` (`PLAN` clipcheck, probe, infed) | decision runs and in-federation seed 0 | `fl_clipcheck/`, `fl_probe/`, `fl_v3_infed/` | Section 4.4, Table 3, Appendix A |
| `run_fl_loco.ipynb` | LOCO seed 0 | `fl_v3_loco/` | Table 4 |
| `run_central.ipynb`, `run_central_seeds.ipynb` | centralised reference, seeds 0 to 2 | `fl_out_central/`, `fl_v3_central_seeds/` | Tables 3 and 4 |
| `run_fl_seeds_infed.ipynb` | in federation, seeds 1 and 2 | `fl_out_rice-seeds-infed/` | Table 3 |
| `run_fl_seeds_loco_s1.ipynb`, `run_fl_seeds_loco_s2.ipynb` | LOCO, seeds 1 and 2 | `fl_out_loco_s1/`, `fl_out_seeds_loco_s2/` | Table 4 |
| `run_fl_groupweight.ipynb` | group-based client weights | `fl_out_fl_groupweight/` | Table 6 |
| `run_fl_effnet_a.ipynb`, `run_fl_effnet_b.ipynb` | EfficientNet-B0 | `results_fl_effnet_a/`, `results_fl_effnet_b/` | Table 6 |
| `run_fl_groupweight_seeds_s1.ipynb`, `_s2.ipynb` | group weights, LOCO seeds 1 and 2 | `fl_v3_groupweight_seeds/s1/`, `s2/` | Table 6 |

`kaggle/phase3_estimates.md` gives the GPU hours.

### 3.3 Analyses, tables and figures (local)

| Step | Command | Writes | Paper |
|---|---|---|---|
| 1 | `.venv/bin/python src/10_label_shift.py` (needs the baseline checkpoints) | `results/label_shift_v3/` | label-shift numbers of the baseline |
| 2 | `.venv/bin/python src/fl_seed_report.py` | `results/fl_v3_seed_summary/`: seed means, paired differences and bootstrap CIs | Table B.1; input to step 3 |
| 3 | `.venv/bin/python src/paper_assets.py` | `results/paper/` | Tables 1 to 4 and A.1, Figs. 2 and 3 |
| 4 | `.venv/bin/python src/paper_extra_numbers.py` | `results/paper/extra_*.csv` | clipping shares, BD5 seed spread, run counts |
| 5 | `.venv/bin/python src/13_posthoc_metrics.py` | `results/posthoc_v3/` | Tables C.1, C.2, S1 to S3; steps and communication (Section 4.3) |
| 6 | `.venv/bin/python src/12_posthoc_bn.py --device mps` (or `cpu`; needs the FL checkpoints) | `results/posthoc_v3/bn_*` | Table 5 |
| 7 | see below | `results/phase3_v3/` | Table 6 |
| 8 | `cd paper && pdflatex main && bibtex main && pdflatex main && pdflatex main && pdflatex supplementary && pdflatex supplementary` | `paper/main.pdf`, `paper/supplementary.pdf` | |

Step 7 runs the seed report once per sensitivity configuration, because each report needs one backbone and one weighting:

```bash
.venv/bin/python src/fl_seed_report.py --runs results/fl_out_fl_groupweight results/fl_v3_groupweight_seeds/s1 results/fl_v3_groupweight_seeds/s2 --out results/phase3_v3/groupweight
.venv/bin/python src/fl_seed_report.py --runs results/results_fl_effnet_a results/results_fl_effnet_b --out results/phase3_v3/effnet
```

Fig. 1 (the pipeline) is drawn in TikZ inside `paper/main.tex`. The source file of every number in the paper is named
in a `% src:` comment next to it.

## Data and licences

The code in this repository is released under the MIT licence (`LICENSE`). The licence does not cover the datasets.

The five datasets are third-party works. Their Mendeley Data records list the Creative Commons Attribution 4.0
International licence (CC BY 4.0). They are not included here; download them from the records below.

| Dataset | Authors | DOI |
|---|---|---|
| RiceLeafDisease-BD5 (version 2) | Md Nafijul Islam, Md Nayeem Hasan Habib, Sojib Hasan, Mayen Uddin Mojumdar | [10.17632/sjkptpgv79.2](https://doi.org/10.17632/sjkptpgv79.2) |
| Dhan-Shomadhan (version 1) | M. F. Hossain, S. Abujar, S. R. H. Noori, S. A. Hossain | [10.17632/znsxdctwtt.1](https://doi.org/10.17632/znsxdctwtt.1) |
| Rice Leaf Bacterial and Fungal Disease Dataset, "Hasan B&F" (version 2) | Mehedi Hasan, Sonia Khatun, Md. Abu Raihan, Abdul Hasib Uddin | [10.17632/hx6f852hw4.2](https://doi.org/10.17632/hx6f852hw4.2) |
| RiceLeafBD (version 1) | Sadia Afrin Rimi, Md Jalal Uddin Chowdhury | [10.17632/kx9rx8p2mz.1](https://doi.org/10.17632/kx9rx8p2mz.1) |
| Rice Leaf Disease Image Samples, "Sethy" (version 2) | P. K. Sethy | [10.17632/fwcj7stb8r.2](https://doi.org/10.17632/fwcj7stb8r.2) |

The sample grids and contact sheets in `outputs/` (`outputs/dup_examples.png`, `outputs/samples/` and the `.jpg` and
`.png` files in `outputs/v3/`) contain resized images from these datasets. They are shared under the same CC BY 4.0
terms. If you reuse them, credit the dataset authors and DOIs above and note that the images were resized and arranged
into grids. We state each licence as the records list it. We cannot confirm the rights of every underlying image; see
`outputs/dataset_caveats.md` for images that appear to come from the web.

## Notes

- Every Kaggle output lives in `results/<run_name>/` as downloaded, and `results/README.md` has a row for it.
- The v3 split is frozen; groups merge same-leaf matches with 30 or more SIFT inliers. Matches with 20 to 29 inliers are
  handled by the strict test instead (`src/09_strict_exclude.py`).
