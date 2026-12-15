"""Regression tests for TEP-GNSS-II Step 2.5 LEE/CMB-speed (#79) and Step 2.10 hemispheric/uniqueness audit (#97)."""

from __future__ import annotations

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_step25_physical_cmb_speed_and_lee_surrogate_calibration():
    d25 = json.loads((ROOT / "results/outputs/code_longspan/step_2_5_dual_motion_geometry.json").read_text())
    # Physical 369.82 km/s CMB template must be evaluated distinctly from 20 km/s toy speed
    mc = d25["model_comparison"]
    assert math.isclose(mc["cmb_dipole"]["background_speed_kms"], 369.82, rel_tol=1e-6)
    assert math.isclose(mc["cmb_dipole"]["r"], -0.2566, abs_tol=0.01)
    assert math.isclose(mc["cmb_direction_20kms_toy_comparator"]["background_speed_kms"], 20.0, rel_tol=1e-6)
    assert math.isclose(mc["cmb_direction_20kms_toy_comparator"]["r"], -0.5455, abs_tol=0.01)

    bc = d25["background_comparison"]
    assert math.isclose(bc["CMB Dipole"]["background_speed_kms"], 369.82, rel_tol=1e-6)
    assert math.isclose(bc["CMB Dipole"]["r"], -0.2566, abs_tol=0.01)

    # Full-sky LEE FFT surrogate p-value must replace the invalid 9.9999e-6 random-direction p-value
    perm = d25["permutation_test"]
    assert perm["p_value_method"] == "full_sky_scan_LEE_fft_phase_randomized_surrogates"
    assert perm["p_value"] > 0.5
    assert perm["legacy_directional_rank_descriptive"]["is_valid_significance_test"] is False
    assert math.isclose(perm["fixed_aphelion_tangent_test"]["r_observed"], 0.7377, abs_tol=0.01)


def test_step210_hemispheric_and_direction_speed_uniqueness_audit():
    d210 = json.loads((ROOT / "results/outputs/code_longspan/step_2_10_velocity_calendar_discriminator.json").read_text())
    hemi = d210["hemispheric_consistency_audit"]
    assert hemi["cmb_template_replicates_across_hemispheres"] is False
    assert hemi["GLOBAL_delta_aic_cmb_minus_v"] < -8.0
    assert hemi["S_HEMI_delta_aic_cmb_minus_v"] > 8.0
    assert hemi["S_HEMI_cv_rmse_M_v"] < hemi["S_HEMI_cv_rmse_M_cmb"]
    assert hemi["N_HEMI_r_cmb"] > 0.2

    uniq = d210["global_frame_uniqueness_audit"]
    assert uniq["cmb_is_unique_optimum"] is False
    assert uniq["cmb_aic_rank_1based"] > 100
    assert uniq["speed_profile_at_cmb_direction"]["1000.0"]["aic"] < uniq["speed_profile_at_cmb_direction"]["369.82"]["aic"]

    # Manuscript must not contain stale "CMB frame confirmed" or invalid "exploratory directional-rank p < 10^-5"
    for comp in ("abstract.html", "executive_summary.html", "section_3_results.html", "section_4_discussion.html", "section_5_conclusions.html"):
        txt = (ROOT / "site/components" / comp).read_text()
        assert "CMB frame confirmed" not in txt, f"Stale CMB frame confirmation in {comp}"
        assert "confirms the CMB frame" not in txt, f"Stale CMB frame confirmation in {comp}"
        assert "exploratory directional-rank p" not in txt, f"Stale directional-rank p in {comp}"
