# Label priors (train split, after dedup + label mapping)

Excluded datasets: bd5

## Train counts

| dataset        |   Healthy |   BLB |   BrownSpot |   Blast |   Tungro |   SheathBlight |   Total |
|:---------------|----------:|------:|------------:|--------:|---------:|---------------:|--------:|
| riceleafbd     |       180 |   234 |         242 |       0 |      350 |              0 |    1006 |
| dhan_shomadhan |         0 |     0 |          98 |     188 |      137 |            197 |     620 |
| hasan_bf       |       105 |   125 |         200 |     193 |        0 |            194 |     817 |
| sethy          |         0 |   930 |         840 |     672 |      809 |              0 |    3251 |

## Class-prior vectors

| dataset        |   Healthy |    BLB |   BrownSpot |   Blast |   Tungro |   SheathBlight |
|:---------------|----------:|-------:|------------:|--------:|---------:|---------------:|
| riceleafbd     |    0.1789 | 0.2326 |      0.2406 |  0      |   0.3479 |         0      |
| dhan_shomadhan |    0      | 0      |      0.1581 |  0.3032 |   0.221  |         0.3177 |
| hasan_bf       |    0.1285 | 0.153  |      0.2448 |  0.2362 |   0      |         0.2375 |
| sethy          |    0      | 0.2861 |      0.2584 |  0.2067 |   0.2488 |         0      |

Pooled prior: Healthy=0.0501, BLB=0.2264, BrownSpot=0.2424, Blast=0.1849, Tungro=0.2276, SheathBlight=0.0687

## Pairwise total-variation distance  TV(p,q) = ½ Σ|p−q|

| dataset        |   riceleafbd |   dhan_shomadhan |   hasan_bf |   sethy |
|:---------------|-------------:|-----------------:|-----------:|--------:|
| riceleafbd     |       0      |           0.621  |     0.4779 |  0.278  |
| dhan_shomadhan |       0.621  |           0      |     0.3683 |  0.4143 |
| hasan_bf       |       0.4779 |           0.3683 |     0      |  0.3955 |
| sethy          |       0.278  |           0.4143 |     0.3955 |  0      |

## TV distance to pooled prior

|                |   TV_to_pooled |
|:---------------|---------------:|
| riceleafbd     |         0.2554 |
| dhan_shomadhan |         0.3674 |
| hasan_bf       |         0.301  |
| sethy          |         0.1187 |
