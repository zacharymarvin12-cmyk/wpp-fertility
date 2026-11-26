#!/bin/bash
# Official E5 rerun against the bundled feeder, compared with the shipped official.json.
# Usage: scripts/run_e5.sh [PYTHON] [OUTDIR]
# PYTHON should be a CPython 3.13 interpreter with numpy 2.5.5 and pandas 2.3.3
# (the repro-bundle venv is fine). No network. Writes only under OUTDIR.
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/.." && pwd)
BUNDLE="$ROOT/repro-bundle"
E5="$ROOT/depth_e5_level_baseline"
PY="${1:-python3}"
OUT="${2:-/tmp/e5_rerun}"
rm -rf "$OUT"
mkdir -p "$OUT"
cp -a "$E5" "$OUT/e5"
export BUNDLE_LAB_ROOT="$BUNDLE/lab"
export PYTHONPATH="$BUNDLE/tools/pathshim:$OUT/e5/src:$BUNDLE/lab/products/wpp-tfr-error-table/depth_e1/src"
export PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
echo "== E5 official rerun  $(TZ=America/New_York date '+%Y-%m-%d %I:%M %p ET')"
echo "== python: $PY  out: $OUT"
nice -n 19 "$PY" "$OUT/e5/src/e5.py" | tee "$OUT/e5_run.log" | tail -n 5
"$PY" - "$E5/outputs/official.json" "$OUT/e5/outputs/official.json" << 'PY'
import json, sys
from pathlib import Path

def leaves(obj, prefix=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from leaves(v, prefix + k + ".")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from leaves(v, prefix + f"[{i}].")
    else:
        yield prefix[:-1], obj

exp = json.loads(Path(sys.argv[1]).read_text())
got = json.loads(Path(sys.argv[2]).read_text())
e, g = dict(leaves(exp)), dict(leaves(got))
skip = {"cpu_s", "synthetic"}  # synthetic must match (False); cpu_s may not exist
mism = []
keys = sorted(set(e) | set(g))
for k in keys:
    if k.split(".")[-1] in skip:
        continue
    if k not in e:
        mism.append((k, "MISSING in shipped", g[k])); continue
    if k not in g:
        mism.append((k, e[k], "MISSING in rerun")); continue
    ev, gv = e[k], g[k]
    if ev != gv:
        mism.append((k, ev, gv))
print(f"E5 leaf compare: {len(keys)} keys, {len(mism)} mismatches (excluding cpu_s)")
for k, ev, gv in mism:
    print(f"  MISMATCH {k}: shipped={ev!r} rerun={gv!r}")
if mism:
    sys.exit(1)
print("E5: 0 mismatches vs shipped official.json")
PY
echo "== shipped official.json sha256 $(sha256sum "$E5/outputs/official.json" | awk '{print $1}')"
echo "== rerun     official.json sha256 $(sha256sum "$OUT/e5/outputs/official.json" | awk '{print $1}')"
