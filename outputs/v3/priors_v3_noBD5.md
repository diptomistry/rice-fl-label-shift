# Label priors (train split, after dedup + label mapping)

Excluded datasets: bd5

## Train counts

| dataset        |   Healthy |   BLB |   BrownSpot |   Blast |   Tungro |   SheathBlight |   Total |
|:---------------|----------:|------:|------------:|--------:|---------:|---------------:|--------:|
| riceleafbd     |       180 |   233 |         243 |       0 |      381 |              0 |    1037 |
| dhan_shomadhan |         0 |     0 |          97 |     187 |      138 |            198 |     620 |
| hasan_bf       |        97 |   136 |         171 |     194 |        0 |            201 |     799 |
| sethy          |         0 |   954 |         840 |     672 |      793 |              0 |    3259 |

## Class-prior vectors

| dataset        |   Healthy |    BLB |   BrownSpot |   Blast |   Tungro |   SheathBlight |
|:---------------|----------:|-------:|------------:|--------:|---------:|---------------:|
| riceleafbd     |    0.1736 | 0.2247 |      0.2343 |  0      |   0.3674 |         0      |
| dhan_shomadhan |    0      | 0      |      0.1565 |  0.3016 |   0.2226 |         0.3194 |
| hasan_bf       |    0.1214 | 0.1702 |      0.214  |  0.2428 |   0      |         0.2516 |
| sethy          |    0      | 0.2927 |      0.2577 |  0.2062 |   0.2433 |         0      |

Pooled prior: Healthy=0.0485, BLB=0.2315, BrownSpot=0.2364, Blast=0.1843, Tungro=0.2296, SheathBlight=0.0698

## Pairwise total-variation distance  TV(p,q) = ½ Σ|p−q|

| dataset        |   riceleafbd |   dhan_shomadhan |   hasan_bf |   sethy |
|:---------------|-------------:|-----------------:|-----------:|--------:|
| riceleafbd     |       0      |           0.621  |     0.4944 |  0.2977 |
| dhan_shomadhan |       0.621  |           0      |     0.3492 |  0.4148 |
| hasan_bf       |       0.4944 |           0.3492 |     0      |  0.4096 |
| sethy          |       0.2977 |           0.4148 |     0.4096 |  0      |

## TV distance to pooled prior

|                |   TV_to_pooled |
|:---------------|---------------:|
| riceleafbd     |         0.2629 |
| dhan_shomadhan |         0.3669 |
| hasan_bf       |         0.3132 |
| sethy          |         0.1183 |
