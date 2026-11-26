"""Known partial, ties, constant control, seed determinism, re-rank per draw."""

import numpy as np

import depth_e2.partial as partial_mod
from depth_e2.partial import (
    bootstrap_corr,
    partial_spearman,
    rankdata,
    spearman,
)


def test_rankdata_ties_average():
    r = rankdata(np.array([3.0, 1.0, 1.0, 2.0]))
    np.testing.assert_allclose(r, [4.0, 1.5, 1.5, 3.0])


def test_spearman_perfect():
    x = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
    assert abs(spearman(x, x) - 1.0) < 1e-12
    assert abs(spearman(x, -x) + 1.0) < 1e-12


def test_partial_recovers_residual_correlation():
    rng = np.random.default_rng(0)
    n = 400
    z = rng.normal(size=(n, 1))
    e1 = rng.normal(size=n)
    rho = 0.6
    e2 = rho * e1 + np.sqrt(1 - rho**2) * rng.normal(size=n)
    y1 = e1 + 0.8 * z[:, 0]
    y2 = e2 + 0.8 * z[:, 0]
    raw = spearman(y1, y2)
    part = partial_spearman(y1, y2, z)
    assert raw > part
    assert abs(part - rho) < 0.08


def test_constant_control_equals_spearman():
    rng = np.random.default_rng(2)
    y1 = rng.normal(size=80)
    y2 = 0.4 * y1 + rng.normal(size=80)
    z = np.ones((80, 1))
    assert abs(partial_spearman(y1, y2, z) - spearman(y1, y2)) < 1e-12


def test_bootstrap_ci_covers_point_and_seed_reproducible():
    rng = np.random.default_rng(1)
    n = 80
    x = rng.normal(size=n)
    y = 0.4 * x + rng.normal(size=n)
    a = bootstrap_corr(x, y, None, B=200, seed=123, partial=False)
    b = bootstrap_corr(x, y, None, B=200, seed=123, partial=False)
    assert a.rho == b.rho and a.lo == b.lo and a.hi == b.hi and a.se == b.se
    assert a.lo <= a.rho <= a.hi
    assert a.se > 0
    assert a.n == n


def test_ranks_recomputed_each_bootstrap_draw(monkeypatch):
    calls = {"n": 0}
    real = partial_mod.rankdata

    def counting(x):
        calls["n"] += 1
        return real(x)

    monkeypatch.setattr(partial_mod, "rankdata", counting)
    rng = np.random.default_rng(3)
    y1 = rng.normal(size=40)
    y2 = rng.normal(size=40)
    z = rng.normal(size=(40, 1))
    B = 25
    bootstrap_corr(y1, y2, z, B=B, seed=7, partial=True)
    # Point estimate: residualize y1 and y2 (each ranks y + z) = 4 rankdata calls
    # per residualize? _residualize ranks y and each z column → 2 calls, twice → 4
    # Each of B draws: another 4. Total 4*(B+1).
    assert calls["n"] == 4 * (B + 1)
