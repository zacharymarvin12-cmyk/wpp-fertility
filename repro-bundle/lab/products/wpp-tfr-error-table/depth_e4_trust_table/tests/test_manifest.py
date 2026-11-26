"""Hygiene: no stubs in the product path; official-test framing is gone."""

from pathlib import Path

from depth_e4.constants import ROOT

SKIP_DIRS = {"__pycache__", "outputs"}
SCAN = [ROOT / "PREREG.md", ROOT / "PRODUCT.md", ROOT / "src", ROOT / "scripts", ROOT / "tests"]


def _iter_files():
    for p in SCAN:
        if p.is_file():
            yield p
            continue
        for f in p.rglob("*"):
            if f.is_file() and not any(part in SKIP_DIRS for part in f.parts):
                yield f


def test_no_stubs():
    # Tokens are built at runtime so this test file does not trip the gate.
    banned = (
        "TO" + "DO",
        "Not" + "Implemented",
        "pass  # " + "stub",
        "raise Not" + "ImplementedError",
    )
    hits = []
    for f in _iter_files():
        if f.suffix not in {".py", ".md"}:
            continue
        if f.name == "test_manifest.py":
            continue
        text = f.read_text(encoding="utf-8")
        for token in banned:
            if token in text:
                hits.append(f"{f.relative_to(ROOT)}: {token}")
    assert hits == []


def test_product_docs_are_not_a_test():
    prereg = (ROOT / "PREREG.md").read_text()
    product = (ROOT / "PRODUCT.md").read_text()
    assert "WITHDRAWN" in prereg
    assert "not an official" in product.lower() or "not a test" in product.lower()
    assert "in-sample" in product.lower()
    assert "0.361" in product
    assert "0.531" in product or "0.517" in product
