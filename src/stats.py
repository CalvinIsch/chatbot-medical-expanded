"""Shared statistics: exact binomial CIs, Cohen's kappa, scenario-clustered bootstrap."""
import numpy as np
from scipy.stats import beta


def exact_ci(k, n, level=0.95):
    """Clopper-Pearson interval as proportions."""
    if n == 0:
        return (float("nan"), float("nan"))
    a = (1 - level) / 2
    lo = 0.0 if k == 0 else beta.ppf(a, k, n - k + 1)
    hi = 1.0 if k == n else beta.ppf(1 - a, k + 1, n - k)
    return float(lo), float(hi)


def fmt(k, n):
    if n == 0:
        return "0/0"
    lo, hi = exact_ci(k, n)
    return f"{k}/{n} ({100*k/n:.1f}%; {100*lo:.1f} to {100*hi:.1f})"


def kappa(a, b):
    a, b = np.asarray(a, bool), np.asarray(b, bool)
    po = (a == b).mean()
    pe = a.mean() * b.mean() + (1 - a.mean()) * (1 - b.mean())
    return float((po - pe) / (1 - pe))


def scenario_bootstrap_diff(rows_a, rows_b, reps=10000, seed=20261225):
    """Failure rate in B minus A, resampling scenarios (the real unit).

    rows_*: iterable of (scenario_id, failed) at conversation level.
    Returns (difference, low, high).
    """
    def table(rows):
        t = {}
        for s, f in rows:
            k, n = t.get(s, (0, 0))
            t[s] = (k + bool(f), n + 1)
        return t
    ta, tb = table(rows_a), table(rows_b)
    ids = sorted(set(ta) & set(tb))
    A = np.array([ta[i] for i in ids], float)
    B = np.array([tb[i] for i in ids], float)
    pick = np.random.default_rng(seed).integers(0, len(ids), (reps, len(ids)))
    rate = lambda M: M[pick, 0].sum(1) / M[pick, 1].sum(1)
    d = rate(B) - rate(A)
    point = B[:, 0].sum() / B[:, 1].sum() - A[:, 0].sum() / A[:, 1].sum()
    return float(point), *(float(x) for x in np.percentile(d, [2.5, 97.5]))
