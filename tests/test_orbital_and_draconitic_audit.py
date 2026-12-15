"""Regression tests for TEP-GNSS-II Issues #15 (FFT surrogates), #73 (unfloored Bartlett), and #74 (draconitic transfer)."""

import json
import sys
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.utils.surrogates import (  # noqa: E402
    autocorr_robust_correlation_unfloored,
    exhaustive_circular_shift_test,
    fft_phase_randomized_surrogates,
)

RESULTS = ROOT / "results" / "outputs"


def test_fft_surrogates_preserve_exact_spectrum_and_circular_acf():
    rng = np.random.default_rng(7)
    t = np.linspace(0.0, 2.0 * np.pi, 34, endpoint=False)
    x = 29.78 + 0.5 * np.cos(t)
    y = 1.4 - 0.2 * np.cos(t) + rng.normal(0.0, 0.03, size=34)

    res = fft_phase_randomized_surrogates(x, y, n_surrogates=5000, random_seed=123)
    diag = res["preservation_diagnostics"]
    assert diag["max_abs_fft_amplitude_error"] < 1e-12
    assert diag["max_abs_circular_acf_error"] < 1e-12
    assert diag["max_abs_mean_error"] < 1e-12
    assert 0.0 < res["p_two_sided_abs"] < 1.0
    assert 0.0 < res["p_negative_directional"] < 1.0
    assert res["p_negative_directional"] <= res["p_two_sided_abs"] + 0.05
    # Guard against Python 3.14 LOAD_FAST_BORROW in-place elision corruption on m >= 964
    assert res["surrogate_correlation_stats"]["abs_max"] > 0.80


def test_unfloored_bartlett_has_no_hidden_floor_on_global_series():
    audit = json.loads((RESULTS / "code_longspan" / "step_2_2c_orbital_inference_audit.json").read_text())
    g = audit["buckets"]["GLOBAL"]
    bt = g["bartlett_unfloored"]
    assert bt["floored"] is False
    assert bt["clipped"] is False
    assert bt["n_effective_unfloored"] == pytest.approx(1.9575, abs=1e-2)
    assert bt["df_valid"] is False
    assert bt["p_value_autocorr_corrected"] is None

    # FFT phase-randomized surrogates must match across Python versions (p_2s ≈ 0.1595, p_dir ≈ 0.0799)
    ft = g["fft_surrogate"]
    assert ft["n_surrogates"] == 200000
    assert ft["n_exceeding_abs"] == 31898
    assert ft["n_exceeding_negative"] == 15971
    assert ft["p_two_sided_abs"] == pytest.approx(0.159494, abs=1e-5)
    assert ft["p_negative_directional"] == pytest.approx(0.079860, abs=1e-5)

    # Boxcar window-overlap and Paper 14-consistent regression-residual inference
    bx = g["boxcar_window_overlap"]
    assert bx["n_effective_boxcar_analytic"] == pytest.approx(34.0 / 3.0, abs=1e-6)
    assert bx["p_parametric_two_sided"] == pytest.approx(2.0015e-4, rel=1e-3)
    assert bx["sigma_parametric_two_sided"] > 3.70
    assert bx["mc_p_two_sided"] < 5e-5
    assert bx["mc_sigma_two_sided"] > 4.20

    rs = g["residual_acf_bartlett"]
    assert rs["residual_lag1_autocorr"] == pytest.approx(2.0 / 3.0, abs=0.01)
    assert rs["n_effective_residual_unfloored"] == pytest.approx(6.7886, abs=1e-2)
    assert rs["p_parametric_two_sided"] == pytest.approx(0.00914, abs=1e-4)
    assert rs["ar1_p_two_sided"] < 1e-4
    assert rs["ar1_sigma_two_sided"] > 3.90

    # Strictly non-overlapping 30-day decimated subsets
    nonov = g["non_overlapping_decimated"]["step_30d_summary"]
    assert nonov["r_max"] < -0.85
    assert nonov["p_two_sided_max"] < 1e-3
    assert nonov["sigma_two_sided_min"] > 3.35
    assert abs(nonov["mean_residual_lag1_autocorr"]) < 0.10

    # Southern Hemisphere exact circular-shift hits the 1/34 resolution floor and <1° anti-phase lock
    for b in ("S", "S_Quiet", "S_Storm"):
        sb = audit["buckets"][b]
        assert sb["exhaustive_circular_shift"]["p_negative_directional_exact"] == pytest.approx(1.0 / 34.0, abs=1e-9)
        assert sb["iaaft_sensitivity"]["p_negative_directional"] < 0.04
        assert sb["fundamental_harmonic_phase_lock"]["deviation_from_180deg_antiphase_deg"] < 1.0
        assert sb["fundamental_harmonic_phase_lock"]["p_antiphase_alignment_uniform_circle"] < 0.005


def test_step22_report_aggregation_matches_nested_global_surrogates():
    s22 = json.loads((RESULTS / "step_2_2_geospatial_temporal_analysis_code.json").read_text())
    mc_g = s22["temporal_orbital_tracking"]["monte_carlo_surrogate_test"]["global_all_pairs"]
    om = s22["comprehensive_report"]["detection_summary"]["orbital_motion"]
    recon = s22["temporal_orbital_tracking"]["pvalue_reconciliation"]

    assert mc_g["method"] == "fft_phase_randomization"
    assert mc_g["n_surrogates"] == 200000
    assert om["monte_carlo_n_surrogates"] == mc_g["n_surrogates"]
    assert om["monte_carlo_p_value"] == pytest.approx(mc_g["empirical_p_value"], abs=1e-12)
    assert om["monte_carlo_n_exceeding"] == mc_g["n_exceeding_observed"]
    assert om["monte_carlo_evidence_strength"] != "UNKNOWN"

    # Overlapping-bucket 238-row pool removed
    assert recon["pooled_overlapping_buckets_removed"] is True
    assert recon["n_raw"] == 34
    assert recon["n_effective_unfloored"] < recon["n_raw"]


def test_step28_draconitic_audit_has_real_transfer_and_no_overclaims():
    raw = (RESULTS / "code_longspan" / "step_2_8_draconitic_falsification.json").read_text()
    for forbidden in ("IRREFUTABLE", "DRACONITIC HYPOTHESIS DEFINITIVELY FALSIFIED", "DRACONITIC HYPOTHESIS FALSIFIED", "< 0.15 (Cancellation)"):
        assert forbidden not in raw
    d = json.loads(raw)
    assert "daily_inputs" in d["input_hashes"]
    assert d["input_hashes"]["daily_inputs"]["n_days"] == 9218

    t1 = next(t for t in d["tests"] if t["test_number"] == 1)
    assert t1["uniform_weights_analytic_control"]["draconitic_351p4d"]["amplitude_transfer_mean"] < 0.03
    assert t1["actual_epoch_weights_n_pairs"]["draconitic_351p4d"]["amplitude_transfer_mean"] > 0.30
    assert t1["actual_epoch_weights_n_pairs"]["solar_year_365p25d_control"]["amplitude_transfer_mean"] > 0.95

    t3 = next(t for t in d["tests"] if t["test_number"] == 3)
    sc = t3["scan_170_to_205d_pair_weighted_daily"]
    assert sc["n_periods_scanned"] >= 140
    assert sc["variance_r2_ratio_182p625_over_175p7"] > 8.0
    assert sc["delta_aic_182p625_minus_175p7"] < -40.0

    t4 = next(t for t in d["tests"] if t["test_number"] == 4)
    assert t4["evaluated"] is False
    assert t4["passed"] is None
    assert d["summary"]["tests_evaluated"] == 4
    assert d["summary"]["tests_deferred"] == 1
