"""Official path refuses without a verified manifest; no real F2 is computed when locked."""

import sys

import numpy as np
import pandas as pd
import pytest

from depth_e1.constants import ROOT
from depth_e1.manifest import verify_manifest
from depth_e1.wpp_io import BlindnessError, future_window_frame

SCRIPTS = ROOT / "scripts"


def test_future_window_refuses_without_unlock(monkeypatch):
    monkeypatch.setattr("depth_e1.wpp_io.official_unlocked", lambda: False)
    toy = pd.DataFrame(
        {
            "name": ["A"],
            "country_code": [1],
            "vintage": [2019],
            "kind": ["proj"],
            "period": ["2020-2025"],
            "tfr": [2.0],
        }
    )
    with pytest.raises(BlindnessError, match="before the manifest verifies"):
        future_window_frame(toy, require_unlock=True)


def test_future_window_arithmetic_on_toy_without_unlock():
    """require_unlock=False exercises the official subtraction on a toy feeder, not real F2."""
    rows = []
    for year, tfr, kind, vintage, period in [
        (None, 3.0, "proj", 2019, "2020-2025"),
        (2021, 2.0, "est", 2024, "2021"),
        (2022, 2.0, "est", 2024, "2022"),
        (2023, 2.0, "est", 2024, "2023"),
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
    df = pd.DataFrame(rows)
    out = future_window_frame(df, require_unlock=False)
    assert len(out) == 1
    assert abs(float(out.iloc[0]["e_future"]) - 1.0) < 1e-12  # 3.0 - 2.0


def test_run_official_without_flag_refuses():
    sys.path.insert(0, str(SCRIPTS))
    import run_official as ro

    assert ro.main([]) == 2


def test_run_official_without_manifest_refuses(monkeypatch):
    monkeypatch.setattr(
        "depth_e1.manifest.verify_manifest",
        lambda path=None, root=None: (False, ["manifest missing"], ""),
    )
    monkeypatch.setattr("depth_e1.manifest.official_unlocked", lambda path=None, root=None: False)
    sys.path.insert(0, str(SCRIPTS))
    import run_official as ro

    assert ro.main(["--official"]) == 3


def test_official_unlocked_false_when_manifest_absent(tmp_path):
    missing = tmp_path / "MANIFEST.sha256"
    ok, issues, digest = verify_manifest(path=missing, root=ROOT)
    assert ok is False
    assert any("missing" in i for i in issues)
