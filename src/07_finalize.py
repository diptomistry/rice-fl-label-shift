"""Step 2 follow-up. Run after 05_process.py (which rebuilds processed/ from scratch). Safe to re-run.
1. record confirmed label decisions in outputs/label_map.json (03_labels.py rewrites that file, so re-run this after it)
2. add source_style to processed/splits/riceleafbd.csv (outputs/splits/ is never touched)
3. build processed_noBD5/ = processed/ minus bd5 images and bd5 split file
4. write both zips
No dataset is re-split: every split file is checked against outputs/splits/checksums.txt and row by row."""
import hashlib, json, re, shutil, zipfile
from pathlib import Path
import pandas as pd
from config import ROOT, OUT, DATASETS

P, N = ROOT / "processed", ROOT / "processed_noBD5"
sha = lambda f: hashlib.sha256(Path(f).read_bytes()).hexdigest()

# Filename styles in RiceLeafBD. Camera: realme "IMG20231027104502[_01].jpg", Samsung "20231027_082937.jpg".
STYLE_RE = {"facebook": r"^\d+_\d+_\d+_n\s*(\(\d+\))*\.(jpg|png)$", "camera": r"^(IMG\d{14}(_\d+)?|\d{8}_\d{6})\.jpg$"}
def source_style(path):
    fn = path.rsplit("/", 1)[-1]
    return next((k for k, rx in STYLE_RE.items() if re.match(rx, fn)), "other")


def main():
    # 0) source-of-truth splits unchanged
    for line in (OUT / "splits" / "checksums.txt").read_text().splitlines():
        h, name = line.split()
        assert sha(OUT / "splits" / name) == h, f"outputs/splits/{name} changed"
    print("outputs/splits: all 5 checksums match")

    # 1) decisions
    lm = json.loads((OUT / "label_map.json").read_text())
    ok = dict(status="approved", date="2026-12-15")
    lm["decisions_confirmed"] = [
        dict(dataset="sethy", original="Bacterialblight", mapped="BLB", **ok),
        dict(dataset="dhan_shomadhan", original="Rice Blast", mapped="Blast", **ok),
        dict(dataset="bd5", original="Blast", mapped="Blast", **ok),
        dict(dataset="sethy", original="Blast", mapped="Blast", **ok),
        dict(dataset="bd5", original="Normal_Leaf", mapped="Healthy", **ok),
        dict(dataset="dhan_shomadhan", original="Leaf Scaled", mapped="DROP", note="= leaf scald, not a target class", **ok),
        dict(item="label-conflict duplicate groups", mapped="DROP", n_groups=32, n_images=69,
             file="outputs/label_conflicts.csv", **ok)]
    for d in lm["decisions_confirmed"][:-1]:  # approved decisions must equal what the build used
        assert lm["datasets"][d["dataset"]]["map"][d["original"]] == d["mapped"], d
    c = pd.read_csv(OUT / "label_conflicts.csv"); assert (c.dup_group_id.nunique(), len(c)) == (32, 69)
    (OUT / "label_map.json").write_text(json.dumps(lm, indent=2, ensure_ascii=False))
    shutil.copy(OUT / "label_map.json", P / "label_map.json")

    # 2) source_style, then verify processed splits still equal outputs/splits row by row
    f = P / "splits" / "riceleafbd.csv"
    s = pd.read_csv(f, keep_default_na=False); s["source_style"] = s.source_path.map(source_style); s.to_csv(f, index=False)
    for d in DATASETS:
        a = pd.read_csv(OUT / "splits" / f"{d}.csv", keep_default_na=False).rename(columns={"relative_path": "source_path"})
        b = pd.read_csv(P / "splits" / f"{d}.csv", keep_default_na=False)
        assert a.equals(b[a.columns]), f"processed split differs from outputs/splits: {d}"
        assert all((P / r).is_file() for r in b.relative_path), d
    print("processed/splits: same images, labels and splits as outputs/splits; all image files present")

    # 3) no-BD5 copy
    def checksums(root, keys):
        (root / "splits" / "checksums.txt").write_text("".join(f"{sha(root/'splits'/f'{d}.csv')}  {d}.csv\n" for d in keys))
    keep = [d for d in DATASETS if d != "bd5"]
    checksums(P, DATASETS)
    if N.exists(): shutil.rmtree(N)
    skip = {P / "images" / "bd5", P / "splits" / "bd5.csv"}
    shutil.copytree(P, N, ignore=lambda d, names: [n for n in names if Path(d) / n in skip or n == ".DS_Store"])
    checksums(N, keep)
    for d in keep: assert sha(N / "splits" / f"{d}.csv") == sha(P / "splits" / f"{d}.csv")
    files = lambda r: {str(p.relative_to(r)) for p in r.rglob("*") if p.is_file() and p.name != ".DS_Store"}
    gone = files(P) - files(N)
    assert files(N) <= files(P) and all(g.startswith("images/bd5/") or g == "splits/bd5.csv" for g in gone)
    print(f"processed_noBD5: {len(gone)} files removed (bd5 images + bd5.csv); 4 split files identical to processed/")

    # 4) zips
    for root in (P, N):
        z = ROOT / f"{root.name}.zip"; z.unlink(missing_ok=True)
        with zipfile.ZipFile(z, "w", zipfile.ZIP_STORED) as zf:
            for p in sorted(root.rglob("*")):
                if p.is_file() and p.name != ".DS_Store":  # fixed timestamp -> reproducible sha256
                    zi = zipfile.ZipInfo(str(p.relative_to(ROOT)), (2026, 12, 15, 0, 0, 0)); zi.external_attr = 0o644 << 16
                    zf.writestr(zi, p.read_bytes())
        with zipfile.ZipFile(z) as zf:
            assert zf.testzip() is None; n = sum(x.endswith(".jpg") for x in zf.namelist())
        print(f"{z.name}: {z.stat().st_size} bytes ({z.stat().st_size/1e6:.1f} MB), {n} images, sha256 {sha(z)}")


if __name__ == "__main__":
    main()
