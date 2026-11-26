"""Full-file sha256 manifest over PREREG + src + scripts + tests.

A verified manifest is necessary but not sufficient to compute E1-window errors (2021–23, seen in aggregate).
The official-run token is a process-local flag set only by run_official.py
after the manifest verifies. Tests must never call begin_official_run() on
the real feeder.
"""

from __future__ import annotations

import hashlib
from pathlib import Path

from depth_e2.constants import MANIFEST_PATH, PREREG_PATH, ROOT

_official_run_active = False


class ManifestError(Exception):
    pass


def begin_official_run() -> None:
    """Set the one-shot official-run token. Call only from run_official.py --official after verify."""
    global _official_run_active
    _official_run_active = True


def end_official_run() -> None:
    global _official_run_active
    _official_run_active = False


def official_run_active() -> bool:
    return bool(_official_run_active)


def iter_hashed_files(root: Path | None = None) -> list[Path]:
    root = root or ROOT
    files: list[Path] = []
    prereg = PREREG_PATH if PREREG_PATH.is_file() else (root / "PREREG.md")
    if not prereg.is_file():
        raise ManifestError(f"required hashed file missing: {prereg}")
    files.append(prereg.resolve())
    for dname in ("src", "scripts", "tests"):
        d = root / dname
        if not d.is_dir():
            raise ManifestError(f"required hashed directory missing: {d}")
        for p in sorted(d.rglob("*")):
            if not p.is_file():
                continue
            if "__pycache__" in p.parts or p.suffix == ".pyc":
                continue
            files.append(p.resolve())
    return sorted(set(files), key=lambda p: str(p))


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def _rel(path: Path, root: Path) -> str:
    path = path.resolve()
    root = root.resolve()
    product = root.parent.resolve()
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        try:
            return path.relative_to(product).as_posix()
        except ValueError:
            return path.name


def render_manifest(root: Path | None = None) -> str:
    root = root or ROOT
    lines = ["# sha256  relative_path  (manifest v2)"]
    for p in iter_hashed_files(root):
        lines.append(f"{sha256_file(p)}  {_rel(p, root)}")
    lines.append("")
    return "\n".join(lines)


def write_manifest(path: Path | None = None, root: Path | None = None) -> Path:
    root = root or ROOT
    path = path or MANIFEST_PATH
    path.write_text(render_manifest(root), encoding="utf-8")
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


def _actual_map(root: Path) -> dict[str, str]:
    return {_rel(p, root): sha256_file(p) for p in iter_hashed_files(root)}


def verify_manifest(path: Path | None = None, root: Path | None = None) -> tuple[bool, list[str], str]:
    root = root or ROOT
    path = path or MANIFEST_PATH
    if not path.is_file():
        return False, [f"manifest missing: {path}"], ""
    text = path.read_text(encoding="utf-8")
    manifest_hash = hashlib.sha256(text.encode("utf-8")).hexdigest()
    try:
        rows = parse_manifest(text)
    except ManifestError as exc:
        return False, [str(exc)], manifest_hash
    expected = {rel: digest for digest, rel in rows}
    actual = _actual_map(root)
    issues: list[str] = []
    for rel, digest in expected.items():
        if rel not in actual:
            issues.append(f"listed file missing: {rel}")
        elif actual[rel] != digest:
            issues.append(f"hash mismatch: {rel}")
    for rel in actual:
        if rel not in expected:
            issues.append(f"unlisted hashed file: {rel}")
    return (not issues), issues, manifest_hash


def official_unlocked(path: Path | None = None, root: Path | None = None) -> bool:
    """True only when the manifest verifies AND the official-run token is set.

    A verifying manifest alone does not unlock E1-window errors (2021–23, seen in aggregate).
    """
    ok, _, _ = verify_manifest(path, root)
    return ok and official_run_active()
