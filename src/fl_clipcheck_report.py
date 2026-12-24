"""Report and decision for the gradient-clipping check. Usage: python fl_clipcheck_report.py <out_dir> [rounds]
-> <out_dir>/clipcheck_decision.md. Definitions below were fixed before the runs."""
import json, sys
from pathlib import Path
import pandas as pd

PROBE = dict(fedavg=0.6023, frozen=0.6567)  # clip 5.0, same seed and rounds: results/fl_probe
TOL = 0.02
RUNS = [(1, "fedavg, clip 0 (off)", "fedavg", 0.0), (2, "fedavg, clip 20", "fedavg", 20.0), (3, "fedavg_frozenbn, clip 20", "fedavg_frozenbn", 20.0)]
RULE = f"""Decision rule:
1. Run 2 is about equal to run 1 (macro-F1 within {TOL}) AND run 3 trains: use clip 20 for ALL methods, whatever the share of clipped steps. Report the clipped-step % per client in the paper. (The earlier condition "under 20% of steps clipped" was dropped on 2026-12-16, before these runs were seen.)
2. Run 3 blows up at 20: keep clip 5.0 for all methods and document that clipping is active on most steps (it is equal for all methods).
3. Run 1 is clearly better than both clipped fedavg runs and frozen BN only trains at 5.0: drop frozen BN, use clip 0 or 20 for the rest.
4. Run 3 trains and run 2 is more than {TOL} better than run 1 (clipping helps): use clip 20 for all methods.
5. Run 3 trains and run 1 is more than {TOL} better than run 2 (clipping hurts): use clip 0 for all methods and drop fedavg_frozenbn (report it as needing clipping to train with ImageNet BN statistics on MobileNetV2).
(Rules 4 and 5 were added on 2026-12-16, before these runs were seen.)

How it is measured:
- trains = finished, training loss of round {{n}} below round 1 for every client, and lower end of the 95% CI of the mean macro-F1 above chance (mean over clients of 1 / number of classes). Anything else counts as blowing up.
- clipped-step %: share over all rounds, for each client.
- clearly better = more than {TOL} higher. "Both clipped fedavg runs" = run 2 and the clip-5.0 probe run ({PROBE['fedavg']}, results/fl_probe).
- Rule 3 is checked before rule 2, because it is the more specific one. Under rule 3 the rest uses clip 0, since run 2 is then worse than run 1.
- An aborted run counts as macro-F1 0. Only a fedavg run that itself fails to train can leave a case that no rule covers; it is then reported, not decided."""


def report(out, n=10):
    out = Path(out); f = out / "results_fl.csv"; r = pd.read_csv(f, keep_default_na=False) if f.exists() else None; S, L = {}, ["# Gradient-clipping check", ""]
    for k, name, method, clip in RUNS:
        q = r[(r.setting == "infed") & (r.method == method) & (r.norm == "bn") & (r["clip"].astype(float) == clip) & (r.lr.astype(float) == 0.01) & (r["rounds"] == n)] if r is not None else []
        L += [f"## Run {k}: {name}", ""]
        if not len(q): L += ["Not run yet.", ""]; continue
        x = pd.read_csv(out / "rounds" / f"{q.run_id.iloc[0]}.csv"); cl = [c[5:] for c in x if c.startswith("loss_")]; col = lambda p: [x[f"{p}_{c}"] if f"{p}_{c}" in x else x[f"loss_{c}"] * float("nan") for c in cl]
        L += ["Training loss, with the share of steps clipped in brackets:", "", "| round | " + " | ".join(cl) + " | steps skipped |", "|" + "---|" * (len(cl) + 2)]
        for i in range(len(x)): L.append(f"| {x['round'][i]:.0f} | " + " | ".join(f"{a[i]:.4f} ({b[i]:.0f}%)" for a, b in zip(col("loss"), col("clipped_pct"))) + f" | {x.skipped_pct[i] if 'skipped_pct' in x else float('nan'):.1f}% |")
        cp = {c: float(v.mean()) for c, v in zip(cl, col("clipped_pct"))}; L += ["| **mean** | " + " | ".join(f"{cp[c]:.1f}% clipped, grad norm {g.mean():.1f}" for c, g in zip(cl, col("grad_norm"))) + " | |", ""]
        if q.status.iloc[0] == "aborted": S[k] = dict(ok=False, f1=float("nan"), cp=cp); L += [f"**ABORTED:** {q.reason.iloc[0]}", ""]; continue
        v = q[q.variant == "standard"].set_index("test_set"); m = v.loc["MEAN"]; per = v.drop("MEAN"); lo, hi, f1 = float(m.ci95_low), float(m.ci95_high), float(m.macro_F1)
        chance = sum(1 / len(json.loads(p)) for p in per.per_class_F1) / len(per); up = [c for c in cl if not x[f"loss_{c}"].iloc[-1] < x[f"loss_{c}"].iloc[0]]; S[k] = dict(ok=lo > chance and not up, f1=f1, cp=cp)
        L += [f"In-federation macro-F1 at round {n}: **{f1:.4f}** [{lo:.4f}, {hi:.4f}], chance {chance:.3f}. Per client: " + ", ".join(f"{d} {float(z.macro_F1):.4f}" for d, z in per.iterrows()) + ".", f"**{'TRAINS' if S[k]['ok'] else 'DOES NOT TRAIN'}**; loss " + (f"not falling for {', '.join(up)}" if up else "lower in the last round than in round 1 for every client") + ".", ""]
    if len(S) < 3: D = ["INCOMPLETE: not all three runs are there, no decision."]
    else:
        a, b, c = S[1], S[2], S[3]; d = (b["f1"] if b["f1"] == b["f1"] else 0) - (a["f1"] if a["f1"] == a["f1"] else 0); close = a["ok"] and b["ok"] and abs(d) <= TOL + 1e-9
        D = [f"Run 2 minus run 1: {d:+.4f} (limit ±{TOL}).", "Steps clipped in run 2, per client: " + ", ".join(f"{k} {v:.0f}%" for k, v in b["cp"].items()) + ".", f"Run 3 {'trains' if c['ok'] else 'does not train'} at clip 20. For reference, clip 5.0 gave fedavg {PROBE['fedavg']} and frozen BN {PROBE['frozen']}."]
        better = a["ok"] and a["f1"] - PROBE["fedavg"] > TOL and not (b["ok"] and a["f1"] - b["f1"] <= TOL)
        if not a["ok"] and not b["ok"]: D.append("**NOT COVERED BY THE RULE:** fedavg trains neither without clipping nor at 20.")
        elif close and c["ok"]: D.append("**RULE 1: use clip 20 for ALL methods.** Set CLIP = 20.0. Report the clipped-step % per client in the paper.")
        elif not c["ok"] and better: D.append("**RULE 3: drop frozen BN and use clip 0 for the rest.** Set CLIP = 0 and KEEP_FROZENBN = False.")
        elif not c["ok"]: D.append("**RULE 2: keep clip 5.0 for all methods** and document that clipping is active on most steps. Set CLIP = 5.0.")
        elif b["ok"] and d > TOL: D.append("**RULE 4: clipping helps, use clip 20 for ALL methods.** Set CLIP = 20.0. Report the clipped-step % per client in the paper.")
        elif a["ok"] and d < -TOL: D.append("**RULE 5: clipping hurts, use clip 0 for all methods and drop frozen BN.** Set CLIP = 0 and KEEP_FROZENBN = False. Report frozen BN as needing clipping to train with ImageNet BN statistics on MobileNetV2.")
        else: D.append("**NOT COVERED BY THE RULE:** run 3 trains, but a fedavg run does not train although the scores are close. Decide by hand before starting infed.")
    L += ["## Decision", "", RULE.replace("{n}", str(n)), "", "Result:"] + [f"- {x}" for x in D]; (out / "clipcheck_decision.md").write_text("\n".join(L) + "\n"); return "\n".join(L)


if __name__ == "__main__": print(report(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 10))
