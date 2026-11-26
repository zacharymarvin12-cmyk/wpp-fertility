import subprocess
import sys
from pathlib import Path

import pytest

from tfr_lookup.cli import main
from tfr_lookup.table import packaged_csv


def test_csv_path(capsys):
    assert main(["--csv-path"]) == 0
    out = capsys.readouterr().out.strip()
    assert Path(out) == packaged_csv()


def test_lookup_iso3(capsys):
    assert main(["KOR"]) == 0
    out = capsys.readouterr().out
    assert "Republic of Korea" in out
    assert "n=1" in out
    assert "WPP 2024 est" in out
    assert "Confound:" in out
    assert "same later revision" in out
    assert "F2 carries the only new information" in out
    assert "period-length level gap is not itself forecast error" in out
    assert "5-year estimates (labels, not" in out
    assert "TopDown Econ" in out
    assert "Lead Innovator" in out
    assert "Internal only" in out
    assert "inaccurate" in out  # the banned claim appears only in the negation
    assert "Not a claim that WPP is inaccurate" in out
    assert "Among 200 countries, UN WPP medium-variant TFR errors" in out
    # every data row names the realized source
    data_lines = [ln for ln in out.splitlines() if ln.startswith(("S1 ", "S2 ", "F1 ", "F2 ")) and "forecast" not in ln.lower() and ":" not in ln]
    assert data_lines
    assert all("WPP 2024 est" in ln for ln in data_lines)


def test_ambiguous_name_exits_1(capsys):
    assert main(["--name", "Korea"]) == 1
    err = capsys.readouterr().err
    assert "matched" in err


def test_missing_exits_1(capsys):
    assert main(["ZZZ"]) == 1
    assert "no country matched" in capsys.readouterr().err


def test_dump_csv(tmp_path, capsys):
    dest = tmp_path / "out.csv"
    assert main(["--dump-csv", str(dest)]) == 0
    text = dest.read_text()
    assert text.startswith("iso3,")
    assert "KOR" in text
    assert "WPP 2024 est" in text
    assert "realized_source" in text.splitlines()[0]
    # reload through --csv
    assert main(["--csv", str(dest), "USA"]) == 0
    out = capsys.readouterr().out
    assert "United States" in out


def test_help_exit_2_without_query():
    assert main([]) == 2


def test_dump_tiers(tmp_path, capsys):
    dest = tmp_path / "tiers.csv"
    assert main(["--dump-tiers", str(dest)]) == 0
    text = dest.read_text()
    assert "tier" in text.splitlines()[0]
    assert "KOR" in text
    assert "WPP 2024 estimates" in text
    assert main(["--tiers-path"]) == 0
    out = capsys.readouterr().out
    assert "trust_tiers.csv" in out


def test_lookup_prints_in_sample_tier(capsys):
    assert main(["KOR"]) == 0
    out = capsys.readouterr().out
    assert "Relative past-miss tier (in-sample" in out
    assert "0.361" in out
    assert "0.531" in out or "0.517" in out
    assert "not a claim that a forecast is accurate" in out
