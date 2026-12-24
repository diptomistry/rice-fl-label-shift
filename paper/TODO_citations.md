# Citations: status after the mock-review revision (2026-12-20)

All twelve `\cite{TODO-...}` keys are now replaced with entries checked against a primary record. `main.tex` has no TODO citation left.
Each entry in `refs.bib` names the record it was checked against in a comment above it:

- **XR**: Crossref REST API record for the DOI.
- **ARX**: arXiv API record (title, authors, comment field).
- **MAPI**: Mendeley Data public API record. The responses are saved in `rice_fl/outputs/mendeley_metadata/`.
- **PMLR**: proceedings.mlr.press landing page.
- **Title page**: the thesis PDF itself.

## Replaced keys

| Old key | New key | Checked against |
|---|---|---|
| `TODO-hasan-dataset` | `hasan2023dataset` | MAPI hx6f852hw4 v2. Authors: Mehedi Hasan, Sonia Khatun, Md. Abu Raihan, Abdul Hasib Uddin. Published 2023-11-27. CC BY 4.0. |
| `TODO-aggarwal2023agronomy` | `aggarwal2023agronomy` | XR 10.3390/agronomy13102483. The abstract says the authors "compiled an unbalanced dataset" of 5,932 images and split it IID and non-IID, which matches the sentence in Section 2.2. |
| `TODO-fedxcrop2026` | `saini2026fedxcrop` | ARX 2611.06221 (Saini, P). The abstract confirms FedAvg vs FedProx, Dirichlet label skew, PlantVillage and MobileNetV2. |
| `TODO-wu2018groupnorm` | `wu2018group` | XR 10.1007/978-3-030-01261-8_1 (ECCV 2018, LNCS 11217, pp. 3 to 19) |
| `TODO-labelshift-tta` | `park2023label`, `vianna2024channel` | XR 10.1109/ICCV51070.2023.01505 (ICCV 2023, pp. 16375 to 16385). ARX 2402.04958 (its comment field says it was accepted at CoLLAs 2024). |
| `TODO-saerens2002` | `saerens2002adjusting` | XR 10.1162/089976602753284446 |
| `TODO-phash` | `zauner2010implementation` | Title page of the thesis PDF: Diplomarbeit, Fachhochschul-Masterstudiengang Sichere Informationssysteme, Hagenberg, July 2010 |
| `TODO-clip` | `radford2021learning` | PMLR v139 radford21a (pp. 8748 to 8763) and ARX 2103.00020 (author list) |
| `TODO-sift` | `lowe2004distinctive` | XR 10.1023/B:VISI.0000029664.99615.94 |
| `TODO-ransac` | `fischler1981random` | XR 10.1145/358669.358692 |
| `TODO-imagenet` | `deng2009imagenet` | XR 10.1109/CVPR.2009.5206848 |
| `TODO-cosine` | `loshchilov2017sgdr` | ARX 1608.03983 (its comment field says "ICLR 2017 conference paper") |
| `TODO-efron-bootstrap` | `efron1993introduction` | XR 10.1007/978-1-4899-4541-9 (Springer US record, issued 1993). Crossref also has a CRC record, 10.1201/9780429246593, dated 1994; we cite the 1993 record. |

## Entries corrected

- **`li2021fedbn`**: changed from "arXiv preprint" to ICLR 2021. ARX 2102.07623 says "Accepted at ICLR 2021". Full author names come from arXiv.
- **`rimi2025riceleafbd`**: the authors are now Sadia Afrin Rimi and Md Jalal Uddin Chowdhury, as in MAPI kx9rx8p2mz v1. Paul's reference list gave six authors; the Mendeley record has only these two.
- **`sethy2020data`**: the year is now 2024. MAPI says version 2 (the one we used) was published 2024-07-18; version 1 was 2020-07-18. The BibTeX key is unchanged.
- **`islam2026bd5`**: the author list was confirmed against MAPI.
- **Licences**: MAPI gives CC BY 4.0 for all five dataset records. The licence TODO in `main.tex` has been removed.

## Still not verified (left as they are)

- **ICLR proceedings pages**: there are no page numbers for FedBN or SGDR. ICLR has no paged proceedings, so BibTeX warns "empty pages"; this is expected.
- **Vianna et al. 2024**: CoLLAs 2024 acceptance rests on the arXiv comment only. I did not find a PMLR volume entry, so it is cited as CoLLAs 2024 plus the arXiv id.
- **Author first names**: entries whose sources give only initials (FedAvg, FedProx, SCAFFOLD, Flower, MobileNetV2, `aggarwal2024resource`) still use initials.
- **SSRN 5117780** (Chorney et al., conference version): still not opened, and not cited.
- **Other rice FL papers** (for example LCSNet FedPerGC, CEA 2026): not verified and not cited. Reviewers may expect them.
