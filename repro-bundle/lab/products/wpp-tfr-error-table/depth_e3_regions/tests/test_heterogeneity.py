"""Permutation heterogeneity: no verdict word; p is small when areas differ, large when they do not."""

import numpy as np
import pandas as pd

from depth_e3.analyze import (
    area_point_partials,
    emit_from_panel,
    permutation_heterogeneity,
    spread_range,
    synthetic_numbers,
)
from depth_e3.wpp_io import tag_source


def _panel(area_rhos: dict[str, float], n_per: dict[str, int], seed: int = 1) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    rows = []
    code = 1
    for area, n in n_per.items():
        r = area_rhos[area]
        logw = rng.normal(size=n)
        e1 = rng.normal(size=n)
        e2 = r * e1 + np.sqrt(max(0.0, 1.0 - r**2)) * rng.normal(size=n)
        for i in range(n):
            rows.append(
                {
                    "country_code": code,
                    "e_past": float(e1[i]),
                    "e_future": float(e2[i]),
                    "log_width": float(logw[i]),
                    "area_name": area,
                }
            )
            code += 1
    return tag_source(pd.DataFrame(rows), "toy")


N_PER = {
    "Africa": 55,
    "Asia": 51,
    "Europe": 39,
    "Latin America and the Caribbean": 38,
}


def test_spread_range():
    assert spread_range({"a": 0.2, "b": 0.5}) == 0.3
    assert spread_range({"a": float("nan")}) != spread_range({"a": float("nan")})  # nan


def test_heterogeneity_p_small_when_areas_differ():
    panel = _panel(
        {
            "Africa": 0.85,
            "Asia": 0.0,
            "Europe": 0.0,
            "Latin America and the Caribbean": 0.0,
        },
        N_PER,
        seed=7,
    )
    het = permutation_heterogeneity(panel, B=400, seed=20261119)
    assert het["B"] == 400
    assert het["seed"] == 20261119
    assert het["observed_spread"] > 0.4
    assert het["p"] < 0.05


def test_heterogeneity_p_large_when_areas_alike():
    panel = _panel(
        {a: 0.6 for a in N_PER},
        N_PER,
        seed=7,
    )
    het = permutation_heterogeneity(panel, B=400, seed=20261119)
    assert het["p"] > 0.1


def test_seed_reproducible():
    panel = _panel({a: 0.4 for a in N_PER}, N_PER, seed=3)
    a = permutation_heterogeneity(panel, B=200, seed=11)
    b = permutation_heterogeneity(panel, B=200, seed=11)
    assert a["p"] == b["p"] and a["observed_spread"] == b["observed_spread"]


def test_emit_has_no_verdict_word():
    panel = _panel({a: 0.5 for a in N_PER}, N_PER, seed=2)
    out = emit_from_panel(
        panel, B=80, seed=20261119, synthetic=True, future_errors_loaded=False, het_B=80, het_seed=20261119
    )
    assert "verdict" not in out
    assert "primary_decide" not in out
    assert "kill_wording" not in out
    text = str(out)
    assert " GO" not in text and "'GO'" not in text and '"GO"' not in text
    assert "KILL" not in text
    assert "heterogeneity" in out
    assert "p" in out["heterogeneity"]
    assert out["window_label"] == "same 2021–23 window as E1 (seen in aggregate)"
    for rec in out["areas"].values():
        assert "verdict" not in rec
