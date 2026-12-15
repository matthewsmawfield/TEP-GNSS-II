#!/usr/bin/env python3
"""Shared autocorrelation-preserving surrogate and effective-DOF utilities for TEP-GNSS-II.

Implements:
1. Real-FFT circular phase randomization (preserving exact power spectrum and
   circular autocorrelation of the seasonal series, with exact conjugate symmetry
   and real Nyquist bin for even N).
2. Exact exhaustive circular-shift enumeration for N-bin periodic seasonal curves.
3. Iterative Amplitude Adjusted Fourier Transform (IAAFT) sensitivity surrogates
   (preserving exact marginal distribution and approximate power spectrum).
4. Unfloored Bartlett autocorrelation-corrected correlation diagnostic (no hidden
   n_eff floor, no hidden +/-0.95 lag clipping; suppresses parametric t-test p
   cleanly when n_eff <= 2).
"""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple

import numpy as np
from scipy import stats
from scipy.stats import norm

ALGORITHM_VERSION = "surrogates_v2_fft_circular_iaaft"


def sort_temporal_tracking_records(records: List[Dict]) -> List[Dict]:
    """Explicitly sort seasonal tracking records by day_of_year before array extraction."""
    return sorted(records, key=lambda r: float(r.get("day_of_year", 0.0)))


def _circular_acf(arr: np.ndarray) -> np.ndarray:
    a = np.asarray(arr, dtype=np.float64)
    a = a - np.mean(a)
    denom = float(np.dot(a, a))
    if denom <= 0.0:
        return np.zeros_like(a)
    f = np.fft.rfft(a)
    ac = np.fft.irfft(f * np.conj(f), n=len(a)) / denom
    return ac


def _sample_lag1_biased_acf(arr: np.ndarray) -> float:
    """Biased lag-1 ACF (statsmodels default: cov_1 / sum_of_squares)."""
    a = np.asarray(arr, dtype=np.float64)
    a = a - np.mean(a)
    denom = float(np.dot(a, a))
    if denom <= 0.0 or len(a) < 2:
        return 0.0
    return float(np.dot(a[:-1], a[1:]) / denom)


def _sample_lag1_pearson(arr: np.ndarray) -> float:
    """Standard Pearson lag-1 autocorrelation corr(x[:-1], x[1:])."""
    a = np.asarray(arr, dtype=np.float64)
    if len(a) < 3 or np.std(a[:-1]) <= 0.0 or np.std(a[1:]) <= 0.0:
        return 0.0
    return float(np.corrcoef(a[:-1], a[1:])[0, 1])


def autocorr_robust_correlation_unfloored(x, y, max_lags: Optional[int] = None) -> Dict:
    """Bartlett autocorrelation-adjusted correlation with NO hidden n_eff floor or clipping.

    Computes the unclipped Pearson lag-1 autocorrelations r1_x, r1_y (primary),
    plus circular lag-1 and biased-ACF lag-1 diagnostics, and the exact Bartlett
    effective sample size:

        n_eff_unfloored = n * (1 - r1_x * r1_y) / (1 + r1_x * r1_y)

    If n_eff_unfloored <= 2.0 (so df = n_eff - 2 <= 0), the parametric Student-t
    p-value is mathematically undefined and returned as None rather than
    silently substituting an artificial floor.
    """
    x_arr = np.asarray(x, dtype=np.float64)
    y_arr = np.asarray(y, dtype=np.float64)
    n = int(len(x_arr))
    r_raw, p_raw = stats.pearsonr(x_arr, y_arr)

    r1_x = _sample_lag1_pearson(x_arr)
    r1_y = _sample_lag1_pearson(y_arr)
    r1_x_biased = _sample_lag1_biased_acf(x_arr)
    r1_y_biased = _sample_lag1_biased_acf(y_arr)
    r1_x_circ = float(_circular_acf(x_arr)[1]) if n >= 2 else 0.0
    r1_y_circ = float(_circular_acf(y_arr)[1]) if n >= 2 else 0.0

    def _bartlett_neff(rx, ry):
        p_xy = rx * ry
        return float(n * (1.0 - p_xy) / (1.0 + p_xy)) if (1.0 + p_xy) > 1e-12 else 0.0

    n_eff_unfloored = _bartlett_neff(r1_x, r1_y)
    n_eff_biased = _bartlett_neff(r1_x_biased, r1_y_biased)
    n_eff_circular = _bartlett_neff(r1_x_circ, r1_y_circ)

    df_unfloored = n_eff_unfloored - 2.0
    df_valid = bool(df_unfloored > 0.0 and np.isfinite(r_raw) and abs(r_raw) < 1.0)
    if df_valid:
        se_corr = float(np.sqrt((1.0 - r_raw ** 2) / df_unfloored))
        t_stat = float(r_raw / se_corr)
        p_corr = float(2.0 * stats.t.sf(abs(t_stat), df_unfloored))
        invalid_reason = None
    else:
        t_stat = None
        p_corr = None
        invalid_reason = (
            f"n_eff_unfloored={n_eff_unfloored:.3f} <= 2.0 (df={df_unfloored:.3f}); "
            "Bartlett parametric t-test undefined on strongly autocorrelated folded series"
        )

    p_corr_biased = None
    if n_eff_biased > 2.0 and np.isfinite(r_raw) and abs(r_raw) < 1.0:
        t_b = r_raw / np.sqrt((1.0 - r_raw ** 2) / (n_eff_biased - 2.0))
        p_corr_biased = float(2.0 * stats.t.sf(abs(t_b), n_eff_biased - 2.0))

    return {
        "correlation": float(r_raw),
        "p_value_raw": float(p_raw),
        "p_value_autocorr_corrected": p_corr,
        "p_value_bartlett_biased_acf": p_corr_biased,
        "t_stat_unfloored": t_stat,
        "n_raw": n,
        "r1_x_unclipped": float(r1_x),
        "r1_y_unclipped": float(r1_y),
        "r1_x_biased_acf": float(r1_x_biased),
        "r1_y_biased_acf": float(r1_y_biased),
        "r1_x_circular": float(r1_x_circ),
        "r1_y_circular": float(r1_y_circ),
        "n_effective_unfloored": n_eff_unfloored,
        "n_effective_biased_acf": n_eff_biased,
        "n_effective_circular": n_eff_circular,
        "n_effective": n_eff_unfloored,
        "df_unfloored": float(df_unfloored),
        "df_valid": df_valid,
        "clipped": False,
        "floored": False,
        "estimator": "bartlett_pearson_lag1_unfloored_unclipped",
        "invalid_reason": invalid_reason,
    }


def exhaustive_circular_shift_test(x, y) -> Dict:
    """Exact exhaustive enumeration of all N circular shifts of y against fixed x."""
    x_arr = np.asarray(x, dtype=np.float64)
    y_arr = np.asarray(y, dtype=np.float64)
    n = int(len(x_arr))
    r_obs = float(stats.pearsonr(x_arr, y_arr)[0])

    zx = (x_arr - np.mean(x_arr)) / np.std(x_arr)
    zy = (y_arr - np.mean(y_arr)) / np.std(y_arr)
    shift_corrs = np.array([float(np.mean(zx * np.roll(zy, k))) for k in range(n)], dtype=np.float64)

    # Include k=0 (observed alignment) for exact discrete randomization p = count / N
    # and also report the +1/(N+1) upper-resolution variant for transparency.
    n_neg_le = int(np.sum(shift_corrs <= r_obs + 1e-12))
    n_abs_ge = int(np.sum(np.abs(shift_corrs) >= abs(r_obs) - 1e-12))
    n_neg_excl0 = int(np.sum(shift_corrs[1:] <= r_obs + 1e-12))
    n_abs_excl0 = int(np.sum(np.abs(shift_corrs[1:]) >= abs(r_obs) - 1e-12))

    return {
        "method": "exhaustive_circular_shift",
        "n_shifts": n,
        "observed_r": r_obs,
        "n_exceeding_negative_incl0": n_neg_le,
        "n_exceeding_abs_incl0": n_abs_ge,
        "p_negative_directional_exact": float(n_neg_le / n),
        "p_two_sided_abs_exact": float(n_abs_ge / n),
        "p_negative_directional_plus1": float((n_neg_excl0 + 1) / (n + 1)),
        "p_two_sided_abs_plus1": float((n_abs_excl0 + 1) / (n + 1)),
        "resolution_floor": float(1.0 / n),
        "shift_correlations": [float(v) for v in shift_corrs],
    }


def fft_phase_randomized_surrogates(
    x,
    y,
    n_surrogates: int = 200000,
    random_seed: int = 20261209,
    batch_size: int = 25000,
) -> Dict:
    """Vectorized circular real-FFT phase randomization preserving exact spectrum and circular ACF.

    Generates real surrogates of ``y`` with identical rFFT amplitudes (DC and even-N
    Nyquist bin kept real/unchanged; interior frequencies multiplied by exp(i * phi)
    with phi ~ Uniform[0, 2*pi)) and correlates each surrogate with fixed ``x``.
    """
    x_arr = np.asarray(x, dtype=np.float64)
    y_arr = np.asarray(y, dtype=np.float64)
    n = int(len(y_arr))
    r_obs, p_obs_raw = stats.pearsonr(x_arr, y_arr)
    r_obs = float(r_obs)

    zx = (x_arr - np.mean(x_arr)) / (np.std(x_arr) * np.sqrt(n))
    y_mean = float(np.mean(y_arr))
    y_centered = y_arr - y_mean
    Y_fft = np.fft.rfft(y_centered)
    Y_amp = np.abs(Y_fft)
    acf_orig = _circular_acf(y_arr)

    n_freq = len(Y_fft)
    has_nyquist = (n % 2 == 0)
    # Interior frequency indices to phase-randomize (exclude DC=0 and even-N Nyquist)
    last_interior = n_freq - 1 if has_nyquist else n_freq
    n_interior = last_interior - 1

    rng = np.random.default_rng(random_seed)
    n_exceed_abs = 0
    n_exceed_neg = 0
    max_amp_err = 0.0
    max_acf_err = 0.0
    max_mean_err = 0.0

    # Compact histogram on [-1, 1] (60 bins) + reservoir for quantiles
    hist_edges = np.linspace(-1.0, 1.0, 61)
    hist_counts = np.zeros(60, dtype=np.int64)
    abs_hist_edges = np.linspace(0.0, 1.0, 51)
    abs_hist_counts = np.zeros(50, dtype=np.int64)
    sum_r = 0.0
    sum_r2 = 0.0
    sum_abs = 0.0
    sum_abs2 = 0.0
    min_r = 1.0
    max_r = -1.0
    max_abs = 0.0

    sample_for_quantiles = []
    done = 0
    checked_diag = False
    while done < n_surrogates:
        m = min(batch_size, n_surrogates - done)
        phases = rng.uniform(0.0, 2.0 * np.pi, size=(m, n_interior))
        F = np.broadcast_to(Y_fft, (m, n_freq)).copy()
        F[:, 1:last_interior] = Y_amp[1:last_interior] * np.exp(1j * phases)
        # Keep DC (0) and Nyquist (if even N) strictly real and exact
        surr = np.fft.irfft(F, n=n, axis=1) + y_mean

        if not checked_diag:
            # Verify exact spectrum, mean, and circular-ACF preservation on first 64 surrogates
            for j in range(min(64, m)):
                sj = surr[j]
                max_mean_err = max(max_mean_err, abs(float(np.mean(sj)) - y_mean))
                amp_j = np.abs(np.fft.rfft(sj - np.mean(sj)))
                max_amp_err = max(max_amp_err, float(np.max(np.abs(amp_j - Y_amp))))
                acf_j = _circular_acf(sj)
                max_acf_err = max(max_acf_err, float(np.max(np.abs(acf_j - acf_orig))))
            checked_diag = True

        s_cent = surr - np.mean(surr, axis=1, keepdims=True)
        # Use np.square(s_cent) rather than s_cent * s_cent: in Python 3.14,
        # LOAD_FAST_BORROW leaves ob_refcnt(s_cent) == 1, causing NumPy's
        # temporary-elision (for arrays >= 256 KB, i.e. m >= 964) to square
        # s_cent IN-PLACE and corrupt the next line's correlation!
        s_norm = np.sqrt(np.sum(np.square(s_cent), axis=1))
        corrs = np.sum(s_cent * zx[None, :], axis=1) / np.where(s_norm > 0.0, s_norm, 1.0)
        corrs = np.clip(corrs, -1.0, 1.0)
        abs_c = np.abs(corrs)

        n_exceed_abs += int(np.sum(abs_c >= abs(r_obs)))
        n_exceed_neg += int(np.sum(corrs <= r_obs))

        hc, _ = np.histogram(corrs, bins=hist_edges)
        hist_counts += hc
        ahc, _ = np.histogram(abs_c, bins=abs_hist_edges)
        abs_hist_counts += ahc

        sum_r += float(np.sum(corrs))
        sum_r2 += float(np.sum( np.square(corrs) ))
        sum_abs += float(np.sum(abs_c))
        sum_abs2 += float(np.sum( np.square(abs_c) ))
        min_r = min(min_r, float(np.min(corrs)))
        max_r = max(max_r, float(np.max(corrs)))
        max_abs = max(max_abs, float(np.max(abs_c)))
        if len(sample_for_quantiles) < 200000:
            sample_for_quantiles.append(corrs)
        done += m

    p_two_sided = float((n_exceed_abs + 1) / (n_surrogates + 1))
    p_neg = float((n_exceed_neg + 1) / (n_surrogates + 1))
    sigma_two_sided = float(norm.isf(p_two_sided / 2.0)) if p_two_sided < 1.0 else 0.0
    sigma_neg = float(norm.isf(p_neg)) if p_neg < 0.5 else 0.0

    q_arr = np.concatenate(sample_for_quantiles)
    q_abs = np.abs(q_arr)
    pct_abs = np.percentile(q_abs, [50, 90, 95, 99, 99.9])
    pct_signed = np.percentile(q_arr, [0.1, 1, 5, 10, 50, 90, 95, 99, 99.9])

    return {
        "algorithm_version": ALGORITHM_VERSION,
        "method": "fft_phase_randomization",
        "null_estimand": (
            "circular real-FFT phase randomization of seasonal EW/NS ratio preserving exact "
            "power spectrum and circular autocorrelation against fixed orbital-speed waveform"
        ),
        "random_seed": int(random_seed),
        "n_bins": n,
        "batch_size": int(batch_size),
        "n_surrogates": int(n_surrogates),
        "observed_correlation": r_obs,
        "observed_abs_correlation": float(abs(r_obs)),
        "observed_p_value_raw": float(p_obs_raw),
        "n_exceeding_observed": int(n_exceed_abs),
        "n_exceeding_abs": int(n_exceed_abs),
        "n_exceeding_negative": int(n_exceed_neg),
        "empirical_p_value": p_two_sided,
        "p_two_sided_abs": p_two_sided,
        "p_negative_directional": p_neg,
        "sigma_equivalent": sigma_two_sided,
        "sigma_two_sided": sigma_two_sided,
        "sigma_negative_directional": sigma_neg,
        "preservation_diagnostics": {
            "max_abs_fft_amplitude_error": float(max_amp_err),
            "max_abs_circular_acf_error": float(max_acf_err),
            "max_abs_mean_error": float(max_mean_err),
        },
        "surrogate_correlation_stats": {
            "signed_mean": float(sum_r / n_surrogates),
            "signed_std": float(np.sqrt(max(sum_r2 / n_surrogates - (sum_r / n_surrogates) ** 2, 0.0))),
            "signed_min": float(min_r),
            "signed_max": float(max_r),
            "abs_mean": float(sum_abs / n_surrogates),
            "abs_std": float(np.sqrt(max(sum_abs2 / n_surrogates - (sum_abs / n_surrogates) ** 2, 0.0))),
            "abs_max": float(max_abs),
            "percentiles": {
                "50th": float(pct_abs[0]),
                "90th": float(pct_abs[1]),
                "95th": float(pct_abs[2]),
                "99th": float(pct_abs[3]),
                "99.9th": float(pct_abs[4]),
            },
            "signed_percentiles": {
                "0.1th": float(pct_signed[0]),
                "1st": float(pct_signed[1]),
                "5th": float(pct_signed[2]),
                "10th": float(pct_signed[3]),
                "50th": float(pct_signed[4]),
                "90th": float(pct_signed[5]),
                "95th": float(pct_signed[6]),
                "99th": float(pct_signed[7]),
                "99.9th": float(pct_signed[8]),
            },
        },
        "compact_histogram_signed": {
            "bin_edges": [float(v) for v in hist_edges],
            "counts": [int(v) for v in hist_counts],
        },
        "compact_histogram_abs": {
            "bin_edges": [float(v) for v in abs_hist_edges],
            "counts": [int(v) for v in abs_hist_counts],
        },
        "significance_assessment": {
            "is_significant_5pct_two_sided": bool(p_two_sided < 0.05),
            "is_significant_1pct_two_sided": bool(p_two_sided < 0.01),
            "is_significant_0_1pct_two_sided": bool(p_two_sided < 0.001),
            "is_significant_5pct_directional": bool(p_neg < 0.05),
            "is_significant_5pct": bool(p_two_sided < 0.05),
            "is_significant_1pct": bool(p_two_sided < 0.01),
            "is_significant_0_1pct": bool(p_two_sided < 0.001),
            "evidence_strength": (
                "STRONG" if p_two_sided < 0.01
                else "MODERATE" if p_two_sided < 0.05
                else "MARGINAL_SINGLE_FOLDED_CYCLE" if p_neg < 0.10
                else "NOT_SIGNIFICANT_SINGLE_FOLDED_CYCLE"
            ),
            # This assessment describes ONLY the conditional single-folded-cycle
            # phase-coincidence null (Tier 4): it grants the existence and full
            # amplitude of the annual harmonic under the null and tests only the
            # phase alignment. It is NOT the unconditional orbital-coupling
            # verdict; the primary inference lives in the boxcar_window_overlap,
            # residual_acf_bartlett, and non_overlapping_decimated blocks.
            "assessment_scope": "conditional_single_folded_cycle_phase_null_only",
            "primary_inference_reference": "boxcar_window_overlap / residual_acf_bartlett / non_overlapping_decimated",
        },
    }


def iaaft_surrogates(
    x,
    y,
    n_surrogates: int = 10000,
    random_seed: int = 20261209,
    max_iter: int = 100,
) -> Dict:
    """Iterative Amplitude Adjusted Fourier Transform (IAAFT) sensitivity test (approximate).

    Preserves the exact empirical value distribution of ``y`` while iteratively matching
    its Fourier power spectrum. Clearly labelled as an approximate sensitivity check.
    """
    x_arr = np.asarray(x, dtype=np.float64)
    y_arr = np.asarray(y, dtype=np.float64)
    n = int(len(y_arr))
    r_obs = float(stats.pearsonr(x_arr, y_arr)[0])

    zx = (x_arr - np.mean(x_arr)) / (np.std(x_arr) * np.sqrt(n))
    y_sorted = np.sort(y_arr)
    target_amp = np.abs(np.fft.rfft(y_arr))

    rng = np.random.default_rng(random_seed)
    corrs = np.empty(n_surrogates, dtype=np.float64)

    batch = 500
    done = 0
    while done < n_surrogates:
        m = min(batch, n_surrogates - done)
        # Initialize with random permutations of y_arr
        s = np.empty((m, n), dtype=np.float64)
        for j in range(m):
            s[j] = rng.permutation(y_arr)
        for _ in range(max_iter):
            F = np.fft.rfft(s, axis=1)
            F_adj = target_amp[None, :] * np.exp(1j * np.angle(F))
            s_spec = np.fft.irfft(F_adj, n=n, axis=1)
            ranks = np.argsort(np.argsort(s_spec, axis=1), axis=1)
            s_new = y_sorted[ranks]
            if np.array_equal(s_new, s):
                break
            s = s_new
        s_cent = s - np.mean(s, axis=1, keepdims=True)
        s_norm = np.sqrt(np.sum(np.square(s_cent), axis=1))
        corrs[done:done + m] = np.clip(
            np.sum(s_cent * zx[None, :], axis=1) / np.where(s_norm > 0.0, s_norm, 1.0),
            -1.0, 1.0,
        )
        done += m

    n_abs = int(np.sum(np.abs(corrs) >= abs(r_obs)))
    n_neg = int(np.sum(corrs <= r_obs))
    p_abs = float((n_abs + 1) / (n_surrogates + 1))
    p_neg = float((n_neg + 1) / (n_surrogates + 1))

    return {
        "method": "iaaft_approximate_sensitivity",
        "approximate": True,
        "random_seed": int(random_seed),
        "n_surrogates": int(n_surrogates),
        "max_iter": int(max_iter),
        "observed_r": r_obs,
        "n_exceeding_abs": n_abs,
        "n_exceeding_negative": n_neg,
        "p_two_sided_abs": p_abs,
        "p_negative_directional": p_neg,
    }


def non_overlapping_decimated_subsets(x, y, doy=None) -> Dict:
    """Evaluate strictly non-overlapping decimated seasonal subsets (30d step k=3, 40d step k=4).

    Because the 34 bins are 30-day windows stepped every 10 days, every 3rd bin
    (step = 30 days, n = 12, 11, 11) has zero interior overlap, and every 4th bin
    (step = 40 days, n = 9, 9, 8, 8) includes an explicit 10-day guard band.
    """
    x_arr = np.asarray(x, dtype=np.float64)
    y_arr = np.asarray(y, dtype=np.float64)
    doy_arr = (
        np.asarray(doy, dtype=np.float64)
        if doy is not None
        else np.array([15.0 + 10.0 * i for i in range(len(x_arr))], dtype=np.float64)
    )

    out: Dict[str, List[Dict]] = {"step_30d_every_3rd": [], "step_40d_every_4th": []}
    for step, key in ((3, "step_30d_every_3rd"), (4, "step_40d_every_4th")):
        for offset in range(step):
            xs = x_arr[offset::step]
            ys = y_arr[offset::step]
            ds = doy_arr[offset::step]
            m = int(len(xs))
            r_sub, p_two = stats.pearsonr(xs, ys)
            r_sub = float(r_sub)
            p_two = float(p_two)
            p_neg = float(p_two / 2.0) if r_sub < 0 else float(1.0 - p_two / 2.0)
            sig_two = float(norm.isf(p_two / 2.0)) if p_two < 1.0 else 0.0
            sig_neg = float(norm.isf(p_neg)) if p_neg < 0.5 else 0.0
            # Residual lag-1 autocorrelation on the non-overlapping subset
            slope, intercept = np.polyfit(xs, ys, 1)
            resid = ys - (intercept + slope * xs)
            r1_res = _sample_lag1_pearson(resid)
            neff_res = float(m * (1.0 - r1_res) / (1.0 + r1_res)) if (1.0 + r1_res) > 1e-12 else 0.0
            out[key].append({
                "offset": int(offset),
                "n_bins": m,
                "doy_first": float(ds[0]),
                "doy_last": float(ds[-1]),
                "r": r_sub,
                "p_two_sided": p_two,
                "p_negative_directional": p_neg,
                "sigma_two_sided": sig_two,
                "sigma_negative_directional": sig_neg,
                "residual_lag1_autocorr": float(r1_res),
                "n_effective_residual": neff_res,
            })

    r_30 = [d["r"] for d in out["step_30d_every_3rd"]]
    p_30 = [d["p_two_sided"] for d in out["step_30d_every_3rd"]]
    s_30 = [d["sigma_two_sided"] for d in out["step_30d_every_3rd"]]
    r1_30 = [d["residual_lag1_autocorr"] for d in out["step_30d_every_3rd"]]
    return {
        "method": "non_overlapping_decimated_subsets",
        "step_30d_every_3rd": out["step_30d_every_3rd"],
        "step_40d_every_4th": out["step_40d_every_4th"],
        "step_30d_summary": {
            "r_min": float(min(r_30)),
            "r_max": float(max(r_30)),
            "r_mean": float(np.mean(r_30)),
            "p_two_sided_min": float(min(p_30)),
            "p_two_sided_max": float(max(p_30)),
            "sigma_two_sided_min": float(min(s_30)),
            "sigma_two_sided_max": float(max(s_30)),
            "mean_residual_lag1_autocorr": float(np.mean(r1_30)),
        },
    }


def residual_and_boxcar_window_inference(
    x,
    y,
    doy=None,
    n_surrogates: int = 200000,
    random_seed: int = 20261209,
    batch_size: int = 25000,
) -> Dict:
    """Compute Paper 14-consistent residual-ACF & exact 30-day boxcar window-overlap inference.

    Separates the deterministic annual orbital predictor x(t) from the stochastic
    estimation/window-overlap residual epsilon(t) = y(t) - (alpha + beta * x(t)):
      1. Residual-ACF Bartlett effective sample size N_eff_resid = N*(1 - rho1_eps)/(1 + rho1_eps)
         and unfloored Student-t test on df = N_eff_resid - 2, plus residual-matched AR(1)
         Monte Carlo surrogates (exact Paper 14 step_2_3_orbital_coupling.py methodology).
      2. Exact 30-day boxcar sliding-window overlap inference: 30-day windows stepped by 10 days
         have theoretical overlap autocorrelation rho_1 = 2/3, rho_2 = 1/3, rho_{>=3} = 0, giving
         exact analytic N_eff_boxcar = N / (1 + 2*(2/3 + 1/3)) = N / 3 (= 11.333 for N=34) and
         exact 365-day indicator-projection Monte Carlo surrogates Y_surr = Z_365 @ W^T.
      3. Fundamental annual harmonic phase-lock test on k=1 (exact angular separation from
         180-degree perihelion anti-phase).
    """
    x_arr = np.asarray(x, dtype=np.float64)
    y_arr = np.asarray(y, dtype=np.float64)
    n = int(len(y_arr))
    doy_arr = (
        np.asarray(doy, dtype=np.float64)
        if doy is not None
        else np.array([15.0 + 10.0 * i for i in range(n)], dtype=np.float64)
    )
    r_obs, p_raw = stats.pearsonr(x_arr, y_arr)
    r_obs = float(r_obs)
    zx = (x_arr - np.mean(x_arr)) / (np.std(x_arr) * np.sqrt(n))

    # 1. Regression residuals y ~ x (Paper 14 method)
    slope, intercept = np.polyfit(x_arr, y_arr, 1)
    resid = y_arr - (intercept + slope * x_arr)
    rho1_resid = _sample_lag1_pearson(resid)
    n_eff_resid = float(n * (1.0 - rho1_resid) / (1.0 + rho1_resid)) if (1.0 + rho1_resid) > 1e-12 else 0.0
    df_resid = n_eff_resid - 2.0
    if df_resid > 0.0 and abs(r_obs) < 1.0:
        t_resid = float(r_obs * np.sqrt(df_resid / (1.0 - r_obs ** 2)))
        p_resid_2s = float(2.0 * stats.t.sf(abs(t_resid), df_resid))
        p_resid_neg = float(stats.t.sf(-t_resid, df_resid)) if r_obs < 0 else float(1.0 - stats.t.sf(t_resid, df_resid))
        sig_resid_2s = float(norm.isf(p_resid_2s / 2.0))
        sig_resid_neg = float(norm.isf(p_resid_neg)) if p_resid_neg < 0.5 else 0.0
    else:
        t_resid = None
        p_resid_2s = None
        p_resid_neg = None
        sig_resid_2s = 0.0
        sig_resid_neg = 0.0

    # 2. Analytic 30-day boxcar window-overlap Bartlett (rho1 = 2/3, rho2 = 1/3 -> divisor = 3.0)
    n_eff_boxcar = float(n / (1.0 + 2.0 * (2.0 / 3.0 + 1.0 / 3.0)))
    df_boxcar = n_eff_boxcar - 2.0
    t_boxcar = float(r_obs * np.sqrt(df_boxcar / (1.0 - r_obs ** 2)))
    p_boxcar_param_2s = float(2.0 * stats.t.sf(abs(t_boxcar), df_boxcar))
    p_boxcar_param_neg = float(stats.t.sf(-t_boxcar, df_boxcar)) if r_obs < 0 else float(1.0 - stats.t.sf(t_boxcar, df_boxcar))
    sig_boxcar_param_2s = float(norm.isf(p_boxcar_param_2s / 2.0))
    sig_boxcar_param_neg = float(norm.isf(p_boxcar_param_neg)) if p_boxcar_param_neg < 0.5 else 0.0

    # Construct exact 34x365 circular ±15-day boxcar indicator matrix W and its Cholesky factor
    days_grid = np.arange(1.0, 366.0)[None, :]
    diff = np.abs(doy_arr[:, None] - days_grid)
    diff = np.minimum(diff, 365.0 - diff)
    W = (diff <= 15.0).astype(np.float64)
    W /= np.sum(W, axis=1, keepdims=True)
    cov_box = np.einsum("ik,jk->ij", W, W)
    chol_box = np.linalg.cholesky(cov_box + 1e-14 * np.eye(n))

    # Vectorized Monte Carlo for both Residual-Matched AR(1) and Exact Boxcar Window Overlap
    rng = np.random.default_rng(random_seed + 101)
    rho_s = float(np.clip(rho1_resid, 0.0, 0.99))
    sig_res = float(np.std(resid, ddof=2)) if n > 3 else float(np.std(resid))
    sig_innov = sig_res * float(np.sqrt(max(1.0 - rho_s ** 2, 1e-12)))

    exc_ar1_2s = 0
    exc_ar1_neg = 0
    exc_box_2s = 0
    exc_box_neg = 0
    done = 0
    while done < n_surrogates:
        m = min(batch_size, n_surrogates - done)
        # AR(1) surrogates
        E = np.empty((m, n), dtype=np.float64)
        E[:, 0] = rng.normal(0.0, sig_res, size=m)
        innov = rng.normal(0.0, sig_innov, size=(m, n - 1))
        for t_i in range(1, n):
            E[:, t_i] = rho_s * E[:, t_i - 1] + innov[:, t_i - 1]
        ec = E - np.mean(E, axis=1, keepdims=True)
        enorm = np.sqrt(np.sum(np.square(ec), axis=1))
        c_ar1 = np.sum(ec * zx[None, :], axis=1) / np.where(enorm > 0.0, enorm, 1.0)
        exc_ar1_2s += int(np.sum(np.abs(c_ar1) >= abs(r_obs)))
        exc_ar1_neg += int(np.sum(c_ar1 <= r_obs))

        # Boxcar overlap surrogates via exact Cholesky factor (avoids Accelerate matmul warning)
        Z = rng.standard_normal((m, n))
        Y_box = np.einsum("mk,jk->mj", Z, chol_box)
        yc = Y_box - np.mean(Y_box, axis=1, keepdims=True)
        ynorm = np.sqrt(np.sum(np.square(yc), axis=1))
        c_box = np.sum(yc * zx[None, :], axis=1) / np.where(ynorm > 0.0, ynorm, 1.0)
        exc_box_2s += int(np.sum(np.abs(c_box) >= abs(r_obs)))
        exc_box_neg += int(np.sum(c_box <= r_obs))
        done += m

    p_ar1_2s = float((exc_ar1_2s + 1) / (n_surrogates + 1))
    p_ar1_neg = float((exc_ar1_neg + 1) / (n_surrogates + 1))
    sig_ar1_2s = float(norm.isf(p_ar1_2s / 2.0)) if p_ar1_2s < 1.0 else 0.0
    sig_ar1_neg = float(norm.isf(p_ar1_neg)) if p_ar1_neg < 0.5 else 0.0

    p_box_mc_2s = float((exc_box_2s + 1) / (n_surrogates + 1))
    p_box_mc_neg = float((exc_box_neg + 1) / (n_surrogates + 1))
    sig_box_mc_2s = float(norm.isf(p_box_mc_2s / 2.0)) if p_box_mc_2s < 1.0 else 0.0
    sig_box_mc_neg = float(norm.isf(p_box_mc_neg)) if p_box_mc_neg < 0.5 else 0.0

    # 3. Fundamental harmonic (k=1) phase-lock diagnostic
    Fx = np.fft.rfft(x_arr - np.mean(x_arr))
    Fy = np.fft.rfft(y_arr - np.mean(y_arr))
    px1 = float(np.abs(Fx[1]) ** 2 / np.sum(np.abs(Fx) ** 2))
    py1 = float(np.abs(Fy[1]) ** 2 / np.sum(np.abs(Fy) ** 2))
    dphi_rad = float((np.angle(Fy[1]) - np.angle(Fx[1])) % (2.0 * np.pi))
    dphi_deg = float(np.degrees(dphi_rad))
    err_from_antiphase_deg = float(abs(dphi_deg - 180.0))
    p_antiphase_lock = float(err_from_antiphase_deg / 180.0)

    return {
        "residual_acf_bartlett": {
            "method": "paper14_regression_residual_bartlett_and_ar1_surrogates",
            "residual_lag1_autocorr": float(rho1_resid),
            "theoretical_boxcar_lag1": float(2.0 / 3.0),
            "n_effective_residual_unfloored": n_eff_resid,
            "df_residual_unfloored": float(df_resid),
            "t_stat_residual": t_resid,
            "p_parametric_two_sided": p_resid_2s,
            "p_parametric_negative_directional": p_resid_neg,
            "sigma_parametric_two_sided": sig_resid_2s,
            "sigma_parametric_negative_directional": sig_resid_neg,
            "ar1_surrogate_n": int(n_surrogates),
            "ar1_n_exceeding_abs": int(exc_ar1_2s),
            "ar1_n_exceeding_negative": int(exc_ar1_neg),
            "ar1_p_two_sided": p_ar1_2s,
            "ar1_p_negative_directional": p_ar1_neg,
            "ar1_sigma_two_sided": sig_ar1_2s,
            "ar1_sigma_negative_directional": sig_ar1_neg,
        },
        "boxcar_window_overlap": {
            "method": "exact_30d_boxcar_step10d_window_overlap",
            "window_days": 30,
            "step_days": 10,
            "n_effective_boxcar_analytic": n_eff_boxcar,
            "df_boxcar_analytic": float(df_boxcar),
            "t_stat_boxcar": t_boxcar,
            "p_parametric_two_sided": p_boxcar_param_2s,
            "p_parametric_negative_directional": p_boxcar_param_neg,
            "sigma_parametric_two_sided": sig_boxcar_param_2s,
            "sigma_parametric_negative_directional": sig_boxcar_param_neg,
            "mc_n_surrogates": int(n_surrogates),
            "mc_n_exceeding_abs": int(exc_box_2s),
            "mc_n_exceeding_negative": int(exc_box_neg),
            "mc_p_two_sided": p_box_mc_2s,
            "mc_p_negative_directional": p_box_mc_neg,
            "mc_sigma_two_sided": sig_box_mc_2s,
            "mc_sigma_negative_directional": sig_box_mc_neg,
        },
        "fundamental_harmonic_phase_lock": {
            "orbital_speed_annual_power_fraction": px1,
            "ew_ns_ratio_annual_power_fraction": py1,
            "phase_difference_deg": dphi_deg,
            "deviation_from_180deg_antiphase_deg": err_from_antiphase_deg,
            "p_antiphase_alignment_uniform_circle": p_antiphase_lock,
        },
        "non_overlapping_decimated": non_overlapping_decimated_subsets(x_arr, y_arr, doy_arr),
    }


def run_full_orbital_surrogate_suite(
    temporal_tracking_data: List[Dict],
    n_fft_surrogates: int = 200000,
    n_iaaft_surrogates: int = 10000,
    random_seed: int = 20261209,
) -> Dict:
    """Run the complete autocorrelation-preserving surrogate suite on sorted seasonal records."""
    ordered = sort_temporal_tracking_records(temporal_tracking_data)
    speeds = np.array([float(t["orbital_speed_kms"]) for t in ordered], dtype=np.float64)
    ratios = np.array([float(t["ew_ns_ratio"]) for t in ordered], dtype=np.float64)
    doys = np.array([float(t.get("day_of_year", 15.0 + 10.0 * i)) for i, t in enumerate(ordered)], dtype=np.float64)

    fft_res = fft_phase_randomized_surrogates(
        speeds, ratios, n_surrogates=n_fft_surrogates, random_seed=random_seed
    )
    shift_res = exhaustive_circular_shift_test(speeds, ratios)
    iaaft_res = iaaft_surrogates(
        speeds, ratios, n_surrogates=n_iaaft_surrogates, random_seed=random_seed + 1
    )
    bartlett_res = autocorr_robust_correlation_unfloored(speeds, ratios)
    window_and_resid = residual_and_boxcar_window_inference(
        speeds, ratios, doy=doys, n_surrogates=n_fft_surrogates, random_seed=random_seed
    )

    out = dict(fft_res)
    out["exhaustive_circular_shift"] = shift_res
    out["iaaft_sensitivity"] = iaaft_res
    out["bartlett_unfloored"] = bartlett_res
    out["residual_acf_bartlett"] = window_and_resid["residual_acf_bartlett"]
    out["boxcar_window_overlap"] = window_and_resid["boxcar_window_overlap"]
    out["fundamental_harmonic_phase_lock"] = window_and_resid["fundamental_harmonic_phase_lock"]
    out["non_overlapping_decimated"] = window_and_resid["non_overlapping_decimated"]
    return out
