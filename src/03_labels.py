"""Task 3: label harmonization -> outputs/label_map.json, outputs/class_matrix.md, outputs/manifest_final.csv"""
import json
import pandas as pd
from config import OUT, DATASETS, TARGET_CLASSES

# (dataset, original folder name) -> target class or "DROP". Keys use the folder names exactly as on disk
# (after .strip()). Datasets are keyed by DOI in the json output.
MAP = {
    "riceleafbd": {"Bacterial Leaf Blight": "BLB", "Brown Spot": "BrownSpot", "Healthy Leaf": "Healthy",
                   "Tungro Virus": "Tungro"},
    "dhan_shomadhan": {"Browon Spot": "BrownSpot", "Brown Spot": "BrownSpot", "Rice Blast": "Blast",
                       "Rice Turgro": "Tungro", "Rice Tungro": "Tungro", "Sheath Blight": "SheathBlight",
                       "Shath Blight": "SheathBlight", "Leaf Scaled": "DROP"},
    "bd5": {"Blast": "Blast", "Normal_Leaf": "Healthy", "Sheath_Blight": "SheathBlight", "Tungro": "Tungro",
            "Narrow_Brown_Spot": "DROP"},
    "hasan_bf": {"Bacterial Leaf Blight": "BLB", "Brown Spot": "BrownSpot", "Healthy Rice Leaf": "Healthy",
                 "Leaf Blast": "Blast", "Sheath Blight": "SheathBlight", "Leaf scald": "DROP",
                 "Narrow Brown Leaf Spot": "DROP", "Rice Hispa": "DROP"},
    "sethy": {"Bacterialblight": "BLB", "Blast": "Blast", "Brownspot": "BrownSpot", "Tungro": "Tungro"},
}
# Ambiguous mappings: per protocol these would default to DROP. None of the folder names met that bar
# (no bare "Blight", no "Neck Blast"); the items below were mapped and are listed for confirmation.
CONFIRM = [
    ("sethy", "Bacterialblight", "BLB", "'Bacterial blight' taken as bacterial leaf blight (Xanthomonas oryzae pv. oryzae)."),
    ("dhan_shomadhan", "Rice Blast", "Blast", "Organ not stated; all sampled images are leaves -> treated as leaf blast."),
    ("bd5", "Blast", "Blast", "Organ not stated; dataset is leaf images -> leaf blast."),
    ("sethy", "Blast", "Blast", "Organ not stated; dataset is leaf images -> leaf blast."),
    ("bd5", "Normal_Leaf", "Healthy", "'Normal' taken as healthy."),
    ("dhan_shomadhan", "Leaf Scaled", "DROP", "'Leaf Scaled' taken as leaf scald (not a target class)."),
]

man = pd.read_csv(OUT / "manifest_dedup.csv")
man["original_class"] = man.original_class.str.strip()
unmapped = set()
def m(r):
    v = MAP[r.dataset].get(r.original_class)
    if v is None: unmapped.add((r.dataset, r.original_class))
    return v
man["mapped_class"] = man.apply(m, axis=1)
assert not unmapped, f"unmapped folders: {unmapped}"
assert set(man.mapped_class) <= set(TARGET_CLASSES) | {"DROP"}

json.dump({"target_classes": TARGET_CLASSES,
           "datasets": {k: {"doi": DATASETS[k]["doi"], "map": MAP[k]} for k in MAP},
           "confirm_list": [dict(dataset=a, original=b, mapped=c, note=d) for a, b, c, d in CONFIRM]},
          open(OUT / "label_map.json", "w"), indent=2)

# Label-conflict rule (flagged for user decision; default = DROP): any duplicate group (exact or near,
# within one dataset) whose members carry >1 ORIGINAL class label is dropped entirely, because keeping
# "the first copy" would assign an arbitrary label.
ncls = man.groupby("dup_group_id").original_class.transform("nunique")
man["label_conflict"] = ncls > 1
conf = man[man.label_conflict].sort_values(["dataset", "dup_group_id", "relative_path"])
conf[["dataset", "dup_group_id", "original_class", "relative_path", "sha256"]].to_csv(OUT / "label_conflicts.csv", index=False)
print("label-conflict groups:", conf.dup_group_id.nunique(), "images:", len(conf))
print(conf.groupby("dataset").original_class.value_counts().to_string())

final = man[man.keep & (man.mapped_class != "DROP") & ~man.label_conflict].copy()
final.to_csv(OUT / "manifest_final.csv", index=False)

L = ["# Label harmonization and class matrix", "",
     "## Mapping table (raw counts before dedup; `kept` = after exact-dup removal)", "",
     "| dataset | DOI | original class | mapped class | images (raw) | kept after exact dedup |", "|---|---|---|---|---|---|"]
g = man.groupby(["dataset", "original_class", "mapped_class"]).agg(raw=("keep", "size"), kept=("keep", "sum")).reset_index()
for r in g.itertuples():
    L.append(f"| {r.dataset} | {DATASETS[r.dataset]['doi']} | {r.original_class} | {r.mapped_class} | {r.raw} | {r.kept} |")
L += ["", "## Mapped but please confirm (NEEDS MY DECISION)", ""]
L += [f"- **{a} / '{b}' → {c}**: {d}" for a, b, c, d in CONFIRM]
L += [f"- **Label-conflict duplicate groups dropped (default DROP)**: {conf.dup_group_id.nunique()} groups / "
      f"{len(conf)} images where identical or near-identical images carry different original labels "
      f"(see outputs/label_conflicts.csv). By dataset/original label: "
      + "; ".join(f"{d}/{c}: {n}" for (d, c), n in conf.groupby(['dataset', 'original_class']).size().items())]
L += ["", "## Final matrix (after exact-dup removal within dataset, label-conflict removal, and DROP)", ""]
mat = final.pivot_table(index="dataset", columns="mapped_class", values="sha256", aggfunc="count", fill_value=0)
mat = mat.reindex(columns=TARGET_CLASSES, fill_value=0).reindex(list(DATASETS))
mat["Total"] = mat.sum(1)
L.append("| dataset | " + " | ".join(mat.columns) + " |"); L.append("|---" * (len(mat.columns) + 1) + "|")
for k, r in mat.iterrows():
    L.append(f"| {k} | " + " | ".join(str(int(v)) for v in r.values) + " |")
tot = mat.sum(0); L.append("| **Total** | " + " | ".join(str(int(v)) for v in tot.values) + " |")
if "dhan_shomadhan" in set(final.dataset):
    L += ["", "Dhan-Shomadhan by background:", ""]
    sub = final[final.dataset == "dhan_shomadhan"].pivot_table(index="background", columns="mapped_class",
                                                                 values="sha256", aggfunc="count", fill_value=0)
    L.append(sub.to_markdown())
(OUT / "class_matrix.md").write_text("\n".join(L) + "\n")
print("\n".join(L))
