#!/usr/bin/env python3
"""
TEP GNSS Geospatial Utilities
=============================

Shared geospatial analysis functions with endpoint-swap-invariant midpoint-chord
axial baseline orientation on WGS84 geodetic coordinates.
"""

import numpy as np
from typing import Tuple, Union

GEOMETRY_VERSION = "midpoint_chord_axial_v1"


def baseline_axis_midpoint_chord(
    lat1: Union[float, np.ndarray],
    lon1: Union[float, np.ndarray],
    lat2: Union[float, np.ndarray],
    lon2: Union[float, np.ndarray],
    antipodal_tol: float = 1e-6,
) -> Tuple[Union[float, np.ndarray], Union[float, np.ndarray], Union[bool, np.ndarray]]:
    """Symmetric unordered baseline orientation via midpoint-chord tangent projection.

    Projects the 3D chord d = r2 - r1 onto the local east/north basis (e_hat, n_hat)
    at the unit-sphere midpoint m = (r1 + r2)/|r1 + r2|. Swapping endpoints (1 <-> 2)
    negates d -> -d while leaving (m, e_hat, n_hat) invariant, so both the undirected
    axial angle in [0, 180) deg and the continuous zonal fraction q = (e^2 - n^2)/(e^2 + n^2)
    in [-1, +1] are strictly invariant under station swap.
    """
    is_scalar = (
        np.ndim(lat1) == 0 and np.ndim(lon1) == 0
        and np.ndim(lat2) == 0 and np.ndim(lon2) == 0
    )
    lat1_r = np.radians(np.asarray(lat1, dtype=np.float64))
    lon1_r = np.radians(np.asarray(lon1, dtype=np.float64))
    lat2_r = np.radians(np.asarray(lat2, dtype=np.float64))
    lon2_r = np.radians(np.asarray(lon2, dtype=np.float64))

    c1, s1 = np.cos(lat1_r), np.sin(lat1_r)
    c2, s2 = np.cos(lat2_r), np.sin(lat2_r)

    r1x, r1y, r1z = c1 * np.cos(lon1_r), c1 * np.sin(lon1_r), s1
    r2x, r2y, r2z = c2 * np.cos(lon2_r), c2 * np.sin(lon2_r), s2

    mx, my, mz = r1x + r2x, r1y + r2y, r1z + r2z
    m_norm = np.sqrt(mx * mx + my * my + mz * mz)

    dx, dy, dz = r2x - r1x, r2y - r1y, r2z - r1z
    d_norm = np.sqrt(dx * dx + dy * dy + dz * dz)

    m_xy_sq = mx * mx + my * my
    safe_m = np.where(m_norm > antipodal_tol, m_norm, 1.0)
    ux, uy, uz = mx / safe_m, my / safe_m, mz / safe_m

    degenerate = (
        (m_norm < antipodal_tol)
        | (d_norm < 1e-12)
        | (m_xy_sq < 1e-12 * safe_m * safe_m)
        | (~np.isfinite(m_norm))
        | (~np.isfinite(d_norm))
    )

    lon_m = np.arctan2(uy, ux)
    lat_m = np.arcsin(np.clip(uz, -1.0, 1.0))

    sin_lm, cos_lm = np.sin(lon_m), np.cos(lon_m)
    sin_pm, cos_pm = np.sin(lat_m), np.cos(lat_m)

    e_comp = -sin_lm * dx + cos_lm * dy
    n_comp = -sin_pm * cos_lm * dx - sin_pm * sin_lm * dy + cos_pm * dz

    en_sq = e_comp * e_comp + n_comp * n_comp
    degenerate = degenerate | (en_sq < 1e-24)
    safe_en_sq = np.where(~degenerate, en_sq, 1.0)

    axis_deg = np.degrees(np.arctan2(e_comp, n_comp)) % 180.0
    axis_deg = np.where(axis_deg >= 180.0 - 1e-12, 0.0, axis_deg)
    axis_deg = np.where(axis_deg < 1e-12, 0.0, axis_deg)
    zonal_q = (e_comp * e_comp - n_comp * n_comp) / safe_en_sq

    axis_deg = np.where(degenerate, np.nan, axis_deg)
    zonal_q = np.where(degenerate, np.nan, zonal_q)

    if is_scalar:
        return float(axis_deg), float(zonal_q), bool(degenerate)
    return axis_deg, zonal_q, degenerate


def compute_forward_azimuth(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Directed forward initial bearing from station 1 to station 2 in [0, 360) deg.

    Retained strictly for directed/navigation diagnostics; unordered baseline
    anisotropy must use ``compute_azimuth`` / ``baseline_axis_midpoint_chord``.
    """
    lat1_r, lon1_r, lat2_r, lon2_r = map(np.radians, [lat1, lon1, lat2, lon2])
    dlon = lon2_r - lon1_r
    y = np.sin(dlon) * np.cos(lat2_r)
    x = np.cos(lat1_r) * np.sin(lat2_r) - np.sin(lat1_r) * np.cos(lat2_r) * np.cos(dlon)
    return float((np.degrees(np.arctan2(y, x)) + 360.0) % 360.0)


def compute_azimuth(
    lat1: Union[float, np.ndarray],
    lon1: Union[float, np.ndarray],
    lat2: Union[float, np.ndarray],
    lon2: Union[float, np.ndarray],
) -> Union[float, np.ndarray]:
    """Endpoint-swap-invariant unordered baseline axial angle in [0, 180) degrees."""
    axis_deg, _, _ = baseline_axis_midpoint_chord(lat1, lon1, lat2, lon2)
    return axis_deg


def classify_ew_ns(azimuth: Union[float, np.ndarray]) -> Union[str, np.ndarray]:
    """Classify baseline orientation as East-West or North-South (modulo 180 deg)."""
    if isinstance(azimuth, (int, float, np.floating)):
        ax = float(azimuth) % 180.0
        return 'EW' if (45.0 <= ax <= 135.0) else 'NS'
    ax = np.asarray(azimuth, dtype=np.float64) % 180.0
    return np.where((ax >= 45.0) & (ax <= 135.0), 'EW', 'NS')


def compute_great_circle_distance(
    lat1: Union[float, np.ndarray],
    lon1: Union[float, np.ndarray],
    lat2: Union[float, np.ndarray],
    lon2: Union[float, np.ndarray],
) -> Union[float, np.ndarray]:
    """Compute great-circle distance between two points in kilometres using Haversine."""
    lat1_r, lon1_r, lat2_r, lon2_r = map(np.radians, [lat1, lon1, lat2, lon2])
    dlat = lat2_r - lat1_r
    dlon = lon2_r - lon1_r
    a = np.sin(dlat / 2.0) ** 2 + np.cos(lat1_r) * np.cos(lat2_r) * np.sin(dlon / 2.0) ** 2
    c = 2.0 * np.arcsin(np.sqrt(np.clip(a, 0.0, 1.0)))
    return 6371.0 * c


def classify_directional_sector(
    azimuth: Union[float, np.ndarray],
    n_sectors: int = 8,
) -> Union[str, np.ndarray]:
    """Classify baseline orientation into symmetric undirected axial sectors.

    Because unordered station correlators satisfy C(A, B) == C(B, A), opposite
    compass bearings represent the exact same physical axis (N===S, NE===SW,
    E===W, SE===NW). When ``n_sectors == 8``, angles in [0, 180) map cleanly onto
    the four canonical axial bins ('N', 'NE', 'E', 'SE') while preserving 8-sector
    input compatibility for angles supplied in [0, 360).
    """
    if n_sectors == 4:
        sector_names = ['NS', 'NE_SW', 'EW', 'NW_SE']
        sector_size = 45.0
        ax = (np.asarray(azimuth) % 180.0 + sector_size / 2.0) % 180.0
        idx = (ax // sector_size).astype(int)
        if np.ndim(azimuth) == 0:
            return sector_names[int(idx)]
        return np.array([sector_names[i] for i in idx])
    if n_sectors == 8:
        sector_names = ['N', 'NE', 'E', 'SE', 'S', 'SW', 'W', 'NW']
        sector_size = 45.0
        adjusted_azimuth = (np.asarray(azimuth) + sector_size / 2.0) % 360.0
        sector_idx = (adjusted_azimuth // sector_size).astype(int)
        if np.ndim(azimuth) == 0:
            return sector_names[int(sector_idx)]
        return np.array([sector_names[i] for i in sector_idx])
    sector_size = 360.0 / n_sectors
    adjusted_azimuth = (np.asarray(azimuth) + sector_size / 2.0) % 360.0
    sector_idx = (adjusted_azimuth // sector_size).astype(int)
    return int(sector_idx) if np.ndim(azimuth) == 0 else sector_idx
