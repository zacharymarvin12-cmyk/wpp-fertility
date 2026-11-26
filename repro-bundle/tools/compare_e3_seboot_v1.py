"""E3 se_boot.json: the shipped file was written by the v1 run_se_boot.py at 2026-11-19 19:23 UTC (2:23 PM ET); the script was
re-hashed as v2 at 19:29 UTC (2:29 PM ET), before the official run, when E3 became descriptive (E3_V1_TO_V2.diff). v2 renamed
qualifier_* -> revision_partial_*, in_the_call -> in_the_call_set, dropped the verdict fields, and added heterogeneity /
wording fields. No paper number cites this file (NUMBER_CHECK.md has 0 rows for it).
This check maps the renames and requires every NUMERIC leaf present in both schemas to be identical in the reproduction;
v1-only leaves (verdicts and decision constants: threshold, min_n_area, n_areas_required, n_call_areas_go/kill) are counted, not compared.
usage: compare_e3_seboot_v1.py SHIPPED REPRODUCED"""
import json, math, sys
def leaves(o, p=''):
    if isinstance(o, dict):
        for k, v in o.items(): yield from leaves(v, f'{p}/{k}')
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from leaves(v, f'{p}[{i}]')
    else: yield p, o
A = dict(leaves(json.load(open(sys.argv[1])))); B = dict(leaves(json.load(open(sys.argv[2]))))
ren = lambda k: k.replace('/qualifier_', '/revision_partial_').replace('/in_the_call', '/in_the_call_set')
num = {k: v for k, v in A.items() if isinstance(v, (int, float)) and not isinstance(v, bool) and ren(k) in B}   # v1-only decision constants excluded (listed)
bad = [k for k, v in num.items() if not (B.get(ren(k)) == v or (isinstance(v, float) and math.isnan(v) and isinstance(B.get(ren(k)), float) and math.isnan(B[ren(k)])))]
v1_only = [k for k in A if ren(k) not in B]
print(f'se_boot.json (E3, shipped v1 schema): {len(num) - len(bad)}/{len(num)} shared numeric leaves identical after the v2 renames; '
      f'{len(v1_only)} v1-only leaves (verdict/threshold fields dropped in v2), {len([k for k in B if k not in {ren(x) for x in A}])} v2-only leaves')
for k in bad[:20]: print(f'    DIFF {k}: shipped={num[k]!r} reproduced={B.get(ren(k), "<absent>")!r}')
sys.exit(1 if bad else 0)
