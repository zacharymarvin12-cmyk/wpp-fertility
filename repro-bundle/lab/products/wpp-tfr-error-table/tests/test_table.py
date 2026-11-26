import json
import math
from pathlib import Path

from tfr_lookup.table import find_rows, load_lookup, load_meta, packaged_csv

HELD = Path("/workspace/lab/products/wpp-tfr-error-table/outputs/heldout.json")


def _rank(xs):
    n = len(xs)
    order = sorted(range(n), key=lambda i: xs[i])
    ranks = [0.0] * n
    i = 0
    while i < n:
        j = i
        while j + 1 < n and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        avg = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            ranks[order[k]] = avg
        i = j + 1
    return ranks


def spearman(a, b):
    ra, rb = _rank(a), _rank(b)
    n = len(a)
    ma, mb = sum(ra) / n, sum(rb) / n
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    da = math.sqrt(sum((x - ma) ** 2 for x in ra))
    db = math.sqrt(sum((y - mb) ** 2 for y in rb))
    return num / (da * db)


def test_packaged_csv_exists():
    assert packaged_csv().is_file()


def test_lookup_kor():
    rows = load_lookup()
    hits = find_rows(rows, "KOR")
    assert hits
    assert all(r.iso3 == "KOR" for r in hits)
    windows = {r.window for r in hits}
    assert {"S1", "S2", "F1", "F2"} <= windows


def test_lookup_numeric_and_iso2():
    rows = load_lookup()
    by_code = find_rows(rows, "410")
    by_iso2 = find_rows(rows, "KR")
    assert {r.iso3 for r in by_code} == {"KOR"}
    assert {r.iso3 for r in by_iso2} == {"KOR"}


def test_name_korea_is_ambiguous():
    rows = load_lookup()
    hits = find_rows(rows, "Korea")
    codes = {r.country_code for r in hits}
    assert len(codes) >= 2


def test_heldout_rho_recomputed_from_packaged_csv():
    held = json.loads(HELD.read_text())
    rows = load_lookup()
    f1 = {r.country_code: r.signed_error for r in rows if r.window == "F1"}
    f2 = {r.country_code: r.signed_error for r in rows if r.window == "F2"}
    codes = sorted(set(f1) & set(f2), key=int)
    rho = spearman([f1[c] for c in codes], [f2[c] for c in codes])
    assert len(codes) == 200
    assert abs(rho - held["primary"]["rho_signed"]) < 1e-9
    assert abs(rho - 0.7398) < 5e-5
    lo, hi = held["primary"]["ci95"]
    assert held["primary"]["verdict"] == "PASS"
    assert lo >= 0.3
    assert held["primary"]["seed"] == 20261119
    assert abs(lo - 0.6496) < 5e-5
    assert abs(hi - 0.8122) < 5e-5


def test_no_weak_guide_on_any_tercile():
    held = json.loads(HELD.read_text())
    for row in held["terciles_descriptive"]:
        assert row["weak_guide"] is False
        lo, hi = row["ci95"]
        assert not (lo <= 0.3 <= hi)
    rows = load_lookup()
    assert not any(r.weak_guide for r in rows)


def test_own_vintage_rescore_uses_five_year_labels():
    meta = load_meta()
    rec = meta["own_vintage_rescore"]
    assert "5-year label" in rec["S1"]
    assert "5-year label" in rec["S2"]
    assert "not annual mean" in rec["S1"]
    assert rec["does_not_affect_call"] is True
    assert abs(rec["rho_signed"] - 0.2152) < 5e-5
    assert rec["n"] == 194


def test_row_wording_is_n1():
    rows = load_lookup()
    assert all("n=1" in r.row_wording for r in rows)
    assert all("not this country's accuracy" in r.row_wording for r in rows)

def test_every_row_names_realized_source():
    rows = load_lookup()
    assert rows
    assert all(r.realized_source == "WPP 2024 est" for r in rows)
