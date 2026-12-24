# Duplicate report (Task 2)

> **Superseded for group counts (2026-12-15).** This report compares images upright only. It misses rotated and flipped copies and burst shots. Use the groups in `dataset_caveats.md`, sections 2 and 3.

Script: `src/02_duplicates.py`. Raw numbers: `dedup_stats.json`; every candidate pair: `duplicates.csv`; per-image groups: `manifest_dedup.csv`.

## Method
- **Exact:** identical sha256 of file bytes.
- **Near:**
  - pHash (imagehash, 64-bit, on the EXIF-oriented image) with Hamming distance ≤ 6, **AND**
  - OpenCLIP **ViT-B-32 / laion2b_s34b_b79k** image embedding (L2-normalised, run on MPS) with cosine ≥ 0.95.
  - A pair counts as near-duplicate only when **both** criteria hold, per the protocol.
- All 13,449 × 13,449 pairs were compared, within and across datasets.
- **dup_group_id:** connected components over (exact OR near-duplicate) edges. Singletons get their own id. 8,376 groups in total.
- **Within-dataset exact copies:** one representative kept per exact set (first by path).

## Criteria and their overlap (unique image pairs)

| criterion | pairs |
|---|---|
| pHash ≤ 6 only | 390 |
| CLIP ≥ 0.95 only | 44,486 |
| **both (= near-duplicate)** | **9,231** |
| exact (sha256), all within-dataset | 1,396 |

CLIP ≥ 0.95 alone is far too loose on these visually homogeneous datasets. For example, in Dhan-Shomadhan the median nearest-neighbour cosine *between different images of the same background* is 0.948 (field) and 0.960 (white). pHash alone is noisy at the 6-bit level. The AND rule is what defines groups.

Near-duplicate pairs (both criteria, excluding exact copies) by dataset:

| dataset | near-dup pairs |
|---|---|
| sethy | 6,317 |
| bd5 | 1,038 |
| hasan_bf | 448 |
| riceleafbd | 23 |
| dhan_shomadhan | 9 |

## Removed / grouped per dataset

| dataset | raw | exact copies removed | after exact dedup | final (after label map + conflict drop) | independent groups in final | final images that share a group |
|---|---|---|---|---|---|---|
| riceleafbd | 1,560 | 109 | 1,451 | 1,427 | 1,409 | 36 |
| dhan_shomadhan | 1,106 | 0 | 1,106 | 884 | 880 | 8 |
| bd5 | 3,150 | 3 | 3,147 | 2,664 | 1,951 | 1,243 |
| hasan_bf | 1,701 | 49 | 1,652 | 1,130 | 952 | 280 |
| sethy | 5,932 | **1,138** | 4,794 | 4,794 | **2,120** | 4,470 |

- **Sethy** is heavily augmented: 4,794 unique files but only 2,120 independent near-duplicate groups, with up to 13 images per group. Group-aware splitting keeps each group in one split.
- **BD5**'s 605 extra images (3,150 vs the documented 2,545) coincide with 1,038 near-duplicate pairs. That fits extra augmented or burst copies, but the cause is UNVERIFIED.

## Label conflicts inside duplicate groups
32 groups (69 images) contain the same or a near-identical image under different **original** labels. The worst case is RiceLeafBD: 22 exact identical files appear in two of BLB / Tungro / Brown Spot. Per the "ambiguous → DROP" rule, these whole groups were dropped. The list is in `label_conflicts.csv`.

## Questions

**a) Are Dhan-Shomadhan field and white-background images the same leaves re-photographed? — No evidence for that.**
- Comparing each of the 337 field images with all 769 white images:
  - best CLIP cosine: min 0.60, median 0.80, max 0.87; **0 images reach 0.95**;
  - best pHash Hamming: min 14, median 20; **0 images are ≤ 6**.
- For comparison, the nearest *different* image within the same background has median cosine 0.948 (field) and 0.960 (white).
- Visually, field images show whole plants in situ and white images show single detached leaves, which is not a re-shoot of the same frame.
- Caveat: these metrics cannot prove that a detached leaf was not first photographed on the plant. They only show no image-level duplication.
- All 9 Dhan-Shomadhan near-dup pairs are within a background (7 white–white, 2 field–field).
- Consequence: field and white images are split independently; there was no pairing to preserve.

**b) Does any Bangladeshi dataset share images with another one or with Sethy? — No.**
- 0 cross-dataset exact duplicates and 0 cross-dataset near-duplicates (both criteria).
- 24 cross-dataset pairs pass CLIP ≥ 0.95 alone, but all have pHash Hamming 22–38: similar field scenes, not copies. 15 are dhan_shomadhan–hasan_bf, 5 riceleafbd–dhan_shomadhan, 4 riceleafbd–hasan_bf.
- 0 cross-dataset groups.

## Example pairs
`dup_examples.png` shows 20 random near-duplicate pairs, labelled with dataset/class, Hamming and cosine. All 20 are within-dataset, since no cross-dataset pairs exist. They are visually genuine duplicates: re-encodes, burst shots, small shifts.
