#!/bin/bash
# wpp-tfr paper bundle -- one-command offline reproduction of every result the paper reports (parent table, gate zero, E1-E4).
#   ./run_all.sh [--out-dir DIR] [--python PY] [--force] [--no-test] [--no-pdf] [--oc]
#     --out-dir DIR  where every output goes (default ./out_rerun). Refused (exit 2, nothing created): the bundle root itself and
#                    anything under the shipped lab/, repro/ or tools/. A non-empty DIR is refused unless --force (files overwritten).
#     --python PY    interpreter of a venv built from requirements.lock (default ./.venv/bin/python)
#     --no-test      skip the 6 test suites (product + depth_gate0/e1/e2/e3/e4; 136 tests)
#     --no-pdf       skip the optional PDF rebuild (also skipped, with a message and exit 0, if tectonic is missing; pandoc is optional)
#     --oc           also re-run gate zero's outcome-blind operating characteristic (depth_gate0/outputs/oc.json; ~13 min CPU)
# Frozen project code runs UNCHANGED ON DISK from lab/ (repro/run_frozen.py redirects outputs in memory; tools/pathshim rewrites
# '/workspace/lab' -> <bundle>/lab at import). nice 19, one thread (OMP/OPENBLAS/MKL/NUMEXPR=1). No network. ~2-3 min.
# Exit code: 0 = reproduced (every recomputed output identical to the frozen one, 0 paper-number mismatches, tests pass);
#            1 = a step failed or differs; 2 = refused (bad --out-dir, or shipped files changed).
set -euo pipefail
B=$(cd "$(dirname "$0")" && pwd)
OUT="$B/out_rerun"; PY="$B/.venv/bin/python"; FORCE=0; TEST=1; PDF=1; OC=0
while [ $# -gt 0 ]; do case "$1" in
  --out-dir) OUT="${2:?--out-dir needs a value}"; shift 2;; --out-dir=*) OUT="${1#*=}"; shift;;
  --python) PY="$2"; shift 2;; --force) FORCE=1; shift;; --no-test) TEST=0; shift;; --no-pdf) PDF=0; shift;; --oc) OC=1; shift;;
  -h|--help) sed -n 2,14p "$0"; exit 0;; *) echo "unknown argument: $1" >&2; exit 64;; esac; done
OUT=$(realpath -m "$OUT")   # resolve WITHOUT creating, so a refused path leaves nothing behind
case "$OUT/" in "$B/"|"$B/lab/"*|"$B/repro/"*|"$B/tools/"*) echo "REFUSED: --out-dir $OUT is inside the shipped bundle content (bundle root, lab/, repro/ or tools/)" >&2; exit 2;; esac
[ -e "$OUT" ] && [ ! -d "$OUT" ] && { echo "REFUSED: $OUT exists and is not a directory" >&2; exit 2; }
if [ -d "$OUT" ] && [ -n "$(ls -A "$OUT")" ] && [ $FORCE = 0 ]; then echo "REFUSED: $OUT is not empty (use a new --out-dir, or --force to overwrite files there)" >&2; exit 2; fi
[ -x "$PY" ] || { echo "missing $PY -- create it: python3 -m venv .venv && .venv/bin/pip install --require-hashes -r requirements.lock" >&2; exit 1; }
"$PY" - <<'PYEOF' || exit 1
import sys, importlib.metadata as m
want = {'numpy': '2.5.5', 'pandas': '2.3.3', 'pytest': '8.3.4'}
bad = {k: m.version(k) for k in want if m.version(k) != want[k]}
if sys.prefix == sys.base_prefix or bad or sys.version_info[:2] != (3, 13): sys.exit(f'REFUSED: need a CPython 3.13 venv built from requirements.lock; mismatch: {bad} python {sys.version.split()[0]}')
PYEOF
(cd "$B" && sha256sum --quiet -c MANIFEST.sha256) || { echo "!!! bundle MANIFEST.sha256 mismatch (shipped code/data/outputs/paper changed). ABORTING." >&2; exit 2; }
mkdir -p "$OUT"
LAB="$B/lab"; P="$LAB/products/wpp-tfr-error-table"
export BUNDLE_OUT="$OUT" BUNDLE_LAB_ROOT="$LAB" PYTHONPATH="$B/tools/pathshim${PYTHONPATH:+:$PYTHONPATH}" PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX="$OUT/.pycache"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
echo "== bundle MANIFEST.sha256 OK ($(wc -l < "$B/MANIFEST.sha256") files: frozen lab/ snapshot, data, code, canonical paper + PDF)"; echo "== out-dir: $OUT"
T0=$(date +%s); RC=0; : > "$OUT/timings.tsv"
stage() { local name=$1; shift; local t=$(date +%s); echo "== $name  $(TZ=America/New_York date '+%H:%M:%S ET')"
  if nice -n 19 "$PY" "$B/repro/run_frozen.py" "$@" > "$OUT/$name.log" 2>&1; then printf '%s\t%s\n' "$name" "$(( $(date +%s) - t ))" >> "$OUT/timings.tsv"
  else echo "   FAILED (see $OUT/$name.log)"; tail -5 "$OUT/$name.log"; RC=1; fi; }
G=$P/depth_gate0/scripts; mkdir -p "$OUT/depth_gate0"
stage gate0_official "$G/run_official.py" --official --out "$OUT/depth_gate0/official.json" --pairs-out "$OUT/depth_gate0/official_pairs.csv"
[ $OC = 1 ] && stage gate0_oc "$G/run_oc.py" --out "$OUT/depth_gate0/oc.json"
stage e1_official "$P/depth_e1/scripts/run_official.py" --official --out "$OUT/depth_e1/official.json"
stage e1_se_boot "$P/depth_e1/scripts/run_se_boot.py"
stage e2_official "$P/depth_e2_vintages/scripts/run_official.py" --official --out "$OUT/depth_e2_vintages/official.json"
stage e2_se_boot "$P/depth_e2_vintages/scripts/run_se_boot.py"
stage e3_official "$P/depth_e3_regions/scripts/run_official.py" --official --out "$OUT/depth_e3_regions/official.json"
stage e3_se_boot "$P/depth_e3_regions/scripts/run_se_boot.py"
stage e4_build_trust_table "$P/depth_e4_trust_table/scripts/build_trust_table.py"
echo "== parent table + E1 post-hoc (no lab script exists; new bundle code repro/parent_recompute.py)  $(TZ=America/New_York date '+%H:%M:%S ET')"
nice -n 19 "$PY" "$B/repro/parent_recompute.py" > "$OUT/parent_recompute.log" 2>&1 || RC=1; tail -1 "$OUT/parent_recompute.log" | sed 's/^/   /'
echo "== compare with the frozen outputs in lab/ (JSON leaf by leaf; CSV byte by byte)"
{ for s in depth_gate0 depth_e1 depth_e2_vintages depth_e3_regions depth_e4_trust_table; do
    names=$(cd "$P/$s/outputs" && ls *.json | grep -v -x -e se_boot.json -e posthoc_width_vs_abs_e_F2.json -e oc.json || true)
    [ -f "$OUT/$s/se_boot.json" ] && [ "$s" != depth_e3_regions ] && names="$names se_boot.json"
    [ $OC = 1 ] && [ $s = depth_gate0 ] && names="$names oc.json"
    echo "-- $s"; "$PY" "$B/tools/compare_outputs.py" "$P/$s/outputs" "$OUT/$s" $names
  done
  echo "-- depth_e3_regions se_boot.json (shipped file is the v1-schema output; see tools/compare_e3_seboot_v1.py)"
  "$PY" "$B/tools/compare_e3_seboot_v1.py" "$P/depth_e3_regions/outputs/se_boot.json" "$OUT/depth_e3_regions/se_boot.json" || echo "E3_SEBOOT_DIFF"
  echo "-- CSV"
  for c in depth_gate0/official_pairs.csv depth_e4_trust_table/trust_table.csv; do cmp -s "$OUT/$c" "$P/${c%%/*}/outputs/${c#*/}" && echo "${c}: BYTE-IDENTICAL" || echo "${c}: CSV DIFFERENT"; done
  cmp -s "$OUT/depth_e4_trust_table/packaged_trust_tiers.csv" "$P/src/tfr_lookup/data/trust_tiers.csv" && echo "src/tfr_lookup/data/trust_tiers.csv (packaged copy): BYTE-IDENTICAL" || echo "trust_tiers.csv: CSV DIFFERENT"
} > "$OUT/COMPARE.txt" 2>&1
grep -E "^-- depth_[a-z0-9_]+$|^SUMMARY|^se_boot|IDENTICAL$|DIFFERENT|MISSING" "$OUT/COMPARE.txt" | grep -v "BYTE-IDENTICAL; \|LEAF-IDENTICAL; " | paste -sd'\n' | sed -e 's/^/   /' -e 's/^   -- /   /'
grep -qE "DIFFERENT|MISSING|E3_SEBOOT_DIFF" "$OUT/COMPARE.txt" && RC=1
echo "== paper number check (root PAPER.md + NUMBER_CHECK.md vs the outputs regenerated above)"
nice -n 19 "$PY" "$B/repro/paper_check.py" "$B" "$OUT" > "$OUT/paper_check.log" 2>&1 || RC=1; head -1 "$OUT/paper_check.log" | sed 's/^/   /'
if [ $TEST = 1 ]; then echo "== tests (frozen suites, run in place; test_decide_v1.py ignored if present)"
  : > "$OUT/tests.txt"
  for d in "" depth_gate0 depth_e1 depth_e2_vintages depth_e3_regions depth_e4_trust_table; do
    r=$(cd "$P/$d" && PYTHONPATH="$B/tools/pathshim:$P/src" nice -n 19 "$PY" -m pytest -q -p no:cacheprovider --assert=plain --ignore-glob='*test_decide_v1.py' -o cache_dir="$OUT/.pytest_cache" 2>&1 | tail -1) || RC=1
    echo "${d:-product}: $r" | tee -a "$OUT/tests.txt" | sed 's/^/   /'; done
  grep -qE "failed|error" "$OUT/tests.txt" && RC=1
fi
if [ $PDF = 1 ]; then echo "== PDF rebuild (optional; never fails the run)"; "$B/tools/build_pdf.sh" "$OUT" || true
else echo "== PDF rebuild: skipped (--no-pdf); shipped $B/PAPER.pdf sha256 $(sha256sum "$B/PAPER.pdf" | cut -d' ' -f1)"; fi
(cd "$B" && sha256sum --quiet -c MANIFEST.sha256) && echo "== post-run: bundle MANIFEST.sha256 still OK (the run changed no shipped file)" || { echo "!!! post-run MANIFEST mismatch: a shipped file changed during the run"; RC=1; }
"$PY" - "$OUT" "$RC" "$(( $(date +%s) - T0 ))" <<'PYEOF'
import json, sys, os
o, rc, wall = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); R = lambda p: json.load(open(os.path.join(o, p)))
g, e1, e2, e3 = R('depth_gate0/official.json'), R('depth_e1/official.json'), R('depth_e2_vintages/official.json'), R('depth_e3_regions/official.json')
pr = [l for l in open(os.path.join(o, 'parent_recompute.log')) if l.startswith('PARENT_RECOMPUTE')]
pc = [l for l in open(os.path.join(o, 'paper_check.log')) if l.startswith('PAPER_CHECK')]
s = {'reproduced': rc == 0, 'run_all_wall_s': wall,
     'gate0': {k: g.get(k) for k in ('verdict', 'partial_quality_tfr_rho', 'partial_quality_tfr_lo')},
     'e1': {k: e1.get(k) for k in ('verdict', 'partial_abs_given_logwidth80_rho', 'partial_abs_given_logwidth80_lo')},
     'e2': {k: e2.get(k) for k in ('verdict', 'n_pairs_go')}, 'e3_heterogeneity_p': (e3.get('heterogeneity') or {}).get('p'),
     'parent_recompute': pr[-1].strip() if pr else None, 'paper_check': pc[-1].strip() if pc else None,
     'compare_summaries': [l.strip() for l in open(os.path.join(o, 'COMPARE.txt')) if l.startswith(('SUMMARY', 'se_boot'))]}
json.dump(s, open(os.path.join(o, 'SUMMARY.json'), 'w'), indent=1); print('== SUMMARY.json:', json.dumps({k: s[k] for k in ('reproduced', 'run_all_wall_s')}))
PYEOF
echo "TOTAL wall $(( $(date +%s) - T0 )) s; per-stage wall in $OUT/timings.tsv"; exit $RC
