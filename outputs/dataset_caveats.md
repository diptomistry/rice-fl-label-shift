# Dataset caveats

**Sections 2 and 3 describe the v2 split, which is partially leaky. Section 10 describes the v3 split.**

Source material for the paper's data and limitations sections. Every number was computed from the files on disk or the Mendeley Data public API on 2026-12-15. "Final" means after exact deduplication, label mapping and removal of label-conflict groups (10,899 images).

## 1. Acquisition

| Dataset | Background | Basis |
|---|---|---|
| RiceLeafBD | Field, natural background | 16-image random sample |
| Dhan-Shomadhan | Both: 337 field images, 769 detached leaves on white paper | Dataset's own top-level folders, all images |
| RiceLeafDisease-BD5 | Detached leaves on a plain white or bluish-white background | Border-colour check on all 3,150 images, plus visual check of the outliers (below) |
| Hasan B&F | Mostly field; a minority on plain backgrounds | 16-image random sample (1 of 16 plain) |
| Sethy | Mixed: field close-ups, leaves on fabric, hand-held, dark background | 16-image random sample |

BD5 check: for each image we measured the share of border pixels that are light and nearly grey. It is at least 0.5 in 3,057 of 3,150 images. The other 93 are all Sheath Blight; the 41 we viewed are also detached leaves on a plain background, with a blue cast. For reference, 766 of 769 Dhan-Shomadhan white images and 0 of 337 field images pass the same threshold.

## 2. Effective sample sizes

Images that show the same scene (copies, rotated or flipped copies, burst shots) form one group, and no group crosses splits. **The effective test size is the number of independent test groups, not images.** Confidence intervals resample groups.

| Dataset | Images train / val / test | Groups train / val / test | **Effective test size** | Fewest test groups in a class |
|---|---|---|---|---|
| RiceLeafBD | 1,006 / 211 / 210 | 758 / 173 / 172 | **172** | 18 (Healthy) |
| Dhan-Shomadhan | 620 / 132 / 132 | 525 / 113 / 114 | **114** | 19 (Brown Spot) |
| BD5 | 1,833 / 430 / 401 | 291 / 62 / 63 | **63** | 3 (Blast) |
| Hasan B&F | 817 / 157 / 156 | 154 / 29 / 32 | **32** | 3 (Brown Spot) |
| Sethy | 3,251 / 801 / 742 | 205 / 44 / 43 | **43** | 7 (Tungro) |

With only 3 test groups, per-class results for BD5 Blast and Hasan Brown Spot rest on very little independent evidence, and a bootstrap interval cannot be trusted for them.

## 3. Train/test leakage: found and fixed

**The problem.** The first splits grouped images by pHash distance ≤ 6 and CLIP cosine ≥ 0.95 in upright orientation. This missed two kinds of related image:
- **Burst shots:** photographs of the same leaf seconds apart (all camera-sourced datasets, mainly BD5 and Hasan).
- **Rotated and flipped copies:** Sethy's numbered series (`BLAST1_157` … `BLAST9_157`) are transformed copies of the same photographs.

**The fix.** Within a dataset, images now share a group if any of these holds:
1. They were in the same original duplicate group.
2. pHash distance ≤ 6 and CLIP cosine ≥ 0.95 in any of 8 rotations and flips.
3. Same original class, same camera model (or model missing), taken ≤ 10 s apart. Hasan ignores the camera model, because two phones photographed the same leaves at once. Time comes from EXIF, or from the file name for BD5.
4. Sethy only: same class and same number in different series. `TUNGRO5` and `brownspot_orig/rotated` are excluded, because their numbering is independent.
5. Sethy only: same class and series, file numbers ≤ 2 apart, and CLIP cosine ≥ 0.95. Sethy's EXIF times are file-edit times and were not used.

The data were then split again with the same protocol (70/15/15, stratified by class, group-aware, seed 0).

| Dataset | Groups before → after | Largest group | Test images with a same-class training photo ≤ 10 s apart, before → after | Test images with a matching training image (rule 2), before → after |
|---|---|---|---|---|
| RiceLeafBD | 1,409 → 1,103 | 35 | 44/70 (63%) → 0/66 (0%) | 0/213 → 0/210 |
| Dhan-Shomadhan | 880 → 752 | 5 | 25/132 (19%) → 0/132 (0%) | 0/132 → 0/132 |
| BD5 | 1,951 → 416 | 112 | 350/399 (88%) → 0/401 (0%) | 3/399 → 0/401 |
| Hasan B&F | 952 → 215 | 33 | 145/168 (86%) → 0/156 (0%) | 1/168 → 0/156 |
| Sethy | 2,120 → 292 | 166 | no usable times | **715/717 (99.7%) → 0/742 (0%)** |

RiceLeafBD times exist only for its camera files. Four Sethy Tungro groups exceed 50 images (166, 100, 77, 61). Each holds a few similar photographs with many copies, and they were kept whole.

### Residual session similarity

Test images with a same-class training photo within 30 s, after the fix:

| Dataset | ≤ 30 s |
|---|---|
| RiceLeafBD, camera files | 44/66 (67%) |
| Dhan-Shomadhan | 75/132 (57%) |
| BD5 | 188/401 (47%) |
| Hasan B&F | 50/156 (32%) |
| Sethy | not measurable |

We used 10 s because a 30 s window collapses classes: linked shots chain together until 471 of 720 BD5 Blast images (65%) form one group and only 3 Blast groups remain, so the class cannot be split. Training and test images therefore still share sessions, with similar light, background and possibly the same plants. In-dataset scores measure performance within a collection session, not on new fields.

### Residual same-leaf pairs

The checks above cannot see a leaf that was zoomed, sheared or re-photographed without a usable time. We compared each test group with its closest same-class training image by eye (all 43 Sethy groups, all 32 Hasan groups, the 60 closest groups elsewhere). Same-leaf pairs remain:
- **Sethy:** 5 of 43 test groups, 84 of 742 test images (11%).
- **RiceLeafBD:** at least 12 of 142 Facebook-style test images. These files have no capture time.
- **BD5:** at least 1 of 63 test groups (7 images). Different arrangements of the same leaves are hard to rule out.
- **Hasan and Dhan-Shomadhan:** no certain case, but several pairs look like the same plant or location.

In-dataset and pooled scores may still be slightly inflated. Leave-one-dataset-out test scores are not affected, because the test dataset is never used in training.

Sources: `src/03b_groups.py`, `src/08_verify_splits.py`, `group_report_10s.json`, `leakage_check.json`, `samples/closest_pairs_*.jpg`. The first splits are kept in `splits_v1_leaky/` for audit only.

## 4. RiceLeafBD: class is confounded with image source

File names show two sources. Counts over all 1,560 raw files:

| Class | Facebook-style | Camera-style | Other | Total |
|---|---|---|---|---|
| Bacterial Leaf Blight | 422 | 0 | 0 | 422 |
| Brown Spot | 356 | 0 | 0 | 356 |
| Healthy Leaf | 0 | 252 | 0 | 252 |
| Tungro Virus | 283 | 240 | 7 | 530 |
| **Total** | **1,061** | **492** | **7** | **1,560** |

After cleaning: BLB 334 Facebook; Brown Spot 347 Facebook; Healthy 252 camera; Tungro 247 Facebook, 240 camera, 7 other.

Patterns, applied to the file name:
- Facebook: `^\d+_\d+_\d+_n\s*(\(\d+\))*\.(jpg|png)$`
- Camera: `^(IMG\d{14}(_\d+)?|\d{8}_\d{6})\.jpg$`
- The 7 "other" files have UUID names.

EXIF data agrees and shows a second confound. All 252 Healthy images come from one phone model (realme C21), and all 240 camera-style Tungro images come from another (Samsung SM-A125F). No Facebook-style or "other" file has camera metadata.

**Effect:** a model can separate Healthy from BLB and Brown Spot using compression or camera traits instead of symptoms, so in-dataset scores may be inflated by source shortcuts. We therefore report test macro-F1 separately for each source:
- Facebook subset: 142 test images (Brown Spot 53, BLB 49, Tungro 40). This is the cleaner check, because all three classes share a source type.
- Camera subset: 66 test images (Healthy 36, Tungro 30). Here phone model still predicts class perfectly, so a high score does not rule out a shortcut.

## 5. RiceLeafBD: identical files under two classes

22 byte-identical files appear in two class folders: 18 as BLB and Tungro, 3 as BLB and Brown Spot, 1 as Brown Spot and Tungro. This is direct evidence of label noise. All copies were removed, along with one near-identical BLB/Tungro pair (group g01204).

| # | File (a copy may have " (1)" added to its name) | Classes | sha256 (first 12) |
|---|---|---|---|
| 1 | `310776944_2271192576395292_6697039548256478756_n.jpg` | Bacterial Leaf Blight / Brown Spot | `1c3819c45369` |
| 2 | `310828818_502045418606703_6319544330287836103_n.jpg` | Bacterial Leaf Blight / Brown Spot | `1a9b29538689` |
| 3 | `311453915_3375316629450850_968877061441042640_n.jpg` | Bacterial Leaf Blight / Brown Spot | `33d61c04dd83` |
| 4 | `309930035_609965000916713_6053113369076935018_n.jpg` | Bacterial Leaf Blight / Tungro Virus | `b6fb2791a45d` |
| 5 | `310006532_887017432263227_516046070358667000_n.jpg` | Bacterial Leaf Blight / Tungro Virus | `377b836324b9` |
| 6 | `310061159_1771194393257497_6100627014383132732_n.jpg` | Bacterial Leaf Blight / Tungro Virus | `1e6021297850` |
| 7 | `310090711_874207533939594_3235125099262747986_n.jpg` | Bacterial Leaf Blight / Tungro Virus | `f677eb30cccb` |
| 8 | `310155672_615122330405118_141836114081908699_n.jpg` | Bacterial Leaf Blight / Tungro Virus | `e4b3e19e5a28` |
| 9 | `310235593_1080264705967044_7076671397801331634_n.jpg` | Brown Spot / Tungro Virus | `d049ea913eec` |
| 10 | `310346992_1108086863410406_8151012851109379531_n.jpg` | Bacterial Leaf Blight / Tungro Virus | `75eca7f695cd` |
| 11 | `310793904_3186523691659403_5383376354122925282_n.jpg` | Bacterial Leaf Blight / Tungro Virus | `160bd72fa51b` |
| 12 | `310957993_531393051801796_7180472141142317761_n.jpg` | Bacterial Leaf Blight / Tungro Virus | `774daa819c88` |
| 13 | `311311853_5451057041609361_5671669149495919327_n.jpg` | Bacterial Leaf Blight / Tungro Virus | `2c1f480bb674` |
| 14 | `311877206_813451169874270_1813155305506983296_n.jpg` | Bacterial Leaf Blight / Tungro Virus | `e267b44f7756` |
| 15 | `312319966_688919419618010_4242118936767372404_n.jpg` | Bacterial Leaf Blight / Tungro Virus | `66aa8866c64f` |
| 16 | `312709288_1547785992338261_1313766342061877705_n.jpg` | Bacterial Leaf Blight / Tungro Virus | `4676f51cbdf4` |
| 17 | `312847473_1461819517659471_8659958642311574889_n.jpg` | Bacterial Leaf Blight / Tungro Virus | `9e74d826ea22` |
| 18 | `312890873_497867222269951_4022885594997532713_n.jpg` | Bacterial Leaf Blight / Tungro Virus | `d36b71ab0a7c` |
| 19 | `313280596_458699843022179_8235591247668221753_n.jpg` | Bacterial Leaf Blight / Tungro Virus | `2f5ec71945eb` |
| 20 | `314394408_666716938414137_4252503226096246667_n.jpg` | Bacterial Leaf Blight / Tungro Virus | `98076fcfee18` |
| 21 | `314409345_841701453811073_7061125291719242458_n.jpg` | Bacterial Leaf Blight / Tungro Virus | `1f4d1ce6fb39` |
| 22 | `314477102_664878278644574_8181446894341452010_n.jpg` | Bacterial Leaf Blight / Tungro Virus | `f484dc8f6fe2` |

Across all datasets, 32 duplicate groups (69 images) had conflicting labels and were removed (`label_conflicts.csv`).

## 6. Sethy: duplicates, augmentation and web images

- 5,932 files → 4,794 after removing 1,138 exact copies → **292 independent groups**, with up to 166 images in a group. Upright duplicate detection alone suggested 2,120 groups, because it misses rotated and flipped copies.
- The numbered series are rotated or flipped copies of the same photographs. Zoomed, sheared and smeared versions also occur, and original images are not marked.
- **Studies that split Sethy at random, or after removing exact duplicates only, put copies of the same photograph in both training and test data.** In our first split, 715 of 717 test images had such a copy in training.
- At least two source photographs carry a "PhilRice" watermark, which suggests they were taken from the web. Examples: `Blast/BLAST1_157.jpg` and `Blast/BLAST2_077.jpg`, each present in many rotated copies. Both are in the test split. We did not search all images for watermarks.

## 7. RiceLeafDisease-BD5: the published description does not match the published files

**Verdict: the files on disk are version 2 as published.** Cite 10.17632/sjkptpgv79.2.

| | Version 1 | Version 2 | On disk |
|---|---|---|---|
| Title | RiceLeafBD: A Field-Collected Rice Leaf Disease Dataset from Bangladesh | RiceLeafDisease-BD5: A Field-Collected Five-Class Image Dataset from Bangladesh | – |
| Published | 2026-06-22 | 2026-07-28 | – |
| Archive | RiceLeafBD.rar | RiceLeafDisease-BD5.rar | RiceLeafDisease-BD5.rar |
| Size (bytes) | 21,642,468 | 21,642,468 | 21,642,468 |
| sha256 | ea5da4b3…9d2b | ea5da4b3…9d2b | ea5da4b3…9d2b |

Full sha256: `ea5da4b300af32998d4d2c396f5033b3d82843f5e9629a15bfc1131f744c9d2b`. Both versions hold this one file, so version 2 changed the title and file name but not the images. Authors of both versions, as listed: Md Nafijul islam, Md Nayeem Hasan Habib, Sojib hasan, Mayen Uddin Mojumdar. License: CC BY 4.0.

The description, which gives the same figures in both versions, disagrees with the archive:

| Class | Described | In the archive |
|---|---|---|
| Blast | 339 | 720 |
| Narrow Brown Spot | 329 | 476 |
| Sheath Blight | 454 | 626 |
| Tungro | 500 | 494 |
| Normal Leaf | 923 | 834 |
| **Total** | **2,545** | **3,150** |

- Extra copies cannot explain the difference, since Tungro and Normal Leaf have fewer files than described. The cause is unknown; only the authors can explain it.
- The description says "real agricultural field conditions" with varying backgrounds. The images show detached leaves on a plain background.
- The Mendeley page does not state the original image size. Its steps tell users to resize to 224×224, and the README in the archive says 224×224. The files are 300×300.
- Report the counts from the archive, not the description.

Raw API responses: `mendeley_metadata/`.

## 8. Dhan-Shomadhan: two backgrounds

- Final images: 263 field, 621 white. Test split: 27 field, 105 white.
- We found no image shared between backgrounds. For each of the 337 field images, the closest white image has CLIP cosine of at most 0.87 (median 0.80) and the smallest pHash distance is 14 (median 20). No pair comes near the duplicate thresholds (≥ 0.95 and ≤ 6).
- This rules out copied images. It cannot rule out that a leaf was photographed in the field and again after being picked.

## 9. Across datasets

No exact or near-duplicate image (upright comparison) is shared between any two of the five datasets.

## 10. The v3 split (2026-12-16)

**Why.** The v2 groups could not see a leaf that was re-laid, zoomed or re-photographed later. In v2, test images with a same-leaf or same-spot match in training were: RiceLeafBD 52/210 (25%), Hasan 25/156 (16%), BD5 31/401 (8%), Sethy 18/742 (2%), Dhan-Shomadhan 1/132 (1%).

**Rule added.** Same-class images within a dataset are compared with SIFT local features, also mirrored. A pair with at least 30 RANSAC inliers joins the two groups. Everything else is as in v2.

### Sizes

| Dataset | Images train / val / test | Groups train / val / test | **Effective test size** | Fewest test groups in a class |
|---|---|---|---|---|
| RiceLeafBD | 1,037 / 195 / 195 | 625 / 147 / 147 | **147** | 19 (Healthy) |
| Dhan-Shomadhan | 620 / 132 / 132 | 521 / 113 / 115 | **115** | 19 (Brown Spot) |
| BD5 | 1,859 / 412 / 393 | 230 / 52 / 47 | **47** | 3 (Tungro) |
| Hasan B&F | 799 / 146 / 185 | 142 / 24 / 32 | **32** | 6 (BLB, Brown Spot, Healthy, Sheath Blight) |
| Sethy | 3,259 / 784 / 751 | 179 / 38 / 38 | **38** | 5 (Tungro) |

### Facts to state in the paper
- **BD5 leaves were cut, re-arranged and photographed again.** The same leaves, with the same lesions, appear in different layouts up to 5 minutes apart. We checked by eye the 10 links that join the large Blast group, and all show the same physical leaf.
- **BD5 Blast has one group of 217 of 720 images (30.1%).** It is pinned to training. The other 17 groups were assigned to come as close as possible to 70/15/15 (504 / 108 / 108 images). BD5 Blast test images therefore never come from that group, and the fixed split is not a random sample of Blast.
- **Read BD5 per-class in-dataset results from 5-fold group cross-validation (`--cv5`), not from the fixed split.** Pool the five folds: two folds have a single Blast test group, so a Blast score from one fold means little. One Hasan fold likewise has a single Brown Spot test group.
- **Hasan links are mostly same spot, not same leaf.** Of 6 links checked by eye in Hasan and RiceLeafBD camera images, 1 showed the same leaf and 5 showed another leaf at the same spot. All were linked, which is the cautious choice. The largest Hasan Brown Spot group holds 53 of 260 images (20.4%).

### Remaining leakage
No pair at or above 30 inliers crosses any split. Below 30, some pairs are still the same leaf or plant. In a look at the 16 strongest remaining test-train matches per dataset, several BD5 Sheath Blight and Blast pairs, Sethy Tungro pairs and RiceLeafBD pairs were clearly the same leaf or plant; others were not.

| Dataset | Test images with a training match of 20-29 inliers | 15-29 inliers | Same-class training photo within 30 s |
|---|---|---|---|
| RiceLeafBD | 1/195 | 6/195 | 37/54 camera files (69%) |
| Dhan-Shomadhan | 0/132 | 0/132 | 65/132 (49%) |
| BD5 | 16/393 (4%) | 27/393 (7%) | 132/393 (34%) |
| Hasan B&F | 0/185 | 1/185 | 35/185 (19%) |
| Sethy | 23/751 (3%) | 41/751 (5%) | not measurable |

### Strict-test sensitivity analysis

The threshold stays at 30 inliers. Instead of rebuilding the split, we score the same models and predictions a second time without the flagged test images, and report both results with group-bootstrap CIs (`--strict_test`). An image is flagged if it has:
- **sift20:** a same-class match of at least 20 inliers in training **or validation**. (The table above counts training only, so its numbers are slightly lower.)
- **time30:** a same-class photo in training or validation taken at most 30 s apart, from any camera.

| Dataset | Test images / groups | Flagged sift20 | Flagged time30 | Left after sift20 | Left after sift20 + time30 | Fewest groups in a class after both |
|---|---|---|---|---|---|---|
| RiceLeafBD | 195 / 147 | 3 | 44 | 192 / 146 | 150 / 124 | 3 (Healthy, 7 images) |
| Dhan-Shomadhan | 132 / 115 | 0 | 77 | 132 / 115 | 55 / 49 | 11 (Blast, Tungro) |
| BD5 | 393 / 47 | 21 | 183 | 372 / 41 | 207 / 19 | 3 (Blast, Tungro) |
| Hasan B&F | 185 / 32 | 0 | 38 | 185 / 32 | 147 / 24 | 1 (BLB, 6 images) |
| Sethy | 751 / 38 | 23 | not measurable | 728 / 38 | 728 / 38 | 5 (Tungro) |

How to read it:
- The time flag cannot be computed for Sethy or for RiceLeafBD files without EXIF. Their strict scores do not address session similarity.
- After the time filter, the class mix changes and some classes become very small. A change in macro-F1 can come from that as well as from leakage. Hasan BLB and RiceLeafBD Healthy scores are not reliable there.
- Only images with a direct match are removed. Other images in the same test group stay in: 84 in BD5, 20 in Sethy and 2 in RiceLeafBD belong to a group with a sift20 image.
- Matches below 20 inliers stay in, and some may be the same leaf.
- Leave-one-dataset-out results do not need this analysis. It is not defined for `--cv5`, whose folds differ from the fixed split.

### Limits of the matching

Matches were searched within a class only. Pairs the method missed cannot be counted: one of 19 known same-leaf pairs scored only 5. Across datasets, no pair is a near-duplicate in any of 8 rotations and flips, so leave-one-dataset-out tests are not affected.

Sources: `src/03c_local_features.py`, `src/04b_splits_v3.py`, `src/08b_verify_v3.py`, `src/09_strict_exclude.py`, `v3/strict_exclude.csv`, `v3/leakage_check_v3.json`, `v3/precision_20_pairs.jpg`, `v3/residual_below30_*.png`.
