"""Report and decision for the 10-round stability probe. Usage: python fl_probe_report.py <out_dir>  -> <out_dir>/probe_decision.md

Definitions (fixed before the probe ran)
- chance: mean over clients of 1 / (number of classes of the client), about the macro-F1 of random guessing.
- above chance: lower end of the 95% CI of the in-federation mean macro-F1 (standard variant, last round) > chance.
- loss falling: last-round training loss below the round-1 loss for every client.
- learns = finished, loss falling and above chance."""
import sys
from pathlib import Path
import pandas as pd
import json

RULE = """Decision rule:
- Frozen BN stays in the study only if (b) learns at lr 0.01.
- If only (c) works, frozen BN is dropped and reported in the paper as "unstable with ImageNet statistics on MobileNetV2".
- GN stays in the infed plan as a control, unless it is still at chance at round 10."""
KEYS = [("a", "fedavg (BN), lr 0.01", "fedavg", "bn", 0.01), ("b", "fedavg_frozenbn, lr 0.01", "fedavg_frozenbn", "bn", 0.01),
        ("c", "fedavg_frozenbn, lr 0.001 (diagnostic only)", "fedavg_frozenbn", "bn", 0.001), ("d", "fedavg + GN, lr 0.01", "fedavg", "gn", 0.01)]


def report(out, n_rounds=10):
    out = Path(out); f = out / "results_fl.csv"; r = pd.read_csv(f, keep_default_na=False) if f.exists() else None; S, L = {}, ["# FL stability probe", ""]
    for k, name, method, norm, lr in KEYS:
        q = r[(r.setting == "infed") & (r.method == method) & (r.norm == norm) & (r.lr.astype(float) == lr) & (r["rounds"] == n_rounds)] if r is not None else []
        L += [f"## ({k}) {name}", ""]
        if not len(q): S[k] = dict(state="missing"); L += ["Not run yet.", ""]; continue
        x = pd.read_csv(out / "rounds" / f"{q.run_id.iloc[0]}.csv"); cl = [c[5:] for c in x if c.startswith("loss_")]
        L += ["| round | " + " | ".join(f"loss {c}" for c in cl) + " | steps skipped | steps clipped (mean over clients) |", "|" + "---|" * (len(cl) + 3)]
        for _, y in x.iterrows(): L.append(f"| {y['round']:.0f} | " + " | ".join(f"{y[f'loss_{c}']:.4f}" for c in cl) + f" | {y.get('skipped_pct', float('nan')):.1f}% | {sum(y[f'clipped_pct_{c}'] for c in cl) / len(cl):.1f}% |")
        if q.status.iloc[0] == "aborted": S[k] = dict(state="aborted", ok=False, above=False, why=q.reason.iloc[0]); L += ["", f"**ABORTED:** {q.reason.iloc[0]}", ""]; continue
        v = q[q.variant == "standard"].set_index("test_set"); m = v.loc["MEAN"]; per = v.drop("MEAN"); F = lambda z: float(z)
        chance = sum(1 / len(json.loads(p)) for p in per.per_class_F1) / len(per); above = F(m.ci95_low) > chance
        up = [c for c in cl if not x[f"loss_{c}"].iloc[-1] < x[f"loss_{c}"].iloc[0]]; S[k] = dict(state="finished", ok=above and not up, above=above, f1=F(m.macro_F1), why=f"macro-F1 {F(m.macro_F1):.4f} [{F(m.ci95_low):.4f}, {F(m.ci95_high):.4f}] vs chance {chance:.3f}; loss " + (f"not falling for {', '.join(up)}" if up else "falling for every client"))
        L += ["", f"In-federation macro-F1 at round {n_rounds}: **{F(m.macro_F1):.4f}** [{F(m.ci95_low):.4f}, {F(m.ci95_high):.4f}], chance {chance:.3f}. Per client: " + ", ".join(f"{d} {F(z.macro_F1):.4f}" for d, z in per.iterrows()) + ".", f"**{'LEARNS' if S[k]['ok'] else 'DOES NOT LEARN'}**: {S[k]['why']}", ""]
    st = lambda k: S[k]["state"] == "missing"; D = []
    D.append("(a) BN + clipping: " + ("incomplete" if st("a") else "healthy. Training works with clipping; this is not a comparison with an unclipped run." if S["a"]["ok"] else f"NOT HEALTHY ({S['a']['why']}). Stop: do not start infed or LOCO."))
    if st("b"): D.append("Frozen BN: incomplete, (b) is missing.")
    elif S["b"]["ok"]: D.append("Frozen BN: KEEP. (b) learns at lr 0.01.")
    elif st("c"): D.append("Frozen BN: DROP, (b) does not learn at lr 0.01. (c) is missing, so the paper wording is open.")
    elif S["c"]["ok"]: D.append('Frozen BN: DROP. Only (c) works. Report as "unstable with ImageNet statistics on MobileNetV2".')
    else: D.append("Frozen BN: DROP. (b) does not learn, and neither does (c), so a lower learning rate did not fix it.")
    D.append("GN: " + ("incomplete, (d) is missing." if st("d") else "KEEP in infed as a control, above chance at the last round." if S["d"]["above"] else "still at chance at the last round. The rule no longer keeps it in infed."))
    L += ["## Decision", "", RULE, "", "How it is measured: " + " ".join(__doc__.split("- chance:")[1].replace("\n", " ").split()).join(["chance: ", ""]), "", "Result:"] + [f"- {d}" for d in D]
    (out / "probe_decision.md").write_text("\n".join(L) + "\n"); return "\n".join(L)


if __name__ == "__main__": print(report(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 10))
