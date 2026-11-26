"""Full-file sha256 manifest over PREREG + src + scripts + tests."""

from __future__ import annotations

import hashlib
from pathlib import Path

from depth_g0.constants import MANIFEST_PATH, ROOT

# Directories whose regular files are hashed (recursive).
HASHED_DIRS = ("src", "scripts", "tests")
HASHED_ROOT_FILES = ("PREREG.md",)


class ManifestError(Exception):
    pass


def iter_hashed_files(root: Path | None = None) -> list[Path]:
    root = root or ROOT
    files: list[Path] = []
    for name in HASHED_ROOT_FILES:
        p = root / name
        if not p.is_file():
            raise ManifestError(f"required hashed file missing: {p}")
        files.append(p)
    for dname in HASHED_DIRS:
        d = root / dname
        if not d.is_dir():
            raise ManifestError(f"required hashed directory missing: {d}")
        for p in sorted(d.rglob("*")):
            if p.is_file() and p.name != "__pycache__" and p.suffix != ".pyc":
                if "__pycache__" in p.parts:
                    continue
                files.append(p)
    # Unique, relative-sorted
    rel = sorted({p.resolve() for p in files}, key=lambda p: p.relative_to(root).as_posix())
    return rel


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def render_manifest(root: Path | None = None) -> str:
    root = root or ROOT
    lines = ["# sha256  relative_path"]
    for p in iter_hashed_files(root):
        rel = p.relative_to(root).as_posix()
        lines.append(f"{sha256_file(p)}  {rel}")
    lines.append("")
    return "\n".join(lines)


def write_manifest(path: Path | None = None, root: Path | None = None) -> Path:
    root = root or ROOT
    path = path or MANIFEST_PATH
    text = render_manifest(root)
    path.write_text(text, encoding="utf-8")
    return path


def parse_manifest(text: str) -> list[tuple[str, str]]:
    rows = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        digest, _, rel = line.partition("  ")
        if not rel or len(digest) != 64:
            raise ManifestError(f"malformed manifest line: {line!r}")
        rows.append((digest, rel))
    return rows


def verify_manifest(path: Path | None = None, root: Path | None = None) -> tuple[bool, list[str], str]:
    """Return (ok, issues, manifest_file_sha256)."""
    root = root or ROOT
    path = path or MANIFEST_PATH
    if not path.is_file():
        return False, [f"manifest missing: {path}"], ""
    text = path.read_text(encoding="utf-8")
    manifest_hash = hashlib.sha256(text.encode("utf-8")).hexdigest()
    issues: list[str] = []
    try:
        rows = parse_manifest(text)
    except ManifestError as exc:
        return False, [str(exc)], manifest_hash
    expected = {rel: digest for digest, rel in rows}
    actual_files = {
        p.relative_to(root).as_posix(): sha256_file(p) for p in iter_hashed_files(root)
    }
    for rel, digest in expected.items():
        if rel not in actual_files:
            issues.append(f"listed file missing: {rel}")
        elif actual_files[rel] != digest:
            issues.append(f"hash mismatch: {rel}")
    for rel in actual_files:
        if rel not in expected:
            issues.append(f"unlisted hashed file: {rel}")
    return (not issues), issues, manifest_hash


def official_unlocked(path: Path | None = None, root: Path | None = None) -> bool:
    ok, _, _ = verify_manifest(path, root)
    return ok
