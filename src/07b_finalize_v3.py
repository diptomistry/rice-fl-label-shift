"""Build processed_v3/ and processed_v3_noBD5/ + zips from processed/ images and outputs/splits_v3. processed/ is only read."""
import hashlib, shutil, zipfile
from pathlib import Path
import pandas as pd
from config import ROOT, OUT, DATASETS
sha = lambda f: hashlib.sha256(Path(f).read_bytes()).hexdigest(); P = ROOT / "processed"; SP = OUT / "splits_v3"
for line in (SP / "checksums.txt").read_text().splitlines(): h, n = line.split(); assert sha(SP / n) == h, n
for name, keys in (("processed_v3", list(DATASETS)), ("processed_v3_noBD5", [d for d in DATASETS if d != "bd5"])):
    R = ROOT / name
    if R.exists(): shutil.rmtree(R)
    (R / "splits").mkdir(parents=True); ck = []
    for d in keys:
        old = pd.read_csv(P / "splits" / f"{d}.csv", keep_default_na=False); new = pd.read_csv(SP / f"{d}.csv", keep_default_na=False).set_index("sha256")
        assert set(old.sha256) == set(new.index) and (old.mapped_class.values == new.loc[old.sha256].mapped_class.values).all()
        old["split"] = new.loc[old.sha256].split.values; old["group_id"] = new.loc[old.sha256].group_id.values
        old.to_csv(R / "splits" / f"{d}.csv", index=False); ck.append(f"{sha(R / 'splits' / f'{d}.csv')}  {d}.csv")
        shutil.copytree(P / "images" / d, R / "images" / d); assert all((R / x).is_file() for x in old.relative_path)
    (R / "splits" / "checksums.txt").write_text("\n".join(ck) + "\n")
    for f in ("label_map.json", "data_manifest.csv", "class_matrix.md"): shutil.copy(P / f, R / f)
    z = ROOT / f"{name}.zip"; z.unlink(missing_ok=True)
    with zipfile.ZipFile(z, "w", zipfile.ZIP_STORED) as zf:
        for p in sorted(R.rglob("*")):
            if p.is_file() and p.name != ".DS_Store":
                zi = zipfile.ZipInfo(str(p.relative_to(ROOT)), (2026, 12, 16, 0, 0, 0)); zi.external_attr = 0o644 << 16; zf.writestr(zi, p.read_bytes())
    with zipfile.ZipFile(z) as zf: assert zf.testzip() is None; n = sum(x.endswith(".jpg") for x in zf.namelist())
    print(f"{z.name}: {z.stat().st_size} bytes, {n} images, sha256 {sha(z)}")
