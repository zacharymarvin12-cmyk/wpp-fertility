import hashlib

from depth_e2.constants import PRODUCT_ROOT, ROOT
from depth_e2.manifest import iter_hashed_files, official_unlocked, official_run_active, render_manifest, verify_manifest


def test_hashed_set_includes_prereg_src_scripts_tests_not_plan_or_data():
    files = iter_hashed_files()
    names = {p.name for p in files}
    assert "PREREG.md" in names
    rels = []
    for p in files:
        try:
            rels.append(p.relative_to(ROOT).as_posix())
        except ValueError:
            rels.append(p.relative_to(PRODUCT_ROOT).as_posix())
    joined = " ".join(rels)
    assert "src/" in joined
    assert "scripts/" in joined
    assert "tests/" in joined
    assert "DEPTH_PLAN.md" not in names
    assert not any(r.startswith("data/") or "/data/" in r for r in rels)
    assert not any(r.startswith("outputs/") or "/outputs/" in r for r in rels)
    assert "MANIFEST.sha256" not in names


def test_render_then_verify_roundtrip(tmp_path):
    text = render_manifest(ROOT)
    man = tmp_path / "MANIFEST.sha256"
    man.write_text(text, encoding="utf-8")
    ok, issues, digest = verify_manifest(path=man, root=ROOT)
    assert ok, issues
    assert digest == hashlib.sha256(text.encode("utf-8")).hexdigest()
    # A verifying manifest copy does not set the official-run token.
    assert official_run_active() is False
    assert official_unlocked(path=man, root=ROOT) is False
