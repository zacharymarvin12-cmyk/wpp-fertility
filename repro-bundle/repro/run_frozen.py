"""Run one frozen wpp-tfr script UNCHANGED ON DISK, inside this bundle, with every output redirected to an out-dir.
usage: BUNDLE_OUT=DIR BUNDLE_LAB_ROOT=<bundle>/lab python repro/run_frozen.py <script under lab/> [args]

The depth_*/scripts and src files are hash-registered (each stage's MANIFEST.sha256; the stage refuses to run if a byte changes),
so they are never edited. This runner reads the script source, applies the patches below IN MEMORY (each anchor must occur
exactly once, or it aborts) and executes it. Imported src/ modules are relocated by tools/pathshim (the '/workspace/lab' ->
$BUNDLE_LAB_ROOT rewrite at import time). Only output paths change; estimators, seeds, data and decision rules are untouched.
  depth_e1|e2|e3 scripts/run_se_boot.py : se_boot.json -> $BUNDLE_OUT/<stage>/se_boot.json   (default was <stage>/outputs/)
  depth_e2|e3 scripts/run_official.py   : optional trust_table.csv side output -> $BUNDLE_OUT/<stage>/trust_table.csv
  depth_e4_trust_table/scripts/build_trust_table.py : outputs/ -> $BUNDLE_OUT/depth_e4_trust_table/, and the packaged copy
                                          src/tfr_lookup/data/trust_tiers.csv -> $BUNDLE_OUT/depth_e4_trust_table/packaged_trust_tiers.csv
Scripts that take --out / --pairs-out (gate0 run_official/run_oc, E1/E2/E3 run_official) need no patch: run_all.sh passes them."""
import os, sys
LAB = os.path.abspath(os.environ['BUNDLE_LAB_ROOT']); OUTD = os.path.abspath(os.environ['BUNDLE_OUT'])
P = 'products/wpp-tfr-error-table/'
def o(stage, name): return f'__import__("pathlib").Path({os.path.join(OUTD, stage, name)!r})'
SUBS = {
 P + 'depth_e1/scripts/run_se_boot.py': [('dest = ROOT / "outputs" / "se_boot.json"', 'dest = ' + o('depth_e1', 'se_boot.json'))],
 P + 'depth_e2_vintages/scripts/run_se_boot.py': [('path = ROOT / "outputs" / "se_boot.json"', 'path = ' + o('depth_e2_vintages', 'se_boot.json'))],
 P + 'depth_e3_regions/scripts/run_se_boot.py': [('path = ROOT / "outputs" / "se_boot.json"', 'path = ' + o('depth_e3_regions', 'se_boot.json'))],
 P + 'depth_e2_vintages/scripts/run_official.py': [('csv_path = ROOT / "outputs" / "trust_table.csv"', 'csv_path = ' + o('depth_e2_vintages', 'trust_table.csv'))],
 P + 'depth_e3_regions/scripts/run_official.py': [('csv_path = ROOT / "outputs" / "trust_table.csv"', 'csv_path = ' + o('depth_e3_regions', 'trust_table.csv'))],
 P + 'depth_e4_trust_table/scripts/build_trust_table.py': [
   ('out_dir = ROOT / "outputs"', 'out_dir = ' + o('depth_e4_trust_table', '')),
   ('packaged = PRODUCT / "src" / "tfr_lookup" / "data" / "trust_tiers.csv"', 'packaged = ' + o('depth_e4_trust_table', 'packaged_trust_tiers.csv'))],
}
script = os.path.abspath(sys.argv[1])
if not script.startswith(LAB + os.sep): sys.exit(f'REFUSED: {script} is not under {LAB}')
rel = os.path.relpath(script, LAB)
src = open(script, encoding='utf-8').read().replace('/workspace/lab', LAB)   # relocation first (inserted paths may contain it)
for old, new in SUBS.get(rel, []):
    if src.count(old) != 1: sys.exit(f'REFUSED: patch anchor not found exactly once in {rel}: {old[:80]!r}')
    src = src.replace(old, new)
if rel not in SUBS and '"outputs"' in src and '--out' not in src: sys.exit(f'REFUSED: {rel} writes outputs/ and has no patch')
os.makedirs(OUTD, exist_ok=True)
sys.argv = [script] + sys.argv[2:]
sys.path.insert(0, os.path.dirname(script))
exec(compile(src, script, 'exec'), {'__name__': '__main__', '__file__': script})
