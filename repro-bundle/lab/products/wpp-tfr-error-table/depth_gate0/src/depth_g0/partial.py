"""Partial Spearman (rank-residual Pearson) and country bootstrap CIs."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


def rankdata(x: np.ndarray) -> np.ndarray:
    """Average ranks for ties, 1-based, matching scipy.stats.rankdata(method='average')."""
    x = np.asarray(x, dtype=float)
    n = x.size
    order = np.argsort(x, kind="mergesort")
    ranks = np.empty(n, dtype=float)
    sx = x[order]
    i = 0
    while i < n:
        j = i + 1
        while j < n and sx[j] == sx[i]:
            j += 1
        # average of 1-based ranks i+1 .. j
        avg = 0.5 * ((i + 1) + j)
        ranks[order[i:j]] = avg
        i = j
    return ranks


def pearson(x: np.ndarray, y: np.ndarray) -> float:
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    x = x - x.mean()
    y = y - y.mean()
    denom = np.sqrt((x * x).sum() * (y * y).sum())
    if denom == 0 or not np.isfinite(denom):
        return float("nan")
    return float((x * y).sum() / denom)


def spearman(x: np.ndarray, y: np.ndarray) -> float:
    return pearson(rankdata(x), rankdata(y))


def _residualize(y: np.ndarray, z: np.ndarray | None) -> np.ndarray:
    """Residualize ranks of y on an intercept plus ranks of each Z column."""
    ry = rankdata(y)
    if z is None or z.size == 0:
        return ry
    z = np.asarray(z, dtype=float)
    if z.ndim == 1:
        z = z.reshape(-1, 1)
    cols = [rankdata(z[:, j]) for j in range(z.shape[1])]
    # Drop constant columns (all ranks equal)
    kept = []
    for c in cols:
        if np.nanstd(c) > 0:
            kept.append(c)
    x = np.column_stack([np.ones(ry.size)] + kept)
    coef, *_ = np.linalg.lstsq(x, ry, rcond=None)
    return ry - x @ coef


def partial_spearman(y1: np.ndarray, y2: np.ndarray, z: np.ndarray | None) -> float:
    """Pearson correlation of rank-residuals of y1 and y2 on rank(Z)."""
    e1 = _residualize(y1, z)
    e2 = _residualize(y2, z)
    return pearson(e1, e2)


@dataclass
class CorrResult:
    rho: float
    lo: float
    hi: float
    n: int
    B: int
    seed: int


def bootstrap_corr(
    y1: np.ndarray,
    y2: np.ndarray,
    z: np.ndarray | None,
    B: int,
    seed: int,
    partial: bool,
) -> CorrResult:
    """Country bootstrap; ranks and residualization are recomputed each draw.

    Percentile CI: numpy percentile linear interpolation at 2.5 and 97.5.
    """
    y1 = np.asarray(y1, dtype=float)
    y2 = np.asarray(y2, dtype=float)
    n = y1.size
    point = partial_spearman(y1, y2, z) if partial else spearman(y1, y2)
    rng = np.random.default_rng(seed)
    rhos = np.empty(B, dtype=float)
    for b in range(B):
        idx = rng.integers(0, n, n)
        z_b = None if z is None else np.asarray(z)[idx]
        if partial:
            rhos[b] = partial_spearman(y1[idx], y2[idx], z_b)
        else:
            rhos[b] = spearman(y1[idx], y2[idx])
    lo, hi = np.percentile(rhos, [2.5, 97.5])
    return CorrResult(rho=float(point), lo=float(lo), hi=float(hi), n=n, B=B, seed=seed)
