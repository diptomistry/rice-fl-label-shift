"""Label-shift variants and group bootstrap, shared by 10_label_shift.py and fl_sim.py. Numpy only.
standard  argmax over the classes the model was trained on
oracle    argmax restricted to the classes that exist in the test dataset (uses knowledge of its label set)
em        Saerens et al. (2002) EM prior correction: start from the training prior, estimate the test prior from the
          unlabelled test logits, rescale the posteriors, argmax. Transductive: it sees all test images at once, no labels.
          It assumes p(x|y) is equal in training and test and that the softmax is calibrated. Neither is guaranteed here."""
import numpy as np

VARIANTS = ("standard", "oracle", "em")


def softmax(z):
    z = z - z.max(1, keepdims=True); e = np.exp(z); return e / e.sum(1, keepdims=True)


def restrict(logits, allowed):
    """Set the logits of classes outside `allowed` (class indices) to -inf."""
    z = np.full(logits.shape, -np.inf); a = sorted(allowed); z[:, a] = np.asarray(logits, np.float64)[:, a]; return z


def em_prior(p, prior, tol=1e-8, max_iter=10000):
    """p: n x k posteriors under `prior`. Returns (corrected posteriors, estimated test prior, iterations, converged)."""
    s = prior > 0; q = prior.astype(float).copy()
    for it in range(1, max_iter + 1):
        r = np.zeros_like(p); r[:, s] = p[:, s] * (q[s] / prior[s]); r /= r.sum(1, keepdims=True)
        new = r.mean(0); d = np.abs(new - q).max(); q = new
        if d < tol: return r, q, it, True
    return r, q, max_iter, False


def predict_variants(logits, model_classes, test_classes, prior):
    """Returns ({variant: predicted class index}, EM info). prior: training class prior, length k, zero outside model_classes."""
    z = restrict(logits, model_classes); both = set(model_classes) & set(test_classes)
    r, q, it, ok = em_prior(softmax(z), np.asarray(prior, float) / np.sum(prior))
    return dict(standard=z.argmax(1), oracle=restrict(logits, both).argmax(1), em=r.argmax(1)), dict(em_prior=q, em_iter=it, em_converged=ok)


def boot_f1(y, preds, groups, scored, k, seed=0, reps=1000):
    """Macro-F1 in `reps` group resamples, same formula and random draws as train_baseline.group_ci. `preds` is a dict;
    every entry gets the same resamples, so differences between entries are paired."""
    u, g = np.unique(groups, return_inverse=True); out = {}
    w = np.random.default_rng(seed).multinomial(len(u), np.full(len(u), 1 / len(u)), size=reps)
    for n, yp in preds.items():
        cm = np.zeros((len(u), k, k)); np.add.at(cm, (g, y, yp), 1); C = np.tensordot(w, cm, axes=1)
        sup, pr = C.sum(2)[:, scored], C.sum(1)[:, scored]; tp = np.einsum("rii->ri", C)[:, scored]
        out[n] = np.nanmean(np.where(sup > 0, 2 * tp / np.maximum(sup + pr, 1), np.nan), axis=1)
    return out


def ci(x): return tuple(float(v) for v in np.nanpercentile(x, [2.5, 97.5]))
