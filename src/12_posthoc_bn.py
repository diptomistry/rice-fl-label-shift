#!/usr/bin/env python
"""Post-hoc BN analyses from saved checkpoints (inference only, CPU by default). Mock-review Phase 2 a and b.

Usage: python src/12_posthoc_bn.py [--device cpu|mps] [--only a|b] [--dry_run]     (from rice_fl/)

a) FedBN LOCO, BN state for the unseen client (15 checkpoints: 5 held-out datasets x 3 seeds). Policies:
   client_avg   client-weighted average of the four client BN states (what the paper reports; recomputed as a check)
   single:<k>   the BN state of training client k
   ensemble     mean of the four softmax outputs, one per client BN state
   nearest      the single client whose BN state is closest to the unlabelled target. Rule fixed before any result was seen:
                pass the target images through the model with client k's BN state (eval mode); at every BN layer take
                the per-channel mean and variance of the layer input over all target images; distance = mean over layers
                of the mean over channels of KL( N(target) || N(client running stats) ); choose the smallest.
   AdaBN is taken from the stored results (not recomputed).
b) FedAvg with pooled BN statistics, in federation and LOCO, 3 seeds (18 checkpoints). With the final server model, each
   training client's images (evaluation transform, batches of 32, BN in training mode with momentum 0 so that every
   layer normalises with the batch statistics, as in local training) give the exact per-layer mean mu_k and variance
   var_k of each BN input. They are pooled with the FedAvg client weights w_k (training images):
       mu = sum_k w_k mu_k,   var = sum_k w_k (var_k + mu_k^2) - mu^2     (law of total variance)
   and written into running_mean / running_var; then the model is scored in eval mode. In federation, "own stats"
   (each client tested with its own mu_k, var_k) is also scored as a reference.
   The stored FedAvg scores (averaged running statistics) are recomputed as a check.

Scoring and labels as in fl_sim.py: logits restricted to the classes of the training clients, label variants from
label_shift.predict_variants (standard / oracle / em, training prior = client-weighted prior), macro-F1 over test classes
the model can predict. 95% CI and paired CIs: label_shift.boot_f1, 1,000 group resamples, seed 1 + dataset index
(the seed fl_seed_report.py uses), so the stored and new scores share resamples.
Forward passes run in float32 (Kaggle used float16 autocast), so recomputed stored scores can differ slightly.

Outputs: results/posthoc_v3/bn_scores.csv, bn_pairs.csv, bn_nearest.csv, bn_check.csv, bn_posthoc.md, bn_logits/*.npz
"""
import argparse, json, sys, time
from pathlib import Path
import numpy as np, pandas as pd, torch, torch.nn as nn, timm
from PIL import Image
from torchvision import transforms as T

ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "src"))
from label_shift import predict_variants, boot_f1, ci, VARIANTS  # noqa: E402
from sklearn.metrics import f1_score  # noqa: E402

p = argparse.ArgumentParser(); p.add_argument("--device", default="cpu"); p.add_argument("--only", default="ab"); p.add_argument("--dry_run", action="store_true")
a = p.parse_args(); DEV = torch.device(a.device); torch.set_num_threads(8)
C = ["Healthy", "BLB", "BrownSpot", "Blast", "Tungro", "SheathBlight"]; X = {c: i for i, c in enumerate(C)}; K = len(C)
D = ["bd5", "dhan_shomadhan", "hasan_bf", "riceleafbd", "sethy"]
MEAN, STD = (0.485, 0.456, 0.406), (0.229, 0.224, 0.225)
DATA = ROOT / "processed_v3"; SPL = {d: pd.read_csv(DATA / "splits" / f"{d}.csv") for d in D}
OUT = ROOT / "results" / "posthoc_v3"; (OUT / "bn_logits").mkdir(parents=True, exist_ok=True)
CK = {("infed", 0): "results/fl_v3_infed/results/fl_out", ("infed", 1): "results/fl_out_rice-seeds-infed", ("infed", 2): "results/fl_out_rice-seeds-infed",
      ("loco", 0): "results/fl_v3_loco/results (1)/fl_out", ("loco", 1): "results/fl_out_loco_s1", ("loco", 2): "results/fl_out_seeds_loco_s2"}
SEEDS = [0] if a.dry_run else [0, 1, 2]


def run_id(setting, holdout, method, seed):
    return f"{'infed' if setting == 'infed' else 'loco-' + holdout}__{method}__bn__mobilenetv2_100__w-images__s{seed}"


# ---------- images: evaluation transform, cached once as uint8 ----------
CROP = T.Compose([T.Resize(256), T.CenterCrop(224)]); CACHE = {}
def images(frame):
    miss = [r for r in frame.relative_path if r not in CACHE]
    for r in miss:
        with Image.open(DATA / r) as im: CACHE[r] = torch.from_numpy(np.array(CROP(im.convert("RGB")))).permute(2, 0, 1).contiguous()
    return torch.stack([CACHE[r] for r in frame.relative_path])
M_, S_ = (torch.tensor(v).view(1, 3, 1, 1) for v in (MEAN, STD))
def batches(x, bs):
    for i in range(0, len(x), bs): yield ((x[i:i + bs].float() / 255 - M_) / S_).to(DEV)


def frame(names, split=None):
    f = pd.concat([SPL[d] if split is None else SPL[d][SPL[d].split == split] for d in names], ignore_index=True)
    if a.dry_run: f = f.groupby("mapped_class").head(8)
    return f.sort_values("relative_path", ignore_index=True)


def prior(f): return f.mapped_class.map(X).value_counts(normalize=True).reindex(range(K), fill_value=0).to_numpy()


# ---------- model ----------
MODEL = timm.create_model("mobilenetv2_100", pretrained=False, num_classes=K).to(DEV).eval()
BNS = [(n, m) for n, m in MODEL.named_modules() if isinstance(m, nn.BatchNorm2d)]
def load(state): MODEL.load_state_dict({k: v.to(DEV) for k, v in state.items()}); MODEL.eval()


class Stats:
    """Per-BN-layer mean and variance of the layer input over (N, H, W). Each batch gives its mean and centred sum of
    squares in float32 on the device; batches are combined exactly in float64 on the CPU (Chan et al. parallel update)."""
    def __init__(self): self.m, self.M2, self.n, self.h = {}, {}, {}, []
    def __enter__(self):
        for n, m in BNS: self.h.append(m.register_forward_pre_hook(self.hook(n)))
        return self
    def hook(self, n):
        def f(mod, inp):
            x = inp[0].detach().float(); nb = x.shape[0] * x.shape[2] * x.shape[3]
            mb = x.mean((0, 2, 3)); m2b = ((x - mb.view(1, -1, 1, 1)) ** 2).sum((0, 2, 3)); mb, m2b = mb.cpu().double(), m2b.cpu().double()
            if n not in self.n: self.m[n], self.M2[n], self.n[n] = mb, m2b, nb; return
            na = self.n[n]; d = mb - self.m[n]; tot = na + nb
            self.m[n] = self.m[n] + d * nb / tot; self.M2[n] = self.M2[n] + m2b + d * d * na * nb / tot; self.n[n] = tot
        return f
    def __exit__(self, *e):
        for h in self.h: h.remove()
        self.h = []
    def moments(self): return {n: (self.m[n], self.M2[n] / self.n[n]) for n in self.m}


@torch.no_grad()
def logits(x, stats=None, bs=128):
    MODEL.eval(); out = []
    if stats is None:
        for b in batches(x, bs): out.append(MODEL(b).float().cpu())
    else:
        with stats:
            for b in batches(x, bs): out.append(MODEL(b).float().cpu())
    return torch.cat(out).numpy()


@torch.no_grad()
def client_moments(x):
    """Exact per-layer moments of the BN inputs for one client, batch statistics in every BN layer (as in training)."""
    old = [m.momentum for _, m in BNS]; MODEL.eval()
    for _, m in BNS: m.momentum = 0.0; m.train()
    st = Stats()
    with st:
        for b in batches(x, 32): MODEL(b)
    for (_, m), v in zip(BNS, old): m.momentum = v
    MODEL.eval(); return st.moments()


def kl_gauss(mt, vt, mk, vk, eps=1e-5):
    vt, vk = vt.clamp(min=0) + eps, vk.clamp(min=0) + eps
    return 0.5 * (torch.log(vk / vt) + (vt + (mt - mk) ** 2) / vk - 1)


# ---------- scoring ----------
def score(name, z, f, model_cls, pri, extra):
    y = f.mapped_class.map(X).to_numpy(); test_cls = sorted(set(y.tolist())); P, info = predict_variants(z, model_cls, test_cls, pri)
    scored = [c for c in test_cls if c in model_cls]; k = np.isin(y, scored); rows = []
    for v in VARIANTS:
        rows.append(dict(extra, policy=name, variant=v, macro_F1=float(f1_score(y[k], P[v][k], labels=scored, average="macro", zero_division=0)), n_images=int(k.sum())))
    return rows, {v: P[v] for v in VARIANTS}, (y, k, scored)


def softmax(z, cls):
    zz = np.full_like(z, -np.inf); zz[:, cls] = z[:, cls]; zz -= zz.max(1, keepdims=True); e = np.exp(zz); return e / e.sum(1, keepdims=True)


def stored(setting, holdout, method, seed, test_set, bn):
    d = ROOT / CK[setting, seed]; rid = run_id(setting, holdout, method, seed)
    r = pd.read_csv(d / "results_fl.csv", keep_default_na=False); r = r[(r.run_id == rid) & (r.test_set == test_set) & (r.bn == bn)]
    pr = pd.read_csv(d / "fl_preds" / f"{rid}__{test_set}__{bn}.csv").sort_values("relative_path", ignore_index=True)
    return r.set_index("variant").macro_F1.astype(float).to_dict(), pr


SCORES, PAIRS, NEAR, CHECK, SEEDB = [], [], [], [], {}
def pairs(setting, holdout, seed, test_set, y, k, scored, preds, ref):
    """Paired bootstrap of each policy minus `ref` (same resamples)."""
    g = SEED_FRAMES[test_set].group_id.to_numpy()
    for v in VARIANTS:
        P = {n: q[v][k] for n, q in preds.items()}; Bt = boot_f1(y[k], P, g[k], scored, K, seed=1 + D.index(test_set))
        for n in P:
            if n == ref: continue
            d = float(f1_score(y[k], P[n], labels=scored, average="macro", zero_division=0) - f1_score(y[k], P[ref], labels=scored, average="macro", zero_division=0))
            lo, hi = ci(Bt[n] - Bt[ref]); PAIRS.append(dict(setting=setting, holdout=holdout, seed=seed, test_set=test_set, variant=v, A=n, B=ref, diff=d, ci_low=lo, ci_high=hi))
        for n in P: SCORES_CI[(setting, holdout, seed, test_set, v, n)] = ci(Bt[n])


SCORES_CI, SEED_FRAMES = {}, {}
t0 = time.time()

# ---------- a) FedBN LOCO policies ----------
if "a" in a.only:
    for seed in SEEDS:
        for h in D:
            clients = [d for d in D if d != h]; tr = [frame([d], "train") for d in clients]; n = np.array([len(f) for f in tr], float)
            if not a.dry_run: assert list(n.astype(int)) == [int((SPL[d].split == "train").sum()) for d in clients]
            w = n / n.sum(); pri = sum(wi * prior(f) for wi, f in zip(w, tr)); mcls = sorted(np.flatnonzero(pri > 0).tolist())
            ck = torch.load(ROOT / CK["loco", seed] / "fl_ckpt" / f"{run_id('loco', h, 'fedbn', seed)}_final.pt", map_location="cpu", weights_only=False)
            assert [round(float(x), 6) for x in ck["weights"]] == [round(float(x), 6) for x in w] if not a.dry_run else True, "client weights differ"
            server, own = ck["server"], ck["own"]; f = frame([h]); SEED_FRAMES[h] = f; x = images(f)
            avg = {k: (sum(wi * s[k] for wi, s in zip(w, own)) if own[0][k].is_floating_point() else own[0][k].clone()) for k in own[0]}
            extra = dict(setting="loco", holdout=h, method="fedbn", seed=seed, test_set=h); preds, Z = {}, {}
            load({**server, **avg}); Z["client_avg"] = logits(x)
            dist = {}
            for c, st in zip(clients, own):
                load({**server, **st}); S = Stats(); Z[f"single:{c}"] = logits(x, S); mo = S.moments(); kls = []
                for nme, m in BNS:
                    mt, vt = mo[nme]; kls.append(float(kl_gauss(mt, vt, st[f"{nme}.running_mean"].cpu().double(), st[f"{nme}.running_var"].cpu().double()).mean()))
                dist[c] = float(np.mean(kls))
            near = min(dist, key=dist.get); NEAR.append(dict(holdout=h, seed=seed, chosen=near, **{f"kl_{c}": dist[c] for c in clients}))
            Pr = np.mean([softmax(Z[f"single:{c}"], mcls) for c in clients], axis=0); Z["ensemble"] = np.log(np.clip(Pr, 1e-30, None)); Z["nearest"] = Z[f"single:{near}"]
            for nme, z in Z.items():
                r, P, (y, k, scored) = score(nme, z, f, mcls, pri, extra); SCORES.extend(r); preds[nme] = P
            np.savez_compressed(OUT / "bn_logits" / f"a__loco-{h}__s{seed}.npz", paths=f.relative_path.to_numpy(), **{k_.replace(":", "_"): v for k_, v in Z.items()})
            if not a.dry_run:
                sv, pr = stored("loco", h, "fedbn", seed, h, "client_avg"); assert pr.relative_path.equals(f.relative_path)
                for v in VARIANTS: CHECK.append(dict(what="fedbn client_avg", holdout=h, seed=seed, variant=v, stored=sv[v], recomputed=[q["macro_F1"] for q in SCORES if q["policy"] == "client_avg" and q["seed"] == seed and q["holdout"] == h and q["variant"] == v and q["method"] == "fedbn"][0]))
                CHECK[-1]["pred_agreement_standard"] = float((pr.pred_standard.map(X).to_numpy() == preds["client_avg"]["standard"]).mean())
                for bn in ("adabn",):
                    sv, pr = stored("loco", h, "fedbn", seed, h, bn)
                    preds["adabn (stored)"] = {v: pr[f"pred_{v}"].map(X).to_numpy() for v in VARIANTS}
                    for v in VARIANTS: SCORES.append(dict(extra, policy="adabn (stored)", variant=v, macro_F1=sv[v], n_images=int(k.sum())))
                sv, pr = stored("loco", h, "fedavg", seed, h, "global"); preds["fedavg global (stored)"] = {v: pr[f"pred_{v}"].map(X).to_numpy() for v in VARIANTS}
                for v in VARIANTS: SCORES.append(dict(extra, policy="fedavg global (stored)", variant=v, macro_F1=sv[v], n_images=int(k.sum())))
            pairs("loco", h, seed, h, y, k, scored, preds, "client_avg")
            print(f"[a] s{seed} {h}: nearest={near} {time.time()-t0:.0f}s", flush=True)

# ---------- b) FedAvg with pooled BN statistics ----------
if "b" in a.only:
    for seed in SEEDS:
        for setting, h in [("infed", "")] + [("loco", d) for d in D]:
            clients = [d for d in D if d != h]; tr = [frame([d], "train") for d in clients]; n = np.array([len(f) for f in tr], float); w = n / n.sum()
            pri = sum(wi * prior(f) for wi, f in zip(w, tr)); mcls = sorted(np.flatnonzero(pri > 0).tolist())
            ck = torch.load(ROOT / CK[setting, seed] / "fl_ckpt" / f"{run_id(setting, h, 'fedavg', seed)}_final.pt", map_location="cpu", weights_only=False)
            if not a.dry_run: assert [round(float(x), 6) for x in ck["weights"]] == [round(float(x), 6) for x in w], "client weights differ"
            server = ck["server"]; load(server); mom = [client_moments(images(f)) for f in tr]
            pooled, ownst = dict(server), []
            for nme, _ in BNS:
                mu = sum(wi * m[nme][0] for wi, m in zip(w, mom)); ex2 = sum(wi * (m[nme][1] + m[nme][0] ** 2) for wi, m in zip(w, mom))
                pooled[f"{nme}.running_mean"] = mu.float(); pooled[f"{nme}.running_var"] = (ex2 - mu ** 2).float()
            for m in mom: ownst.append({**server, **{f"{nme}.running_mean": m[nme][0].float() for nme, _ in BNS}, **{f"{nme}.running_var": m[nme][1].float() for nme, _ in BNS}})
            # how far the averaged statistics are from the pooled ones
            gap = np.mean([float(((server[f"{nme}.running_var"].cpu().double() - pooled[f"{nme}.running_var"].double()).abs() / pooled[f"{nme}.running_var"].double().clamp(min=1e-5)).mean()) for nme, _ in BNS])
            tests = [(d, frame([d], "test"), i) for i, d in enumerate(clients)] if setting == "infed" else [(h, frame([h]), None)]
            for d, f, ci_ in tests:
                SEED_FRAMES[d] = f; x = images(f); extra = dict(setting=setting, holdout=h, method="fedavg", seed=seed, test_set=d, rel_var_gap_avg_vs_pooled=gap); preds, Z = {}, {}
                load(server); Z["global (recomputed)"] = logits(x)
                load(pooled); Z["pooled"] = logits(x)
                if ci_ is not None: load(ownst[ci_]); Z["own stats"] = logits(x)
                for nme, z in Z.items():
                    r, P, (y, k, scored) = score(nme, z, f, mcls, pri, extra); SCORES.extend(r); preds[nme] = P
                np.savez_compressed(OUT / "bn_logits" / f"b__{setting}{'-' + h if h else ''}__{d}__s{seed}.npz", paths=f.relative_path.to_numpy(), **{k_.replace(' ', '_').replace('(', '').replace(')', ''): v for k_, v in Z.items()})
                if not a.dry_run:
                    sv, pr = stored(setting, h, "fedavg", seed, d, "global"); assert pr.relative_path.equals(f.relative_path)
                    for v in VARIANTS: CHECK.append(dict(what="fedavg global", holdout=h or "infed", test_set=d, seed=seed, variant=v, stored=sv[v], recomputed=[q["macro_F1"] for q in SCORES if q["policy"] == "global (recomputed)" and q["seed"] == seed and q["test_set"] == d and q["setting"] == setting and q["holdout"] == h and q["variant"] == v][0]))
                    CHECK[-1]["pred_agreement_standard"] = float((pr.pred_standard.map(X).to_numpy() == preds["global (recomputed)"]["standard"]).mean())
                pairs(setting, h, seed, d, y, k, scored, preds, "global (recomputed)")
            print(f"[b] s{seed} {setting} {h}: {time.time()-t0:.0f}s", flush=True)

S = pd.DataFrame(SCORES); S["ci95"] = [SCORES_CI.get((r.setting, r.holdout, r.seed, r.test_set, r.variant, r.policy)) for r in S.itertuples()]
S.to_csv(OUT / "bn_scores.csv", index=False); PR = pd.DataFrame(PAIRS); PR.to_csv(OUT / "bn_pairs.csv", index=False)
pd.DataFrame(NEAR).to_csv(OUT / "bn_nearest.csv", index=False); CH = pd.DataFrame(CHECK); CH.to_csv(OUT / "bn_check.csv", index=False)


# ---------- report ----------
def msd(x): return f"{np.mean(x):.3f} ± {np.std(x, ddof=1):.3f}" if len(x) > 1 else (f"{x[0]:.3f}" if len(x) else "")
L = ["# Post-hoc BN analyses (mock review 2a, 2b)", "", f"Seeds {SEEDS}. float32 inference ({a.device}). Mean ± sd over seeds. See the docstring of src/12_posthoc_bn.py for definitions.", ""]
if len(CH):
    CH["absdiff"] = (CH.stored - CH.recomputed).abs()
    L += [f"Check against stored scores: max |stored - recomputed| macro-F1 = {CH.absdiff.max():.4f}; min standard-label prediction agreement = {CH.pred_agreement_standard.min():.4f}.", ""]
for setting, title, ref, pols in (("loco", "a) FedBN, LOCO: BN state for the unseen client", "client_avg", None), ("loco", "b) FedAvg, LOCO: pooled BN statistics", "global (recomputed)", None), ("infed", "b) FedAvg, in federation: pooled BN statistics", "global (recomputed)", None)):
    meth = "fedbn" if title.startswith("a)") else "fedavg"; q = S[(S.setting == setting) & (S.method == meth)]
    if q.empty: continue
    L += [f"## {title}", ""]
    for v in VARIANTS:
        L += [f"### {v} labels", "", "| Policy | " + " | ".join(dict.fromkeys(q.test_set)) + " | Mean |", "|---|" + "---|" * (q.test_set.nunique() + 1)]
        pol = [x for x in dict.fromkeys(q.policy) if not x.startswith("single:")] + ["best single (uses labels)", "worst single (uses labels)"]
        for po in pol:
            cells, means = [], {}
            for d in dict.fromkeys(q.test_set):
                z = q[(q.test_set == d) & (q.variant == v)]
                if po.startswith("best") or po.startswith("worst"):
                    sg = z[z.policy.str.startswith("single:")].groupby("seed").macro_F1; vals = (sg.max() if po.startswith("best") else sg.min())
                else: vals = z[z.policy == po].set_index("seed").macro_F1
                cells.append(msd(vals.sort_index().tolist()) if len(vals) else "")
                for s_, x_ in vals.items(): means.setdefault(s_, []).append(x_)
            full = [np.mean(x_) for x_ in means.values() if len(x_) == q.test_set.nunique()]
            if any(cells): L.append(f"| {po} | " + " | ".join(cells) + f" | {msd(full)} |")
        L.append("")
    pq = PR[(PR.setting == setting) & (PR.B == ref)]
    pq = pq[pq.A.isin(q.policy.unique())]
    L += [f"Paired differences vs {ref} (A minus B, same seed; CI = paired group bootstrap):", "", "| A | Variant | Test set | Mean diff ± sd | Seeds CI above / below 0 |", "|---|---|---|---|---|"]
    for (A, v, d), z in pq.groupby(["A", "variant", "test_set"], sort=False):
        L.append(f"| {A} | {v} | {d} | {msd(z.sort_values('seed')['diff'].tolist())} | {(z.ci_low > 0).sum()} / {(z.ci_high < 0).sum()} |")
    if setting == "loco" or meth == "fedavg":
        mp = pq.groupby(["A", "variant", "seed"]).filter(lambda z: z.test_set.nunique() == pq.test_set.nunique()).groupby(["A", "variant", "seed"])["diff"].mean().reset_index()
        L += ["", "Mean over test sets of the paired difference:", "", "| A | Variant | Mean diff ± sd |", "|---|---|---|"]
        for (A, v), z in mp.groupby(["A", "variant"], sort=False): L.append(f"| {A} | {v} | {msd(z.sort_values('seed')['diff'].tolist())} |")
    L.append("")
if len(NEAR):
    L += ["## Nearest client chosen (rule: mean KL of BN-input Gaussians)", "", pd.DataFrame(NEAR).to_markdown(index=False, floatfmt=".4f"), ""]
(OUT / "bn_posthoc.md").write_text("\n".join(L) + "\n"); print("done", f"{time.time()-t0:.0f}s")
