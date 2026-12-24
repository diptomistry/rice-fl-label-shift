# Fig. 1 (specification): leakage-control pipeline

A left-to-right flow of boxes. Counts in each box come from the files named under it; regenerate them with src/paper_assets.py.

1. **Five public datasets** — 13,449 files (RiceLeafDisease-BD5 3,150, Dhan-Shomadhan 1,106, Hasan B&F 1,701, RiceLeafBD 1,560, Sethy 5,932). Source: outputs/data_manifest.csv.
2. **Exact deduplication within each dataset** (sha256) — 1,299 copies removed (BD5 3, Dhan-Shomadhan 0, Hasan B&F 49, RiceLeafBD 109, Sethy 1,138); 12,150 images left. No image is shared between datasets. Source: outputs/dedup_stats.json.
3. **Label harmonisation** — map to 6 classes (Healthy, BLB, Brown Spot, Blast, Tungro, Sheath Blight); drop source classes outside them; drop duplicate groups with conflicting labels — 10,899 images. Source: outputs/label_map.json, outputs/manifest_final.csv.
4. **Grouping (union of links within a dataset)** — side branch with four link types:
   a. near-duplicates: pHash ≤ 6 AND CLIP cosine ≥ 0.95, in any of 8 rotations/flips;
   b. burst shots: same class, same camera, ≤ 10 s apart (EXIF or file-name time);
   c. Sethy series rules (same number in different series; neighbouring numbers with CLIP ≥ 0.95);
   d. same leaf or spot: SIFT local features, also mirrored, ≥ 30 RANSAC inliers (same class).
   Result: 2,450 independent groups (BD5 329, Dhan-Shomadhan 749, Hasan B&F 198, RiceLeafBD 919, Sethy 255). Source: outputs/v3/group_report_v3.json.
5. **Group-aware split** — 70/15/15, stratified by class, seed 0: 7,574 / 1,669 / 1,656 images. No group crosses splits. Source: outputs/splits_v3/.
6. **Verification** — SIFT pairs ≥ 30 inliers across splits: 0 (all datasets, test–train, val–train, test–val). Source: outputs/v3/leakage_check_v3.json.
7. **Strict-test sensitivity (scoring only, no retraining)** — 47 test images flagged sift20 (same-class match ≥ 20 inliers in train/val) and 342 flagged time30 (same-class photo ≤ 30 s apart); scored with and without them (Table 2). Source: outputs/v3/strict_exclude.csv.
8. **Evaluation** (two outputs from box 5): within a dataset (test split) and leave one dataset out (all images of the held-out dataset); 95% CIs by bootstrap over test groups.

Mermaid draft:

```mermaid
flowchart LR
  A["5 datasets\n13,449 files"] --> B["Exact dedup\n−1,299"] --> C["6-class mapping,\nconflicts removed\n10,899 images"] --> D["Groups\n2,450"] --> E["Group-aware split\n70/15/15"] --> F["Leakage check\n0 SIFT≥30 pairs across splits"] --> G["In-dataset and LODO\nevaluation, group CIs"]
  L1["pHash+CLIP, 8 orientations"] --> D
  L2["Burst ≤ 10 s"] --> D
  L3["SIFT ≥ 30 inliers"] --> D
  F --> H["Strict test:\nsift20 / time30 flags"]
```
