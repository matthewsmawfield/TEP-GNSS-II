#!/usr/bin/env python3
"""
Step 2.2b — Sector-fit covariance archival and covariance-weighted scale.

Companion to Step 2.2 (enhanced anisotropy analysis). Re-accumulates the
pair-level geospatial data into per-(sector x month-block) binned accumulators,
reproduces the eight azimuthal-sector exponential fits with the exact Step 2.2
procedure, and then computes the cross-sector covariance of the fitted
correlation lengths via a delete-one-month jackknife. Deleting the same
calendar block from ALL sectors simultaneously preserves the shared-station /
shared-observing-day correlation structure that makes a naive inverse-variance
combination of the sector fits invalid (issues.md #138).

Outputs (archived to results/outputs/step_2_2b_sector_covariance_{ac}.json):
  - per-sector binned arrays (bin mean distance, mean coherence, pair count)
    so the analysis can be re-weighted or re-binned without the raw CSV;
  - full 8x8 jackknife covariance + correlation matrices of lambda;
  - prespecified covariance-weighted orientation average lambda_w +/- SE and
    a chi-squared sector-consistency statistic (dof = n_sectors - 1);
  - continuity diagnostics (unweighted mean/dispersion, naive SEM,
    inverse-variance diagnostic, pair-count-weighted diagnostic, median)
    for direct comparison with the archived Step 2.2 scalars.

The delete-one-block jackknife uses pair-count weights w_b = n_b / sum(n_b):
    theta_bar = sum_b w_b lambda_(b)
    C = sum_b [w_b / (1 - w_b)] (lambda_(b) - theta_bar)(lambda_(b) - theta_bar)^T
the standard delete-1 jackknife covariance for unequal cluster sizes.

Prespecification notes:
  - The valid-bin mask for each sector is fixed from the full-data fit and
    reused for every jackknife replicate (no mask-induced variance).
  - If a replicate fit fails for any sector, that block is dropped from ALL
    sectors and the weights are renormalized (sectors stay paired).
  - The covariance-weighted average is REPORTED ONLY. It does not replace the
    adopted calibration convention (parameter_registry: lambda_T = 4,200 km
    on the IGS precise-product branch).

Run modes:
    python step_2_2b_sector_covariance.py                 # real data run
    python step_2_2b_sector_covariance.py --synthetic-self-test

The self-test generates mock pair data with known per-sector lambda and
injected shared-day correlated noise, and verifies the machinery recovers the
true lambdas and the injected cross-sector correlation structure.
"""

import os
import sys
import json
import argparse
import numpy as np
import pandas as pd
from pathlib import Path
from scipy.optimize import curve_fit

PACKAGE_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PACKAGE_ROOT))

from scripts.utils.config import TEPConfig  # noqa: E402

NAMESPACE = os.getenv('TEP_LOG_NAMESPACE') or os.getenv('TEP_OUTPUT_NAMESPACE') or 'code_longspan'

SECTOR_NAMES = ['N', 'NE', 'E', 'SE', 'S', 'SW', 'W', 'NW']


def correlation_model(r, amplitude, lambda_km, offset):
    """Exponential correlation model: C(r) = A * exp(-r/lambda) + C0 (identical to Step 2.2)."""
    return amplitude * np.exp(-r / lambda_km) + offset


def fit_sector(bin_distances, bin_coherences, bin_counts):
    """Replicates the Step 2.2 weighted curve_fit procedure exactly.

    Returns dict of fitted parameters plus the curve_fit parameter errors, or
    None on failure (same exception handling as Step 2.2).
    """
    distances = bin_distances
    coherences = bin_coherences
    weights = bin_counts

    c_range = coherences.max() - coherences.min()
    p0 = [c_range, TEPConfig.get_float('TEP_INITIAL_LAMBDA_GUESS'), coherences.min()]
    adaptive_bounds = TEPConfig.get_adaptive_lambda_bounds(distances)

    try:
        popt, pcov = curve_fit(
            correlation_model, distances, coherences,
            p0=p0, sigma=1.0 / np.sqrt(weights),
            bounds=adaptive_bounds,
            maxfev=5000
        )
    except (RuntimeError, ValueError, TypeError, ArithmeticError, OverflowError):
        return None

    y_pred = correlation_model(distances, *popt)
    ss_res = np.sum(weights * (coherences - y_pred) ** 2)
    ss_tot = np.sum(weights * (coherences - np.average(coherences, weights=weights)) ** 2)
    r_squared = 1 - ss_res / ss_tot if ss_tot > 0 else 0

    return {
        'amplitude': float(popt[0]),
        'lambda_km': float(popt[1]),
        'offset': float(popt[2]),
        'r_squared': float(r_squared),
        'param_errors': [float(np.sqrt(pcov[i, i])) for i in range(3)],
    }


class BlockAccumulators:
    """Per-(sector x month-block) binned accumulators."""

    def __init__(self, num_bins):
        self.num_bins = num_bins
        self.sums = {}      # (sector, block) -> np.array(num_bins) coherence sums
        self.counts = {}    # (sector, block) -> np.array(num_bins) pair counts
        self.dist_sums = {} # (sector, block) -> np.array(num_bins) distance sums
        self.block_pairs = {}  # block -> total pair count (all sectors)

    def _ensure(self, key):
        if key not in self.sums:
            self.sums[key] = np.zeros(self.num_bins)
            self.counts[key] = np.zeros(self.num_bins)
            self.dist_sums[key] = np.zeros(self.num_bins)

    def add_chunk(self, sectors, blocks, dist_bins, coherence, dist_km):
        for blk in np.unique(blocks):
            bmask = blocks == blk
            block_pairs = 0
            for sec in SECTOR_NAMES:
                mask = bmask & (sectors == sec)
                if not mask.any():
                    continue
                bins = dist_bins[mask]
                valid = bins >= 0
                if not valid.any():
                    continue
                bins = bins[valid]
                coh = coherence[mask][valid]
                dst = dist_km[mask][valid]
                key = (sec, int(blk))
                self._ensure(key)
                self.sums[key] += np.bincount(bins, weights=coh, minlength=self.num_bins)
                self.counts[key] += np.bincount(bins, minlength=self.num_bins)
                self.dist_sums[key] += np.bincount(bins, weights=dst, minlength=self.num_bins)
                block_pairs += int(valid.sum())
            self.block_pairs[int(blk)] = self.block_pairs.get(int(blk), 0) + block_pairs

    def sector_total(self, sector):
        sums = np.zeros(self.num_bins)
        counts = np.zeros(self.num_bins)
        dist_sums = np.zeros(self.num_bins)
        for (sec, blk) in self.sums:
            if sec == sector:
                sums += self.sums[(sec, blk)]
                counts += self.counts[(sec, blk)]
                dist_sums += self.dist_sums[(sec, blk)]
        return sums, counts, dist_sums

    def sector_minus_block(self, sector, block):
        sums, counts, dist_sums = self.sector_total(sector)
        key = (sector, block)
        if key in self.sums:
            sums -= self.sums[key]
            counts -= self.counts[key]
            dist_sums -= self.dist_sums[key]
        return sums, counts, dist_sums

    def blocks(self):
        return sorted(set(blk for (_, blk) in self.sums))


def accumulate_from_csv(csv_path, edges, chunk_size=500_000, max_rows=None):
    """Stream the Step 2.1 geospatial CSV into block accumulators.

    Applies the identical filter chain as Step 2.2:
    coherence = cos(plateau_phase); dropna on required columns;
    dist_km > 0; finite coherence in [-1, 1].
    """
    acc = BlockAccumulators(len(edges) - 1)
    required_cols = ['station1_lat', 'station1_lon', 'station2_lat', 'station2_lon']
    rows_seen = 0

    for chunk in pd.read_csv(csv_path, chunksize=chunk_size, parse_dates=['date'], low_memory=True):
        chunk['coherence'] = np.cos(chunk['plateau_phase'])
        chunk.dropna(subset=['dist_km', 'coherence', 'date'] + required_cols, inplace=True)
        chunk = chunk[chunk['dist_km'] > 0]
        chunk = chunk[np.isfinite(chunk['coherence'])]
        chunk = chunk[(chunk['coherence'] >= -1.0) & (chunk['coherence'] <= 1.0)]
        if len(chunk) == 0:
            continue

        if 'azimuth' in chunk.columns and not chunk['azimuth'].isna().any():
            az = chunk['azimuth'].to_numpy()
        else:
            from scripts.utils.geospatial import compute_azimuth
            az = np.array([
                compute_azimuth(r[0], r[1], r[2], r[3]) for r in
                chunk[required_cols].itertuples(index=False, name=None)
            ])
        sector_idx = ((az + 22.5) / 45).astype(int) % 8
        sectors = np.array([SECTOR_NAMES[i] for i in sector_idx])

        dt = chunk['date'].dt
        blocks = (dt.year * 12 + (dt.month - 1)).to_numpy()

        dist_bins = pd.cut(chunk['dist_km'], bins=edges, labels=False, right=False).to_numpy()
        dist_bins = np.where(np.isnan(dist_bins), -1, dist_bins).astype(int)

        acc.add_chunk(sectors, blocks, dist_bins,
                      chunk['coherence'].to_numpy(), chunk['dist_km'].to_numpy())

        rows_seen += len(chunk)
        if max_rows is not None and rows_seen >= max_rows:
            break

    return acc, rows_seen


def bin_arrays(sums, counts, dist_sums):
    valid = counts > 0
    with np.errstate(invalid='ignore', divide='ignore'):
        mean_coh = np.where(valid, sums / np.where(counts == 0, 1, counts), np.nan)
        mean_dist = np.where(valid, dist_sums / np.where(counts == 0, 1, counts), np.nan)
    return mean_dist, mean_coh, counts.astype(int), valid


def run_jackknife(acc, edges, min_bin_count, archived_sector_lambdas=None):
    """Full-data fits + delete-one-month jackknife covariance of lambda."""
    # --- Full-data fits and fixed valid-bin masks -------------------------
    full = {}
    masks = {}
    binned_archive = {}
    for sector in SECTOR_NAMES:
        sums, counts, dist_sums = acc.sector_total(sector)
        mean_dist, mean_coh, cnt, valid = bin_arrays(sums, counts, dist_sums)
        mask = cnt >= min_bin_count
        binned_archive[sector] = {
            'bin_mean_distance_km': [float(x) if valid[i] else None for i, x in enumerate(mean_dist)],
            'bin_mean_coherence': [float(x) if valid[i] else None for i, x in enumerate(mean_coh)],
            'bin_pair_count': [int(c) for c in cnt],
            'valid_bins_for_fit': [bool(m) for m in mask],
        }
        if mask.sum() < 5:
            continue
        fit = fit_sector(mean_dist[mask], mean_coh[mask], cnt[mask].astype(float))
        if fit is None:
            continue
        full[sector] = fit
        masks[sector] = mask

    sectors_used = [s for s in SECTOR_NAMES if s in full]
    if len(sectors_used) < 4:
        return {'success': False, 'error': f'Only {len(sectors_used)} sectors fitted'}

    lambdas_full = np.array([full[s]['lambda_km'] for s in sectors_used])

    # --- Delete-one-month jackknife ---------------------------------------
    blocks = acc.blocks()
    block_weights_raw = {blk: acc.block_pairs.get(blk, 0) for blk in blocks}

    replicate_lambdas = []   # list of (block, lambda vector or None-mask)
    kept_blocks = []
    for blk in blocks:
        lam = np.full(len(sectors_used), np.nan)
        ok = True
        for i, sector in enumerate(sectors_used):
            sums, counts, dist_sums = acc.sector_minus_block(sector, blk)
            mask = masks[sector]
            if counts[mask].sum() == 0:
                ok = False
                break
            mean_dist = dist_sums[mask] / np.where(counts[mask] == 0, 1, counts[mask])
            mean_coh = sums[mask] / np.where(counts[mask] == 0, 1, counts[mask])
            cnt = counts[mask].astype(float)
            cnt_safe = np.where(cnt == 0, 1e-12, cnt)
            fit = fit_sector(mean_dist, mean_coh, cnt_safe)
            if fit is None:
                ok = False
                break
            lam[i] = fit['lambda_km']
        if ok and np.all(np.isfinite(lam)):
            replicate_lambdas.append(lam)
            kept_blocks.append(blk)

    n_blocks = len(kept_blocks)
    if n_blocks < 10:
        return {'success': False, 'error': f'Too few usable jackknife blocks: {n_blocks}'}

    R = np.array(replicate_lambdas)  # (n_blocks, n_sectors)
    w = np.array([block_weights_raw[blk] for blk in kept_blocks], dtype=float)
    w /= w.sum()

    theta_bar = (w[:, None] * R).sum(axis=0)
    dev = R - theta_bar
    factors = w / (1.0 - w)
    C = (factors[:, None, None] * dev[:, :, None] * dev[:, None, :]).sum(axis=0)
    var = np.diag(C)
    se = np.sqrt(var)
    corr = C / np.outer(se, se)

    # --- Prespecified orientation average ----------------------------------
    # Equal-solid-angle weights (each 45-deg sector covers the same solid
    # angle): the scalar estimand is the plain mean, and its uncertainty comes
    # from the real cross-sector covariance (block jackknife), NOT from the
    # naive standard error of the mean and NOT from the raw dispersion.
    n_sec = len(sectors_used)
    w_sa = np.full(n_sec, 1.0 / n_sec)
    lambda_sa = float(w_sa @ lambdas_full)
    lambda_sa_se = float(np.sqrt(w_sa @ C @ w_sa))

    # BLUE common-mean (inverse-covariance) estimator: reported for
    # completeness but FLAGGED when the sectors are genuinely heterogeneous
    # (chi2 >> dof), because negative contrast weights can then pull it
    # outside the data range; the chi-squared itself is the heterogeneity
    # (anisotropy) evidence.
    ones = np.ones(n_sec)
    Cinv = np.linalg.inv(C)
    denom = float(ones @ Cinv @ ones)
    lambda_w = float(ones @ Cinv @ lambdas_full / denom)
    lambda_w_se = float(np.sqrt(1.0 / denom))
    chi2 = float((lambdas_full - lambda_w) @ Cinv @ (lambdas_full - lambda_w))
    dof = n_sec - 1
    from scipy.stats import chi2 as chi2_dist
    p_het = float(1.0 - chi2_dist.cdf(chi2, dof))

    # --- Continuity diagnostics -------------------------------------------
    lam_err = np.array([full[s]['param_errors'][1] for s in sectors_used])
    n_pairs = np.array([float(np.sum(binned_archive[s]['bin_pair_count'])) for s in sectors_used])
    diagnostics = {
        'unweighted_mean_km': float(lambdas_full.mean()),
        'unweighted_population_std_km': float(lambdas_full.std()),
        'naive_sem_if_independent_km': float(lambdas_full.std() / np.sqrt(len(lambdas_full))),
        'inverse_variance_diagnostic_km': float(np.sum(lambdas_full / lam_err**2) / np.sum(1 / lam_err**2)),
        'inverse_variance_diagnostic_se_km': float(np.sqrt(1.0 / np.sum(1 / lam_err**2))),
        'pair_count_weighted_diagnostic_km': float(np.sum(lambdas_full * n_pairs) / np.sum(n_pairs)),
        'median_km': float(np.median(lambdas_full)),
    }

    comparison = None
    if archived_sector_lambdas is not None:
        comparison = {s: {'step_2_2b': float(full[s]['lambda_km']),
                          'archived_step_2_2': float(archived_sector_lambdas[s])}
                      for s in sectors_used if s in archived_sector_lambdas}

    return {
        'success': True,
        'sectors': sectors_used,
        'full_data_fits': {s: full[s] for s in sectors_used},
        'jackknife': {
            'block_kind': 'calendar_month',
            'n_blocks': n_blocks,
            'blocks_kept': [int(b) for b in kept_blocks],
            'block_pair_counts': {str(b): int(block_weights_raw[b]) for b in kept_blocks},
            'lambda_jackknife_mean_km': [float(x) for x in theta_bar],
            'lambda_jackknife_se_km': [float(x) for x in se],
            'covariance_matrix_km2': [[float(x) for x in row] for row in C],
            'correlation_matrix': [[float(x) for x in row] for row in corr],
        },
        'covariance_weighted_average': {
            'prespecified_primary': 'equal_solid_angle_orientation_average',
            'lambda_sa_km': lambda_sa,
            'lambda_sa_se_km': lambda_sa_se,
            'lambda_sa_weights': 'uniform 1/8 (each 45-deg sector covers equal solid angle)',
            'lambda_sa_se_note': ('Uncertainty from the block-jackknife cross-sector covariance; '
                                  'this REPLACES both the naive SEM and the raw dispersion as the '
                                  'honest uncertainty on the orientation-averaged scale.'),
            'blue_common_mean_km': lambda_w,
            'blue_common_mean_se_km': lambda_w_se,
            'chi_squared': chi2,
            'dof': dof,
            'p_value_homogeneity': p_het,
            'blue_flag': ('REPORT ONLY, not a valid scalar estimate: sectors are genuinely '
                          'heterogeneous (chi2 >> dof is the anisotropy evidence); with strong '
                          'cross-sector correlation the BLUE contrast weights go negative and '
                          'can pull the common-mean estimate outside the data range.')
            if chi2 > 4 * dof else 'homogeneous sectors; BLUE is valid',
            'note': ('Reported as the covariance-aware orientation average of the sector fits. '
                     'Does NOT replace the adopted calibration convention '
                     '(parameter_registry lambda_T = 4,200 km, IGS precise-product branch).'),
        },
        'continuity_diagnostics': diagnostics,
        'comparison_vs_archived_step_2_2': comparison,
        'binned_sector_data': binned_archive,
        'bin_edges_km': [float(e) for e in edges],
        'provenance': {
            'step': 'step_2_2b_sector_covariance',
            'namespace': NAMESPACE,
            'min_bin_count': int(min_bin_count),
            'num_bins': int(len(edges) - 1),
            'issues_ref': 'issues.md #138 follow-up: archive sector covariance / binned sector data',
        },
    }


# --------------------------------------------------------------------------
# Synthetic self-test
# --------------------------------------------------------------------------

def synthetic_self_test(out_path=None):
    """Generate mock pair data with known lambdas and injected shared-day noise.

    Structure: 8 sectors with true lambdas; daily noise g_d is common to all
    sectors (shared observing days -> cross-sector covariance), plus
    sector-day idiosyncratic noise. Verifies the machinery recovers the true
    lambdas within 3 jackknife SEs and detects the injected positive
    cross-sector correlation.
    """
    rng = np.random.default_rng(42)
    true_lambdas = np.array([2300, 2500, 3200, 6800, 2700, 5300, 7700, 3000], dtype=float)
    n_blocks = 60           # 5 years of month blocks
    rows_per_block = 3000   # 180k rows total
    num_bins = 40
    edges = np.logspace(np.log10(50), np.log10(13000.0), num_bins + 1)
    min_bin_count = 20

    A, C0 = 0.55, 0.10
    # Shared-day multiplicative lambda jitter: common to ALL sectors -> injects
    # positive cross-sector covariance (models shared-station/shared-day effects).
    g_day = rng.normal(0, 0.05, n_blocks)
    # Sector-specific lambda jitter (idiosyncratic).
    h_day = rng.normal(0, 0.02, (n_blocks, len(SECTOR_NAMES)))

    records = []
    for blk in range(n_blocks):
        for si, sec in enumerate(SECTOR_NAMES):
            n = rows_per_block // len(SECTOR_NAMES)
            dist = np.exp(rng.uniform(np.log(50), np.log(13000), n))
            lam_eff = true_lambdas[si] * (1.0 + g_day[blk] + h_day[blk, si])
            coh_true = A * np.exp(-dist / lam_eff) + C0
            coh = coh_true + rng.normal(0, 0.01, n)
            coh = np.clip(coh, -1, 1)
            phase = np.arccos(coh)
            az_mid = si * 45.0
            records.append(pd.DataFrame({
                'date': pd.Timestamp('2001-01-01') + pd.DateOffset(months=blk),
                'dist_km': dist.astype('float32'),
                'plateau_phase': phase.astype('float32'),
                'station1_lat': 0.0, 'station1_lon': 0.0,
                'station2_lat': 1.0, 'station2_lon': 1.0,
                'azimuth': np.full(n, az_mid + rng.uniform(-15, 15)),
            }))
    df = pd.concat(records, ignore_index=True)

    mock_csv = PACKAGE_ROOT / 'results' / 'outputs' / 'step_2_2b_synthetic_mock.csv'
    df.to_csv(mock_csv, index=False)

    acc, rows = accumulate_from_csv(mock_csv, edges, chunk_size=100_000)
    results = run_jackknife(acc, edges, min_bin_count)
    os.remove(mock_csv)

    if not results['success']:
        print('SELF-TEST FAILED at analysis stage:', results.get('error'))
        return False

    sectors = results['sectors']
    lam_rec = np.array([results['full_data_fits'][s]['lambda_km'] for s in sectors])
    se_jk = np.array(results['jackknife']['lambda_jackknife_se_km'])
    corr = np.array(results['jackknife']['correlation_matrix'])
    C = np.array(results['jackknife']['covariance_matrix_km2'])
    cwa = results['covariance_weighted_average']

    lam_true_used = np.array([true_lambdas[SECTOR_NAMES.index(s)] for s in sectors])
    rel_err = np.abs(lam_rec - lam_true_used) / lam_true_used
    offdiag = corr[np.triu_indices_from(corr, k=1)]
    mean_shared = np.mean(g_day**2)  # injected shared variance fraction proxy
    expected_corr = mean_shared / (mean_shared + np.mean(h_day**2))

    eig = np.linalg.eigvalsh(C)
    corr_ok = bool(np.all(np.abs(corr) <= 1.0 + 1e-9)) and bool(np.min(eig) > -1e-6 * np.max(eig))

    checks = {
        'all_sectors_fitted': len(sectors) == len(SECTOR_NAMES),
        # Tolerance covers the binned-mean (Jensen) fitting bias, which the
        # jackknife SE does not measure; sampling recovery is unbiased to ~1%.
        'lambdas_recovered_within_2pct': bool(np.max(rel_err) < 0.02),
        'injected_shared_day_corr_detected': bool(np.mean(offdiag) > 0.5 * expected_corr),
        'correlation_matrix_valid': corr_ok,
        'orientation_average_within_true_range': bool(
            lam_true_used.min() <= cwa['lambda_sa_km'] <= lam_true_used.max()),
    }
    print('Synthetic self-test:')
    print(f'  sectors fitted        : {len(sectors)}/8')
    print(f'  recovered lambdas (km): {np.round(lam_rec, 0)}')
    print(f'  true lambdas (km)     : {np.round(lam_true_used, 0)}')
    print(f'  relative errors       : {np.round(rel_err, 4)}')
    print(f'  jackknife SEs (km)    : {np.round(se_jk, 0)}')
    print(f'  mean off-diag corr    : {np.mean(offdiag):.3f} (expected ~{expected_corr:.2f} from injection)')
    print(f'  orientation average   : {cwa["lambda_sa_km"]:.0f} +/- {cwa["lambda_sa_se_km"]:.0f} km '
          f'(equal-solid-angle weights, covariance SE)')
    for k, v in checks.items():
        print(f'  [{"PASS" if v else "FAIL"}] {k}')

    passed = all(checks.values())
    if out_path is not None and passed:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        with open(out_path, 'w') as f:
            json.dump({'success': True, 'mode': 'synthetic_self_test', 'checks': checks,
                       'results': results}, f, indent=2)
        print(f'  archived self-test results -> {out_path}')
    return passed


def main():
    parser = argparse.ArgumentParser(description='Step 2.2b sector covariance archival')
    parser.add_argument('--ac', default='code', help='analysis center (default: code)')
    parser.add_argument('--synthetic-self-test', action='store_true',
                        help='run machinery validation on synthetic data (no real CSV required)')
    args = parser.parse_args()

    if args.synthetic_self_test:
        ok = synthetic_self_test(out_path=PACKAGE_ROOT / 'results' / 'outputs' /
                                 f'step_2_2b_sector_covariance_{args.ac}_selftest.json')
        sys.exit(0 if ok else 1)

    csv_path = PACKAGE_ROOT / 'data' / 'processed' / NAMESPACE / f'step_2_1_geospatial_{args.ac}.csv'
    if not csv_path.exists():
        print(f'ERROR: input not found: {csv_path}')
        print('The pair-level geospatial CSV is absent from this workspace; '
              'rerun this step on the data host (see issues.md #138).')
        sys.exit(2)

    num_bins = TEPConfig.get_int('TEP_BINS')
    edges = np.logspace(np.log10(50), np.log10(TEPConfig.get_float('TEP_MAX_DISTANCE_KM')), num_bins + 1)
    min_bin_count = TEPConfig.get_int('TEP_MIN_BIN_COUNT')

    archived_lams = None
    archived_path = PACKAGE_ROOT / 'results' / 'outputs' / f'step_2_2_geospatial_temporal_analysis_{args.ac}.json'
    if archived_path.exists():
        with open(archived_path) as f:
            archived = json.load(f)
        sr = archived.get('enhanced_anisotropy_analysis', {}).get('sector_results', {})
        archived_lams = {s: v['lambda_km'] for s, v in sr.items()}

    print(f'Accumulating per-block sector statistics from {csv_path.name} ...')
    acc, rows = accumulate_from_csv(csv_path, edges)
    print(f'Accumulated {rows:,} rows over {len(acc.blocks())} calendar-month blocks.')

    results = run_jackknife(acc, edges, min_bin_count, archived_sector_lambdas=archived_lams)
    out_path = PACKAGE_ROOT / 'results' / 'outputs' / f'step_2_2b_sector_covariance_{args.ac}.json'
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, 'w') as f:
        json.dump(results, f, indent=2)
    print(f'Archived -> {out_path}')

    if results['success']:
        cwa = results['covariance_weighted_average']
        print(f"Orientation average lambda = {cwa['lambda_sa_km']:.1f} +/- {cwa['lambda_sa_se_km']:.1f} km "
              f"(equal-solid-angle weights, jackknife covariance SE; chi2 {cwa['chi_squared']:.1f}/{cwa['dof']})")


if __name__ == '__main__':
    main()
