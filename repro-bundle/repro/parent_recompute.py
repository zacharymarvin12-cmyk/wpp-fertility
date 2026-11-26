"""NEW bundle code (not a frozen lab file): recompute the outputs that have NO runnable script in the lab, and compare them
with the shipped (frozen) files, leaf by leaf.

The parent signed-error table (outputs/heldout.json, posthoc.json, persistence.json, *_pairs.csv) and the E1 post-hoc file
depth_e1/outputs/posthoc_width_vs_abs_e_F2.json were computed in 2026-11-18/19 sessions whose code was never saved to the
project. This script re-derives every numeric leaf it can from the bundled WPP feeder, with the method recorded in the
shipped files and PREREG.md: signed error = forecast - realized; realized = mean of WPP 2024 annual estimates; universe
country_code < 900; Spearman = Pearson of average ranks (pure Python, as in the project's tests/test_table.py); country
bootstrap with Python's random.Random(seed).randrange, percentile CI by sorted index int(0.025*B), int(0.975*B)
(posthoc.json states this rule). The E1 post-hoc uses the frozen depth_e1 code (bootstrap_corr, same seed/B as E1).

usage: BUNDLE_LAB_ROOT=<bundle>/lab BUNDLE_OUT=DIR python repro/parent_recompute.py   (run_all.sh sets the env + path shim)
writes DIR/parent/recompute.json (every compared leaf: shipped, recomputed, status), DIR/parent/*.csv, prints a summary.
Status: IDENTICAL (==), ULP (|diff| <= 1e-12: float summation order only), ROUNDED-MATCH (lookup.csv values within
their display rounding), DIFFERENT. (UNVERIFIED is no longer produced: the E1 post-hoc CI/SE now reproduce bit-for-bit.) Exit 1 if any DIFFERENT."""
import json, math, os, random, sys
import numpy as np, pandas as pd
LAB = os.path.abspath(os.environ['BUNDLE_LAB_ROOT']); OUT = os.path.join(os.path.abspath(os.environ['BUNDLE_OUT']), 'parent')
P = os.path.join(LAB, 'products', 'wpp-tfr-error-table'); FEED = os.path.join(LAB, 'i10_fertility_rebound', 'data', 'wpp_vintages_tfr_medium_long.csv.gz')
os.makedirs(OUT, exist_ok=True)

def rank(xs):
    n = len(xs); order = sorted(range(n), key=lambda i: xs[i]); r = [0.0] * n; i = 0
    while i < n:
        j = i
        while j + 1 < n and xs[order[j + 1]] == xs[order[i]]: j += 1
        for k in range(i, j + 1): r[order[k]] = (i + j) / 2.0 + 1.0
        i = j + 1
    return r
def pear(a, b):
    n = len(a); ma, mb = sum(a) / n, sum(b) / n
    num = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    return num / (math.sqrt(sum((x - ma) ** 2 for x in a)) * math.sqrt(sum((y - mb) ** 2 for y in b)))
def spearman(a, b): return pear(rank(a), rank(b))
def partial3(a, b, c):
    r12, r13, r23 = spearman(a, b), spearman(a, c), spearman(b, c)
    return (r12 - r13 * r23) / math.sqrt((1 - r13 ** 2) * (1 - r23 ** 2))
def boot(stat, cols, B, seed):
    R = random.Random(seed); n = len(cols[0]); rh = []
    for _ in range(B):
        idx = [R.randrange(n) for _ in range(n)]
        rh.append(stat(*[[c[k] for k in idx] for c in cols]))
    rh.sort(); return [rh[int(0.025 * B)], rh[int(0.975 * B)]]

df = pd.read_csv(FEED)
df['country_code'] = pd.to_numeric(df['country_code'], errors='coerce')
df = df[df['country_code'].notna() & (df['country_code'] < 900)].copy(); df['country_code'] = df['country_code'].astype(int)
df['period'] = df['period'].astype(str)
def fc(v, p): return df[(df.vintage == v) & (df.kind == 'proj') & (df.period == p) & df.tfr.notna()].drop_duplicates('country_code').set_index('country_code').tfr
def est5(v, p): return df[(df.vintage == v) & (df.kind == 'est') & (df.period == p) & df.tfr.notna()].drop_duplicates('country_code').set_index('country_code').tfr
def rmean(y0, y1):
    s = df[(df.vintage == 2024) & (df.kind == 'est') & df.period.isin([str(y) for y in range(y0, y1 + 1)]) & df.tfr.notna()]
    g = s.groupby('country_code').agg(n=('period', 'nunique'), r=('tfr', 'mean')); return g[g.n == y1 - y0 + 1].r
def names(v, kind='proj'): return df[(df.vintage == v) & (df.kind == kind)].drop_duplicates('country_code').set_index('country_code').name   # spelling as in the vintage the frozen file used

rows = []
def cmp(file, path, shipped, rec):
    if isinstance(shipped, (int, float)) and not isinstance(shipped, bool) and isinstance(rec, (int, float, np.floating, np.integer)):
        rec = float(rec) if isinstance(shipped, float) else int(rec)
        st = 'IDENTICAL' if shipped == rec else ('ULP' if abs(shipped - rec) <= 1e-12 else 'DIFFERENT')
    else: st = 'IDENTICAL' if shipped == rec else 'DIFFERENT'
    rows.append({'file': file, 'leaf': path, 'shipped': shipped, 'recomputed': rec, 'status': st})
def cmp_csv(name, shipped_path, rec_df):
    s = pd.read_csv(shipped_path); r = rec_df.reset_index()[s.columns]
    r.to_csv(os.path.join(OUT, name), index=False)
    same_keys = list(s['country_code']) == list(r['country_code'])
    num = [c for c in s.columns if c not in ('country_code', 'name') and pd.api.types.is_float_dtype(s[c])]
    d = max(float(np.nanmax(np.abs(s[c].to_numpy() - r[c].to_numpy()))) for c in num) if same_keys else float('inf')
    other = [c for c in s.columns if c not in num]
    oth_ok = same_keys and all((s[c].astype(str) == r[c].astype(str)).all() for c in other)
    st = 'IDENTICAL' if (same_keys and oth_ok and d == 0) else ('ULP' if same_keys and oth_ok and d <= 1e-12 else 'DIFFERENT')
    rows.append({'file': 'outputs/' + name, 'leaf': f'{len(s)} rows x {len(s.columns)} cols (max |diff| {d:.3g} over {len(num)} float cols)', 'shipped': len(s), 'recomputed': len(r), 'status': st})

# ---- held-out pair (heldout.json, heldout_pairs.csv)
H = json.load(open(os.path.join(P, 'outputs', 'heldout.json')))
x = pd.DataFrame({'f1_forecast': fc(2017, '2015-2020'), 'f1_realized': rmean(2016, 2020), 'f2_forecast': fc(2019, '2020-2025'), 'f2_realized': rmean(2021, 2023)}).dropna()
x['e_f1'] = x.f1_forecast - x.f1_realized; x['e_f2'] = x.f2_forecast - x.f2_realized; x['name'] = names(2017).reindex(x.index)
x = x.sort_index(); x.index.name = 'country_code'
e1, e2 = list(x.e_f1), list(x.e_f2); pr = H['primary']
cmp('outputs/heldout.json', '/primary/n', pr['n'], len(x))
cmp('outputs/heldout.json', '/primary/rho_signed', pr['rho_signed'], spearman(e1, e2))
ci = boot(spearman, [e1, e2], 5000, 20261119)
cmp('outputs/heldout.json', '/primary/ci95[0]', pr['ci95'][0], ci[0]); cmp('outputs/heldout.json', '/primary/ci95[1]', pr['ci95'][1], ci[1])
cmp('outputs/heldout.json', '/primary/verdict', pr['verdict'], 'PASS' if ci[0] >= 0.3 else ('KILL' if ci[1] < 0.3 else 'ITERATE'))
for k, v in [('mean_e_f1', np.mean(e1)), ('mean_e_f2', np.mean(e2)), ('mean_abs_f1', np.mean(np.abs(e1))), ('mean_abs_f2', np.mean(np.abs(e2)))]: cmp('outputs/heldout.json', '/primary/' + k, pr[k], v)
# terciles of F1 realized TFR (descriptive)
q1, q2 = np.quantile(x.f1_realized.to_numpy(), [1 / 3, 2 / 3], method='nearest')   # 66/67/67 split (tie-free here)
q = pd.Series(np.where(x.f1_realized < q1, 'low', np.where(x.f1_realized < q2, 'mid', 'high')), index=x.index)
for i, t in enumerate(H['terciles_descriptive']):
    sub = x[q == t['tercile']]; a, b = list(sub.e_f1), list(sub.e_f2); c = boot(spearman, [a, b], 5000, 20261119)
    base = f'/terciles_descriptive[{i}]/'
    cmp('outputs/heldout.json', base + 'n', t['n'], len(sub)); cmp('outputs/heldout.json', base + 'f1_realized_min', t['f1_realized_min'], sub.f1_realized.min())
    cmp('outputs/heldout.json', base + 'f1_realized_max', t['f1_realized_max'], sub.f1_realized.max()); cmp('outputs/heldout.json', base + 'rho', t['rho'], spearman(a, b))
    cmp('outputs/heldout.json', base + 'ci95[0]', t['ci95'][0], c[0]); cmp('outputs/heldout.json', base + 'ci95[1]', t['ci95'][1], c[1])
    cmp('outputs/heldout.json', base + 'weak_guide', t['weak_guide'], bool(c[0] <= 0.3 <= c[1]))
x['tfr_tercile'] = q; x['weak_guide'] = False
cmp_csv('heldout_pairs.csv', os.path.join(P, 'outputs', 'heldout_pairs.csv'), x)
# ---- screen pair S1/S2 (persistence.json, persistence_pairs.csv) and F1 vs S2
S = json.load(open(os.path.join(P, 'outputs', 'persistence.json')))
s = pd.DataFrame({'f_s1': fc(2010, '2010-2015'), 'r_s1': rmean(2011, 2015), 'f_s2': fc(2015, '2015-2020'), 'r_s2': rmean(2016, 2020)}).dropna()
s['e_s1'] = s.f_s1 - s.r_s1; s['e_s2'] = s.f_s2 - s.r_s2; s['name'] = names(2024, 'est').reindex(s.index); s['e_2010_on_2015_2020'] = (fc(2010, '2015-2020') - rmean(2016, 2020)).reindex(s.index)
s = s.sort_index(); s.index.name = 'country_code'
a, b = list(s.e_s1), list(s.e_s2); aa, bb = [abs(v) for v in a], [abs(v) for v in b]
cmp('outputs/persistence.json', '/n', S['n'], len(s)); cmp('outputs/persistence.json', '/rho_signed', S['rho_signed'], spearman(a, b))
c = boot(spearman, [a, b], 5000, 20261118); cmp('outputs/persistence.json', '/ci95_signed[0]', S['ci95_signed'][0], c[0]); cmp('outputs/persistence.json', '/ci95_signed[1]', S['ci95_signed'][1], c[1])
cmp('outputs/persistence.json', '/rho_abs', S['rho_abs'], spearman(aa, bb))
c = boot(spearman, [aa, bb], 5000, 20261118); cmp('outputs/persistence.json', '/ci95_abs[0]', S['ci95_abs'][0], c[0]); cmp('outputs/persistence.json', '/ci95_abs[1]', S['ci95_abs'][1], c[1])
for k, v in [('mean_e_s1', np.mean(a)), ('mean_e_s2', np.mean(b)), ('mean_abs_s1', np.mean(aa)), ('mean_abs_s2', np.mean(bb)), ('same_sign', sum(1 for u, w in zip(a, b) if (u > 0) == (w > 0)))]: cmp('outputs/persistence.json', '/' + k, S[k], v)
cmp_csv('persistence_pairs.csv', os.path.join(P, 'outputs', 'persistence_pairs.csv'), s)
fs2 = pd.DataFrame({'e_f1': x.e_f1, 'e_s2': (fc(2015, '2015-2020') - rmean(2016, 2020))}).dropna()
cmp('outputs/heldout.json', '/descriptive_corr_eF1_eS2/n', H['descriptive_corr_eF1_eS2']['n'], len(fs2))
cmp('outputs/heldout.json', '/descriptive_corr_eF1_eS2/rho', H['descriptive_corr_eF1_eS2']['rho'], spearman(list(fs2.e_f1), list(fs2.e_s2)))
# ---- own-vintage re-score (5-year labels, not annual means)
O = H['own_vintage_rescore_descriptive']
ov = pd.DataFrame({'f_s1': fc(2010, '2010-2015'), 'r_s1_2017est': est5(2017, '2010-2015'), 'f_s2': fc(2015, '2015-2020'), 'r_s2_2022est': est5(2022, '2015-2020')}).dropna()
ov['e_s1_own'] = ov.f_s1 - ov.r_s1_2017est; ov['e_s2_own'] = ov.f_s2 - ov.r_s2_2022est; ov = ov.sort_index(); ov.index.name = 'country_code'
a, b = list(ov.e_s1_own), list(ov.e_s2_own); c = boot(spearman, [a, b], 5000, 20261119)
cmp_csv('own_vintage_pairs.csv', os.path.join(P, 'outputs', 'own_vintage_pairs.csv'), ov)
cmp('outputs/heldout.json', '/own_vintage_rescore_descriptive/n', O['n'], len(ov)); cmp('outputs/heldout.json', '/own_vintage_rescore_descriptive/rho_signed', O['rho_signed'], spearman(a, b))
cmp('outputs/heldout.json', '/own_vintage_rescore_descriptive/ci95[0]', O['ci95'][0], c[0]); cmp('outputs/heldout.json', '/own_vintage_rescore_descriptive/ci95[1]', O['ci95'][1], c[1])
# ---- post-hoc revision term (posthoc.json)
Q = json.load(open(os.path.join(P, 'outputs', 'posthoc.json')))
rv = (rmean(2016, 2020) - est5(2022, '2015-2020')).rename('rev')
z = x.join(rv, how='inner').dropna(subset=['rev']); a, b, r = list(z.e_f1), list(z.e_f2), list(z.rev)
cmp('outputs/posthoc.json', '/n', Q['n'], len(z)); cmp('outputs/posthoc.json', '/rho_revision_with_e_F1', Q['rho_revision_with_e_F1'], spearman(r, a))
cmp('outputs/posthoc.json', '/rho_revision_with_e_F2', Q['rho_revision_with_e_F2'], spearman(r, b))
cmp('outputs/posthoc.json', '/partial_spearman_eF1_eF2_given_revision', Q['partial_spearman_eF1_eF2_given_revision'], partial3(a, b, r))
c = boot(partial3, [a, b, r], 2000, 1); cmp('outputs/posthoc.json', '/partial_ci95[0]', Q['partial_ci95'][0], c[0]); cmp('outputs/posthoc.json', '/partial_ci95[1]', Q['partial_ci95'][1], c[1])
w = (fc(2017, '2015-2020') - est5(2022, '2015-2020')).rename('e_f1_22'); z2 = x.join(w, how='inner').dropna(subset=['e_f1_22'])
cmp('outputs/posthoc.json', '/F1_rescored_vs_WPP2022_est_rho_with_e_F2', Q['F1_rescored_vs_WPP2022_est_rho_with_e_F2'], spearman(list(z2.e_f1_22), list(z2.e_f2)))
# ---- packaged lookup table src/tfr_lookup/data/lookup.csv: every row's forecast / realized / signed / abs error (rounded to 5-6 d.p. there)
lk = pd.read_csv(os.path.join(P, 'src', 'tfr_lookup', 'data', 'lookup.csv'), dtype={'country_code': int})
win = {'S1': (s.f_s1, s.r_s1), 'S2': (s.f_s2, s.r_s2), 'F1': (x.f1_forecast, x.f1_realized), 'F2': (x.f2_forecast, x.f2_realized)}
win['S1'] = tuple(pd.DataFrame({'f': fc(2010, '2010-2015'), 'r': rmean(2011, 2015)}).dropna()[c] for c in ('f', 'r'))
win['S2'] = tuple(pd.DataFrame({'f': fc(2015, '2015-2020'), 'r': rmean(2016, 2020)}).dropna()[c] for c in ('f', 'r'))
bad = 0; nchk = 0
for w, (f, r) in win.items():
    sub = lk[lk.window == w].set_index('country_code')
    if not set(sub.index) <= set(f.index): bad += 1; continue
    for col, val in (('forecast_tfr', f), ('realized_tfr', r), ('signed_error', f - r), ('abs_error', (f - r).abs())):
        nchk += len(sub); bad += int((np.abs(val.reindex(sub.index).to_numpy() - sub[col].to_numpy()) > 5e-6 + 1e-12).sum())
rows.append({'file': 'src/tfr_lookup/data/lookup.csv', 'leaf': f'{len(lk)} rows: forecast/realized/signed/abs error per window S1,S2,F1,F2 = {nchk} values, each within its display rounding (<= 5e-6)',
             'shipped': len(lk), 'recomputed': nchk - bad, 'status': 'ROUNDED-MATCH' if bad == 0 else 'DIFFERENT'})
# ---- E1 post-hoc: Spearman |e_F2| vs log WPP 2019 80% width (frozen depth_e1 code; needs the verified E1 manifest)
# Input frame = F2 future-window errors merged with the WPP 2019 80% PI widths, in the row order of that merge (WPP 2019
# country order), exactly as the post-hoc was run (Analyst forensics, independent_check/e1_posthoc_forensics.py). The rows,
# values and rho are the same as build_covariate_panel() (WPP 2017 order), but bootstrap_corr resamples row indices, so the
# CI/SE depend on row order; the WPP 2017 order gives [-0.13827, 0.15425] SE 0.07475 and is NOT the shipped computation.
sys.path.insert(0, os.path.join(P, 'depth_e1', 'src'))
from depth_e1.wpp_io import load_feeder, future_window_frame
from depth_e1.pi import pi_width_frame
from depth_e1.partial import bootstrap_corr
W = json.load(open(os.path.join(P, 'depth_e1', 'outputs', 'posthoc_width_vs_abs_e_F2.json')))
w80 = pi_width_frame(2019, '2020-2025', 80).rename(columns={'log_width': 'log_width80'})
pan = future_window_frame(load_feeder(), require_unlock=True).merge(w80, on='country_code', how='inner')
res = bootstrap_corr(np.abs(pan['e_future'].to_numpy(float)), pan['log_width80'].to_numpy(float), None, B=W['B'], seed=W['seed'], partial=False)
for k in ('n', 'rho', 'lo', 'hi', 'se'): cmp('depth_e1/outputs/posthoc_width_vs_abs_e_F2.json', '/' + k, W[k], getattr(res, k))
print('E1 post-hoc (WPP 2019 row order): ' + ', '.join(f"{k} |diff| {abs(float(getattr(res, k)) - W[k]):.3e}" for k in ('rho', 'lo', 'hi', 'se')))

json.dump(rows, open(os.path.join(OUT, 'recompute.json'), 'w'), indent=1, default=str)
from collections import Counter
cnt = Counter(r['status'] for r in rows)
for r in rows:
    if r['status'] != 'IDENTICAL': print(f"   {r['status']}: {r['file']} {r['leaf']} shipped={r['shipped']!r} recomputed={r['recomputed']!r}")
print(f"PARENT_RECOMPUTE: {len(rows)} leaves/files compared: {cnt['IDENTICAL']} IDENTICAL, {cnt['ULP']} ULP (<=1e-12, float summation order), {cnt['ROUNDED-MATCH']} ROUNDED-MATCH (lookup.csv display rounding), {cnt['UNVERIFIED']} UNVERIFIED, {cnt['DIFFERENT']} DIFFERENT")
sys.exit(1 if cnt['DIFFERENT'] else 0)
