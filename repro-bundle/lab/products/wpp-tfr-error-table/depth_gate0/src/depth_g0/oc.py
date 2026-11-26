"""Outcome-blind operating characteristic: synthetic residual correlations only.

Does not load or compute future-window (F2) errors.
"""

from __future__ import annotations

import numpy as np

from depth_g0.constants import BOOTSTRAP_SEED, KILL_LO_THRESHOLD
from depth_g0.decide import decide
from depth_g0.partial import bootstrap_corr


def simulate_panel(n: int, true_partial: float, seed: int, z_dim: int = 2) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Draw residual correlation true_partial after two standard-normal covariates.

    Construct e1, e2 with corr ρ, then add linear effects of Z so the
    *partial* (after residualizing on Z) equals ρ. Z is Gaussian.
    """
    rng = np.random.default_rng(seed)
    z = rng.normal(size=(n, z_dim))
    # latent residuals with correlation true_partial
    e1 = rng.normal(size=n)
    e2 = true_partial * e1 + np.sqrt(max(0.0, 1.0 - true_partial**2)) * rng.normal(size=n)
    # add covariate leakage (same coefficients) so raw corr > partial
    beta = np.array([0.6, 0.4][:z_dim], dtype=float)
    y1 = e1 + z @ beta
    y2 = e2 + z @ beta
    return y1, y2, z


def operating_characteristic(
    n: int = 200,
    B: int = 1000,
    seed: int = BOOTSTRAP_SEED,
    rhos: tuple[float, ...] = (0.0, 0.2, 0.3, 0.4, 0.5, 0.6),
    n_reps: int = 200,
    min_n: int = 100,
) -> dict:
    """Monte Carlo P(GO) / P(KILL) at each true partial ρ. Outcome-blind (synthetic).

    n_reps is the number of independent panels; each uses B bootstrap draws.
    Wald approximation is also reported: SE ≈ 1/sqrt(n-3).
    """
    wald_se = 1.0 / np.sqrt(n - 3)
    out = {
        "n": n,
        "B_inner": B,
        "n_reps": n_reps,
        "seed": seed,
        "threshold": KILL_LO_THRESHOLD,
        "wald_se": float(wald_se),
        "wald_p_go": {},
        "mc_p_go": {},
        "mc_p_kill": {},
        "mc_p_notevaluatable": {},
        "mc_mean_lo": {},
        "note": (
            "Synthetic residual Spearman OC; no F2 / future-window errors used. "
            "Wald P(GO) is P(hatρ - 1.96*SE >= threshold) under N(true, SE^2), "
            "SE=1/sqrt(n-3), labeled a Wald approximation."
        ),
    }
    from math import erf

    def wald_pgo(true_rho: float) -> float:
        # P(hat >= threshold + 1.96*se)
        cut = KILL_LO_THRESHOLD + 1.96 * wald_se
        z = (cut - true_rho) / wald_se
        # 1 - Phi(z)
        return float(0.5 * (1.0 - erf(z / np.sqrt(2.0))))

    for rho in rhos:
        key = f"{rho:.1f}"
        out["wald_p_go"][key] = wald_pgo(rho)
        go = kill = ne = 0
        los = []
        for r in range(n_reps):
            y1, y2, z = simulate_panel(n, rho, seed + 10007 * (r + 1) + int(1000 * rho))
            res = bootstrap_corr(y1, y2, z, B=B, seed=seed + r, partial=True)
            verdict = decide(res.lo, res.n, min_n=min_n)
            los.append(res.lo)
            if verdict == "GO":
                go += 1
            elif verdict == "KILL":
                kill += 1
            else:
                ne += 1
        out["mc_p_go"][key] = go / n_reps
        out["mc_p_kill"][key] = kill / n_reps
        out["mc_p_notevaluatable"][key] = ne / n_reps
        out["mc_mean_lo"][key] = float(np.mean(los))
    return out
