import numpy as np

from depth_g0.partial import bootstrap_corr, partial_spearman, pearson, rankdata, spearman


def test_rankdata_ties_average():
    r = rankdata(np.array([3.0, 1.0, 1.0, 2.0]))
    # values 1,1,2,3 → ranks 1.5, 1.5, 3, 4
    np.testing.assert_allclose(r, [4.0, 1.5, 1.5, 3.0])


def test_spearman_perfect():
    x = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
    assert abs(spearman(x, x) - 1.0) < 1e-12
    assert abs(spearman(x, -x) + 1.0) < 1e-12


def test_partial_recovers_residual_correlation():
    rng = np.random.default_rng(0)
    n = 400
    z = rng.normal(size=(n, 2))
    e1 = rng.normal(size=n)
    rho = 0.6
    e2 = rho * e1 + np.sqrt(1 - rho**2) * rng.normal(size=n)
    y1 = e1 + 0.8 * z[:, 0] + 0.5 * z[:, 1]
    y2 = e2 + 0.8 * z[:, 0] + 0.5 * z[:, 1]
    raw = spearman(y1, y2)
    part = partial_spearman(y1, y2, z)
    assert raw > part
    assert abs(part - rho) < 0.08


def test_bootstrap_ci_covers_point_and_seed_reproducible():
    rng = np.random.default_rng(1)
    n = 80
    x = rng.normal(size=n)
    y = 0.4 * x + rng.normal(size=n)
    a = bootstrap_corr(x, y, None, B=200, seed=123, partial=False)
    b = bootstrap_corr(x, y, None, B=200, seed=123, partial=False)
    assert a.rho == b.rho and a.lo == b.lo and a.hi == b.hi
    assert a.lo <= a.rho <= a.hi
    assert a.n == n
