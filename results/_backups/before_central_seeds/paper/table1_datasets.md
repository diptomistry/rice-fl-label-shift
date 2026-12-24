# Table 1. Datasets

| Dataset | DOI | Files in archive | Exact copies removed | Images used | Independent groups | Classes used (images) | Source classes dropped | Capture | Licence |
|---|---|---|---|---|---|---|---|---|---|
| RiceLeafDisease-BD5 | 10.17632/sjkptpgv79.2 | 3,150 | 3 | 2,664 | 329 | Blast 720; Healthy 827; SheathBlight 623; Tungro 494 | Narrow_Brown_Spot | Detached leaves on a plain white or bluish-white background (the description says field conditions) | CC BY 4.0 (licence file in the archive) |
| Dhan-Shomadhan | 10.17632/znsxdctwtt.1 | 1,106 | 0 | 884 | 749 | Blast 268; BrownSpot 139; SheathBlight 283; Tungro 194 | Leaf Scaled | Field (whole plants) and detached leaves on white paper | CC BY 4.0 per the Mendeley Data API; no licence file in the archive, confirm on the dataset page |
| Hasan B&F | 10.17632/hx6f852hw4.2 | 1,701 | 49 | 1,130 | 198 | BLB 179; Blast 270; BrownSpot 260; Healthy 154; SheathBlight 267 | Leaf scald, Narrow Brown Leaf Spot, Rice Hispa | Mostly field; a minority on plain backgrounds | CC BY 4.0 per the Mendeley Data API; no licence file in the archive, confirm on the dataset page |
| RiceLeafBD | 10.17632/kx9rx8p2mz.1 | 1,560 | 109 | 1,427 | 919 | BLB 334; BrownSpot 347; Healthy 252; Tungro 494 | – | Field, natural background; BLB and Brown Spot files are Facebook downloads, Healthy files phone photos | CC BY 4.0 per the Mendeley Data API; no licence file in the archive, confirm on the dataset page |
| Sethy | 10.17632/fwcj7stb8r.2 | 5,932 | 1,138 | 4,794 | 255 | BLB 1326; Blast 960; BrownSpot 1200; Tungro 1308 | – | Mixed field close-ups, leaves on fabric, hand-held; contains augmented copies and at least two web images | CC BY 4.0 per the Mendeley Data API; no licence file in the archive, confirm on the dataset page |
| Total |  | 13,449 | 1,299 | 10,899 | 2,450 | 6 target classes |  |  |  |

- Images used: after exact deduplication within a dataset, mapping to the 6 target classes and removal of label-conflict groups (outputs/splits_v3/).
- Independent groups: v3 groups (copies, rotated and flipped copies, burst shots and SIFT same-leaf matches, ≥ 30 inliers). Splits and confidence intervals use groups.
- BD5: cite version 2 (10.17632/sjkptpgv79.2). Its archive holds 3,150 images; the published description states 2,545 (dataset_caveats.md, section 7).
- Hasan B&F: only the 'Original Images' archive was used; the augmented archive was not extracted.
- Licences other than BD5 have not been checked against files on disk; confirm on each Mendeley page before submission.
