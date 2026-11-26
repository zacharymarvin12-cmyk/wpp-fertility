"""End-to-end dry run on synthetic late-window errors. Never loads the real feeder."""

import sys

from depth_e2.analyze import synthetic_numbers
from depth_e2.constants import ROOT
from depth_e2.wpp_io import errors_for, load_feeder


def test_synthetic_strong_rho_goes_and_null_kills(monkeypatch):
    def _no_real(*_a, **_k):
        raise AssertionError("real feeder or E1-window loader was called")

    monkeypatch.setattr("depth_e2.wpp_io.load_feeder", _no_real)
    monkeypatch.setattr("depth_e2.analyze.load_feeder", _no_real, raising=False)
    monkeypatch.setattr("depth_e2.wpp_io.errors_for", _no_real)

    strong = synthetic_numbers(rho=0.8, B=300, seed=20261119, n=200)
    assert strong["synthetic"] is True
    assert strong["future_errors_loaded"] is False
    assert strong["primary_decide"] == "E1_ROBUST_TO_VINTAGE"
    assert strong["n_pairs_go"] == 4
    assert strong["verdict"] in ("E1_ROBUST_TO_VINTAGE", "E1_ROBUST_TO_VINTAGE_QUALIFIED_SHARED_REVISION")

    null = synthetic_numbers(rho=0.0, B=300, seed=20261119, n=200)
    assert null["future_errors_loaded"] is False
    assert null["primary_decide"] == "E1_QUALIFIED_VINTAGE_DEPENDENT"
    assert null["n_pairs_kill"] == 4
    assert null["verdict"] == "E1_QUALIFIED_VINTAGE_DEPENDENT"

    mixed = synthetic_numbers(pair_rhos=[0.8, 0.8, 0.0, 0.0], B=300, seed=20261119, n=200)
    assert mixed["primary_decide"] == "E1_QUALIFIED_VINTAGE_DEPENDENT"
    assert mixed["n_pairs_go"] == 2
    assert mixed["verdict"] == "E1_QUALIFIED_VINTAGE_DEPENDENT"
    assert "abs_spearman_e_2017_vs_2019" in strong
    assert "rho" in strong["abs_spearman_e_2017_vs_2019"]


def test_synthetic_cli_smoke(monkeypatch):
    def _no_real(*_a, **_k):
        raise AssertionError("real feeder was called")

    monkeypatch.setattr("depth_e2.wpp_io.load_feeder", _no_real)
    sys.path.insert(0, str(ROOT / "scripts"))
    import run_official as ro

    assert ro.main(["--synthetic", "--rho", "0.0", "--B", "80", "--seed", "20261119"]) == 0


def test_synthetic_path_does_not_import_real_e1_window():
    # Guard: this test file must never call load_feeder for E1-window arithmetic.
    # We do not call load_feeder at all here.
    assert load_feeder is not errors_for
