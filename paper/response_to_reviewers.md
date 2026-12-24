# Response to the reviewer

<!-- AUTHOR NOTES (delete before sending)
- Point numbers follow paper/review_round1.txt. Section 7 of the review is an unnumbered table; its rows are numbered
  7.1 to 7.9 in table order, and the paragraph on dataset confounding below it is 7.10. Sections 1, 2, 8, 10 and 11 of
  the review are assessments without requests; the opening paragraph answers them. Section 9 repeats earlier points; the
  table at the end maps each of its requests to a point.
- Two items need the author before sending: Point 6.2 (repository link and DOI) and Point 6.3 (AI declaration).
- Group-weight LOCO seeds 1 and 2 are prepared but not run. If they are run before submission, update Point 3.6 and Table 6.
-->

We thank the reviewer for a careful and constructive review.
We agree that several conclusions were stated more strongly than the evidence allowed, and we have narrowed them.
We have also run new analyses on the saved models and two further sets of training runs.
We answer each point below, in the order of the review.
Section, table and appendix numbers refer to the revised manuscript.

---

## 3. Major technical concerns

### Point 3.1: FedBN evaluation on unseen clients

**Concern.** The client-weighted average of the FedBN states is one inference policy for a newcomer. It does not test FedBN in general.

**What we did.**
- We now describe the average as an inference policy, and we use the wording the reviewer proposed: "FedBN gives no gain over FedAvg when its client BN states are replaced by their client-weighted average for an unseen client".
- We tested other policies on the saved FedBN models, over three seeds. They cover the alternatives the reviewer listed, except the labelled calibration set:

  | BN state for the newcomer | Macro-F1 |
  |---|---|
  | Client-weighted average (as reported) | 0.380 |
  | Ensemble over the four client states | 0.376 |
  | Nearest client by BN statistics (rule fixed in advance) | 0.345 |
  | AdaBN: averaged scales and shifts, statistics re-estimated on unlabelled target images | 0.339 |
  | Best single client state (chosen with labels) | 0.405 |
  | Worst single client state (chosen with labels) | 0.266 |

- No policy that works without target labels beat the average. The best single client state was 0.025 higher, but only labels could find it.
- We did not run a labelled calibration experiment with the new client. The conclusion names adaptation with a few labelled images from the newcomer as future work.

**Where.** Contributions, Sections 5.3 and 6.2, Table 5, Supplementary Section S1.

### Point 3.2: Attribution of the FedAvg deficit to BN-statistic averaging

**Concern.** Averaging variances is not the variance of the pooled data, and the claim needs a check of the implementation and a correct pooled baseline.

**What we did.**
- We softened the claim throughout. It now reads "the handling of BN statistics accounts for most of the FedAvg deficit in our setting".
- On the five requests:
  1. **Aggregation of BN buffers.** The supplement gives the exact aggregation code. Running means and running variances are averaged with the client weights, like any other floating-point entry. The integer counter `num_batches_tracked` is copied from the first client and never averaged.
  2. **State dictionaries.** Yes. The server applies this function directly to the PyTorch model state, key by key.
  3. **Correctly pooled baseline.** We recorded the exact mean and variance of every BN input on each client's training images. We pooled them with the between-client term, v = Σ w_k (v_k + μ_k²) − μ², and tested the trained FedAvg models with these statistics. This did not help: 0.630 against 0.667.
  4. **Comparison with statistics from pooled data.** With image weights, the pooled values above are the mean and variance over all training images taken together, so the baseline in item 3 is that comparison. We also tested each client with its own statistics from its training images. This lifted FedAvg from 0.667 to 0.810, a paired gain of 0.144 ± 0.040, which is most of the 0.178 gap to FedBN. This test uses no test image, so unlike AdaBN it is not transductive.
  5. **Consistency across layers.** We did not analyse the effect layer by layer. Our evidence concerns all BN layers together.
- So the deficit comes from sharing one set of statistics, not from how the average is computed.

**Where.** Abstract, highlights, contributions, Sections 5.2 and 6.1, Table 5, Supplementary Section S1.

### Point 3.3: Cross-dataset leakage

**Concern.** The checks ran within datasets, so the manuscript did not show that no image is shared between datasets.

**What we did.** We report the cross-dataset results of our original pipeline, and we added two stricter checks over all 42,307,092 pairs of images from different datasets.
- **Exact hashes and the original pHash and CLIP check.** No exact copy and no near-duplicate is shared between datasets. 24 pairs passed the CLIP threshold alone, with pHash distances of 22 to 38. We inspected all of them.
- **New rotation-aware pHash and CLIP check.** This check uses all eight rotations and flips. It found no near-duplicate pair. 45 pairs passed the CLIP threshold alone, and 22 passed the pHash threshold alone. We inspected all of them by eye. None is the same photograph: the CLIP pairs are different field scenes, and the pHash pairs are different single leaves on plain backgrounds.
- **New cross-dataset SIFT check.** Same-leaf matching, in any class and including mirrored images, found no pair with 20 or more inliers, and so none with 30. The strongest match had 11 inliers. We inspected the top 20 matches, and all are unrelated images.

**Where.** Section 3.2. The contact sheets and counts are in the released files.

### Point 3.4: Unequal group sizes and the point estimate

**Concern.** Group bootstrapping handles dependence in the CI, but image-level macro-F1 still gives large groups more weight.

**What we did.**
- We report the group-size distribution per dataset and class. For example, the largest BD5 group holds 217 images, while Dhan-Shomadhan groups hold at most 7.
- We added a group-balanced macro-F1, which weights each image by one over the size of its group, so each group has equal influence. The conclusions do not change:
  - The cross-dataset gap stays large: 0.769 within a dataset against 0.316 across datasets.
  - The order of the methods in federation is unchanged.
  - In LOCO, FedBN and FedAvg remain close: 0.382 and 0.389.
- We now explain the resampling. Each resample draws as many groups as the test set holds, with replacement, and keeps all images of each drawn group. A group drawn twice counts twice. Macro-F1 is computed from the summed confusion matrix of the drawn groups.

**Where.** Sections 4.7 and 5.1 to 5.3, Appendix C (Table C.1), Supplementary Table S2 and Supplementary Section S1.

### Point 3.5: Appearance shift versus label shift

**Concern.** The design cannot show that appearance shift dominates label shift.

**What we did.**
- We adopted the reviewer's wording: "our results suggest that appearance differences are an important limitation, and correcting class coverage alone does not close the gap".
- We added the diagnostics the reviewer suggested:
  - **Calibration.** The LOCO models are overconfident. Their mean top probability is 0.76 to 0.83, while their accuracy is 0.32 to 0.38. Their ECE is 0.39 to 0.51. Appendix C also reports the Brier score.
  - **EM priors against true priors.** The EM prior estimates are no closer to the true priors than the training prior: the mean total variation distance is 0.39 to 0.41, against 0.375. The per-dataset source, true and estimated priors are in the released files.
- We did not run controlled label-shift or appearance-shift experiments. They need images in which one factor changes while the other stays fixed, which is a separate study. We list them as a limitation and as future work.

**Where.** Abstract, contributions, Sections 5.4 and 6.3, Section 7 ("No controlled shifts"), conclusion, Appendix C (Table C.2).

### Point 3.6: Client weighting

**Concern.** Weighting by images favours datasets with many photographs of the same leaves, such as Sethy.

**What we did.** We reran the key methods with clients weighted by their number of training groups. This lowers the weight of Sethy from 0.430 to 0.105. We ran FedAvg and FedBN in federation with three seeds, and FedAvg, FedBN and frozen BN in LOCO with one seed.
- **In federation, the FedBN gain holds.** FedBN beat FedAvg by 0.153 ± 0.037, with the CI above zero in all three seeds. With image weights, the gain was 0.178 ± 0.031.
- **On new datasets, FedBN still gives no gain.** With group weights, it scored 0.059 below FedAvg in seed 0, with a CI below zero.
- **Frozen BN loses its edge.** With group weights, it tied with FedAvg (+0.003, CI including zero), although it still beat FedBN by 0.062.
- **FedAvg on new datasets depends on the weighting.** Its LOCO score rose from 0.383 to 0.417 in seed 0, mostly on BD5 (0.360 to 0.567). As the reviewer expected, this is a finding in its own right, and we report it as one.

We revised the claims to match. The paper no longer says that frozen BN is generally better for newcomers, and it lists the weighting as a limitation. The LOCO runs with group weights have one seed and are labelled exploratory. Runs for seeds 1 and 2 are prepared. We did not run equal client weights.

**Where.** Sections 4.2 and 5.5 (new), Table 6, Sections 5.3, 6.2 and 6.6, Section 7, abstract, highlights, contributions and conclusion.

### Point 3.7: Control of the centralised versus federated comparison

**Concern.** Masking and optimisation differ between the centralised model and FL.

**What we did.**
- **Optimiser steps and compute.** We now report them. In federation, every federated method took 239 local steps per round, 23,900 in total, and the centralised model took 237 steps per epoch. All share one recipe, so the compute is nearly equal.
- **Masking.** We did not retrain the centralised model with matched masking. Instead, we state the difference as a limitation and note that it may favour the centralised model inside the federation.
- **Interpretation.** We read the centralised LOCO result as "no better than FL", not as a firm loss. It scored below FedAvg and FedBN in two of three seeds.

**Where.** Sections 4.3, 5.3 and 6.4, Section 7.

---

## 4. Experimental design and statistical weaknesses

### Point 4.1: Only three seeds

We kept three seeds for the main methods, because more seeds were beyond our compute budget. We follow the reviewer's advice to avoid treating small differences as firm.
- **Main comparisons.** The differences have the same sign in all three seeds, and paired bootstrap CIs exclude zero in all three seeds. This holds for FedBN versus FedAvg in federation, and for frozen BN versus FedAvg and FedBN in LOCO with image weights. The frozen BN result did not hold with group weights in one seed, so we no longer present it as general.
- **Small or mixed differences** are described as "no better", not as wins. This applies to the centralised model in LOCO.
- **One-seed runs** remain labelled exploratory. The limitation on the BD5 seed spread (0.189 to 0.451) remains.

**Where.** Sections 4.7, 5.3 and 5.5, Section 7.

### Point 4.2: Five datasets are not five independent populations

We agree. The paper is framed as an empirical study of five public rice datasets.
- The limitations state that five clients and five held-out tests give few independent units, and that each LOCO result rests on one dataset.
- The section on practical advice is now titled "Practical implications of our results". It states that the points come from five public rice datasets and may not hold for other crops or image collections.

**Where.** Sections 6.6 and 7.

### Point 4.3: Chance level

**What we did.** We added the expected macro-F1 of four predictors that ignore the image: uniform over the trained classes, uniform over the test classes, random by training prior, and majority class. For LOCO, uniform guessing over the trained classes gives 0.194 on average, and the majority class gives 0.035. We did not add a linear-probe baseline.

**Where.** Section 4.5, Supplementary Table S1.

### Point 4.4: Stronger baselines

**Second architecture.** We ran FedAvg, FedBN and frozen BN with EfficientNet-B0, which also has BN after each convolution. The runs cover the federation and all five LOCO holdouts, with one seed.
- **In federation, the FedBN gain holds.** FedBN beat FedAvg by 0.170 [0.130, 0.215]. The matching MobileNetV2 seed gave 0.209.
- **On new datasets, FedBN gives no gain.** Its difference from FedAvg was +0.004 [−0.012, 0.021].
- **Frozen BN was best on new datasets,** as with MobileNetV2 and image weights. It beat FedAvg by 0.114 and FedBN by 0.110, with both CIs above zero.
- **One run failed.** Frozen BN in federation stopped in round 1 with a non-finite training loss on Sethy. We think this was an overflow in half precision with fixed ImageNet statistics, but we did not test this. The same method finished all five LOCO runs. We report the failure, did not rerun it, and discuss the fragility of frozen BN.

**Domain-generalisation baseline.** We did not add one. A fair comparison needs its own tuning and design choices, which we consider a separate study. We list it as a limitation and as future work.

**Where.** Sections 4.1 and 5.5 (new), Table 6, Sections 6.2 and 7, conclusion. The EfficientNet-B0 runs have one seed, so they are labelled exploratory.

### Point 4.5: Exploratory methods

We followed the reviewer's second option.
- FedProx, SCAFFOLD and FedAvg + GN stay in Appendix A, labelled exploratory, with one seed.
- The results text states that we draw no conclusion from them. The comparison with AGRIFOLD says that our reading needs confirmation.
- No highlight, contribution or conclusion rests on them.

**Where.** Sections 4.2, 5.2 and 6.5, Appendix A.

---

## 5. Novelty and literature positioning

**Concern.** The contribution should be positioned against federated domain generalisation, feature-shift FL, personalised FL, test-time adaptation for unseen clients, heterogeneous label spaces and agricultural domain generalisation. The meaning of "unseen" should also be explicit.

**What we did.**
- **Meaning of LOCO.** We now state that LOCO tests an unseen dataset from a different collection process. That process differs in photographer, device, background, preparation and class list. It is not a new growing environment with everything else held fixed, and it is not an unseen client from an already represented domain.
- **Related work.** A new Section 2.5 positions the study against four lines of work. For each, it states how our setting differs.
  - **Federated domain generalisation** (FedDG, FedSR) targets the question that LOCO asks. We evaluate standard FL methods and their BN handling instead, and we list DG methods as future work.
  - **Personalised FL** (FedPer, FedRep, Ditto) keeps part of each model local. We note that FedBN is personalisation of the normalisation layers alone, and that such local parts have no counterpart for a newcomer, which is the case we test.
  - **FL with heterogeneous label spaces** (FedRS, FedLC) handles classes that clients lack. Our masking of absent classes is a simple form of the same idea, and our newcomers bring yet another class set.
  - **Agricultural cross-domain work** mostly studies laboratory-to-field transfer with pooled data, through unsupervised domain adaptation (Wu et al., 2023) or domain generalisation (Zhan et al., 2025). We instead treat each dataset as an FL client and test on a whole unseen dataset.
- Test-time adaptation under shift was already covered in Section 2.4. Every new reference was checked against Crossref, PMLR or arXiv for venue, year and pages.

**Where.** Sections 1, 2.5 (new) and 4.5, conclusion.

---

## 6. Reproducibility and manuscript completeness

### Point 6.1: Unresolved citations

**What we did.**
- We replaced every unresolved citation with a reference checked against Crossref, arXiv, PMLR, the Mendeley Data records or the original document. This covers each example the reviewer listed: the Hasan B&F dataset, ImageNet, pHash, CLIP, SIFT, RANSAC, the cosine schedule (SGDR), EM prior estimation and the bootstrap.
- We also added group normalisation, EfficientNet, Aggarwal et al. (2023), FedXCrop and two papers on test-time adaptation under label shift.
- FedBN is now cited as ICLR 2021. We corrected the Sethy record to version 2 (2024) and the RiceLeafBD author list.
- No unresolved citation remains.

**Where.** Sections 2 to 4, reference list.

### Point 6.2: Code availability

**What we did.** The code for deduplication, grouping, splitting, FL simulation and analysis will be released with the split files, the group assignments and the per-image predictions. The release will include dependency versions, dataset download instructions and the scripts that rebuild the tables. [AUTHOR: insert the repository URL and the Zenodo DOI in the statement and here before sending.]

**Where.** Data and code availability statement.

### Point 6.3: Generative AI declaration

**What we did.** [AUTHOR: complete the declaration according to the journal's policy, then describe it here.]

**Where.** Declaration section.

### Point 6.4: Implementation details

**What we did.** A new supplementary section gives every item the reviewer listed:
- the timm model call and pretrained checkpoint: `mobilenetv2_100`, tag `ra_in1k`, and `efficientnet_b0.ra_in1k` for the sensitivity runs
- the input normalisation mean and standard deviation
- the CLIP model, weights and similarity computation
- the pHash implementation and settings
- all SIFT and RANSAC parameters
- the EM stopping rule
- the AdaBN batches and momentum
- the exact BN aggregation code
- the group bootstrap procedure

It also describes the post-hoc BN analyses and the client weights.

**Where.** Supplementary Section S1.

### Point 6.5: Dataset provenance

**What we did.**
- The Hasan B&F citation is now complete, with its Mendeley Data record and authors.
- Table 1 gives the versioned DOI of every dataset, and the text states which record version we used where versions differ.
- On licences: the Mendeley Data records of all five datasets list CC BY 4.0, and we state the licence as listed. We cannot verify the rights of every underlying image. Some RiceLeafBD and Sethy images appear to be web or social media downloads, which we report as dataset caveats.

**Where.** Sections 3.1 and 3.3, Table 1, reference list.

---

## 7. Additional issues

### Point 7.1: Group-size distribution

**What we did.** We added the minimum, median and maximum group size per dataset and class.

**Where.** Supplementary Table S2; group-balanced scores in Appendix C (Table C.1).

### Point 7.2: Similarity thresholds

**What we did.**
- For same-leaf links, we report a sensitivity check at a lower SIFT threshold. The in-dataset predictions are scored again without test images that have a same-class match of 20 or more inliers in training or validation. Table 2 gives these strict scores.
- Between datasets, the checks found no pair at 20 or more inliers, and no near-duplicate at any rotation.
- We did not sweep the pHash and CLIP thresholds.

**Where.** Sections 3.2 and 5.1, Table 2.

### Point 7.3: ImageNet preprocessing

**What we did.** We report the normalisation mean and standard deviation, the resize and crop, and the pretrained checkpoint.

**Where.** Section 4.1, Supplementary Section S1.

### Point 7.4: Test monitoring during training

**What we did.** The collapse check used test predictions. We now state that it never triggered in the main runs. It only stopped failed runs and was never used to select a model or a round. All reported scores come from the last round, so a check on validation data would have left every reported number unchanged. In the new sensitivity runs, one run stopped on a non-finite training loss, which is a separate check that uses no test data.

**Where.** Section 4.4.

### Point 7.5: Per-class performance

**What we did.** We added LOCO per-class F1. Confusion matrices and per-class results for every run are in the released files.

**Where.** Supplementary Table S3.

### Point 7.6: Calibration

**What we did.** We report accuracy, mean top probability, ECE and Brier score for the LOCO models.

**Where.** Section 5.4, Appendix C (Table C.2).

### Point 7.7: Computational cost

**What we did.**
- We report optimiser steps: 239 local steps per round for every federated method and 237 steps per epoch for the centralised model.
- We report communication per round: 90.6 MB for FedAvg, 87.9 MB for FedBN and 179.9 MB for SCAFFOLD.

**Where.** Section 4.3.

### Point 7.8: Domain-generalisation discussion

See Point 5 for related work and Point 4.4 for domain-generalisation methods.

### Point 7.9: Single fixed data split

**What we did.**
- We repeated the single-dataset centralised baseline with 5-fold group-aware cross-validation. Each fold is the test set once, and no group is split between folds.
- The mean in-dataset macro-F1 was 0.782, against 0.797 on the fixed split. BD5 and Sethy scored lower under cross-validation (0.894 against 0.950, and 0.859 against 0.925). Dhan-Shomadhan scored higher (0.732 against 0.657).
- So the fixed split does not drive the in-dataset level, although single datasets move by up to 0.075.
- The FL results still use one fixed split. We varied the training seed but not the split, because repeating every federated run on five folds was beyond our compute budget.

**Where.** Section 5.1, Supplementary Table S4.

### Point 7.10: Dataset confounding and in-federation scores

**What we did.** We now say explicitly, when we discuss the limits of each client, that high in-federation scores may partly reflect dataset-specific cues rather than disease symptoms. The text already discusses the source confound in RiceLeafBD and the background differences, and it treats in-federation scores as possibly optimistic.

**Where.** Sections 3.3 and 6.4, Section 7 ("Dataset caveats").

---

## Requests in Section 9 of the review

| Priority | Request | Answered in |
|---|---|---|
| 1.1 | Cross-dataset duplicate checking | Point 3.3 |
| 1.2 | BN policy for unseen FedBN clients | Point 3.1 |
| 1.3 | Bias from unequal group sizes | Point 3.4 |
| 1.4 | BN aggregation implementation | Point 3.2 |
| 1.5 | Claim that appearance shift dominates | Point 3.5 |
| 1.6 | Missing citations and placeholders | Points 6.1, 6.2 and 6.3 |
| 1.7 | Code and reproducibility materials | Points 6.2 and 6.4 |
| 2.1 | More seeds | Point 4.1 |
| 2.2 | Group-balanced evaluation | Point 3.4 |
| 2.3 | Controlled label-shift and appearance-shift experiment | Point 3.5 |
| 2.4 | Stronger architecture or domain-generalisation baseline | Point 4.4 |
| 2.5 | Image-count versus group-count weighting | Point 3.6 |
| 2.6 | Per-class results and calibration | Points 7.5 and 7.6 |
| 3.1 | Related work | Point 5 |
| 3.2 | Scope of LOCO | Point 5 |
| 3.3 | Implementation details | Point 6.4 |
| 3.4 | Practical recommendations | Point 4.2 |
| 3.5 | AI declaration and dataset provenance | Points 6.3 and 6.5 |

## Summary table

| Point | Concern | Response | Where |
|---|---|---|---|
| 3.1 | FedBN on unseen clients | Claim narrowed; ensemble, nearest client and AdaBN do not beat the average | Sec. 5.3, 6.2; Table 5 |
| 3.2 | BN averaging as the cause | Softened; aggregation code given; pooled statistics do not help; own statistics recover 0.144 of 0.178 | Sec. 5.2, 6.1; Table 5; Supp. S1 |
| 3.3 | Cross-dataset leakage | Hash, rotation-aware pHash and CLIP, and SIFT checks: no shared image | Sec. 3.2 |
| 3.4 | Unequal group sizes | Group-balanced macro-F1; same conclusions; resampling explained | Sec. 4.7, 5.1 to 5.3; Table C.1; Supp. Table S2 |
| 3.5 | Appearance vs label shift | Softened; calibration and EM prior analysis; controlled shifts declined | Sec. 5.4, 6.3, 7; Table C.2 |
| 3.6 | Client weighting | Rerun with group weights; FedBN gain in federation holds; frozen BN ties FedAvg in LOCO; claims revised | Sec. 4.2, 5.5; Table 6 |
| 3.7 | Centralised vs FL control | Steps reported; matched masking stated as a limitation | Sec. 4.3, 6.4, 7 |
| 4.1 | Three seeds | Partly declined; small differences not treated as firm | Sec. 4.7, 5.5, 7 |
| 4.2 | Five datasets | Framing narrowed | Sec. 6.6, 7 |
| 4.3 | Chance level | Four chance baselines | Sec. 4.5; Supp. Table S1 |
| 4.4 | Stronger baselines | EfficientNet-B0, one seed; same pattern; one frozen BN run failed; DG baseline declined | Sec. 4.1, 5.5, 6.2, 7; Table 6 |
| 4.5 | Exploratory methods | Kept in an appendix; no conclusions drawn | Sec. 5.2; App. A |
| 5 | Literature positioning | LOCO scope clarified; new section on federated DG, personalised FL, label spaces and agricultural cross-domain work | Sec. 1, 2.5, 4.5 |
| 6.1 | Citations | All verified | References |
| 6.2 | Code availability | Release planned [AUTHOR: links] | Statement |
| 6.3 | AI declaration | [AUTHOR] | Declaration |
| 6.4 | Implementation details | Supplementary section | Supp. S1 |
| 6.5 | Dataset provenance | Versioned DOIs; licence as listed on the records | Sec. 3.1, 3.3; Table 1 |
| 7.1 | Group sizes | Added | Supp. Table S2 |
| 7.2 | Thresholds | Strict SIFT check at 20 inliers; no pHash or CLIP sweep | Sec. 3.2, 5.1; Table 2 |
| 7.3 | Preprocessing | Added | Sec. 4.1; Supp. S1 |
| 7.4 | Test monitoring | Clarified; never triggered or used for selection | Sec. 4.4 |
| 7.5 | Per-class results | Added | Supp. Table S3 |
| 7.6 | Calibration | ECE and Brier score added | Sec. 5.4; Table C.2 |
| 7.7 | Computational cost | Steps and communication added | Sec. 4.3 |
| 7.8 | DG discussion | See Points 5 and 4.4 | |
| 7.9 | Single split | 5-fold group-aware CV of the baseline: mean 0.782 against 0.797 | Sec. 5.1; Supp. Table S4 |
| 7.10 | Dataset confounding | Emphasised | Sec. 3.3, 6.4, 7 |
