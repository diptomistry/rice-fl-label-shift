# Reframe draft: local normalisation under heterogeneous FL, rice disease as the case study

Status: draft for review, not applied to `main.tex`. All numbers are the ones already in the paper, with the same sources. Text marked **[PENDING: …]** depends on the MixStyle and EfficientNet-B0 seed runs and must not be filled before those results exist.

What changes: the paper now leads with a general question about federated learning (FL) with batch normalisation (BN), and rice disease becomes the test bed. The results, sections and tables stay as they are.

Possible title (optional):
> Local normalisation helps participants, not newcomers: a leakage-controlled study of federated learning across heterogeneous datasets, with rice leaf disease as a case study

---

## 1. Introduction: new opening (replaces the first two paragraphs)

Federated learning (FL) lets several data holders train one model without sharing their data \citep{mcmahan2017communication,li2020challenges}.
In practice, each holder often brings a whole dataset collected with its own cameras, settings and labelling choices.
We call this setting dataset-as-client FL.
Its clients differ in how their images look and in which classes they contain.

Batch normalisation (BN) is where these differences meet the model.
A BN layer rescales activations with running statistics computed from training batches, then applies a learned scale and shift.
FedAvg averages these statistics across clients, so every client is tested with one shared normalisation \citep{mcmahan2017communication}.
FedBN keeps BN on each client, so each participant gets a normalisation fitted to its own data \citep{li2021fedbn}.
FedBN and related local-normalisation methods are a standard answer to feature shift between clients.

Local normalisation has a built-in asymmetry.
It adapts the model to each participant, but a new holder who joins after training has no local BN state.
The benefit for participants may therefore not carry over to newcomers.
Most FL studies test only the clients that trained the model, so this asymmetry is rarely measured.

We test it in one demanding domain: rice leaf disease recognition from five public datasets.
These datasets differ strongly in background, capture setup and class list, and they contain much hidden leakage.
A model that works only on its own collection is of limited use to a farmer or an extension service elsewhere.
Rice disease recognition is therefore both a useful application and a hard test of the asymmetry.

*(The paragraphs on covariate and label shift, the two evaluations and data leakage follow as now, shortened where they repeat the new opening.)*

## 2. Contribution list (replaces the current five items)

We make four contributions.

1. **A participant and newcomer asymmetry of local normalisation.**
   Inside the federation, FedBN scores 0.846 against 0.668 for FedAvg (three-seed means).
   On a held-out dataset, FedBN with client-averaged BN states gives no gain over FedAvg (0.380 against 0.379).
   The pattern holds with group-based client weights and with EfficientNet-B0 **[PENDING: "over three seeds" for EfficientNet-B0 only if seeds 1 and 2 confirm it; otherwise keep "one seed"]** (Sections 5.2, 5.3 and 5.5).

2. **The mechanism behind the asymmetry.**
   Testing the trained FedAvg model with each client's own BN statistics recovers 0.144 of its 0.178 deficit to FedBN, with every weight unchanged.
   Pooling the statistics correctly does not help, so the deficit comes from sharing one set of statistics.
   A newcomer has no such statistics.
   Averaged client states, an ensemble over client states and the nearest client state all fail to help, and AdaBN lowers scores (Sections 5.2, 5.3 and 5.4).

3. **An evaluation protocol for dataset-as-client FL.**
   We pair in-federation tests with leave-one-client-out (LOCO) tests on group-aware, leakage-controlled splits.
   The two evaluations rank the methods differently, so reporting only one can mislead (Sections 4 and 6.6).
   **[PENDING: one sentence on MixStyle, for example whether mixing feature statistics during FL training changes the LOCO result. Add only after the run.]**

4. **A leakage-controlled rice disease benchmark.**
   We release a pipeline that removes exact copies, rotated copies, burst shots and same-leaf photographs.
   Without rotation-aware matching, 715 of 717 Sethy test images had a rotated or flipped copy in training.
   After leakage control, a centralised model reaches a macro-F1 of 0.797 within a dataset but 0.337 on an unseen dataset (Sections 3 and 5.1).

Notes on the list:
- The old item 4 (AdaBN and EM) is folded into item 2 (AdaBN) and kept in Section 5.4 (EM and the oracle label set).
- "Five datasets, one domain" must stay visible. The limitations section already says so; the new opening should not claim more than one domain.

## 3. Conclusion (replaces the current paragraph)

Local normalisation is a common answer to feature shift in FL, and we asked whom it helps.
In a leakage-controlled study with five public rice leaf disease datasets, it helped the participants but not the newcomers.
Inside the federation, keeping BN local closed most of the FedAvg deficit, and post-hoc tests traced that deficit to one shared set of BN statistics.
On a dataset that took no part in training, the averaged FedBN states gave no gain over FedAvg.
Centralised training was no better there, and AdaBN and EM prior correction lowered scores.
The pattern held with a second backbone and a second client weighting.
**[PENDING: one sentence on MixStyle and on the EfficientNet-B0 seeds.]**
For FL across institutions, farms or datasets, these results argue for testing on held-out clients as well as participants.
They also suggest that methods for newcomers should not rely on a local BN state the newcomer does not have.
Our evidence comes from one domain, one main backbone and five clients.
Tests in other domains with dataset-level clients would show how general the asymmetry is.

---

## Checks done on this draft

- Every number above is already in the paper: 0.846 and 0.668 (T3), 0.380 and 0.379 (T4), 0.144 and 0.178 (Table 6), 715 of 717 (Section 3.2), 0.797 and 0.337 (Table 2).
- No en or em dashes. The paper's banned-word list was checked, and none of those words appear in the draft text.
- Sentence lengths are under 30 words. Most are 15 to 22.
- The claims stay within the existing results. "General" is framed as a question the case study tests, not as a proven law.
