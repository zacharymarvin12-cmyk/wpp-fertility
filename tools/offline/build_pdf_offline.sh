#!/bin/bash
# Offline rebuild of the public paper/PAPER.pdf. No network: tectonic runs with --only-cached against a pre-filled cache.
# Usage: tools/offline/build_pdf_offline.sh CACHE [WORKDIR]
#   CACHE    the hashed cache archive wpp-tfr-public_tectonic_cache_20261128.tar.gz (sha256 checked), or a
#            tectonic cache directory you filled yourself (then only the PDF sha below is the proof)
#   WORKDIR  scratch directory (default: a new mktemp -d). Nothing is written inside the repository.
# Needs: tectonic 0.17.0 on PATH and the system DejaVu fonts (Debian/Ubuntu: fonts-dejavu-core 2.37-8).
# Exit: 0 byte-identical to the expected PDF sha; 2 archive sha mismatch; 3 tectonic missing; 4 build failed; 5 PDF differs.
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
CACHE=${1:?usage: build_pdf_offline.sh CACHE [WORKDIR]}
W=${2:-$(mktemp -d)}
ARCHIVE_SHA256=f37b07e39546c791dad143e376d715ab360797e1b17fd753959fadfa2f668b44
PDF_SHA256=fe2da3d76b979660ca1cc00fced681b7016a559f07fda55cbef21d73df473c33
EPOCH=1795710000
command -v tectonic >/dev/null || { echo "tectonic is not on PATH"; exit 3; }
mkdir -p "$W/cache" "$W/paper"
if [ -d "$CACHE" ]; then
  cp -a "$CACHE/." "$W/cache/"; echo "cache: directory $CACHE (archive sha not checked)"
else
  got=$(sha256sum "$CACHE" | cut -d' ' -f1)
  [ "$got" = "$ARCHIVE_SHA256" ] || { echo "cache archive sha256 $got, expected $ARCHIVE_SHA256"; exit 2; }
  tar -C "$W/cache" -xzf "$CACHE"; echo "cache: archive sha256 $got OK"
fi
cp -a "$ROOT/paper/." "$W/paper/"
rm -f "$W/paper/PAPER.pdf"
( cd "$W/paper" && SOURCE_DATE_EPOCH=$EPOCH TECTONIC_CACHE_DIR="$W/cache" tectonic -X compile --only-cached PAPER.tex > "$W/build.log" 2>&1 ) \
  || { echo "tectonic failed; see $W/build.log"; exit 4; }
sha=$(sha256sum "$W/paper/PAPER.pdf" | cut -d' ' -f1)
if [ "$sha" = "$PDF_SHA256" ]; then echo "PDF rebuild: BYTE-IDENTICAL, sha256 $sha ($W/paper/PAPER.pdf)"; exit 0; fi
echo "PDF rebuild: differs, sha256 $sha, expected $PDF_SHA256 ($W/paper/PAPER.pdf)"; exit 5
