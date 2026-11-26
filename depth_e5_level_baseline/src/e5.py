"""E5 level-baseline addendum. Official run refuses unless PREREG.sha256 verifies
and CRITIC_CLEARED_E5 exists. --synthetic uses a fake F2 and never loads real F2."""
import argparse, hashlib, json, os, sys, pathlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parents[1]
P = HERE.parent
sys.path.insert(0, str(P / "depth_e1" / "src")); sys.path.insert(0, str(HERE / "src"))
from depth_e1.partial import bootstrap_corr, spearman  # noqa: E402
from decide_e5 import decide_primary, ladder_primary, ladder_delta  # noqa: E402
B, SEED = 5000, 20261119


def unlocked():
    want = (HERE / "PREREG.sha256").read_text().split()[0]
    got = hashlib.sha256((HERE / "PREREG.md").read_bytes()).hexdigest()
    return want == got and (HERE / "CRITIC_CLEARED_E5").exists()


def level_frame(df):
    from depth_e1 import wpp_io as w
    s = df[(df.vintage == 2019) & (df.kind == "est") & (df.period == "2015-2020") & df.tfr.notna()]
    return s[["country_code", "tfr"]].drop_duplicates("country_code").rename(columns={"tfr": "L19"})


def build(synthetic):
    from depth_e1 import analyze as a
    from depth_e1.wpp_io import load_feeder
    df = load_feeder()
    panel = a.build_covariate_panel(df).merge(level_frame(df), on="country_code", how="left")
    if synthetic:
        rng = np.random.default_rng(1)
        panel["e_future"] = rng.normal(0, 0.3, len(panel)); panel["f2_forecast"] = panel["L19"]
    else:
        if not unlocked():
            raise SystemExit("BLIND: PREREG hash or CRITIC_CLEARED_E5 missing")
        panel = a.attach_real_future(panel, df)
    need = ["e_past", "e_future", "log_width80", "L19", "f1_forecast", "f2_forecast"]
    excl = int((~panel[need].notna().all(axis=1)).sum())
    panel = panel[panel[need].notna().all(axis=1)].copy()
    return panel, excl


def run(synthetic):
    panel, excl = build(synthetic)
    e1, e2 = panel.e_past.abs().to_numpy(), panel.e_future.abs().to_numpy()
    lw, L = panel.log_width80.to_numpy(), panel.L19.to_numpy()
    n = len(panel)
    prim = bootstrap_corr(e1, e2, np.column_stack([lw, L]), B, SEED, partial=True)
    ra = bootstrap_corr(e1, e2, None, B, SEED, partial=False, keep_draws=True)
    rb = bootstrap_corr(L, e2, None, B, SEED, partial=False, keep_draws=True)
    d = ra.rhos - rb.rhos
    dlo, dhi = np.percentile(d, [2.5, 97.5])
    r1 = e1 / panel.f1_forecast.to_numpy(); r2 = e2 / panel.f2_forecast.to_numpy()
    sec = bootstrap_corr(r1, r2, lw, B, SEED, partial=True)
    call = decide_primary(prim.lo, n)
    out = {
        "synthetic": synthetic, "n": n, "excluded_missing": excl, "B": B, "seed": SEED,
        "primary_partial": {"rho": prim.rho, "lo": prim.lo, "hi": prim.hi, "se": prim.se},
        "call": call, "wording": ladder_primary(call, prim.rho, prim.lo, prim.hi),
        "delta": {"rho_past": ra.rho, "rho_level": rb.rho, "est": ra.rho - rb.rho,
                  "lo": float(dlo), "hi": float(dhi), "label": ladder_delta(float(dlo), float(dhi))},
        "rho_logwidth_level": spearman(lw, L),
        "secondary_rel_partial": {"rho": sec.rho, "lo": sec.lo, "hi": sec.hi},
    }
    name = "synthetic.json" if synthetic else "official.json"
    (HERE / "outputs" / name).write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--synthetic", action="store_true")
    run(ap.parse_args().synthetic)
