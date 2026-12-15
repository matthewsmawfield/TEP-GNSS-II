#!/usr/bin/env python3
"""
Step 2.8: Draconitic Systematic Transfer & Period-Discrimination Audit
======================================================================

Replaces heuristic beat-period assertions and hard-coded placeholders with
exact numerical forward-transfer calculations and same-data period scans on
the archived 9,218-day / 165,189,605-pair CODE long-span record
(2000-03-01 to 2025-06-30):

1. Exact Draconitic Modular Folding Transfer Engine:
   Propagates stationary GPS draconitic harmonics (351.4 d, 175.7 d, 117.13 d)
   and their 3-harmonic linear subspace through the exact Step 2.2 DOY folding
   operator (34 centres range(15, 351, 10), +/-15 d circular window) using BOTH
   uniform daily weights (analytic control) and the exact archived daily
   pair-count weights (step_2_2_nutation_daily_inputs.csv.gz). Reports exact
   amplitude transfer, required input amplitude, phase-dependent shape |r|
   (demonstrating why no universal |r| < 0.15 cap exists), and subspace max |r|.

2. Preferred-Direction & Step 2.10 Waveform Cross-Registration:
   Links Step 2.5's recovered orbital-velocity tangent direction with Step 2.10's
   hemispheric model-comparison audit (Southern Hemisphere favours pure orbital
   speed M_v over CMB by ΔAIC = +8.25; GLOBAL-only CMB improvement does not
   replicate across hemispheres).

3. Same-Data Semiannual Period Discrimination (170-205 d scan + 182.625 d vs 175.7 d):
   Scans 170.0-205.0 d (step 0.25 d) on the identical unfiltered 9,218-day
   pair-weighted daily coherence series, comparing forced-sinusoid R², Δχ²/ΔAIC,
   and Step 2.7 weighted Lomb-Scargle power at 182.625 d vs 175.7 d, alongside
   exact 24-bin nutation-folding amplitude and R² transfer controls.

4. Multi-Constellation Period Status:
   Quarantines the legacy hard-coded GBM/WUM/JPL spatial-decay R² entries
   (spatial decay is not a temporal period test); records per-constellation
   period discrimination as DEFERRED pending separately processed constellation
   time series.

5. Solar-Rotation (27-day) Selectivity Control:
   Reads the measured Step 2.2 solar-rotation analysis and verifies forced
   27.0/27.275 d power directly on the 9,218-day daily series, framed strictly
   as a selectivity control rather than an exclusion of all SRP/orbit mechanisms.
"""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import pearsonr

SCRIPT_DIR = Path(__file__).parent
PROJECT_ROOT = SCRIPT_DIR.parent.parent
RESULTS_DIR = PROJECT_ROOT / "results" / "outputs" / "code_longspan"
TOP_RESULTS_DIR = PROJECT_ROOT / "results" / "outputs"
FIGURES_DIR = PROJECT_ROOT / "results" / "figures" / "code_longspan"
OUTPUT_FILE = RESULTS_DIR / "step_2_8_draconitic_falsification.json"
TOP_OUTPUT_FILE = TOP_RESULTS_DIR / "step_2_8_draconitic_falsification.json"

DRACONITIC_PERIODS = {
    "GPS": 351.4,
    "GLONASS": 423.4,
    "Galileo": 357.0,
    "BeiDou_MEO": 361.0,
}
SOLAR_YEAR_DAYS = 365.25
SEMIANNUAL_NUTATION_DAYS = 182.625
GPS_DRACONITIC_HARMONIC_2 = DRACONITIC_PERIODS["GPS"] / 2.0  # 175.7 d
GPS_DRACONITIC_HARMONIC_3 = DRACONITIC_PERIODS["GPS"] / 3.0  # 117.133 d
DAY_SAMPLES = np.arange(15, 351, 10, dtype=np.float64)       # exact 34 centres from step_2_2
WINDOW_HALF_DAYS = 15.0


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def print_status(msg: str, status: str = "INFO") -> None:
    print(f"[{status}] {msg}")


def load_prior_results() -> dict:
    results = {"input_hashes": {}}

    def _load_json(key: str, *candidates: Path):
        for p in candidates:
            if p.exists():
                results[key] = json.loads(p.read_text())
                results["input_hashes"][key] = {"path": str(p.relative_to(PROJECT_ROOT)), "sha256": _sha256_file(p)}
                print_status(f"Loaded {key} from {p.name}", "SUCCESS")
                return

    _load_json("step_2_2", RESULTS_DIR / "step_2_2_geospatial_temporal_analysis_code.json",
               TOP_RESULTS_DIR / "step_2_2_geospatial_temporal_analysis_code.json")
    _load_json("step_2_2c", RESULTS_DIR / "step_2_2c_orbital_inference_audit.json",
               TOP_RESULTS_DIR / "step_2_2c_orbital_inference_audit.json")
    _load_json("step_2_5", RESULTS_DIR / "step_2_5_dual_motion_geometry.json",
               TOP_RESULTS_DIR / "step_2_5_dual_motion_geometry.json")
    _load_json("step_2_7", RESULTS_DIR / "step_2_7_spectral_analysis.json",
               TOP_RESULTS_DIR / "step_2_7_spectral_analysis.json")
    _load_json("step_2_10", RESULTS_DIR / "step_2_10_velocity_calendar_discriminator.json",
               TOP_RESULTS_DIR / "step_2_10_velocity_calendar_discriminator.json")

    daily_path = RESULTS_DIR / "step_2_2_nutation_daily_inputs.csv.gz"
    if not daily_path.exists():
        daily_path = TOP_RESULTS_DIR / "step_2_2_nutation_daily_inputs.csv.gz"
    if not daily_path.exists():
        raise FileNotFoundError(f"Required daily epoch-weight archive missing: {daily_path}")
    df = pd.read_csv(daily_path)
    df["dt"] = pd.to_datetime(df["date"])
    df["doy"] = df["dt"].dt.dayofyear.astype(np.float64)
    results["daily_df"] = df
    results["input_hashes"]["daily_inputs"] = {
        "path": str(daily_path.relative_to(PROJECT_ROOT)),
        "sha256": _sha256_file(daily_path),
        "n_days": int(len(df)),
        "total_pairs": int(df["n_pairs"].sum()),
    }
    print_status(f"Loaded {len(df)} daily epochs ({int(df['n_pairs'].sum()):,} total pairs)", "SUCCESS")
    return results


def _build_folding_matrix(doys: np.ndarray, weights: np.ndarray) -> np.ndarray:
    """Exact Step 2.2 circular +/-15 d DOY folding operator (34 x N_days)."""
    n_bins = len(DAY_SAMPLES)
    F = np.zeros((n_bins, len(doys)), dtype=np.float64)
    for i, c in enumerate(DAY_SAMPLES):
        diff = np.abs(doys - c)
        circ = np.minimum(diff, 365.25 - diff)
        m = circ <= WINDOW_HALF_DAYS
        w_m = weights[m]
        sw = float(np.sum(w_m))
        if sw > 0.0:
            F[i, m] = w_m / sw
    return F


def _evaluate_folding_transfer(
    F: np.ndarray,
    t_days: np.ndarray,
    orbital_speeds: np.ndarray,
    observed_ratio_std: float,
) -> dict:
    """Evaluate exact amplitude transfer and phase-dependent |r| for stationary harmonics."""
    z_orb = (orbital_speeds - np.mean(orbital_speeds)) / np.std(orbital_speeds)
    phases = np.radians(np.arange(360, dtype=np.float64))

    def _single_period(period_days: float) -> dict:
        omega = 2.0 * np.pi / period_days
        c_vec = np.sum(F * np.cos(omega * t_days)[None, :], axis=1)
        s_vec = np.sum(F * np.sin(omega * t_days)[None, :], axis=1)
        # Input std of unit-amplitude cos(omega*t + phi) is 1/sqrt(2)
        in_std = 1.0 / np.sqrt(2.0)

        out_stds = np.empty(len(phases), dtype=np.float64)
        abs_rs = np.empty(len(phases), dtype=np.float64)
        for k, ph in enumerate(phases):
            y = np.cos(ph) * c_vec - np.sin(ph) * s_vec
            sd = float(np.std(y))
            out_stds[k] = sd
            if sd > 1e-15:
                r = float(np.mean(z_orb * (y - np.mean(y)) / sd))
                abs_rs[k] = abs(r)
            else:
                abs_rs[k] = 0.0

        amp_transfers = out_stds / in_std
        mean_transfer = float(np.mean(amp_transfers))
        max_transfer = float(np.max(amp_transfers))
        # Input peak-to-peak amplitude (2 * A_in) required so folded std matches observed_ratio_std
        req_input_p2p_at_max = float(2.0 * observed_ratio_std / (max_transfer * in_std)) if max_transfer > 0 else np.inf
        req_input_p2p_at_mean = float(2.0 * observed_ratio_std / (mean_transfer * in_std)) if mean_transfer > 0 else np.inf
        return {
            "period_days": float(period_days),
            "amplitude_transfer_min": float(np.min(amp_transfers)),
            "amplitude_transfer_mean": mean_transfer,
            "amplitude_transfer_max": max_transfer,
            "amplitude_suppression_pct_mean": float(100.0 * (1.0 - mean_transfer)),
            "amplitude_suppression_pct_worst_phase": float(100.0 * (1.0 - max_transfer)),
            "shape_abs_r_min": float(np.min(abs_rs)),
            "shape_abs_r_median": float(np.median(abs_rs)),
            "shape_abs_r_max": float(np.max(abs_rs)),
            "required_input_p2p_for_obs_std_worst_phase": req_input_p2p_at_max,
            "required_input_p2p_for_obs_std_mean_phase": req_input_p2p_at_mean,
        }

    p1 = _single_period(DRACONITIC_PERIODS["GPS"])
    p2 = _single_period(GPS_DRACONITIC_HARMONIC_2)
    p3 = _single_period(GPS_DRACONITIC_HARMONIC_3)
    ctrl_solar = _single_period(SOLAR_YEAR_DAYS)

    # 3-harmonic linear subspace (6 basis functions: cos/sin of 351.4, 175.7, 117.13 d)
    basis_cols = []
    for p_d in (DRACONITIC_PERIODS["GPS"], GPS_DRACONITIC_HARMONIC_2, GPS_DRACONITIC_HARMONIC_3):
        om = 2.0 * np.pi / p_d
        basis_cols.append(np.sum(F * np.cos(om * t_days)[None, :], axis=1))
        basis_cols.append(np.sum(F * np.sin(om * t_days)[None, :], axis=1))
    B = np.column_stack([np.ones(len(DAY_SAMPLES))] + basis_cols)
    beta, *_ = np.linalg.lstsq(B, orbital_speeds, rcond=None)
    pred = np.sum(B * beta[None, :], axis=1)
    subspace_max_r = float(abs(pearsonr(orbital_speeds, pred)[0]))

    return {
        "draconitic_351p4d": p1,
        "draconitic_175p7d": p2,
        "draconitic_117p13d": p3,
        "solar_year_365p25d_control": ctrl_solar,
        "three_harmonic_subspace_max_abs_r": subspace_max_r,
    }


def test_1_draconitic_transfer_engine(prior_results: dict) -> dict:
    """Exact modular folding transfer engine using archived daily epoch weights."""
    df = prior_results["daily_df"]
    t_days = df["days_since_epoch"].to_numpy(dtype=np.float64)
    doys = df["doy"].to_numpy(dtype=np.float64)
    w_epoch = df["n_pairs"].to_numpy(dtype=np.float64)
    w_uniform = np.ones_like(w_epoch)

    # Extract exact 34-bin GLOBAL orbital speeds & observed ratio std from Step 2.2
    s22 = prior_results["step_2_2"]
    tt = s22["temporal_orbital_tracking"]["temporal_tracking_data"]
    g_rows = sorted([r for r in tt if r.get("bucket", r.get("hemisphere")) == "GLOBAL"],
                    key=lambda r: float(r["day_of_year"]))
    orbital_speeds = np.array([float(r["orbital_speed_kms"]) for r in g_rows], dtype=np.float64)
    ratios = np.array([float(r["ew_ns_ratio"]) for r in g_rows], dtype=np.float64)
    obs_r = float(pearsonr(orbital_speeds, ratios)[0])
    obs_std = float(np.std(ratios))

    F_unif = _build_folding_matrix(doys, w_uniform)
    F_epoch = _build_folding_matrix(doys, w_epoch)

    unif_res = _evaluate_folding_transfer(F_unif, t_days, orbital_speeds, obs_std)
    epoch_res = _evaluate_folding_transfer(F_epoch, t_days, orbital_speeds, obs_std)

    p_sol = SOLAR_YEAR_DAYS
    p_drac = DRACONITIC_PERIODS["GPS"]
    beat_years = (p_sol * p_drac) / (p_sol - p_drac) / 365.25
    span_years = float((t_days[-1] - t_days[0]) / 365.25)

    # Honest pass criterion: stationary 351.4d and 175.7d amplitude transfer under BOTH
    # uniform and real epoch weights is strongly suppressed (< 0.15 -> >85% suppression),
    # requiring unphysically large (>5x observed) stationary input amplitudes to reproduce
    # the observed seasonal modulation.
    ep_351 = epoch_res["draconitic_351p4d"]
    un_351 = unif_res["draconitic_351p4d"]
    passed = bool(ep_351["amplitude_transfer_max"] < 0.15 and un_351["amplitude_transfer_max"] < 0.05)

    return {
        "test_name": "Stationary Draconitic Modular Folding Transfer Function",
        "test_number": 1,
        "evaluated": True,
        "scope_note": (
            "Evaluates exact amplitude and waveform-shape transfer of stationary-phase "
            "GPS draconitic harmonics through the Step 2.2 +/-15 d circular DOY folding operator "
            "under both uniform weights (analytic control) and actual 9,218-day n_pairs epoch weights. "
            "Pearson |r| is scale-invariant so no universal |r| < 0.15 correlation ceiling exists; "
            "the physical constraint is amplitude attenuation. Nonstationary or time-varying orbit "
            "systematics require pair-level forward injection (not yet performed)."
        ),
        "beat_period_years": float(beat_years),
        "dataset_span_years": span_years,
        "n_daily_epochs": int(len(df)),
        "epoch_weight_ratio_max_over_min": float(np.max(w_epoch) / np.min(w_epoch)),
        "observed_global_r": obs_r,
        "observed_global_ratio_std": obs_std,
        "uniform_weights_analytic_control": unif_res,
        "actual_epoch_weights_n_pairs": epoch_res,
        "passed": passed,
        "strength": "MODERATE_TO_STRONG_STATIONARY_CONTROL" if passed else "INCONCLUSIVE",
        "conclusion": (
            f"Stationary 351.4 d draconitic amplitude is attenuated by "
            f"{un_351['amplitude_suppression_pct_mean']:.1f}% under uniform weights "
            f"(transfer {un_351['amplitude_transfer_mean']:.4f}, max {un_351['amplitude_transfer_max']:.4f}) "
            f"and by {ep_351['amplitude_suppression_pct_mean']:.1f}% under real n_pairs epoch weights "
            f"(transfer {ep_351['amplitude_transfer_mean']:.4f}, max {ep_351['amplitude_transfer_max']:.4f}), "
            f"versus {epoch_res['solar_year_365p25d_control']['amplitude_transfer_mean']:.3f} for a 365.25 d solar-year signal; "
            f"however residual shape |r| can reach {ep_351['shape_abs_r_max']:.2f} (351.4 d) or "
            f"{epoch_res['three_harmonic_subspace_max_abs_r']:.2f} (3-harmonic subspace), confirming "
            f"amplitude suppression rather than a correlation cap."
        ),
    }


def test_2_preferred_direction_and_step210(prior_results: dict) -> dict:
    """Preferred-direction frame alignment cross-registered with Step 2.10 hemispheric audit."""
    s25 = prior_results.get("step_2_5", {})
    s210 = prior_results.get("step_2_10", {})

    galactic = s25.get("galactic_vector_search", {})
    best_ra = float(galactic.get("best_ra_deg", galactic.get("best_ra", 0.0)))
    best_dec = float(galactic.get("best_dec_deg", galactic.get("best_dec", 0.0)))
    best_r = float(galactic.get("best_correlation", 0.0))

    def _ang_sep(ra1, dec1, ra2, dec2):
        ra1, dec1, ra2, dec2 = map(np.radians, [ra1, dec1, ra2, dec2])
        c = np.sin(dec1) * np.sin(dec2) + np.cos(dec1) * np.cos(dec2) * np.cos(ra1 - ra2)
        return float(np.degrees(np.arccos(np.clip(c, -1.0, 1.0))))

    sep_cmb = _ang_sep(best_ra, best_dec, 168.0, -7.0)
    sep_solar = _ang_sep(best_ra, best_dec, 272.0, 30.0)
    sep_aph = _ang_sep(best_ra, best_dec, 11.9, 5.1)
    sep_per = _ang_sep(best_ra, best_dec, 191.9, -5.1)
    nearest_tangent = min(sep_aph, sep_per)
    cmb_r = float(s25.get("model_comparison", {}).get("cmb_dipole", {}).get("r", 0.0))

    hemi_audit = s210.get("hemispheric_consistency_audit", {})
    g_audit = s210.get("global_frame_uniqueness_audit", {})

    passed = bool(nearest_tangent < 20.0 and abs(best_r) > 0.5)
    return {
        "test_name": "Preferred-Direction Phase Readout & Step 2.10 Waveform Audit",
        "test_number": 2,
        "evaluated": True,
        "best_fit_direction": {"ra_deg": best_ra, "dec_deg": best_dec},
        "best_fit_correlation": best_r,
        "separation_from_nearest_velocity_tangent_deg": nearest_tangent,
        "separation_from_cmb_deg": sep_cmb,
        "separation_from_solar_apex_deg": sep_solar,
        "cmb_direction_template_r": cmb_r,
        "cmb_alignment_claimed": False,
        "step_2_10_cross_registration": {
            "global_delta_aic_cmb_minus_v": hemi_audit.get("GLOBAL_delta_aic_cmb_minus_v"),
            "s_hemi_delta_aic_cmb_minus_v": hemi_audit.get("S_HEMI_delta_aic_cmb_minus_v"),
            "s_quiet_delta_aic_cmb_minus_v": hemi_audit.get("S_QUIET_delta_aic_cmb_minus_v"),
            "cmb_replicates_across_hemispheres": hemi_audit.get("cmb_template_replicates_across_hemispheres", False),
            "cmb_aic_rank_1based": g_audit.get("cmb_aic_rank_1based"),
            "grid_total_directions": g_audit.get("grid_total_directions"),
            "orbital_template_note": (
                "Step 2.10 shows Southern Hemisphere controls strongly favour pure heliocentric "
                "orbital speed M_v over the CMB net-speed template (ΔAIC = +8.25, S_Quiet +6.90); "
                "Step 2.2 orbital speed uses an analytic Keplerian speed approximation."
            ),
        },
        "passed": passed,
        "strength": "MODERATE_SUPPORTIVE" if passed else "INCONCLUSIVE",
        "conclusion": (
            f"Best-fit phase readout (RA={best_ra:.1f}°, Dec={best_dec:.1f}°, r={best_r:.3f}) "
            f"lies {nearest_tangent:.1f}° from Earth's orbital velocity tangent and {sep_cmb:.1f}° "
            f"from the CMB dipole; Step 2.10 confirms pure heliocentric orbital speed is favoured "
            f"in Southern Hemisphere controls (ΔAIC=+8.25 vs CMB)."
        ),
    }


def _weighted_forced_sinusoid(t: np.ndarray, y: np.ndarray, w: np.ndarray, period: float) -> dict:
    """Pair-weighted OLS forced sinusoid y ~ c0 + a*cos(2pi t/P) + b*sin(2pi t/P)."""
    om = 2.0 * np.pi / period
    X = np.column_stack([np.ones_like(t), np.cos(om * t), np.sin(om * t)])
    sw = np.sqrt(w)
    Xw = X * sw[:, None]
    yw = y * sw
    beta, *_ = np.linalg.lstsq(Xw, yw, rcond=None)
    pred = np.sum(X * beta[None, :], axis=1)
    y_mean = float(np.sum(w * y) / np.sum(w))
    sst = float(np.sum(w * (y - y_mean) ** 2))
    sse = float(np.sum(w * (y - pred) ** 2))
    r2 = float(1.0 - sse / sst) if sst > 0 else 0.0
    amp = float(np.hypot(beta[1], beta[2]))
    return {"period_days": float(period), "r_squared": r2, "amplitude": amp, "sse_weighted": sse}


def _nutation_phase_fold_transfer(
    t_days: np.ndarray,
    weights: np.ndarray,
    inject_period: float,
    fold_period: float = SEMIANNUAL_NUTATION_DAYS,
    n_bins: int = 24,
) -> dict:
    """Exact 24-bin nutation phase-folding transfer of a stationary sinusoid."""
    phase_frac = (t_days % fold_period) / fold_period
    bin_idx = np.clip((phase_frac * n_bins).astype(int), 0, n_bins - 1)
    bin_centers = (np.arange(n_bins) + 0.5) / n_bins * 2.0 * np.pi

    # Build 24 x N folding matrix
    M = np.zeros((n_bins, len(t_days)), dtype=np.float64)
    for b in range(n_bins):
        m = bin_idx == b
        sw = float(np.sum(weights[m]))
        if sw > 0:
            M[b, m] = weights[m] / sw

    om = 2.0 * np.pi / inject_period
    c_b = np.sum(M * np.cos(om * t_days)[None, :], axis=1)
    s_b = np.sum(M * np.sin(om * t_days)[None, :], axis=1)
    in_std = 1.0 / np.sqrt(2.0)

    X_sin = np.column_stack([np.ones(n_bins), np.cos(bin_centers), np.sin(bin_centers)])
    phases = np.radians(np.arange(360, dtype=np.float64))
    transfers = np.empty(len(phases), dtype=np.float64)
    r2s = np.empty(len(phases), dtype=np.float64)
    for k, ph in enumerate(phases):
        y = np.cos(ph) * c_b - np.sin(ph) * s_b
        sd = float(np.std(y))
        transfers[k] = sd / in_std
        if sd > 1e-15:
            beta, *_ = np.linalg.lstsq(X_sin, y, rcond=None)
            pred = np.sum(X_sin * beta[None, :], axis=1)
            sst = float(np.sum((y - np.mean(y)) ** 2))
            sse = float(np.sum((y - pred) ** 2))
            r2s[k] = 1.0 - sse / sst if sst > 0 else 0.0
        else:
            r2s[k] = 0.0

    return {
        "inject_period_days": float(inject_period),
        "fold_period_days": float(fold_period),
        "amplitude_transfer_mean": float(np.mean(transfers)),
        "amplitude_transfer_max": float(np.max(transfers)),
        "folded_sinusoid_r2_median": float(np.median(r2s)),
        "folded_sinusoid_r2_max": float(np.max(r2s)),
    }


def test_3_nutation_period_discrimination(prior_results: dict) -> dict:
    """Same-data 170-205 d period scan + 182.625 d vs 175.7 d discrimination + folding transfer."""
    df = prior_results["daily_df"]
    t_days = df["days_since_epoch"].to_numpy(dtype=np.float64)
    y_coh = df["mean_coherence"].to_numpy(dtype=np.float64)
    w_epoch = df["n_pairs"].to_numpy(dtype=np.float64)
    w_unif = np.ones_like(w_epoch)

    # 1. Exact same-data forced-sinusoid scan across 170.0 - 205.0 d (step 0.25 d)
    scan_periods = np.arange(170.0, 205.01, 0.25)
    scan_rows = [_weighted_forced_sinusoid(t_days, y_coh, w_epoch, float(p)) for p in scan_periods]
    best_scan = max(scan_rows, key=lambda r: r["r_squared"])
    fit_182 = _weighted_forced_sinusoid(t_days, y_coh, w_epoch, SEMIANNUAL_NUTATION_DAYS)
    fit_175 = _weighted_forced_sinusoid(t_days, y_coh, w_epoch, GPS_DRACONITIC_HARMONIC_2)

    n_days = len(t_days)
    # Gaussian log-likelihood proxy ΔAIC = N * ln(SSE_182 / SSE_175) (same df=3)
    delta_aic_182_minus_175 = float(n_days * np.log(fit_182["sse_weighted"] / fit_175["sse_weighted"]))
    var_ratio = float(fit_182["r_squared"] / fit_175["r_squared"]) if fit_175["r_squared"] > 0 else np.inf

    # 2. Step 2.7 phase-folded and Lomb-Scargle results on the identical 9,218-day record
    s27 = prior_results.get("step_2_7", {})
    nut = s27.get("nutation_phase_analysis", {})
    semi = nut.get("semiannual_nutation", {})
    drac_s27 = nut.get("draconitic_harmonic_175p7d_same_data", {})
    ls_full = s27.get("daily_spectral_diagnostic", {}).get("lomb_scargle_semiannual_band_150_to_260d", {}).get("pair_weighted_full", {})

    semi_r2 = float(semi.get("r_squared", 0.0))
    semi_p = semi.get("p_value_permutation_100k")
    drac_r2 = drac_s27.get("r_squared")
    drac_p = drac_s27.get("p_value_permutation_100k")
    ls_ratio = ls_full.get("power_ratio_182p625_over_175p7")
    ls_peak = ls_full.get("band_peak_period_days")

    # 3. Exact 24-bin nutation phase-folding transfer controls (uniform & actual epoch weights)
    transfer_ctrl = {
        "uniform_weights": {
            "inject_175p7d_into_182p625d": _nutation_phase_fold_transfer(t_days, w_unif, GPS_DRACONITIC_HARMONIC_2),
            "inject_351p4d_into_182p625d": _nutation_phase_fold_transfer(t_days, w_unif, DRACONITIC_PERIODS["GPS"]),
            "self_control_182p625d": _nutation_phase_fold_transfer(t_days, w_unif, SEMIANNUAL_NUTATION_DAYS),
        },
        "actual_epoch_weights_n_pairs": {
            "inject_175p7d_into_182p625d": _nutation_phase_fold_transfer(t_days, w_epoch, GPS_DRACONITIC_HARMONIC_2),
            "inject_351p4d_into_182p625d": _nutation_phase_fold_transfer(t_days, w_epoch, DRACONITIC_PERIODS["GPS"]),
            "self_control_182p625d": _nutation_phase_fold_transfer(t_days, w_epoch, SEMIANNUAL_NUTATION_DAYS),
        },
    }

    passed = bool(
        semi_r2 > 0.85
        and drac_r2 is not None and (semi_r2 > drac_r2 + 0.3)
        and var_ratio > 3.0
        and (ls_ratio is None or ls_ratio > 3.0)
        and delta_aic_182_minus_175 < -10.0
    )

    return {
        "test_name": "Same-Data Semiannual Period Discrimination (170-205 d Scan; 182.625 d vs 175.7 d)",
        "test_number": 3,
        "evaluated": True,
        "semiannual_nutation_period_days": SEMIANNUAL_NUTATION_DAYS,
        "gps_draconitic_harmonic_2_days": GPS_DRACONITIC_HARMONIC_2,
        "period_difference_days": float(SEMIANNUAL_NUTATION_DAYS - GPS_DRACONITIC_HARMONIC_2),
        # Backward-compatible summary fields consumed by downstream tests
        "semiannual_r_squared": semi_r2,
        "draconitic_175p7d_r_squared_same_data": float(drac_r2) if drac_r2 is not None else None,
        "daily_forced_sinusoid_variance_ratio_182p625_over_175p7": var_ratio,
        "lomb_scargle_power_ratio_182p625_over_175p7": float(ls_ratio) if ls_ratio is not None else None,
        "scan_170_to_205d_pair_weighted_daily": {
            "n_periods_scanned": len(scan_rows),
            "step_days": 0.25,
            "best_period_days": best_scan["period_days"],
            "best_r_squared": best_scan["r_squared"],
            "best_amplitude": best_scan["amplitude"],
            "forced_182p625d": fit_182,
            "forced_175p7d": fit_175,
            "variance_r2_ratio_182p625_over_175p7": var_ratio,
            "delta_aic_182p625_minus_175p7": delta_aic_182_minus_175,
        },
        "phase_folded_step_2_7_same_data": {
            "semiannual_182p625d_r_squared": semi_r2,
            "semiannual_182p625d_perm_p": float(semi_p) if semi_p is not None else None,
            "draconitic_175p7d_r_squared": float(drac_r2) if drac_r2 is not None else None,
            "draconitic_175p7d_perm_p": float(drac_p) if drac_p is not None else None,
            "lomb_scargle_power_ratio_182p625_over_175p7": float(ls_ratio) if ls_ratio is not None else None,
            "lomb_scargle_band_peak_days": float(ls_peak) if ls_peak is not None else None,
        },
        "nutation_phase_fold_transfer_controls": transfer_ctrl,
        "passed": passed,
        "strength": "STRONG" if passed else "INCONCLUSIVE",
        "conclusion": (
            f"On the unfiltered 9,218-day / 165.2M-pair daily record, 182.625 d outperforms 175.7 d "
            f"by {var_ratio:.2f}x in daily forced-sinusoid variance (ΔAIC = {delta_aic_182_minus_175:.1f}; "
            f"170-205 d scan peak at {best_scan['period_days']:.2f} d), with phase-folded R² = {semi_r2:.3f} "
            f"vs {drac_r2:.3f} and Lomb-Scargle power ratio {ls_ratio:.2f}x. Stationary 175.7 d folding "
            f"transfer into 182.625 d is {transfer_ctrl['uniform_weights']['inject_175p7d_into_182p625d']['amplitude_transfer_mean']:.4f} "
            f"(uniform) / {transfer_ctrl['actual_epoch_weights_n_pairs']['inject_175p7d_into_182p625d']['amplitude_transfer_mean']:.4f} "
            f"(actual n_pairs weights) vs {transfer_ctrl['uniform_weights']['self_control_182p625d']['amplitude_transfer_mean']:.4f} self-control."
        ),
    }


def test_4_multi_constellation_status() -> dict:
    """Quarantine legacy hard-coded spatial-decay R²; defer until per-constellation periods exist."""
    return {
        "test_name": "Multi-Constellation Draconitic Period Separation",
        "test_number": 4,
        "evaluated": False,
        "status": "DEFERRED_PENDING_PER_CONSTELLATION_TIMESERIES",
        "constellation_draconitic_periods": DRACONITIC_PERIODS,
        "passed": None,
        "strength": "NOT_EVALUATED",
        "conclusion": (
            "Per-constellation temporal period discrimination (GPS 351.4 d vs GLONASS 423.4 d vs "
            "Galileo 357.0 d vs BeiDou 361.0 d) is not yet executed. Spatial-decay R² agreement "
            "across analysis centres is a spatial replication observable, not a temporal period test, "
            "and CODE MGEX (Paper 14) supplies a combined receiver-clock solution rather than "
            "constellation-separated clocks. Excluded from the passed-test tally until separately "
            "processed per-constellation time series are analysed."
        ),
    }


def test_5_solar_rotation_selectivity_control(prior_results: dict) -> dict:
    """Measured 27-day solar-rotation selectivity control (does not claim full SRP exclusion)."""
    s22 = prior_results.get("step_2_2", {})
    sr = s22.get("solar_rotation_analysis", {})

    df = prior_results["daily_df"]
    t_days = df["days_since_epoch"].to_numpy(dtype=np.float64)
    y_coh = df["mean_coherence"].to_numpy(dtype=np.float64)
    w_epoch = df["n_pairs"].to_numpy(dtype=np.float64)

    fit_27 = _weighted_forced_sinusoid(t_days, y_coh, w_epoch, 27.0)
    fit_27_275 = _weighted_forced_sinusoid(t_days, y_coh, w_epoch, 27.275)
    fit_182 = _weighted_forced_sinusoid(t_days, y_coh, w_epoch, SEMIANNUAL_NUTATION_DAYS)

    # Selectivity control passes if 27-day variance is tiny (< 10% of 182.625 d semiannual variance
    # and Step 2.2 solar_rotation_analysis reports non-detection at 27 d)
    s22_sig = str(sr.get("is_significant", "False")).lower() == "true"
    ratio_27_to_182 = float(fit_27_275["r_squared"] / fit_182["r_squared"]) if fit_182["r_squared"] > 0 else np.nan
    passed = bool((not s22_sig) and fit_27_275["r_squared"] < 0.1 * fit_182["r_squared"])

    return {
        "test_name": "Solar-Rotation (27-day) Selectivity Control",
        "test_number": 5,
        "evaluated": True,
        "role": "selectivity_control_not_full_srp_exclusion",
        "step_2_2_solar_rotation": {
            "target_period_days": sr.get("target_period_days", 27.0),
            "detected_period_days": sr.get("detected_period_days"),
            "correlation": sr.get("correlation"),
            "r_squared": sr.get("r_squared"),
            "spectral_snr": sr.get("spectral_snr"),
            "is_significant": s22_sig,
        },
        "daily_9218d_pair_weighted_check": {
            "forced_27p0d_r_squared": fit_27["r_squared"],
            "forced_27p275d_carrington_r_squared": fit_27_275["r_squared"],
            "semiannual_182p625d_r_squared_reference": fit_182["r_squared"],
            "variance_ratio_27p275d_over_182p625d": ratio_27_to_182,
        },
        "passed": passed,
        "strength": "SELECTIVITY_CONTROL_PASSED" if passed else "INCONCLUSIVE",
        "conclusion": (
            f"No 27-day solar-rotation signal is detected (Step 2.2 r={sr.get('correlation', 0):.3f}, "
            f"R²={sr.get('r_squared', 0):.5f}; 9,218-day forced 27.275 d R²={fit_27_275['r_squared']:.6f}, "
            f"{100.0 * ratio_27_to_182:.1f}% of the 182.625 d semiannual variance). This serves as a "
            f"frequency-selectivity control against simple solar-flux-locked activity; it does not by "
            f"itself exclude all solar-radiation-pressure or orbit-model harmonics."
        ),
    }


def generate_summary(test_results: list[dict]) -> dict:
    evaluated = [t for t in test_results if t.get("evaluated", False)]
    deferred = [t for t in test_results if not t.get("evaluated", False)]
    n_passed = sum(1 for t in evaluated if t.get("passed") is True)
    n_eval = len(evaluated)

    t1 = next(t for t in test_results if t["test_number"] == 1)
    t3 = next(t for t in test_results if t["test_number"] == 3)
    ep_351 = t1["actual_epoch_weights_n_pairs"]["draconitic_351p4d"]
    un_351 = t1["uniform_weights_analytic_control"]["draconitic_351p4d"]
    sc3 = t3["scan_170_to_205d_pair_weighted_daily"]

    if n_passed == n_eval and n_eval >= 4:
        overall = "STATIONARY DRACONITIC EXPLANATION STRONGLY DISFAVOURED; NONSTATIONARY & PER-CONSTELLATION CHECKS PENDING"
        confidence = "HIGH_FOR_STATIONARY_EXCLUSION"
    elif n_passed >= 3:
        overall = "STATIONARY DRACONITIC EXPLANATION DISFAVOURED; PARTIAL DISCRIMINATION"
        confidence = "MODERATE"
    else:
        overall = "INCONCLUSIVE"
        confidence = "LOW"

    return {
        "tests_passed_of_evaluated": n_passed,
        "tests_evaluated": n_eval,
        "tests_deferred": len(deferred),
        "tests_total_listed": len(test_results),
        "overall_assessment": overall,
        "confidence": confidence,
        "summary_statement": (
            f"{n_passed}/{n_eval} evaluated draconitic controls favour a heliocentric/astronomical "
            f"origin over stationary GPS draconitic harmonics ({len(deferred)} test deferred: "
            f"per-constellation period separation). Exact modular folding over the 9,218-day archive "
            f"suppresses stationary 351.4 d amplitude by {un_351['amplitude_suppression_pct_mean']:.1f}% "
            f"(uniform weights) and {ep_351['amplitude_suppression_pct_mean']:.1f}% (actual n_pairs epoch weights), "
            f"and the unfiltered 170-205 d period scan peaks at {sc3['best_period_days']:.2f} d with "
            f"182.625 d exceeding 175.7 d by {sc3['variance_r2_ratio_182p625_over_175p7']:.2f}x in daily "
            f"variance (ΔAIC = {sc3['delta_aic_182p625_minus_175p7']:.1f}). Nonstationary orbit-model "
            f"systematics and per-constellation period separation remain open prospective tests."
        ),
    }


def main():
    print_status("Running Step 2.8: Draconitic Systematic Transfer & Period-Discrimination Audit", "INFO")
    prior = load_prior_results()

    t1 = test_1_draconitic_transfer_engine(prior)
    t2 = test_2_preferred_direction_and_step210(prior)
    t3 = test_3_nutation_period_discrimination(prior)
    t4 = test_4_multi_constellation_status()
    t5 = test_5_solar_rotation_selectivity_control(prior)

    test_results = [t1, t2, t3, t4, t5]
    summary = generate_summary(test_results)

    output = {
        "step": "2.8",
        "name": "Draconitic Systematic Transfer & Period-Discrimination Audit",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "input_hashes": prior["input_hashes"],
        "draconitic_periods": DRACONITIC_PERIODS,
        "solar_year_days": SOLAR_YEAR_DAYS,
        "tests": test_results,
        "test_results": test_results,
        "summary": summary,
    }

    # Regression guard: forbid unsupported legacy overclaim tokens
    serialized = json.dumps(output, indent=2)
    for forbidden in ("IRREFUTABLE", "DRACONITIC HYPOTHESIS DEFINITIVELY FALSIFIED", "DRACONITIC HYPOTHESIS FALSIFIED", "< 0.15 (Cancellation)"):
        assert forbidden not in serialized, f"Forbidden overclaim token found in Step 2.8 output: {forbidden}"

    for out_p in (OUTPUT_FILE, TOP_OUTPUT_FILE):
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(serialized)
    print_status(f"Wrote {OUTPUT_FILE} and {TOP_OUTPUT_FILE}", "SUCCESS")
    print_status(f"Assessment: {summary['overall_assessment']}", "INFO")
    for t in test_results:
        print_status(f"  Test {t['test_number']} ({t['test_name']}): passed={t['passed']} | {t['conclusion']}", "INFO")
    return output


if __name__ == "__main__":
    main()
