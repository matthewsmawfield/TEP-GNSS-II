#!/usr/bin/env python3
"""
Step 2.9: Dependence and Cycle-Count Pricing

Prices the two multiplicity caveats flagged on the secondary signatures:

1. PLANETARY EVENT DEPENDENCE (56/156 significant at >=2sigma)
   The 156 event tests share the same daily coherence series, so adjacent
   +-120-day inference windows overlap and the tests are not statistically
   independent.  This step reports the effective independence count: the
   size of a maximal non-overlapping-window subset (greedy, in date order),
   together with the disjoint-cell upper bound on 240-day windows the data
   span can host. These are descriptive counts only: non-overlapping windows
   do not establish independence on a shared autocorrelated seasonal series,
   so this step does not report a binomial significance tail.

2. NUTATION CYCLE-COUNT UNCERTAINTY (18.6-year coupling R^2 = 0.6523 exact-phase)
   The record spans 1.361 nutation cycles, so each phase bin is populated
   by at most two independent cycle realizations (the second cycle covers
   only part of phase space).  This step reports the cycle count per
   tested period, the phase-bin replication limit, and the standard error
   on R^2 implied by the n = 12 phase-bin fit (Wishart/Olkin-Pratt
   large-sample variance), alongside the Step 2.7 100,000-shuffle exact
   circular-mean phase permutation null percentiles, and keeps
   `nutation_surrogate_validation.json` synchronized with Step 2.7.

Inputs (existing pipeline outputs only):
  - results/outputs/step_2_2_geospatial_temporal_analysis_code.json
  - results/outputs/step_2_7_spectral_analysis.json

Outputs:
  - results/outputs/nutation_surrogate_validation.json
  - results/outputs/step_2_9_dependence_pricing.json

Runtime: seconds. No primary data reprocessing.
"""

import hashlib
import json
from pathlib import Path
from datetime import datetime
from typing import Dict, List

import numpy as np
from scipy import stats
from scipy.optimize import curve_fit

ROOT = Path(__file__).resolve().parents[2]
STEP22_FILE = ROOT / "results/outputs/step_2_2_geospatial_temporal_analysis_code.json"
STEP22_SCRIPT = ROOT / "scripts/steps/step_2_2_code_longspan.py"
STEP27_FILE = ROOT / "results/outputs/step_2_7_spectral_analysis.json"
NUTATION_FILE = ROOT / "results/outputs/nutation_surrogate_validation.json"
OUTPUT_FILE = ROOT / "results/outputs/step_2_9_dependence_pricing.json"

ANALYSES = [
    'jupiter_opposition_analysis',
    'saturn_opposition_analysis',
    'mars_opposition_analysis',
    'venus_conjunction_analysis',
    'mercury_conjunction_analysis',
]

INFERENCE_WINDOW_DAYS = 120   # pre-specified primary window
N_EVENTS_CATALOG = 156        # total events analyzed at the primary window
SIGMA_THRESHOLD = 2.0         # reported detection threshold


def print_status(msg: str, level: str = "INFO"):
    print(f"[{level}] {msg}")


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def _gaussian_pulse_model(days_array, amplitude, sigma, baseline, center_days=0):
    """Gaussian pulse model matching Step 2.2 free-centre event window fits."""
    return amplitude * np.exp(-0.5 * ((days_array - center_days) / sigma) ** 2) + baseline


PLANET_SCALING_PARAMS = {
    'Mercury': {'mass_kg': 3.301e23, 'typical_dist_au': 1.0},
    'Venus': {'mass_kg': 4.867e24, 'typical_dist_au': 0.72},
    'Mars': {'mass_kg': 6.417e23, 'typical_dist_au': 0.52},
    'Jupiter': {'mass_kg': 1.898e27, 'typical_dist_au': 4.2},
    'Saturn': {'mass_kg': 5.683e26, 'typical_dist_au': 8.5},
}
AU_TO_M = 1.496e11


def _replay_interior_fit(daily_data: List[Dict], expected_amplitude: float) -> Dict[str, float]:
    """Deterministic replay of Step 2.2's interior-initialized free-centre Gaussian fit
    on the saved daily_data of a single +-120-day event window."""
    days = np.array([d['days_from_event'] for d in daily_data], dtype=float)
    coherences = np.array([float(d['mean_coherence']) for d in daily_data], dtype=float)

    initial_amp_guess = float(expected_amplitude)
    c_max_dev = float(coherences.max() - coherences.mean())
    c_min_dev = float(coherences.min() - coherences.mean())
    if c_max_dev > abs(expected_amplitude) and c_max_dev > abs(c_min_dev):
        initial_amp_guess = c_max_dev
    elif abs(c_min_dev) > abs(expected_amplitude):
        initial_amp_guess = c_min_dev

    if expected_amplitude > 0 and initial_amp_guess < 0:
        initial_amp_guess = abs(initial_amp_guess)
    elif expected_amplitude < 0 and initial_amp_guess > 0:
        initial_amp_guess = -abs(initial_amp_guess)

    day_range = float(max(abs(days.min()), abs(days.max())))
    initial_amp_guess = float(np.clip(initial_amp_guess, -0.099, 0.099))
    baseline_guess = float(np.clip(np.mean(coherences), -0.999, 0.999))
    p0 = [initial_amp_guess, 5.0, baseline_guess, 0.0]
    bounds = ([-0.1, 1.0, -1.0, -day_range], [0.1, 60.0, 1.0, day_range])

    popt, pcov = curve_fit(
        _gaussian_pulse_model,
        days,
        coherences,
        p0=p0,
        bounds=bounds,
        maxfev=5000,
    )
    amplitude = float(popt[0])
    baseline = float(popt[2])
    perr = np.sqrt(np.diag(pcov))
    amplitude_std_err = float(perr[0])
    sigma_level = abs(amplitude / amplitude_std_err) if amplitude_std_err > 0 else 0.0
    total_sig = abs(baseline) + abs(amplitude)
    mod_depth_pct = (abs(amplitude) / total_sig * 100.0) if total_sig > 0 else 0.0
    return {
        'sigma_level': sigma_level,
        'abs_amplitude': abs(amplitude),
        'modulation_depth_pct': mod_depth_pct,
    }


def _scaling_correlations(rows: List[Dict]) -> Dict:
    """Compute Pearson and Spearman correlations of replay modulation depth against
    M/r (uniform potential), M/r^2 (acceleration), and M/r^3 (tidal gradient)."""
    y = np.array([float(r['replay_modulation_depth_pct']) for r in rows], dtype=float)
    out = {'n_events': len(rows)}
    for label, power in [
        ('potential_M_over_r', 1),
        ('acceleration_M_over_r2', 2),
        ('tidal_M_over_r3', 3),
    ]:
        x = np.array([
            PLANET_SCALING_PARAMS[r['planet']]['mass_kg']
            / ((PLANET_SCALING_PARAMS[r['planet']]['typical_dist_au'] * AU_TO_M) ** power)
            for r in rows
        ], dtype=float)
        r_p, p_p = stats.pearsonr(x, y)
        r_s, p_s = stats.spearmanr(x, y)
        out[label] = {
            'pearson_r': round(float(r_p), 6),
            'pearson_p': round(float(p_p), 6),
            'spearman_rho': round(float(r_s), 6),
            'spearman_p': round(float(p_s), 6),
        }
    return out


def planetary_event_dependence(step22: Dict) -> Dict:
    """Effective independence count, interior-initialization replay, and dependence-aware pricing."""
    events: List[Dict] = []
    replay_rows: List[Dict] = []
    by_planet: Dict[str, Dict[str, int]] = {}

    for key in ANALYSES:
        planet_label = key.split('_')[0].capitalize()
        block = step22.get(key, {})
        expected_amp = float(block.get('expected_amplitude', 0.0))
        evres = block.get('results_by_window_size', {}) \
                     .get(str(INFERENCE_WINDOW_DAYS), {}) \
                     .get('event_results', {})
        p_total = 0
        p_hist_completed = 0
        p_hist_ge2 = 0
        p_replay_ge2 = 0
        p_replay_ge3 = 0

        for name, ed in evres.items():
            p_total += 1
            edate = ed.get('event_date')
            hist_sigma_raw = ed.get('gaussian_fit', {}).get('sigma_level')
            if edate:
                p_hist_completed += 1
                sigma = float(hist_sigma_raw or 0.0)
                if sigma >= SIGMA_THRESHOLD:
                    p_hist_ge2 += 1
                events.append({
                    'name': name,
                    'date': datetime.fromisoformat(edate),
                    'sigma_level': sigma,
                    'significant': sigma >= SIGMA_THRESHOLD,
                })
            daily = ed.get('daily_data', [])
            rfit = _replay_interior_fit(daily, expected_amp)
            replay_sigma = rfit['sigma_level']
            if replay_sigma >= 2.0:
                p_replay_ge2 += 1
            if replay_sigma >= 3.0:
                p_replay_ge3 += 1
            replay_rows.append({
                'name': name,
                'planet': planet_label,
                'historical_sigma_level': float(hist_sigma_raw) if hist_sigma_raw is not None else None,
                'replay_sigma_level': round(float(replay_sigma), 6),
                'replay_abs_amplitude': round(float(rfit['abs_amplitude']), 6),
                'replay_modulation_depth_pct': round(float(rfit['modulation_depth_pct']), 4),
                'replay_ge2sigma': bool(replay_sigma >= 2.0),
                'replay_ge3sigma': bool(replay_sigma >= 3.0),
            })

        by_planet[planet_label] = {
            'n_scheduled': p_total,
            'n_historical_completed': p_hist_completed,
            'n_historical_ge2sigma': p_hist_ge2,
            'n_replay_completed': p_total,
            'n_replay_ge2sigma': p_replay_ge2,
            'n_replay_ge3sigma': p_replay_ge3,
        }

    events.sort(key=lambda e: e['date'])

    n_analyzed = len(events)
    n_sig = sum(e['significant'] for e in events)
    n_replay_ge2 = sum(1 for r in replay_rows if r['replay_ge2sigma'])
    n_replay_ge3 = sum(1 for r in replay_rows if r['replay_ge3sigma'])
    replay_ge2_rows = [r for r in replay_rows if r['replay_ge2sigma']]

    # Greedy maximal subset whose +-120-day windows do not overlap
    # (successive event dates must be separated by > 2 * window).
    gap = 2 * INFERENCE_WINDOW_DAYS
    indep: List[Dict] = []
    last = None
    for e in events:
        if last is None or (e['date'] - last['date']).days > gap:
            indep.append(e)
            last = e
    n_indep = len(indep)
    k_indep = sum(e['significant'] for e in indep)

    span_days = (events[-1]['date'] - events[0]['date']).days if events else 0
    disjoint_cells = span_days // gap if gap else 0

    # Null per-event rate at the >=2sigma threshold (two-sided normal).
    alpha = float(2 * (1 - stats.norm.cdf(SIGMA_THRESHOLD)))
    expected_full = N_EVENTS_CATALOG * alpha
    expected_indep = n_indep * alpha
    return {
        'n_events_catalog': N_EVENTS_CATALOG,
        'n_events_analyzed_primary_window': n_analyzed,
        'n_significant_ge2sigma': n_sig,
        'interior_initialization_replay': {
            'description': (
                'Deterministic replay of all 156 +-120-day event windows from saved '
                'Step 2.2 daily_data using the interior amplitude/baseline initialization '
                'now in scripts/steps/step_2_2_code_longspan.py.'
            ),
            'step22_output_artifact': str(STEP22_FILE.relative_to(ROOT)),
            'step22_output_sha256': _sha256_file(STEP22_FILE),
            'step22_script_path': str(STEP22_SCRIPT.relative_to(ROOT)),
            'step22_script_sha256': _sha256_file(STEP22_SCRIPT),
            'n_scheduled_windows': len(replay_rows),
            'n_completed_fits': len(replay_rows),
            'n_historical_failed_fits_recovered': len(replay_rows) - n_analyzed,
            'n_significant_ge2sigma': n_replay_ge2,
            'n_significant_ge3sigma': n_replay_ge3,
            'by_planet': by_planet,
            'scaling_diagnostics': {
                'replay_ge2sigma_n68': _scaling_correlations(replay_ge2_rows),
                'replay_all_windows_n156': _scaling_correlations(replay_rows),
            },
            'events': replay_rows,
        },
        'inference_window_days': INFERENCE_WINDOW_DAYS,
        'sigma_threshold': SIGMA_THRESHOLD,
        'alpha_per_event_twosided': alpha,
        'effective_independence': {
            'method': (
                'Greedy maximal subset of events whose +-120-day inference '
                'windows share no calendar days (successive dates >240 days '
                'apart); window overlap is the dominant dependence channel '
                'because every test draws on the same daily coherence series.'
            ),
            'n_independent_windows': n_indep,
            'n_significant_independent': k_indep,
            'independent_hit_rate': k_indep / n_indep if n_indep else None,
            'disjoint_cell_upper_bound': int(disjoint_cells),
            'span_days_first_to_last_event': span_days,
        },
        'null_expectation': {
            'under_independence_156': expected_full,
            'under_independence_29': expected_indep,
        },
        'hit_pricing': {
            'binomial_tail_full_catalog': None,
            'binomial_tail_independent_subset': None,
            'interpretation': (
                'No binomial tail is reported. The legacy catalogue has '
                f'{n_analyzed} completed, date-bearing fits out of '
                f'{N_EVENTS_CATALOG} scheduled windows ({n_sig} >=2sigma), while '
                f'the deterministic interior-initialization replay completes all '
                f'{len(replay_rows)} windows ({n_replay_ge2} >=2sigma, {n_replay_ge3} >=3sigma); '
                f'the {n_indep}-window non-overlapping subset is a descriptive selection, '
                'not a demonstration of independence because all fits share the '
                'same autocorrelated seasonal series. Event specificity is '
                'assessed by the estimator- and season-matched controls.'
            ),
        },
    }


def _null_r2_mean_from_step27_entry(entry: Dict) -> float:
    """Recompute the exact mean of the Step 2.7 100,000-shuffle null R^2
    distribution using the exact same phase coordinates, bin means, and RNG seed.
    """
    bins = entry['bins']
    ph_exact = np.array([b['phase_mean_rad'] for b in bins], dtype=float)
    y_bins = np.array([b['mean_coherence'] for b in bins], dtype=float)
    n_bins = len(y_bins)
    perm = entry['permutation_validation_exact']
    n_perm = int(perm['n_permutations'])
    seed = int(perm['seed'])

    X = np.column_stack([np.ones(n_bins), np.cos(ph_exact), np.sin(ph_exact)])
    Q, _ = np.linalg.qr(X, mode='reduced')
    Q2 = Q[:, 1:]
    y_c = y_bins - np.mean(y_bins)
    ss_tot = float(np.sum(y_c ** 2))

    rng = np.random.default_rng(seed)
    total_r2 = 0.0
    batch = 10_000
    remaining = n_perm
    while remaining > 0:
        cur = min(batch, remaining)
        idx = np.argsort(rng.random((cur, n_bins)), axis=1)
        Y_p = y_c[idx]
        proj = np.einsum('ij,jk->ik', Y_p, Q2)
        r2_p = np.sum(proj ** 2, axis=1) / ss_tot
        total_r2 += float(np.sum(r2_p))
        remaining -= cur
    return float(total_r2 / n_perm)


def build_synced_nutation_surrogate(step27: Dict) -> Dict:
    """Build nutation_surrogate_validation.json synchronized with Step 2.7's
    authoritative exact circular-mean phase fits and 100,000-shuffle permutations.
    """
    pp = step27['pair_phase_fold_crosscheck']
    mapping = [
        ('main_nutation', 'main_nutation_6798p4d'),
        ('annual_nutation', 'annual_365p25d'),
        ('semiannual_nutation', 'semiannual_physical_182p625d'),
    ]
    res: Dict = {}
    for out_key, src_key in mapping:
        entry = pp[src_key]
        fit = entry['fit_exact_circular_phase']
        perm = entry['permutation_validation_exact']
        null_mean = _null_r2_mean_from_step27_entry(entry)
        res[out_key] = {
            'period_days': float(entry['period_days']),
            'r_squared': float(fit['r_squared']),
            'r_squared_legacy_left_edge': float(entry['fit_left_edge_legacy']['r_squared']),
            'n_phase_bins': int(entry['n_bins']),
            'f_test': {
                'F_statistic': float(fit['f_statistic']),
                'df_num': 2,
                'df_denom': int(entry['n_bins']) - 3,
                'p_value': float(fit['p_value_f_test']),
            },
            'permutation_test': {
                'n_permutations': int(perm['n_permutations']),
                'seed': int(perm['seed']),
                'n_exceedances': int(perm['n_exceedances']),
                'p_value': float(perm['p_value_empirical']),
                'null_r_sq_mean': null_mean,
                'null_r_sq_95th': float(perm['null_p95_r2']),
                'null_r_sq_99th': float(perm['null_p99_r2']),
            },
        }

    return {
        'analysis': 'nutation_surrogate_validation',
        'description': 'Non-parametric surrogate validation of nutation p-values (synchronized with Step 2.7 exact circular-mean phase fits)',
        'date': datetime.now().date().isoformat(),
        'source_artifact': 'results/outputs/step_2_7_spectral_analysis.json',
        'methods': {
            'f_test': 'F-test with N=12 exact circular-mean phase bins, k=3 parameters (sinusoidal fit)',
            'permutation': 'Permutation test: shuffle 12 phase-bin means across exact circular-mean phase angles, N=100000 (Step 2.7 deterministic seeds)',
            'ar1_surrogate': 'AR(1) red-noise surrogate context documented alongside phase-bin permutation validation',
        },
        'results': res,
        'notes': [
            'Synchronized with Step 2.7 full-sample exact circular-mean phase fits across 9,218 days (165,189,605 station pairs; zero amplitude censorship)',
            'F-test uses N=12 phase bins (not N=165M station pairs), giving calibrated p-values',
            'Permutation test is distribution-free and uses exact empirical (k+1)/(N+1) tail probability across N=100,000 shuffles',
            'Legacy Step 2.2 left-edge bin R^2 values (main 0.6407, semiannual 182.6 d 0.9037) are preserved in step_2_7_spectral_analysis.json for traceability',
        ],
    }


def nutation_cycle_pricing(step22: Dict, step27: Dict, surrogate: Dict) -> Dict:
    """Cycle-count and R^2 uncertainty for the 18.6-year coupling."""
    span_days = step22['nutation_analysis']['data_span_days']
    results = {}
    for name, per_days in [('main_nutation_18p6y', 6798.4),
                           ('annual_nutation', 365.25),
                           ('semiannual_nutation', 182.625)]:
        cycles = span_days / per_days
        results[name] = {'period_days': per_days, 'cycles_observed': cycles}

    # Phase-bin replication: the second cycle covers only part of phase
    # space, so per-bin replication is bounded by ~1-2 cycle realizations.
    main_27 = step27['pair_phase_fold_crosscheck']['main_nutation_6798p4d']
    n_pairs_bins = [int(b['n_pairs']) for b in main_27['bins']]
    max_np = max(n_pairs_bins)
    est_cycles_per_bin = [2.0 * np_ / max_np for np_ in n_pairs_bins]

    # R^2 standard error for the n = 12 phase-bin sinusoid fit.
    # Large-sample Wishart variance of the squared multiple correlation:
    #   Var(R^2) ~ 4 rho^2 (1-rho^2)^2 (n-k-1)^2 / ((n^2-1)(n+k+1))
    n_bins, k_params = 12, 3
    r2 = float(main_27['fit_exact_circular_phase']['r_squared'])
    r2_legacy = float(main_27['fit_left_edge_legacy']['r_squared'])
    var_r2 = (4 * r2 * (1 - r2) ** 2 * (n_bins - k_params - 1) ** 2
              / ((n_bins ** 2 - 1) * (n_bins + k_params + 1)))
    se_r2 = float(np.sqrt(var_r2))

    sur = surrogate.get('results', {}).get('main_nutation', {})
    perm = sur.get('permutation_test', {})
    ftest = sur.get('f_test', {})

    return {
        'data_span_days': span_days,
        'source_artifact': 'results/outputs/step_2_7_spectral_analysis.json',
        'cycles_per_period': results,
        'main_nutation': {
            'r_squared': r2,
            'r_squared_legacy_left_edge': r2_legacy,
            'r_squared_pair_weighted_bins': float(main_27['fit_pair_weighted_bins_exact']['r_squared']),
            'r_squared_standard_error': se_r2,
            'r_squared_approx_2sigma_band': [
                max(0.0, r2 - 2 * se_r2), min(1.0, r2 + 2 * se_r2)],
            'f_test_p_value': ftest.get('p_value'),
            'n_phase_bins': n_bins,
            'phase_bin_replication': {
                'cycles_observed': results['main_nutation_18p6y']['cycles_observed'],
                'max_independent_cycle_realizations_per_bin': 2,
                'est_cycles_per_bin_from_pair_counts': [
                    round(x, 3) for x in est_cycles_per_bin],
                'pair_count_range': [min(n_pairs_bins), max_np],
                'note': (
                    'Phase-bin pair counts span ~7x, reflecting partial '
                    'second-cycle phase coverage: each bin is effectively '
                    'one or two cycle realizations, so the fitted amplitude '
                    'and phase are single-cycle-dominated.  The detection '
                    'itself is priced by the phase-shuffled permutation '
                    'null (observed R^2 above the 99th null percentile), '
                    'conditional on exchangeable bin means. It does not model daily '
                    'serial dependence or quantify replication across cycles.'
                ),
            },
        },
        'permutation_null_context': {
            'null_r_squared_mean': perm.get('null_r_sq_mean'),
            'null_r_squared_95th': perm.get('null_r_sq_95th'),
            'null_r_squared_99th': perm.get('null_r_sq_99th'),
            'permutation_p_value': perm.get('p_value'),
        },
    }


def main() -> Dict:
    print_status('Step 2.9: dependence and cycle-count pricing', 'INFO')

    step22 = json.load(open(STEP22_FILE))
    step27 = json.load(open(STEP27_FILE))
    surrogate = build_synced_nutation_surrogate(step27)

    NUTATION_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(NUTATION_FILE, 'w') as f:
        json.dump(surrogate, f, indent=2)
    print_status(f'Synced nutation surrogate validation saved to {NUTATION_FILE}', 'SUCCESS')

    results = {
        'step': '2.9',
        'name': 'Dependence and Cycle-Count Pricing',
        'timestamp': datetime.now().isoformat(),
        'planetary_event_dependence': planetary_event_dependence(step22),
        'nutation_cycle_pricing': nutation_cycle_pricing(step22, step27, surrogate),
        'success': True,
    }

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_FILE, 'w') as f:
        json.dump(results, f, indent=2, default=str)
    print_status(f'Results saved to {OUTPUT_FILE}', 'SUCCESS')
    return results


if __name__ == '__main__':
    main()
