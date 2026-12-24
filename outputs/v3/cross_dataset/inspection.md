# Visual inspection of cross-dataset matches (2026-12-20)

Source: `src/11_cross_dataset.py` (stages global and sheet). Every pair is between two different datasets. pHash and CLIP were computed in 8 orientations; the smallest Hamming distance and the largest cosine are kept.

## Rotation-aware pHash + CLIP (`global_summary.json`)

- 42,307,092 cross-dataset pairs were compared.
- No pair is a near-duplicate (pHash ≤ 6 **and** CLIP ≥ 0.95 in the same orientation): 0 pairs in total, 0 within the same class.
- **CLIP ≥ 0.95 alone: 45 pairs** (3 within the same class), with pHash 22 to 30.
  - By dataset pair: Dhan-Shomadhan vs Hasan B&F 17, RiceLeafBD vs Dhan-Shomadhan 21, RiceLeafBD vs Hasan B&F 7.
  - `top20_global.jpg` shows the top 20 by cosine (maximum 0.961). All are **different** field photographs of dense green rice canopy. Same leaves, same plants or same framing do not appear. CLIP rates generic "green rice field" scenes as similar.
  - Pairs 21 to 45 are in `clip_pairs_21_45.jpg`, and all of them were viewed. All are different photographs. The closest-looking pairs (23, 26, 32) each show one tilted leaf in front of a field, but with a different leaf and a different background.
- **pHash ≤ 6 alone: 22 pairs** (all 22 are in `top20_phash.jpg`), with CLIP 0.75 to 0.86.
  - All are Dhan-Shomadhan vs BD5: one thin leaf on a plain white or grey background.
  - The leaves differ: one is lesioned and upright, the other clean and horizontal (the match uses a rotation). The low hash distance comes from the uniform background. These are not copies.
- The smallest pHash distance over any pair is 2, and the largest CLIP cosine is 0.9608.

**Conclusion:** no cross-dataset copy was found with the near-duplicate rule. Every pair above either threshold was inspected and is a different photograph.

## SIFT (`sift_summary.json`)

- Search: 42,307,092 cross-dataset pairs; mirrored images included; any class.
- Stage 1 kept 1,924,974 candidates. In stage 2, 1,779 pairs had 8 or more RANSAC inliers.
- **0 pairs had 20 or more inliers** (any class or same class), so 0 had 30 or more. The maximum was 11 inliers.
- `top20_sift.jpg` shows the top 20 (9 to 11 inliers). They are unrelated images: different datasets, mostly different classes, and field scenes against white-background leaves. The agreement scores are 0.00 to 0.38, so these are chance keypoint matches.

**Conclusion:** no same-leaf photograph is shared between datasets.

Run time: stage 1 took 50,098 s, including the Mac sleeping overnight. Stage 2 took 11,203 s.
