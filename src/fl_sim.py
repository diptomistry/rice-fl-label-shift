#!/usr/bin/env python
"""Federated-learning simulator: single GPU, clients trained one after another. Clients = the datasets in data_root/splits.

In-federation:  python fl_sim.py --data_root .../processed_v3 --out_dir fl_out --method fedavg
LOCO:           python fl_sim.py ... --method fedavg --holdout bd5        (train on the other clients, test on all of bd5)
Dry run:        add --dry_run --no_pretrained --device cpu --workers 0    (2 rounds, 2 batches per client, few test images)

Splits, transforms, masking, scoring and group-bootstrap CIs come from train_baseline.py (imported, not copied).

Training
- Every round each client starts from the server model, runs --local_epochs of SGD (momentum buffers start at zero each
  round, for every method), and sends its model back. All clients take part in every round. Cosine lr over rounds.
- Gradient clipping, the same for every method: --clip 5.0 = max global L2 norm of the gradient that is applied, after AMP
  unscaling and after the fedprox/scaffold term is added. 0 turns it off.
- A step whose gradient is inf/NaN is skipped. rounds/<run>.csv has, per client, the loss, the share of steps skipped and
  clipped, and the mean gradient norm. If more than 50% of all steps in a round are skipped, or a loss is not finite, the
  run is aborted: results_fl.csv gets one row with status "aborted" and the reason, and the exit code is 4.
- Collapse check, the same for every method, at every evaluation (--eval_every 10) with the "standard" labels.
  In federation: more than 95% of the predictions (all client test sets together) are one class, or the mean macro-F1 is
  below the mean chance level (1 / number of scored classes). LOCO: only the one-class condition, on the held-out set with the
  run's own BN setting (not adabn, which can hide a collapse). Macro-F1 is not used in LOCO, because a healthy model can score
  below chance on an unseen dataset (the v3 LODO baseline on hasan_bf: 0.161, chance 0.200). Two evaluations in a row: the run is stopped, scored with CIs at that round, and gets status "collapsed" with
  the reason and exit code 5. It uses test predictions only to stop a failed run, never to choose a model or a round.
- Shared 6-way head. A client masks the logits of classes absent from its own training split, so its loss never sees them.
- --weight images: client weight = training images. groups: client weight = training groups (group_id), because Sethy has
  many copies of few scenes. The weights apply to the model average, the BN-statistics average and SCAFFOLD's server variate.
- local     no communication; each client keeps its own model.
- central   no federation: one model trained on the training images of all clients together, shuffled. Same recipe as the
            federated methods: SGD, one epoch per round (so 100 rounds = 100 epochs), cosine lr per epoch, momentum buffers
            reset every epoch, clipping, AMP, last epoch reported. Its loss masks only classes absent from the whole pool
            (federated clients mask the classes absent from their own data). Needs --weight images.
- fedavg    weighted average of all parameters and BN running statistics.
- fedprox   fedavg + mu/2 ||w - w_server||^2 in the local objective.
- scaffold  gradient correction (- c_i + c). New c_i = mean of the client's uncorrected local gradients this round,
            each clipped to --clip. Without
            momentum this equals option II of the paper; with momentum, option II's (x - y)/(K lr) would be mis-scaled.
            Server lr 1. BN statistics are averaged as in fedavg.
- fedbn     all BN parameters and running statistics stay on the client; the rest is averaged. Needs --norm bn.
- fedavg_mixstyle  fedavg with MixStyle (Zhou et al., 2021) after timm stages 1 to 3, p 0.5, alpha 0.1, within each client's batch
- fedavg_frozenbn  fedavg with BatchNorm layers in eval mode during local training: they normalise with the pretrained ImageNet
            running statistics, which never change and are not sent. BN scale/shift are trained and averaged. Needs --norm bn.
- --norm gn replaces each BatchNorm by GroupNorm (at most 32 groups, at least 8 channels each). Pretrained convolution
  weights are kept; GN scale/shift start at 1/0. (Copying BN's scale/shift was tested and nearly removes the differences
  between images.) The GN network no longer matches its ImageNet pretraining and starts from a much weaker point than BN,
  so a BN-vs-GN difference is not only an effect of the normalisation in federated training.

Evaluation (every --eval_every rounds and after the last). Nothing is selected on test data: the reported result is the last round.
- In-federation: each client's own test split; mean over clients and worst client.
- LOCO: --lodo_test all (default) or split, as in train_baseline.py. BN models are scored with several BN settings:
    global      server BN statistics (fedavg, fedprox, scaffold)
    client_avg  weighted average of the clients' BN scale/shift and statistics (fedbn, which has no server BN)
    imagenet    the frozen pretrained statistics (fedavg_frozenbn)
    adabn       BN statistics re-estimated on the unlabelled held-out images; scale/shift as in the row above
  For fedavg, the server statistics already are the weighted average of the clients' statistics.
  central is scored with global and adabn, also in federation (adabn on each client's own test split).
- Each result has three label variants (label_shift.py): standard, oracle label set, EM prior-corrected. The EM training prior
  is the weighted mean of the client class priors. "standard" in federation allows every class in the model's training data
  (the union for federated models, own classes for local). In federation, "oracle" = the client's own classes, which a
  client does know. adabn and em are transductive: they use all unlabelled test images.

Files in out_dir: results_fl.csv, results.md, rounds/<run>.csv, eval/<run>.csv, fl_preds/<run>__<client>__<bn>.csv (logits), fl_ckpt/.
Resume: rerun the same command. Random numbers depend only on (seed, round, client, image), so a resumed run repeats the same
batches and augmentations. --deadline stops cleanly after a round, with exit code 3.
"""
import argparse, copy, json, math, os, sys, time
from pathlib import Path
import numpy as np, pandas as pd, torch, torch.nn as nn
from PIL import Image
from torch.utils.data import Dataset, DataLoader

TOP_SHARE, N_COLLAPSE = 0.95, 2  # collapse check, see above
METHODS = ["local", "central", "fedavg", "fedprox", "scaffold", "fedbn", "fedavg_frozenbn", "fedavg_mixstyle"]
p = argparse.ArgumentParser(formatter_class=argparse.RawDescriptionHelpFormatter, description=__doc__)
p.add_argument("--data_root", required=True); p.add_argument("--out_dir", required=True)
p.add_argument("--method", choices=METHODS, default="fedavg")
p.add_argument("--mu", type=float, default=0.01, help="fedprox only")
p.add_argument("--norm", choices=["bn", "gn"], default="bn")
p.add_argument("--model", choices=["mobilenetv2_100", "efficientnet_b0"], default="mobilenetv2_100")
p.add_argument("--weight", choices=["images", "groups"], default="images")
p.add_argument("--exclude", nargs="*", default=[], help="datasets that are neither clients nor test sets")
p.add_argument("--holdout", default=None, help="LOCO: dataset left out of training and used as the test set")
p.add_argument("--lodo_test", choices=["split", "all"], default="all", help="LOCO test images")
p.add_argument("--rounds", type=int, default=100); p.add_argument("--local_epochs", type=int, default=1)
p.add_argument("--lr", type=float, default=0.01); p.add_argument("--momentum", type=float, default=0.9); p.add_argument("--wd", type=float, default=0.0)
p.add_argument("--clip", type=float, default=5.0, help="max global gradient norm for every method; 0 = off")
p.add_argument("--batch_size", type=int, default=32); p.add_argument("--seed", type=int, default=0)
p.add_argument("--eval_every", type=int, default=10); p.add_argument("--ckpt_every", type=int, default=5)
p.add_argument("--workers", type=int, default=4); p.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
p.add_argument("--no_pretrained", action="store_true"); p.add_argument("--no_cache", action="store_true", help="do not keep decoded training images in RAM (about 2 GB)")
p.add_argument("--deadline", type=float, default=0, help="unix time after which no new round starts")
p.add_argument("--stop_after", type=int, default=0, help="testing: stop after this many rounds, as --deadline would")
p.add_argument("--dry_run", action="store_true")
a = p.parse_args()
if a.method in ("fedbn", "fedavg_frozenbn", "fedavg_mixstyle") and a.norm == "gn": p.error(f"{a.method} needs --norm bn")
if a.method == "local" and a.holdout: p.error("local has no shared model, so there is no LOCO result")
if a.method == "central" and a.weight != "images": p.error("central has no client weights; use --weight images")
if a.holdout in a.exclude: p.error("--holdout is also in --exclude")
OUT = Path(a.out_dir) / "dry_run" if a.dry_run else Path(a.out_dir)
if a.dry_run: a.rounds = 2

_argv, sys.argv = sys.argv, ["train_baseline.py", "--data_root", a.data_root, "--out_dir", str(OUT / "_tb"), "--device", a.device, "--seed", str(a.seed),
                             "--model", a.model, "--workers", "0"] + (["--no_pretrained"] if a.no_pretrained else [])
import train_baseline as TB  # noqa: E402  (parses its own arguments at import)
sys.argv = _argv
from label_shift import VARIANTS, boot_f1, ci, predict_variants  # noqa: E402
C, K, DEV, AMP = TB.CLASSES, len(TB.CLASSES), a.device, a.device == "cuda"
assert not set(a.exclude + ([a.holdout] if a.holdout else [])) - set(TB.DATASETS), f"unknown dataset; choose from {TB.DATASETS}"
CLIENTS = [d for d in TB.DATASETS if d not in a.exclude and d != a.holdout]
for s in ("rounds", "eval", "fl_preds", "fl_ckpt"): (OUT / s).mkdir(parents=True, exist_ok=True)
RES = OUT / "results_fl.csv"


def run_id():
    m = f"fedprox{a.mu:g}" if a.method == "fedprox" else a.method
    r = [f"loco-{a.holdout}" + ("" if a.lodo_test == "all" else "-testsplit") if a.holdout else "infed", m, a.norm, a.model, f"w-{a.weight}", f"s{a.seed}"]
    base = dict(rounds=100, local_epochs=1, lr=0.01, momentum=0.9, wd=0.0, batch_size=32, clip=5.0)
    r += [f"{k}{getattr(a, k):g}" for k, v in base.items() if getattr(a, k) != v and not (a.dry_run and k == "rounds")]
    return "__".join(r + (["ex-" + "-".join(sorted(a.exclude))] if a.exclude else []))


RUN = run_id()
SIG = {k: v for k, v in vars(a).items() if k not in ("out_dir", "data_root", "device", "workers", "deadline", "stop_after", "ckpt_every", "no_cache")}


# ---------- model ----------
def to_gn(model):
    """Replace every BatchNorm by a fresh GroupNorm in place, keeping the activation that timm puts in the BN layer."""
    from timm.layers import GroupNormAct
    for name, m in list(model.named_modules()):
        if not isinstance(m, nn.BatchNorm2d): continue
        c = m.num_features; g = max(x for x in range(1, 33) if c % x == 0 and c // x >= 8)
        n = GroupNormAct(c, num_groups=g); n.drop, n.act = m.drop, m.act
        parent, _, leaf = name.rpartition("."); setattr(model.get_submodule(parent), leaf, n)
    assert not any(isinstance(m, nn.BatchNorm2d) for m in model.modules()); return model


MS_P, MS_ALPHA, MS_STAGES = 0.5, 0.1, (1, 2, 3)   # MixStyle (Zhou et al., ICLR 2021): probability, Beta(alpha, alpha), timm stages after which it acts


def add_mixstyle(model):
    """fedavg_mixstyle: FedAvg with MixStyle after model.blocks[i] for i in MS_STAGES (output strides 4, 8 and 16 in MobileNetV2 and
    EfficientNet-B0, like res1 to res3 of ResNet in the paper). In training mode only, with probability MS_P per batch, each image's
    channel mean and standard deviation are mixed with those of another image of the same batch, which comes from one client.
    Forward hooks keep the state dict unchanged, so aggregation, checkpoints and evaluation are as in fedavg. Off in eval mode,
    including the AdaBN pass, where the blocks stay in eval mode."""
    beta = torch.distributions.Beta(MS_ALPHA, MS_ALPHA)
    def hook(module, inp, out):
        if not module.training or out.size(0) < 2 or float(torch.rand(())) > MS_P: return out
        x = out.float(); mu = x.mean((2, 3), keepdim=True); sig = (x.var((2, 3), keepdim=True) + 1e-6).sqrt(); mu, sig = mu.detach(), sig.detach()
        lam = beta.sample((x.size(0), 1, 1, 1)).to(x.device); perm = torch.randperm(x.size(0), device=x.device)
        return (((x - mu) / sig) * (lam * sig + (1 - lam) * sig[perm]) + lam * mu + (1 - lam) * mu[perm]).to(out.dtype)
    for i in MS_STAGES: model.blocks[i].register_forward_hook(hook)
    return model


def bn_keys(model):
    return {f"{n}.{k}" for n, m in model.named_modules() if isinstance(m, nn.BatchNorm2d) for k in m.state_dict() if "." not in k}


def grad_norm(g): return torch.linalg.vector_norm(torch.stack(torch._foreach_norm(g)))


def clip_factor(norm): return torch.clamp(a.clip / (norm + 1e-6), max=1.0) if a.clip else torch.ones_like(norm)


def snap(model): return {k: v.detach().clone() for k, v in model.state_dict().items()}


def average(states, w, keys):
    """Weighted average of the given keys; integer counters are taken from the first state."""
    return {k: sum(wi * s[k] for wi, s in zip(w, states)) if states[0][k].is_floating_point() else states[0][k].clone() for k in keys}


# ---------- data ----------
class TrainImages(Dataset):
    """Item key = (row, seed). The augmentation depends only on the seed, so worker count and resuming do not change it."""
    def __init__(self, frame):
        self.paths = [str(TB.ROOT / r) for r in frame.relative_path]; self.y = [TB.CIDX[c] for c in frame.mapped_class]; self.mem = None
        if not a.no_cache and not a.dry_run:
            t = time.time(); arr = [None] * len(self.paths)
            from concurrent.futures import ThreadPoolExecutor
            with ThreadPoolExecutor(8) as ex: arr = list(ex.map(self.decode, range(len(self.paths))))
            self.shape = [x.shape for x in arr]; self.off = np.cumsum([0] + [x.size for x in arr]); self.mem = np.empty(self.off[-1], np.uint8)
            for i, x in enumerate(arr): self.mem[self.off[i]:self.off[i + 1]] = x.ravel()
            print(f"[cache] {len(arr)} training images, {self.mem.nbytes/1e9:.2f} GB, {time.time()-t:.0f}s", flush=True)

    def decode(self, i):
        with Image.open(self.paths[i]) as im: return np.asarray(im.convert("RGB"))

    def __len__(self): return len(self.paths)

    def __getitem__(self, key):
        i, s = key
        x = self.decode(i) if self.mem is None else self.mem[self.off[i]:self.off[i + 1]].reshape(self.shape[i])
        torch.default_generator.manual_seed(s); return TB.TF_TRAIN(Image.fromarray(x)), self.y[i]


class RoundSampler:
    """All batches of all remaining rounds, client after client, so one worker pool serves the whole run."""
    def __init__(self, rows, start): self.rows, self.start = rows, start

    def client_batches(self, r, k):
        ss = np.random.SeedSequence([a.seed, r, k]); rng = np.random.default_rng(ss); out = []
        for _ in range(a.local_epochs):
            o = rng.permutation(self.rows[k]); s = rng.integers(0, 2**62, len(o)); out += [[(int(i), int(j)) for i, j in zip(o[b:b + a.batch_size], s[b:b + a.batch_size])] for b in range(0, len(o), a.batch_size)]
        return out[:2] if a.dry_run else out

    def __iter__(self):
        for r in range(self.start, a.rounds):
            for k in range(len(self.rows)): yield from self.client_batches(r, k)

    def __len__(self): return sum(len(self.client_batches(0, k)) for k in range(len(self.rows))) * (a.rounds - self.start)


class TestSet:
    """Resized and cropped test images, kept in RAM as uint8 so that repeated evaluation skips decoding."""
    def __init__(self, name, frame):
        if a.dry_run: frame = frame.groupby("mapped_class").sample(n=6, random_state=0)
        self.name, self.df = name, frame.reset_index(drop=True); from concurrent.futures import ThreadPoolExecutor
        crop = TB.T.Compose(TB.TF_EVAL.transforms[:2])
        def load(r):
            with Image.open(TB.ROOT / r) as im: return torch.from_numpy(np.array(crop(im.convert("RGB")))).permute(2, 0, 1)
        with ThreadPoolExecutor(8) as ex: self.x = torch.stack(list(ex.map(load, self.df.relative_path)))
        self.y = self.df.mapped_class.map(TB.CIDX).to_numpy(); self.groups = self.df.group_id.to_numpy()

    def batches(self, order=None, bs=128):
        mean, std = (torch.tensor(v, device=DEV).view(1, 3, 1, 1) for v in (TB.MEAN, TB.STD))
        idx = torch.arange(len(self.x)) if order is None else order
        for b in idx.split(bs): yield (self.x[b].to(DEV).float() / 255 - mean) / std


@torch.no_grad()
def logits(model, ts):
    model.eval(); o = []
    for x in ts.batches():
        with torch.autocast("cuda", dtype=torch.float16, enabled=AMP): o.append(model(x).float().cpu())
    return torch.cat(o).numpy()


@torch.no_grad()
def adabn(model, ts):
    """Re-estimate BN running statistics on ts (no labels): one shuffled pass, equal weight per batch."""
    bns = [m for m in model.modules() if isinstance(m, nn.BatchNorm2d)]; old = [m.momentum for m in bns]; model.eval()
    for m in bns: m.reset_running_stats(); m.momentum = None; m.train()
    o = torch.randperm(len(ts.x), generator=torch.Generator().manual_seed(a.seed)); n = max(len(o) // 128, 1)
    for b in o.chunk(n):
        for x in ts.batches(b, len(b)):
            with torch.autocast("cuda", dtype=torch.float16, enabled=AMP): model(x)
    for m, v in zip(bns, old): m.momentum = v
    model.eval()


# ---------- setup ----------
def main():
    if RES.exists():
        q = pd.read_csv(RES, keep_default_na=False); q = q[q.run_id == RUN]
        if len(q): print(f"[skip] {RUN} is {q.status.iloc[0]}" + (f": {q.reason.iloc[0]}" if q.reason.iloc[0] else "")); return dict(aborted=4, collapsed=5).get(q.status.iloc[0], 0)
    TB.seed_all(a.seed); central = a.method == "central"; frames = [TB.subset(CLIENTS, "train")] if central else [TB.subset([d], "train") for d in CLIENTS]
    UNITS = ["pooled"] if central else CLIENTS; N = len(UNITS)  # what is trained: one model per client and round, or one on the pool
    n_img, n_grp = [len(f) for f in frames], [f.group_id.nunique() for f in frames]; w = np.array(n_img if a.weight == "images" else n_grp, float); w = [float(x) for x in w / w.sum()]
    cls = [sorted({TB.CIDX[c] for c in f.mapped_class}) for f in frames]; union = sorted(set().union(*cls)); cpri = [f.mapped_class.map(TB.CIDX).value_counts(normalize=True).reindex(range(K), fill_value=0).to_numpy() for f in frames]
    prior = sum(wi * q for wi, q in zip(w, cpri)); masks = [TB.mask_vec([C[c] for c in s], DEV) for s in cls]; print(f"[run] {RUN}")
    for d, i, g, wi, s in zip(UNITS, n_img, n_grp, w, cls): print(f"  client {d}: {i} images, {g} groups, weight {wi:.3f}, classes {[C[c] for c in s]}")
    if a.holdout:
        h = TB.SPLITS[a.holdout]; tests = [TestSet(a.holdout, h if a.lodo_test == "all" else TB.subset([a.holdout], "test"))]
    else: tests = [TestSet(d, TB.subset([d], "test")) for d in CLIENTS]

    model = TB.make_model()
    if a.norm == "gn": to_gn(model)
    if a.method == "fedavg_mixstyle": add_mixstyle(model)
    model.to(DEV); params = dict(model.named_parameters()); every = list(model.state_dict()); bnk = bn_keys(model); frozen = a.method == "fedavg_frozenbn"
    shared = [k for k in every if not (k in bnk and (a.method == "fedbn" or frozen and k not in params))]
    scaf = a.method == "scaffold"; crit = nn.CrossEntropyLoss(); scaler = torch.amp.GradScaler("cuda", enabled=AMP)
    server = snap(model); own = [None] * N  # own[k]: what client k keeps between rounds (local: everything, fedbn: BN)
    if a.method == "local": own = [snap(model) for _ in CLIENTS]
    if a.method == "fedbn": own = [{k: server[k].clone() for k in bnk} for _ in CLIENTS]
    zero = lambda: {k: torch.zeros_like(v) for k, v in params.items()}; cg, cc = (zero(), [zero() for _ in CLIENTS]) if scaf else (None, None)
    size = lambda keys: sum(server[k].numel() * server[k].element_size() for k in keys if server[k].is_floating_point()) / 1e6
    one_way = 0.0 if a.method in ("local", "central") else size(shared) + (size(params) if scaf else 0); mb = 2 * one_way * N
    print(f"  communication: {mb:.1f} MB per round ({N} clients, {one_way:.2f} MB each way)")

    ck, rcsv, ecsv = OUT / "fl_ckpt" / f"{RUN}_last.pt", OUT / "rounds" / f"{RUN}.csv", OUT / "eval" / f"{RUN}.csv"; start = 0; R, E = [], []; used = 0.0
    if ck.exists():
        s = torch.load(ck, map_location=DEV, weights_only=False); assert s["sig"] == SIG, "checkpoint was made with other settings"
        server, own, cg, cc, start, R, E, used = (s[k] for k in ("server", "own", "cg", "cc", "round", "R", "E", "used")); scaler.load_state_dict(s["scaler"]); print(f"[resume] from round {start}")

    def save(done):
        t = ck.with_suffix(".tmp"); torch.save(dict(sig=SIG, server=server, own=own, cg=cg, cc=cc, round=done, R=R, E=E, used=used, scaler=scaler.state_dict()), t); os.replace(t, ck)
        pd.DataFrame(R).to_csv(rcsv, index=False); pd.DataFrame(E).to_csv(ecsv, index=False)

    def variants(ts, k, final, bn_mode, rnd):
        """Score the current weights of `model` on ts with the three label variants."""
        z = logits(model, ts); mc = cls[k] if a.method == "local" else union; pr = cpri[k] if a.method == "local" else prior
        P, info = predict_variants(z, mc, sorted(set(ts.y)), pr); rows = []
        assert np.isfinite(z).all(), "non-finite logits: training diverged"
        for v in VARIANTS:
            s = TB.score(ts.y, P[v], {C[c] for c in mc}, ts.groups if final else None); cnt = np.bincount(P[v], minlength=K)
            rows.append(dict(round=rnd, test_set=ts.name, bn=bn_mode, variant=v, macro_F1=s["macro_F1"], accuracy=s["accuracy"], n_images=s["n_test"], n_excluded=s["n_test_excluded"], chance=1 / max(len(s["per_class_F1"]), 1), top_class=C[cnt.argmax()], top_share=cnt.max() / len(ts.y), **{c: s[c] for c in TB.CI_COLS if c in s},
                             per_class_F1=json.dumps(s["per_class_F1"]), em_prior=json.dumps([round(float(x), 4) for x in info["em_prior"]]) if v == "em" else ""))
        if final:
            ts.df[["relative_path", "group_id", "mapped_class"]].assign(**{f"logit_{c}": z[:, i] for i, c in enumerate(C)}, **{f"pred_{v}": [C[i] for i in P[v]] for v in VARIANTS}).to_csv(OUT / "fl_preds" / f"{RUN}__{ts.name}__{bn_mode}.csv", index=False)
        return rows, P

    def evaluate(rnd, final):
        rows, keep = [], {}
        if a.holdout:
            ts = tests[0]; full = dict(server)
            if a.method == "fedbn": full.update(average(own, w, bnk))
            for mode in (["client_avg" if a.method == "fedbn" else "imagenet" if frozen else "global", "adabn"] if bnk else ["none"]):
                model.load_state_dict(full)
                if mode == "adabn": adabn(model, ts)
                rows += variants(ts, None, final, mode, rnd)[0]
        else:
            mode = "none" if not bnk else "own" if a.method in ("local", "fedbn") else "imagenet" if frozen else "global"
            for mode in [mode] + (["adabn"] if central and bnk else []):
              keep, new = {}, []
              for k, ts in enumerate(tests):
                model.load_state_dict({**server, **((None if central else own[k]) or {})})
                if mode == "adabn": adabn(model, ts)
                q, P = variants(ts, k, final, mode, rnd); new += q; keep[ts.name] = (ts, P)
              for v in VARIANTS:
                cnt = np.bincount(np.concatenate([P[v] for _, P in keep.values()]), minlength=K)
                x = [(r["macro_F1"], r["test_set"]) for r in new if r["variant"] == v]; m = dict(round=rnd, test_set="MEAN", bn=mode, variant=v, macro_F1=float(np.mean([f for f, _ in x])), chance=float(np.mean([r["chance"] for r in new if r["variant"] == v])), top_class=C[cnt.argmax()], top_share=cnt.max() / cnt.sum(), worst_client=min(x)[1], worst_macro_F1=min(x)[0])
                if final:  # clients are resampled independently
                    b = np.mean([boot_f1(t.y, {v: P[v]}, t.groups, [c for c in sorted(set(t.y)) if c in (cls[CLIENTS.index(n)] if a.method == "local" else union)], K, seed=a.seed + 1 + i)[v] for i, (n, (t, P)) in enumerate(keep.items())], axis=0); m["ci95_low"], m["ci95_high"] = ci(b)
                new.append(m)
              rows += new
        E.extend(rows); s = [r for r in rows if r["variant"] == "standard" and (a.holdout or r["test_set"] == "MEAN")]
        print(f"  [eval] round {rnd}: " + ", ".join(f"{r['bn']} {r['macro_F1']:.4f}" + (f" (worst {r['worst_client']} {r['worst_macro_F1']:.4f})" if not a.holdout else "") for r in s), flush=True); return rows

    def collapsed():
        """Reason if the last N_COLLAPSE evaluations all failed the collapse check, else "". Uses E, so it survives a resume."""
        why = []
        for rnd in sorted({e["round"] for e in E})[-N_COLLAPSE:]:
            q = [e for e in E if e["round"] == rnd and e["variant"] == "standard" and (e["bn"] != "adabn" if a.holdout else e["test_set"] == "MEAN" and e["bn"] != "adabn")]
            for e in q:  # one row
                b = ([f"{100 * e['top_share']:.1f}% of predictions are {e['top_class']}"] if e["top_share"] > TOP_SHARE else []) + ([f"macro-F1 {e['macro_F1']:.4f} below chance {e['chance']:.3f}"] if not a.holdout and e["macro_F1"] < e["chance"] else [])
                if b: why.append(f"round {rnd}: " + " and ".join(b))
        return "; ".join(why) if len(why) == N_COLLAPSE else ""

    def write_results(rows, status, reason):
        meta = dict(run_id=RUN, status=status, reason=reason, setting="loco" if a.holdout else "infed", holdout=a.holdout or "", method=a.method, mu=a.mu if a.method == "fedprox" else "", norm=a.norm, model=a.model, weight=a.weight, seed=a.seed, lr=a.lr, clip=a.clip, rounds=a.rounds, rounds_done=R[-1]["round"], excluded="+".join(sorted(a.exclude)), lodo_test=a.lodo_test if a.holdout else "", clients="+".join(CLIENTS), comm_MB_round=round(mb, 3), hours=round(used / 3600, 3))
        cols = list(meta) + ["test_set", "bn", "variant", "macro_F1", "ci95_low", "ci95_high", "n_images", "n_excluded", "n_test_groups", "min_groups_per_class", "accuracy", "worst_client", "worst_macro_F1", "per_class_F1", "em_prior"]
        new = pd.DataFrame([{**meta, **e} for e in rows]).reindex(columns=cols); old = pd.read_csv(RES) if RES.exists() else None; t = RES.with_suffix(".tmp"); (new if old is None else pd.concat([old, new])).to_csv(t, index=False); return t

    def abort(rec, reason):
        R.append(rec); pd.DataFrame(R).to_csv(rcsv, index=False); pd.DataFrame(E).to_csv(ecsv, index=False)
        os.replace(write_results([{}], "aborted", reason), RES); ck.unlink(missing_ok=True); print(f"[aborted] {RUN}: {reason}", flush=True); return 4

    frame = pd.concat(frames, ignore_index=True); cut = np.cumsum([0] + n_img); rows_of = [np.arange(cut[k], cut[k + 1]) for k in range(N)]
    sampler = RoundSampler(rows_of, start); it = iter(DataLoader(TrainImages(frame), batch_sampler=sampler, num_workers=a.workers, pin_memory=AMP)) if start < a.rounds else None; began = start; last = []

    # ---------- rounds ----------
    for r in range(start, a.rounds):
        if (a.deadline and time.time() > a.deadline) or (a.stop_after and r - began >= a.stop_after):
            save(r); print(f"[stop] time limit: {r} of {a.rounds} rounds done. Rerun the same command to continue."); return 3
        t0 = time.time(); lr = 0.5 * a.lr * (1 + math.cos(math.pi * r / a.rounds)); up, newc, rec, n_skip, n_step = [], [], dict(round=r + 1, lr=lr), 0, 0
        for k in range(N):
            model.load_state_dict({**server, **(own[k] or {})}); model.train()
            if frozen:
                for m in model.modules():
                    if isinstance(m, nn.BatchNorm2d): m.eval()
            opt = torch.optim.SGD(model.parameters(), lr=lr, momentum=a.momentum, weight_decay=a.wd)
            ps, names = list(params.values()), list(params); ref = [server[n] for n in names]; corr = [cg[n] - cc[k][n] for n in names] if scaf else None; acc = [torch.zeros_like(x) for x in ps] if scaf else None
            tot, n, steps, skipped, clipped, gsum = torch.zeros((), device=DEV), 0, 0, 0, 0, 0.0
            for _ in range(len(sampler.client_batches(r, k))):
                x, y = next(it); x, y = x.to(DEV, non_blocking=True), y.to(DEV, non_blocking=True); opt.zero_grad(set_to_none=True)
                with torch.autocast("cuda", dtype=torch.float16, enabled=AMP): out = model(x)
                loss = crit(out.float() + masks[k], y); scaler.scale(loss).backward(); scaler.unscale_(opt)
                gr = [q.grad for q in ps]; gn = grad_norm(gr); good = bool(torch.isfinite(gn))
                if good:
                    if scaf: torch._foreach_add_(acc, torch._foreach_mul(gr, clip_factor(gn))); torch._foreach_add_(gr, corr)
                    if a.method == "fedprox": torch._foreach_add_(gr, torch._foreach_sub([q.detach() for q in ps], ref), alpha=a.mu)
                    if scaf or a.method == "fedprox": gn = grad_norm(gr)
                    c = clip_factor(gn); torch._foreach_mul_(gr, c); scaler.step(opt); clipped += bool(c < 1); gsum += float(gn)
                scaler.update(); steps += good; skipped += not good; tot += loss.detach() * len(y); n += len(y)
            L = float(tot) / n
            d = UNITS[k]; rec[f"loss_{d}"] = L; rec[f"skipped_pct_{d}"] = round(100 * skipped / (steps + skipped), 2); rec[f"clipped_pct_{d}"] = round(100 * clipped / max(steps, 1), 2); rec[f"grad_norm_{d}"] = round(gsum / max(steps, 1), 4)
            n_skip += skipped; n_step += steps + skipped
            if not math.isfinite(L): return abort(rec, f"non-finite training loss in round {r + 1}, client {d}")
            s = snap(model); up.append(s)
            if scaf: newc.append({q: g / max(steps, 1) for q, g in zip(names, acc)})
            if a.method == "fedbn": own[k] = {q: s[q] for q in bnk}
            if a.method == "local": own[k] = s
        rec["skipped_pct"] = round(100 * n_skip / n_step, 2)
        if n_skip > 0.5 * n_step: return abort(rec, f"{n_skip} of {n_step} optimizer steps ({100 * n_skip / n_step:.0f}%) skipped because of inf/NaN gradients in round {r + 1}")
        if a.method != "local": server = {**server, **average(up, w, shared)}
        if scaf: cc = newc; cg = {q: sum(wi * c[q] for wi, c in zip(w, cc)) for q in names}
        rec["train_sec"] = round(time.time() - t0, 2)
        if (r + 1) % a.eval_every == 0 or r + 1 == a.rounds: last = evaluate(r + 1, r + 1 == a.rounds)
        rec.update(sec=round(time.time() - t0, 2), comm_MB=round(mb, 3), comm_MB_total=round(mb * (r + 1), 1)); R.append(rec); used += time.time() - t0
        if last and last[0]["round"] == r + 1 < a.rounds and collapsed():  # stop here: score this round again, now with CIs and saved predictions
            E[:] = [e for e in E if e["round"] != r + 1]; last = evaluate(r + 1, True); save(r + 1); break
        if (r + 1) % a.ckpt_every == 0 or r + 1 == a.rounds: save(r + 1)
        if r - began in (0, 2) or (r + 1) % 10 == 0: print(f"  round {r + 1}/{a.rounds} lr {lr:.5f} loss {np.mean([rec[f'loss_{d}'] for d in UNITS]):.4f} skipped {rec['skipped_pct']:.1f}% {rec['sec']:.1f}s, about {(time.time()-t0)*(a.rounds-r-1)/60:.0f} min left", flush=True)
    if not last: last = [e for e in E if e["round"] == a.rounds]  # stopped between the last save and the results file
    why = collapsed(); t = write_results(last, "collapsed" if why else "finished", why); keep = dict(server=server, own=own, clients=CLIENTS, weights=w, sig=SIG); torch.save(keep, OUT / "fl_ckpt" / f"{RUN}_final.pt"); os.replace(t, RES); ck.unlink(missing_ok=True); print(f"[collapsed] {RUN}, stopped after round {R[-1]['round']}: {why}" if why else f"[done] {RUN}: {used/60:.1f} min", flush=True); return 5 if why else 0


def summarize():
    if not RES.exists(): return
    r = pd.read_csv(RES, keep_default_na=False); num = lambda v: f"{float(v):.4f}" if v != "" else "-"; f = lambda x: f"{num(x.macro_F1)} [{num(x.ci95_low)}–{num(x.ci95_high)}]" if x is not None else "-"
    L = ["# Federated results" + (" (DRY RUN, numbers are meaningless)" if a.dry_run else ""), "", "Macro-F1 after the last round [95% CI from 1,000 resamples of test groups]. One training seed per row. standard / oracle / em are defined in label_shift.py; adabn and em use all unlabelled test images.", ""]
    def pick(q, **k):
        for c, v in k.items(): q = q[q[c] == v]
        return next(q.itertuples(), None)
    bad = r[r.status == "aborted"]; r = r[r.status != "aborted"]
    if len(bad): L += ["## Aborted runs (no score)", "", "| run | reason |", "|---|---|"] + [f"| {x.run_id} | {x.reason} |" for x in bad.itertuples()] + [""]
    col = r[r.status == "collapsed"].drop_duplicates("run_id")
    if len(col): L += ["## Collapsed runs (stopped early; scores below are from the round where the run stopped)", "", "| run | stopped after round | reason |", "|---|---|---|"] + [f"| {x.run_id} | {float(x.rounds_done):.0f} | {x.reason} |" for x in col.itertuples()] + [""]
    lab = lambda x, mark=True: f"{x.method}{' (AdaBN)' if x.setting == 'infed' and x.bn == 'adabn' else ''}{f' **COLLAPSED, round {float(x.rounds_done):.0f}**' if mark and x.status == 'collapsed' else ''}{f' mu={x.mu}' if x.mu != '' else ''}{f' (without {x.excluded})' if x.excluded else ''}{f' lr={x.lr:g}' if x.lr != 0.01 else ''}{f' clip={x.clip:g}' if x.clip != 5 else ''}{' (test split only)' if x.lodo_test == 'split' else ''} | {x.norm} | {x.model} | {x.weight} | {x.seed}"
    i = r[r.setting == "infed"]
    if len(i):
        ds = sorted(set(i.test_set) - {"MEAN"})
        for v in VARIANTS:
            L += [f"## In federation, {v}", "", "| method | norm | model | weights | seed | mean over clients | worst client | " + " | ".join(ds) + " | MB/round |", "|" + "---|" * (8 + len(ds))]
            for _, q in i[i.variant == v].groupby(["run_id", "bn"], sort=False): m = pick(q, test_set="MEAN"); L.append(f"| {lab(m)} | {f(m)} | {m.worst_client} {num(m.worst_macro_F1)} | " + " | ".join(f(pick(q, test_set=d)) for d in ds) + f" | {m.comm_MB_round} |")
            L.append("")
    o = r[r.setting == "loco"]
    if len(o):
        L += ["## Leave one client out (LOCO)", "", "| held out | method | norm | model | weights | seed | BN at test time | standard | oracle | em | images / groups | MB/round |", "|" + "---|" * 12]
        for (_, _), q in o.groupby(["run_id", "bn"], sort=False): x = pick(q, variant="standard"); L.append(f"| {x.holdout} | {lab(x)} | {x.bn} | " + " | ".join(f(pick(q, variant=v)) for v in VARIANTS) + f" | {x.n_images} / {float(x.n_test_groups):.0f} | {x.comm_MB_round} |")
        L += ["", "Mean over held-out datasets, only for settings with at least two:", "", "| method | norm | model | weights | seed | BN at test time | held-out sets | standard | oracle | em |", "|" + "---|" * 10]
        for _, q in o.groupby(["method", "mu", "norm", "model", "weight", "seed", "lr", "clip", "rounds", "excluded", "lodo_test", "bn"], sort=False):
            if q.holdout.nunique() > 1: x = next(q.itertuples()); nc = q[q.status == "collapsed"].holdout.nunique(); L.append(f"| {lab(x, False)} | {x.bn} | {q.holdout.nunique()}{f' ({nc} collapsed)' if nc else ''} | " + " | ".join(f"{q[q.variant == v].macro_F1.astype(float).mean():.4f}" for v in VARIANTS) + " |")
    (OUT / "results.md").write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    code = main(); summarize(); sys.exit(code)
