"""Regression tests for TEP-GNSS-II Issue #16: estimator-matched and season-matched Step 2.6 control."""

from __future__ import annotations

import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def test_step26_estimator_and_season_matched_provenance():
    res = json.loads(
        (PROJECT_ROOT / "results/outputs/step_2_6_validation_tests_code.json").read_text()
    )
    ctrl = res["null_event_control"]

    assert ctrl["success"] is True
    assert ctrl["estimator_matched"] is True
    assert ctrl["parameters"]["n_planetary_eligible"] == 47
    assert "Saturn_2025_09_21" in ctrl["parameters"]["excluded_events"]
    assert ctrl["parameters"]["n_observed_days"] == 9218

    # Estimator-matched fixed-centre comparison (not the invalid 4e-18 mismatch)
    assert ctrl["comparison"]["p_value"] > 0.1
    assert abs(ctrl["comparison"]["mean_ratio"] - 1.066) < 0.05

    # Season-matched calendar twins present
    twins = ctrl["season_matched_calendar_twins"]
    assert twins["n_twins_all"] > 1000
    assert twins["n_twins_overlap_free"] > 900
    assert twins["ensemble_500"]["median_p_value"] > 0.1

    # Matched free-centre Gaussian diagnostic present
    gdiag = ctrl["gaussian_matched_diagnostic"]
    assert gdiag["planetary_n"] == 47
    assert gdiag["null_n"] == 156
    assert gdiag["p_value"] > 0.1

    # Full per-event and per-null provenance stored
    assert len(ctrl["provenance"]["planetary_events"]) == 47
    assert len(ctrl["provenance"]["null_events"]) == 155
