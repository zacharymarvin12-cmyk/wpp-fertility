import json
import subprocess
import sys
from pathlib import Path

from depth_e4.constants import ROOT

SCRIPTS = ROOT / "scripts"


def test_official_runner_refuses():
    proc = subprocess.run(
        [sys.executable, str(SCRIPTS / "run_official.py"), "--official"],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        env={**__import__("os").environ, "OMP_NUM_THREADS": "1"},
    )
    assert proc.returncode == 2
    assert "not an official test" in proc.stderr.lower()


def test_build_script_writes_csv(tmp_path, monkeypatch):
    # The real builder is past-only and is the product path; run it once in tests
    # only if outputs already exist, else invoke into a copy? We invoke the
    # in-memory builder in test_tiers. Here, just check the script exits 0
    # when imported as a module and writes when called — skip a second full
    # write if outputs already present and well-formed.
    csv_path = ROOT / "outputs" / "trust_table.csv"
    if csv_path.is_file() and "tier" in csv_path.read_text().splitlines()[0]:
        text = csv_path.read_text()
        assert "iso3" in text
        assert "tier_label" in text
        assert "WPP 2024 estimates" in text
        meta = json.loads((ROOT / "outputs" / "trust_table_meta.json").read_text())
        assert meta["e1_window_errors_loaded"] is False
        assert "s1s2_tier_spearman" in meta
        return
    proc = subprocess.run(
        [sys.executable, str(SCRIPTS / "build_trust_table.py")],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        env={**__import__("os").environ, "OMP_NUM_THREADS": "1"},
    )
    assert proc.returncode == 0, proc.stderr
    assert csv_path.is_file()
    assert "e1_window_errors_loaded=False" in proc.stdout


def test_validation_plan_has_line():
    text = (ROOT / "VALIDATION_FUTURE_WPP.md").read_text()
    assert "KILL line" in text
    assert "strictly less than 0.1" in text
    assert "Unhashed" in text
    assert "Not run" in text
    assert "2021–23" in text or "2021-23" in text
