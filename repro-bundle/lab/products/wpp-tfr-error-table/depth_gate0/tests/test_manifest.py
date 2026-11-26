import hashlib
from pathlib import Path

from depth_g0.manifest import iter_hashed_files, render_manifest, sha256_file, verify_manifest


def test_hashed_set_includes_prereg_src_scripts_tests():
    files = iter_hashed_files()
    rels = [p.name for p in files]
    assert "PREREG.md" in rels
    kinds = {p.relative_to(p.parents[len(p.parts) - p.parts.index("depth_gate0") - 1] if False else files[0].parents[1]).parts[0] for p in files if p.name != "PREREG.md"}
    # simpler checks
    rel_paths = []
    root = files[0]
    # find root = parent of PREREG
    for p in files:
        if p.name == "PREREG.md":
            root = p.parent
            break
    rel_paths = [p.relative_to(root).as_posix() for p in files]
    assert any(r.startswith("src/") for r in rel_paths)
    assert any(r.startswith("scripts/") for r in rel_paths)
    assert any(r.startswith("tests/") for r in rel_paths)
    # data/ and outputs/ and the manifest itself are not hashed
    assert not any(r.startswith("data/") for r in rel_paths)
    assert not any(r.startswith("outputs/") for r in rel_paths)
    assert "MANIFEST.sha256" not in rel_paths


def test_render_then_verify_roundtrip(tmp_path):
    # Copy a minimal tree? Use the real tree if PREREG exists; otherwise skip shape.
    from depth_g0.constants import ROOT

    if not (ROOT / "PREREG.md").is_file():
        return
    text = render_manifest(ROOT)
    man = tmp_path / "MANIFEST.sha256"
    man.write_text(text, encoding="utf-8")
    ok, issues, digest = verify_manifest(path=man, root=ROOT)
    assert ok, issues
    assert digest == hashlib.sha256(text.encode("utf-8")).hexdigest()
