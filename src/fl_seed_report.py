#!/usr/bin/env python
"""Combine fl_sim.py runs of several training seeds.

Usage: python fl_seed_report.py [--runs <folder> ...] [--out <folder>]
Each folder is searched for results_fl.csv (with fl_preds/ beside it) at any depth, so an unpacked Kaggle output can be given
as it is; dry_run folders are skipped. Without --runs, the v3 federated and centralised runs listed in RUNS are used, those
that exist (central seeds 1 and 2 once results/fl_v3_central_seeds/ is there). A run found twice must have the same scores.

Written to --out:
  seed_report.md    tables: mean ± sd over seeds, and paired differences between methods
  seed_scores.csv   mean, sd (n-1) and the score of every seed, per setting / method / test set / label variant
  seed_pairs.csv    one row per comparison / test set / label variant: the difference of each seed, its mean and sd, and the
                    paired bootstrap CI of each seed
Definitions
- Seed-level difference: method A minus method B trained with the same seed. Only seeds that both methods have are used.
- sd is the spread over training seeds. It does not include the uncertainty from the limited number of test groups.
- The bootstrap CI (1,000 resamples of test groups, label_shift.boot_f1) is that second uncertainty, for one seed at a time.
  Both methods, and all seeds, get the same resamples. Datasets are resampled independently of each other.
- MEAN = mean over clients (in federation) or over held-out datasets (LOCO). It exists only for seeds with all test sets.
- A collapsed run counts with the score of the round where it stopped and is listed. An aborted run has no score and is listed.
"""
import argparse, json
from pathlib import Path
import numpy as np, pandas as pd
from sklearn.metrics import f1_score
from label_shift import VARIANTS, boot_f1, ci

RUNS = ["results/fl_v3_infed", "results/fl_v3_loco", "results/fl_out_central", "results/fl_v3_central_seeds", "results/fl_out_rice-seeds-infed",
        "results/fl_out_loco_s1", "results/fl_out_seeds_loco_s2"]   # relative to rice_fl/
C = ["Healthy", "BLB", "BrownSpot", "Blast", "Tungro", "SheathBlight"]; X = {c: i for i, c in enumerate(C)}
D = ["bd5", "dhan_shomadhan", "hasan_bf", "riceleafbd", "sethy"]
SAME = ["model", "weight", "lr", "clip", "rounds", "excluded", "lodo_test"]   # must be equal within a setting
PAIRS = dict(infed=[("fedbn", "fedavg"), ("fedavg_frozenbn", "fedavg"), ("fedbn", "fedavg_frozenbn"), ("local", "fedbn"), ("local", "fedavg_frozenbn"), ("local", "fedavg"),
                    ("central", "local"), ("central", "fedbn"), ("central", "fedavg_frozenbn"), ("central", "fedavg"), ("central (AdaBN)", "central"),
                    ("fedavg_mixstyle", "fedavg"), ("fedbn", "fedavg_mixstyle")],
             loco=[("fedbn", "fedavg"), ("fedavg_frozenbn", "fedavg"), ("fedavg_frozenbn", "fedbn"), ("central", "fedavg"), ("central", "fedbn"), ("central", "fedavg_frozenbn"),
                   ("fedavg (AdaBN)", "fedavg"), ("fedbn (AdaBN)", "fedbn"), ("fedavg_frozenbn (AdaBN)", "fedavg_frozenbn"), ("central (AdaBN)", "central"),
                   ("fedavg_mixstyle", "fedavg"), ("fedavg_mixstyle", "fedbn"), ("fedavg_mixstyle", "fedavg_frozenbn"), ("fedavg_mixstyle (AdaBN)", "fedavg_mixstyle")])


def find(paths):
    """Folders holding results_fl.csv, at any depth below the given paths, without dry runs."""
    out = []
    for p in map(Path, paths):
        f = sorted(x.parent for x in p.rglob("results_fl.csv") if "dry_run" not in x.parts) if p.is_dir() else []
        assert f, f"no results_fl.csv in {p}"; out += f
    return out


def load(dirs):
    """All result rows, with the folder of each run. Repeated runs are checked and kept once."""
    out, seen = [], {}
    for d in find(dirs):
        r = pd.read_csv(d / "results_fl.csv", keep_default_na=False)
        for rid, q in r.groupby("run_id", sort=False):
            key = q[["test_set", "bn", "variant", "macro_F1"]].astype(str).apply("|".join, axis=1).tolist()
            if rid in seen: assert seen[rid] == key, f"{rid} is in two folders with different scores"; continue
            seen[rid] = key; out.append(q.assign(dir=str(d)))
    r = pd.concat(out, ignore_index=True)
    r["name"] = r.method + r.mu.map(lambda m: f" mu={m}" if m != "" else "") + r.norm.map(lambda n: "+gn" if n == "gn" else "") + r.bn.map(lambda b: " (AdaBN)" if b == "adabn" else "")
    for s, q in r.groupby("setting"):
        for c in SAME: assert q[c].astype(str).nunique() == 1, f"{s}: runs with different {c}: {sorted(q[c].astype(str).unique())}"
    return r


def collect(r):
    """scores[setting, name, variant, test_set, seed] and boot[same key], plus the MEAN over complete sets of test sets."""
    S, B, truth = {}, {}, {}
    for q in r[(r.status != "aborted") & (r.test_set != "MEAN")].itertuples():
        p = pd.read_csv(Path(q.dir) / "fl_preds" / f"{q.run_id}__{q.test_set}__{q.bn}.csv").sort_values("relative_path", ignore_index=True)
        t = truth.setdefault((q.setting, q.test_set), p[["relative_path", "group_id", "mapped_class"]]); assert t.equals(p[t.columns]), f"{q.run_id}: other test images than the other runs"
        scored = sorted(X[c] for c in json.loads(q.per_class_F1)); k = np.isin(p.mapped_class.map(X), scored)
        y, yp = p.mapped_class.map(X).to_numpy()[k], p["pred_" + q.variant].map(X).to_numpy()[k]
        f = f1_score(y, yp, labels=scored, average="macro", zero_division=0); assert abs(f - float(q.macro_F1)) < 1e-6, f"{q.run_id} {q.test_set}: score does not match the predictions"
        key = (q.setting, q.name, q.variant, q.test_set, int(q.seed)); assert key not in S, f"two runs for {key}"
        S[key] = f; B[key] = boot_f1(y, {0: yp}, p.group_id.to_numpy()[k], scored, len(C), seed=1 + D.index(q.test_set))[0]
    for s, n, v, seed in sorted({(k[0], k[1], k[2], k[4]) for k in S}):
        sets = sorted({k[3] for k in S if k[0] == s and k[3] != "MEAN"}); keys = [(s, n, v, d, seed) for d in sets]
        if all(k in S for k in keys): S[s, n, v, "MEAN", seed] = float(np.mean([S[k] for k in keys])); B[s, n, v, "MEAN", seed] = np.mean([B[k] for k in keys], axis=0)
    return S, B


def sd(x): return float(np.std(x, ddof=1)) if len(x) > 1 else float("nan")


def report(dirs, out):
    out = Path(out); out.mkdir(parents=True, exist_ok=True); r = load(dirs); S, B = collect(r); rows, prow = [], []; names = list(dict.fromkeys(r["name"]))
    u = r.drop_duplicates("run_id"); sets = {s: [d for d in D if any(k[0] == s and k[3] == d for k in S)] + ["MEAN"] for s in ("infed", "loco")}
    for s in sets:
        for n in names:
            for v in VARIANTS:
                for d in sets[s]:
                    x = {k[4]: S[k] for k in S if k[:4] == (s, n, v, d)}
                    if x: rows.append(dict(setting=s, method=n, variant=v, test_set=d, n_seeds=len(x), mean=np.mean(list(x.values())), sd=sd(list(x.values())), seeds=" ".join(map(str, sorted(x))), scores=" ".join(f"{x[k]:.4f}" for k in sorted(x))))
        for a, b in PAIRS[s]:
            for v in VARIANTS:
                for d in sets[s]:
                    sh = sorted({k[4] for k in S if k[:4] == (s, a, v, d)} & {k[4] for k in S if k[:4] == (s, b, v, d)})
                    if not sh: continue
                    df = [S[s, a, v, d, k] - S[s, b, v, d, k] for k in sh]; cis = [ci(B[s, a, v, d, k] - B[s, b, v, d, k]) for k in sh]
                    prow.append(dict(setting=s, A=a, B=b, variant=v, test_set=d, n_seeds=len(sh), diff_mean=np.mean(df), diff_sd=sd(df), seeds_A_higher=sum(x > 0 for x in df), seeds_ci_above_0=sum(lo > 0 for lo, _ in cis), seeds_ci_below_0=sum(hi < 0 for _, hi in cis), seeds=" ".join(map(str, sh)), diffs=" ".join(f"{x:+.4f}" for x in df), boot_ci95=" ".join(f"[{lo:+.4f},{hi:+.4f}]" for lo, hi in cis)))
    T, P = pd.DataFrame(rows), pd.DataFrame(prow); T.to_csv(out / "seed_scores.csv", index=False); P.to_csv(out / "seed_pairs.csv", index=False)

    pm = lambda m, s_, n, sign="": f"{m:{sign}.3f} ± {s_:.3f}" if n > 1 else f"{m:{sign}.3f}"
    L = ["# Federated results over training seeds", "", "v3 split. Macro-F1 after the last round. `±` is the standard deviation over training seeds (n-1); a value without `±` has one seed.", "Differences are A minus B with the same seed. The CI is the paired bootstrap over test groups for one seed at a time.", "", "Folders: " + ", ".join(f"`{d}`" for d in find(dirs)), ""]
    want = sorted(u.seed.astype(int).unique()); miss = []
    for (s, n, h), q in r.groupby(["setting", "name", "holdout"]):
        g = sorted(set(want) - set(q.seed.astype(int)))
        if g and " (AdaBN)" not in n: miss.append(f"{s} {n}{' held out ' + h if h else ''}: no seed {', '.join(map(str, g))}")
    bad = u[u.status != "finished"]
    if len(bad): L += ["**Runs that did not finish normally:**", ""] + [f"- {x.run_id}: {x.status}. {x.reason}" for x in bad.itertuples()] + [""]
    for s, title in (("infed", "In federation"), ("loco", "Leave one client out (LOCO)")):
        if not any(k[0] == s for k in S): continue
        for v in VARIANTS:
            t = T[(T.setting == s) & (T.variant == v)]; L += [f"## {title}, {v}", "", "| method | seeds | " + " | ".join(sets[s]) + " |", "|" + "---|" * (2 + len(sets[s]))]
            for n in names:
                q = t[t.method == n].set_index("test_set")
                if len(q): L.append(f"| {n} | {q.n_seeds.max()} | " + " | ".join(pm(q["mean"][d], q.sd[d], q.n_seeds[d]) if d in q.index else "-" for d in sets[s]) + " |")
            L.append("")
        for v in ("standard", "oracle"):
            t = P[(P.setting == s) & (P.variant == v)] if len(P) else P
            if not len(t): continue
            L += [f"## {title}, {v}: paired differences of the mean", "", "| A − B | mean ± sd | A higher in | each seed: difference [95% CI over test groups] |", "|---|---|---|---|"]
            for q in t[t.test_set == "MEAN"].itertuples(): L.append(f"| {q.A} − {q.B} | {pm(q.diff_mean, q.diff_sd, q.n_seeds, '+')} | {q.seeds_A_higher} of {q.n_seeds} | " + "; ".join(f"s{k}: {x} {c}" for k, x, c in zip(q.seeds.split(), q.diffs.split(), q.boot_ci95.split())) + " |")
            L += ["", f"### Per test set, {v}: mean ± sd of the difference (seeds whose CI is above 0 / below 0)", "", "| A − B | " + " | ".join(sets[s][:-1]) + " |", "|" + "---|" * len(sets[s])]
            for (a, b), q in t.groupby(["A", "B"], sort=False):
                q = q.set_index("test_set"); L.append(f"| {a} − {b} | " + " | ".join(f"{pm(q.diff_mean[d], q.diff_sd[d], q.n_seeds[d], '+')} ({q.seeds_ci_above_0[d]}/{q.seeds_ci_below_0[d]})" if d in q.index else "-" for d in sets[s][:-1]) + " |")
            L.append("")
    if miss: L += ["## Seeds not available", ""] + [f"- {m}" for m in miss] + [""]
    (out / "seed_report.md").write_text("\n".join(L)); return T, P


if __name__ == "__main__":
    p = argparse.ArgumentParser(formatter_class=argparse.RawDescriptionHelpFormatter, description=__doc__); p.add_argument("--runs", nargs="+"); p.add_argument("--out", default="results/fl_v3_seed_summary"); a = p.parse_args()
    runs = a.runs or [d for d in RUNS if Path(d).is_dir()]; print("folders:", *runs, sep="\n  ")
    report(runs, a.out); print((Path(a.out) / "seed_report.md").read_text())
