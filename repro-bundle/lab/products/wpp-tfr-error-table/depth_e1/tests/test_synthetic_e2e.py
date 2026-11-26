"""End-to-end dry run on a synthetic F2: strong ρ → GO, ρ=0 → KILL. No real F2."""

import numpy as np
import pandas as pd

from depth_e1.analyze import attach_synthetic_future, emit_from_panel
from depth_e1.decide import apply_shared_revision_qualifier, decide


def _toy_panel(n=160, seed=11):
    rng = np.random.default_rng(seed)
    logw = rng.normal(loc=-0.8, scale=0.2, size=n)
    # |e_past| slightly related to width
    abs_past = 0.1 + np.exp(0.3 * logw) * rng.uniform(0.2, 1.2, size=n)
    signs = rng.choice(np.array([-1.0, 1.0]), size=n)
    recency = rng.uniform(0.5, 20.0, size=n)
    revision = rng.normal(scale=0.05, size=n)
    return pd.DataFrame(
        {
            "country_code": np.arange(n),
            "name": [f"c{i}" for i in range(n)],
            "e_past": signs * abs_past,
            "log_width80": logw,
            "width80": np.exp(logw),
            "log_width95": logw + np.log(1.53),
            "width95": np.exp(logw + np.log(1.53)),
            "width80_f1": np.exp(logw) * 1.1,
            "revision": revision,
            "years_since": recency,
            "e_s1": signs * abs_past * 0.5,
            "e_s2": signs * abs_past * 0.8,
        }
    )


def test_synthetic_strong_rho_goes_and_null_kills(monkeypatch):
    # Never call the real F2 loader, even if a verified manifest exists.
    monkeypatch.setattr("depth_e1.wpp_io.official_unlocked", lambda: False)

    def _no_real_f2(*_a, **_k):
        raise AssertionError("real future_window_frame was called")

    monkeypatch.setattr("depth_e1.wpp_io.future_window_frame", _no_real_f2)
    monkeypatch.setattr("depth_e1.analyze.future_window_frame", _no_real_f2)

    base = _toy_panel()
    strong = attach_synthetic_future(base, rho=0.70, seed=20261119)
    null = attach_synthetic_future(base, rho=0.0, seed=20261119)
    # The synthetic helper must not have called the real loader either
    assert "synthetic" in strong.attrs

    go = emit_from_panel(strong, B=400, seed=20261119, future_errors_loaded=False, synthetic=True)
    kill = emit_from_panel(null, B=400, seed=20261119, future_errors_loaded=False, synthetic=True)

    assert go["future_errors_loaded"] is False
    assert kill["future_errors_loaded"] is False
    assert go["n_countries_primary"] == 160
    assert go["primary_decide"] == "GO"
    assert go["partial_abs_given_logwidth80_lo"] >= 0.1
    assert go["verdict"] in {"GO", "GO_QUALIFIED_SHARED_REVISION"}
    assert kill["primary_decide"] == "KILL"
    assert kill["partial_abs_given_logwidth80_lo"] < 0.1
    assert kill["verdict"] == "KILL"  # qualifier cannot upgrade
    # decide() agrees with the emitted primary call
    assert decide(go["partial_abs_given_logwidth80_lo"], go["n_countries_primary"]) == "GO"
    assert decide(kill["partial_abs_given_logwidth80_lo"], kill["n_countries_primary"]) == "KILL"
    # qualifier is applied, never upgrades
    qlo = kill.get("partial_abs_given_logwidth80_and_revision_lo")
    assert apply_shared_revision_qualifier("KILL", qlo, kill["n_countries_primary"]) == "KILL"


def test_synthetic_cli_smoke(tmp_path):
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
    import run_official as ro

    out = tmp_path / "syn.json"
    # Small B so the CLI smoke stays cheap; still the official emit path.
    rc = ro.main(["--synthetic", "--rho", "0.7", "--B", "80", "--seed", "1", "--out", str(out)])
    assert rc == 0
    text = out.read_text(encoding="utf-8")
    assert "partial_abs_given_logwidth80_lo" in text
    assert "future_errors_loaded" in text
    assert '"future_errors_loaded": false' in text or '"future_errors_loaded": false'.replace(" ", "") in text.replace(" ", "")
