import hashlib

from depth_e1.constants import PRODUCT_ROOT, ROOT
from depth_e1.manifest import iter_hashed_files, render_manifest, verify_manifest


def test_hashed_set_includes_prereg_src_scripts_tests_not_plan_or_data():
    files = iter_hashed_files()
    names = {p.name for p in files}
    assert "E1_PREREG.md" in names
    rels = []
    for p in files:
        try:
            rels.append(p.relative_to(ROOT).as_posix())
        except ValueError:
            rels.append(p.relative_to(PRODUCT_ROOT).as_posix())
    assert any(r.startswith("src/") or "/src/" in r or r.startswith("src/") for r in rels) or any(
        "src/" in r for r in rels
    )
    joined = " ".join(rels)
    assert "src/" in joined
    assert "scripts/" in joined
    assert "tests/" in joined
    assert "DEPTH_PLAN.md" not in names
    assert not any(r.startswith("data/") or "/data/" in r for r in rels)
    assert not any(r.startswith("outputs/") or "/outputs/" in r for r in rels)
    assert "MANIFEST.sha256" not in names


def test_render_then_verify_roundtrip(tmp_path):
    if not (PRODUCT_ROOT / "E1_PREREG.md").is_file():
        return
    text = render_manifest(ROOT)
    man = tmp_path / "MANIFEST.sha256"
    man.write_text(text, encoding="utf-8")
    ok, issues, digest = verify_manifest(path=man, root=ROOT)
    assert ok, issues
    assert digest == hashlib.sha256(text.encode("utf-8")).hexdigest()
