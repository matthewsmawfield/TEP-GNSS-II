#!/usr/bin/env python3
"""
Step 2.12: Primary-Atomic vs. Quartz CODE Orbital-Velocity Stratification Control
=================================================================================

Uses Paper 40 (B40-TEP-QTZ)'s tier-resolved site-log oscillator ledger and 3-year
(2023-2025, 1,096 days) CODE final 300 s clock archive to stratify Paper 2's
Hann-windowed cross-spectral phase-alignment EW/NS orbital-velocity correlation
strictly by physical oscillator tier:

  - ALL             : all classified station pairs
  - PRIMARY_ATOMIC  : strictly clean Tier 3/4 H-maser / Cs / UTC pairs (zero Rb-VCXO, zero quartz)
  - RUBIDIUM_VCXO   : Tier 2 hybrid rubidium-disciplined quartz-VCXO pairs
  - QUARTZ_QUARTZ   : strictly Tier 1 quartz-disciplined receiver pairs
  - MIXED           : cross-tier pairs

Evaluates both the full TEP frequency band [10, 500 uHz] and the diurnal/semidiurnal-free
sub-diurnal band [35, 500 uHz] (periods 33 min - 7.9 h, excising 1-2 cpd solar S1/S2
and lunar O1/M2 local-time/VTEC harmonics) using Paper 2's Hann-windowed circular-mean
phase-alignment estimator cos(arg Z_ij) = Re(Z_ij) / |Z_ij|, alongside 8-bin coarse
distance-matched (500-5,000 km) reweighting and per-bin occupancy diagnostics.
"""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path

import numpy as np
from scipy import stats
from scipy.optimize import curve_fit

REPO_ROOT = Path(__file__).resolve().parents[2]
QTZ_ROOT = REPO_ROOT.parent / "TEP-QTZ"
CLOCKS_DIR = QTZ_ROOT / "data" / "processed" / "clocks"
LEDGER_PATH = QTZ_ROOT / "data" / "processed" / "oscillator_ledger.json"
POS_PATH = QTZ_ROOT / "data" / "processed" / "station_positions.json"
OUT_JSON = REPO_ROOT / "results" / "outputs" / "step_2_12_atomic_vs_quartz_orbital_control.json"

R_EARTH_KM = 6371.0
DT_SEC = 300.0
N_EPOCHS = 288

BANDS_UHZ = {
    "full_10_500_uHz": (10.0, 500.0),
    "subdiurnal_35_500_uHz": (35.0, 500.0),
}

# Distance binning: 25-bin full-range exponential fit + 8 coarse bins in 500-5000 km for sparse SH atomic pairs
EXP_EDGES_KM = np.geomspace(100.0, 13000.0, 26)
DM_EDGES_KM = np.geomspace(500.0, 5000.0, 9)
MIN_BIN_PAIRS = 40


def load_station_metadata() -> tuple[dict, dict]:
    ledger = json.loads(LEDGER_PATH.read_text())
    pos_raw = json.loads(POS_PATH.read_text())
    positions = {}
    for sta, yrs in pos_raw.items():
        lats, lons = [], []
        for ydata in yrs.values():
            if isinstance(ydata, dict) and "lat_deg" in ydata and "lon_deg" in ydata:
                lats.append(float(ydata["lat_deg"]))
                lons.append(float(ydata["lon_deg"]))
        if lats:
            positions[sta] = (float(np.mean(lats)), float(np.mean(lons)))
    return ledger, positions


def classify_station_tier_on_day(ledger: dict, sta: str, ordinal_day: int) -> int | None:
    """Return 1 for PRIMARY_ATOMIC (Tier 3/4), 2 for RUBIDIUM_VCXO (Tier 2), 0 for QUARTZ (Tier 1)."""
    rec = ledger.get(sta)
    if not rec:
        return None
    for iv in rec.get("intervals", []):
        s = iv.get("start")
        e = iv.get("end")
        if (s is None or ordinal_day >= s) and (e is None or ordinal_day <= e):
            tier = str(iv.get("tier", "")).upper()
            if tier in ("TIER3_CAVITY_ATOMIC", "TIER4_UTC_ENSEMBLE"):
                return 1
            if tier == "TIER2_RUBIDIUM_VCXO":
                return 2
            if tier == "TIER1_QUARTZ":
                return 0
            return None
    return None


def pair_geometry(lat1: np.ndarray, lon1: np.ndarray, lat2: np.ndarray, lon2: np.ndarray):
    """Vectorized great-circle distance (km) and azimuth angle (deg from N)."""
    p1 = np.deg2rad(lat1)
    p2 = np.deg2rad(lat2)
    dp = p2 - p1
    dl = np.deg2rad(lon2 - lon1)
    a = np.sin(dp / 2.0) ** 2 + np.cos(p1) * np.cos(p2) * np.sin(dl / 2.0) ** 2
    dist_km = 2.0 * R_EARTH_KM * np.arcsin(np.sqrt(np.clip(a, 0.0, 1.0)))
    y = np.sin(dl) * np.cos(p2)
    x = np.cos(p1) * np.sin(p2) - np.sin(p1) * np.cos(p2) * np.cos(dl)
    az_deg = np.rad2deg(np.arctan2(y, x)) % 180.0
    is_ew = (az_deg >= 45.0) & (az_deg <= 135.0)
    return dist_km, is_ew


def earth_orbital_speed_km_s(doy: np.ndarray) -> np.ndarray:
    """Exact Keplerian Earth heliocentric orbital speed (km/s) vs day-of-year (perihelion ~ Jan 3.5)."""
    e = 0.0167086
    v_mean = 29.7847
    M = 2.0 * np.pi * (doy - 3.5) / 365.25
    nu = M + 2.0 * e * np.sin(M) + 1.25 * e**2 * np.sin(2.0 * M)
    return v_mean * np.sqrt((1.0 + 2.0 * e * np.cos(nu) + e**2) / (1.0 - e**2))


def fit_exp_lambda(dist_centers: np.ndarray, coh_means: np.ndarray, counts: np.ndarray) -> float:
    mask = (counts >= MIN_BIN_PAIRS) & np.isfinite(coh_means)
    if np.sum(mask) < 5:
        return np.nan
    x = dist_centers[mask]
    y = coh_means[mask]
    w = np.sqrt(counts[mask].astype(float))
    try:
        popt, _ = curve_fit(
            lambda d, a, lam, b: a * np.exp(-d / lam) + b,
            x,
            y,
            p0=[0.3, 3000.0, 0.0],
            sigma=1.0 / w,
            bounds=([0.0, 100.0, -1.0], [2.0, 30000.0, 1.0]),
            maxfev=2000,
        )
        return float(popt[1])
    except Exception:
        return np.nan


def circular_shift_p(x: np.ndarray, y: np.ndarray) -> dict:
    mask = np.isfinite(x) & np.isfinite(y)
    xv, yv = x[mask], y[mask]
    n = len(xv)
    if n < 10:
        return {"n_bins": int(n), "r": None, "p_parametric_two_sided": None, "p_circ_shift_directional": None, "p_circ_shift_two_sided": None}
    r_obs, p_nom = stats.pearsonr(xv, yv)
    shifts = np.array([stats.pearsonr(xv, np.roll(yv, k))[0] for k in range(n)])
    p_circ_dir = float(np.mean(shifts <= r_obs))
    p_circ_2s = float(np.mean(np.abs(shifts) >= abs(r_obs)))
    dec_r, dec_p = [], []
    for offset in range(3):
        sub_x, sub_y = xv[offset::3], yv[offset::3]
        if len(sub_x) >= 6:
            rs, ps = stats.pearsonr(sub_x, sub_y)
            dec_r.append(round(float(rs), 4))
            dec_p.append(round(float(ps), 6))
    return {
        "n_bins": int(n),
        "r": round(float(r_obs), 4),
        "p_parametric_two_sided": round(float(p_nom), 6),
        "p_circ_shift_directional": round(p_circ_dir, 4),
        "p_circ_shift_two_sided": round(p_circ_2s, 4),
        "decimated_30d_r": dec_r,
        "decimated_30d_p": dec_p,
    }


def main():
    print("Loading oscillator ledger and station positions from TEP-QTZ...")
    ledger, positions = load_station_metadata()
    print(f"  Ledger stations: {len(ledger)} | Positioned stations: {len(positions)}")

    day_files: dict[tuple[int, int], list[tuple[str, Path]]] = {}
    for f in CLOCKS_DIR.glob("*.npz"):
        parts = f.stem.split("_")
        if len(parts) != 2 or parts[0] not in positions:
            continue
        yr_doy = parts[1].split("-")
        if len(yr_doy) != 2:
            continue
        day_files.setdefault((int(yr_doy[0]), int(yr_doy[1])), []).append((parts[0], f))

    all_days = sorted(day_files.keys())
    print(f"  Found {len(all_days)} days spanning {all_days[0]} to {all_days[-1]}")

    freqs_uhz = np.fft.rfftfreq(N_EPOCHS, d=DT_SEC) * 1e6
    band_masks = {
        bname: (freqs_uhz >= f_lo) & (freqs_uhz <= f_hi)
        for bname, (f_lo, f_hi) in BANDS_UHZ.items()
    }
    t_idx = np.arange(N_EPOCHS, dtype=float)
    t_idx = (t_idx - t_idx.mean()) / t_idx.std()
    hann = np.hanning(N_EPOCHS)

    win_centers = np.arange(15, 355, 10, dtype=float)
    n_win = len(win_centers)
    n_exp = len(EXP_EDGES_KM) - 1
    exp_centers = np.sqrt(EXP_EDGES_KM[:-1] * EXP_EDGES_KM[1:])
    n_dm = len(DM_EDGES_KM) - 1

    strata = ["ALL", "PRIMARY_ATOMIC", "QUARTZ_QUARTZ", "RUBIDIUM_VCXO", "MIXED"]
    hemis = ["GLOBAL", "SOUTHERN", "NORTHERN"]

    exp_sum = {b: {(s, h): np.zeros((2, n_win, n_exp), dtype=np.float64) for s in strata for h in hemis} for b in BANDS_UHZ}
    exp_cnt = {(s, h): np.zeros((2, n_win, n_exp), dtype=np.int64) for s in strata for h in hemis}
    dm_sum = {b: {(s, h): np.zeros((2, n_win, n_dm), dtype=np.float64) for s in strata for h in hemis} for b in BANDS_UHZ}
    dm_cnt = {(s, h): np.zeros((2, n_win, n_dm), dtype=np.int64) for s in strata for h in hemis}

    total_pairs_processed = {s: 0 for s in strata}
    days_used = 0

    for idx_day, (yr, doy) in enumerate(all_days):
        ord_day = date(yr, 1, 1).toordinal() + (doy - 1)
        w_hits = np.where(np.abs(((doy - win_centers + 182.5) % 365.0) - 182.5) <= 15.0)[0]
        if len(w_hits) == 0:
            continue

        cls_list, lat_list, lon_list = [], [], []
        spec_by_band = {b: [] for b in BANDS_UHZ}

        for sta, fpath in day_files[(yr, doy)]:
            tier_code = classify_station_tier_on_day(ledger, sta, ord_day)
            if tier_code is None:
                continue
            try:
                y = np.load(fpath)["clock_bias_ns"].astype(np.float64)
                if len(y) != N_EPOCHS or not np.all(np.isfinite(y)):
                    continue
                slope = np.dot(t_idx, y - y.mean()) / N_EPOCHS
                y_det = (y - y.mean()) - slope * t_idx
                if np.std(y_det) < 1e-12:
                    continue
                # Paper 2 Step 2.0 protocol: Hann-windowed Welch CSD (nperseg=288, detrend='constant')
                y_win = y_det * hann
                y_win -= y_win.mean()
                F_all = np.fft.rfft(y_win)
                norms_ok = True
                f_slices = {}
                for bname, bmask in band_masks.items():
                    Fb = F_all[bmask]
                    nb = np.linalg.norm(Fb)
                    if nb <= 0 or not np.isfinite(nb):
                        norms_ok = False
                        break
                    # Scale-invariant pre-normalization prevents float64 matmul overflow while preserving arg(Z_ij) identically
                    f_slices[bname] = Fb / nb
                if not norms_ok:
                    continue
                for bname in BANDS_UHZ:
                    spec_by_band[bname].append(f_slices[bname])
                cls_list.append(tier_code)
                lat, lon = positions[sta]
                lat_list.append(lat)
                lon_list.append(lon)
            except Exception:
                continue

        m = len(cls_list)
        if m < 20:
            continue
        days_used += 1

        iu, ju = np.triu_indices(m, k=1)
        coh_by_band = {}
        for bname in BANDS_UHZ:
            S = np.vstack(spec_by_band[bname])
            Sr = np.ascontiguousarray(S.real)
            Si = np.ascontiguousarray(S.imag)
            with np.errstate(all="ignore"):
                Zr = Sr @ Sr.T + Si @ Si.T
                Zi = Si @ Sr.T - Sr @ Si.T
            Za = np.hypot(Zr, Zi)
            # Paper 2 Step 2.0/2.2 phase-alignment observable: cos(arg(sum_f P_ij(f))) = Re(Z_ij) / |Z_ij|
            coh_by_band[bname] = np.where(Za[iu, ju] > 0, Zr[iu, ju] / Za[iu, ju], 0.0)

        cls_arr = np.array(cls_list, dtype=np.int8)
        lat_arr = np.array(lat_list, dtype=np.float64)
        lon_arr = np.array(lon_list, dtype=np.float64)

        dist_km, is_ew = pair_geometry(lat_arr[iu], lon_arr[iu], lat_arr[ju], lon_arr[ju])
        exp_bin = np.searchsorted(EXP_EDGES_KM, dist_km) - 1
        valid_exp = (exp_bin >= 0) & (exp_bin < n_exp)
        in_500_5000 = (dist_km >= 500.0) & (dist_km <= 5000.0)
        dm_bin = np.clip(np.searchsorted(DM_EDGES_KM, dist_km) - 1, 0, n_dm - 1)

        c1, c2 = cls_arr[iu], cls_arr[ju]
        s_masks = {
            "ALL": np.ones_like(c1, dtype=bool),
            "PRIMARY_ATOMIC": (c1 == 1) & (c2 == 1),
            "QUARTZ_QUARTZ": (c1 == 0) & (c2 == 0),
            "RUBIDIUM_VCXO": (c1 == 2) & (c2 == 2),
            "MIXED": (c1 != c2),
        }
        h_masks = {
            "GLOBAL": np.ones_like(c1, dtype=bool),
            "SOUTHERN": (lat_arr[iu] < 0.0) & (lat_arr[ju] < 0.0),
            "NORTHERN": (lat_arr[iu] > 0.0) & (lat_arr[ju] > 0.0),
        }

        for s_name, sm in s_masks.items():
            total_pairs_processed[s_name] += int(np.sum(sm))
            for h_name, hm in h_masks.items():
                base_m = sm & hm
                if not np.any(base_m):
                    continue
                for d_idx, dm_dir in ((0, is_ew), (1, ~is_ew)):
                    m_exp = base_m & dm_dir & valid_exp
                    if np.any(m_exp):
                        b_idx = exp_bin[m_exp]
                        b_cnt = np.bincount(b_idx, minlength=n_exp)
                        for w in w_hits:
                            exp_cnt[(s_name, h_name)][d_idx, w] += b_cnt
                        for bname in BANDS_UHZ:
                            b_sum = np.bincount(b_idx, weights=coh_by_band[bname][m_exp], minlength=n_exp)
                            for w in w_hits:
                                exp_sum[bname][(s_name, h_name)][d_idx, w] += b_sum

                    m_dm = base_m & dm_dir & in_500_5000
                    if np.any(m_dm):
                        db_idx = dm_bin[m_dm]
                        db_cnt = np.bincount(db_idx, minlength=n_dm)
                        for w in w_hits:
                            dm_cnt[(s_name, h_name)][d_idx, w] += db_cnt
                        for bname in BANDS_UHZ:
                            db_sum = np.bincount(db_idx, weights=coh_by_band[bname][m_dm], minlength=n_dm)
                            for w in w_hits:
                                dm_sum[bname][(s_name, h_name)][d_idx, w] += db_sum

        if (idx_day + 1) % 250 == 0 or (idx_day + 1) == len(all_days):
            print(f"  Processed {idx_day + 1}/{len(all_days)} days (PRIMARY_ATOMIC pairs={total_pairs_processed['PRIMARY_ATOMIC']:,})")

    v_orb = earth_orbital_speed_km_s(win_centers)

    results = {
        "metadata": {
            "cohort": "CODE final 300s clock products (2023-2025, TEP-QTZ tier-resolved archive)",
            "estimator": "Paper 2 Step 2.0/2.2 Hann-windowed circular-mean phase alignment cos(arg Z_ij) = Re(Z_ij)/|Z_ij|",
            "days_used": days_used,
            "bands_uHz": {k: list(v) for k, v in BANDS_UHZ.items()},
            "dm_bin_edges_km": [round(float(x), 1) for x in DM_EDGES_KM],
            "total_pairs_processed": total_pairs_processed,
            "n_folded_windows": n_win,
            "window_centers_doy": win_centers.tolist(),
            "v_orb_km_s": [round(float(v), 5) for v in v_orb],
        },
        "bands": {},
    }

    for bname in BANDS_UHZ:
        print(f"\n=== BAND: {bname} ===")
        results["bands"][bname] = {}
        for s_name in strata:
            results["bands"][bname][s_name] = {}
            for h_name in hemis:
                lam_ew = np.full(n_win, np.nan)
                lam_ns = np.full(n_win, np.nan)
                for w in range(n_win):
                    cew_e = exp_cnt[(s_name, h_name)][0, w]
                    cns_e = exp_cnt[(s_name, h_name)][1, w]
                    with np.errstate(divide="ignore", invalid="ignore"):
                        mew_e = np.where(cew_e > 0, exp_sum[bname][(s_name, h_name)][0, w] / cew_e, np.nan)
                        mns_e = np.where(cns_e > 0, exp_sum[bname][(s_name, h_name)][1, w] / cns_e, np.nan)
                    lam_ew[w] = fit_exp_lambda(exp_centers, mew_e, cew_e)
                    lam_ns[w] = fit_exp_lambda(exp_centers, mns_e, cns_e)
                ratio = lam_ew / lam_ns

                cew_d = dm_cnt[(s_name, h_name)][0]
                cns_d = dm_cnt[(s_name, h_name)][1]
                sew_d = dm_sum[bname][(s_name, h_name)][0]
                sns_d = dm_sum[bname][(s_name, h_name)][1]

                mf_ew = np.where(cew_d.sum(axis=1) > 0, sew_d.sum(axis=1) / np.maximum(cew_d.sum(axis=1), 1), np.nan)
                mf_ns = np.where(cns_d.sum(axis=1) > 0, sns_d.sum(axis=1) / np.maximum(cns_d.sum(axis=1), 1), np.nan)
                mf_diff = mf_ew - mf_ns

                dm_diff = np.full(n_win, np.nan)
                occ_bins = []
                for w in range(n_win):
                    ok = (cew_d[w] >= 10) & (cns_d[w] >= 10)
                    occ_bins.append(int(np.sum(ok)))
                    if np.sum(ok) >= 2:
                        mew = sew_d[w, ok] / cew_d[w, ok]
                        mns = sns_d[w, ok] / cns_d[w, ok]
                        wb = (cew_d[w, ok] * cns_d[w, ok]) / (cew_d[w, ok] + cns_d[w, ok])
                        dm_diff[w] = float(np.sum(wb * (mew - mns)) / np.sum(wb))

                res_ratio = circular_shift_p(v_orb, ratio)
                res_mf = circular_shift_p(v_orb, mf_diff)
                res_dm = circular_shift_p(v_orb, dm_diff)

                results["bands"][bname][s_name][h_name] = {
                    "mean_lambda_ew_km": round(float(np.nanmean(lam_ew)), 1) if np.any(np.isfinite(lam_ew)) else None,
                    "mean_lambda_ns_km": round(float(np.nanmean(lam_ns)), 1) if np.any(np.isfinite(lam_ns)) else None,
                    "mean_ew_ns_ratio": round(float(np.nanmean(ratio)), 3) if np.any(np.isfinite(ratio)) else None,
                    "ew_ns_ratio_vs_vorb": res_ratio,
                    "model_free_ew_minus_ns_vs_vorb": res_mf,
                    "distance_matched_ew_minus_ns_vs_vorb": res_dm,
                    "mean_mf_ew": round(float(np.nanmean(mf_ew)), 5) if np.any(np.isfinite(mf_ew)) else None,
                    "mean_mf_ns": round(float(np.nanmean(mf_ns)), 5) if np.any(np.isfinite(mf_ns)) else None,
                    "mean_mf_ew_minus_ns": round(float(np.nanmean(mf_diff)), 5) if np.any(np.isfinite(mf_diff)) else None,
                    "mean_dm_ew_minus_ns": round(float(np.nanmean(dm_diff)), 5) if np.any(np.isfinite(dm_diff)) else None,
                    "median_occupied_dm_bins_of_8": float(np.median(occ_bins)),
                }
                if s_name in ("ALL", "PRIMARY_ATOMIC", "QUARTZ_QUARTZ"):
                    r_rec = results["bands"][bname][s_name][h_name]
                    print(
                        f"  {s_name:14s} | {h_name:8s} | <MF>={str(r_rec['mean_mf_ew_minus_ns']):8s} (r={str(res_mf['r']):7s}) | "
                        f"<DM>={str(r_rec['mean_dm_ew_minus_ns']):8s} (r={str(res_dm['r']):7s}, bins={r_rec['median_occupied_dm_bins_of_8']}/8)"
                    )

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(results, indent=2))
    print(f"\nSaved: {OUT_JSON}")


if __name__ == "__main__":
    main()
