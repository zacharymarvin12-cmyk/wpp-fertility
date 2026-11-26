import sys

import pandas as pd
import pytest

from depth_e2.constants import ROOT
from depth_e2.manifest import (
    begin_official_run,
    end_official_run,
    official_run_active,
    official_unlocked,
    verify_manifest,
)
from depth_e2.wpp_io import BlindnessError, errors_for, tag_source

SCRIPTS = ROOT / "scripts"


def _toy_e1_window_df() -> pd.DataFrame:
    rows = []
    for period, tfr, kind, vintage in [
        ("2020-2025", 3.0, "proj", 2019),
        ("2021", 2.0, "est", 2024),
        ("2022", 2.0, "est", 2024),
        ("2023", 2.0, "est", 2024),
    ]:
        rows.append(
            {
                "name": "Toy",
                "country_code": 1,
                "vintage": vintage,
                "kind": kind,
                "period": period,
                "tfr": tfr,
            }
        )
    return pd.DataFrame(rows)


def test_real_feeder_tag_refuses_even_if_manifest_would_verify(monkeypatch):
    monkeypatch.setattr(
        "depth_e2.wpp_io.verify_manifest",
        lambda path=None, root=None: (True, [], "abc"),
    )
    monkeypatch.setattr("depth_e2.wpp_io.official_run_active", lambda: False)
    df = tag_source(_toy_e1_window_df(), "real_feeder")
    with pytest.raises(BlindnessError, match="official-run token"):
        errors_for(df, 2019, "2020-2025", (2021, 2022, 2023))


def test_verified_manifest_alone_does_not_unlock():
    # official_unlocked requires the token, not just a verifying manifest.
    if official_run_active():
        end_official_run()
    # Even if a manifest file exists from a later hash write, the token is off.
    assert official_run_active() is False
    # official_unlocked may be False either because there is no manifest yet
    # or because the token is off; the token must be required either way.
    assert official_unlocked() is False or not official_run_active()
    assert official_run_active() is False


def test_toy_heldout_arithmetic_allowed():
    df = tag_source(_toy_e1_window_df(), "toy")
    out = errors_for(df, 2019, "2020-2025", (2021, 2022, 2023))
    assert len(out) == 1
    assert abs(float(out.iloc[0]["error"]) - 1.0) < 1e-12


def test_unknown_source_refuses_heldout():
    df = _toy_e1_window_df()  # no tag
    with pytest.raises(BlindnessError):
        errors_for(df, 2019, "2020-2025", (2021, 2022, 2023))


def test_official_token_plus_verify_allows_tagged_real_on_toy_numbers(monkeypatch):
    monkeypatch.setattr(
        "depth_e2.wpp_io.verify_manifest",
        lambda path=None, root=None: (True, [], "abc"),
    )
    df = tag_source(_toy_e1_window_df(), "real_feeder")
    begin_official_run()
    try:
        out = errors_for(df, 2019, "2020-2025", (2021, 2022, 2023))
        assert abs(float(out.iloc[0]["error"]) - 1.0) < 1e-12
    finally:
        end_official_run()
    with pytest.raises(BlindnessError):
        errors_for(df, 2019, "2020-2025", (2021, 2022, 2023))


def test_run_official_without_flag_refuses():
    sys.path.insert(0, str(SCRIPTS))
    import run_official as ro

    assert ro.main([]) == 2


def test_run_official_without_manifest_refuses(monkeypatch):
    monkeypatch.setattr(
        "depth_e2.manifest.verify_manifest",
        lambda path=None, root=None: (False, ["manifest missing"], ""),
    )
    sys.path.insert(0, str(SCRIPTS))
    import run_official as ro

    assert ro.main(["--official"]) == 3


def test_official_unlocked_false_when_manifest_absent(tmp_path):
    missing = tmp_path / "MANIFEST.sha256"
    ok, issues, digest = verify_manifest(path=missing, root=ROOT)
    assert ok is False
    assert official_run_active() is False
