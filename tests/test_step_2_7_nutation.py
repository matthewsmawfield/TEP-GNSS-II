"""Regression tests for TEP-GNSS-II #75 full-sample nutation reconstruction,
provenance, sensitivity battery, and same-data 182.625 d vs 175.7 d discrimination.
"""

import json
from pathlib import Path
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
OUT_DIR = BASE_DIR / "results" / "outputs"


def test_daily_sufficient_statistics_archive_exact_full_sample():
    daily_gz = OUT_DIR / "step_2_2_nutation_daily_inputs.csv.gz"
    assert daily_gz.exists()
    df = pd.read_csv(daily_gz)
    assert len(df) == 9218
    assert int(df["n_pairs"].sum()) == 165_189_605
    assert df["date"].min() == "2000-03-01"
    assert df["date"].max() == "2025-06-30"
    assert df["mean_coherence"].between(-1.0, 1.0).all()


def test_step_2_7_reconstructed_full_sample_and_no_54pct_censorship():
    p_top = OUT_DIR / "step_2_7_spectral_analysis.json"
    p_sub = OUT_DIR / "code_longspan" / "step_2_7_spectral_analysis.json"
    assert p_top.read_bytes() == p_sub.read_bytes()
    d = json.loads(p_top.read_text())

    assert d["generator_script"] == "scripts/steps/step_2_7_spectral_analysis.py"
    assert d["figures_generated"] == []
    assert d["data_summary"]["n_daily_samples"] == 9218
    assert d["data_summary"]["total_pairs"] == 165_189_605
    assert d["data_summary"]["amplitude_censorship_applied"] is False
    assert d["daily_sufficient_statistics_provenance"]["exact_pair_match"] is True
    assert d["daily_sufficient_statistics_provenance"]["overlap_conflicts"] == 0
    assert d["superseded_legacy_artifact"]["sha256"] == (
        "72c28efecd79c9ae261b5314701ea719cfa1afb52658a05cdf3e51663256e110"
    )

    # Exact reproduction of Step 2.2 legacy 182.6 d left-edge fit
    cc = d["pair_phase_fold_crosscheck"]["step_2_2_exact_reproduction"]
    assert cc["semiannual_182p6_abs_diff"] < 1e-6

    # Physical 182.625 d exact-phase fit strengthens over 182.6 d and dominates 175.7 d
    nut = d["nutation_phase_analysis"]
    semi = nut["semiannual_nutation"]
    drac = nut["draconitic_harmonic_175p7d_same_data"]
    assert semi["r_squared"] > 0.92
    assert semi["p_value_permutation_100k"] < 0.001
    assert drac["r_squared"] < 0.40
    assert drac["p_value_permutation_100k"] > 0.05

    # Amplitude SE must be physically consistent with F-test (~0.00014, not inflated by sqrt(12))
    fit_ex = d["pair_phase_fold_crosscheck"]["semiannual_physical_182p625d"]["fit_exact_circular_phase"]
    assert 0.00010 < fit_ex["amplitude_se"] < 0.00020

    # Same-data daily spectral discrimination
    disc = d["daily_spectral_diagnostic"]["same_data_discrimination_182p625_vs_175p7"]
    assert disc["variance_r2_ratio_full"] > 5.0
    ls = d["daily_spectral_diagnostic"]["lomb_scargle_semiannual_band_150_to_260d"]["pair_weighted_full"]
    assert ls["power_ratio_182p625_over_175p7"] > 5.0
    assert abs(ls["offset_from_182p625d_days"]) < d["daily_spectral_diagnostic"]["semiannual_rayleigh_width_days"]


def test_step_2_8_consumes_same_data_nutation_discrimination():
    p_top = OUT_DIR / "step_2_8_draconitic_falsification.json"
    p_sub = OUT_DIR / "code_longspan" / "step_2_8_draconitic_falsification.json"
    assert p_top.read_bytes() == p_sub.read_bytes()
    d = json.loads(p_top.read_text())
    t3 = [t for t in d["test_results"] if t["test_number"] == 3][0]
    assert t3["passed"] is True
    assert t3["semiannual_r_squared"] > 0.92
    assert t3["draconitic_175p7d_r_squared_same_data"] < 0.40
    assert t3["daily_forced_sinusoid_variance_ratio_182p625_over_175p7"] > 5.0
    assert t3["lomb_scargle_power_ratio_182p625_over_175p7"] > 5.0
