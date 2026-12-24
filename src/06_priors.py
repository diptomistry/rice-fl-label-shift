"""Task 6: class priors (train split) over 6 classes, pairwise TV distance, TV to pooled prior.
06_priors.py -> outputs/priors.md ; 06_priors.py --exclude bd5 --out priors_noBD5.md -> without BD5.
v3: --splits splits_v3 --out v3/priors_v3.md"""
import argparse
import pandas as pd
from config import OUT, DATASETS, TARGET_CLASSES

ap = argparse.ArgumentParser()
ap.add_argument("--exclude", nargs="*", default=[]); ap.add_argument("--out", default="priors.md"); ap.add_argument("--splits", default="splits")
a = ap.parse_args()
assert set(a.exclude) <= set(DATASETS), a.exclude
DATASETS = [d for d in DATASETS if d not in a.exclude]

tr = pd.concat([pd.read_csv(OUT / a.splits / f"{d}.csv") for d in DATASETS])
tr = tr[tr.split == "train"]
cnt = tr.pivot_table(index="dataset", columns="mapped_class", values="sha256", aggfunc="count", fill_value=0)
cnt = cnt.reindex(columns=TARGET_CLASSES, fill_value=0).reindex(list(DATASETS))
P = cnt.div(cnt.sum(1), axis=0)
pooled = cnt.sum(0) / cnt.values.sum()
tv = lambda a, b: 0.5 * abs(a - b).sum()
TV = pd.DataFrame([[tv(P.loc[a], P.loc[b]) for b in P.index] for a in P.index], index=P.index, columns=P.index)
L = ["# Label priors (train split, after dedup + label mapping)", "",
     *([f"Excluded datasets: {', '.join(a.exclude)}", ""] if a.exclude else []),
     "## Train counts", "", cnt.assign(Total=cnt.sum(1)).to_markdown(), "",
     "## Class-prior vectors", "", P.round(4).to_markdown(), "",
     f"Pooled prior: " + ", ".join(f"{c}={pooled[c]:.4f}" for c in TARGET_CLASSES), "",
     "## Pairwise total-variation distance  TV(p,q) = ½ Σ|p−q|", "", TV.round(4).to_markdown(), "",
     "## TV distance to pooled prior", "",
     pd.Series({d: tv(P.loc[d], pooled) for d in P.index}, name="TV_to_pooled").round(4).to_markdown(), ""]
(OUT / a.out).write_text("\n".join(L)); print("\n".join(L))
