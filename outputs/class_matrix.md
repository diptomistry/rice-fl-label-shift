# Label harmonization and class matrix

## Mapping table (raw counts before dedup; `kept` = after exact-dup removal)

| dataset | DOI | original class | mapped class | images (raw) | kept after exact dedup |
|---|---|---|---|---|---|
| bd5 | 10.17632/sjkptpgv79.2 | Blast | Blast | 720 | 720 |
| bd5 | 10.17632/sjkptpgv79.2 | Narrow_Brown_Spot | DROP | 476 | 476 |
| bd5 | 10.17632/sjkptpgv79.2 | Normal_Leaf | Healthy | 834 | 834 |
| bd5 | 10.17632/sjkptpgv79.2 | Sheath_Blight | SheathBlight | 626 | 623 |
| bd5 | 10.17632/sjkptpgv79.2 | Tungro | Tungro | 494 | 494 |
| dhan_shomadhan | 10.17632/znsxdctwtt.1 | Brown Spot | BrownSpot | 90 | 90 |
| dhan_shomadhan | 10.17632/znsxdctwtt.1 | Browon Spot | BrownSpot | 49 | 49 |
| dhan_shomadhan | 10.17632/znsxdctwtt.1 | Leaf Scaled | DROP | 217 | 217 |
| dhan_shomadhan | 10.17632/znsxdctwtt.1 | Rice Blast | Blast | 272 | 272 |
| dhan_shomadhan | 10.17632/znsxdctwtt.1 | Rice Tungro | Tungro | 119 | 119 |
| dhan_shomadhan | 10.17632/znsxdctwtt.1 | Rice Turgro | Tungro | 76 | 76 |
| dhan_shomadhan | 10.17632/znsxdctwtt.1 | Shath Blight | SheathBlight | 219 | 219 |
| dhan_shomadhan | 10.17632/znsxdctwtt.1 | Sheath Blight | SheathBlight | 64 | 64 |
| hasan_bf | 10.17632/hx6f852hw4.2 | Bacterial Leaf Blight | BLB | 180 | 180 |
| hasan_bf | 10.17632/hx6f852hw4.2 | Brown Spot | BrownSpot | 267 | 260 |
| hasan_bf | 10.17632/hx6f852hw4.2 | Healthy Rice Leaf | Healthy | 157 | 154 |
| hasan_bf | 10.17632/hx6f852hw4.2 | Leaf Blast | Blast | 305 | 270 |
| hasan_bf | 10.17632/hx6f852hw4.2 | Leaf scald | DROP | 189 | 189 |
| hasan_bf | 10.17632/hx6f852hw4.2 | Narrow Brown Leaf Spot | DROP | 117 | 117 |
| hasan_bf | 10.17632/hx6f852hw4.2 | Rice Hispa | DROP | 215 | 215 |
| hasan_bf | 10.17632/hx6f852hw4.2 | Sheath Blight | SheathBlight | 271 | 267 |
| riceleafbd | 10.17632/kx9rx8p2mz.1 | Bacterial Leaf Blight | BLB | 422 | 356 |
| riceleafbd | 10.17632/kx9rx8p2mz.1 | Brown Spot | BrownSpot | 356 | 348 |
| riceleafbd | 10.17632/kx9rx8p2mz.1 | Healthy Leaf | Healthy | 252 | 252 |
| riceleafbd | 10.17632/kx9rx8p2mz.1 | Tungro Virus | Tungro | 530 | 495 |
| sethy | 10.17632/fwcj7stb8r.2 | Bacterialblight | BLB | 1584 | 1326 |
| sethy | 10.17632/fwcj7stb8r.2 | Blast | Blast | 1440 | 960 |
| sethy | 10.17632/fwcj7stb8r.2 | Brownspot | BrownSpot | 1600 | 1200 |
| sethy | 10.17632/fwcj7stb8r.2 | Tungro | Tungro | 1308 | 1308 |

## Mapped but please confirm (NEEDS MY DECISION)

- **sethy / 'Bacterialblight' → BLB**: 'Bacterial blight' taken as bacterial leaf blight (Xanthomonas oryzae pv. oryzae).
- **dhan_shomadhan / 'Rice Blast' → Blast**: Organ not stated; all sampled images are leaves -> treated as leaf blast.
- **bd5 / 'Blast' → Blast**: Organ not stated; dataset is leaf images -> leaf blast.
- **sethy / 'Blast' → Blast**: Organ not stated; dataset is leaf images -> leaf blast.
- **bd5 / 'Normal_Leaf' → Healthy**: 'Normal' taken as healthy.
- **dhan_shomadhan / 'Leaf Scaled' → DROP**: 'Leaf Scaled' taken as leaf scald (not a target class).
- **Label-conflict duplicate groups dropped (default DROP)**: 32 groups / 69 images where identical or near-identical images carry different original labels (see outputs/label_conflicts.csv). By dataset/original label: bd5/Narrow_Brown_Spot: 6; bd5/Normal_Leaf: 7; dhan_shomadhan/Leaf Scaled: 3; dhan_shomadhan/Rice Blast: 4; dhan_shomadhan/Rice Tungro: 1; hasan_bf/Bacterial Leaf Blight: 1; hasan_bf/Leaf Blast: 1; riceleafbd/Bacterial Leaf Blight: 22; riceleafbd/Brown Spot: 4; riceleafbd/Tungro Virus: 20

## Final matrix (after exact-dup removal within dataset, label-conflict removal, and DROP)

| dataset | Healthy | BLB | BrownSpot | Blast | Tungro | SheathBlight | Total |
|---|---|---|---|---|---|---|---|
| riceleafbd | 252 | 334 | 347 | 0 | 494 | 0 | 1427 |
| dhan_shomadhan | 0 | 0 | 139 | 268 | 194 | 283 | 884 |
| bd5 | 827 | 0 | 0 | 720 | 494 | 623 | 2664 |
| hasan_bf | 154 | 179 | 260 | 270 | 0 | 267 | 1130 |
| sethy | 0 | 1326 | 1200 | 960 | 1308 | 0 | 4794 |
| **Total** | 1233 | 1839 | 1946 | 2218 | 2490 | 1173 | 10899 |

Dhan-Shomadhan by background:

| background   |   Blast |   BrownSpot |   SheathBlight |   Tungro |
|:-------------|--------:|------------:|---------------:|---------:|
| field        |      74 |          49 |             64 |       76 |
| white        |     194 |          90 |            219 |      118 |
