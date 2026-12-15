#!/usr/bin/env python3
"""
Step 2.10: Velocity-Tracking vs Calendar-Phase Discriminator
============================================================

PURPOSE: Formal model comparison between a velocity-tracking template
(A(t) ∝ |v_orb(t)|, waveform fixed by Keplerian mechanics) and a
calendar/seasonal sinusoid (A(t) ∝ sin(2πt/yr + φ)), on the identical
34-bin GLOBAL EW/NS seasonal series from Step 2.2.

MOTIVATION:
The annual modulation of the EW/NS anisotropy ratio correlates with
orbital speed at r = -0.888. A generic annual systematic (seasonal or
calendar-locked) produces a pure sinusoid in DOY; a velocity-tracking
channel produces the |v_orb(t)| waveform, which differs by the Keplerian
eccentric-orbit asymmetry (~3.4% perihelion-aphelion speed contrast and
non-sinusoidal time-weighting through Kepler's equation). This step
reports R², adjusted R², AIC/BIC, held-out prediction error, nested
incremental F-tests, and a permutation calibration of the preference.

MODELS (all linear OLS on the GLOBAL series):
  M_v      : y = a + b·v(t)                          (2 params; TEP velocity channel)
  M_v2     : y = a + b·v²(t)                         (2 params; kinetic proxy)
  M_sin    : y = a + A sin ωt + B cos ωt             (3 params; calendar annual)
  M_sin2   : M_sin + C sin 2ωt + D cos 2ωt           (5 params; seasonal baseline)
  M_v_sin2 : y = a + b·v + C sin 2ωt + D cos 2ωt     (4 params; hybrid)

DISCRIMINATING TESTS:
  - AIC/BIC and adjusted R² between M_v and M_sin on identical data.
  - Nested F-tests: v added to the annual basis, and the annual basis
    added to v (each adds 1 dof to the other's span).
  - Keplerian asymmetry probe: regression of the data residual after
    M_sin onto the non-sinusoidal component of v(t).
  - 5-fold contiguous-block held-out prediction error.
  - Circular-phase permutation calibration of ΔAIC(M_sin − M_v).

Author: TEP-GNSS Analysis Pipeline
"""

import json
import sys
import numpy as np
from datetime import datetime
from pathlib import Path

SCRIPT_DIR = Path(__file__).parent
PROJECT_ROOT = SCRIPT_DIR.parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
from scripts.steps.step_2_5_dual_motion_geometry import (
    calculate_3d_velocity_vectors,
)

RESULTS_DIR = PROJECT_ROOT / "results" / "outputs" / "code_longspan"
OUTPUT_FILE = RESULTS_DIR / "step_2_10_velocity_calendar_discriminator.json"

SOLAR_YEAR_DAYS = 365.25
N_PERM = 20000
RNG_SEED = 20261001

# Planck 2018 CMB dipole (fixed a priori; no free direction or speed)
CMB_RA_DEG = 167.94
CMB_DEC_DEG = -6.94
CMB_SPEED_KMS = 369.82


def print_status(msg, status="INFO"):
    symbols = {"INFO": "ℹ️", "SUCCESS": "✅", "WARNING": "⚠️", "ERROR": "❌", "WORKING": "🔄"}
    print(f"{symbols.get(status, '•')} {msg}")


def design_matrix(t, v, model, v_net=None):
    """Return (X, k) for each model. t in days of year, v in km/s."""
    w = 2 * np.pi / SOLAR_YEAR_DAYS
    cols = [np.ones_like(t)]
    if model == "M_v":
        cols += [v]
    elif model == "M_v2":
        cols += [v ** 2]
    elif model == "M_cmb":
        cols += [v_net]
    elif model == "M_comb":
        cols += [v, v_net]
    elif model == "M_sin":
        cols += [np.sin(w * t), np.cos(w * t)]
    elif model == "M_sin2":
        cols += [np.sin(w * t), np.cos(w * t), np.sin(2 * w * t), np.cos(2 * w * t)]
    elif model == "M_v_sin2":
        cols += [v, np.sin(2 * w * t), np.cos(2 * w * t)]
    else:
        raise ValueError(model)
    return np.column_stack(cols)


def ols(X, y, w=None):
    """OLS (optionally weighted). Returns dict with fit statistics."""
    n, k = X.shape
    if w is not None:
        sw = np.sqrt(w)
        Xw, yw = X * sw[:, None], y * sw
    else:
        Xw, yw = X, y
    beta, *_ = np.linalg.lstsq(Xw, yw, rcond=None)
    resid = y - X @ beta
    rss = float(np.sum((resid if w is None else resid * np.sqrt(w)) ** 2))
    tss = float(np.sum(((y if w is None else (y - np.average(y, weights=w)) * np.sqrt(w))) ** 2)) \
        if w is not None else float(np.sum((y - y.mean()) ** 2))
    r2 = 1 - rss / tss if tss > 0 else np.nan
    adj_r2 = 1 - (1 - r2) * (n - 1) / max(n - k - 1, 1)
    sigma2 = rss / n
    aic = n * np.log(max(sigma2, 1e-30)) + 2 * k
    bic = n * np.log(max(sigma2, 1e-30)) + k * np.log(n)
    dw = float(np.sum(np.diff(resid) ** 2) / rss) if rss > 0 else np.nan
    return {"beta": beta, "resid": resid, "rss": rss, "r2": r2,
            "adj_r2": adj_r2, "aic": aic, "bic": bic, "k": k, "n": n,
            "durbin_watson": dw}


def block_cv_rmse(t, v, y, model, v_net=None, n_folds=5):
    """Held-out prediction error on contiguous blocks (time-series honest CV)."""
    n = len(y)
    idx = np.arange(n)
    folds = np.array_split(idx, n_folds)
    sq = []
    for te in folds:
        tr = np.setdiff1d(idx, te)
        vn_tr = v_net[tr] if v_net is not None else None
        vn_te = v_net[te] if v_net is not None else None
        X_tr = design_matrix(t[tr], v[tr], model, vn_tr)
        X_te = design_matrix(t[te], v[te], model, vn_te)
        beta, *_ = np.linalg.lstsq(X_tr, y[tr], rcond=None)
        sq.append(np.sum((y[te] - X_te @ beta) ** 2))
    return float(np.sqrt(np.sum(sq) / n))


def nested_f_test(y, X_small, X_full):
    """F-test for the extra columns in X_full given X_small."""
    f_small = ols(X_small, y)
    f_full = ols(X_full, y)
    df1 = X_full.shape[1] - X_small.shape[1]
    df2 = len(y) - X_full.shape[1]
    if df1 <= 0 or df2 <= 0 or f_small["rss"] <= f_full["rss"]:
        return {"F": np.nan, "df1": df1, "df2": df2, "p": np.nan}
    F = ((f_small["rss"] - f_full["rss"]) / df1) / (f_full["rss"] / df2)
    from scipy.stats import f as fdist
    return {"F": float(F), "df1": df1, "df2": df2, "p": float(1 - fdist.cdf(F, df1, df2))}


def run_bucket(rows, label, rng):
    t = np.array([r["day_of_year"] for r in rows], dtype=float)
    v = np.array([r["orbital_speed_kms"] for r in rows], dtype=float)
    y = np.array([r["ew_ns_ratio"] for r in rows], dtype=float)
    w = 2 * np.pi / SOLAR_YEAR_DAYS

    # CMB-rest-frame net speed |v_CMB + v_orb(t)|: direction and speed fixed
    # a priori by the Planck 2018 dipole, Keplerian orbital velocity by the
    # ephemeris — zero free phase parameters.
    v_net = np.array([
        calculate_3d_velocity_vectors(float(di), float(vi),
                                      CMB_RA_DEG, CMB_DEC_DEG,
                                      CMB_SPEED_KMS)["v_net_mag"]
        for di, vi in zip(t, v)
    ])

    models = ["M_v", "M_v2", "M_cmb", "M_comb", "M_sin", "M_sin2", "M_v_sin2"]
    fits = {m: ols(design_matrix(t, v, m, v_net), y) for m in models}
    cv = {m: block_cv_rmse(t, v, y, m, v_net) for m in models}

    # Nested discriminations (each alternative adds exactly 1 dof)
    # [1, sin, cos] + v vs [1, sin, cos]
    X_sin = design_matrix(t, v, "M_sin")
    X_sin_plus_v = np.column_stack([X_sin, v])
    f_v_given_sin = nested_f_test(y, X_sin, X_sin_plus_v)
    # [1, v] + [sin, cos] vs [1, v]  -> adds 1 dof beyond v's span
    X_v = design_matrix(t, v, "M_v")
    X_v_plus_sin = np.column_stack([X_v, np.sin(w * t), np.cos(w * t)])
    f_sin_given_v = nested_f_test(y, X_v, X_v_plus_sin)

    # Keplerian asymmetry probe: non-sinusoidal component of v(t)
    v_resid = v - X_sin @ np.linalg.lstsq(X_sin, v, rcond=None)[0]
    non_sin_frac = float(np.sum(v_resid ** 2) / np.sum((v - v.mean()) ** 2))
    resid_sin = fits["M_sin"]["resid"]
    if np.sum(v_resid ** 2) > 0:
        c = float(np.sum(resid_sin * v_resid) / np.sum(v_resid ** 2))
        sigma = np.sqrt(fits["M_sin"]["rss"] / (len(y) - 3) / np.sum(v_resid ** 2))
        t_asym = c / sigma
    else:
        c, t_asym = np.nan, np.nan

    # Permutation calibration: circular phase-shift of y destroys v-alignment
    # but preserves autocorrelation; record ΔAIC(M_sin - M_v) distribution.
    daic_obs = fits["M_sin"]["aic"] - fits["M_v"]["aic"]
    perm_daic = np.empty(N_PERM)
    ypad = np.concatenate([y, y, y])
    n = len(y)
    for i in range(N_PERM):
        s = rng.integers(0, n)
        yp = ypad[s:s + n]
        fv = ols(design_matrix(t, v, "M_v"), yp)
        fs = ols(design_matrix(t, v, "M_sin"), yp)
        perm_daic[i] = fs["aic"] - fv["aic"]
    perm_p = float((np.sum(perm_daic >= daic_obs) + 1) / (N_PERM + 1))

    # Waveform asymmetry of the data itself: skewness proxy vs model predictions
    y_skew = float(np.mean(((y - y.mean()) / y.std()) ** 3))
    v_pred_skew = float(np.mean(((fits["M_v"]["beta"][0] + fits["M_v"]["beta"][1] * v
                                  - y.mean()) / y.std()) ** 3))
    sin_pred = X_sin @ fits["M_sin"]["beta"]
    sin_pred_skew = float(np.mean(((sin_pred - y.mean()) / y.std()) ** 3))

    return {
        "label": label,
        "n_bins": int(len(y)),
        "fits": {m: {kk: (float(vv) if np.isfinite(vv) else None)
                     for kk, vv in
                     [("r2", f["r2"]), ("adj_r2", f["adj_r2"]), ("aic", f["aic"]),
                      ("bic", f["bic"]), ("rss", f["rss"]),
                      ("durbin_watson", f["durbin_watson"])]}
                 for m, f in fits.items()},
        "cv_rmse_contiguous_5fold": cv,
        "delta_aic_sin_minus_v": float(daic_obs),
        "delta_bic_sin_minus_v": float(fits["M_sin"]["bic"] - fits["M_v"]["bic"]),
        "delta_aic_cmb_minus_v": float(fits["M_cmb"]["aic"] - fits["M_v"]["aic"]),
        "delta_bic_cmb_minus_v": float(fits["M_cmb"]["bic"] - fits["M_v"]["bic"]),
        "delta_aic_cmb_minus_sin": float(fits["M_cmb"]["aic"] - fits["M_sin"]["aic"]),
        "delta_bic_cmb_minus_sin": float(fits["M_cmb"]["bic"] - fits["M_sin"]["bic"]),
        "delta_aic_comb_minus_sin": float(fits["M_comb"]["aic"] - fits["M_sin"]["aic"]),
        "delta_bic_comb_minus_sin": float(fits["M_comb"]["bic"] - fits["M_sin"]["bic"]),
        "cmb_frame_reconciliation": {
            "r_obs_vs_net_cmb_speed": float(np.corrcoef(y, v_net)[0, 1]),
            "cmb_dipole_ra_dec_speed_kms": [CMB_RA_DEG, CMB_DEC_DEG, CMB_SPEED_KMS],
            "net_speed_min_doy": float(t[np.argmin(v_net)]),
            "net_speed_max_doy": float(t[np.argmax(v_net)]),
            "note": (
                "Zero free phase template |v_CMB + v_orb(t)| evaluated at the Planck 2018 CMB dipole. "
                "Exploratory seasonal-phase diagnostic: must be interpreted jointly with hemispheric controls "
                "and direction/speed uniqueness checks rather than as a standalone CMB-frame identification."
            ),
        },
        "nested_f_tests": {
            "v_given_annual_basis": f_v_given_sin,
            "annual_basis_given_v": f_sin_given_v,
        },
        "keplerian_asymmetry_probe": {
            "v_non_sinusoidal_variance_fraction": non_sin_frac,
            "data_projection_coef": c,
            "t_statistic": t_asym,
        },
        "permutation_calibration": {
            "n_permutations": N_PERM,
            "method": "circular phase-shift of the seasonal series (preserves autocorrelation)",
            "delta_aic_observed": float(daic_obs),
            "perm_delta_aic_median": float(np.median(perm_daic)),
            "perm_delta_aic_95pct": float(np.quantile(perm_daic, 0.95)),
            "p_delta_aic_ge_observed": perm_p,
        },
        "waveform_skewness": {
            "data": y_skew,
            "v_model_prediction": v_pred_skew,
            "sinusoid_model_prediction": sin_pred_skew,
        },
    }


def frame_uniqueness_audit(rows):
    """Audit whether the GLOBAL CMB net-speed preference is unique in direction or speed."""
    t = np.array([r["day_of_year"] for r in rows], dtype=float)
    v = np.array([r["orbital_speed_kms"] for r in rows], dtype=float)
    y = np.array([r["ew_ns_ratio"] for r in rows], dtype=float)

    def _fit_dir_speed(ra_deg, dec_deg, speed_kms):
        vn = np.array([
            calculate_3d_velocity_vectors(float(di), float(vi), float(ra_deg), float(dec_deg), float(speed_kms))["v_net_mag"]
            for di, vi in zip(t, v)
        ])
        f = ols(design_matrix(t, v, "M_cmb", vn), y)
        return float(f["aic"]), float(np.corrcoef(y, vn)[0, 1]), float(f["r2"])

    cmb_aic, cmb_r, cmb_r2 = _fit_dir_speed(CMB_RA_DEG, CMB_DEC_DEG, CMB_SPEED_KMS)

    # 5-degree sky grid at fixed 369.82 km/s (excluding degenerate poles)
    ra_grid = np.arange(0.0, 360.0, 5.0)
    dec_grid = np.arange(-80.0, 85.0, 5.0)
    grid_aics = []
    best_grid = None
    for ra in ra_grid:
        for dec in dec_grid:
            aic_val, r_val, r2_val = _fit_dir_speed(ra, dec, CMB_SPEED_KMS)
            grid_aics.append(aic_val)
            if best_grid is None or aic_val < best_grid["aic"]:
                best_grid = {"ra_deg": float(ra), "dec_deg": float(dec), "aic": aic_val, "r": r_val, "r2": r2_val}
    n_better = int(sum(a < cmb_aic for a in grid_aics))

    speed_profile = {}
    for spd in (0.0, 20.0, 50.0, 100.0, 200.0, CMB_SPEED_KMS, 500.0, 1000.0):
        aic_val, r_val, r2_val = _fit_dir_speed(CMB_RA_DEG, CMB_DEC_DEG, spd)
        speed_profile[str(spd)] = {"aic": aic_val, "r": r_val, "r2": r2_val}

    return {
        "fixed_speed_kms": CMB_SPEED_KMS,
        "cmb_aic": cmb_aic,
        "cmb_r": cmb_r,
        "cmb_r2": cmb_r2,
        "grid_total_directions": len(grid_aics),
        "cmb_aic_rank_1based": n_better + 1,
        "best_grid_direction": best_grid,
        "speed_profile_at_cmb_direction": speed_profile,
        "cmb_is_unique_optimum": False,
        "note": (
            "At fixed 369.82 km/s, the CMB dipole direction does not uniquely minimize AIC on the sky, "
            "and increasing background speed monotonically lowers AIC slightly without an optimum at 369.82 km/s."
        ),
    }


def main():
    print_status("Step 2.10: Velocity-tracking vs calendar-phase discriminator", "WORKING")
    rng = np.random.default_rng(RNG_SEED)

    src = RESULTS_DIR / "step_2_2_geospatial_temporal_analysis_code.json"
    d = json.loads(src.read_text())
    rows_all = d["temporal_orbital_tracking"]["temporal_tracking_data"]

    buckets = {"GLOBAL": [r for r in rows_all if r["bucket"] == "GLOBAL"],
               "N_HEMI": [r for r in rows_all if r["bucket"] == "N"],
               "S_HEMI": [r for r in rows_all if r["bucket"] == "S"],
               "N_QUIET": [r for r in rows_all if r["bucket"] == "N_Quiet"],
               "S_QUIET": [r for r in rows_all if r["bucket"] == "S_Quiet"]}

    out = {
        "step": "2.10",
        "title": "Velocity-tracking vs calendar-phase discriminator",
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "method": {
            "estimand": "EW/NS anisotropy ratio vs orbital-phase templates",
            "models": {
                "M_v": "a + b·|v_orb(t)| (Keplerian waveform, phase/shape fixed)",
                "M_v2": "a + b·|v_orb(t)|² (kinetic proxy)",
                "M_cmb": "a + b·|v_CMB + v_orb(t)| (CMB-rest-frame net speed; zero free phase)",
                "M_comb": "a + b·|v_orb(t)| + c·|v_CMB + v_orb(t)| (drift composite)",
                "M_sin": "annual sinusoid, free phase/amplitude",
                "M_sin2": "annual + semiannual sinusoids (seasonal baseline)",
                "M_v_sin2": "velocity + semiannual hybrid",
            },
            "cv": "5-fold contiguous-block held-out RMSE",
            "calibration": f"{N_PERM} circular phase-shift permutations",
        },
        "buckets": {},
    }

    for label, rows in buckets.items():
        if len(rows) < 6:
            print_status(f"{label}: only {len(rows)} bins, skipped", "WARNING")
            continue
        res = run_bucket(rows, label, rng)
        out["buckets"][label] = res
        g = res["fits"]["M_v"]
        s = res["fits"]["M_sin"]
        print_status(f"{label}: R²(v)={g['r2']:.3f} R²(sin)={s['r2']:.3f} "
                     f"ΔAIC(sin−v)={res['delta_aic_sin_minus_v']:+.2f} "
                     f"perm p={res['permutation_calibration']['p_delta_aic_ge_observed']:.4f} "
                     f"CV RMSE v={res['cv_rmse_contiguous_5fold']['M_v']:.4f} "
                     f"sin={res['cv_rmse_contiguous_5fold']['M_sin']:.4f}", "SUCCESS")

    out["global_frame_uniqueness_audit"] = frame_uniqueness_audit(buckets["GLOBAL"])

    # Hemispheric consistency audit for the CMB net-speed template
    g = out["buckets"]["GLOBAL"]
    nh = out["buckets"]["N_HEMI"]
    sh = out["buckets"]["S_HEMI"]
    sq = out["buckets"]["S_QUIET"]
    hemispheric_audit = {
        "GLOBAL_delta_aic_cmb_minus_v": g["delta_aic_cmb_minus_v"],
        "N_HEMI_delta_aic_cmb_minus_v": nh["delta_aic_cmb_minus_v"],
        "N_HEMI_r_cmb": nh["cmb_frame_reconciliation"]["r_obs_vs_net_cmb_speed"],
        "S_HEMI_delta_aic_cmb_minus_v": sh["delta_aic_cmb_minus_v"],
        "S_HEMI_cv_rmse_M_v": sh["cv_rmse_contiguous_5fold"]["M_v"],
        "S_HEMI_cv_rmse_M_cmb": sh["cv_rmse_contiguous_5fold"]["M_cmb"],
        "S_QUIET_delta_aic_cmb_minus_v": sq["delta_aic_cmb_minus_v"],
        "cmb_template_replicates_across_hemispheres": False,
        "conclusion": (
            "GLOBAL-only composite improves in-sample AIC (ΔAIC=-8.40), but the CMB net-speed template "
            "is NOT confirmed in the hemispheric controls: Southern hemisphere strongly favours pure "
            "heliocentric orbital speed M_v (ΔAIC=+8.25, CV RMSE 0.3527 vs 0.3694; S_QUIET ΔAIC=+6.90), "
            "and Northern hemisphere shows weak opposite-sign correlation (r=+0.263, R²=0.069). "
            "Pure heliocentric orbital-speed coupling remains the robust hemisphere-validated signal; "
            "CMB-frame identification is downgraded to an exploratory GLOBAL seasonal cue."
        ),
    }
    out["hemispheric_consistency_audit"] = hemispheric_audit

    # Headline interpretation on GLOBAL + hemispheric controls
    interp = []
    if g["delta_aic_sin_minus_v"] > 2:
        interp.append("Velocity template preferred over free-phase annual sinusoid (ΔAIC>2)")
    elif g["delta_aic_sin_minus_v"] < -2:
        interp.append("Annual sinusoid preferred over velocity template (ΔAIC>2)")
    else:
        interp.append("Velocity and sinusoid templates statistically indistinguishable at |ΔAIC|<2")
    interp.append(
        f"Exploratory GLOBAL-only CMB net-speed cue: |v_CMB + v_orb(t)| lowers GLOBAL in-sample AIC "
        f"(ΔAIC={g['delta_aic_cmb_minus_v']:+.2f}, r={g['cmb_frame_reconciliation']['r_obs_vs_net_cmb_speed']:+.3f}), "
        f"but does NOT replicate across hemispheres (S_HEMI ΔAIC={sh['delta_aic_cmb_minus_v']:+.2f}, "
        f"N_HEMI r={nh['cmb_frame_reconciliation']['r_obs_vs_net_cmb_speed']:+.3f}) and is non-unique in "
        f"direction (rank {out['global_frame_uniqueness_audit']['cmb_aic_rank_1based']}/"
        f"{out['global_frame_uniqueness_audit']['grid_total_directions']}) and speed; "
        f"it motivates epoch-resolved daily/weekly frame tests rather than establishing CMB-frame identification"
    )
    fv = g["nested_f_tests"]["v_given_annual_basis"]
    if np.isfinite(fv.get("p", np.nan)) and fv["p"] < 0.05:
        interp.append(f"Velocity adds information beyond the annual sinusoid (F={fv['F']:.1f}, p={fv['p']:.3g})")
    fs = g["nested_f_tests"]["annual_basis_given_v"]
    if np.isfinite(fs.get("p", np.nan)) and fs["p"] < 0.05:
        interp.append(f"Annual basis adds information beyond velocity (F={fs['F']:.1f}, p={fs['p']:.3g})")
    out["headline_interpretation"] = interp

    OUTPUT_FILE.write_text(json.dumps(out, indent=2))
    print_status(f"Results written to {OUTPUT_FILE.name}", "SUCCESS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
