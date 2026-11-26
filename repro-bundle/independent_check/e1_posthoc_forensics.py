#!/usr/bin/env python3
"""Forensic reproduction of depth_e1/outputs/posthoc_width_vs_abs_e_F2.json
and independent check of Critic's /tmp post-hoc descriptive figures (PAPER.md §3.5).

Uses only the frozen bundle code/data (zero writes to frozen files).
"""
from __future__ import annotations
import json, os, pathlib, sys
import numpy as np
import pandas as pd


def main() -> None:
    bundle_dir = pathlib.Path(
        os.environ.get(
            "ANALYST_BUNDLE_DIR",
            "/workspace/scratch_coldstart/analyst_wpp_tfr/bundle",
        )
    )
    out_path = pathlib.Path(__file__).resolve().parent / "e1_posthoc_wpp2019.json"

    os.environ["BUNDLE_LAB_ROOT"] = str(bundle_dir / "lab")
    os.environ["WPP_TFR_ALLOW_REAL_FUTURE"] = "1"
    sys.path.insert(0, str(bundle_dir / "tools/pathshim"))
    import sitecustomize  # noqa: F401  (activates /workspace/lab -> bundle/lab shim)

    proj = bundle_dir / "lab/products/wpp-tfr-error-table"
    sys.path.insert(0, str(proj / "depth_e1/src"))
    sys.path.insert(0, str(proj / "depth_e3_regions/src"))

    from depth_e1.wpp_io import load_feeder, future_window_frame
    from depth_e1.pi import pi_width_frame
    from depth_e1.analyze import build_covariate_panel, attach_real_future
    from depth_e1.partial import bootstrap_corr, partial_spearman

    ship_path = proj / "depth_e1/outputs/posthoc_width_vs_abs_e_F2.json"
    ship = json.loads(ship_path.read_text())

    feeder = load_feeder()
    fut = future_window_frame(feeder, require_unlock=True)
    w80 = pi_width_frame(2019, "2020-2025", 80).rename(columns={"log_width": "log_width80"})
    m_2019 = fut.merge(w80, on="country_code", how="inner")
    m_2019_rev = w80.merge(fut, on="country_code", how="inner")
    pan_2017 = attach_real_future(build_covariate_panel()).dropna(
        subset=["e_future", "log_width80"]
    ).reset_index(drop=True)
    m_sorted = m_2019.sort_values("country_code").reset_index(drop=True)

    runs = {}
    for label, df in [
        ("wpp2019_fut_merge_w80", m_2019),
        ("wpp2019_w80_merge_fut", m_2019_rev),
        ("wpp2017_parent_recompute", pan_2017),
        ("country_code_sorted", m_sorted),
    ]:
        r = bootstrap_corr(
            np.abs(df["e_future"].to_numpy(float)),
            df["log_width80"].to_numpy(float),
            None,
            B=int(ship["B"]),
            seed=int(ship["seed"]),
            partial=False,
        )
        runs[label] = {
            "n": int(r.n),
            "rho": float(r.rho),
            "lo": float(r.lo),
            "hi": float(r.hi),
            "se": float(r.se),
            "diff_vs_shipped": {
                k: float(abs(getattr(r, k) - ship[k])) for k in ("rho", "lo", "hi", "se")
            },
        }

    # Verify set and value identity
    a = m_2019.sort_values("country_code").reset_index(drop=True)
    b = pan_2017.sort_values("country_code").reset_index(drop=True)
    c2019 = m_2019["country_code"].tolist()
    c2017 = pan_2017["country_code"].tolist()

    # Side check: Critic's /tmp post-hoc descriptive figures in PAPER.md §3.5 line 121
    from depth_e3.analyze import area_lookup
    pan_e3 = attach_real_future(build_covariate_panel()).merge(area_lookup()[["country_code", "area_name"]].rename(columns={"area_name": "area"}), on="country_code", how="left")
    pan_e3["abs_e_past"] = np.abs(pan_e3["e_past"])
    pan_e3["abs_e_future"] = np.abs(pan_e3["e_future"])
    # Also attach raw width80
    w80_raw = pi_width_frame(2019, "2020-2025", 80)[["country_code", "width"]]
    pan_e3 = pan_e3.merge(w80_raw, on="country_code", how="left")

    large_areas = ["Africa", "Asia", "Latin America and the Caribbean", "Europe"]
    area_stats = {}
    for area in large_areas:
        sub = pan_e3[pan_e3["area"] == area]
        q75_p, q25_p = np.percentile(sub["abs_e_past"], [75, 25])
        q75_f, q25_f = np.percentile(sub["abs_e_future"], [75, 25])
        q75_w, q25_w = np.percentile(sub["width"], [75, 25])
        area_stats[area] = {
            "n": int(len(sub)),
            "abs_e_past_iqr": float(q75_p - q25_p),
            "abs_e_future_iqr": float(q75_f - q25_f),
            "width80_median": float(np.median(sub["width"])),
            "width80_iqr": float(q75_w - q25_w),
            "revision_sd_ddof1": float(np.std(sub["revision"], ddof=1)),
            "revision_sd_ddof0": float(np.std(sub["revision"], ddof=0)),
            "signed_spearman": float(partial_spearman(sub["e_past"].to_numpy(float), sub["e_future"].to_numpy(float), None)),
        }

    no_eu = pan_e3[pan_e3["area"] != "Europe"]
    no_lac = pan_e3[pan_e3["area"] != "Latin America and the Caribbean"]
    leave_out = {
        "drop_Europe_partial_abs_given_logwidth80": float(
            partial_spearman(
                no_eu["abs_e_past"].to_numpy(float),
                no_eu["abs_e_future"].to_numpy(float),
                no_eu["log_width80"].to_numpy(float)[:, None],
            )
        ),
        "drop_LAC_partial_abs_given_logwidth80": float(
            partial_spearman(
                no_lac["abs_e_past"].to_numpy(float),
                no_lac["abs_e_future"].to_numpy(float),
                no_lac["log_width80"].to_numpy(float)[:, None],
            )
        ),
    }

    payload = {
        "shipped": ship,
        "runs": runs,
        "row_order_comparison": {
            "n": len(c2019),
            "same_country_set": set(c2019) == set(c2017),
            "max_abs_e_future_diff": float(np.max(np.abs(np.abs(a["e_future"]) - np.abs(b["e_future"])))),
            "max_log_width80_diff": float(np.max(np.abs(a["log_width80"] - b["log_width80"]))),
            "positions_differing": int(sum(x != y for x, y in zip(c2019, c2017))),
            "fut_order_equals_w80_order_on_intersection": (
                [c for c in fut["country_code"] if c in set(w80["country_code"])]
                == [c for c in w80["country_code"] if c in set(fut["country_code"])]
            ),
        },
        "critic_tmp_descriptive_sidecheck": {
            "areas": area_stats,
            "leave_out": leave_out,
        },
    }
    out_path.write_text(json.dumps(payload, indent=2) + "\n")
    print(f"Wrote {out_path}")
    print("WPP2019 max diff vs shipped:", max(runs["wpp2019_fut_merge_w80"]["diff_vs_shipped"].values()))
    print("Critic /tmp side-check:")
    print(json.dumps(payload["critic_tmp_descriptive_sidecheck"], indent=2))


if __name__ == "__main__":
    main()
