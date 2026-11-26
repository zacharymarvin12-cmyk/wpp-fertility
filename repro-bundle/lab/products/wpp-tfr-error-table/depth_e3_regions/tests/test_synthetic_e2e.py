"""End-to-end dry run on synthetic E1-window errors. Never loads the real feeder."""

import sys

from depth_e3.analyze import synthetic_numbers
from depth_e3.constants import ROOT


def test_synthetic_emits_partials_and_heterogeneity(monkeypatch):
    def _no_real(*_a, **_k):
        raise AssertionError("real feeder or E1-window loader was called")

    monkeypatch.setattr("depth_e3.wpp_io.load_feeder", _no_real)
    monkeypatch.setattr("depth_e3.wpp_io.errors_for", _no_real)

    strong = synthetic_numbers(rho=0.8, B=80, seed=20261119, het_B=120)
    assert strong["synthetic"] is True
    assert strong["future_errors_loaded"] is False
    assert "verdict" not in strong
    assert "primary_decide" not in strong
    assert "heterogeneity" in strong
    assert "p" in strong["heterogeneity"]
    assert strong["areas"]["Africa"]["n"] == 55
    assert "lo" in strong["areas"]["Africa"]
    assert strong["window_label"] == "same 2021–23 window as E1 (seen in aggregate)"

    split = synthetic_numbers(
        area_rhos={
            "Africa": 0.9,
            "Asia": 0.0,
            "Europe": 0.0,
            "Latin America and the Caribbean": 0.0,
            "Oceania": 0.0,
            "Northern America": 0.0,
        },
        B=80,
        seed=20261119,
        het_B=200,
    )
    assert split["heterogeneity"]["p"] < 0.05


def test_synthetic_cli_smoke(monkeypatch):
    def _no_real(*_a, **_k):
        raise AssertionError("real feeder was called")

    monkeypatch.setattr("depth_e3.wpp_io.load_feeder", _no_real)
    sys.path.insert(0, str(ROOT / "scripts"))
    import run_official as ro

    assert ro.main(["--synthetic", "--rho", "0.0", "--B", "60", "--seed", "20261119"]) == 0
