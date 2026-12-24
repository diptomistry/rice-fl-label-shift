# Label priors (train split, after dedup + label mapping)

## Train counts

| dataset        |   Healthy |   BLB |   BrownSpot |   Blast |   Tungro |   SheathBlight |   Total |
|:---------------|----------:|------:|------------:|--------:|---------:|---------------:|--------:|
| riceleafbd     |       180 |   234 |         242 |       0 |      350 |              0 |    1006 |
| dhan_shomadhan |         0 |     0 |          98 |     188 |      137 |            197 |     620 |
| bd5            |       586 |     0 |           0 |     452 |      360 |            435 |    1833 |
| hasan_bf       |       105 |   125 |         200 |     193 |        0 |            194 |     817 |
| sethy          |         0 |   930 |         840 |     672 |      809 |              0 |    3251 |

## Class-prior vectors

| dataset        |   Healthy |    BLB |   BrownSpot |   Blast |   Tungro |   SheathBlight |
|:---------------|----------:|-------:|------------:|--------:|---------:|---------------:|
| riceleafbd     |    0.1789 | 0.2326 |      0.2406 |  0      |   0.3479 |         0      |
| dhan_shomadhan |    0      | 0      |      0.1581 |  0.3032 |   0.221  |         0.3177 |
| bd5            |    0.3197 | 0      |      0      |  0.2466 |   0.1964 |         0.2373 |
| hasan_bf       |    0.1285 | 0.153  |      0.2448 |  0.2362 |   0      |         0.2375 |
| sethy          |    0      | 0.2861 |      0.2584 |  0.2067 |   0.2488 |         0      |

Pooled prior: Healthy=0.1157, BLB=0.1713, BrownSpot=0.1833, Blast=0.1999, Tungro=0.2200, SheathBlight=0.1097

## Pairwise total-variation distance  TV(p,q) = ½ Σ|p−q|

| dataset        |   riceleafbd |   dhan_shomadhan |    bd5 |   hasan_bf |   sethy |
|:---------------|-------------:|-----------------:|-------:|-----------:|--------:|
| riceleafbd     |       0      |           0.621  | 0.6247 |     0.4779 |  0.278  |
| dhan_shomadhan |       0.621  |           0      | 0.3197 |     0.3683 |  0.4143 |
| bd5            |       0.6247 |           0.3197 | 0      |     0.3979 |  0.5969 |
| hasan_bf       |       0.4779 |           0.3683 | 0.3979 |     0      |  0.3955 |
| sethy          |       0.278  |           0.4143 | 0.5969 |     0.3955 |  0      |

## TV distance to pooled prior

|                |   TV_to_pooled |
|:---------------|---------------:|
| riceleafbd     |         0.3097 |
| dhan_shomadhan |         0.3122 |
| bd5            |         0.3782 |
| hasan_bf       |         0.2383 |
| sethy          |         0.2255 |
