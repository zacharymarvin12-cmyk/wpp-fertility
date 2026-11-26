#!/bin/bash
# Regenerate MANIFEST.sha256: EVERY shipped file in the bundle (frozen stage MANIFEST.sha256 gates under lab/ included) except
# the root MANIFEST.sha256 itself, transient *.box-store-snap-* backup
# copies, and run artefacts (.venv/, out_rerun*/, __pycache__/, .pytest_cache/). Run from anywhere.
cd "$(dirname "$0")/.." && find . \( -name .venv -o -name 'out_rerun*' -o -name __pycache__ -o -name .pytest_cache \) -prune -o -type f \
  ! -path ./MANIFEST.sha256 ! -name '*.box-store-snap-*' -print0 | sed -z 's#^\./##' | LC_ALL=C sort -z | xargs -0 sha256sum > MANIFEST.sha256 && wc -l MANIFEST.sha256
