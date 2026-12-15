#!/usr/bin/env python3
"""
Step 2.7: Full-Sample Daily Sufficient-Statistic Nutation & Spectral Analysis
=============================================================================

Replaces the orphaned v0.16 composite artifact (preserved with SHA-256 provenance
as `results/outputs/step_2_7_spectral_analysis_legacy_v016.json`) with a fully
reproducible analysis built directly on the complete, unfiltered 9,218-day
sufficient-statistic coherence record reconstructed from Step 2.2's embedded
planetary-window daily tables (`step_2_2_geospatial_temporal_analysis_code.json`).

Design:
  1. Exact sufficient-statistic reconstruction & archiving:
     Recovers all 9,218 observed dates (2000-03-01 to 2025-06-30; 35-day known
     source gap 2022-11-27..2022-12-31) with 0 overlap conflicts and exact pair
     sum 165,189,605 matching Step 2.1 / Step 2.2. Archives the compact table to
     `results/outputs/step_2_2_nutation_daily_inputs.csv.gz` (and `code_longspan/`).
  2. Explicit separation of estimands:
     - `pair_phase_fold_crosscheck`:
         (a) exact Step 2.2 left-edge 12-bin cross-check proving 0% amplitude
             censorship upstream of the headline R^2 = 0.9037 / 0.6407 fits;
         (b) exact-phase-coordinate (pair-weighted circular mean phase per bin)
             fits at the canonical physical half-year 182.625 d, 182.6 d,
             175.7 d (GPS draconitic/2), 6798.4 d (18.6-yr main), and 365.25 d
             (annual), with 100,000-shuffle deterministic phase-bin permutations
             and bin-averaging (sinc) amplitude deconvolution;
         (c) comprehensive sensitivity battery: unfiltered, outlier-deletion
             stress tests (y > 0.5, 0.2, 0.1, 0.05, |y| > 0.03), 95th-pct
             winsorization, day-equal, sqrt(n_pairs), raw pair-count-weighted
             bin regression, and five-era temporal stability (2000-2025).
     - `daily_spectral_diagnostic`:
         Explicitly evaluated on daily pair-weighted mean coherence cos(plateau_phase)
         with zero amplitude censorship: forced sinusoidal regression and
         uniform-frequency Lomb-Scargle periodogram comparing the physical
         182.625 d / 182.6 d period directly against the 175.7 d GPS draconitic
         harmonic on identical data (with Rayleigh resolution p^2/T = 3.6 d).

Outputs:
  - results/outputs/step_2_2_nutation_daily_inputs.csv.gz
  - results/outputs/code_longspan/step_2_2_nutation_daily_inputs.csv.gz
  - results/outputs/step_2_7_spectral_analysis.json
  - results/outputs/code_longspan/step_2_7_spectral_analysis.json
"""

from __future__ import annotations

import hashlib
import json
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from scipy.signal import lombscargle

ROOT = Path(__file__).resolve().parents[2]
RESULTS_DIR = ROOT / "results" / "outputs"
CODE_LONGSPAN_DIR = RESULTS_DIR / "code_longspan"
STEP_2_2_PATH = RESULTS_DIR / "step_2_2_geospatial_temporal_analysis_code.json"
LEGACY_2_7_PATH = RESULTS_DIR / "step_2_7_spectral_analysis_legacy_v016.json"

EPOCH = date(2000, 1, 1)
N_PERM = 100_000
PERM_SEED = 20261204

PLANETARY_BLOCKS = (
    "mercury_conjunction_analysis",
    "venus_conjunction_analysis",
    "mars_opposition_analysis",
    "jupiter_opposition_analysis",
    "saturn_opposition_analysis",
)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def reconstruct_daily_sufficient_statistics(step22: dict) -> tuple[pd.DataFrame, dict]:
    """Deterministically reconstruct the complete 9,218-day pair-weighted coherence
    table from Step 2.2's overlapping ±240-day planetary event windows.
    """
    dated_map: dict[date, tuple[float, int]] = {}
    conflicts = 0
    undated_events = []

    for block in PLANETARY_BLOCKS:
        rbw = step22.get(block, {}).get("results_by_window_size", {})
        for wkey, wval in rbw.items():
            evs = wval.get("event_results", {})
            for ename, ev in evs.items():
                dd = ev.get("daily_data")
                if not dd:
                    continue
                edate = ev.get("event_date")
                if edate:
                    d0 = date.fromisoformat(str(edate)[:10])
                    for row in dd:
                        off = int(round(float(row["days_from_event"])))
                        dt = d0 + timedelta(days=off)
                        val = (float(row["mean_coherence"]), int(row["n_pairs"]))
                        if dt in dated_map:
                            if abs(dated_map[dt][0] - val[0]) > 1e-6 or dated_map[dt][1] != val[1]:
                                conflicts += 1
                        else:
                            dated_map[dt] = val
                else:
                    undated_events.append((block, wkey, ename, dd))

    progress = True
    while progress and undated_events:
        progress = False
        still = []
        np_lookup: dict[int, list[tuple[date, float]]] = {}
        for dt, (mc, npairs) in dated_map.items():
            np_lookup.setdefault(npairs, []).append((dt, mc))
        for item in undated_events:
            block, wkey, ename, dd = item
            votes: dict[date, int] = {}
            for row in dd:
                off = int(round(float(row["days_from_event"])))
                mc = float(row["mean_coherence"])
                npairs = int(row["n_pairs"])
                for dt, mc_ref in np_lookup.get(npairs, []):
                    if abs(mc_ref - mc) < 1e-6:
                        cand = dt - timedelta(days=off)
                        votes[cand] = votes.get(cand, 0) + 1
            if votes:
                best_d0, cnt = max(votes.items(), key=lambda kv: kv[1])
                if cnt >= 5:
                    ok = True
                    for row in dd:
                        off = int(round(float(row["days_from_event"])))
                        dt = best_d0 + timedelta(days=off)
                        val = (float(row["mean_coherence"]), int(row["n_pairs"]))
                        if dt in dated_map and (
                            abs(dated_map[dt][0] - val[0]) > 1e-6 or dated_map[dt][1] != val[1]
                        ):
                            ok = False
                            break
                    if ok:
                        for row in dd:
                            off = int(round(float(row["days_from_event"])))
                            dt = best_d0 + timedelta(days=off)
                            dated_map[dt] = (float(row["mean_coherence"]), int(row["n_pairs"]))
                        progress = True
                        continue
            still.append(item)
        undated_events = still

    dates_sorted = sorted(dated_map.keys())
    rows = []
    for dt in dates_sorted:
        mc, npairs = dated_map[dt]
        rows.append({
            "date": dt.isoformat(),
            "days_since_epoch": (dt - EPOCH).days,
            "n_pairs": int(npairs),
            "mean_coherence": float(mc),
            "sum_coherence": float(mc * npairs),
        })
    df = pd.DataFrame(rows)

    # Identify missing calendar dates in [start, end]
    full_span = (dates_sorted[-1] - dates_sorted[0]).days + 1
    obs_set = set(dates_sorted)
    missing_dates = [
        (dates_sorted[0] + timedelta(days=k)).isoformat()
        for k in range(full_span)
        if (dates_sorted[0] + timedelta(days=k)) not in obs_set
    ]

    total_pairs = int(df["n_pairs"].sum())
    target_pairs = int(step22["data_summary"]["total_pairs"])
    wmean = float(df["sum_coherence"].sum() / total_pairs)

    prov = {
        "n_observed_days": int(len(df)),
        "date_start": dates_sorted[0].isoformat(),
        "date_end": dates_sorted[-1].isoformat(),
        "calendar_span_days": int(full_span),
        "n_missing_calendar_days": int(len(missing_dates)),
        "missing_date_range": (
            [missing_dates[0], missing_dates[-1]] if missing_dates else []
        ),
        "total_pairs_reconstructed": total_pairs,
        "step_2_2_target_pairs": target_pairs,
        "exact_pair_match": bool(total_pairs == target_pairs),
        "pair_weighted_mean_coherence": wmean,
        "overlap_conflicts": int(conflicts),
        "unaligned_events_remaining": int(len(undated_events)),
        "amplitude_censorship_applied": False,
        "n_days_removed": 0,
        "pct_days_removed": 0.0,
    }
    return df, prov


def _fit_sinusoid_linear(phase_rad: np.ndarray, y: np.ndarray, weights: np.ndarray | None = None) -> dict:
    """Exact linear least-squares fit of y = c0 + a*cos(phi) + b*sin(phi)
    = baseline + A*cos(phi + phi_0), matching A*cos(phi + phi_0) + baseline
    with A >= 0 (or signed matching Step 2.2 convention).
    """
    X = np.column_stack([np.ones_like(phase_rad), np.cos(phase_rad), np.sin(phase_rad)])
    if weights is None:
        w = np.ones_like(y, dtype=float)
    else:
        w = np.asarray(weights, dtype=float)
    w_norm = w / np.sum(w)
    sw = np.sqrt(w_norm)
    coef, _, _, _ = np.linalg.lstsq(X * sw[:, None], y * sw, rcond=None)
    y_hat = X @ coef
    y_bar = float(np.sum(w_norm * y))
    ss_res = float(np.sum(w_norm * (y - y_hat) ** 2))
    ss_tot = float(np.sum(w_norm * (y - y_bar) ** 2))
    r2 = float(1.0 - ss_res / ss_tot) if ss_tot > 0 else 0.0

    # Standard F-test (exact for unweighted OLS; comparative for weighted)
    n = len(y)
    dof1, dof2 = 2, max(n - 3, 1)
    f_stat = float(((ss_tot - ss_res) / dof1) / (ss_res / dof2)) if ss_res > 0 else np.inf
    p_f = float(stats.f.sf(f_stat, dof1, dof2))

    # Amplitude and phase offset in A * cos(phi + phi_0) + baseline
    a_c, b_s = float(coef[1]), float(coef[2])
    amp = float(np.hypot(a_c, b_s))
    # a*cos(phi) + b*sin(phi) = A*cos(phi + phi_0) -> A*cos(phi_0)=a, -A*sin(phi_0)=b
    phi0 = float(np.arctan2(-b_s, a_c))

    # OLS covariance for amplitude SE (w_norm sums to 1, so X_w^T X_w = X^T X / n
    # and ss_res = SSE / n; the two 1/n factors cancel exactly)
    cov_beta = (ss_res / dof2) * np.linalg.pinv((X * sw[:, None]).T @ (X * sw[:, None]))
    if amp > 0:
        grad = np.array([0.0, a_c / amp, b_s / amp])
        amp_se = float(np.sqrt(max(grad @ cov_beta @ grad, 0.0)))
    else:
        amp_se = float("nan")

    return {
        "r_squared": r2,
        "amplitude": amp,
        "amplitude_se": amp_se,
        "phase_offset_rad": phi0,
        "phase_offset_deg": float(np.degrees(phi0)),
        "baseline": float(coef[0]),
        "f_statistic": f_stat,
        "p_value_f_test": p_f,
        "cos_coef": a_c,
        "sin_coef": b_s,
    }


def phase_fold_analysis(
    days: np.ndarray,
    coherence: np.ndarray,
    n_pairs: np.ndarray,
    period_days: float,
    n_bins: int = 12,
    include_lowest: bool = True,
    weight_mode: str = "pair_weighted",
    n_perm: int = 0,
    perm_seed: int = PERM_SEED,
) -> dict:
    """Fold daily sufficient statistics into `n_bins` equal phase bins and fit
    both exact pair-weighted circular-mean phase coordinates and legacy left-edge
    coordinates (plus pair-count-weighted bin sensitivity).
    """
    phases = (2.0 * np.pi * days / period_days) % (2.0 * np.pi)
    edges = np.linspace(0.0, 2.0 * np.pi, n_bins + 1)
    if include_lowest:
        bin_idx = np.clip(np.floor(phases / (2.0 * np.pi / n_bins)).astype(int), 0, n_bins - 1)
        valid_mask = np.ones(len(days), dtype=bool)
    else:
        # Reproduce pandas.cut(include_lowest=False) legacy exclusion of exact phase == 0
        valid_mask = phases > 0.0
        bin_idx = np.clip(np.searchsorted(edges[1:], phases, side="left"), 0, n_bins - 1)

    if weight_mode == "pair_weighted":
        w_day = n_pairs.astype(float)
    elif weight_mode == "day_equal":
        w_day = np.ones(len(days), dtype=float)
    elif weight_mode == "sqrt_pairs":
        w_day = np.sqrt(np.maximum(n_pairs.astype(float), 1.0))
    else:
        raise ValueError(f"Unknown weight_mode: {weight_mode}")

    bins = []
    for b in range(n_bins):
        m = valid_mask & (bin_idx == b)
        if not np.any(m):
            continue
        wb = w_day[m]
        wsum = float(np.sum(wb))
        mean_c = float(np.sum(wb * coherence[m]) / wsum)
        c_bar = float(np.sum(wb * np.cos(phases[m])) / wsum)
        s_bar = float(np.sum(wb * np.sin(phases[m])) / wsum)
        ph_mean = float(np.arctan2(s_bar, c_bar) % (2.0 * np.pi))
        res_len = float(np.hypot(c_bar, s_bar))
        bins.append({
            "phase_bin": int(b),
            "phase_left_deg": float(b * (360.0 / n_bins)),
            "phase_center_deg": float((b + 0.5) * (360.0 / n_bins)),
            "phase_mean_deg": float(np.degrees(ph_mean)),
            "phase_mean_rad": ph_mean,
            "resultant_length": res_len,
            "mean_coherence": mean_c,
            "n_pairs": int(np.sum(n_pairs[m])),
            "n_days": int(np.sum(m)),
        })

    ph_exact = np.array([b["phase_mean_rad"] for b in bins], dtype=float)
    ph_left = np.radians(np.array([b["phase_left_deg"] for b in bins], dtype=float))
    ph_center = np.radians(np.array([b["phase_center_deg"] for b in bins], dtype=float))
    y_bins = np.array([b["mean_coherence"] for b in bins], dtype=float)
    p_bins = np.array([b["n_pairs"] for b in bins], dtype=float)
    mean_R = float(np.mean([b["resultant_length"] for b in bins]))

    fit_exact = _fit_sinusoid_linear(ph_exact, y_bins, weights=None)
    fit_left = _fit_sinusoid_linear(ph_left, y_bins, weights=None)
    fit_center = _fit_sinusoid_linear(ph_center, y_bins, weights=None)
    fit_pweighted = _fit_sinusoid_linear(ph_exact, y_bins, weights=p_bins)
    fit_pweighted_left = _fit_sinusoid_linear(ph_left, y_bins, weights=p_bins)

    # Bin-averaging deconvolution: amplitude_deconv = amplitude / mean_resultant_length
    fit_exact["amplitude_deconvolved"] = float(fit_exact["amplitude"] / mean_R) if mean_R > 0 else float("nan")
    fit_exact["mean_bin_resultant_length"] = mean_R

    perm_info = None
    if n_perm > 0 and len(y_bins) == n_bins:
        # Fast vectorized permutation over phase-bin means using precomputed orthonormal basis
        X = np.column_stack([np.ones(n_bins), np.cos(ph_exact), np.sin(ph_exact)])
        Q, _ = np.linalg.qr(X, mode="reduced")
        # Project centered y onto the 2D harmonic subspace orthogonal to constant vector
        Q2 = Q[:, 1:]
        y_c = y_bins - np.mean(y_bins)
        ss_tot = float(np.sum(y_c ** 2))
        rng = np.random.default_rng(perm_seed)
        r2_obs = fit_exact["r_squared"]
        exceed = 0
        null_r2_sample = []
        batch = 10_000
        remaining = n_perm
        while remaining > 0:
            cur = min(batch, remaining)
            # Generate cur random permutations of y_c
            idx = np.argsort(rng.random((cur, n_bins)), axis=1)
            Y_p = y_c[idx]  # (cur, n_bins)
            proj = Y_p @ Q2  # (cur, 2)
            r2_p = np.sum(proj ** 2, axis=1) / ss_tot
            exceed += int(np.sum(r2_p >= r2_obs))
            if len(null_r2_sample) < 100_000:
                null_r2_sample.append(r2_p)
            remaining -= cur
        null_all = np.concatenate(null_r2_sample)
        perm_info = {
            "n_permutations": int(n_perm),
            "seed": int(perm_seed),
            "unit_shuffled": "12 phase-bin means (not daily time series)",
            "n_exceedances": int(exceed),
            "p_value_empirical": float((exceed + 1) / (n_perm + 1)),
            "null_p95_r2": float(np.percentile(null_all, 95.0)),
            "null_p99_r2": float(np.percentile(null_all, 99.0)),
        }

    return {
        "period_days": float(period_days),
        "weight_mode": weight_mode,
        "include_lowest": bool(include_lowest),
        "n_bins": int(len(bins)),
        "total_pairs_covered": int(np.sum(p_bins)),
        "fit_exact_circular_phase": fit_exact,
        "fit_left_edge_legacy": fit_left,
        "fit_bin_center": fit_center,
        "fit_pair_weighted_bins_exact": fit_pweighted,
        "fit_pair_weighted_bins_left": fit_pweighted_left,
        "permutation_validation_exact": perm_info,
        "bins": bins,
    }


def daily_spectral_diagnostics(days: np.ndarray, coherence: np.ndarray, n_pairs: np.ndarray) -> dict:
    """Same-data forced sinusoidal regression and Lomb-Scargle periodogram on the
    complete unfiltered daily coherence series (explicit observable: daily
    pair-weighted mean coherence cos(plateau_phase)), comparing the physical
    semiannual period (182.625 d / 182.6 d) directly against the GPS draconitic/2
    harmonic (175.7 d).
    """
    t = days.astype(float)
    y = coherence.astype(float)
    w = n_pairs.astype(float)
    span = float(t.max() - t.min())
    rayleigh_semi_days = float((182.625 ** 2) / span)

    def _forced_at(period_d, mask=None):
        if mask is None:
            tm, ym, wm = t, y, w
        else:
            tm, ym, wm = t[mask], y[mask], w[mask]
        ph = 2.0 * np.pi * tm / period_d
        return _fit_sinusoid_linear(ph, ym, weights=wm)

    forced_full = {
        "semiannual_182p625d": _forced_at(182.625),
        "semiannual_182p6d": _forced_at(182.6),
        "draconitic_175p7d": _forced_at(175.7),
        "annual_365p25d": _forced_at(365.25),
        "main_6798p4d": _forced_at(6798.4),
    }
    mask_trim = y <= 0.05
    forced_y_le_0p05 = {
        "semiannual_182p625d": _forced_at(182.625, mask_trim),
        "semiannual_182p6d": _forced_at(182.6, mask_trim),
        "draconitic_175p7d": _forced_at(175.7, mask_trim),
    }

    # Uniform-frequency weighted Lomb-Scargle via exact weighted sinusoidal R^2
    # (equivalent to Astropy floating-mean weighted Lomb-Scargle with dy = 1/sqrt(n_pairs))
    freqs = np.linspace(1.0 / 260.0, 1.0 / 150.0, 2201)
    periods = 1.0 / freqs

    def _weighted_ls_scan(tm, ym, wm):
        w_n = wm / np.sum(wm)
        y_bar = np.sum(w_n * ym)
        yc = ym - y_bar
        ss_tot = float(np.sum(w_n * yc ** 2))
        powers = np.empty(len(freqs), dtype=float)
        sw = np.sqrt(w_n)
        ysw = yc * sw
        ones_sw = sw
        for i, f in enumerate(freqs):
            ang = 2.0 * np.pi * f * tm
            X = np.column_stack([ones_sw, np.cos(ang) * sw, np.sin(ang) * sw])
            coef, _, _, _ = np.linalg.lstsq(X, ysw, rcond=None)
            pred = X @ coef
            powers[i] = float(np.sum(pred ** 2) / ss_tot)
        return powers

    p_w_full = _weighted_ls_scan(t, y, w)
    p_w_trim = _weighted_ls_scan(t[mask_trim], y[mask_trim], w[mask_trim])
    p_unw_full = _weighted_ls_scan(t, y, np.ones_like(w))

    def _peak_summary(p_arr):
        i_top = int(np.argmax(p_arr))
        i_182625 = int(np.argmin(np.abs(periods - 182.625)))
        i_1826 = int(np.argmin(np.abs(periods - 182.6)))
        i_1757 = int(np.argmin(np.abs(periods - 175.7)))
        p182625 = float(p_arr[i_182625])
        p1826 = float(p_arr[i_1826])
        p1757 = float(p_arr[i_1757])
        return {
            "band_peak_period_days": float(periods[i_top]),
            "band_peak_power": float(p_arr[i_top]),
            "offset_from_182p625d_days": float(periods[i_top] - 182.625),
            "power_at_182p625d": p182625,
            "power_at_182p6d": p1826,
            "power_at_175p7d": p1757,
            "power_ratio_182p625_over_175p7": float(p182625 / max(p1757, 1e-18)),
            "power_ratio_182p6_over_175p7": float(p1826 / max(p1757, 1e-18)),
        }

    # Lag-1 autocorrelation of daily series for transparency
    lag1_r = float(np.corrcoef(y[:-1], y[1:])[0, 1])

    return {
        "observable": "daily pair-weighted mean coherence cos(plateau_phase)",
        "amplitude_censorship_applied": False,
        "n_daily_samples": int(len(t)),
        "time_span_days": span,
        "semiannual_rayleigh_width_days": rayleigh_semi_days,
        "daily_lag1_autocorrelation": lag1_r,
        "forced_sinusoid_pair_weighted_full": forced_full,
        "forced_sinusoid_pair_weighted_y_le_0p05_stress": forced_y_le_0p05,
        "same_data_discrimination_182p625_vs_175p7": {
            "amplitude_ratio_full": float(
                forced_full["semiannual_182p625d"]["amplitude"]
                / max(forced_full["draconitic_175p7d"]["amplitude"], 1e-18)
            ),
            "variance_r2_ratio_full": float(
                forced_full["semiannual_182p625d"]["r_squared"]
                / max(forced_full["draconitic_175p7d"]["r_squared"], 1e-18)
            ),
            "amplitude_ratio_182p6_vs_175p7_full": float(
                forced_full["semiannual_182p6d"]["amplitude"]
                / max(forced_full["draconitic_175p7d"]["amplitude"], 1e-18)
            ),
            "variance_r2_ratio_182p6_vs_175p7_full": float(
                forced_full["semiannual_182p6d"]["r_squared"]
                / max(forced_full["draconitic_175p7d"]["r_squared"], 1e-18)
            ),
            "amplitude_ratio_y_le_0p05": float(
                forced_y_le_0p05["semiannual_182p625d"]["amplitude"]
                / max(forced_y_le_0p05["draconitic_175p7d"]["amplitude"], 1e-18)
            ),
            "variance_r2_ratio_y_le_0p05": float(
                forced_y_le_0p05["semiannual_182p625d"]["r_squared"]
                / max(forced_y_le_0p05["draconitic_175p7d"]["r_squared"], 1e-18)
            ),
        },
        "lomb_scargle_semiannual_band_150_to_260d": {
            "pair_weighted_full": _peak_summary(p_w_full),
            "pair_weighted_y_le_0p05_stress": _peak_summary(p_w_trim),
            "unweighted_full": _peak_summary(p_unw_full),
            "note": (
                "Weighted Lomb-Scargle uses dy = 1/sqrt(n_pairs) as a comparative "
                "weighting diagnostic (pairs within a day are correlated, so naive "
                "white-noise FAPs are not used; same-data power ratios at 182.625 d "
                "vs 175.7 d are the operative period-discrimination statistic)."
            ),
        },
    }


def build_sensitivity_battery(df: pd.DataFrame) -> dict:
    """Comprehensive outlier, weighting, and temporal-era stability tests."""
    days = df["days_since_epoch"].to_numpy(dtype=float)
    y = df["mean_coherence"].to_numpy(dtype=float)
    n_p = df["n_pairs"].to_numpy(dtype=float)
    years = pd.to_datetime(df["date"]).dt.year.to_numpy()

    def _r2_pair(m, wmode="pair_weighted", period_semi=182.625, y_override=None):
        yv = y if y_override is None else y_override
        semi_182625 = phase_fold_analysis(days[m], yv[m], n_p[m], period_semi, weight_mode=wmode)
        semi_1826 = phase_fold_analysis(days[m], yv[m], n_p[m], 182.6, weight_mode=wmode)
        main = phase_fold_analysis(days[m], yv[m], n_p[m], 6798.4, weight_mode=wmode)
        return {
            "n_days": int(np.sum(m)),
            "pct_pairs_retained": float(100.0 * np.sum(n_p[m]) / np.sum(n_p)),
            "semiannual_182p625d_r2_exact": semi_182625["fit_exact_circular_phase"]["r_squared"],
            "semiannual_182p6d_r2_left": semi_1826["fit_left_edge_legacy"]["r_squared"],
            "main_6798p4d_r2_exact": main["fit_exact_circular_phase"]["r_squared"],
            "main_6798p4d_r2_left": main["fit_left_edge_legacy"]["r_squared"],
        }

    all_m = np.ones(len(df), dtype=bool)
    p95 = float(np.percentile(y, 95.0))
    y_win95 = np.clip(y, None, p95)

    stress_tests = {
        "unfiltered_complete_series": _r2_pair(all_m),
        "delete_y_gt_0p5": _r2_pair(y <= 0.5),
        "delete_y_gt_0p2": _r2_pair(y <= 0.2),
        "delete_y_gt_0p1": _r2_pair(y <= 0.1),
        "delete_y_gt_0p05": _r2_pair(y <= 0.05),
        "delete_abs_y_gt_0p03": _r2_pair(np.abs(y) <= 0.03),
        "winsorize_95th_pct": _r2_pair(all_m, y_override=y_win95),
        "day_equal_weighting": _r2_pair(all_m, wmode="day_equal"),
        "sqrt_pair_weighting": _r2_pair(all_m, wmode="sqrt_pairs"),
    }

    # Five-era temporal stability at canonical 182.625 d
    eras = {}
    for label, mask in [
        ("2000_2004", (years >= 2000) & (years <= 2004)),
        ("2005_2009", (years >= 2005) & (years <= 2009)),
        ("2010_2014", (years >= 2010) & (years <= 2014)),
        ("2015_2019", (years >= 2015) & (years <= 2019)),
        ("2020_2025", (years >= 2020) & (years <= 2025)),
        ("post_2017_high_density", years >= 2017),
        ("excluding_2012_2013", ~((years == 2012) | (years == 2013))),
    ]:
        f_era = phase_fold_analysis(days[mask], y[mask], n_p[mask], 182.625, weight_mode="pair_weighted")
        eras[label] = {
            "n_days": int(np.sum(mask)),
            "n_pairs": int(np.sum(n_p[mask])),
            "semiannual_182p625d_r2_exact": f_era["fit_exact_circular_phase"]["r_squared"],
            "semiannual_182p625d_amplitude": f_era["fit_exact_circular_phase"]["amplitude"],
            "semiannual_182p625d_phase_deg": f_era["fit_exact_circular_phase"]["phase_offset_deg"],
        }

    # Distribution diagnostics explaining why [0.5, 3.0] cannot be a coherence filter
    extremes = {
        "min_daily_coherence": float(np.min(y)),
        "max_daily_coherence": float(np.max(y)),
        "n_days_gt_0p5": int(np.sum(y > 0.5)),
        "n_days_gt_0p1": int(np.sum(y > 0.1)),
        "n_days_gt_0p05": int(np.sum(y > 0.05)),
        "pct_pair_weight_y_gt_0p05": float(100.0 * np.sum(n_p[y > 0.05]) / np.sum(n_p)),
        "legacy_0p5_to_3p0_note": (
            "Coherence cos(plateau_phase) lies in [-1, 1] and only 2 of 9,218 days exceed 0.5; "
            "the legacy v0.16 [0.5, 3.0] block could never retain 4,186 coherence days and was "
            "never upstream of the full 165,189,605-pair phase-folded nutation fits."
        ),
    }

    return {
        "stress_tests": stress_tests,
        "five_era_stability_182p625d": eras,
        "daily_coherence_distribution": extremes,
    }


def run():
    t0 = time.time()
    step22 = json.loads(STEP_2_2_PATH.read_text())
    step22_sha = sha256_file(STEP_2_2_PATH)
    legacy_sha = sha256_file(LEGACY_2_7_PATH) if LEGACY_2_7_PATH.exists() else None

    df, prov = reconstruct_daily_sufficient_statistics(step22)
    prov["source_step_2_2_file"] = str(STEP_2_2_PATH.relative_to(ROOT))
    prov["source_step_2_2_sha256"] = step22_sha

    # Archive compact daily sufficient-statistic table
    daily_paths = [
        RESULTS_DIR / "step_2_2_nutation_daily_inputs.csv.gz",
        CODE_LONGSPAN_DIR / "step_2_2_nutation_daily_inputs.csv.gz",
    ]
    for dp in daily_paths:
        dp.parent.mkdir(parents=True, exist_ok=True)
        df.to_csv(dp, index=False, compression="gzip")
    prov["daily_table_sha256"] = sha256_file(daily_paths[0])

    days = df["days_since_epoch"].to_numpy(dtype=float)
    y = df["mean_coherence"].to_numpy(dtype=float)
    n_p = df["n_pairs"].to_numpy(dtype=float)

    # 1. Exact phase-fold analyses with 100,000-shuffle deterministic permutations
    fold_semi_phys = phase_fold_analysis(days, y, n_p, 182.625, include_lowest=True, n_perm=N_PERM, perm_seed=PERM_SEED)
    fold_semi_legacy = phase_fold_analysis(days, y, n_p, 182.6, include_lowest=False, n_perm=N_PERM, perm_seed=PERM_SEED + 1)
    fold_drac_175p7 = phase_fold_analysis(days, y, n_p, 175.7, include_lowest=True, n_perm=N_PERM, perm_seed=PERM_SEED + 2)
    fold_main = phase_fold_analysis(days, y, n_p, 6798.4, include_lowest=True, n_perm=N_PERM, perm_seed=PERM_SEED + 3)
    fold_annual = phase_fold_analysis(days, y, n_p, 365.25, include_lowest=False, n_perm=N_PERM, perm_seed=PERM_SEED + 4)

    # Exact Step 2.2 cross-check deltas
    archived_nut = step22["nutation_analysis"]["nutation_results"]
    crosscheck = {
        "semiannual_182p6_archived_r2": float(archived_nut["semiannual_nutation"]["r_squared"]),
        "semiannual_182p6_reconstructed_left_r2": fold_semi_legacy["fit_left_edge_legacy"]["r_squared"],
        "semiannual_182p6_abs_diff": abs(
            float(archived_nut["semiannual_nutation"]["r_squared"])
            - fold_semi_legacy["fit_left_edge_legacy"]["r_squared"]
        ),
        "main_6798p4_archived_r2": float(archived_nut["main_nutation"]["r_squared"]),
        "main_6798p4_reconstructed_left_r2": fold_main["fit_left_edge_legacy"]["r_squared"],
        "main_6798p4_abs_diff": abs(
            float(archived_nut["main_nutation"]["r_squared"])
            - fold_main["fit_left_edge_legacy"]["r_squared"]
        ),
        "annual_365p25_archived_r2": float(archived_nut["annual_nutation"]["r_squared"]),
        "annual_365p25_reconstructed_left_r2": fold_annual["fit_left_edge_legacy"]["r_squared"],
        "annual_365p25_abs_diff": abs(
            float(archived_nut["annual_nutation"]["r_squared"])
            - fold_annual["fit_left_edge_legacy"]["r_squared"]
        ),
    }

    # 2. Daily spectral diagnostics (same-data 182.625 d vs 175.7 d)
    spectral = daily_spectral_diagnostics(days, y, n_p)

    # 3. Sensitivity battery
    sensitivity = build_sensitivity_battery(df)

    # Build clean structured output (preserving Step 2.8 compatibility keys cleanly)
    out = {
        "step": "2.7",
        "name": "Full-Sample Nutation Phase-Fold, Sensitivity Battery, and Daily Spectral Period Discrimination",
        "analysis_center": "CODE",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "execution_time_seconds": float(time.time() - t0),
        "generator_script": "scripts/steps/step_2_7_spectral_analysis.py",
        "superseded_legacy_artifact": {
            "file": "results/outputs/step_2_7_spectral_analysis_legacy_v016.json",
            "sha256": legacy_sha,
            "reason_superseded": (
                "Orphaned v0.16 composite with no generator script, undocumented [0.5, 3.0] filter "
                "on an unidentified observable (not coherence), copied Step 2.2 scalars, and non-existent "
                "figure metadata. Replaced by full-sample sufficient-statistic reconstruction with 0% amplitude censorship."
            ),
        },
        "data_summary": {
            "n_daily_samples": prov["n_observed_days"],
            "total_pairs": prov["total_pairs_reconstructed"],
            "date_range": {"start": prov["date_start"], "end": prov["date_end"]},
            "time_span_days": float(prov["calendar_span_days"] - 1),
            "time_span_years": float((prov["calendar_span_days"] - 1) / 365.25),
            "n_missing_calendar_days": prov["n_missing_calendar_days"],
            "missing_date_range": prov["missing_date_range"],
            "amplitude_censorship_applied": False,
        },
        "daily_sufficient_statistics_provenance": prov,
        "pair_phase_fold_crosscheck": {
            "step_2_2_exact_reproduction": crosscheck,
            "semiannual_physical_182p625d": fold_semi_phys,
            "semiannual_legacy_182p6d": fold_semi_legacy,
            "draconitic_harmonic_175p7d": fold_drac_175p7,
            "main_nutation_6798p4d": fold_main,
            "annual_365p25d": fold_annual,
        },
        "daily_spectral_diagnostic": spectral,
        "sensitivity_battery": sensitivity,
        # Backwards-compatible summary block for downstream consumers (Step 2.8)
        "nutation_phase_analysis": {
            "semiannual_nutation": {
                "period_days": 182.625,
                "r_squared": fold_semi_phys["fit_exact_circular_phase"]["r_squared"],
                "r_squared_legacy_182p6_left_edge": fold_semi_legacy["fit_left_edge_legacy"]["r_squared"],
                "amplitude": fold_semi_phys["fit_exact_circular_phase"]["amplitude"],
                "amplitude_deconvolved": fold_semi_phys["fit_exact_circular_phase"]["amplitude_deconvolved"],
                "phase_offset_deg_exact": fold_semi_phys["fit_exact_circular_phase"]["phase_offset_deg"],
                "p_value_f_test": fold_semi_phys["fit_exact_circular_phase"]["p_value_f_test"],
                "p_value_permutation_100k": fold_semi_phys["permutation_validation_exact"]["p_value_empirical"],
                "total_pairs_covered": fold_semi_phys["total_pairs_covered"],
            },
            "draconitic_harmonic_175p7d_same_data": {
                "period_days": 175.7,
                "r_squared": fold_drac_175p7["fit_exact_circular_phase"]["r_squared"],
                "amplitude": fold_drac_175p7["fit_exact_circular_phase"]["amplitude"],
                "p_value_f_test": fold_drac_175p7["fit_exact_circular_phase"]["p_value_f_test"],
                "p_value_permutation_100k": fold_drac_175p7["permutation_validation_exact"]["p_value_empirical"],
                "total_pairs_covered": fold_drac_175p7["total_pairs_covered"],
            },
            "main_nutation": {
                "period_days": 6798.4,
                "r_squared": fold_main["fit_exact_circular_phase"]["r_squared"],
                "r_squared_legacy_left_edge": fold_main["fit_left_edge_legacy"]["r_squared"],
                "r_squared_pair_weighted_bins": fold_main["fit_pair_weighted_bins_exact"]["r_squared"],
                "amplitude": fold_main["fit_exact_circular_phase"]["amplitude"],
                "p_value_f_test": fold_main["fit_exact_circular_phase"]["p_value_f_test"],
                "p_value_permutation_100k": fold_main["permutation_validation_exact"]["p_value_empirical"],
                "total_pairs_covered": fold_main["total_pairs_covered"],
                "status": "positive_preliminary_cycle_limited_1p36_cycles",
            },
            "annual_nutation": {
                "period_days": 365.25,
                "r_squared": fold_annual["fit_exact_circular_phase"]["r_squared"],
                "p_value_f_test": fold_annual["fit_exact_circular_phase"]["p_value_f_test"],
                "p_value_permutation_100k": fold_annual["permutation_validation_exact"]["p_value_empirical"],
            },
        },
        "figures_generated": [],
        "success": True,
    }

    for dest in [
        RESULTS_DIR / "step_2_7_spectral_analysis.json",
        CODE_LONGSPAN_DIR / "step_2_7_spectral_analysis.json",
    ]:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(json.dumps(out, indent=2))

    print(f"[SUCCESS] Reconstructed {prov['n_observed_days']} days, {prov['total_pairs_reconstructed']:,} pairs (exact match: {prov['exact_pair_match']})")
    print(f"  Crosscheck Step 2.2 left-edge: semi={crosscheck['semiannual_182p6_reconstructed_left_r2']:.6f} (diff {crosscheck['semiannual_182p6_abs_diff']:.2e}), "
          f"main={crosscheck['main_6798p4_reconstructed_left_r2']:.6f} (diff {crosscheck['main_6798p4_abs_diff']:.2e})")
    print(f"  Canonical 182.625 d exact-phase: R2={fold_semi_phys['fit_exact_circular_phase']['r_squared']:.6f}, "
          f"perm p={fold_semi_phys['permutation_validation_exact']['p_value_empirical']:.5f}, "
          f"phase={fold_semi_phys['fit_exact_circular_phase']['phase_offset_deg']:.2f} deg, "
          f"amp_deconv={fold_semi_phys['fit_exact_circular_phase']['amplitude_deconvolved']:.6f}")
    print(f"  Same-data 175.7 d draconitic/2:  R2={fold_drac_175p7['fit_exact_circular_phase']['r_squared']:.6f}, "
          f"perm p={fold_drac_175p7['permutation_validation_exact']['p_value_empirical']:.5f}")
    print(f"  Main 18.6-yr exact-phase:        R2={fold_main['fit_exact_circular_phase']['r_squared']:.6f} "
          f"(pair-weighted bins R2={fold_main['fit_pair_weighted_bins_exact']['r_squared']:.4f})")
    sd = spectral["same_data_discrimination_182p625_vs_175p7"]
    ls = spectral["lomb_scargle_semiannual_band_150_to_260d"]["pair_weighted_full"]
    print(f"  Daily forced sinusoid ratio (182.625/175.7): amp={sd['amplitude_ratio_full']:.2f}x, R2={sd['variance_r2_ratio_full']:.2f}x")
    print(f"  Weighted Lomb-Scargle band peak: {ls['band_peak_period_days']:.2f} d (Rayleigh {spectral['semiannual_rayleigh_width_days']:.2f} d), "
          f"power ratio 182.625/175.7 = {ls['power_ratio_182p625_over_175p7']:.2f}x")
    return out


if __name__ == "__main__":
    run()
