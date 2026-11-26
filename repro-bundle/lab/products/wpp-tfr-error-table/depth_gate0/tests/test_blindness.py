"""Official path refuses without a verified manifest; no F2 error is computed."""

import json
from pathlib import Path

import pytest

from depth_g0.constants import ROOT
from depth_g0.manifest import official_unlocked, verify_manifest
from depth_g0.wpp_io import BlindnessError, future_window_frame, load_feeder

SCRIPTS = ROOT / "scripts"


def test_future_window_refuses_without_unlock(monkeypatch):
    monkeypatch.setattr("depth_g0.wpp_io.official_unlocked", lambda: False)
    with pytest.raises(BlindnessError, match="before the manifest verifies"):
        future_window_frame(load_feeder(), require_unlock=True)


def test_run_official_without_flag_refuses():
    import runpy
    import sys

    # Import the script's main via path
    sys.path.insert(0, str(SCRIPTS))
    import run_official as ro

    rc = ro.main([])
    assert rc == 2


def test_run_official_without_manifest_refuses(tmp_path, monkeypatch):
    monkeypatch.setattr(
        "depth_g0.manifest.verify_manifest",
        lambda path=None, root=None: (False, ["manifest missing"], ""),
    )
    monkeypatch.setattr("depth_g0.manifest.official_unlocked", lambda path=None, root=None: False)
    import sys

    sys.path.insert(0, str(SCRIPTS))
    import run_official as ro

    rc = ro.main(["--official"])
    assert rc == 3


def test_official_unlocked_false_when_manifest_absent(tmp_path, monkeypatch):
    missing = tmp_path / "MANIFEST.sha256"
    monkeypatch.setattr("depth_g0.manifest.MANIFEST_PATH", missing)
    # verify_manifest uses MANIFEST_PATH from constants unless passed
    ok, issues, digest = verify_manifest(path=missing, root=ROOT)
    assert ok is False
    assert any("missing" in i for i in issues)
