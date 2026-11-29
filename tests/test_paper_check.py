"""Unit tests for repro-bundle/repro/paper_check.py errata handling (ENG-19 follow-up)."""
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "repro-bundle" / "repro"))
import paper_check as pc

SOURCE = 0.6384562882856823
ROW = (
    "| E1 already-seen 3 d.p. partial CI-hi (brief form 0.639) "
    "| `0.639` | PAPER_BRIEF.md; depth_e4_trust_table/PRODUCT.md; official.json (see conflict) "
    "| partial_abs_given_logwidth80_hi — JSON hi=0.6384562882856823. "
    "One-stage 3 d.p. = 0.638; two-stage via 4 d.p. 0.6385 = 0.639. | MATCH |"
)
HEADER = "| claim | token | source | field | status |\n|---|---|---|---|---|\n"
PASS_STATUS = "ERRATUM (superseded by 0.638, see ERRATA.md)"


def _bundle(tmp, paper_text, official_hi=SOURCE):
    b = Path(tmp) / "bundle"
    o = Path(tmp) / "out"
    b.mkdir()
    (o / "depth_e1").mkdir(parents=True)
    (o / "parent").mkdir(parents=True)
    (b / "PAPER.md").write_text(paper_text, encoding="utf-8")
    (b / "NUMBER_CHECK.md").write_text(
        "Intro mentions two-stage rounding.\n\n" + HEADER + ROW + "\n",
        encoding="utf-8",
    )
    (o / "depth_e1" / "official.json").write_text(
        json.dumps({"partial_abs_given_logwidth80_hi": official_hi}),
        encoding="utf-8",
    )
    (o / "parent" / "recompute.json").write_text("[]", encoding="utf-8")
    return b, o


def _run(paper_text, official_hi=SOURCE):
    with tempfile.TemporaryDirectory() as tmp:
        b, o = _bundle(tmp, paper_text, official_hi=official_hi)
        rc = pc.paper_check(str(b), str(o))
        rows = json.loads((o / "paper_check.json").read_text(encoding="utf-8"))
        return rc, rows


def test_errata_map_cited():
    assert pc.ERRATA == {"0.639": "0.638"}


def test_errata_pass():
    """0.639 absent, 0.638 present, one-stage(0.638456..., 3dp) == 0.638."""
    rc, rows = _run("The already-seen interval is [0.408, 0.638].\n")
    assert rc == 0
    assert len(rows) == 1
    assert rows[0]["token"] == "0.639"
    assert rows[0]["status"] == PASS_STATUS
    assert rows[0]["regenerated_value"] == SOURCE


def test_errata_fail_old_token_still_in_paper():
    """Errata does not pass (and the row still fails) if 0.639 remains in PAPER.md."""
    rc, rows = _run("The interval is still [0.408, 0.639]; one-stage print is 0.638.\n")
    assert rc == 1
    assert "MISMATCH" in rows[0]["status"]
    assert "still in PAPER.md" in rows[0]["status"]


def test_errata_fail_new_token_absent():
    rc, rows = _run("No CI-hi print is present, only 0.408.\n")
    assert rc == 1
    assert "MISMATCH" in rows[0]["status"]
    assert "0.638 not in PAPER.md" in rows[0]["status"]


def test_errata_fail_rounding():
    """0.639 absent and 0.638 present, but one-stage rounding of the regenerated value is not 0.638."""
    rc, rows = _run("The already-seen interval is [0.408, 0.638].\n", official_hi=0.6371)
    assert rc == 1
    assert "MISMATCH" in rows[0]["status"]
    assert "one-stage rounding of regenerated value" in rows[0]["status"]


def test_errata_copies_identical():
    """Repo-root ERRATA.md and the bundle copy must stay byte-identical."""
    root = ROOT / "ERRATA.md"
    bundle = ROOT / "repro-bundle" / "ERRATA.md"
    assert root.is_file() and bundle.is_file()
    assert root.read_bytes() == bundle.read_bytes()


def test_find_errata_md_prefers_bundle(tmp_path):
    bundle = tmp_path / "bundle"
    bundle.mkdir()
    (bundle / "ERRATA.md").write_text("bundle copy\n", encoding="utf-8")
    # A repo-root fallback would sit next to the bundle; even if present, the bundle wins.
    (tmp_path / "ERRATA.md").write_text("root copy\n", encoding="utf-8")
    got = Path(pc.find_errata_md(str(bundle)))
    assert got == (bundle / "ERRATA.md").resolve()


def test_find_errata_md_falls_back_to_repo_root(tmp_path):
    bundle = tmp_path / "bundle"
    bundle.mkdir()
    (tmp_path / "ERRATA.md").write_text("root copy\n", encoding="utf-8")
    got = Path(pc.find_errata_md(str(bundle)))
    assert got == (tmp_path / "ERRATA.md").resolve()
