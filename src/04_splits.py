"""Task 4: per-dataset 70/15/15 splits, stratified by mapped class, group-aware (group_id from 03b_groups.py,
10 s window, never crosses splits; it contains every dup_group_id whole). Seed 0. -> outputs/splits/<dataset>.csv + checksums.txt"""
import hashlib, json
import numpy as np, pandas as pd
from sklearn.model_selection import StratifiedGroupKFold
from config import OUT, DATASETS, SEED

df = pd.read_csv(OUT / "manifest_final.csv")
df["background"] = df.background.fillna("")
df["split"] = ""
grp = pd.read_csv(OUT / "groups_10s.csv")
assert grp.sha256.tolist() == df.sha256.tolist() and grp.relative_path.tolist() == df.relative_path.tolist()
assert json.loads((OUT / "group_report_10s.json").read_text())["gates"] == [], "group gate tripped"
df["group_id"] = grp.group_id
rng = np.random.default_rng(SEED)

# 1) groups that span >1 dataset (after dedup/drop): one global split per group, drawn 70/15/15
multi = df.groupby("dup_group_id").dataset.nunique()
cross_groups = sorted(multi[multi > 1].index)
for g in cross_groups:
    df.loc[df.dup_group_id == g, "split"] = rng.choice(["train", "val", "test"], p=[.7, .15, .15])
print("cross-dataset groups pre-assigned:", len(cross_groups))

# 2) remaining groups: StratifiedGroupKFold with 20 folds -> 14 train / 3 val / 3 test folds
FOLD2SPLIT = ["train"] * 14 + ["val"] * 3 + ["test"] * 3
for d in DATASETS:
    sub = df[(df.dataset == d) & (df.split == "")]
    sgkf = StratifiedGroupKFold(n_splits=20, shuffle=True, random_state=SEED)
    for k, (_, te) in enumerate(sgkf.split(sub, sub.mapped_class, groups=sub.group_id)):
        df.loc[sub.index[te], "split"] = FOLD2SPLIT[k]

assert (df.split != "").all()
viol = pd.concat([df.groupby(k).split.nunique() for k in ("group_id", "dup_group_id")])
assert (viol == 1).all(), f"groups crossing splits: {list(viol[viol > 1].index)[:10]}"

cols = ["relative_path", "dataset", "mapped_class", "split", "group_id", "dup_group_id", "background", "sha256"]
sd = OUT / "splits"; sd.mkdir(exist_ok=True)
lines = []
for d in DATASETS:
    f = sd / f"{d}.csv"
    df[df.dataset == d][cols].sort_values("relative_path").to_csv(f, index=False)
    lines.append(f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {f.name}")
(sd / "checksums.txt").write_text("\n".join(lines) + "\n")
tab = df.pivot_table(index=["dataset", "mapped_class"], columns="split", values="sha256", aggfunc="count", fill_value=0)
tab = tab[["train", "val", "test"]]; tab["frac_train"] = (tab.train / tab.sum(1)).round(3)
print(tab.to_string())
print(df.groupby("dataset").split.value_counts(normalize=True).round(3).unstack().to_string())
