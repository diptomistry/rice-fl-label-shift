# Response to the reviewer

<!-- AUTHOR NOTE (delete before sending): the numbered review (points 3.1 to 3.7, 4.1 to 4.5, 5, 6.1 to 6.5 and the
section 7 table) was not available when this draft was written. Items are grouped by concern. Replace each
"Point [?]" with the reviewer's number, merge or split items to match, and check that no point is missing.
All results are now filled in. Group-weight LOCO seeds 1 and 2 are prepared but not run; if they are run before
submission, update the client-weighting item and Table 6. -->

We thank the reviewer for a careful and constructive review.
We have revised the manuscript, run new analyses on the saved models, and run two further experiments.
Below we answer each concern in turn.
Section, table and appendix numbers refer to the revised manuscript.

---

## Data and leakage

### Point [?]: Cross-dataset duplicates were not checked

**Concern.** Section 3.2 did not show that no image is shared between datasets.

**What we did.** We now report the cross-dataset checks from our original pipeline, and we added two stricter checks over all 42,307,092 pairs of images from different datasets.
- **Original check.** No exact copy and no near-duplicate is shared between datasets. 24 pairs passed the CLIP threshold alone, with pHash distances of 22 to 38, and all were inspected.
- **New rotation-aware pHash and CLIP check.** This check uses all eight rotations and flips. It found no near-duplicate pair. 45 pairs passed the CLIP threshold alone, and 22 passed the pHash threshold alone. We inspected all of them. None is the same photograph: the CLIP pairs are different field scenes, and the pHash pairs are different single leaves on plain backgrounds.
- **New cross-dataset SIFT check.** Same-leaf matching, with mirrored images and in any class, found no pair with 20 or more inliers, and so none with 30. The strongest match had 11 inliers. We inspected the top 20 matches, and all are unrelated images.

**Where.** Section 3.2. The contact sheets and counts are in the released files.

### Point [?]: Group sizes and their effect on the scores

**Concern.** Groups differ in size, so image-level macro-F1 may favour large groups.

**What we did.**
- We report the group-size distribution per dataset and class. For example, the largest BD5 group holds 217 images, while Dhan-Shomadhan groups hold at most 7.
- We added a group-balanced macro-F1, which weights each image by one over the size of its group. The conclusions do not change:
  - The cross-dataset gap stays large: 0.769 within a dataset against 0.316 across datasets.
  - The order of the methods in federation is unchanged.
  - In LOCO, FedBN and FedAvg remain close: 0.382 and 0.389.

**Where.** Section 4.7, Sections 5.1 to 5.3, Appendix C (Table C.1), Supplementary Table S2.

---

## Claims

### Point [?]: Averaging BN statistics as "the main cost"

**Concern.** The claim was stronger than the evidence.

**What we did.**
- We softened the wording throughout. It now reads "the handling of BN statistics accounts for most of the FedAvg deficit in our setting".
- We also tested the claim directly on the trained FedAvg models, changing only the BN statistics used at test time:
  - Each client's own BN statistics, computed on its training images (not transductive), lift FedAvg from 0.667 to 0.810. The paired gain is 0.144 ± 0.040, which is most of the 0.178 gap to FedBN.
  - Correctly pooled statistics, which include the variance between clients, do not help: 0.630.
  - So the deficit comes from sharing one set of statistics, not from how the average is computed.

**Where.** Abstract, highlights, contributions, Sections 5.2 and 6.1, Table 5 (post-hoc BN analyses), Supplementary Section S1.

### Point [?]: FedBN for newcomers

**Concern.** The paper claimed that the FedBN advantage "vanishes" for new clients, but it tested only one way to give a newcomer a BN state.

**What we did.**
- We reworded the claim: "FedBN gives no gain over FedAvg when its client BN states are replaced by their client-weighted average for an unseen client".
- We tested other choices on the saved FedBN models, over three seeds:

  | BN state for the newcomer | Macro-F1 |
  |---|---|
  | Client-weighted average | 0.380 |
  | Ensemble over the four client states | 0.376 |
  | Nearest client by BN statistics (rule fixed in advance) | 0.345 |
  | AdaBN | 0.339 |
  | Best single client state (chosen with labels) | 0.405 |
  | Worst single client state (chosen with labels) | 0.266 |

- No rule that works without labels beat the average.

**Where.** Contributions, Sections 5.3 and 6.2, Table 5.

### Point [?]: Appearance shift versus label shift

**Concern.** The paper said that appearance shift "dominates" label shift, which the design cannot establish.

**What we did.**
- The text now reads: "our results suggest appearance differences are an important limitation, and correcting class coverage alone does not close the gap".
- We added evidence on why EM prior correction fails:
  - The LOCO models are overconfident. Their mean top probability is 0.76 to 0.83, while their accuracy is 0.32 to 0.38, and their ECE is 0.39 to 0.51.
  - The EM prior estimates are no closer to the true priors than the training prior: the TV distance is 0.39 to 0.41, against 0.375.

**Where.** Abstract, contributions, Sections 5.4 and 6.3, conclusion, Appendix C (Table C.2).

### Point [?]: What LOCO tests

**Concern.** LOCO was described as a test of a new environment.

**What we did.** We now state that LOCO tests an unseen dataset from a different collection process. That process differs in photographer, device, background, preparation and class list. It is not a new growing environment with everything else held fixed.

**Where.** Sections 1 and 4.5, conclusion.

---

## Methods, reporting and reproducibility

### Point [?]: Missing or unverifiable references

**What we did.**
- We replaced every unresolved citation with a reference checked against Crossref, arXiv, PMLR, the Mendeley Data records or the original document. This includes the Hasan B&F dataset record and its authors, ImageNet, pHash, CLIP, SIFT, RANSAC, SGDR, EM prior correction, the bootstrap, group normalisation, Aggarwal et al. (2023), FedXCrop and two papers on test-time adaptation under label shift.
- FedBN is now cited as ICLR 2021.
- We corrected the Sethy record to version 2 (2024) and the RiceLeafBD author list.
- All five dataset licences are CC BY 4.0 according to the Mendeley records.

**Where.** Sections 2 and 3, reference list.

### Point [?]: Implementation details

**What we did.** A new supplementary section gives:
- the timm model call and pretrained tag
- the input normalisation
- the CLIP model and weights
- the pHash settings
- all SIFT and RANSAC parameters
- the EM stopping rule
- the AdaBN batches and momentum
- the exact BN aggregation code, including how `num_batches_tracked` is handled
- the group bootstrap procedure
- the post-hoc BN procedures

We also fixed the placement of the appendix tables.

**Where.** Supplementary Section S1. The remaining appendix tables are now placed in the appendix.

### Point [?]: Chance level

**What we did.** We added expected macro-F1 for predictors that ignore the image: uniform over the trained classes, uniform over the test classes, random by training prior, and majority class. For LOCO, uniform guessing over the trained classes gives 0.194 on average, and the majority class gives 0.035.

**Where.** Section 4.5, Supplementary Table S1.

### Point [?]: Per-class results, compute and communication

**What we did.**
- We added LOCO per-class F1.
- In federation, all federated methods took 239 local steps per round and the centralised model 237 per epoch.
- Communication per round was 90.6 MB for FedAvg, 87.9 MB for FedBN and 179.9 MB for SCAFFOLD.
- Confusion matrices and per-class results for every run are in the released files.

**Where.** Section 4.3, Supplementary Table S3.

### Point [?]: Collapse check

**What we did.** We state that the collapse check never triggered. It only stopped failed runs and never selected a model or a round. All 78 main runs finished 100 rounds. Of the 39 new sensitivity runs, one stopped on a non-finite training loss in round 1, and we report it.

**Where.** Section 4.4.

### Point [?]: Code and data availability

**What we did.** The code, splits, group assignments and per-image predictions will be released on GitHub and archived on Zenodo. The links will be added at acceptance.

**Where.** Data and code availability statement.

---

## Further experiments

### Point [?]: Client weighting

**Concern.** Weighting clients by images favours Sethy, whose many augmented images form few groups.

**What we did.** We reran the key methods with clients weighted by their number of training groups. This lowers the weight of Sethy from 0.430 to 0.105. We ran FedAvg and FedBN in federation with three seeds, and FedAvg, FedBN and frozen BN in LOCO with one seed.
- **In federation, the FedBN gain holds.** FedBN beat FedAvg by 0.153 ± 0.037, with the CI above zero in all three seeds. With image weights, the gain was 0.178 ± 0.031.
- **On new datasets, FedBN still gives no gain.** With group weights, it scored 0.059 below FedAvg in seed 0, with a CI below zero.
- **Frozen BN loses its edge.** With group weights, it tied with FedAvg (+0.003, CI including zero), though it still beat FedBN by 0.062.
- **FedAvg on new datasets depends on the weighting.** Its LOCO score rose from 0.383 to 0.417 in seed 0, mostly on BD5 (0.360 to 0.567).

We revised the claims to match. The paper no longer says that frozen BN is generally better for newcomers, and it reports the effect of the weighting as a finding and as a limitation. The LOCO runs with group weights have one seed and are labelled exploratory. Runs for seeds 1 and 2 are prepared (about 11 GPU hours).

**Where.** Sections 4.2 and 5.5 (new), Table 6, Sections 5.3, 6.2 and 6.6, Section 7, abstract, highlights, contributions and conclusion.

### Point [?]: A second backbone

**Concern.** All results use MobileNetV2.

**What we did.** We ran FedAvg, FedBN and frozen BN with EfficientNet-B0, which also has BN after each convolution. The runs cover the federation and all five LOCO holdouts, with one seed.
- **In federation, the FedBN gain holds.** FedBN beat FedAvg by 0.170 [0.130, 0.215]. The matching MobileNetV2 seed gave 0.209.
- **On new datasets, FedBN gives no gain.** Its difference from FedAvg was +0.004 [−0.012, 0.021].
- **Frozen BN was best on new datasets,** as with MobileNetV2. It beat FedAvg by 0.114 and FedBN by 0.110, with both CIs above zero.
- **One run failed.** Frozen BN in federation stopped in round 1 with a non-finite training loss on Sethy. We think this was an overflow in half precision with fixed ImageNet statistics, but we did not test it. The same method finished all five LOCO runs. We report the failure, did not rerun it, and discuss the fragility of frozen BN in Section 6.2 and Section 7.

**Where.** Sections 4.1 and 5.5 (new), Table 6, Sections 6.2 and 7. These runs have one seed, so they are labelled exploratory.

---

## Points we addressed only in part, or declined

### Point [?]: Number of seeds

We kept three seeds for the main methods.
- **Main comparisons.** The differences have the same sign in all three seeds, and paired bootstrap CIs exclude zero in all three seeds. This holds for FedBN versus FedAvg in federation, and for frozen BN versus FedAvg and FedBN in LOCO with image weights. The frozen BN result did not hold with group weights in one seed, so we no longer present it as general.
- **Small or mixed differences.** These are described as preliminary or "no better", not as wins. This applies to the centralised model in LOCO.
- **One-seed methods.** These remain labelled exploratory.

### Point [?]: Controlled shift experiments and domain generalisation methods

We agree that these would be informative. Synthetic shifts that change one factor at a time, and domain generalisation methods, are a separate study. This paper evaluates public datasets as they are, so we list both as future work in Section 7 and the conclusion.

### Point [?]: Matched masking for the centralised model

The centralised model masks only classes absent from the whole pool, while each federated client masks the classes it lacks. We did not retrain the centralised model with matched masking. Instead, we state the difference as a limitation and note that it may favour the centralised model inside the federation.

**Where.** Section 7.

---

## Summary table

| Point | Concern | Response | Where |
|---|---|---|---|
| [?] | Cross-dataset duplicates | Rotation-aware pHash and CLIP: 0 near-duplicates; SIFT: 0 pairs with 20 or more inliers | Sec. 3.2 |
| [?] | Group sizes | Group-balanced macro-F1; same conclusions | Sec. 4.7, 5.1 to 5.3; Table C.1; Supp. Table S2 |
| [?] | "Main cost" claim | Softened; own statistics recover 0.144 of 0.178 | Sec. 5.2, 6.1; Table 5 |
| [?] | FedBN for newcomers | Softened; ensemble, nearest and AdaBN do not beat the average | Sec. 5.3, 6.2; Table 5 |
| [?] | Appearance vs label shift | Softened; calibration and EM prior analysis added | Sec. 5.4, 6.3; Table C.2 |
| [?] | Meaning of LOCO | Clarified | Sec. 1, 4.5 |
| [?] | References | All verified; FedBN at ICLR 2021 | References |
| [?] | Implementation details | Supplementary section | Supp. Sec. S1 |
| [?] | Chance level | Four chance baselines | Sec. 4.5; Supp. Table S1 |
| [?] | Per-class results, compute, communication | Added | Sec. 4.3; Supp. Table S3 |
| [?] | Collapse check | Clarified | Sec. 4.4 |
| [?] | Code availability | GitHub and Zenodo at acceptance | Statement |
| [?] | Client weighting | Rerun with group weights; FedBN gain in federation holds; frozen BN ties FedAvg in LOCO; claims revised | Sec. 4.2, 5.5; Table 6 |
| [?] | Second backbone | EfficientNet-B0, one seed; same pattern; one frozen BN run failed and is reported | Sec. 4.1, 5.5, 6.2, 7; Table 6 |
| [?] | Seeds | Partly declined; reasons given | Above |
| [?] | Controlled shifts, DG methods | Declined; future work | Sec. 7, 8 |
| [?] | Matched masking | Stated as a limitation | Sec. 7 |
