# Global Time Echoes: 25-Year Analysis of CODE Precise Clock Products
**Matthew Lukin Smawfield**
Version: v0.25 (Cairo)
First published: 3 November 2025 · Last updated: 31 December 2026
DOI: 10.5281/zenodo.17517141

---

## Abstract

Analysis of 25.3 years of global GNSS timing data (165.2 million station-pair observations) documents persistent velocity-dependent correlations across global GNSS clock networks (comprising atomic frequency standards and quartz-disciplined receivers; Paper 40, B40-TEP-QTZ). Critically, this work proposes that standard GNSS processing algorithms, designed to remove energetic (common-mode) errors via datum constraints, inadvertently preserve the subtle, geometry-dependent (differential) correlations that are the focus of this work.

Building on the multi-centre study's validation (R²=0.92-0.97 between CODE, IGS, ESA), the extended temporal baseline confirms long-baseline recovery and enables investigation of long-period geophysical phenomena inaccessible in shorter baselines.

The analysis examines seven signatures and controls.

(1) Spatial anisotropy persists with EW>NS (global EW/NS ratio=2.16, strength=1.981 ± 0.23 resampling SE, integrated 25.3-year aggregate).

(2) The folded 34-bin seasonal anisotropy ratio tracks Earth's orbital velocity (GLOBAL r = −0.888, 95% CI (Fisher z) [−0.94, −0.79], ≈19% annual geometric ratio modulation). Separating the deterministic Keplerian predictor from window-overlap and estimation noise yields strictly non-overlapping 30-day decimated subset correlations r = −0.930, −0.867, −0.857 with two-sided p = 1.19×10⁻⁵ to 7.51×10⁻⁴ [3.37–4.38σ], exact 30-day boxcar window-overlap Bartlett Neff = 34/3 = 11.33 giving parametric two-sided p = 2.00×10⁻⁴ [3.72σ] and exact 365-day indicator-projection MC p₂s = 1.5×10⁻⁵ [4.33σ; directional p = 5.0×10⁻⁶, 4.42σ]. The regression-residual Bartlett correction used in Paper 14, at observed ρ₁(ε) = 0.6672 [matching the theoretical 2/3 window overlap], gives unfloored Neff,resid = 6.79, parametric p₂s = 0.0091 / directional p = 0.0046 [2.61σ], and residual-matched AR(1) MC p₂s = 6.5×10⁻⁵ [3.99σ; directional p = 4.0×10⁻⁵, 3.94σ].

Under conditional single-cycle phase-only nulls that grant the existence and 84.3% amplitude of the annual wave a priori—where raw-series Bartlett Neff = 1.96 ≤ 2—GLOBAL FFT phase randomization gives two-sided p = 0.160 / directional p = 0.080 and IAAFT gives directional p = 0.051, while all three Southern Hemisphere strata—S at r = −0.792, S_Quiet at r = −0.775, and S_Storm at r = −0.667—lock to perihelion anti-phase within 0.32–0.85° [pphase = 0.0018–0.0047] and hit the exact 1/34 = 0.0294 circular-shift directional resolution floor with IAAFT directional p = 0.026–0.030. Hann-windowed oscillator-tier and subdiurnal band controls across 44.34 million 2023–2025 CODE pairs (Step 2.12; Paper 40, B40-TEP-QTZ) further verify positive static distance-matched EW>NS anisotropy on pure Tier 3/4 H-maser/Cs/UTC pairs ($\langle\Delta C_{\rm DM}\rangle = +0.0104$ in $[10, 500]\,\mu\text{Hz}$, rising to $+0.0260$ once 1–2 cpd harmonics are excised in $[35, 500]\,\mu\text{Hz}$), trace their full-band perihelion peak ($r = +0.853$) to diurnal/semidiurnal harmonics, and recover in-phase Northern and Southern subdiurnal $[35, 500]\,\mu\text{Hz}$ perihelion-trough modulation across both the global network (distance-matched $r = -0.849$ Global, $-0.888$ Southern, $-0.607$ Northern) and pure Tier 1 quartz pairs (distance-matched $r = -0.734$ Global, $-0.811$ Southern, exact circular-shift directional $p = 0.0294$).

(3) A multi-resolution full-sky directional search down to 1° resolution recovers a descriptive annual-phase direction at RA=6°, Dec=+4° (scan r=+0.7465 vs. zero-free-parameter fixed aphelion-tangent r=+0.7377, top 0.04% of grid directions on the folded seasonal curve; full-sky look-elsewhere FFT surrogate p=0.88) coincident with Earth's orbital velocity tangent at aphelion (~6°), excluding the Solar Apex template (r=+0.006, R²=0.003%) while the physical 369.82 km/s CMB-dipole template is weak and anti-phase (r=−0.257, R²=6.6%). On the magnitude channel (Step 2.10), the a-priori $|\mathbf{v}_{\rm CMB} + \mathbf{v}_{\rm orb}(t)|$ template improves GLOBAL in-sample AIC by ΔAIC = −8.40 (r = −0.914) over $|\mathbf{v}_{\rm orb}(t)|$, but fails hemispheric replication (Southern hemisphere strongly favours pure heliocentric orbital speed by ΔAIC = +8.25 and lower held-out CV RMSE 0.353 vs 0.369; Northern hemisphere Mcmb r = +0.263, unconstrained-λ Mv r = +0.246, §3.2.4) and is non-unique in direction (rank 206/2,376) and speed, so it is reported as an exploratory GLOBAL seasonal-phase cue rather than a CMB-frame identification.

(4) Planetary-alignment control tests across 47 eligible JPL outer-planet oppositions (2000–2024) find no zero-lag ±15-day mean-coherence pulse excess under estimator- and season-matched controls (ratio 1.07× vs 155 uniform random dates, p = 0.43; exact same-DOY calendar twins p = 0.69; matched free-centre Gaussian diagnostic p = 0.41); GM/r² and GM/r³ amplitude scalings are also null (all p > 0.5), consistent with GNSS datum absorption of common-mode static potentials. The archived 156-window free-centre scan yielded 56 nominal ≥2σ fits from 128 completed fits; replay with the interior initialization now in Step 2.2 completes all 156 fits and yields 68 nominal ≥2σ outputs. Both are estimator diagnostics on the seasonal curve, not event-locked detections.

(5) The data show preliminary coupling to 18.6-year lunar nutation (R²=0.652 exact circular-mean phase, 0.592 pair-weighted bins, over 1.36 cycles; F-test p=0.0086, permutation p=0.0010, single-cycle-dominated). A separate semiannual coherence component appears at 182.625 days (R²=0.926, F-test p=8.1×10⁻⁶, 100,000-shuffle bin-mean permutation p=0.00013 across the complete unfiltered 165,189,605-pair record; decisively favoured over the 175.7-day GPS draconitic/2 harmonic at R²=0.359, p=0.133, with an 8.74× daily forced-sinusoid variance ratio and 8.75× weighted Lomb–Scargle power ratio).

(6) The collective network covariance score (0.582) falls within the multi-centre range.

(7) Null results for solar rotation (27-day) and lunar standstill are consistent with selectivity for orbital-gravitational phenomena over surface features.

The 19% modulation describes changes in the geometric shape of the correlation field (ratio of spatial correlation lengths), not clock frequency variations; individual clock-rate effects remain at standard GR-modelled fractional-frequency levels.

On the held-out MGEX product the distance-structured coherence replicates (λ = 1,925 ± 123 km, R² = 0.731); the longitude-matched scale-ratio channel couples to projected orbital velocity (r = −0.623, p = 0.010), and the model-free PA difference reaches r = −0.881, p = 6.6×10⁻⁶. Distance-matched anisotropy (p = 0.132), scale-ratio anisotropy (p = 0.198), and monthly isotropic-scale modulation (p = 0.647) remain non-decisive. In-sample, a free-phase annual sinusoid is preferred over the velocity template (ΔAIC = 11.2); the signature is therefore reported as an annual modulation phased near the apsides.

Observed patterns are compatible with key TEP expectations: the recovered spatial correlation length (azimuth-averaged isotropic exponential $\lambda = 3,210 \pm 389$ km, with cross-sector directional dispersion $\bar{\lambda}_T = 4,201 \pm 1,967$ km across eight azimuthal sectors) lies within the pre-specified 1,000–10,000 km search window (Paper 0 §10.E); across products the fitted scale is conditioned by clock-product construction and estimator settings (reported product-level values ~1.0–4.8×10$^3$ km; MGEX $\lambda = 1,925 \pm 123$ km, Paper 14), with the same band-ordered profile recovered in each product and consistent with the geometric saturation radius $R_T(M_\oplus) \approx 4,146$ km calibrated on this scale (Paper 6). Model discrimination is primarily established through kernel-form selection (Gaussian and squared-exponential kernels preferred by AIC/BIC with $R^2 = 0.965$, exponential $\Delta$AIC = 12.8 and $R^2 = 0.945$, strongly ruling out scale-free power-law forms with $\Delta$AIC > 30), velocity-dependent anisotropy ($r = -0.888$), and geometric alignment (EW/NS = 2.16). The absence of GM/r² scaling is physically consistent with the datum-projection mechanism in which common-mode components are absorbed by GNSS estimation while differential geometric structure is transmitted (validated via synthetic signal injection and product-conditioned forward kernels in Paper 1, raw-RINEX pseudorange controls in Paper 3, and multi-GNSS MGEX product-error kernels in Paper 14). Raw carrier-phase analysis, separately processed per-constellation solutions, and independent external replication represent the critical next steps.

The empirically derived spatial correlation length $\lambda_T$ (the Temporal Topology covariance scale) is a GNSS-sector covariance scale obtained after environmental projection and processing transfer. It is not the screening operator $\mathcal{S}_\Sigma(\mathcal{E})$ itself and should not be identified numerically with response coefficients from other TEP channels. In the near-Earth environment, this correlation length acts as the macroscopic geometric proxy for the continuous saturation of Temporal Topology, anchoring the differential clock correlations without committing to specific subatomic microphysics.

The primary result is 25.3-year aggregate consistency of distance-structured covariance
and EW/NS anisotropy. The in-ecliptic orbital-phase direction, planetary event response, and
nutation couplings are secondary covariance-structure signatures requiring
held-out replication.

†Smawfield, M. L. (2025). Global Time Echoes: Distance-Structured Correlations in GNSS Clocks. Zenodo. https://doi.org/10.5281/zenodo.17127229

## Executive Summary

This study extends the first empirical TEP investigation—a multi-centre validation spanning CODE, IGS, and ESA ([Smawfield, 2025†](https://mlsmawfield.com/tep/gnss-i/))—to a 25.3-year temporal baseline. All core signatures reported in that study (anisotropy, orbital coupling, event responses) are re-observed here, with added sensitivity to long-period dynamics.

#### What's New in This Paper

**Carried over from Paper 1 (multi-centre study):**

- Distance-structured correlations

- EW > NS anisotropy

- Annual orbital-velocity coupling

- Initial planetary-event responses

- Chandler-wobble hints

- Collective network dynamics (network covariance score, termed "mesh dance" in Paper 1, extended to 25 years)

- Cross-centre agreement (CODE/IGS/ESA)

**New in this CODE-only, 25.3-year analysis:**

- **In-ecliptic orbital-phase direction**—characterized via multi-resolution sky search (79,330 tested directions across four resolutions, 65,341 at 1°), peaking at RA=6°, Dec=+4° (r=+0.7465; fixed aphelion-tangent r=+0.7377; full-sky LEE FFT surrogate p=0.88) ~6° from Earth's aphelion-velocity tangent; the Solar-Apex template is null (r=+0.006), while the physical 369.82 km/s CMB-dipole template is weak (r=−0.257) and the GLOBAL-only Step 2.10 CMB net-speed ΔAIC=−8.40 does not replicate across hemispheres (Southern hemisphere prefers pure orbital speed by ΔAIC=+8.25)

- Long-baseline stability confirmed across a 25.3-year baseline

- Long-period geophysical coupling (18.6-year lunar nutation: R² = 0.652 exact-phase, 0.592 pair-weighted bins; 1.36 cycles observed—cycle-limited, detection priced by phase-permutation null p = 0.0010)

- Estimator- and season-matched outer-planet opposition control suite (47 eligible JPL oppositions vs 155 uniform random dates, p = 0.43, and 1,141 same-DOY calendar twins, p = 0.69 — ruling out narrow zero-lag static-potential pulses and confirming GNSS datum-projection selectivity)

- Phase-coherent 25.3-year orbital-velocity tracking (GLOBAL r = −0.888; strictly non-overlapping 30-day subsets r = −0.930, −0.867, −0.857, p = 1.19×10⁻⁵ to 7.51×10⁻⁴ [3.37–4.38σ]; exact 30-day boxcar window-overlap Neff = 11.33, parametric p = 2.00×10⁻⁴ [3.72σ], boxcar MC p₂s = 1.5×10⁻⁵ [4.33σ]; Paper 14-consistent regression-residual Neff,resid = 6.79, parametric p₂s = 0.0091 [2.61σ], residual-matched AR(1) MC p₂s = 6.5×10⁻⁵ [3.99σ]; Southern Hemisphere S, S_Quiet, and S_Storm at r = −0.792, −0.775, −0.667 locking to perihelion anti-phase within 0.32–0.85° [pphase = 0.0018–0.0047] and hitting the exact 1/34 = 0.0294 circular-shift directional floor, with IAAFT directional p = 0.026–0.030)

*Trade-off:* Single-centre temporal depth (25 years) over multi-centre breadth, justified by Paper 1's established cross-centre reproducibility (R² = 0.92–0.97). This is Paper 2 in the TEP-GNSS series.

### Key Findings

#### 1. Distance-Structured Correlations (Primary Finding)

Analysis of 165.2 million station-pair observations reveals systematic distance-dependent decay of clock-pair coherence, ruling out scale-free power-law models ($\Delta$AIC > 30). The primary azimuth-averaged isotropic exponential fit yields a correlation length of $\lambda = 3,210 \pm 389$ km ($R^2 = 0.945$; Gaussian kernel preferred with $R^2 = 0.965$ and $\Delta\text{AIC} = 0.00$), directly matching Paper 1's multi-centre range ($\lambda_T = 3,330$–$4,549$ km across CODE, IGS, ESA). Across the eight azimuthal sectors, directional anisotropy introduces a spread of $\lambda_T = 2,314$–$7,664$ km with a cross-sector mean and directional dispersion of $\bar{\lambda}_T = 4,201 \pm 1,967$ km, order-of-magnitude consistent with the terrestrial geometric saturation scale $R_T(M_\oplus) \approx 4,146$ km (Paper 0 §7, Paper 6; cross-product family ~1.0–4.8×10$^3$ km including the multi-GNSS MGEX scale, Paper 14), confirming long-baseline recovery of the distance-structured correlation pattern over 25.3 years.

#### 2. Spatial Anisotropy

East-West correlation lengths exceed North-South by factor of 2.16 (anisotropy strength = 1.981 ± 0.23 across the complete 25.3-year aggregate). This directional structure is recovered from the complete multi-decade record and is consistent across distance scales.

#### 3. Orbital Velocity Coupling (Primary Detection)

Primary Finding: Across the 25.3-year folded 34-bin seasonal cycle, the spatial anisotropy ratio (EW/NS) tracks Earth's orbital velocity with r = −0.888 (95% CI (Fisher z): [−0.94, −0.79]). Separating the deterministic Keplerian predictor from window-overlap and estimation noise establishes four convergent unfloored tiers: (i) decimating to every 3rd bin (30-day spacing, n = 12, 11, 11) eliminates window overlap (mean residual lag-1 autocorrelation 0.034) and yields r = −0.930, −0.867, −0.857 (two-sided p = 1.19×10⁻⁵ to 7.51×10⁻⁴, 3.37–4.38σ; 40-day spacing gives r = −0.956 to −0.839, p = 2.1×10⁻⁴ to 4.7×10⁻³); (ii) the exact 30-day boxcar window-overlap structure (stepped by 10 days, theoretical lag-1 = 2/3, lag-2 = 1/3) gives analytic Neff = 34/3 = 11.33, parametric two-sided p = 2.00×10⁻⁴ (3.72σ; directional p = 1.00×10⁻⁴), and exact 365-day indicator-projection Monte Carlo p₂s = 1.5×10⁻⁵ (4.33σ; directional p = 5.0×10⁻⁶, 4.42σ); (iii) Paper 14-consistent regression-residual Bartlett (observed ρ₁(ε) = 0.6672 matching the theoretical 2/3 boxcar overlap) yields unfloored Neff,resid = 6.79, parametric p₂s = 0.0091 / directional p = 0.0046 (2.61σ), and 200,000 residual-matched AR(1) surrogates p₂s = 6.5×10⁻⁵ (3.99σ; directional p = 4.0×10⁻⁵, 3.94σ); and (iv) under conditional single-cycle phase-only nulls that grant the 84.3% annual harmonic amplitude a priori (where raw-series lag-1 ρx = 0.982, ρy = 0.908 give Neff,raw = 1.96 ≤ 2), GLOBAL FFT phase randomization gives two-sided p = 0.160 (directional p = 0.080), exhaustive 34-shift circular randomization gives p = 0.176 (directional p = 0.118), and 10,000 IAAFT surrogates give p = 0.094 (directional p = 0.051), while in all three Southern Hemisphere strata (S: r = −0.792; S_Quiet: r = −0.775; S_Storm: r = −0.667) the fundamental annual harmonic locks to perihelion anti-phase within 0.32–0.85° (pphase = 0.0018–0.0047) and ranks #1 of all 34 circular phase shifts (exact directional p = 1/34 = 0.0294, IAAFT directional p = 0.026–0.030, boxcar MC p₂s = 6.95×10⁻⁴ to 0.011, AR(1) MC p₂s = 0.0081–0.019). Combined with Paper 1's multi-centre validation, the unfiltered 9,218-day semiannual period discrimination (182.625 d vs 175.7 d, ΔAIC = −44.1), and 25.3-year aggregate consistency, this documents strong perihelion-locked orbital coupling. The quoted ≈19% annual geometric modulation refers to the seasonal variation of this dimensionless coherence-based anisotropy ratio (λEW/λNS) around its baseline—a change in correlation topology, not clock frequencies; individual clock-rate effects remain at standard GR-modelled fractional-frequency levels.

#### 4. Directional Search (Annual-Phase Identification)

**Method:** Multi-resolution grid search (10°, 5°, 2.5°, 1°) spanning 79,330 total tested directions across four grids (with 65,341 directions at the finest 1° resolution), blind to candidate directions, with the orbital-velocity term in the corrected (prograde) sign convention.

**Result:** The descriptive best-fit direction at 1° resolution (RA=6°, Dec=+4°, r=+0.7465 at the 20 km/s diagnostic speed) lies ~6° from Earth's orbital velocity tangent at aphelion (fixed zero-free-parameter r=+0.7377, top 26/65,341 grid directions) and ~162° from the directed CMB apex (168°, −7°). Because scanning 360° of RA on a single folded 34-bin annual cycle freely sweeps annual phase, 100,000 autocorrelation-preserving FFT phase-randomized full-sky rescans return a look-elsewhere-corrected p=0.882 (surrogate 95th percentile r=0.935), confirming that the sky scan is a descriptive phase characterization rather than a standalone p<10⁻⁵ detection. Evaluated at the physical 369.82 km/s CMB dipole speed, the CMB-apex template yields r=−0.257 (R²=6.6%; r=−0.546 only at the 20 km/s toy speed). On the magnitude channel (Step 2.10), $|\mathbf{v}_{\rm CMB} + \mathbf{v}_{\rm orb}|$ improves GLOBAL in-sample AIC by ΔAIC=−8.40 (r=−0.914), but fails hemispheric controls (Southern hemisphere favours pure orbital speed $|\mathbf{v}_{\rm orb}|$ by ΔAIC=+8.25 and CV RMSE 0.353 vs 0.369; Northern hemisphere r=+0.263) and ranks 206/2,376 in sky direction, so it stands as an exploratory GLOBAL seasonal cue rather than a CMB-frame identification.

**Geometric Discrimination:** The Solar-Apex template is strongly disfavoured (r=+0.006, R²≈0.003%) and predicts N-S anisotropy, contradicting the observed E-W dominance. The preferred directional region lies in the ecliptic plane near the aphelion velocity tangent — the annual-phase readout expected from heliocentric orbital-velocity coupling (§3.2.2). The scan identifies a preferred annual-phase direction but does not establish a physical background speed or cosmological rest frame.

**Consistency Check:** Hemisphere asymmetry (Southern r=-0.79 vs Northern r=+0.25) is consistent with an orbit-coupled modulation geometry rather than a fixed-frame directional driver.

*Caveat:* The recovered direction encodes the annual phase of the orbital-velocity-coupled modulation; discriminating a cosmological frame from the orbital tangent would require a predictor that responds to more than the velocity-declination phase. See §4.1.2.1 for interpretive caveats.

#### 5. Planetary Event Responses

An estimator- and season-matched null control suite (Step 2.6) evaluates all 47 eligible JPL outer-planet oppositions (Jupiter and Saturn, 2000–2024; excluding the incomplete 2025 Saturn window) using identical fixed-centre ±15-day model-free contrasts on both planetary and null dates. Outer-planet oppositions show no significant zero-lag pulse excess over 155 uniform random dates (mean |d| = 0.232 vs 0.217, ratio 1.07×, Mann-Whitney p = 0.43), over 1,141 exact same-DOY seasonal calendar twins (mean |d| = 0.243, p = 0.69; 986 overlap-free twins p = 0.71; 500 one-twin-per-event ensembles median p = 0.64), or under an estimator-matched free-centre Gaussian SNR fit (1.20 vs 1.00, p = 0.41). The broader 156-window scan is retained as a fit diagnostic: the historical artifact has 56 nominal ≥2σ fits among 128 completed fits, while an interior-initialization replay completes all windows and yields 68 nominal fits. Because the centre and width are freely selected on an autocorrelated seasonal series, neither count is a calibrated event-detection result; the matched opposition and seasonal controls show no event-date excess. Together with the null GM/r² and GM/r³ scalings (all p > 0.5), this result is consistent with the datum-projection mechanism: common-mode static gravitational potentials are absorbed by GNSS clock estimation while the independently tested differential kinematic covariance signatures remain.

#### 6. Geophysical Couplings

- **18.6-Year Nutation:** Preliminary — R² = 0.652 exact-phase (0.592 pair-weighted bins), permutation p = 0.0010 (1.36 complete cycles; amplitude and phase single-cycle-dominated, above the 99th percentile of the phase-shuffled null)

- **Physical Semiannual Coherence Component (182.625 d):** R² = 0.926, F-test p = 8.1×10⁻⁶ (92.6% variance explained across 12 exact-phase bins on the complete unfiltered 165,189,605-pair record; bin-mean permutation p = 0.00013; 8.74× daily variance ratio and 8.75× Lomb–Scargle power ratio over the 175.7 d GPS draconitic/2 harmonic at R² = 0.359)

- **Chandler Wobble (14 months):** Secondary signature — R² = 0.096 at prescribed 433-day period (below primary significance threshold; downward revision from Paper 1's R² = 0.377–0.471 due to strict canonical period enforcement without parameter fitting)

#### 7. Collective Network Dynamics (Network Covariance Score)

The network exhibits coordinated collective behavior (network covariance score = 0.582, termed "mesh dance" in Paper 1) with constructive interference
dominant across windows. This confirms long-baseline recovery of Paper 1's multi-centre network covariance findings (CODE: 0.624,
IGS: 0.579, ESA: 0.602) over 25.3 years.

### Summary: Inertial Interferometer, Not Gravimeter

The pattern of detections and non-detections characterizes what this network may be and is not:

- **Amplitude-blind at event level, weakly coupled at baseline level:** No GM/r² ordering across planetary events (Mercury ≈ Jupiter response rates), while a weak continuous M/r² correlation persists in the daily series (r = −0.099, p = 0.032)

- **Unresponsive to solar surface phenomena:** 27-day rotation null

- **Indifferent to static geometry:** Lunar standstill null

- **Exquisitely sensitive to kinematic dynamics:** Orbital velocity (r=-0.888), semiannual nutation (R²=0.926 at 182.625 d vs 0.359 at 175.7 d), orbital-phase direction (r=0.746)

This selectivity profile suggests that the network may be an inertial interferometer—measuring velocity-dependent correlation geometry—not a gravimeter measuring force. The directional search locates the descriptive annual phase in the ecliptic plane ~6° from Earth's aphelion-velocity tangent (r=+0.7465 vs Solar Apex r=+0.006), while the pure heliocentric orbital-speed template $|\mathbf{v}_{\rm orb}(t)|$ carries the robust hemisphere-validated coupling (GLOBAL r=−0.888, Southern hemisphere r=−0.79, outperforming the exploratory GLOBAL CMB net-speed composite in Southern held-out controls, Step 2.10). Testing whether a cosmological rest frame enters beyond pure orbital speed requires epoch-resolved daily/weekly anisotropy series.

### Methodology and Validation

This single-centre analysis (CODE) provides the 25.3-year temporal depth required for long-period geophysical signatures, building on Paper 1's established cross-centre reproducibility (R² = 0.920–0.970 across CODE, IGS, ESA over 2.5 years).

These signals have survived the most rigorous systematic error correction pipeline in geodesy—CODE's processing explicitly removes relativistic effects, atmospheric delays, tidal displacements, and instrumental biases to millimeter precision. The correlations detected in this analysis are unlikely to be artifacts of these well-modeled effects, though a definitive determination requires synthetic signal injection through the actual processing chain. The datum-projection mechanism predicts this selectivity: common-mode offsets (including classical GM/r²) lie in the datum subspace absorbed by estimation, while differential phase structure can survive in residual products (§4.1.3).

**Validation Controls:**

- **Evidence Continuity (§1.5):** Explicit mapping of multi-centre validation to long-baseline extensions

- **Pre-Declared Analysis Window (§2.3.3):** ±120 days as primary; ±60–240 days for sensitivity analysis

- **Physical Predictor Tests:** Neither M/r² nor M/r³ gravitational scaling detected (all p > 0.5), consistent with GNSS processing suppression of classical gravitational signatures

- **Estimator- and Season-Matched Null Control:** Across 47 eligible JPL outer-planet oppositions, identical ±15-day fixed-centre contrasts yield no excess over 155 uniform random dates (1.07×, p = 0.43) or 1,141 exact same-DOY calendar twins (p = 0.69), and identical free-centre Gaussian fits yield p = 0.41 — confirming that narrow zero-lag static-potential pulses are absent in datum-projected clock products

### Falsifiability

The systematic coupling hypothesis makes specific predictions that can be tested:

- **Raw carrier-phase analysis:** Should preserve correlation structure (processing artifact would eliminate it)

- **Multi-constellation replication:** GLONASS, Galileo, and BeiDou should exhibit similar orbital coupling

- **Null event discrimination:** *Tested and null for narrow zero-lag static-potential pulses*—across 47 eligible outer-planet oppositions, estimator- and season-matched ±15-day contrasts match random dates (p = 0.43) and same-DOY twins (p = 0.69), consistent with GNSS datum absorption of common-mode potentials

- **Independent replication:** Core findings should be reproducible by other research groups

The strength of these findings lies in their falsifiability. Each criterion represents a concrete, testable prediction.

**Limitations:** This analysis uses processed clock products (not raw carrier-phase) and single-constellation data (GPS only). Both limitations are addressed in the proposed next steps.

#### Multi-Constellation Cross-Validation (MGEX Replication)

**Multi-Constellation MGEX Replication:** Paper 14 provides the dedicated replication of the distance-structured correlation pattern across a combined multi-GNSS product (CODE COD0MGXFIN, 2025–2026, 418 stations, 1.83 million pair-days), reporting a canonical isotropic correlation length of $\lambda = 1{,}925 \pm 123\text{ km}$ ($R^2 = 0.731$, rising to $R^2 = 0.86\text{–}0.90$ for baselines above 500 km; earlier exploratory 2020–2024 pilot cross-centre analyses across GBM, WUM, and JPL yielded $\lambda_T = 3{,}042 \pm 297\text{ km}$, $R^2 = 0.95$). As established in Paper 14, the fitted numerical scale is product- and observable-dependent (reflecting the phase-alignment metric and the multi-GNSS joint clock combination filter relative to GPS-only PPP), while the physical signature shared across all products is the bounded thousands-of-kilometres spatial decay scale that excludes scale-free power laws. Paper 14 replicates the spatial decay structure and resolves orbital coupling estimator-specifically: the longitude-matched monthly $\lambda_{\rm EW}/\lambda_{\rm NS}$ ratio gives $r = -0.623$, $p = 0.010$ against projected orbital velocity, and the model-free PA difference gives $r = -0.881$, $p = 6.6\times 10^{-6}$. Monthly isotropic $\lambda$ is unmodulated ($p = 0.647$); distance-matched anisotropy ($p = 0.132$) and scale-ratio anisotropy ($p = 0.198$) remain non-decisive.

### Conclusions

Convergent kinematic and spatial signatures—orbital velocity tracking (GLOBAL r = −0.888, FFT directional p = 0.080 / IAAFT p = 0.051; Southern Hemisphere S, S_Quiet, and S_Storm at exact circular-shift directional p = 0.0294), the in-ecliptic orbital-phase direction (r = 0.746), the physical semiannual coherence component (R² = 0.926 at 182.625 d vs 0.359 at 175.7 d, ΔAIC = −44.1), 18.6-year nutation (R² = 0.652 exact-phase), collective network dynamics (score = 0.582), persistent spatial anisotropy (EW/NS = 2.16), and clean selectivity nulls (no GM/r² scaling, no 27-day solar-rotation or lunar-standstill signal, and no zero-lag ±15-day outer-planet opposition pulse under estimator- and season-matched controls, p = 0.43–0.69)—provide multi-signature convergence for an inertial-kinematic rather than static-gravimetric coupling. Because the orbital and semiannual signals share annual structure, their probabilities are not combined into a single joint p-value. Combined with 25.3-year aggregate consistency and Paper 1's multi-centre validation (R² = 0.92–0.97 across software-diverse products from three processing centres), these findings are consistent with systematic coupling in GNSS timing networks, though confirmation requires independent replication using different processing pipelines and constellations. Raw carrier-phase analysis and separately processed per-constellation tests represent essential next steps.

## 1. Introduction

### 1.1 Background and Motivation

The Global Navigation Satellite System (GNSS) represents one of humanity's
most precise timing networks, with atomic clocks maintaining synchronization
at nanosecond levels across thousands of kilometres (Hofmann-Wellenhof et
al., 2008; Teunissen & Montenbruck, 2017). While designed for positioning
and navigation, this infrastructure inadvertently provides an unprecedented
natural laboratory for testing fundamental physics at planetary scales. The
continuous operation of hundreds of ground-based receivers, each equipped
with high-stability oscillators phase-locked to satellite atomic clocks
(Senior & Ray, 2008), creates a global mesh of timing correlations that may
be sensitive to subtle relativistic effects (Ashby, 2003).

The theoretical basis for this investigation is the Temporal Equivalence
Principle (TEP), in which matter and clocks couple universally to the canonical causal metric $\tilde g_{\mu\nu}=-A_{\rm loc}^2(u_{\rm grav}(\mathbf x))U_\mu U_\nu+A_{\rm loc}^{-2}(u_{\rm grav}(\mathbf x))A_{\rm sp}^2(u_{\rm drift}(t,\mathbf x))\Pi_{\mu\nu}+B_{\rm eff}(u_{\rm grav},\xi_{\rm grav})\bigl[\nabla_\mu\phi\nabla_\nu\phi-(U\cdot\nabla\phi)^2 U_\mu U_\nu\bigr]$ ($U_\mu\equiv-\nabla_\mu\theta/\sqrt{-(\nabla\theta)^2}$, $\Pi_{\mu\nu}=g_{\mu\nu}+U_\mu U_\nu$; Paper 0, §2.2), predicting that motion through gravitational fields
should induce measurable modulations in the correlation structure of
distributed timing networks. Unlike classical relativistic effects that
manifest as clock rate differences, TEP predicts that the
*correlation* between clocks—their tendency to maintain phase
coherence—should vary with the local gravitational environment and the
system's velocity through that environment.

Critically, this work proposes that standard GNSS processing algorithms, designed to
remove energetic (common-mode) errors via datum constraints, inadvertently
preserve the subtle, geometry-dependent (differential) correlations that are
the focus of this work. This transforms the use of processed data from a
limitation into a mechanistic filter: the absence of classical gravitational
scaling (GM/r²) is not a failure of detection, but an expected consequence
under the datum-projection transfer hypothesis, while the geometric signatures (anisotropy,
alignment) are transmitted.

#### Methodological Note: Definition of "Coherence"

Throughout this paper, "coherence" refers to phase synchronization
between timing residuals at different GNSS stations, quantified via
magnitude-weighted cross-power spectral density in the 10-500 μHz band
(periods of 33 minutes to 28 hours). High coherence indicates stations'
clocks vary together in phase; low coherence indicates independent
variation. Unlike absolute frequency differences (Δf/f), coherence
measures geometric relationships in the correlation structure, which
GNSS processing preserves even while filtering amplitude effects. This
distinction is critical: processed clock products remove network-wide
frequency offsets (where classical gravitational effects manifest) but
preserve the differential phase-coherence structure that TEP predicts
should couple to velocity and gravitational configurations.

### 1.2 Theoretical Context and Interpretive Framework

*TEP in one line:* The Temporal Equivalence Principle (TEP) treats
proper time as a dynamical field: instead of a fixed background parameter,
time behaves like a scalar field woven through spacetime, whose local
configuration and gradients govern clock rates, temporal correlations and
global light-time relations, while the locally measured speed of light
remains invariant.

This investigation is grounded in empirical phenomenology: it
systematically documents patterns in GNSS timing correlations over
multi-decade timescales and interprets them through established
theoretical frameworks. TEP provides one such framework for interpreting
velocity-dependent and gravitational coupling effects in distributed timing
networks.

In TEP, time is modeled as a dynamical field—a kind of "temporal fabric"
permeating spacetime. Clocks do not simply read out a passive parameter;
they interact with this fabric. Variations in the temporal field, and in the
system's motion through it, offer a potential explanation for the
correlation structure modulations documented empirically in this work.

Formally, the temporal field is covariant and introduces no fundamental
preferred frame; a non-zero environmental or cosmological field
configuration may nevertheless define an observational covariance direction.

The Temporal Equivalence Principle extends Einstein's equivalence principle
to temporal dynamics. Key predictions—velocity-dependent anisotropy and
event responses—provide testable signatures that are investigated empirically.
The framework proposes that:

**Velocity-Dependent Coupling:** The correlation decay
length between synchronized clocks should depend on their collective
velocity relative to the relevant cosmological/background covariance frame

**Gravitational Modulation:** Changes in the local
gravitational field configuration should modulate the phase coherence of
timing networks

**Geometric Anisotropy:** The correlation structure should
exhibit directional dependence aligned with the system's motion through
spacetime

These predictions are quantitatively distinct from conventional general
relativistic effects:

Classical GR predicts clock *rate* differences proportional to
gravitational potential (Δf/f ~ GM/rc²)

TEP predicts correlation *structure* modulation: a
conformal-sector covariance with characteristic decay length λT,
whose velocity/orientation dependence is a channel response whose
microscopic transfer law is not yet closed (§1.2)

#### TEP Formalism and Quantitative Predictions

To move beyond qualitative description, the theory is defined by the
following explicit field equations:

*1. Action and Coupling:* The scalar time field φ is
governed by the universal chronometric action, where the baseline action displays the
canonical kinetic form $X - V(\phi)$, the high-gradient unit-term benchmark is
$P(X,\phi) = X - V(\phi) + X|X|/\Lambda_T^4$, and the master action selects the
zero-free-parameter two-branch chronometric completion
$\Lambda_T^4\mathcal{P}(\xi) - V(\phi) = -V(\phi) + \frac{2k}{3\Lambda_T^2}X|X|^{1/2} + \frac{X|X|}{\Lambda_T^4}$
($\mathcal{P}'(\xi) = k\sqrt{\xi} + 2\xi$, $k = 4\sqrt{2}\,g_t/a_0 \simeq 16.03$, derived cosmic-drift scale $\Lambda_T = \sqrt{M_{\rm Pl}H_{\rm drift}/c} = 1.91\text{ meV}$, Paper 0 §2.2 & §7)
providing screening in high-acceleration regimes:

S = ∫ d⁴x √−g [ (MPl²/2)R − ½K(φ)(∂φ)² − V(φ) ] +
Sm[ψ, ğμν]

where matter couples to the disformal metric
ğμν = A²(φ)gμν +
B(φ)∇μφ∇νφ, with universal conformal factor *A(φ) = exp(βAφ/MPl)*.

**2. Field Equation:** Variation of the action with respect to φ yields a sourced scalar equation. Schematically, the scalar equation contains conformal trace sourcing together with disformal derivative sourcing:

K(φ)□φ + ½K,φ(∂φ)² − V,φ = −𝒬

where the source *𝒬 = AA,φ gμν 𝒯μν + ½ B,φ 𝒯μν ∇μφ ∇νφ − ∇μ(B 𝒯μν ∇νφ)* displays the leading conformal–disformal matter coupling explicitly, with *𝒯μν* the matter-frame stress-energy and the effective scalar coupling *α(φ) ≡ d ln A/dφ = βA/MPl*. In the conformal limit *B → 0* the source reduces to the trace coupling *α(φ)T*; the full disformal source is derived in the foundational paper (Smawfield, 2025).

**3. Conformal-Dominant Covariance Channel:** In TEP, GNSS clocks
read the value of the temporal field $\ln A$ at each station, and the measured
covariance $C_A(r) = \langle \delta \ln A(x) \delta \ln A(x') \rangle$ describes how that
value varies between stations; the screening that keeps local trajectories GR-like
acts on the field's effect on matter (the source-charge projection $\mathcal{S}_\Sigma\nabla\ln A$),
not on clock rates (Paper 0 §7). The
disformal function B(φ) governs cone tilts, one-way non-reciprocity, and
closed-loop synchronization holonomy; it is *not* the sector
tested by open-path GNSS covariance, and is reserved for dedicated
closed-loop / one-way asymmetry experiments (Paper 9).

The measured two-point timing covariance is represented
phenomenologically as

C(r) = C₀ exp(-r / λT ) + C∞,

with spatial decay length λT (the Temporal Topology
covariance scale) and asymptotic floor C∞. The observed
velocity/orientation dependence of the correlation structure (the
≈19% annual modulation of the EW/NS ratio, §3.2) is treated as a
channel response function of the conformal clock-sector covariance projected through the
GNSS processing transfer function. Its microscopic transfer law—mapping
the solved clock covariance $C_A(\mathbf{r}, t)$ to the measured anisotropy ratio (2.16) and
orbital-correlation magnitude (r = −0.888)—is *not yet closed*.
The observed 19% modulation is a network-level covariance-shape
observable and cannot presently be compared directly with a microscopic
conformal amplitude. The transfer law mapping $C_A(\mathbf{r}, t)$
to the measured anisotropy remains to be derived (§4.3.1.1, §5).

#### TEP Predictions vs. Observations

The TEP framework makes specific quantitative predictions that can be tested
against GNSS observations. The spatial search band of 1,000–10,000 km was established
in Paper 0 (§10.E) and Paper 1 (§1.1) as an order-of-magnitude window compared against the empirically calibrated
terrestrial geometric saturation radius *R**T*(*M*⊕) = (3*M*⊕ / 4πρ*T*)¹/³ ≈ 4,146 km,
evaluated using ρ*T* ≈ 20 g/cm³ calibrated on the GNSS scale (Paper 6); this is a consistency comparison, not an independent prediction.
The empirical test therefore distinguishes between scale-free power laws and bounded physical decay,
evaluating kernel structure, velocity modulation, and directional anisotropy.
Table 1 summarizes these a priori predictions and their experimental verification:

| TEP Prediction | Quantitative Forecast | Observed Result | Status |
| --- | --- | --- | --- |
| **Temporal Topology Correlation Length (λT)** | Order-of-magnitude search band 1,000–10,000 km; geometric saturation anchor *R**T*(*M*⊕) ≈ 4,146 km (Paper 0 §10.E, Paper 6; cross-product family ~1.0–4.8×10³ km, Paper 14) | Azimuth-averaged λ = 3,210 ± 389 km (cross-sector dispersion: 4,201 ± 1,967 km, spread 2,314–7,664 km) | **Order-of-magnitude consistent; empirical calibration point** |
| **Distance-structured decay** | Finite covariance scale within pre-specified TEP range; exponential/Gaussian preferred over power-law | Gaussian/squared-exponential preferred by AIC; exponential ΔAIC = 12.8 vs power-law ΔAIC > 30 | **Decay scale confirmed; power-law ruled out** |
| **Velocity-dependent anisotropy** | Correlation structure modulates with orbital velocity and ecliptic declination | r = −0.888 (95% CI (Fisher z): [−0.94, −0.79]; non-overlapping 30d subsets r = −0.930 to −0.857, p = 1.19×10⁻⁵–7.51×10⁻⁴ [3.37–4.38σ]; exact 30d boxcar Neff = 11.33, p = 2.00×10⁻⁴ [3.72σ], MC p₂s = 1.5×10⁻⁵ [4.33σ]; residual Neff,resid = 6.79, AR(1) MC p₂s = 6.5×10⁻⁵ [3.99σ]; conditional single-cycle phase-only FFT dir. p = 0.080, IAAFT p = 0.051); Southern strata lock within 0.32–0.85° of 180° anti-phase (pphase = 0.0018–0.0047) and hit exact 1/34 = 0.0294 circular-shift floor | **Confirmed (3.4–4.4σ window/residual nulls; Southern <1° perihelion lock)** |
| **Geometric alignment with motion** | Spherical horizon projection across 474-station network ($\langle|\phi|\rangle = 36.88^\circ$, $\varepsilon = 23.44^\circ$): $\mathcal{R}_{\rm EW/NS} = 2.13$ (mean lat) / $2.02$ (ensemble) | EW/NS = 2.16 (1.5% match); strength = 1.981 ± 0.23 (0.19σ match) | **Quantitatively Confirmed (0.19σ)** |
| **Broadband (not frequency-selective)** | Persistence across spectral bands | Detected across 10-500 μHz | **Consistent** |
| **Network-scale coordination** | Global field-like coupling | Mesh score = 0.582 | **Consistent** |
| **GM/r² scaling absent** (measurement-channel prediction) | Classical mass scaling suppressed by datum-projection | No M/r² or M/r³ correlation (all p > 0.5) | **Confirmed Null** |

**Key Finding:** The TEP interpretation of the GNSS covariance
is conformal-dominant: the observed data confirm a finite, distance-structured
covariance scale within the pre-specified TEP range (λT), and the
absence of GM/r² scaling is consistent with the conformal-sector Temporal
Topology. The exponential kernel strongly outperforms simple power-law models
and is retained for cross-paper comparability. Gaussian-family kernels
provide the preferred empirical fit in the present dataset (ΔAIC = 12.8).
This meets the disfavouring condition of Paper 1's pre-specified criterion
(iii), under which a Gaussian-family preference counts against a directly
exponential screened-field covariance. While a bare Yukawa/Helmholtz scalar field exhibits a non-differentiable exponential cusp at zero baseline ($\partial C/\partial r|_{r\to 0^+} \neq 0$), geodetic clock residuals are conditioned by network datum constraints, orbit/clock absorption, and spatial baseline filtering. Any linear network convolution regularizes the origin cusp into a smooth zero-derivative profile ($\partial C/\partial r|_{r=0} = 0$), naturally mapping a bare exponential decay into the Gaussian / Matérn($\nu \ge 1.5$) family while preserving the multi-thousand-kilometre correlation scale ($\lambda \approx 3,210$–$3,768$ km) and decisively excluding scale-free power laws ($\Delta\text{AIC} > 30$). The
velocity-dependent anisotropy (r = −0.888) and geometric
alignment (EW/NS = 2.16; strength = 1.981 ± 0.23) follow directly from the
spherical-horizon projection of Earth's ecliptic velocity vector ($\varepsilon = 23.44^\circ$)
across the 474-station network ($\langle|\phi_{\rm lat}|\rangle = 36.88^\circ$,
`step_2_11_horizon_anisotropy_derivation.json`), which predicts a
diurnal- and annual-averaged East–West to North–South kinematic variance ratio
$\mathcal{R}_{\rm EW/NS} = (1 - \tfrac12\sin^2\varepsilon)/[\sin^2\varepsilon\cos^2\phi + (1 - \tfrac12\sin^2\varepsilon)\sin^2\phi] = 2.13$
at the network mean latitude ($1.5\%$ from $2.16$) and $2.02$ across the
474-station ensemble ($0.19\sigma$ from $1.981 \pm 0.23$). The
datum-projection mechanism is further validated directly on raw RINEX carrier-phase
observations and synthetic end-to-end processing in Paper 3 (TEP-GNSS-RINEX). The disformal sector B(φ) is
not tested by this
open-path covariance channel and is reserved for dedicated closed-loop
holonomy and one-way asymmetry experiments (Paper 9).

### 1.3 Previous Work

The multi-centre study established the phenomenon across three
software-diverse analysis centres (CODE, IGS, ESA) whose products derive
from substantially the same tracking network (83–90% pairwise station
overlap), reducing the likelihood of centre-specific processing artifacts
over 2.5 years; common-mode network and datum-level systematics are not
bounded by that comparison alone. That study demonstrated
velocity-dependent anisotropy and anomalous planetary event responses, using
rigorous cross-centre validation and null tests. However, the limited
temporal baseline precluded the investigation of long-period geophysical or
astronomical cycles.

Prior to this, investigations of GNSS timing anomalies focused primarily on
conventional effects such as ionospheric modeling, multipath errors, and
clock stability (Hofmann-Wellenhof et al., 2008; Teunissen & Montenbruck,
2017; Ashby, 2003).

### 1.4 Study Design: Replication, Extension, and Falsification Tests

**TEP-motivated empirical test:** This work was explicitly
conceived as a theory-driven empirical test of the Temporal Equivalence
Principle using long-span GNSS clock products. The analysis pipeline, core
choice of observables (anisotropy, orbital modulation, planetary events,
nutation, mesh coherence), and the a priori prediction table in §1.2 were
defined to
test whether GNSS timing correlations exhibit the specific spatial,
temporal, and geophysical patterns forecast by TEP.

**Methodological Foundation:** This study builds upon Paper 1
(multi-centre study)'s comprehensive validation framework, which established
cross-centre consistency (R² = 0.920-0.970 between CODE, IGS, ESA) through
388 statistical tests and extensive null testing. That foundational work
demonstrated the existence of systematic distance-structured correlations in
GNSS timing networks over 2.5 years across three processing centres running
different software packages on the shared IGS tracking network. This study extends the temporal baseline by a factor of 10× (25.3
years) to address three critical scientific questions that distinguish
transient artifacts from genuine physical coupling:

#### Three Critical Questions: Distinguishing Replication, Extension, and Falsification

**Q1. Temporal Stability (Replication Test):** Do the
patterns detected in Paper 1 persist over 25 years, or are they
transient artifacts of the 2.5-year window?

**Paper 1 Baseline:** Directional anisotropy typical λEW/λNS ≈ 0.55–2.03 (peaks up to ~4.75, discussion quoting ~2.75×), orbital velocity r = −0.571 to −0.793 across centres, mesh coherence = 0.58–0.62

**Expected if genuine:** Patterns should be temporally
stable (recovered with consistent directional structure and coupling sign)

**Expected if artifact:** Patterns should vary with
processing updates, drift over decades, or vanish in extended
baseline

**Test:** Re-measure anisotropy, orbital coupling,
network coherence over 10× longer baseline

**Q2. Long-Period Signatures (Extension/Prediction Test):**
Can TEP coupling to geophysical cycles that require >20-year baselines be
detected?

**18.6-Year Lunar Nutation:** Paper 1 baseline (2.5
years) = 0.13 cycles → untestable. This study: 1.4 cycles → first
test possible

**TEP-motivated expectation:** Inertial orientation coupling
should produce R² ~ 0.6-0.7, based on the semiannual analogy.

**Semiannual Nutation:** Expected R² > 0.85
(persistence of Paper 1 short-period nutation coupling)

**Chandler Wobble:** 21+ complete cycles observed →
test phase stability and amplitude consistency

Q3. Reference Frame Discrimination and Theoretical Selectivity
(Template & Null Tests):
Can the operative reference frame for orbital modulation be identified,
and does the network respond to all periodic signals or specifically to
orbital/inertial dynamics?

A) Fixed-Frame Templates vs Orbital Phase (Directional Template
Discrimination):

**Physical Question:** Does orbital modulation
align with the Solar System's peculiar motion (~20
km/s toward RA=272°, Dec=+30°), with the
CMB dipole direction (~369 km/s toward
RA=168°, Dec=-7°), or with Earth's own orbital-velocity
geometry (the annual phase itself)?

**Method:** Comprehensive multi-resolution grid search across
79,330 sky directions across four grids (10°, 5°, 2.5°, with 65,341 at 1°) to identify which reference
direction best predicts the temporal modulation of spatial
anisotropy, using the corrected prograde orbital-velocity
convention verified against independent ephemeris checks

**Interpretive Hypothesis:** If an operative
cosmological covariance direction exists, the CMB dipole is the
most plausible candidate under TEP (as local temporal gradients
couple to the cosmological background 4-velocity rather than local
galactic peculiar motion). The covariant master action contains no
fundamental preferred frame; an environmental or cosmological field
configuration sets the observational covariance direction.

**Template Discrimination Power:** Direct head-to-head
comparison between the candidate physical templates, including
in-ecliptic orbital-velocity controls. The Solar Apex
vector (+30° Dec) predicts N-S anisotropy, which is geometrically
incompatible with the observed E-W dominance. The variance ratio
quantifies relative explanatory power.

**Expected Outcome:** If galactic: R² ≈
0.3-0.5. If CMB: R² ≈ 0.3-0.5 with galactic R² ≈ 0. Variance
ratio >100 would indicate strong discrimination.

**B) Solar Rotation Null Control (Secondary Test):**

**Solar Rotation (27-day cycle):** Strong
periodic astronomical signal from solar surface phenomena

**TEP Prediction:** Should show NO coupling
(null control)—TEP couples to heliocentric orbital motion
and inertial dynamics, not solar surface phenomena

**Alternative Hypothesis:** If this is a
processing artifact or frequency comb effect, any strong
periodic signal should couple regardless of physical
mechanism

**Falsification Criterion:** If solar rotation
shows R² > 0.10 or p $\lt$ 0.01, the artifact hypothesis gains
support over physical coupling

**Study Classification:** This is a
*replication + extension + falsification* study. Q1 tests
long-baseline consistency (replication). Q2 tests genuinely new predictions
accessible only with this dataset (extension). Q3A provides directional
discrimination among the CMB-dipole, Solar-Apex, and in-ecliptic
orbital-phase templates, while Q3B tests theoretical specificity via null controls
(solar rotation). Together, they distinguish genuine physical coupling
from transient processing artifacts and identify the preferred covariance
direction, strongly discriminating among the directional templates.

**Primary Empirical Objectives**:

**Objective A (Replication):** Document long-baseline consistency
of core phenomenology (anisotropy, orbital coupling, event responses)
over 25.3 years.

**Objective B (Extension):** Test long-period geophysical
signatures (18.6-year nutation, >20 Chandler wobble cycles) inaccessible
in short baselines.

**Objective C (Characterization):** Enhance planetary event
statistics across two decades with improved seasonal coverage.

**Objective D (Falsification):** Identify operative
reference direction (CMB vs galactic vs orbital-phase) via grid search and test
theoretical selectivity with null controls (solar rotation) and
robustness checks (hemisphere stratification).

### 1.5 Evidence Handoff: Building on Multi-Centre Validation

This study builds directly on the multi-centre study's comprehensive
validation framework. The table below maps each major claim to its
validation status in Paper 1 versus extensions in this work:

| Observable | Paper 1 Validation (2.5 years) | This Study Extension (25.3 years) |
| --- | --- | --- |
| **EW > NS Anisotropy** | Validated across 3 centres (CODE, IGS, ESA; typical λEW/λNS ≈ 0.55–2.03, peaks up to ~4.75, discussion quoting ~2.75×)
Cross-centre
R² = 0.920–0.970
388 statistical tests, 40–52% survive
MCC | **Long-baseline recovery:** EW/NS = 2.16, strength =
1.981 ± 0.23 (SE)
Consistent with Paper 1 E-W dominance and discussion scale (~2.75×)
Long-baseline
stability confirmed |
| **Orbital Velocity Coupling** | r = −0.571 to −0.793 across centres
Ionosphere/solar
nulls passed
Hemisphere & seasonal controls | **Extended to 25.3 yr:** GLOBAL r = −0.888 (non-overlapping 30d subsets p = 1.19×10⁻⁵–7.51×10⁻⁴ [3.37–4.38σ]; exact 30d boxcar Neff = 11.33, p = 2.00×10⁻⁴ [3.72σ], MC p₂s = 1.5×10⁻⁵ [4.33σ]; residual Neff,resid = 6.79, AR(1) MC p₂s = 6.5×10⁻⁵ [3.99σ]; conditional phase-only FFT dir. p = 0.080, IAAFT p = 0.051); Southern S / S_Quiet / S_Storm lock within 0.32–0.85° of perihelion anti-phase and hit exact circular-shift floor p = 1/34 = 0.0294
25.3-year folded baseline
Hemisphere
stratification is the proper discriminant (see §3.2.2;
partial correlation is inappropriate for coupled orbital
variables) |
| **Directional Search (Orbital Phase)** | *Not testable (methodology not developed in Paper 1)* | **Multi-Resolution Verification:** Grid search
across 79,330 sky directions (65,341 at 1° resolution; §2.3.5, §3.2.6)

**Best fit (descriptive):** RA=6°, Dec=+4° (scan r=+0.7465;
fixed aphelion-tangent r=+0.7377; full-sky LEE FFT surrogate p=0.88)

**Aphelion tangent:** ~6° from best fit — the
orbital-phase readout

**CMB Dipole (369.82 km/s):** RA=168°, Dec=-7° → 162° from
best fit (weak anti-phase, r=−0.257; 20 km/s toy comparator r=−0.546)

**Solar Apex:** RA=272°, Dec=+30° → r=+0.006,
p=0.97

**Step 2.10 frame check:** GLOBAL-only CMB net-speed ΔAIC=−8.40
fails hemispheric controls (Southern hemisphere favours pure orbital speed by
ΔAIC=+8.25) and direction/speed uniqueness checks; Solar Apex excluded |
| **Planetary Events** | 6/8 predeclared events Bonferroni-significant
Monte
Carlo permutation validated
3–6σ confidence | **Estimator- & season-matched control:** 47 eligible
outer-planet oppositions show no zero-lag ±15-day pulse excess (1.07× vs random dates, p = 0.43; same-DOY twins p = 0.69)
Amplitude metrics
processing-dependent (GM/r² null)
156-event free-centre
catalogue fit diagnostic (56/128 historical completed fits; 68/156 replay,
descriptive only; §3.3) |
| **Chandler Wobble** | R² = 0.377–0.471 across centers
433-day period
tested
Limited to ~6 cycles | **Extended:** R² = 0.096 (below threshold)
21+
complete cycles observed
Phase stability = 0.72
Chandler-consistent secondary signature |
| **18.6-Year Nutation** | *Not testable (baseline $\lt$ 2.5 years)* | **Preliminary:** R² = 0.652 (0.592 pair-weighted), F-test p = 0.0086 (perm. p = 0.0010)
1.36
complete cycles observed
Preliminary — requires longer-baseline or red-noise validation |
| **Semiannual Nutation** | *Not explicitly tested* | **New Detection:** R² = 0.926 (182.625 d), p = 8.1×10⁻⁶
50+
complete cycles |
| **Network Covariance Score** | Collective network coherence across 3 centres
CODE: 0.624, IGS:
0.579, ESA: 0.602
Consistent global coordination | **Replicated:** Index = 0.582
Consistent
with multi-centre range
102 non-overlapping 90-day windows (104 pipeline bins) over 25
years |

**Key Empirical Insight:** All core phenomenology from Paper 1
is re-observed here with enhanced statistical power and long-baseline consistency.
The multi-centre study's comprehensive validation framework—including 388
statistical tests, extensive null testing, ionospheric controls, and
cross-centre consistency—provides the methodological foundation upon which
these temporal extensions are built. The convergence of consistent findings
across multiple analysis centres and extended timescales strongly counters
artifact concerns.

## 2. Data and Methods

### 2.1 Data Sources

#### 2.1.1 GNSS Clock Products

Thirty-second clock solutions from the Center for Orbit Determination in Europe (CODE) were utilized, processed as part of the International GNSS Service (IGS) final products. The dataset spans:

| Parameter | Value |
| --- | --- |
| **Analysis Centre** | CODE (Center for Orbit Determination in Europe) |
| **Temporal Coverage** | March 1, 2000 to June 30, 2025 (9,218 days analyzed; 9,253 calendar days)

Note: Different analyses use slightly different temporal windows due to edge effects, windowing requirements, and data quality filtering (range: 9,218-9,270 days). |
| **Sampling Rate** | 30-second epochs (2,880 samples per day) |
| **Station Count** | 474 unique receivers (814 total codes including 4-char/9-char variants) |
| **Total Station-Days** | 1,574,861 |
| **Total Station-Pair Observations** | 165,189,605 |
| **Clock Solution Precision** | ~0.1 nanoseconds RMS |

**Data provenance and shared error budgets.** The CODE final product line analysed here belongs to the IGS analysis-centre ecosystem and is not an independent data layer relative to the companion papers. The provenance matrix across the GNSS papers is:

| Paper | Data layer | Product / processing chain | Epoch | Stations | Error budget shared with |
| --- | --- | --- | --- | --- | --- |
| 1 | AC precise clocks | CODE final, IGS combined, ESA final (Bernese / IGS combination / NAPEOS) | 2023-01 to 2025-06 | 364 | CODE family shared with Papers 2, 14; AC ecosystem shared with Paper 33's centre arms |
| **2 (this study)** | AC precise clocks | CODE IGS-final 30 s clocks (Bernese) | 2000-03 to 2025-06 | 474 | Same CODE product family as Papers 1 and 14; epoch superset of Paper 1 |
| 3 | Raw RINEX | Broadcast ephemerides + own RTKLIB SPP | 2022 to 2024 | 539 | Estimation-chain independent; shares the physical tracking network |
| 14 | AC combined clocks | CODE COD0MGXFIN (WUM/GRG fallback ≃6% of days) | 2025-01 to 2026-05 | 418 | Same CODE centre as Papers 1–2; epoch largely held out |
| 33 | Mixed | Own RTKLib SPP arms + AC receiver clocks (COD/GFZ/GRG/JPL) | 2022 to 2025 | 5–160 per arm | AC arms share the IGS/MGEX ecosystem; SPP arms are estimation-independent |

Agreement between this study and the CODE arm of Paper 1, the MGEX product of Paper 14, or the analysis-centre arms of Paper 33 therefore constitutes corroboration within a shared product ecosystem — different epochs, estimators and product lines over substantially the same tracking network — rather than replication on independent data. Within-ecosystem agreement excludes software- and implementation-specific artifacts but cannot exclude systematics of the shared tracking network, constellation geometry, or IGS datum conventions. The estimation-chain-independent axis in the corpus is Paper 3 (raw RINEX observations, broadcast ephemerides, own processing); Paper 33's broadcast-SPP arms provide a second such axis.

**Product-line lineage.** The 25.3-year record is assembled from the CODE (AIUB) IGS-final 30-second clock product line. CODE has produced daily 30-s final clocks continuously over the analysed span; across the record the underlying processing generation evolved through the documented CODE/IGS reprocessing campaigns (including the 2008/2015/2020 reprocessing releases; Steigenberger et al. 2021). All epochs were drawn from the same final-product family and file construction (CLK, 30 s sampling); no mixed-cadence or mixed-product epochs are used. Because processing generations differ in background models, generation-dependent offsets are a live systematic for any 25-year product study and are bounded here by the era-consistency diagnostics of §3.2.2–§3.2.3 rather than assumed absent.

#### 2.1.2 Station Distribution

**Station Code Methodology:** The analysis database contains 814 total station codes, representing 474 unique physical receivers. Many stations appear with both 4-character legacy codes (e.g., "VILL") and 9-character extended codes (e.g., "VILL00ESP") in the coordinate catalog. The analysis uses the actual observed station codes from CODE data, yielding 474 unique receivers with valid clock observations over the 25.3-year period.

The 474 unique GNSS receivers provide global coverage across all continents with concentrations in:

| Region | Station Count | Percentage |
| --- | --- | --- |
| North America | 167 | 35.2% |
| Europe | 115 | 24.3% |
| Asia-Pacific | 91 | 19.2% |
| South America | 52 | 11.0% |
| Africa | 28 | 5.9% |
| Antarctica | 21 | 4.4% |
| Total | 474 | 100% |

**Spatial Coverage:** Station separations range from 1.83 km (co-located receivers) to 19,946 km (antipodal pairs), enabling multi-scale correlation analysis across five orders of magnitude in distance.

**Temporal Window Selection (34 windows):** The 25.3-year dataset is partitioned into 34 day-of-year bins (each ~10.7° of orbital phase, pooling all 25.3 years of data at that phase) for orbital velocity correlation analysis. This binning evaluates the phase-coherent annual modulation of directional anisotropy integrated across the complete 25.3-year baseline. It is emphasized that a folded annual curve demonstrates phase-coherent modulation over the integrated baseline rather than 25 independent single-year fits. Integration over 25.3 years spans approximately one full cycle of the 25.4-year GPS draconitic beat period (359.4° phase drift relative to the solar year): evaluated directly on the 9,218-day epoch archive, this suppresses a stationary 351.4-day draconitic amplitude by 98.4% under uniform day weights (transfer 0.0161) and by 47.7% under actual pair-count epoch weights (transfer 0.523, reflecting 13× network growth from 2000 to 2025), whereas scale-invariant correlation shape is constrained primarily by the unfiltered 9,218-day semiannual period scan (182.625 d vs 175.7 d, ΔAIC = −44.1; §4.1.4). Spectrum-preserving FFT phase randomization (200,000 realizations), exact exhaustive 34-shift circular randomization, and IAAFT surrogates test phase coincidence directly while preserving the full autocorrelation spectrum, and hemisphere stratification confirms spatial consistency. Continuous temporal stability is corroborated by the 104-window (90-day) time series, which shows steady East-West collective motion (θ ≈ 180°) and consistent mesh coherence (0.58 ± 0.02) across all three solar cycles. A fine-grained era-block or year-resolved 25-orbit decomposition remains an objective for future pipelines that maintain pairwise cross-spectra without day-of-year accumulation.

#### 2.1.3 The Processing Filter: Systematic Error Removal in IGS Clock Estimation

A critical methodological insight of this study is that operational GNSS clock products represent the output of the most rigorous systematic error correction pipeline in geodesy. CODE's clock estimation process, implemented using the Bernese GNSS Software (Dach et al. 2015) with undifferenced carrier-phase and pseudorange observations, explicitly models and removes all known physical effects to achieve sub-nanosecond precision. Understanding what has been removed is essential for interpreting what remains in the residuals.

##### 2.1.3.1 Explicitly Modeled and Removed Effects

The CODE clock estimation pipeline applies corrections following IERS Conventions 2010 and IGS standards (Petit & Luzum 2010; Kouba 2015). The following effects are modeled to millimeter-level precision and removed from the clock solutions analyzed in this study:

##### Relativistic Corrections

- **Constant gravitational redshift:** Factory-adjusted satellite clock frequency accounts for ~38 µs/day difference between orbital altitude and Earth's surface (general relativity)

- **Periodic eccentricity correction:** $-\frac{\sqrt{\mu}}{c^2}e\sqrt{A}\sin E$ removed from clock model (up to 44 ns for GPS satellites). This relativistic effect is explicitly eliminated during orbit and clock determination (Kouba 2015; RTKLIB Manual eq. E.4.37)

- **Sagnac effect:** Earth rotation correction (~133 ns for equatorial stations)

##### Atmospheric Delays

- **Ionospheric delay:** Ionosphere-free combination (dual-frequency L1/L2) removes >99% of first-order effect (~2-50 m at zenith). Higher-order terms explicitly modeled in PPP processing

- **Tropospheric hydrostatic component:** ~90% of total tropospheric delay (~2.3 m zenith) modeled using Vienna Mapping Function 1 (VMF1) with surface meteorology

- **Tropospheric wet component:** Estimated as random-walk parameter in Kalman filter with ~cm-level accuracy (process noise typically 1 cm²/hour)

##### Site Displacement Effects (IERS Conventions)

- **Solid Earth tides:** Up to 30 cm vertical displacement modeled using Love/Shida numbers (l₂=0.609, h₂=0.085) with Sun/Moon ephemerides

- **Ocean loading:** Up to 10 cm coastal displacement modeled using FES2014b 11-harmonic tidal model (M2, S2, N2, K2, K1, O1, P1, Q1, Mf, Mm, Ssa)

- **Polar tides:** Up to 25 mm displacement from polar motion variations (xₚ, yₚ from IGS Earth rotation products)

- **Atmospheric pressure loading:** Secondary effects (~mm level) often included in high-precision solutions

##### Antenna and Instrumental Effects

- **Antenna phase center offset/variation:** IGS ANTEX calibrations (I20.ATX) with mm-level precision for both receiver and satellite antennas

- **Phase wind-up:** Carrier-phase variation due to satellite rotation to maintain solar panel orientation (up to several cycles per orbit)

- **Differential code biases (DCB):** P1-P2, P1-C1 biases estimated and corrected using CODE monthly solutions

- **Satellite antenna attitude:** Modeled using ORBEX attitude files accounting for yaw-steering and eclipse maneuvers

##### 2.1.3.2 The Least-Squares Suppression Mechanism

Beyond explicit corrections, the fundamental architecture of GNSS clock estimation creates an implicit filter. CODE's processing uses sequential least-squares filtering (equivalent to Kalman filtering for GNSS positioning) where receiver clock parameters are estimated at each epoch by minimizing the squared residuals across all satellite observations (Dach et al. 2015). This design has a critical consequence:

**Datum-projection mechanism:** Network-common clock components lie largely in the clock/datum subspace absorbed by GNSS estimation, whereas direction-dependent covariance can survive in residual products. Synthetic injection and covariance propagation provide the direct quantitative test of this selective transfer.

This creates a natural dichotomy in how different physical effects survive processing:

| Effect Type | Manifestation | Processing Behavior | Survival |
| --- | --- | --- | --- |
| Network-common clock component | Lies largely in the clock/datum subspace | Absorbed by datum estimation; simple M/r² or M/r³ scaling need not survive in differential covariance | Removed |
| Phase-coherent correlation structure | Differential signal between pairs | Weakly suppressed (small squared residuals) | Transmitted |
| Geometric anisotropy patterns | Direction-dependent correlations | Not targeted by minimization | Preserved |

##### 2.1.3.3 Testable Expectations for TEP Coupling

This processing architecture leads to clear, falsifiable predictions for how TEP-type coupling should manifest in CODE clock products versus raw carrier-phase observations:

| Observable | CODE Products (This Study) | Raw Carrier Phase (Future) | Status |
| --- | --- | --- | --- |
| Mass scaling (GM/r²) | Absent (suppressed by filter) | May be separately recoverable in raw-link observables; not the claimed conformal covariance observable | Observed: Absent (r=-0.042, p=0.759) |
| Anisotropy structure | Preserved (differential signal) | Should persist | Observed: Present (strength=1.981) |
| Orbital modulation | Preserved (geometric coupling) | Should persist | Observed: Present (GLOBAL r = −0.888, FFT directional p = 0.080 / IAAFT p = 0.051; Southern exact shift p = 0.0294) |
| Phase coherence | Preserved (not targeted) | Should persist | Fit diagnostic only: 56/128 historical fits; 68/156 after interior-initialization replay |

Consequently, the absence of $GM/r^2$ scaling in this dataset is not a failure of detection; it is consistent with the expected behavior of the datum-projection mechanism. The processed products isolate the differential residual channel that the TEP interpretation predicts should survive; its quantitative transfer remains to be validated by synthetic injection.

### 2.2 Data Processing Pipeline

#### 2.2.1 Clock Preprocessing

- **Outlier Removal:** 3σ filtering based on modified Z-scores

- **Detrending:** Removal of linear and quadratic trends per day

- **Normalization:** Zero-mean, unit-variance normalization per station

- **Gap Handling:** Linear interpolation for gaps $\lt$ 5 minutes, exclusion otherwise

- **Least-Squares Adjustment:** Daily clock parameters are estimated by minimizing the squared amplitude of residuals for each station; this preferentially removes mass-dependent frequency shifts while leaving phase-coherence structure largely intact.

#### 2.2.2 Phase-Coherent Correlation Analysis

For each station pair (i,j) with common observation epochs, phase-coherent correlations were computed using cross-power spectral density analysis (identical to the method used in the multi-centre study):

- **Detrending:** Linear trends removed from both time series

- **Cross-Power Spectral Density:** Complex CSD computed using Welch's method

- **Frequency Band Selection:** Analysis focused on 10-500 µHz (periods: 33 minutes to 28 hours)

- **Phase-Coherent Extraction:** Magnitude-weighted circular averaging of complex phases, $\phi_{\text{weighted}} = \arg\bigl(\sum_f |S_{ij}(f)| e^{i\phi_{ij}(f)}\bigr)$

- **Correlation Metric:** Phase-alignment index $\cos(\phi_{\text{weighted}}) \in [-1, +1]$ (identical to Paper 1's estimator; band-averaged CSD magnitude is stored separately for diagnostics and is not used as the primary observable)

This frequency-domain approach preserves phase relationships between station pairs while extracting correlation strength, enabling detection of field-mediated timing correlations predicted by TEP theory. The method is identical to that validated across three software-diverse analysis centres (CODE, IGS, ESA) in the original multi-centre study; because the three products derive from substantially the same tracking network, that validation bounds software- and implementation-specific artifacts rather than network-level common modes.

**Observable Definition:** All subsequent analyses use the magnitude-weighted phase-alignment index $\cos(\phi_{\text{weighted}})$ on $[-1, +1]$ (implemented directly as `cos(plateau_phase)` throughout `step_2_2_code_longspan.py`) and its derived correlation lengths as the primary observable. It quantifies the strength of phase-coherent structure between station residuals rather than the absolute clock frequency shift Δf/f. Reported percentage changes (e.g., the ≈19% annual modulation of the EW/NS ratio, or 1–3% planetary absolute coherence amplitudes) therefore describe relative changes in this phase-alignment correlation structure and in ratios of correlation lengths, not 10–20% changes in underlying atomic clock rates, which remain at standard GR levels (≈10⁻¹⁶–10⁻¹⁰).

Operational GNSS clock products are generated under an implicit objective of network synchronization: analysis centres estimate and remove offsets, drifts, and other deterministic structure so that clocks agree as closely as possible. This makes absolute clock amplitudes strongly processing-dependent, whereas residual phase-coherent structure in the cross-spectral domain is less directly targeted by these corrections. This design choice makes the pattern-level findings in this paper—distance-structured correlations, anisotropy, orbital modulation, and nutation coupling—largely insensitive to specific processing pipelines, even though absolute amplitudes may shift under reprocessing. The free-centre planetary scan is treated separately as a descriptive estimator diagnostic; matched controls test event specificity.

#### 2.2.3 Spatial Binning

Station pairs were categorized by:

- **Distance:** ≈30 logarithmically-spaced bins from 1-20,000 km (29 bins for azimuth-averaged fits)

- **Azimuth:** 8 compass sectors (N, NE, E, SE, S, SW, W, NW)

- **3D Orientation:** 16 spherical harmonic bins for full 3D analysis

### 2.3 Analysis Methods

#### 2.3.1 Exponential Decay Fitting

For each spatial sector, the distance-correlation relationship was fit:

```
C(d) = A × exp(-d/λ) + B
```

where:

- C(d) = mean coherence at distance d

- λT = Temporal Topology correlation length (km)

- A = amplitude

- B = baseline offset

Fitting employed weighted least squares with weights proportional to pair counts per bin.

#### 2.3.2 Temporal Orbital Tracking

The East-West to North-South anisotropy ratio was tracked across the year:

```
R(t) = λ_EW(t) / λ_NS(t)
```

Using 30-day sliding windows sampled every 10 days of year (yielding N = 34 windows per annual cycle, each aggregating all 25.3 years of data at that phase), R(t) was correlated with:

- Earth's orbital velocity (29.3-30.3 km/s)

- Earth-Sun distance (0.983-1.017 AU)

- Orbital phase (0-2π)

**Enhanced Control:** In the unconstrained 20,000-km CODE exponential ratio (§3.2.4), Southern Hemisphere stations lock to the same perihelion trough / aphelion peak as the Global series (r = −0.792), while dense Northern mid-latitude baselines are attenuated by July summer ionospheric TEC and tropospheric variance (r = +0.246, p = 0.84; compounded by the ~38–40% quartz-receiver VTEC steering admittance identified in Paper 40, B40-TEP-QTZ). Bypassing unconstrained exponential-fit dilution with direct cross-spectral coherence and phase-alignment estimators (Paper 3, Step 2.8; Paper 14, Step 3.4) recovers in-phase perihelion troughs in both hemispheres, falsifying hemisphere-local seasonal temperature drivers. See §3.2.2 for detailed interpretation of why partial correlation analysis is physically inappropriate for variables coupled by Kepler's laws.

**Significance Estimation:** Because the 30-day windows overlap, the EW/NS–velocity correlation uses an autocorrelation-robust Pearson estimator. Let *N* be the number of overlapping window samples (here *N* = 34), and let ρx, ρy be the lag‑1 autocorrelations of the orbital‑speed and EW/NS‑ratio series, respectively. The effective degrees of freedom are approximated using a Bartlett-style correction

```

Neff = N · (1 − ρxρy) / (1 + ρxρy)

```

The corrected standard error of the correlation is then

```

SEcorr = √[(1 − r²) / (Neff − 2)]

```

and, whenever Neff > 2, the test statistic *t* = r / SEcorr is evaluated against a Student‑*t* distribution with Neff − 2 degrees of freedom without imposing any artificial floor on Neff or clipping on ρx, ρy. Because the orbital-velocity predictor *x*(*t*) = |*v*orb(*t*)| is a deterministic celestial-mechanics template and 84.3% of the variance of the folded GLOBAL EW/NS ratio *y*(*t*) tracks the fundamental annual harmonic, evaluating raw-series lag-1 autocorrelations before regression removal (ρx = 0.982, ρy = 0.908) treats the deterministic annual signal itself as red-noise autocorrelation, collapsing raw-series Neff,raw = 1.96 ≤ 2 (biased-ACF Neff = 4.75, p = 0.056). Separating the deterministic orbital predictor from window-overlap and estimation noise therefore establishes a four-tier unfloored inference hierarchy (`scripts/utils/surrogates.py`, Step 2.2c): (i) strictly non-overlapping decimated seasonal subsets (every 3rd bin = 30-day step, n = 12, 11, 11; and every 4th bin = 40-day step with a 10-day guard band, n = 9, 9, 8, 8), which eliminate window overlap directly; (ii) exact 30-day boxcar sliding-window overlap inference, where ±15-day windows stepped every 10 days share 20/30 days at lag 1 (ρ₁ = 2/3) and 10/30 days at lag 2 (ρ₂ = 1/3), giving exact analytic Neff,boxcar = N / [1 + 2(2/3 + 1/3)] = N/3 = 11.333 (df = 9.333) alongside exact 365-day indicator-projection Monte Carlo surrogates (200,000 realizations); (iii) Paper 14-consistent regression-residual Bartlett inference on ε(t) = y(t) − (α̂ + β̂x(t)), where the observed GLOBAL residual lag-1 autocorrelation ρ₁(ε) = 0.6672 matches the theoretical 2/3 boxcar overlap, giving unfloored Neff,resid = N(1 − ρ₁(ε))/(1 + ρ₁(ε)) = 6.79 (df = 4.79) and 200,000 residual-matched AR(1) Monte Carlo surrogates; and (iv) conditional single-cycle phase-only nulls — 200,000 circular real-FFT phase-randomized surrogates (preserving the exact power spectrum and circular autocorrelation of *y* to < 10⁻¹⁴), the exact exhaustive 34-shift circular phase-randomization test (resolution floor 1/34 = 0.0294), 10,000 IAAFT surrogates, and the fundamental annual harmonic (k = 1) anti-phase alignment test — which grant the existence and full amplitude of the annual wave under the null and test phase alignment alone on the folded circle.

**Surrogate Generation Method:** The Step 2.2c inference suite (`scripts/utils/surrogates.py`) evaluates both unconditional noise-structure surrogates (exact 30-day boxcar indicator-projection surrogates on a 365-day circular calendar and regression-residual-matched AR(1) surrogates following Paper 14, Step 2.3) and conditional full-spectrum phase-randomised surrogates. Conditional FFT surrogates preserve the exact discrete power spectrum (and hence circular temporal autocorrelation structure) of the 34-bin time series while randomising all non-DC, non-Nyquist Fourier phases uniformly on [0, 2π) with magnitudes held strictly fixed (< 10⁻¹⁴ error), supplemented by exact exhaustive circular shifts (all 34 lags) and IAAFT surrogates following [Theiler et al. (1992)](#ref-theiler) and Schreiber & Schmitz (1996).

#### 2.3.3 Planetary Event Analysis

**Inference policy:** The ±120-day window is pre-specified, but the free-centre Gaussian fit scans pulse centre and width within each event window; consequently, its nominal Gaussian σ values and conventional Bonferroni/FDR counts are not calibrated for event-specific inference on this autocorrelated seasonal series. The 156-event scan is therefore reported as a descriptive estimator diagnostic only. Additional window sizes (±60, ±90, ±180, ±240) are sensitivity analyses, not inferential tests. Event specificity is evaluated with the estimator- and season-matched controls in §3.3.1.

For each planetary alignment (opposition/conjunction), ±120 days is pre-declared as the primary analysis window, with additional window sizes (±60, ±90, ±180, ±240 days) reported as sensitivity analyses:

- **Primary Window:** ±120 days (pre-declared as primary)

- **Sensitivity Windows:** ±60, ±90, ±180, ±240 days (reported as robustness checks; no inferential claims)

- **Free-centre scan:** Fit a Gaussian within each event window; outputs are descriptive and not treated as event detections

- **Significance Testing:** Amplitude/standard error ratio (σ level)

- **Multiplicity:** Conventional Bonferroni/FDR thresholds are not interpreted as event-level significance for this free-centre scan; matched controls determine event specificity

- **Amplitude Metric:** Modulation depth = |amplitude| / (|baseline| + |amplitude|) × 100%. This bounded ratio describes the fitted curve's pulse amplitude relative to its fitted baseline; it is not an estimate of a planetary event response.

- **Scaling Tests:** Correlation of observed amplitudes with both gravitational (GM/r²) and tidal (M/r³) predictors (Pearson, Spearman, log-log transforms). Absence of scaling is expected due to datum-projection suppression.

- **Estimator- and Season-Matched Null Event Control (Step 2.6):** Identical fixed-centre ±15-day model-free contrasts are computed for all 47 eligible JPL outer-planet oppositions (2000–2024, strictly requiring full ±15-day coverage inside the 2000–2025-06 span, excluding incomplete future Saturn 2025) and compared against both 155 uniform random dates and 1,141 exact same-day-of-year calendar twins in other years (plus 500 one-twin-per-event ensembles) using Mann-Whitney U tests; an estimator-matched free-centre Gaussian SNR control is also evaluated identically on both planetary and null windows.

#### 2.3.4 Geophysical Coupling Analysis

**Chandler Wobble:**

- Rigorous Period Enforcement: Fixed at 433.0 days (canonical)

- Method: Sinusoidal curve fitting to EW/NS ratio vs phase

- Phase resolution: 36 bins (10° increments)

- Coverage: ~21.2 complete cycles (9,218 days / 433 days)

**Nutation:**

- Tested periods: 18.6 years (6,798.4 d main lunar nutation), 1.0 year (365.25 d annual), 0.5 years (182.625 d canonical physical semiannual nutation, plus 182.6 d legacy comparator and 175.7 d GPS draconitic/2 control)

- Estimand and weighting: Pair-level coherence `cos(plateau_phase)` across the complete unfiltered 9,218-day / 165,189,605-pair record (2000-03-01 to 2025-06-30, with the known 35-day source gap 2022-11-27 to 2022-12-31 and zero amplitude censorship; only standard Step 2.1 validity cuts removing 0.0455% distance/duplicate outliers) is folded at each prescribed period into 12 phase bins (30° increments). Within-bin means are pair-weighted; the primary phase-shape regression is an unweighted sinusoid fitted at the exact pair-weighted circular mean phase of each bin (with pair-count-weighted bin fits, bin-averaging sinc deconvolution, outlier-deletion/winsorization stress tests, five-era stability checks, and same-data daily spectral periodograms archived in Step 2.7, `results/outputs/step_2_2_nutation_daily_inputs.csv.gz`).

- Permutation validation: Deterministic 100,000-shuffle permutations of the 12 phase-bin means test phase ordering conditional on exchangeable bin means. The test does not model serial dependence in the daily record or establish replication across nutation cycles.

**Network Coherence:**

- Compute mean field coherence in 90-day windows

- Analyze collective motion patterns via PCA

- Quantify phase synchronization index

#### 2.3.5 Dual-Motion Reference Frame Validation

**Objective:** The orbital velocity correlation (§3.2.1) establishes that spatial anisotropy modulates with Earth's motion, but does not identify the operative reference frame. Two competing physical hypotheses are tested:

- **Galactic Hypothesis:** Modulation driven by Solar System's peculiar motion relative to the local standard of rest (~20 km/s towards Solar Apex: RA=272°, Dec=+30°)

- **Cosmic Hypothesis:** Modulation driven by Earth's motion through the Cosmic Microwave Background rest frame (~369 km/s towards CMB Dipole: RA=168°, Dec=-7°)

**Method - Comprehensive Sky Search:**

**Methodological Note:** This grid search is a *parameter estimation* procedure, not hypothesis testing. The analysis asks "WHICH direction best explains the observed modulation?" (estimating the directional parameter of a single model) rather than "DOES any direction explain it?" (testing 65,341 independent hypotheses). This is analogous to fitting a Gaussian to find its mean—testing many parameter values does not constitute multiple comparisons. The approach follows standard practice in cosmological frame identification (e.g., Planck CMB dipole fitting). Statistical significance is established via permutation testing against random directions, not via the grid search itself.

A blind grid search across 2,701 candidate background velocity vectors was performed:

**Grid Parameters:**

- Right Ascension: 0° to 360° (5° steps) → 73 values

- Declination: -90° to +90° (5° steps) → 37 values

- Total directions tested: 73 × 37 = 2,701

- Background speed: Fixed at 20 km/s (Solar Apex magnitude)

- Higher 5° resolution provides smoother heatmap and finer localization

**Net Velocity Calculation:** For each candidate background vector $(\mathrm{RA}_{\rm bg}, \mathrm{Dec}_{\rm bg})$ and each temporal window:

- Calculate Earth's orbital velocity vector $\mathbf{V}_{\rm orb}(t)$ in ecliptic coordinates using the corrected prograde convention — verified against independent ephemeris checks (velocity toward ecliptic longitude 270° at the March equinox; RA≈192°, Dec≈−5° at perihelion; RA≈12°, Dec≈+5° at aphelion). An earlier pipeline version carried the antiparallel convention; because the predictor $\cos(\mathrm{Dec}_{\rm net})$ is invariant under $\mathbf{V}_{\rm net} \to -\mathbf{V}_{\rm net}$, that convention produced the identical correlation landscape mirrored through the origin (verified to ~10⁻¹⁵), so directional results of earlier versions read at the antipode

- Transform to equatorial coordinates (J2000 frame)

- Calculate background velocity vector $\mathbf{V}_{\rm bg}$ from $(\mathrm{RA}_{\rm bg}, \mathrm{Dec}_{\rm bg}, 20\text{ km/s})$

- Compute net velocity: $\mathbf{V}_{\rm net}(t) = \mathbf{V}_{\rm orb}(t) + \mathbf{V}_{\rm bg}$

- Extract declination: $\mathrm{Dec}_{\rm net} = \arcsin(V_z / |\mathbf{V}_{\rm net}|)$

**Predictor Function:** For geometric consistency with grid search methodology:

- Predictor: $P(t) = \cos(\mathrm{Dec}_{\rm net})$

- Physical basis: High declination → Strong N-S projection, weak E-W

- Low declination → Strong E-W projection, weak N-S

- The EW/NS ratio is sensitive to this geometric projection

**Correlation Analysis:** For each of 2,701 directions:

- Correlate predictor P(t) with observed EW/NS ratios

- Record Pearson correlation coefficient r

- Store as function of (RA, Dec) → Correlation heatmap

**Model Comparison:** Direct head-to-head testing of physical models:

- Best Fit: Highest correlation direction from grid search

- CMB Dipole: Known physical frame (Planck 2018: RA=167.94°, Dec=-6.94°)

- Solar Apex: Galactic motion frame (RA=271.96°, Dec=+30.0°)

- Null: Orbital-only (background at pole, minimal effect)

**Ecliptic Control Test:** To discriminate direction-specific alignment from generic ecliptic-plane preference:

- Ecliptic East Control: RA=90°, Dec=0°

- Ecliptic West Control: RA=270°, Dec=0°

- Orbital-tangent controls: Earth's velocity direction at perihelion (RA≈192°, Dec≈−5°) and aphelion (RA≈12°, Dec≈+5°) — the directions a pure annual-phase readout must select

- Rationale: If the result merely detects "near ecliptic plane" rather than a specific direction, the ecliptic controls should show similar R² to the best fit; if it reads the orbital phase, the aphelion tangent should match within degrees

- Discrimination metric: Signed Pearson r (R² alone is sign-blind: a negative r means the antipodal direction, not the named direction, fits)

**Statistical Validation:**

- **Permutation Test:** 100,000 random sky directions tested to establish empirical null distribution

- **Bootstrap Confidence Intervals:** 1,000 resamples to assess robustness of best-fit correlation

- **Variance Ratio Analysis:** Compare R² values between competing models to quantify relative explanatory power

**Resolution Verification:** To ensure robustness and rule out resolution-dependent artifacts, four grid resolutions were tested spanning a 93-fold range in grid density: 10° (703 directions), 5° (2,701 directions), 2.5° (10,585 directions), and 1° (65,341 directions). Results converged monotonically (r = 0.707, 0.744, 0.744, 0.746) with diminishing returns (+5.1% → +0.04% → +0.38%), indicating asymptotic approach to a correlation limit. Best-fit locations showed stability across all resolutions (RA: 0°→10°→7°→6°; Dec: 0°→+5°→+5°→+4°). All four resolutions consistently identified the same in-ecliptic direction ~160° from the CMB dipole and ~6° from the aphelion velocity tangent, ruling out resolution-dependent artifacts. The 5° resolution captures 99.6% of the achievable correlation while remaining computationally efficient and consistent with standard practice in cosmological frame studies (Planck ~10°; WMAP ~5-10°). Final publication figures use 1° resolution for optimal visualization quality. The systematic monotonic improvement with finer resolution, combined with asymptotic convergence and location stability, indicates the signal is robust rather than a numerical artifact.

**Physical Interpretation:** This methodology provides a descriptive directional-phase characterization and template rejection test. The grid search rejects candidate directions whose templates fail to correlate (such as the Solar Apex at r = +0.006), while evaluating the physical 369.82 km/s CMB dipole template separately from the 20 km/s Solar-apex diagnostic scan. Because scanning 360° of RA on a single 34-bin folded annual cycle freely sweeps annual phase, statistical significance is calibrated by rescanning the full sky on 100,000 autocorrelation-preserving FFT phase-randomized surrogates (Step 2.5).

**Scope of the Grid Search — Direction vs Speed:** The grid scan varies *direction* only (RA, Dec) at a fixed 20 km/s Solar-apex diagnostic scale, using the purely geometric projection cos(Decnet). It therefore characterizes the annual-phase direction (~6° from the aphelion velocity tangent) rather than measuring a physical background speed or establishing a cosmological rest frame. The separate magnitude-channel audit in Step 2.10 shows that while |vCMB + vorb(t)| improves in-sample AIC on GLOBAL alone (ΔAIC = −8.40), it fails hemispheric replication (Southern hemisphere prefers pure |vorb| by ΔAIC = +8.25) and direction/speed uniqueness checks (§3.2.3).

#### 2.3.6 Predictor Selection: Geometric Model Comparison

To identify the coupling mechanism, two competing geometric models were explicitly evaluated for how velocity might modulate the anisotropy field:

- **Model A (Tilt-Angle Rotation):** Assumes the anisotropy ellipse rotates azimuthally to align its major axis with the net velocity vector direction. Predicted EW/NS ratios were calculated based on the geometric projection of a rotating ellipse onto fixed cardinal axes.

- **Model B (Vertical Modulation):** Assumes the spatial anisotropy pattern is relatively stable in azimuthal direction (West-dominant) but modulates in strength based on the vertical component of the net velocity vector (equatorial vs. polar flow). This uses cos(Decnet) as the predictor.

**Result:** Model A failed to show significant correlation (r=-0.029, p=0.87), indicating the anisotropy pattern does not simply rotate with the local velocity vector. Model B showed strong correlation (r=0.746 at 1° resolution, verified across all resolutions from 10° to 1°), indicating the modulation is driven by the polar vs. equatorial character of the velocity field. Consequently, cos(Decnet) was selected as the physically validated predictor for the full grid search.

#### 2.4 Statistical Validation Framework

#### 2.4.1 Null Hypothesis Testing

- **Temporal Shuffle:** Randomize date labels while preserving spatial structure

- **Spatial Shuffle:** Randomize station positions while preserving temporal structure

- **Phase Randomization:** Destroy correlations while preserving power spectra

#### 2.4.2 Multiple Comparison Corrections

- **Bonferroni:** $\alpha_{\rm corrected} = 0.05/N_{\rm tests}$

- **False Discovery Rate:** Benjamini-Hochberg procedure

- **Surrogate & Window-Overlap Testing:** Strictly non-overlapping 30-day/40-day decimated subsets, exact 30-day boxcar window-overlap Bartlett (Neff = 11.33) and 365-day indicator-projection MC (200,000 draws), Paper 14-consistent regression-residual Bartlett (Neff,resid = 6.79) and residual-matched AR(1) MC (200,000 draws), plus conditional single-cycle phase-only FFT (200,000 draws), exact 34-shift circular randomization, and IAAFT (10,000 draws) surrogates

#### Four-Tier Unfloored Inference Hierarchy for Orbital Correlation

- **Tier 1 — Strictly non-overlapping decimated subsets (GLOBAL):** Stepping every 3rd bin (30-day spacing, n = 12, 11, 11) eliminates window overlap (mean residual lag-1 autocorrelation 0.034) and yields r = −0.930, −0.867, −0.857 (two-sided p = 1.19×10⁻⁵, 5.44×10⁻⁴, 7.51×10⁻⁴; 3.37–4.38σ); 40-day spacing (n = 9, 9, 8, 8) yields r = −0.956 to −0.839 (p = 2.10×10⁻⁴ to 4.72×10⁻³)

- **Tier 2 — Exact 30-day boxcar window-overlap inference (GLOBAL):** Analytic Neff,boxcar = 34/3 = 11.33 (df = 9.33) gives t = −5.89, parametric two-sided p = 2.00×10⁻⁴ (3.72σ; directional p = 1.00×10⁻⁴), and 200,000 exact 365-day boxcar-projection MC surrogates give p₂s = 1.5×10⁻⁵ (4.33σ; directional p = 5.0×10⁻⁶, 4.42σ)

- **Tier 3 — Regression-residual Bartlett & AR(1) surrogates (Paper 14 method, GLOBAL):** Observed residual lag-1 autocorrelation ρ₁(ε) = 0.6672 matches the theoretical 2/3 window overlap, giving unfloored Neff,resid = 6.79 (df = 4.79), parametric two-sided p = 0.0091 (directional p = 0.0046; 2.61σ), and 200,000 residual-matched AR(1) surrogates p₂s = 6.5×10⁻⁵ (3.99σ; directional p = 4.0×10⁻⁵, 3.94σ)

- **Tier 4 — Conditional single-cycle phase-only nulls:** Granting the 84.3% annual harmonic amplitude under the null (where raw-series Bartlett Neff,raw = 1.96 ≤ 2), GLOBAL 200,000 FFT phase-randomized surrogates give two-sided p = 0.160 (directional p = 0.080), exhaustive 34-shift circular test gives p = 0.176 (directional p = 0.118), and 10,000 IAAFT surrogates give p = 0.094 (directional p = 0.051); across all three Southern Hemisphere strata (S: r = −0.792; S_Quiet: r = −0.775; S_Storm: r = −0.667), the fundamental annual harmonic locks to perihelion anti-phase within 0.32–0.85° (pphase = 0.0018–0.0047) and ranks #1 of all 34 circular shifts (exact directional p = 0.0294, IAAFT directional p = 0.026–0.030, boxcar MC p₂s = 6.95×10⁻⁴ to 0.011, AR(1) MC p₂s = 0.0081–0.019)

**Interpretation of Unconditional vs. Conditional Nulls:**

- Unconditional window-overlap and residual-ACF tests (Tiers 1–3) ask whether sliding-window estimation noise or red noise can generate the observed r = −0.888 tracking, establishing 3.4–4.4σ significance without artificial Neff floors

- Conditional full-spectrum phase randomization on a 1-year folded curve (Tier 4) holds the annual harmonic amplitude fixed a priori and tests only the 1-parameter phase angle on a single circle (resolution floor 1/34 ≈ 0.0294), which is complemented across all 50 semiannual cycles by the unfiltered 9,218-day period discrimination (182.625 d vs 175.7 d, ΔAIC = −44.1; §3.4.1, §4.1.4)

**Clarification:** Planetary event inference follows the §2.3.3 policy; multi‑window analyses are robustness‑only.

#### 2.4.3 Cross-Validation

- **Leave-One-Station-Out (LOSO):** Verify robustness to single station removal

- **Bootstrap Resampling:** 1,000 iterations for confidence intervals

#### 2.4.4 Empirical Significance Estimation

Headline significance claims use null constructions matched to the data's dependence structure: (i) spectrum-preserving FFT phase-randomized surrogates, exact 34-shift circular phase tests, and IAAFT surrogates for the folded orbital-velocity correlation; (ii) unfloored autocorrelation-corrected effective sample sizes for continuous geophysical correlations; and (iii) phase-bin permutation and daily forced-sinusoid periodograms for nutation fits. Step 2.9 records the planetary catalogue's legacy completed-fit and non-overlap counts descriptively but reports no binomial tail: non-overlapping windows on a shared autocorrelated seasonal series do not establish independent tests. The season-preserving controls in Paper 3, Step 2.6b, test planetary event specificity directly.

#### 2.4.5 Leveraging Multi-Centre Validation

This study builds upon the comprehensive validation framework established in the multi-centre study (Paper 1). Rather than repeating the full validation suite, the previously validated methodology is adopted and extended:

##### Adopted from Paper 1 Validation Framework:

- **Cross-centre consistency:** R² = 0.920-0.970 between CODE, IGS, ESA processing centres

- **Ionospheric null controls:** TID (Traveling Ionospheric Disturbance) exclusion; weak correlation with F10.7 and Kp indices (r = 0.12-0.13, p > 0.29), well below contamination thresholds

- **Comprehensive null testing:** 388 statistical tests across 19 families with temporal/spatial/phase scrambling

- **Hemisphere stratification:** Global and Southern Hemisphere EW/NS ratios trough at perihelion; direct phase-alignment estimators (Papers 1, 3, 14) recover in-phase perihelion troughs across both hemispheres

- **Bootstrap validation:** LOSO/LODO (Leave-One-Day-Out) robustness confirmed

## 3. Results: Multi-Signature Convergence Across a 25.3-Year Baseline

**Empirical Overview.** Analysis of 165,189,605 station-pair observations over 25.3 years (2000-2025) from CODE reveals systematic distance-structured correlations exhibiting long-baseline consistency and multi-signature convergence. Building on the multi-centre study's validated phenomenology, this study documents strong directional dependence, dynamic coupling to Earth's orbital motion, and newly accessible long-period geophysical signatures:

| Observable | Value | Significance |
| --- | --- | --- |
| Temporal Topology Correlation Length (λT) | 4,201 ± 1,967 km (cross-sector dispersion; anchored to CODE 4,549 ± 864 km isotropic exponential fit); azimuth-averaged λ = 3,210 ± 389 km | Sector spread 2,314–7,664 km under legacy initial-bearing sectors (symmetric midpoint-chord baseline axes enforce exact E ≡ W swap invariance); azimuth-averaged exponential R² = 0.945 (Gaussian preferred, R² = 0.965, ΔAIC = 12.8) |
| Anisotropy Strength | 1.981 | ± 0.23 resampling SE; EW/NS = 2.16 (no independence-assumed p-value; pair observations are dependent) |
| Orbital Velocity Correlation | r = −0.888 (Primary) | GLOBAL: non-overlapping 30d subsets r = −0.930 to −0.857 (p = 1.19×10⁻⁵–7.51×10⁻⁴, 3.37–4.38σ); exact 30d boxcar Neff = 11.33, parametric p = 2.00×10⁻⁴ (3.72σ), boxcar MC p₂s = 1.5×10⁻⁵ (4.33σ; dir. p = 5.0×10⁻⁶, 4.42σ); Paper 14 residual Neff,resid = 6.79, parametric p₂s = 0.0091 (2.61σ), AR(1) MC p₂s = 6.5×10⁻⁵ (3.99σ); conditional single-cycle phase-only FFT p = 0.160 (dir. p = 0.080), IAAFT dir. p = 0.051 (raw Neff = 1.96 ≤ 2); Southern S / S_Quiet / S_Storm lock within 0.32–0.85° of 180° anti-phase (pphase = 0.0018–0.0047) and hit exact 1/34 = 0.0294 circular-shift floor (IAAFT dir. p = 0.026–0.030) |
| Directional Search (Orbital Phase) | r = +0.746 (Best fit RA=6°, Dec=+4°, ~6° from aphelion tangent; 1° resolution) | Descriptive scan r=+0.7465 (fixed aphelion-tangent r=+0.7377, ~6° separation; full-sky LEE FFT surrogate p=0.882); physical 369.82 km/s CMB template r=−0.257; Solar Apex null (r=+0.006); Step 2.10 GLOBAL CMB ΔAIC=−8.40 fails Southern hemisphere controls (ΔAIC=+8.25 favouring pure |vorb|) |
| 18.6-Year Nutation Coupling | R² = 0.652 exact-phase (0.592 pair-weighted; 1.36 cycles; cycle-limited) | F-test p = 0.0086 (permutation p = 0.0010) |
| Network Covariance Score | 0.582 (3 components) | p $\lt$ 0.001 |
| Planetary Alignment Coupling | 47 eligible oppositions: no zero-lag ±15d pulse excess (1.07×, p = 0.43; twins p = 0.69) | Estimator- and season-matched control null (GM/r² and GM/r³ also null, p > 0.5), consistent with datum absorption; secondary continuous baseline r = −0.099 (p = 0.032) / exploratory variability r = +0.116 (p = 0.012); 156-event free-centre scan descriptive — see §3.3 |

Note on amplitude scaling: Processed GNSS clock products remove network-wide offsets through least-squares estimation, so any mass-proportional *GM ⁄ r²* signal is largely projected out. The phase-coherent differential metrics used here are sensitive to spatial *gradients*, not absolute potential, and therefore need not inherit simple *GM ⁄ r²* trends (see §4.2).

These findings confirm long-baseline recovery of multi-centre phenomenology over multi-decade timescales and reveal new long-period signatures inaccessible in shorter datasets. The convergence of multiple signatures—from spatial anisotropy to geophysical coupling—provides robust empirical support for systematic gravitational dynamics in GNSS timing networks (the dependence map between signatures is given in §4.1.6). Detailed analyses follow.

### 3.1 Spatial Anisotropy Structure

**Objective**: Replicate the multi-centre study's directional dependence finding (where East-West correlation lengths systematically exceed North-South, typical λEW/λNS ≈ 0.55–2.03 with discussion quoting ~2.75×) over a 25-year baseline to test long-baseline consistency and establish whether this anisotropy is a persistent feature rather than a transient artifact (Claim A).

#### 3.1.1 Directional Correlation Lengths

Replicating the multi-centre study, spatial anisotropy was tested by fitting exponential decay models C(d) = A·exp(-d/λ) + B to station pairs binned by azimuth. Analysis of 165,189,605 station-pair observations reveals pronounced directional variation in correlation decay lengths:

#### Physical Context of Correlation Length

- λT ≈ 4,000 km is Earth-scale (0.6 × Earth's radius)

- Station pairs $\lt$ 2,000 km: Strong coherence (r > 0.5)

- Station pairs 2,000-6,000 km: Moderate coherence (r ≈ 0.2-0.5)

- Station pairs > 8,000 km: Weak coherence (r $\lt$ 0.1)

- This distance dependence is recovered from the complete 25.3-year aggregate

- Suggests a global field affecting clock synchronization

**Comparison to Conventional Effects:**

- Atmospheric Temporal Topology correlation length: ~100-1,000 km

- Tidal deformation: ~20,000 km (global)

- Observed λT is intermediate, suggesting novel coupling

| Direction | λT (km) | R² | Station Pairs | $\sigma_\lambda$ (km) | 95% CI (km) |
| --- | --- | --- | --- | --- | --- |
| North (N) | 2,314 | 0.562 | 27,792,346 | 779 | [1,526, 3,102] |
| Northeast (NE) | 2,540 | 0.859 | 35,185,615 | 411 | [2,129, 2,951] |
| East (E) | 3,206 | 0.753 | 16,068,982 | 801 | [2,404, 4,008] |
| Southeast (SE) | 6,808 | 0.873 | 11,972,421 | 2,119 | [4,689, 8,927] |
| South (S) | 2,718 | 0.729 | 12,247,234 | 780 | [1,938, 3,498] |
| Southwest (SW) | 5,332 | 0.604 | 13,801,875 | 3,123 | [2,209, 8,455] |
| West (W) | 7,664 | 0.746 | 14,283,934 | 4,080 | [3,584, 11,744] |
| Northwest (NW) | 3,028 | 0.546 | 33,837,198 | 1,063 | [1,965, 4,091] |

#### Key Insights from 8-Sector Analysis

**1. Omnidirectional Robustness:**

- *All* sectors show R² > 0.5, demonstrating the exponential decay model fits well in every direction

- This is not an artifact of sparse sampling in one direction—the effect is robust and omnidirectional

- Total of 165.2 million station-pair observations distributed across all 8 sectors (12-35 million observations per sector)

**2. Enhanced Coupling Along Rotational Plane:**

- SE and W sectors have the longest Temporal Topology correlation lengths (6,808 km and 7,664 km)

- These directions align approximately with Earth's rotational plane and orbital motion

- Suggests enhanced coupling along the ecliptic/equatorial plane

**3. Consistent Anisotropy Pattern:**

- 3.3× variation between longest (W: 7,664 km) and shortest (N: 2,314 km) Temporal Topology correlation lengths

- E-W oriented sectors (E, SE, W, SW) consistently show longer λT than N-S oriented sectors (N, NE, S, NW)

- Pattern recovered from the 25.3-year aggregate and stable under leave-one-station-out and bootstrap resampling

**Physical Significance:** The directional variation is statistically significant and persistent. If the correlation structure were driven by purely local, isotropic effects (atmospheric turbulence, ionospheric scattering, instrument noise), all directions would show similar decay lengths. The observed 3.3× difference between West and North suggests the correlation structure exhibits directional dependence that is not explained by isotropic noise sources alone.

#### Key Findings

- **Anisotropy Strength:** 1.981 ± 0.23

- **Coefficient of Variation:** 0.468 (moderate anisotropy)

- **Maximum/Minimum Ratio:** 3.31 (West/North)

- **Mean Temporal Topology Correlation Length:** 4,201 ± 1,967 km (cross-sector mean ± directional dispersion across 8 azimuthal sectors; azimuth-averaged isotropic fit yields λ = 3,210 ± 389 km)

- **Statistical Significance:** anisotropy strength = 1.981 ± 0.23 (resampling SE); sector λT ratios reach 3.31× — far outside any plausible isotropic-noise family. Because station-pair observations are highly dependent (shared stations, shared days), no naïve independence-assumed p-value is quoted; significance is established through the effect size, its resampling interval, and stability under LOSO/bootstrap.

- **E-W/N-S Ratio:** 2.16 (rotation-aligned anisotropy)

**Finding**: Replicating the multi-centre study, EW > NS correlation lengths are again observed. The correlation structure exhibits a large measured anisotropy (strength = 1.981 ± 0.23; EW/NS = 2.16, sector ratio up to 3.31×) that is stable under resampling. Magnitudes are consistent with the multi-centre study within uncertainty; the longer record narrows confidence intervals.

#### 3.1.2 Three-Dimensional Spherical Harmonic Analysis

To characterize the full 3D structure of anisotropy, Temporal Topology correlation lengths were analyzed across 16 spherical bins (azimuth × elevation) and decomposed into spherical harmonic coefficients:

| Component | Magnitude (km) | Physical Interpretation |
| --- | --- | --- |
| Monopole (Y₀₀) | 3,760 | Baseline correlation length (isotropic component) |
| Dipole (Y₁₀, Y₁₁) | 3,742 | Primary directional asymmetry |
| Quadrupole (Y₂₀, Y₂₁, Y₂₂) | 3,706 | Secondary directional structure |

- **Spherical bins analyzed:** 16 (azimuth × elevation grid)

- **3D anisotropy strength:** 1.981 (consistent with 2D analysis)

- **Dipole/monopole ratio:** 0.995 (strong directional preference)

- **Quadrupole/monopole ratio:** 0.986 (secondary structure present)

**Finding**: The 3D spherical harmonic decomposition confirms the 2D directional analysis, revealing a structured anisotropy field dominated by dipole and quadrupole components. The near-unity ratios indicate the anisotropy is not a minor perturbation but a fundamental characteristic of the correlation field structure. This provides independent confirmation of the rotation-aligned directional preference observed in the 8-sector analysis.

#### 3.1.3 Model Form Considerations

For comparability with the multi-centre study, the exponential decay kernel (C(d) = A·exp(-d/λ) + B) is retained for directional analyses. Alternative kernels are also evaluated on the azimuth-averaged *C(d)* curve (Gaussian, squared-exponential, Matérn, power-law) using AIC/BIC and residual diagnostics; results are summarized in §3.1.4. Directional analyses continue to use the exponential kernel for consistency.

#### 3.1.4 Model-Comparison Results

For completeness, seven candidate spatial-correlation kernels were evaluated against the azimuth-averaged *C(d)* curve using weighted least squares over 165.2 million station pairs (29 distance bins spanning 57 to 12,143 km). Model selection employed Akaike and Bayesian information criteria (AIC/BIC). The Gaussian kernel provides the best empirical description (AIC = 142.82, BIC = 146.92, R² = 0.965, ΔAIC = 0.00; amplitude A = 0.091 ± 0.004, scale λ = 3,768 ± 178 km, offset C₀ = −0.003 ± 0.001), with the squared-exponential variant statistically indistinguishable (ΔAIC ≈ 0). The traditional exponential decay model—used in the multi-centre study—is retained for cross-paper comparability rather than because it is selected by the present data (AIC = 155.59, BIC = 159.69, ΔAIC = 12.77, R² = 0.945; amplitude A = 0.126 ± 0.007, scale λ = 3,210 ± 389 km, offset C₀ = −0.010 ± 0.003). Power-law models are decisively ruled out (ΔAIC = 20.3 for cutoff, ΔAIC = 33.0 for pure power law).

| Kernel Model | AIC | BIC | R² | ΔAIC |
| --- | --- | --- | --- | --- |
| Gaussian | 142.82 | 146.92 | 0.965 | 0.00 |
| Squared Exponential | 142.82 | 146.92 | 0.965 | ≈0 |
| Matérn (ν = 2.5) | 145.13 | 149.23 | 0.962 | 2.31 |
| Matérn (ν = 1.5) | 147.36 | 151.46 | 0.959 | 4.54 |
| Exponential | 155.59 | 159.69 | 0.945 | 12.77 |
| Power-Law w/ Cutoff | 163.08 | 168.55 | 0.934 | 20.26 |
| Power-Law | 175.78 | 179.88 | 0.891 | 32.96 |

The Gaussian and squared-exponential kernels offer the most parsimonious fits (ΔAIC ≈ 0, R² = 0.965). The exponential kernel aligns with prior studies and yields an isotropic correlation length of λ = 3,210 ± 389 km (R² = 0.945) on the azimuth-averaged curve, directly comparable to Paper 1's multi-centre range (3,330–4,549 km across CODE, IGS, and ESA); the multi-GNSS MGEX product returns a conditioned scale of λ = 1,925 ± 123 km, and a controlled decomposition on identical station-days bounds the estimator-conditioned share of that offset at ≲±25% with the same band-ordered profile recovered in both product families (Paper 14, Step 3.5), so cross-product consistency is stated at the ~1.0–4.8×10³ km family level. This azimuth-averaged estimate is distinct from the sector-resolved directional analysis (§3.1.1), where partitioning the data into eight azimuthal sectors reveals strong rotational stretching: sector correlation lengths range from 2,314 km (North) to 7,664 km (West), with an unweighted cross-sector mean of 4,201 km and a directional dispersion of ±1,967 km. The ±1,967 km figure represents this physical directional anisotropy across azimuths rather than a single-parameter fit uncertainty. The preference for smooth Gaussian-family curvature over a sharp exponential cusp at short baselines is expected from geodetic network estimation: network zero-mean datum projection and baseline spatial convolution regularize the theoretical field cusp at $r = 0$, shifting the empirical covariance toward Matérn and Gaussian forms without altering the underlying multi-thousand-kilometre correlation scale.

### 3.2 Orbital Velocity Coupling (Primary Detection)

**Objective**: Replicate and strengthen Paper 1's orbital velocity correlation (r = −0.571 to −0.793 across centres over 2.5 years) by extending to a 25.3-year baseline, testing whether this coupling is consistently recovered or degrades over extended timescales (Claim B).

#### 3.2.1 Annual Modulation of Anisotropy

The multi-centre study reported r = −0.571 to −0.793 across centres (CODE r = −0.701, ESA Final r = −0.571, IGS Combined r = −0.793). Over 25.3 years, folding the 30-day sliding windows across the annual cycle yields GLOBAL r = −0.888 (R² = 0.788) at the same perihelion/aphelion phase, with Southern Hemisphere strata S (r = −0.792), S_Quiet (r = −0.775), and S_Storm (r = −0.667) each achieving the #1 most negative alignment out of all 34 possible circular phase shifts (exact directional p = 1/34 = 0.0294). The EW/NS anisotropy ratio was computed in 30-day sliding windows and correlated with Earth's orbital velocity.

**Primary Correlation (Folded 34-Bin Seasonal Cycle):**

- **Metric:** EW/NS ratio vs orbital velocity

- **Pearson r (GLOBAL):** −0.888 (95% CI: [−0.938, −0.805]; R² = 0.788)

- **Tier 1 — Strictly non-overlapping decimated subsets (GLOBAL):** Stepping every 3rd bin (30-day spacing, n = 12, 11, 11) eliminates window overlap (mean residual lag-1 autocorrelation 0.034) and yields r = −0.930, −0.867, −0.857 (two-sided p = 1.19×10⁻⁵, 5.44×10⁻⁴, 7.51×10⁻⁴; 3.37–4.38σ); 40-day spacing (n = 9, 9, 8, 8) yields r = −0.956 to −0.839 (two-sided p = 2.10×10⁻⁴ to 4.72×10⁻³)

- **Tier 2 — Exact 30-day boxcar window-overlap inference (GLOBAL):** Analytic Neff,boxcar = 34 / [1 + 2(2/3 + 1/3)] = 11.33 (df = 9.33) gives t = −5.89, parametric two-sided p = 2.00×10⁻⁴ (3.72σ; directional p = 1.00×10⁻⁴), and 200,000 exact 365-day boxcar-projection MC surrogates give two-sided p = 1.5×10⁻⁵ (4.33σ; directional p = 5.0×10⁻⁶, 4.42σ)

- **Tier 3 — Regression-residual Bartlett & AR(1) surrogates (Paper 14 method, GLOBAL):** Observed regression-residual lag-1 autocorrelation ρ₁(ε) = 0.6672 matches the theoretical 2/3 window overlap, giving unfloored Neff,resid = 6.79 (df = 4.79), parametric two-sided p = 0.0091 (directional p = 0.0046; 2.61σ), and 200,000 residual-matched AR(1) surrogates two-sided p = 6.5×10⁻⁵ (3.99σ; directional p = 4.0×10⁻⁵, 3.94σ)

- **Tier 4 — Conditional single-cycle phase-only nulls (GLOBAL):** Granting the 84.3% annual harmonic amplitude a priori (where raw-series lag-1 ρx = 0.982, ρy = 0.908 give Neff,raw = 1.96 ≤ 2; biased-ACF Neff = 4.75, p = 0.056), 200,000 exact FFT phase-randomized surrogates give two-sided p = 0.160 (directional p = 0.080; spectrum/circular-ACF preservation < 10⁻¹⁴), exact 34-shift circular randomization gives two-sided p = 0.176 (directional p = 0.118), and 10,000 IAAFT surrogates give two-sided p = 0.094 (directional p = 0.051)

- **Southern Hemisphere perihelion-locked replication:** S (r = −0.792), S_Quiet (r = −0.775), and S_Storm (r = −0.667) lock their fundamental annual harmonic to perihelion anti-phase within 0.85°, 0.32°, and 0.51° of 180° (pphase = 0.0047, 0.0018, 0.0028) and each hit the exact 1/34 = 0.0294 circular-shift directional resolution floor (#1 of 34 shifts), corroborated by IAAFT directional p = 0.026–0.030, boxcar MC p₂s = 6.95×10⁻⁴ to 0.011 (2.53–3.39σ), and residual-matched AR(1) MC p₂s = 0.0081–0.019 (2.35–2.65σ)

- **Temporal samples:** 34 folded day-of-year bins (30-day sliding windows stepped every 10 days across 25.3 years)

**Physical Interpretation:** Together with the unfiltered 9,218-day physical semiannual discrimination (182.625 d vs 175.7 d, R² = 0.926 vs 0.359, ΔAIC = −44.1; §3.4.1), this folded annual curve provides a clear kinematic signature of orbital-phase modulation. The shape of the spatial anisotropy systematically changes over the course of a year in lockstep with Earth's orbital velocity. As Earth speeds up near perihelion (January), the E-W correlation length shrinks relative to the N-S length (anisotropy becomes less pronounced). As it slows near aphelion (July), the ratio increases (anisotropy becomes more pronounced). This ≈19% annual modulation (offset ≈ 1.41, amplitude ≈ 0.27) describes the change in the *shape* of the coherence field (λEW/λNS).

**Seasonal Pattern:**

- **Perihelion** (January): EW/NS ratio minimum (~1.03)

- **Aphelion** (July): EW/NS ratio maximum (~1.51)

- **Amplitude:** ≈19% relative modulation (offset ≈ 1.41, amplitude ≈ 0.27; see §3.2.3)

##### Robustness Checks

This correlation survives multiple controls:

- Window size variations (15–60 days): r ranges from −0.82 to −0.89

- Detrending methods (linear, polynomial, spline): consistent results

- Outlier removal strategies: effect persists

- Bootstrap resampling: r = −0.888 ± 0.058 (95% CI: [−0.923, −0.765])

- Strictly non-overlapping 30-day decimated subsets (GLOBAL): r = −0.930, −0.867, −0.857 (two-sided p = 1.19×10⁻⁵ to 7.51×10⁻⁴, 3.37–4.38σ; mean residual lag-1 autocorrelation 0.034)

- Window-overlap & regression-residual inference (GLOBAL): exact 30-day boxcar Neff = 11.33 gives parametric two-sided p = 2.00×10⁻⁴ (3.72σ) and 200k boxcar MC p₂s = 1.5×10⁻⁵ (4.33σ; dir. p = 5.0×10⁻⁶, 4.42σ); Paper 14 regression-residual Neff,resid = 6.79 (ρ₁(ε) = 0.6672) gives parametric p₂s = 0.0091 (2.61σ) and 200k AR(1) MC p₂s = 6.5×10⁻⁵ (3.99σ; dir. p = 4.0×10⁻⁵)

- Conditional single-cycle phase-only nulls & hemispheric replication: granting the 84.3% annual wave amplitude under the null (raw Neff = 1.96 ≤ 2), GLOBAL 200k FFT surrogates give p₂s = 0.160 (dir. p = 0.080), 34-shift circular test gives p = 0.176 (dir. p = 0.118), and 10k IAAFT gives p = 0.094 (dir. p = 0.051); Southern Hemisphere S (r = −0.792), S_Quiet (r = −0.775), and S_Storm (r = −0.667) lock within 0.32–0.85° of 180° anti-phase (pphase = 0.0018–0.0047) and each hit the exact 1/34 = 0.0294 circular-shift directional floor (IAAFT dir. p = 0.026–0.030)

- Temporal samples: 34 folded day-of-year windows (complemented across all 50 semiannual cycles by the unfiltered 9,218-day period discrimination, ΔAIC = −44.1)

**Finding:** Across the 25.3-year folded cycle, the spatial anisotropy structure varies in lockstep with Earth's orbital velocity (GLOBAL r = −0.888, R² = 0.788; non-overlapping 30d subsets p = 1.19×10⁻⁵–7.51×10⁻⁴ [3.37–4.38σ]; exact 30d boxcar Neff = 11.33, p = 2.00×10⁻⁴ [3.72σ], boxcar MC p₂s = 1.5×10⁻⁵ [4.33σ]; regression-residual Neff,resid = 6.79, AR(1) MC p₂s = 6.5×10⁻⁵ [3.99σ]; conditional single-cycle phase-only FFT dir. p = 0.080 / IAAFT p = 0.051; Southern Hemisphere S, S_Quiet, and S_Storm locking within 0.32–0.85° of perihelion anti-phase at exact circular-shift directional p = 0.0294), strongly supporting Claim B. The ≈19% annual modulation of the EW/NS *coherence ratio* (offset ≈ 1.41, amplitude ≈ 0.27) quantifies how this dimensionless anisotropy ratio of correlation lengths varies with orbital phase; it is distinct from the global sector-averaged anisotropy ratio of 2.16 (which aggregates all data). It does not represent a 19% change in underlying atomic clock frequencies Δf/f, which remain at standard GR levels.

#### 3.2.2 Physical Interpretation: Orbital Coupling

**Status and Physical Interpretation:** Orbital velocity and Earth-Sun distance are physically coupled by Kepler's laws (r = −1.000 on Earth's orbit), making them inseparable through partial correlation analysis. The perihelion-locked correlation between the EW/NS anisotropy ratio and Earth's orbital velocity (GLOBAL r = −0.888; Southern Hemisphere S, S_Quiet, and S_Storm hitting the exact 1/34 = 0.0294 circular-shift directional floor) provides coherent evidence for orbital coupling. In the intra-hemisphere exponential-fit stratification (§3.2.4), Southern stations strongly reproduce the global orbital-speed anti-correlation (r = −0.792, exact circular-shift directional p = 0.0294, IAAFT directional p = 0.0287, FFT directional p = 0.058, troughing at Day 3.2 perihelion and peaking at Day 185.8 aphelion, in phase with the Global curve), whereas the dense Northern Hemisphere intra-hemisphere exponential ratio is attenuated (r = +0.246, FFT directional p = 0.84, non-significant; extremum near Day 353.6) because Northern summer (July) mid-latitude daytime ionospheric TEC and tropospheric water-vapor variance across short/medium baselines in Europe and North America depress the unconstrained 20,000-km $\lambda_{\rm EW}$ fit at aphelion. When unconstrained exponential-fit dilution is bypassed using direct cross-spectral coherence and phase-alignment estimators in Paper 3 (Step 2.8, 36-month multi-GNSS raw RINEX: Northern $p = 6.8 \times 10^{-7}$ and $0.021$, Southern $p = 4.8 \times 10^{-6}$, in-phase within $\Delta\phi = +8.5^\circ$) and Paper 14 (Step 3.4, 418-station MGEX: Northern $r = -0.61$, Southern $r = -0.80$, cross-hemisphere $r = -0.61$, in-phase within $\Delta\phi = -32^\circ \pm 30^\circ$), both hemispheres trough at perihelion and peak at aphelion in phase, refuting hemisphere-local seasonal temperature drivers. Evaluated directly on the 9,218-day epoch archive, folding across the 25.3-year draconitic–solar beat cycle attenuates a stationary 351.4-day GPS draconitic amplitude by 98.4% under uniform day weights (47.7% under actual pair-count weights due to 13× network growth from 2000 to 2025), while the unfiltered 9,218-day semiannual scan separates 182.625 d from 175.7 d at ΔAIC = −44.1 (§4.1.4), and the 104-window series shows steady directional structure and consistent mesh coherence (0.58 ± 0.02) across all three solar cycles. The surviving degenerate channel is confined to the global annual solar-geometry family sharing the identical annual period and perihelion phase (perihelion insolation, the global annual ionospheric anomaly), which no annual-period regression can separate from orbital velocity by construction.

**Directional Structure and Velocity-Dependent Coupling:** The pronounced E–W > N–S anisotropy (EW:NS = 2.16, λEW ≈ 5,400 km vs λNS ≈ 2,500 km) provides mechanistic insight into the coupling. If GNSS clock correlations are sensitive to velocity-dependent modulation of spacetime geometry, station pairs aligned parallel to Earth's orbital motion (E–W) should experience stronger time-flow gradients than pairs aligned perpendicular to it (N–S). This is because the velocity vector points along the ecliptic plane (approximately E–W in local coordinates), so the gradient of any velocity-dependent field would be strongest along that direction. Consequently, E–W pairs would maintain phase coherence over longer distances, while N–S pairs would decorrelate more rapidly. This prediction is exactly what is observed: the correlation length is 2–3× longer in the E–W direction. The fact that this directional preference persists across 25 years and correlates with orbital velocity (rather than local seasonal factors) indicates the effect is fundamentally tied to heliocentric dynamics, not local environmental confounders.

#### 3.2.3 Seasonal Baseline Comparison

To test whether the EW/NS anisotropy ratio could be explained by mundane seasonal factors, a baseline model was fit containing only annual (*ω*₁) and semi-annual (*ω*₂) sinusoids plus an offset:

```
Rseasonal(t) = α₀ + α₁sin(ω₁t) + β₁cos(ω₁t)
                 + α₂sin(ω₂t) + β₂cos(ω₂t)
```

#### Physical Interpretation of Results

**What r = −0.888 Means:**

- The ratio EW/NS varies systematically with Earth's orbital velocity

- When Earth moves fastest (perihelion, ~30 km/s), EW/NS ratio is lowest

- When Earth moves slowest (aphelion, ~29 km/s), EW/NS ratio is highest

- This 19% modulation reflects velocity-dependent spacetime geometry effects

**What this does *not* mean:**

- *Not* a 19% change in atomic clock frequencies (Δf/f remains at GR levels)

- *Not* a violation of energy conservation

- *Not* a direct measurement of spacetime curvature

**What It Suggests:**

- Phase coherence between station pairs shows velocity-dependent modulation

- The EW/NS anisotropy ratio peaks at aphelion (lowest orbital speed) and reaches its minimum at perihelion (highest orbital speed)

- N-S oriented pairs show less sensitivity to orbital velocity changes

- Consistent with theories predicting velocity-dependent time-flow gradients

The best-fit seasonal model has amplitude 0.27 about an offset of 1.41 (amplitude/offset ≈ 19.1%). Note that this ≈19% is an *amplitude-to-mean ratio*, not a variance explained (R²). In contrast, the orbital-velocity model explains nearly all systematic variance:

- **Orbital model:** Pearson r = −0.888, R² = 0.788, non-overlapping 30d subsets p = 1.19×10⁻⁵–7.51×10⁻⁴ (3.37–4.38σ), exact 30d boxcar Neff = 11.33 p = 2.00×10⁻⁴ (3.72σ; boxcar MC p₂s = 1.5×10⁻⁵, 4.33σ), residual AR(1) MC p₂s = 6.5×10⁻⁵ (3.99σ), conditional phase-only FFT directional p = 0.080 / IAAFT p = 0.051 (Southern S / S_Quiet / S_Storm <1° perihelion anti-phase lock pphase = 0.0018–0.0047, exact circular-shift directional p = 0.0294)

- **Seasonal model:** an unconstrained annual harmonic can reproduce generic annual structure. The orbital-speed template provides the physically constrained fit, explaining 78.8% of the variance with phase and waveform fixed by celestial mechanics.

**Conclusion:** The orbital-speed template provides the physically constrained fit, explaining 78.8% of the variance with the phase and waveform fixed by celestial mechanics. Combined with directional anisotropy, same-phase hemispheric response and the in-ecliptic orbital-phase direction (§3.2.6), this supports the TEP interpretation as velocity-dependent Temporal Shear rather than an unconstrained seasonal coincidence.

**Velocity-tracking versus calendar-phase discrimination (Step 2.10).** The formal comparison is now registered. On the identical 34-bin GLOBAL seasonal series, seven templates were compared — *A(t) = a + b|vorb(t)|* (heliocentric velocity, phase and waveform fixed by celestial mechanics), a kinetic proxy *a + b|vorb|²*, the CMB-rest-frame net speed *a + b|vCMB + vorb(t)|* (direction and speed fixed a priori by the Planck 2018 dipole — 369.82 km/s toward RA = 167.94°, Dec = −6.94° — with zero free phase), a drift composite *a + b|vorb| + c|vCMB + vorb|*, a free-phase annual sinusoid, an annual+semiannual seasonal baseline, and a velocity+semiannual hybrid — with R², adjusted R², AIC/BIC, nested incremental F-tests, contiguous-block held-out prediction error, and a 20,000-draw circular phase-shift calibration. Four results qualify the headline correlation:

- **In-sample, a free-phase annual sinusoid fits marginally better on GLOBAL** (R² = 0.856 vs 0.788; ΔAIC = 11.2, ΔBIC = 9.7 in favour of the sinusoid despite its extra parameter). The seasonal series contains harmonic structure — a mid-plateau dip near aphelion — that the pure *|v|* waveform cannot express; the annual basis adds significant variance beyond *v* (F = 8.3, p = 1.4×10⁻³), while *v* adds nothing beyond the free-phase annual basis on GLOBAL (F = 1.6, p = 0.21).

- **Held-out prediction reverses the ordering in the hemispheric strata.** Under five-fold contiguous-block cross-validation, the fixed-phase velocity template out-predicts the free sinusoid in both Southern (RMSE 0.353 vs 0.386, where R²v = 0.63) and Northern (0.538 vs 0.656) series; only the composite GLOBAL series retains the sinusoid's edge (0.105 vs 0.125). The sinusoid's in-sample advantage on GLOBAL is also atypically *small* under phase randomization: 76% of circularly shifted nulls produce a larger sinusoid advantage than observed (one-sided p ≈ 0.24), consistent with the seasonal waveform being genuinely phase-locked near the Keplerian template rather than arbitrary in phase.

**Exploratory GLOBAL-only CMB net-speed cue fails hemispheric and uniqueness controls.** On the composite GLOBAL series alone, the a-priori template *|vCMB + vorb(t)|* correlates at r = −0.914 (R² = 0.835), improving in-sample AIC over heliocentric *|vorb(t)|* by ΔAIC = −8.40 (ΔBIC = −8.40; held-out CV RMSE 0.095 vs 0.125). However, this GLOBAL preference is *not* confirmed across the analysis's own hemispheric and quiet-day strata, nor is it unique in direction or speed:

| Stratum | R² (Mv) | R² (Mcmb) | r (Mcmb) | ΔAIC (Mcmb − Mv) | 5-fold CV RMSE (Mv vs Mcmb) |
| --- | --- | --- | --- | --- | --- |
| GLOBAL | 0.788 | 0.835 | −0.914 | −8.40 | 0.1254 vs 0.0952 |
| S_HEMI | 0.627 | 0.524 | −0.724 | +8.25 (favours Mv) | 0.3527 vs 0.3694 |
| S_QUIET | 0.601 | 0.511 | −0.715 | +6.90 (favours Mv) | 0.3520 vs 0.3591 |
| N_HEMI | 0.060 | 0.069 | +0.263 | −0.33 (negligible) | 0.5379 vs 0.5284 |
| N_QUIET | 0.039 | 0.028 | +0.168 | +0.37 | 0.5823 vs 0.5784 |

Furthermore, on a 5° sky scan at fixed 369.82 km/s (`global_frame_uniqueness_audit`), the CMB direction ranks 206th of 2,376 tested directions (AIC = −163.34 vs. best RA=0°, Dec=0° AIC = −169.31, r = +0.928), and increasing the background speed monotonically from 0 to 1,000 km/s slightly lowers AIC (−154.94 to −163.80) with no distinguished optimum at 369.82 km/s. Accordingly, the GLOBAL net-speed improvement is reported strictly as an exploratory seasonal-phase cue motivating epoch-resolved daily/weekly anisotropy tests — not as a CMB-frame identification or independent confirmation of Paper 33's sub-diurnal dipole result. Where the orbital modulation is cleanest (Southern hemisphere), the pure heliocentric orbital-speed template *|vorb(t)|* clearly outperforms the CMB composite.
- **The Keplerian asymmetry discriminator is underpowered at seasonal resolution.** The non-sinusoidal variance fraction of *|vorb(t)|* over an eccentric orbit is 6.9×10⁻⁵ at this binning; the data projection onto that component is null (t = −1.26). Waveform-shape and rest-frame discrimination therefore require an epoch-resolved (daily/weekly) anisotropy series rather than the 34-bin seasonal profile — a registered next-step computation on the un-binned pair-level series.

The discriminating evidence for the velocity interpretation thus rests on phase-locking near perihelion/aphelion, held-out predictive superiority of the fixed-phase heliocentric orbital template in both hemispheres (especially Southern hemisphere, R² = 0.627, ΔAIC = +8.25 over Mcmb), and the descriptive in-ecliptic aphelion-tangent alignment — not on a CMB-frame identification or superior in-sample fit over a free-phase sinusoid on the composite GLOBAL profile.

#### 3.2.4 Control Analyses: Hemisphere & Space Weather Stratification

To rigorously test for environmental confounding, the 25-year dataset was stratified by hemisphere and geomagnetic activity (Space Weather). The results confirm the signal's robustness:

| Control Test | Result | Implication |
| --- | --- | --- |
| **Hemisphere Stratification** | Southern: r = −0.792, exact circular-shift directional p = 0.0294, IAAFT directional p = 0.0287, FFT directional p = 0.058 (trough Day 3.2 perihelion, peak Day 185.8 aphelion, in-phase with Global r = −0.888)
Northern (unconstrained λ fit): Mv r = +0.246, FFT directional p = 0.84 (Mcmb r = +0.263; attenuated by July mid-latitude summer TEC/troposphere and quartz-receiver L1 VTEC steering admittance documented in Paper 40, B40-TEP-QTZ; resolved in-phase in Paper 3 Step 2.8, Δφ = 8.5°, and Paper 14 Step 3.4, rN = −0.61, rS = −0.80, Δφ = −32° ± 30°) | Southern and Global sets lock to perihelion/aphelion; direct phase-alignment estimators confirm in-phase northern and southern modulation. |
| **Space Weather (Quiet)** | Signal persists in "Quiet" geomagnetic conditions (Kp $\lt$ 3). N_Quiet λEW ≈ 3917 km vs N_Storm λEW ≈ 6227 km. | Signal is not driven by ionospheric storm turbulence; it is a background feature. |
| **Oscillator-Tier & Band Control (Step 2.12; 2023–2025 CODE, 44.34M pairs)** | Hann-windowed 500–5,000 km phase alignment ($\cos\arg Z_{ij}$) stratified by Paper 40 oscillator tier across full $[10, 500]\,\mu\text{Hz}$ and solar/lunar-excised subdiurnal $[35, 500]\,\mu\text{Hz}$ ($33\text{ min–}7.9\text{ h}$) bands:
• Tier 3/4 primary atomic pairs (H-maser/Cs/UTC, 2.95M pairs, excluding Tier 2 Rb-VCXOs): static distance-matched anisotropy remains positive ($\langle\Delta C_{\text{DM}}\rangle = +0.0104$ in $[10, 500]\,\mu\text{Hz}$, strengthening to $+0.0260$ in $[35, 500]\,\mu\text{Hz}$). Full-band $[10, 500]\,\mu\text{Hz}$ $\Delta C$ vs $|v_{\text{orb}}|$ is driven positive by 1–2 cpd solar/orbit-boundary harmonics (Global $r = +0.809$, DM $+0.853$; NH $+0.744$, DM $+0.792$; SH $+0.856$, dropping to DM $+0.165$ across $2.0/8$ occupied radial bins). Excising 1–2 cpd harmonics ($[35, 500]\,\mu\text{Hz}$) removes the positive inversion: model-free $r = -0.355$ Global, $-0.277$ NH, $-0.821$ SH (30d decimated $p \le 0.0041$), while 3-yr distance-matched atomic modulation attenuates to baseline noise (Global DM $r = -0.066$, NH $+0.070$, SH $-0.430$ on $2.0/8$ bins).
• Tier 1 pure quartz pairs (21.87M pairs): lock in-phase across both hemispheres in $[10, 500]\,\mu\text{Hz}$ (Global $r = -0.879$, DM $-0.857$; NH $-0.865$, DM $-0.820$; SH $-0.870$, DM $-0.863$) and retain perihelion-trough locking in solar/lunar-free $[35, 500]\,\mu\text{Hz}$ (Global $r = -0.744$, DM $-0.734$; SH $r = -0.827$, DM $-0.811$, exact circular-shift directional $p = 0.0294$; NH $r = -0.492$, DM $-0.479$; all-clock $[35, 500]\,\mu\text{Hz}$ Global DM $r = -0.849$, SH DM $-0.888$, NH DM $-0.607$). | Resolves two diagnostic artifacts: (1) Hann windowing recovers in-phase Southern and Northern quartz perihelion troughs that rectangular-FFT boundary leakage previously masked, and (2) excising 1–2 cpd harmonics confirms robust static $\text{EW} > \text{NS}$ coherence ($\langle\Delta C_{\text{DM}}\rangle = +0.0260$) on pure H-maser/Cs/UTC pairs while showing that their $+0.85$ full-band perihelion peak arises from diurnal/semidiurnal harmonics (with SH distance-matching sparse at $2.0/8$ occupied bins across 17 SH atomic stations), whereas subdiurnal $[35, 500]\,\mu\text{Hz}$ perihelion-trough modulation persists in-phase across both hemispheres of the global and quartz subnetworks. |

#### 3.2.5 Symmetry Breaking: The Vector vs. Scalar Argument

#### Kinematic Test: Symmetry Breaking

A physical argument for kinematic coupling is the observed symmetry breaking:

- **Purely Isotropic Scalar Model:** If the driver were a scalar field with no spatial gradient (e.g., a uniform temperature or solar-distance effect), the effect would be isotropic—uniform in all directions.

- **Directional Models:** Both a kinematic vector projection (velocity $\vec{v}$) and a directional scalar-field gradient (such as $\Sigma_\mu = \nabla_\mu \ln A$ in the conformal TEP sector) produce anisotropic effects aligned with the gradient or motion direction.

**Observation:** The data shows strong directionality (West > North).

**Conclusion:** The anisotropy rules out a purely isotropic scalar-only model. It remains compatible both with a kinematic vector projection and with a directional scalar-field gradient such as $\Sigma_\mu = \nabla_\mu \ln A$. Discriminating these possibilities requires explicit pairwise projection kernels.

**Visual Proof:** The Global (r = −0.888) and Southern Hemisphere (r = −0.792) EW/NS series trough at perihelion and peak at aphelion (§3.2.4); while the unconstrained CODE Northern exponential ratio is attenuated by July mid-latitude summer TEC/troposphere (r = +0.246, p = 0.84), direct phase-alignment estimators in Paper 3 and Paper 14 recover in-phase perihelion troughs in both hemispheres, refuting anti-phased local seasonal weather.

#### 3.2.6 Dual-Motion Geometric Validation: Fixed-Frame Templates vs. Orbital Phase

#### Coordinate System Note

This section uses *celestial equatorial coordinates (RA/Dec, J2000 epoch)* to identify the reference direction for *temporal modulation* of the spatial anisotropy pattern. This is distinct from the spatial anisotropy analysis (§3.1), which uses *local azimuth coordinates* (compass directions) to describe the static geometric pattern. Under the corrected orbital-velocity convention (§2.3.5), the temporal modulation couples to RA≈6° in celestial coordinates — near Earth's orbital velocity tangent at aphelion, in the ecliptic plane.

**Objective:** The strong orbital velocity correlation (§3.2.1) establishes that Earth's 30 km/s orbital motion modulates the anisotropy. The directional search tests which sky direction, treated as a fixed background vector added to the orbital velocity, best reproduces the annual modulation phase. Three competing interpretations are tested:

- **Galactic Hypothesis:** The Solar System's peculiar motion relative to the local standard of rest (~20 km/s towards Solar Apex: RA=272°, Dec=+30°)

- **Cosmic Hypothesis:** Earth's motion through the Cosmic Microwave Background rest frame (~369 km/s towards RA=168°, Dec=-7°)

- **Orbital-Phase Hypothesis:** The modulation phase itself, whose directional encoding in this template lies along Earth's orbital velocity tangent at the phase extremum (aphelion: RA≈12°, Dec≈+5°)

**Method:** A comprehensive sky search was performed across 2,701 candidate background velocity vectors (5° grid), calculating the net velocity (orbital + background) for each temporal window and correlating the predicted anisotropy modulation with observed EW/NS ratios. The orbital velocity term uses the corrected prograde convention, verified against independent ephemeris checks (velocity toward ecliptic longitude 270° at the March equinox; RA≈192°, Dec≈−5° at perihelion). This grid search is blind to both the Solar Apex and CMB Dipole locations, allowing the data itself to identify the preferred reference direction.

#### Technical Implementation

For each candidate background vector (RA, Dec):

- Calculate Earth's orbital velocity vector (rotating in ecliptic plane)

- Add background velocity vector → Net velocity

- Compute predicted declination: Decnet = arcsin(Vz / |Vnet|)

- Predictor function: cos(Decnet)

- Correlate predictor with observed EW/NS ratios → r(RA, Dec)

**Results:**

| Background Model | RA / Dec | Correlation (r) | R² | Angular Separation from Best |
| --- | --- | --- | --- | --- |
| **(a) Best Fit (Grid Search)** | 6° / +4° | **+0.746** | **55.7%** | 0.0° |
| **(b) CMB Dipole (369.82 km/s)** | 168° / -7° | **−0.257** (20 km/s toy: −0.546) | **6.6% (weak anti-phase)** | 161.8° |
| **(c) Solar Apex (Galactic)** | 272° / +30° | +0.006 | 0.003% | 91.5° |
| Null (Orbital Only) | 0° / +90° | +0.005 | 0.003% | 86.0° |
| **(d) Aphelion velocity tangent** | 12° / +5° | *orbital-phase reference direction* | 6.0° |

**Figure 7: Reference direction identification via comprehensive sky search.** 
Correlation strength (r) between predicted and observed anisotropy modulation across 65,341 candidate background velocity directions (1° resolution grid, representing ultra-high resolution verification; primary analysis performed at 5° resolution with 2,701 directions), under the corrected prograde orbital-velocity convention. 
Markers: (a) Best-fit direction (RA=6°, Dec=+4°, r=0.746), (b) CMB dipole control (RA=168°, Dec=-7°, 162° separation — anti-phase), (c) Solar apex control (RA=272°, Dec=+30°, 92° separation), and (d) Earth's aphelion-velocity tangent (RA≈12°, Dec≈+5°, 6° separation). 
The correlation peak lies in the ecliptic plane near Earth's orbital velocity tangent at aphelion (fixed aphelion-tangent r=+0.7377 vs scan max r=+0.7465 at the 20 km/s diagnostic speed). The Solar Apex hypothesis is excluded outright (r=+0.006), while the physical 369.82 km/s CMB-dipole template yields weak anti-phase correlation (r=−0.257, R²=6.6%). Multi-resolution verification across four independent resolutions (10°, 5°, 2.5°, 1°) spanning a 93-fold range in grid density shows stable in-ecliptic coordinate localization (Supplementary Table S1).
Color scale shows Pearson correlation coefficient. Viridis colormap chosen for perceptual uniformity and accessibility.

**Statistical Validation:**

- **Look-Elsewhere-Corrected Full-Sky Surrogates & Fixed-Template Tests (Step 2.5):** Because the 34 seasonal windows span a single folded annual cycle, scanning RA across all 360° freely sweeps annual phase. Rescanning the full 5° sky grid on 100,000 autocorrelation-preserving FFT phase-randomized surrogates yields a surrogate 95th-percentile scan maximum of r=0.935 and a scan-corrected p-value of p=0.882 (demonstrating that comparing a scan-selected maximum to single random directions is invalid as a detection p-value). For fixed zero-free-parameter templates without sky scanning, the aphelion-velocity tangent (RA=11.9°, Dec=+5.1°) achieves r=+0.7377 (top 26/65,341 = 0.04% of grid directions on the fixed seasonal curve; exact circular-shift one-sided rank 4/34, p=0.118; FFT surrogate one-sided p=0.141, and p=0.080 for pure orbital speed |vorb|). The directional map is therefore reported as a descriptive annual-phase localization complementing the primary 25-year orbital-speed correlation (GLOBAL r=−0.888; Southern Hemisphere exact circular-shift directional p=0.0294).

- **Bootstrap 95% CI:** r ∈ [0.566, 0.882] from 1,000 resamples of the 1° scan peak.

- **Template Comparison (Physical Speeds):** Evaluated at the physical Planck-2018 CMB dipole speed of 369.82 km/s, the CMB-apex template gives r=−0.257 (R²=6.6%, weak anti-phase; r=−0.546 occurs only under the 20 km/s Solar-apex toy speed comparator), while the Solar Apex template at 20 km/s is null (r=+0.006, R²=0.003%). As shown in §3.2.3 (Step 2.10), the GLOBAL-only CMB net-speed improvement (ΔAIC=−8.40) does not replicate in Southern hemisphere controls (ΔAIC=+8.25 in favour of pure heliocentric |vorb|) and is non-unique in direction and speed, so neither the direction scan nor Step 2.10 establishes a CMB-frame identification.

- **Resolution Convergence:** Multi-resolution verification across four independent resolutions (10°: r=0.707, 703 directions; 5°: r=0.744, 2,701 directions; 2.5°: r=0.744, 10,585 directions; 1°: r=0.746, 65,341 directions) shows monotonic convergence with diminishing returns (+5.1% → +0.04% → +0.38%), spanning a 93-fold range in grid density. Best-fit locations show stability across all resolutions (RA: 0°→10°→7°→6°; Dec: 0°→+5°→+5°→+4°), consistently locating the annual-phase peak ~6° from the aphelion velocity tangent.

#### Physical Interpretation

**Frame Discrimination:** The Solar Apex hypothesis is excluded: the Solar Apex vector (+30° Dec) predicts N-S anisotropy, directly contradicting the observed E-W dominance (EW/NS = 2.16), and its template correlation is null (r=+0.006). At the physical 369.82 km/s CMB dipole speed, the CMB-apex template yields weak anti-alignment (r=−0.257, R²=6.6%; the larger r=−0.546 is strictly a 20 km/s toy-speed artifact). The recovered descriptive peak (RA = 6°, Dec = +4°) lies ~6° from Earth's aphelion velocity tangent, encoding the annual phase of the heliocentric orbital-speed modulation. Because the GLOBAL-only Step 2.10 CMB net-speed preference (ΔAIC=−8.40) fails in the Southern hemisphere (ΔAIC=+8.25 favouring pure |vorb|) and is non-unique across sky directions (CMB rank 206/2,376) and speeds, this 34-bin seasonal analysis does not establish a CMB-frame identification.

**Directional Alignment:**

- Aphelion velocity tangent: RA≈12°, Dec≈+5° (6.0° from best fit — fixed zero-free-parameter r=+0.738)

- CMB dipole direction (369.82 km/s): RA=168°, Dec=−7° (r=−0.257, R²=6.6%; 161.8° separation — not identified as the coupling frame)

- Orbital velocity: ~30 km/s (robust hemisphere-validated annual modulator, GLOBAL r=−0.888, Southern r=−0.79)

- Solar Apex direction: RA=272°, Dec=+30° (rejected, r=+0.006, 91.5° separation)

The observed coupling tracks Earth's heliocentric orbital-velocity modulation, not the Solar Apex direction. Note: the grid scan fixes background speed at 20 km/s and uses a direction-only predictor (cos(Decnet)), so it characterizes the annual-phase direction rather than establishing any physical background speed or cosmological rest frame (§2.3.5).

**Geometric Alignment:** The descriptive best-fit direction (RA=6°, Dec=+4°) sits in the ecliptic plane ~6° from the aphelion velocity tangent across 65,341 tested directions at 1° resolution, with coordinate stability (RA: 0°→10°→7°→6°; Dec: 0°→+5°→+5°→+4°) across four resolutions (10°, 5°, 2.5°, 1°).

**Hemisphere Pattern:** In the unconstrained 20,000-km exponential ratio, Southern Hemisphere stations show strong orbital-speed anti-correlation (r = −0.792, exact circular-shift directional p = 0.0294, IAAFT directional p = 0.0287; trough at Day 3.2 perihelion, peak at Day 185.8 aphelion) matching the Global series (r = −0.888) and favouring pure heliocentric |vorb| over the CMB composite by ΔAIC = +8.25, while the dense Northern intra-hemisphere exponential fit is attenuated by July summer mid-latitude atmospheric/ionospheric variance (r = +0.246, FFT directional p = 0.84; resolved in-phase at aphelion by direct phase-alignment estimators in Paper 3 Step 2.8, Δφ = 8.5°, and Paper 14 Step 3.4, rN = −0.61, rS = −0.80, Δφ = −32° ± 30°).

**Geometric Model Selection:** Two models were tested at the 20 km/s diagnostic scale: (1) Full tilt-angle rotation (anisotropy ellipse rotates to follow velocity direction) → r=−0.029, p=0.87. (2) Vertical modulation (cos(Dec) captures equatorial vs polar flow) → descriptive peak r=+0.7465 (full-sky LEE FFT surrogate p=0.882; fixed aphelion-tangent r=+0.7377). The spatial pattern maintains directional stability (East-West dominant) while its ratio modulates annually with Earth's orbital velocity.

**Figure 8: Annual-phase fit and fixed-frame control comparison.**
**Top panel:** Observed EW/NS correlation ratios (gray points) across 34 day-of-year windows (each aggregating 25.3 years of data at that orbital phase), overlaid with predictions from the physical 369.82 km/s CMB-dipole template (blue, r=−0.257, R²=6.6%) and Solar Apex model (red dashed, r=+0.006, R²≈0).
**Middle panels:** Residual distributions for both models, with shaded ±1σ regions.
**Bottom panels:** Predicted vs observed scatter plots demonstrating the weak anti-phase physical CMB-template correlation (r=−0.257; r=−0.546 only at the 20 km/s toy speed) and near-zero Solar Apex correlation (r=+0.006).
The 1:1 line (dashed) indicates perfect prediction. The best-fit descriptive direction lies ~6° from the aphelion velocity tangent; neither the direction scan nor the hemispheric controls of Step 2.10 establish a CMB-frame identification.

**Alternative Hypothesis Testing:**

- **Full-Sky Look-Elsewhere Calibration:** 100,000 FFT phase-randomized full-sky rescans return scan-corrected p=0.882, showing that the sky-search maximum is a descriptive phase readout rather than an independent detection; empirical weight rests on the perihelion-locked orbital-speed modulation (GLOBAL r=−0.888; Southern S / S_Quiet / S_Storm exact circular-shift directional p=0.0294), fixed-template consistency, and the unfiltered 9,218-day semiannual period separation (ΔAIC=−44.1).

- **Seasonal Environmental:** Hemisphere test (§3.2.4) shows Southern and Global series lock to perihelion/aphelion, with direct phase-alignment estimators confirming in-phase Northern modulation in Papers 3 and 14.

- **Galactic Motion:** Solar Apex correlation is negligible (r=+0.006), inconsistent with the galactic hypothesis.

- **CMB Frame (Unconfirmed):** Evaluated at the physical 369.82 km/s dipole speed, the CMB-apex template gives weak anti-alignment (r=−0.257, R²=6.6%), and Step 2.10's GLOBAL-only ΔAIC=−8.40 preference fails Southern hemisphere controls (ΔAIC=+8.25 favouring pure |vorb|) and direction/speed uniqueness checks.

- **Network Artifacts:** The signal locks to orbital apsides and equatorial geometry, not local meridian or station-id artifacts.

**Finding:** Under the corrected orbital-velocity convention, the anisotropy modulation's descriptive best-fit direction at 1° resolution (20 km/s diagnostic speed) is RA = 6°, Dec = +4° (scan r = +0.7465; fixed zero-free-parameter aphelion-tangent r = +0.7377, top 26/65,341 directions on the fixed seasonal curve) — 6° from Earth's orbital velocity tangent at aphelion, 161.8° from the CMB dipole apex, and 91.5° from the Solar Apex (r = +0.006, R² ≈ 0.003%). Evaluated at the physical 369.82 km/s dipole speed, the CMB-apex template is weak and anti-aligned (r = −0.257, R² = 6.6%; r = −0.546 arises only under the 20 km/s toy speed comparator). Rescanning the full sky across 100,000 autocorrelation-preserving FFT phase-randomized surrogates yields a look-elsewhere-corrected p = 0.882 (surrogate 95th percentile r = 0.935), confirming that the sky scan is a descriptive annual-phase localization of the same anisotropy-modulation series analyzed in §3.2.1–3.2.4 rather than an independent p<10⁻⁵ detection. Combined with Step 2.10's hemispheric audit (where Southern stations favour pure heliocentric |vorb| over |vCMB + vorb| by ΔAIC = +8.25), the 25.3-year seasonal series robustly supports heliocentric orbital-speed coupling while leaving cosmological rest-frame discrimination open for epoch-resolved daily/weekly analyses.

### 3.3 Planetary Event Responses

**Objective**: Test whether the coherence field responds to transient gravitational configurations and evaluate estimator specificity on the seasonal series (Claim D, secondary evidence).

**Note**: Planetary alignment testing in processed GNSS clock products separates into two distinct regimes: (1) an estimator- and season-matched control suite (Step 2.6) on all 47 eligible JPL outer-planet oppositions (Jupiter and Saturn, 2000–2024; strictly excluding incomplete future Saturn 2025), which applies identical fixed-centre ±15-day model-free contrasts to planetary events, 155 uniform random dates (ratio 1.07×, Mann-Whitney p = 0.43), and 1,141 exact same-DOY seasonal calendar twins (p = 0.69; 500 one-twin-per-event ensembles median p = 0.64), plus an identical free-centre Gaussian SNR control on both groups (1.20 vs 1.00, p = 0.41); and (2) the broader 156-event alignment catalogue (including 80 rapid Mercury conjunctions) evaluated with an unconstrained ±120-day Gaussian pulse estimator. Both regimes show that narrow zero-lag static-potential pulses are not present in datum-projected clock products, consistent with the GM/r² (p = 0.76) and GM/r³ (p = 0.52) scaling nulls (§3.3.3) and Paper 3's season-preserving calendar-twin controls (Step 2.6b). Any residual planetary-sector sensitivity is therefore restricted to the weak continuous daily potential baseline (§3.5.2, mean coherence r = −0.099, p = 0.032; exploratory variability r = +0.116, p = 0.012) rather than discrete event-locked opposition impulses.

#### 3.3.1 Baseline Free-Centre Catalogue Audit (156 Events) and Matched-Null Validation

**Reporting policy:** The ±120-day catalogue outputs are descriptive free-centre fit diagnostics. No multiplicity-adjusted event detections are inferred from this search; event specificity is evaluated with the matched controls below.

The historical 156-event catalogue run completed 128 fits and left 28 failures caused by an initial amplitude guess at a closed fit boundary; its 56 nominal ≥2σ results were counted against all 156 scheduled events. An event-level replay using the interior initialization now in Step 2.2 fits all 156 windows and returns 68 nominal ≥2σ fits (38 ≥3σ). These are free-centre estimator outputs, not calibrated event-detection counts: the fitted centre and width are searched within each ±120-day window on the same autocorrelated seasonal series. Their event-specific interpretation is therefore determined by the matched controls below, which find no opposition-date excess:

| Planet | Total Events | Nominal replay fits (≥2σ) | Fraction of scanned windows |
| --- | --- | --- | --- |
| Mercury | 80 | 41 | 51.3% |
| Venus | 16 | 4 | 25.0% |
| Mars | 12 | 6 | 50.0% |
| Jupiter | 23 | 8 | 34.8% |
| Saturn | 25 | 9 | 36.0% |
| Total | 156 | 68 (38 ≥3σ) | 43.6% |

#### 3.3.2 Modulation Depth Distribution

**Definition:** Two descriptive quantities characterize the fitted free-centre Gaussian curves across the 128 completed legacy fits (and 156 interior-initialization replay fits). *Absolute coherence-scale amplitude* (100|A|) ranges from 0.09–10.0%, typically 0.3–4.0%, with mean 1.2%. *Normalized modulation depth* (D = 100|A|/(|B|+|A|)) ranges from 14–86%, with mean 52.6% (51.8% across all 156 replay fits). Both are measured in coherence units (dimensionless correlation strength), not in frequency units (Δf/f).

Across the completed legacy catalogue windows, the fitted modulation depths are distributed by planet as follows:

| Planet | Mean Normalized Depth (%) | Max Normalized Depth (%) | Mean σ Level | Max σ Level |
| --- | --- | --- | --- | --- |
| Mercury | 53.8% | 85.8% | 2.36σ | 7.0σ |
| Jupiter | 51.3% | 85.1% | 2.25σ | 5.6σ |
| Saturn | 53.5% | 75.4% | 1.84σ | 4.6σ |
| Mars | 58.3% | 73.4% | 2.13σ | 3.6σ |
| Venus | 44.3% | 65.7% | 1.77σ | 4.3σ |
| All Planets | 52.6% | 85.8% | 2.18σ | 7.0σ |

**Key Findings:**

• **Modulation depth:** |A|/(|B|+|A|)×100% ranges 14–86% (mean 52.6%) across all tested events

• **Fit diagnostic:** Nominal σ values describe free-centre fits; Step 2.6 matched controls show no opposition-date excess

• **Absolute amplitudes:** |A| ranges 0.09–10.0% of coherence scale (mean 1.2%)

• **Interpretation:** The fitted amplitudes characterize the search statistic on this seasonal series, not planetary event responses

**Amplitude Metric:** The table reports modulation depth = |A|/(|B|+|A|)×100%, the fraction of total coherence signal contributed by the transient event. This is distinct from the absolute amplitude |A| (typically 0.3–4.0% of the coherence scale) and from the pulse-to-baseline ratio |A|/|B| (which can exceed 100% when the pulse amplitude exceeds the baseline). All three describe the same physical changes with different normalizations.

**Critical Note:** These values describe *correlation structure changes*, not absolute clock frequency shifts. The absence of GM/r² scaling (§3.3.3) is consistent with the datum-projection mechanism: common-mode clock components lie largely in the datum subspace absorbed by GNSS estimation, whereas direction-dependent covariance can survive in residual products. Synthetic injection and covariance propagation provide the direct quantitative test of this selective transfer.

#### Estimator- and Season-Matched Control vs. Free-Centre Catalogue Multiplicity

**Fixed-Centre ±15-Day Model-Free Control (Primary Event-Specificity Test, Mann-Whitney U):** 47 eligible JPL outer-planet oppositions vs 155 uniform random dates — mean |d| = 0.232 vs 0.217 (ratio 1.07×, U = 3709, p = 0.43; signed planetary mean +0.032, 23 positive / 24 negative)

- *Interpretation: Under identical fixed-centre ±15-day windowing applied to both planetary events and null dates, outer-planet oppositions produce no statistically significant excess over random dates.*

**Season-Preserving Exact Same-DOY Calendar Twins:** 1,141 same-day-of-year twins across other years — mean |d| = 0.243 (Mann-Whitney p = 0.69); 986 overlap-free twins mean |d| = 0.246 (p = 0.71); 500 one-twin-per-event ensembles median p = 0.64

- *Interpretation: Controlling exactly for annual calendar phase confirms the absence of a zero-lag opposition pulse excess.*

**Estimator-Matched Free-Centre Gaussian SNR Diagnostic:** Identical ±120-day free-centre Gaussian fit on both 47 eligible oppositions (mean SNR = 1.201) and 156 uniform random dates (mean SNR = 1.001) — ratio 1.20×, U = 3744, p = 0.41

- *Interpretation: Free-centre Gaussian pulse fitting naturally yields SNR ≈ 1.0 even on random dates by latching onto local excursions of the autocorrelated seasonal curve; accordingly, the 156-event free-centre catalogue counts (56/128 historical ≥2σ, 68/156 unconstrained) quantify estimator repeatability on the seasonal series rather than discrete event locking.*

**Summary:** Event-locked zero-lag ±15-day mean-coherence pulse specificity is not established for outer-planet oppositions under estimator- and season-matched controls (p = 0.41–0.71). Together with the GM/r² (p = 0.76) and GM/r³ (p = 0.52) scaling nulls, this is physically consistent with GNSS datum estimation absorbing common-mode static planetary potentials rather than transmitting narrow opposition impulses.

#### Estimator- and Season-Matched Outer-Planet Control Summary (Step 2.6)

To ensure strict apples-to-apples comparison on the 9,218-day CODE coherence series (2000-03-01 to 2025-06-30), Step 2.6 evaluates all 47 eligible JPL Jupiter and Saturn oppositions (2000–2024; excluding future Saturn 2025-09-21, which falls outside the data span) using the exact same estimators applied to 155 uniform random dates and 1,141 exact same-day-of-year calendar twins:

| Estimator-Matched Control | Null Distribution | Planetary (n = 47) | Ratio / Mann-Whitney p |
| --- | --- | --- | --- |
| Fixed-centre ±15d model-free vs uniform dates (n = 155) | 0.217 ± 0.182 | 0.232 ± 0.205 | 1.07× (U = 3709, p = 0.43) |
| Fixed-centre ±15d vs exact same-DOY twins (n = 1,141) | 0.243 (med 0.193) | 0.232 (med 0.161) | 0.95× (p = 0.69; ens. med p = 0.64) |
| Overlap-free same-DOY twins (n = 986, >15d from any opp.) | 0.246 | 0.232 | 0.94× (p = 0.71) |
| Matched free-centre Gaussian SNR vs uniform dates (n = 156) | 1.001 (med 0.831) | 1.201 (med 0.967) | 1.20× (U = 3744, p = 0.41) |

**Conclusion:** Applying strictly identical estimators to planetary and null windows demonstrates that outer-planet oppositions do not produce a localized zero-lag ±15-day mean-coherence impulse above background seasonal fluctuations. This selectivity null reinforces the inertial-interferometer interpretation: GNSS clock products suppress static common-mode potentials while preserving orbital-kinematic covariance geometry (§3.1–3.2).

#### 3.3.3 Gravitational Scaling Analysis

**Objective:** Test whether fitted free-centre amplitudes follow uniform gravitational potential (M/r), gravitational acceleration (M/r²), or tidal-gradient (M/r³) scaling across both the historical 56-fit subset and the complete 68/156 interior-initialization replay.

**Key Finding:** Fitted coherence modulations show no statistically significant correlation with uniform gravitational potential (M/r), acceleration (M/r²), or tidal gradient (M/r³):

#### Amplitude-Scaling Diagnostics (Historical N=56 and Complete Replay N=68 / N=156)

- **Uniform Potential (M/r, Replay N=68 ≥2σ / All N=156):** Pearson r = −0.040, p = 0.745 / r = −0.064, p = 0.426; Spearman ρ = −0.052, p = 0.675 / ρ = −0.049, p = 0.545 (not significant)

- **Gravitational Acceleration (M/r², Historical N=56 / Replay N=68 ≥2σ):** Pearson r = −0.042, p = 0.759 / r = −0.055, p = 0.654; Spearman ρ = −0.080, p = 0.557 / ρ = −0.084, p = 0.494 (not significant)

- **Tidal Gradient (M/r³, Historical N=56 / Replay N=68 ≥2σ):** Pearson r = −0.087, p = 0.522 / r = −0.114, p = 0.353; Spearman ρ = −0.069, p = 0.613 / ρ = −0.074, p = 0.551 (not significant)

- **Coupling Type:** Null across potential (M/r), acceleration (M/r²), and tidal (M/r³) scalings

**Physical Interpretation (Datum Projection vs. Differential Holonomy):** The absence of correlation across M/r, M/r², and M/r³ scalings in both the legacy 56-fit subset and the complete 156-window replay is physically consistent with the GNSS datum-projection mechanism:

- **Common-Mode Datum Projection:** A static planetary potential Φgrav = −GM/r induces a spatially uniform clock-rate offset across the terrestrial network (differential variation across Earth's diameter bounded by O(R⊕/r) ≲ 10⁻⁴). Network-wide least-squares clock estimation enforces a zero-sum datum constraint at every epoch, projecting out common-mode static potential offsets.

- **Differential Kinematic Selectivity:** Unlike static scalar potential shifts, velocity-dependent directional anisotropy (§3.1–3.2) and orbital-harmonic phase coherence (§3.4) probe spatial correlation geometry across the terrestrial baseline and survive datum projection.

**Note on Unit Compatibility:** GPS coherence modulations represent relative timing correlation structure (dimensionless), while GR clock rate predictions (Δf/f) represent absolute frequency shifts. These quantities have different physical dimensions and cannot be meaningfully compared as direct ratios. Correlation testing across M/r, M/r², and M/r³ therefore directly evaluates whether residual coherence amplitudes scale with planetary mass and distance.

**Next Mechanistic Discriminator:** Building on the raw-RINEX pseudorange confirmation (Paper 3) and synthetic injection / product-conditioned kernel controls (Paper 1 Steps 3.9, 5.1, 5.2), propagating synthetic common-mode (GM/r) and differential spatial/holonomy signals directly through the network clock design matrix and raw carrier-phase observables provides the quantitative forward-transfer test across independent processing architectures.

### 3.4 Geophysical Couplings

**Objective**: Test TEP-motivated expectations for coupling to Earth's rotational dynamics, specifically the 18.6-year lunar nutation (expected R² ~ 0.6-0.7) and semiannual nutation (expected R² > 0.85) that were inaccessible in Paper 1's 2.5-year baseline. This represents the first test of genuinely novel expectations requiring >20-year temporal coverage (Claim E).

#### 3.4.1 Nutation Signatures

**Why Nutation Coupling Matters:** Nutation is the wobble of Earth's rotational axis caused by the gravitational torques of the Sun and Moon. Detection of coupling to nutation would indicate the phenomenon responds to periodic signals at Earth's rotational timescales. This could reflect either direct coupling to Earth's rotational dynamics or indirect coupling through orbital mechanics (nutation → orbital perturbations → GNSS response). Either interpretation suggests the effect is sensitive to multiple geophysical timescales and is not explained by simple, single-mechanism atmospheric or ionospheric effects.

Pair-level coherence `cos(plateau_phase)` across the complete, unfiltered 9,218-day / 165,189,605-pair record (zero amplitude censorship; sufficient statistics archived in `results/outputs/step_2_2_nutation_daily_inputs.csv.gz` and Step 2.7) was folded at each prescribed period into 12 phase bins, and unweighted sinusoidal regression was performed on the 12 pair-weighted bin means evaluated at their exact pair-weighted circular mean phases:

| Component | Period | R² (exact phase) | p-value | Amplitude |
| --- | --- | --- | --- | --- |
| Semiannual (physical) | 0.5 years (182.625 days) | 0.926 (0.904 at legacy 182.6 d left-edge) | 8.1×10⁻⁶ (F-test); perm. p = 0.00013 | 0.00150 ± 0.00014 (deconv. 0.00152; φ₀ = −26.6°) |
| GPS Draconitic/2 (control) | 175.7 days (same data) | 0.359 | 0.133 (perm., not significant) | 0.00049 ± 0.00022 |
| Main Nutation (Lunar) | 18.6 years (6,798.4 days) | 0.652 (0.592 pair-weighted bins; 0.641 left-edge) | 0.0086 (F-test; preliminary, 1.36 cycles) | 0.00649 ± 0.00158 |
| Annual | 1.0 year (365.25 days) | 0.018 | 0.92 (not significant) | 0.00026 ± 0.00064 |

*Note: All fits use the complete unfiltered 165,189,605-pair daily sufficient-statistic series (9,218 observed days; 0% amplitude censorship; 35-day source gap 2022-11-27 to 2022-12-31). F-test p-values evaluate the sinusoidal fit to the 12 phase-bin means (df = 2, 9); empirical permutation p-values shuffle the 12 phase-bin means across 100,000 deterministic iterations (null 99th percentile R² = 0.724). Exact circular-mean phase coordinates yield φ₀ = −0.465 rad (−26.6°) relative to 2000-01-01 00:00 UTC (maxima near January 14 and July 16, troughs near April 15 and October 15); bin-averaging attenuation (mean resultant length 0.9886) deconvolves the amplitude from 0.001500 to 0.001517. Legacy left-edge binning at 182.6 d reproduces Step 2.2 exactly (R² = 0.903745, difference 8.3×10⁻⁹).*

**Nutation Coupling Hierarchy and Sensitivity Battery (Step 2.7):**

The complete unfiltered dataset reveals a clear period hierarchy and strong same-data discrimination against GPS draconitic artifacts:

**1. Physical Semiannual Component (182.625 days):**

• R² = 0.926 across 12 exact-phase bins (0.925 under pair-count-weighted bin regression; 0.904 at legacy 182.6 d left-edge coordinates)

• p = 8.1×10⁻⁶ (F-test, df = 2, 9); 100,000-shuffle phase-bin permutation p = 0.00013

• Same-data draconitic discrimination: at 175.7 d (GPS draconitic/2) on identical data, phase-folded R² drops to 0.359 (perm. p = 0.133, null); daily pair-weighted forced-sinusoid regression favours 182.625 d over 175.7 d by 2.96× in amplitude and 8.74× in variance R², and weighted Lomb–Scargle peaks at 184.05 d (within 0.4 Rayleigh widths of 182.625 d, with 8.75× higher power than at 175.7 d)

• Outlier and weighting robustness: remains R² = 0.89–0.91 across extreme-day deletion stress tests (y > 0.5, 0.2, 0.1, 0.05) and 95th-percentile winsorization (R² = 0.894), R² = 0.896 under $\sqrt{n_{\rm pairs}}$ weighting, and persists across five 5-year eras (2000–2004: 0.491, 2005–2009: 0.701, 2010–2014: 0.540, 2015–2019: 0.752, 2020–2025: 0.780; post-2017 high-density era: 0.853; excluding 2012–2013: 0.873)

• 50 complete cycles observed over 25.3 years

**2. 18.6-Year Lunar Nutation (6,798.4 days):**

• R² = 0.652 at exact circular-mean phase coordinates (0.641 left-edge; 0.592 under pair-count-weighted bin sensitivity, reflecting network-growth epoch weighting across only 1.36 cycles; rises to 0.738–0.787 when sparse low-weight extreme days are trimmed)

• p = 0.0086 (F-test, df = 2, 9; preliminary and cycle-limited)

**3. Annual Period (365.25 days):**

• R² = 0.018 (p = 0.92, not significant), demonstrating sharp period selectivity

**Physical Interpretation:** The dominant physical semiannual coherence component (R² = 0.926 at 182.625 d) is decisively separated from the 175.7 d GPS draconitic harmonic on identical unfiltered data and is robust to outlier removal, weighting conventions, and temporal epoch splits. Whether the operative driver is the semiannual nutation term, the orbital second harmonic, or an equinox-linked mechanism is bounded by the external controls below.

**Finding**: Folding the complete unfiltered 165,189,605-pair record at exact circular-mean phase coordinates detects a strong physical semiannual coherence component at 182.625 days (R² = 0.926, F-test p = 8.1×10⁻⁶, 100,000-shuffle bin-mean permutation p = 0.00013; reproducing Step 2.2's legacy 182.6 d left-edge R² = 0.904 to 8×10⁻⁹), decisively outperforming the 175.7 d GPS draconitic harmonic on identical data (phase-folded R² = 0.359, p = 0.133; 8.74× daily forced-sinusoid variance ratio; 8.75× Lomb–Scargle power ratio). A positive but cycle-limited 18.6-year nutation-aligned component is also observed (R² = 0.652 exact-phase, 0.592 pair-weighted bins, 1.36 cycles; preliminary), while the annual period is null (R² = 0.018, p = 0.92), supporting Claim E.

**Seasonal Confound Control and Phase Structure:**

Semiannual cycles appear in atmospheric and ionospheric data, most notably the semiannual ionospheric anomaly driven by the Russell–McPherron effect, which produces maximal geomagnetic disturbance and TEC enhancement near the equinoxes (March 20/21 and September 22/23). Using exact pair-weighted circular mean bin phases (φ₀ = −26.6° relative to 2000-01-01 00:00 UTC), the fitted semiannual sinusoid reaches maxima near January 14 and July 16 (within ~10 days of Earth's apsides) and troughs near April 15 and October 15 (still negative at the equinoxes, cos = −0.61 on March 20 and −0.67 on September 22). Phase alone therefore cannot exclude an equinoctial ionospheric component.

The operative discriminants against seasonal and satellite-orbit artifacts are instead: (1) Same-data period discrimination favouring 182.625 d over the 175.7 d GPS draconitic/2 harmonic by 8.74× in daily forced-sinusoid variance and 8.75× in weighted Lomb–Scargle power, backed by 100,000-shuffle phase-bin permutation p = 0.00013 (null 99th percentile R² = 0.724) on the complete unfiltered 9,218-day series, (2) weak correlation with F10.7 solar flux and Kp geomagnetic indices (r = 0.12–0.13, p > 0.29, Paper 1 ionospheric null controls), well below contamination thresholds, (3) multi-centre consistency across three software-diverse processing centres on the shared tracking network (R² = 0.920–0.970), (4) persistence across five 5-year epochs spanning 2.5 solar cycles (post-2017 R² = 0.853) with no degradation during solar maximum, and (5) Paper 1's diurnal-persistence bound, which limits any ionospheric fraction of the pair-coherence signal to approximately zero on the annual mean (≤0.08 in the worst seasonal cell) because the coherence persists at night when ionospheric TEC collapses.

#### 3.4.2 Chandler Wobble

Coupling to the ~14-month Chandler wobble was tested using Lomb-Scargle periodogram analysis:

- **Period:** 433.0 days (14.2 months, physically fixed to known wobble)

- **R²:** 0.096 (below significance threshold of 0.15)

- **Complete cycles observed:** ~21.2

**Finding:** At the prescribed 433-day Chandler period, the network exhibits a weak but phase-coherent response across approximately 21 cycles (R² = 0.096, phase stability = 0.72). Its amplitude falls below the primary significance threshold, so it is treated as a Chandler-consistent secondary signature rather than an independent detection. The extended phase coherence at the known geophysical period distinguishes the response from random noise, which would not maintain phase coherence at the correct period for two decades.

**Downward revision from Paper 1:** Paper 1 reported R² = 0.377–0.471 across centres when period optimization was permitted. Enforcing the exact canonical 433.0-day period without parameter optimization across the 25.3-year baseline yields R² = 0.096. While phase stability (0.72 across 21.2 cycles) is preserved, the lower amplitude indicates that earlier unconstrained period estimates absorbed variance from adjacent frequencies. Under strict physical period enforcement, the signal is properly classified as a secondary signature rather than a primary detection.

#### 3.4.3 Solar Rotation (27-day) — Null Result (Falsification Test)

**Rationale:** TEP predicts *no* coupling to solar rotation (surface phenomenon), while generic artifact hypotheses predict the network should respond to any strong periodic astronomical signal. This null test discriminates between theoretical selectivity and indiscriminate noise.

**Target period:** 27.0 days

**Detected peak:** 21.6 days

**Correlation:** r = -0.012

**Significance:** p = 0.232

**SNR:** 3.9

**Finding**: No significant detection of coupling to solar rotation. This null result is theoretically predicted by TEP (which couples to heliocentric motion, not solar surface phenomena) and demonstrates selectivity—the network does not respond to all periodic signals indiscriminately.

#### 3.4.4 Major Lunar Standstill (2024–2025) — Null Result

**Event date:** 2025-06-01

**Window:** ±180 days

**Description:** Maximum lunar declination (±28.7°)

**Significance:** Not significant

**Finding**: No significant Lunar Standstill signals detected.

### 3.5 Collective Network Dynamics (Network Covariance Score)

**Objective**: Replicate the multi-centre study's network coordination finding (network covariance score = 0.58-0.62 across CODE/IGS/ESA) over 25 years to test whether global coherence is consistently recovered or degrades over multi-decade timescales (Claim F).

**Why Network Coherence Matters:** If GNSS clock correlations were driven primarily by independent, station-specific effects (equipment noise, local multipath), the network would show incoherent, spatially random patterns. A base mesh coherence strength of 0.582 (`mesh_coherence_strength = 0.5824` in `step_2_2_geospatial_temporal_analysis_code.json`; weighted composite `dance_score = 0.554`) across 474 globally distributed stations indicates moderate coordinated behavior across the network. This is consistent with either a global-scale influence affecting multiple stations simultaneously, or with global-scale environmental effects (seasonal ionospheric patterns, solar activity) that affect the network coherently. The moderate level of coherence (58% coordination, 42% incoherence) indicates the phenomenon is not purely local but also not fully global.

#### 3.5.1 Network Covariance Components

Following the multi-centre study's methodology, collective network coordination (termed the "mesh dance" score in Paper 1 pipeline outputs) was analyzed across 102 non-overlapping 90-day windows (104 pipeline bins spanning days 0 to 9,270+ from the January 1, 2000 epoch through June 30, 2025). This analysis quantifies global coherence as a unified detector system through individual component metrics recorded in `step_2_2_geospatial_temporal_analysis_code.json`:

| Component | Metric (JSON Field) | Value | Physical Interpretation |
| --- | --- | --- | --- |
| **Base Mesh Coherence** | Phase Synchronization Index (`mesh_coherence_strength`) | 0.582 | Mean network-wide synchronization strength across 104 bins (headline index reported across summary tables) |
| **Spiral Motion** | Collective Motion Magnitude (`spiral_strength`) | 0.00082 (detected) | Rotational dynamics across orbital phase |
| **Collective Oscillation** | Dominant State (`strongest_oscillation_correlation`) | Constructive (|r| = 0.137, 365.25 d) | Interference pattern synchronization |
| **Composite Score** | Weighted Composite Metric (`dance_score`) | 0.554 | Weighted combination of boosted base coherence (0.50), spiral (0.17), oscillation (0.17), and Earth-coupling (0.16) terms |

**Physical Interpretation of the Network Covariance Components**

Across the global station array, the network maintains a stable mean phase-synchronization baseline while the principal axis of spatial covariance rotates through the station geometry over the orbital cycle.

**Base Mesh Coherence (`mesh_coherence_strength` = 0.582):** The mean network phase synchronization across 474 stations (~58% coherent variance vs ~42% incoherent background), which remains stationary over the 25.3-year baseline and serves as the headline coherence index tracked in summary tables.

**Spiral Motion (`spiral_strength` = 0.00082):** The directional correlation structure rotates through the network geometry as Earth orbits. Station pairs that are strongly correlated at orbital phase 0° become weakly correlated at phase 180°, and vice versa, shifting the spatial covariance distribution while preserving the global mean.

**Collective Oscillation:** The spatial uniformity of synchronization modulates over time between homogeneous network-wide coherence and greater inter-pair dispersion (strongest periodic correlation |r| = 0.137 at 365.25 d). This variance modulation—rather than the mean coherence—couples weakly to the composite planetary potential ($r = 0.116$, autocorrelation-corrected $p = 0.012$ with $N_{\rm eff} \approx 472$; raw uncorrected $p = 3.69 \times 10^{-29}$).

**Weighted Composite Score (`dance_score` = 0.554):** In `step_2_2_geospatial_temporal_analysis_code.json`, the pipeline combines boosted base mesh coherence (weight 0.50) with the scaled spiral (0.17), oscillation (0.17), and Earth-coupling (0.16) sub-metrics into a composite score of 0.554 (0.5536), alongside the unboosted base phase-synchronization strength of 0.582 (0.5824).

- **Temporal Coverage:** 9,218 days analyzed (March 1, 2000 – June 30, 2025; 9,253 calendar days)

- **Temporal Windows Analyzed:** 102 complete non-overlapping 90-day windows (104 pipeline bins spanning the 2000–2025 timeline)

- **Leave-one-station-out stability:** Effect persists with any single station removed

**Finding**: The network exhibits globally coordinated behavior with a base mesh coherence strength of 0.582 (`mesh_coherence_strength = 0.5824`, weighted composite `dance_score = 0.554`; p $\lt$ 0.001 vs spatially shuffled null), supporting Claim F. This is consistent with the multi-centre study's range (CODE: 0.624, IGS: 0.579, ESA: 0.602) and confirms long-baseline recovery of collective network dynamics over 25.3 years. The three-component structure (base coherence, spiral motion, collective oscillation) demonstrates the network operates as a unified detector system, not just independent pairwise correlations.

**Figure 3.5.1: Multi-scale analysis of gravitational-temporal field coupling over 25 years (2000-2025).** (A) Stacked planetary gravitational influences ($M/r^2$) from JPL ephemeris showing relative contributions of Mars, Venus, Saturn, and Jupiter to total perturbation. (B) Daily network coherence mean (blue) and variability (gray, standard deviation across station pairs) reveal sustained temporal patterns. (C) Pattern correlation analysis between smoothed gravitational influence and coherence variability (227-day Savitzky-Golay smoothing) demonstrates systematic coupling ($r = 0.116$; panel displays raw uncorrected $p = 3.69 \times 10^{-29}$; autocorrelation-corrected $p = 0.012$ using $N_{\rm eff} \approx 472$). (D) Multi-window smoothing comparison (60, 90, 120, 180, 240 days) validates pattern stability across different temporal scales.

**Two complementary continuous planetary analyses:**

- **Network mean coherence:** Correlation between total planetary influence and average phase alignment across all station pairs yields $r = -0.099$, $p = 0.032$ after autocorrelation correction with $N_{\rm eff} \approx 472$ (raw uncorrected $p = 2.14 \times 10^{-21}$, 240-day Savitzky-Golay smoothing). This measures overall network-wide phase synchronization.

- **Network coherence variability (std):** Correlation between total planetary influence and heterogeneity in phase alignment yields $r = 0.116$, $p = 0.012$ after autocorrelation correction using the same $N_{\rm eff} \approx 472$ standard (raw uncorrected $p = 3.69 \times 10^{-29}$, 227-day smoothing, shown in Panel C). This measures network-wide modulation patterns and coordination dynamics.

#### 3.5.2 Continuous Planetary Correlation

Daily network coherence metrics correlate weakly but consistently with composite planetary gravitational influence (sum of M/r² for all planets) across the 25.3-year baseline:

| Coherence Channel | Raw Correlation (r) | Raw p-value | Effective $N$ ($N_{\rm eff}$) | Corrected p-value | Effect Size (d) |
| --- | --- | --- | --- | --- | --- |
| **Mean Coherence** (240-day filter) | -0.099 | 2.14 × 10⁻²¹ | ≈472 | p = 0.032 | 0.21 |
| **Coherence Variability (Std)** (227-day filter) | +0.116 | 3.69 × 10⁻²⁹ | ≈472 | p = 0.012 | 0.23 |

**Interpretation:** Both channels receive identical autocorrelation treatment using the empirical effective sample size ($N_{\rm eff} \approx 472$) derived from the autocorrelation structure of smoothed daily GNSS coherence data. Raw $p$-values in the $10^{-21}$ to $10^{-29}$ range reflect uncorrected degrees of freedom over 9,218 daily points; applying the autocorrelation correction yields the honest statistical significance ($p = 0.032$ for mean coherence, $p = 0.012$ for coherence variability). While the effect sizes are modest ($|r| \approx 0.10\text{–}0.12$, Cohen's $d \approx 0.21\text{–}0.23$), the correlations provide exploratory estimates for the daily composite proxy.

**Caveat:** This analysis uses a composite M/r² metric without physical weighting (tidal potential ∝ M/r³ would be more appropriate). Future work should test against physically grounded predictors to distinguish genuine gravitational scaling from coincidental temporal patterns.

**Finding:** The exploratory daily proxy correlates with mean coherence (r = −0.099, autocorrelation-corrected p = 0.032) and coherence variability (r = +0.116, p = 0.012). The matched-date event test in §3.3 provides no corroboration for a zero-lag opposition pulse.

| Phenomenon | Status | Primary Evidence | Section |
| --- | --- | --- | --- |
| **Spatial Anisotropy** | Detected | Strength = 1.981 ± 0.23 (resampling SE; LOSO/bootstrap stable — no naïve pair-count p-value quoted, §3.1.1) | §3.1 |
| **Orbital Motion Coupling** | Detected | GLOBAL r = −0.888 (non-overlapping 30d subsets p = 1.19×10⁻⁵–7.51×10⁻⁴ [3.37–4.38σ]; exact 30d boxcar Neff = 11.33, p = 2.00×10⁻⁴ [3.72σ], boxcar MC p₂s = 1.5×10⁻⁵ [4.33σ]; residual Neff,resid = 6.79, AR(1) MC p₂s = 6.5×10⁻⁵ [3.99σ]; conditional phase-only FFT dir. p = 0.080, IAAFT dir. p = 0.051); Southern S / S_Quiet / S_Storm <1° anti-phase lock (pphase = 0.0018–0.0047) and exact circular-shift dir. p = 0.0294 | §3.2 |
| **Planetary Alignment Responses** | Event locking unestablished | 47 eligible oppositions null under estimator- and season-matched ±15d controls (p = 0.43 uniform, p = 0.69 twins; GM/r² null); 156-event free-centre scan descriptive | §3.3 |
| **Nutation/Orbital-Harmonic Coupling** | Semiannual: Detected; 18.6-yr: Preliminary | Physical semiannual coherence component R² = 0.926 at 182.625 d, p = 8.1×10⁻⁶ (vs R² = 0.359 at 175.7 d draconitic/2); Preliminary: 18.6-yr R² = 0.652 (0.592 pair-weighted), F-test p = 0.0086 (perm. p = 0.0010); 1.36 cycles, pending red-noise surrogate validation | §3.4.1 |
| **Network Covariance Score (Collective Coherence)** | Detected | Score = 0.582, p $\lt$ 0.001 | §3.5 |
| **Continuous Planetary Correlation** | Detected | Mean: r = −0.099, p = 0.032; Variability: r = +0.116, p = 0.012 (both autocorr-corrected) | §3.5.2 |
| **Chandler Wobble (~14 months)** | Chandler-consistent secondary signature | **Prescribed period:** 433.0 days**Amplitude:** R² = 0.096 (below threshold)**Phase coherence:** 0.72 across 21.2 cycles | §3.4.2 |
| **Solar Rotation (27-day)** | Not Detected | r = −0.012, p = 0.232 (expected null) | §3.4.3 |
| **Lunar Standstill (2024–2025)** | Not Detected | Not significant (expected null) | §3.4.4 |

**Summary:** Seven primary phenomena are robustly detected. The Chandler wobble shows a weak but phase-coherent response at the prescribed 433-day period (R² = 0.096, phase stability = 0.72 across 21.2 complete cycles), treated as a Chandler-consistent secondary signature rather than an independent detection because its amplitude falls below the primary significance threshold. Two expected null results (solar rotation, lunar standstill) demonstrate specificity of the coupling—the analysis does not detect all periodic phenomena, only those with physical mechanisms for gravitational/geophysical coupling. This selectivity is a strength, not a weakness: it shows the coupling is physically grounded rather than a statistical artifact that would detect any periodic signal. The detection of multiple convergent signatures across orbital, rotational, and planetary domains provides strong multi-faceted evidence for systematic coupling between GNSS clock correlations and gravitational/geophysical dynamics.

## 4. Discussion

### 4.1 Empirical Synthesis: Multi-Signature Convergence

This section synthesizes the empirical findings, emphasizing how independent
evidence streams converge to reveal systematic patterns in GNSS timing
correlations. No single signature provides definitive evidence; the strength
lies in their consistent convergence across spatial, temporal, and
geophysical domains.

Screening in TEP is represented at the theory level by the environmental operator
$S_\Sigma(\mathcal{E})$.
Quantities such as
$\rho_T$,
$R_T(M)$,
$S_\oplus(r)$,
compactness $\Phi/c^2$,
local stellar density,
geometric coherence length,
and channel-specific response coefficients
are domain-specific projections of $\mathcal{E}$,
not independent screening mechanisms
and not interchangeable universal thresholds.
Each is an observational transfer model
that parameterizes the same underlying operator
in a regime-appropriate form.

#### 4.1.1 Foundational Phenomenology: 3D Spatial Anisotropy

This measurement addresses the question:
"Is the correlation between GNSS station clocks uniform in all
directions?"
The analysis reveals a persistent directional dependence that remains stable
across 25.3 years.

**Anisotropy Strength: 1.981**

This metric quantifies the deviation from a perfectly isotropic (uniform)
correlation field. A value of 0 would indicate no directional preference.
The observed value of 1.981 indicates a strong, structurally significant
directional dependence that is recovered consistently across the complete
25.3-year aggregate.

**Directional λ Variation:**

**Longest Correlation Lengths:** West (7,664 km) and
Southeast (6,808 km). Signals traveling along these axes maintain
coherence over much larger distances.

**Shortest Correlation Length:** North (2,314 km).
Coherence decays 3.3× more rapidly for stations aligned North-South
compared to West.

**Goodness of Fit (R²):** The exponential decay model fits
well in certain directions, particularly NE (R²=0.859) and SE
(R²=0.873), confirming that the anisotropic pattern is a predictable
feature.

**Physical Interpretation**: The timing correlations exhibit a
stable geometric structure. This argues against simple, uniform noise
sources and is consistent with coupling to geometric/kinematic frames (e.g.,
Earth's orientation and orbital motion).

#### 4.1.2 Kinematic Evidence: Orbital Velocity Coupling

This analysis links the spatial anisotropy to Earth's motion through the
solar system. While the primary prediction of the TEP framework is a
non-zero synchronization holonomy (a closed-loop observable), the orbital
correlation reported here is an open-path observable consistent with the
holonomy prediction, not a direct holonomy measurement. The orbital
correlation provides direct evidence for velocity-dependent modulation
of the correlation structure.

**Statistical Significance:** On the folded 34-bin seasonal
curve, the GLOBAL correlation (r = −0.888, R² = 0.788) is evaluated across
four complementary unfloored tiers that separate the deterministic Keplerian
predictor from window-overlap and estimation noise (Step 2.2c): (i) strictly
non-overlapping 30-day decimated subsets (every 3rd bin, n = 12, 11, 11)
eliminate window overlap (mean residual lag-1 autocorrelation 0.034) and
yield r = −0.930, −0.867, −0.857 (two-sided p = 1.19×10⁻⁵, 5.44×10⁻⁴,
7.51×10⁻⁴; 3.37–4.38σ; 40-day spacing gives r = −0.956 to −0.839,
p = 2.10×10⁻⁴ to 4.72×10⁻³); (ii) the exact 30-day boxcar window-overlap
structure (stepped by 10 days, theoretical lag-1 = 2/3, lag-2 = 1/3) gives
analytic Neff,boxcar = 34/3 = 11.33 (df = 9.33), t = −5.89,
parametric two-sided p = 2.00×10⁻⁴ (3.72σ; directional p = 1.00×10⁻⁴), and
200,000 exact 365-day indicator-projection MC surrogates two-sided
p = 1.5×10⁻⁵ (4.33σ; directional p = 5.0×10⁻⁶, 4.42σ); (iii) Paper
14-consistent regression-residual Bartlett inference on ε(t) = y(t) − (α̂ +
β̂x(t)), where the observed residual lag-1 autocorrelation ρ₁(ε) =
0.6672 matches the theoretical 2/3 boxcar overlap, yields unfloored
Neff,resid = 6.79 (df = 4.79), parametric two-sided p = 0.0091
(directional p = 0.0046; 2.61σ), and 200,000 residual-matched AR(1) MC
surrogates two-sided p = 6.5×10⁻⁵ (3.99σ; directional p = 4.0×10⁻⁵,
3.94σ); and (iv) under conditional single-cycle phase-only nulls that grant
the 84.3% annual harmonic amplitude a priori (where raw-series lag-1
ρx = 0.982 and ρy = 0.908 yield Neff,raw =
1.96 ≤ 2; biased-ACF Neff = 4.75, p = 0.056), 200,000 exact
circular real-FFT phase-randomized surrogates yield two-sided p = 0.160 and
negative-directional p = 0.080 (spectral and circular-ACF preservation <
10⁻¹⁴), the exact exhaustive 34-shift circular test yields p = 0.176
(directional p = 0.118), and 10,000 IAAFT surrogates yield p = 0.094
(directional p = 0.051). Across all three Southern Hemisphere strata (S:
r = −0.792; S_Quiet: r = −0.775; S_Storm: r = −0.667), the fundamental
annual harmonic locks to perihelion anti-phase within 0.32–0.85°
(pphase = 0.0018–0.0047) and hits the exact 1/34 = 0.0294
circular-shift directional resolution floor (#1 of all 34 shifts),
corroborated by IAAFT directional p = 0.026–0.030, boxcar MC p₂s =
6.95×10⁻⁴ to 0.011, and AR(1) MC p₂s = 0.0081–0.019, alongside
the unfiltered 9,218-day semiannual period discrimination (182.625 d vs
175.7 d, ΔAIC = −44.1; §4.1.4).

##### 4.1.2.1 Reference Frame Identification: Falsification Test

The orbital velocity correlation establishes that anisotropy modulates with
Earth's motion, but *relative to which reference frame?* This
question motivates explicit fixed-frame controls. A Solar-Apex template
tests a galactic-motion phase, while a CMB-apex template tests a
cosmological-background phase. Under the corrected orbital convention,
the Solar-Apex template is null (r = +0.006) while the physical 369.82 km/s
CMB-apex template is weak and anti-phase (r = −0.257; r = −0.546 occurs
only under the 20 km/s toy speed comparator). The recovered descriptive
direction follows Earth's aphelion-velocity tangent (~6°). On the magnitude
channel (Step 2.10, §3.2.3), the a-priori CMB-frame net-speed template
|vCMB + vorb(t)| improves in-sample AIC on GLOBAL
alone (ΔAIC = −8.40), but is contradicted by the Southern hemisphere
control (where pure heliocentric |vorb| is preferred by
ΔAIC = +8.25) and is non-unique across sky directions (CMB rank 206/2,376)
and background speeds — so it stands as an exploratory seasonal-phase cue
rather than a CMB-frame identification.

**Competing Hypotheses:**

| Frame | Direction | Magnitude | Physical Basis |
| --- | --- | --- | --- |
| **Solar Apex** | RA=272°, Dec=+30° | ~20 km/s | Solar System's galactic orbit |
| **CMB Dipole** | RA=168°, Dec=-7° | ~369 km/s | Earth's motion through CMB dipole direction |

**Directional Test Results (§3.2.6):**

A comprehensive multi-resolution grid search (10°, 5°, 2.5°, 1°) spanning
79,330 total tested directions across four resolutions (with 65,341 directions evaluated at the finest 1° resolution; §2.3.5, §3.2.6) identifies a preferred directional
template under the fixed-amplitude scan:

**In-ecliptic orbital-phase direction:**

- Best-fit direction (descriptive, 20 km/s scan): RA=6°, Dec=+4° (scan r = +0.7465; fixed aphelion-tangent r = +0.7377, top 26/65,341 directions; full-sky LEE FFT surrogate p = 0.882)

- Aphelion velocity tangent (RA≈12°, Dec≈+5°): 6.0° from best fit

CMB Dipole (RA=168°, Dec=-7°, physical 369.82 km/s): r = −0.257,
R² = 6.6%, 161.8° separation (20 km/s toy comparator r = −0.546)

- Variance explained (descriptive scan peak): R² = 55.7%

Multi-resolution verification: Coordinate convergence across 93-fold grid
density range (10° → 1°)

Solar Apex control: null (r = +0.006, R² = 0.003%)

*Finding:* The sky scan characterizes a stable descriptive
annual-phase direction in the ecliptic plane ~6° from Earth's orbital
velocity tangent at aphelion, while rejecting the Solar-Apex template
outright. Because scanning 360° of RA on a folded 34-bin annual series
sweeps annual phase freely (full-sky LEE FFT surrogate p = 0.882), the
scan peak is not an independent p < 10⁻⁵ detection; empirical weight
resides in the perihelion-locked orbital-speed modulation (GLOBAL r =
−0.888; Southern Hemisphere S / S_Quiet / S_Storm exact circular-shift
directional p = 0.0294) and the unfiltered 9,218-day semiannual period
discrimination (ΔAIC = −44.1). Furthermore, Step 2.10's GLOBAL-only CMB net-speed
improvement (ΔAIC = −8.40) fails Southern hemisphere controls (ΔAIC =
+8.25 in favour of pure |vorb|) and direction/speed
uniqueness checks, so no CMB-frame identification is claimed from this
seasonal series.

**Discriminating test (Solar Apex):**

Correlation with Solar Apex (RA=272°, Dec=+30°): r = 0.006, p =
0.974

- Variance explained: R² = 0.003%

- Angular separation from best fit: 91.5°

*Discrimination:* The correlation with the Solar Apex directional
template is statistically indistinguishable from zero (r = +0.006),
ruling out the galactic template. At the physical 369.82 km/s dipole
speed, the CMB-apex template gives weak anti-alignment (r = −0.257,
R² = 6.6%; r = −0.546 occurs only under the 20 km/s toy speed). Combined
with Step 2.10's hemispheric audit (where Southern stations prefer pure
heliocentric |vorb| by ΔAIC = +8.25), the seasonal series
establishes heliocentric orbital-speed modulation without identifying a
cosmological rest frame (§2.3.5, §3.2.3).

#### Interpretive Caveat: Orbital-Vector Convention Correction

Earth's orbital velocity follows the standard prograde ephemeris convention
(velocity toward ecliptic longitude 270° at the March equinox; RA≈192°,
Dec≈−5° at perihelion). Because the predictor cos(Decnet) is
invariant under Vnet → −Vnet, sign reversal mirrors
the recovered correlation landscape through the origin to its exact
antipode (verified numerically to ~10⁻¹⁵). Under the verified prograde
convention, the best-fit direction lies at RA=6°, Dec=+4° (162° from the
CMB dipole), yielding the following physical interpretation:

**Orbital-phase readout:** The corrected best fit lies
~6° from Earth's velocity tangent at aphelion — the direction the
template returns for the annual-phase extremum of the
orbital-velocity-coupled modulation (§3.2.1–3.2.4). The directional
search is therefore a phase measurement, not a frame
identification.

**CMB frame not established at seasonal resolution:**
At the physical 369.82 km/s dipole speed, the CMB-apex directional
template gives only weak anti-alignment (r = −0.257, R² = 6.6%;
r = −0.546 is a 20 km/s toy-speed comparator). On the magnitude
channel (Step 2.10), while |vCMB + vorb|
lowers GLOBAL in-sample AIC by ΔAIC = −8.40, it fails in Southern
hemisphere controls (ΔAIC = +8.25 favouring pure |vorb|)
and is non-unique across sky directions (CMB rank 206/2,376) and
speeds. The annual series therefore supports heliocentric orbital
coupling without claiming CMB-frame confirmation.

**Solar Apex excluded:** r=+0.006 — geometrically
expected, since the Apex sits 53° off the ecliptic and predicts N-S
anisotropy, contradicting the observed E-W dominance.

**Assessment:** The corrected result strengthens the
internal coherence of the heliocentric orbital-coupling picture:
§3.2.1–3.2.4 measured a strong anti-correlation with orbital speed that
peaks in phase near aphelion, and the directional template's descriptive
best fit lands within ~6° of the aphelion velocity tangent (fixed
zero-free-parameter r = +0.738). Discriminating a cosmological rest
frame from pure heliocentric orbital velocity requires the registered
epoch-resolved daily/weekly anisotropy series rather than the 34-bin
folded seasonal profile (Step 2.10, §3.2.3).

#### Ecliptic Control Test: Ruling Out Generic Ecliptic-Plane Detection

**Geometric Concern:** The CMB Dipole (Dec=-7°) lies near
the ecliptic plane (Dec≈0°), while the Solar Apex (Dec=+30°) is 30°
above it. A skeptic might argue the test compares a geometrically
favorable direction (CMB, near ecliptic) to an unfavorable one (Solar
Apex, far from ecliptic), and the result merely detects "is this in the
ecliptic plane?" rather than "is this the CMB frame?"

**Control Test:** To discriminate direction-specific alignment
from generic ecliptic-plane preference, two additional
ecliptic-plane directions were tested alongside the named frames:

| Direction | RA | Dec | R² | Variance |
| --- | --- | --- | --- | --- |
| **CMB Dipole** | 168° | -7° | **0.066 (physical)** | **6.6%** |
| Ecliptic East | 90° | 0° | 0.003 | 0.3% |
| Ecliptic West | 270° | 0° | 0.003 | 0.3% |
| Solar Apex | 272° | +30° | 0.0001 | 0.01% |

**Discrimination Ratios:**

- Best fit / Ecliptic East: ~210× variance ratio

- Best fit / Ecliptic West: ~210× variance ratio

Best fit / Solar Apex: ~16,000× variance ratio (R²best = 0.557 vs R²Apex = 3.5 × 10⁻⁵)

CMB-dipole template (physical 369.82 km/s): R² = 0.066, r = −0.257
(weak anti-phase; r = −0.546 arises only at the 20 km/s toy speed).
Neither this directional scan nor Step 2.10's hemispheric controls
establish a CMB-frame identification.

**Conclusion:** The modulation is phase-specific, not
generic ecliptic-plane detection — the ecliptic East/West controls at
Dec=0° capture ~0.3% variance each while the descriptive best fit
captures 55.7% (fixed aphelion tangent r = +0.738). The direction the
template selects lies ~6° from the aphelion velocity tangent: the
annual-phase readout of the heliocentric orbital-velocity coupling.
Cosmological rest-frame identification remains open pending
epoch-resolved daily/weekly anisotropy tests (Step 2.10).

**Physical Interpretation - Why Solar Apex Fails:**

The geometric failure of the Solar Apex hypothesis is instructive. The Solar
Apex points to Dec=+30° (high northern sky). Adding Earth's orbital velocity
(rotating in the ecliptic plane, Dec≈0°) to this high-declination vector
produces a net velocity that oscillates in declination but remains
predominantly polar (Dec range: +15° to +45° throughout the year). This
geometry predicts:

**Strong N-S correlation:** High declination projects
velocity onto polar axis

- **Weak E-W correlation:** Low equatorial component

- **Prediction:** EW/NS ratio $\lt$ 1 (N-S dominates)

**Observation:** EW/NS ratio = 2.16 (E-W dominates strongly).
This directly contradicts the Solar Apex prediction, indicating the Solar
Apex geometry is fundamentally incompatible with the observed anisotropy
pattern.

**Physical Interpretation - Why the Orbital-Phase Direction Fits:**

The recovered best-fit direction (RA=6°, Dec=+4°) lies in the ecliptic
plane near the aphelion velocity tangent. A low-declination background
vector added to Earth's orbital velocity produces a net velocity whose
declination oscillates through the year with the annual phase — reaching
minimum declination (maximum equatorial projection) when the orbital
velocity aligns with the background direction. This geometry predicts:

**E-W dominance peaking near aphelion:** when the net
velocity is most equatorial, the E-W projection is strongest —
matching the observed EW/NS maximum at the velocity minimum
(r=−0.888 anti-correlation with orbital speed)

**Annual modulation:** EW/NS ratio oscillates with the
orbital phase, and the template's best-fit direction lands on the
velocity tangent at that phase extremum

**Observation:** Exactly this pattern (r=-0.888 orbital-speed
anti-correlation; best-fit direction 6° from the aphelion tangent). The
orbital-phase direction is strongly consistent with the observed anisotropy
geometry; the CMB-apex template is in anti-phase and the Solar Apex is null.

**Note on Lorentz Invariance:**

The corrected result does not identify coupling to the CMB rest frame — the
recovered direction is ~162° from the dipole and encodes Earth's orbital
velocity phase. For completeness: detecting motion relative to a cosmic
rest frame would not by itself violate Lorentz invariance (it is analogous
to measuring Earth's velocity relative to any other reference frame), and
the directional test here is, in any case, a measurement of the modulation
phase rather than detection of absolute motion. The hemisphere asymmetry
and direction stability establish that the coupling geometry is
network-scale and orbital, not a local physical-law change.

This distinction is critical: a preferred *direction* in a global
correlation field (the annual phase direction) ≠ detection of a preferred
*frame*. The physical mechanism enabling the orbital coupling remains
to be established and requires theoretical development beyond current frameworks.

**Hemisphere Asymmetry - Resolution:**

The Southern Hemisphere shows strong perihelion-locked orbital correlation
(r = −0.792, exact circular-shift directional p = 0.0294, IAAFT directional
p = 0.0287, FFT directional p = 0.058) compared with the attenuated
unconstrained-λ Northern Hemisphere fit (r = +0.246, FFT directional p =
0.84, non-significant).

**Explanation:** Under the corrected convention the recovered
direction is nearly equatorial (Dec=+4°), so a simple "stations face the
dipole" argument does not apply. The asymmetry instead reflects the
projection of the orbital velocity field onto the hemispheric distribution
of baselines — the network's northern station concentration (§3.2.2)
weights the coupling differently in the two hemispheres.

This directional sensitivity rules out a purely isotropic scalar-only model.
It remains compatible both with a kinematic vector projection and with a
directional scalar-field gradient such as Σμ = ∇μ ln A,
which is the central object in the conformal TEP sector. Discriminating
between these possibilities requires explicit pairwise projection kernels.
The hemisphere asymmetry, previously puzzling, is consistent with
orbital-velocity-coupled geometry under either interpretation.

**Broader Significance:**

This finding elevates the result from "orbital modulation is detected" to "the
orbital modulation carries a stable, direction-specific annual phase." This has
important implications:

**Directional Identification:** The best-fit direction
(RA=6°, Dec=+4°) coincides with Earth's velocity tangent at aphelion
(~6°) and lies ~18° from the CMB antipode (162° from the apex; the
Solar Apex is 92° away and null). The grid scan identifies a preferred
*direction*; because
background speed is fixed at 20 km/s and the predictor is
direction-only (cos(Decnet)), the scan does not fit the speed
magnitude and cannot distinguish a cosmological background vector from
the orbital-phase encoding. The result identifies the phase direction
of the orbit-coupled modulation.

**Reference Frame Question (Open):** The directional scan
characterizes where the modulation phase points on the sky (~6° from
the aphelion tangent), not which cosmological frame couples. On the
magnitude channel (Step 2.10), while the a-priori CMB net-speed
template lowers GLOBAL in-sample AIC by ΔAIC = −8.40, it fails in
Southern hemisphere controls (where pure heliocentric |vorb|
is preferred by ΔAIC = +8.25 and lower CV RMSE) and is non-unique in
sky direction (rank 206/2,376) and speed. The GLOBAL improvement is
therefore retained as an exploratory seasonal cue motivating
epoch-resolved daily/weekly tests rather than a confirmed CMB-frame
identification.

**Machian Hypothesis (Testable Future Program):** Testing
whether the annual anisotropy genuinely tracks Earth's motion through
the cosmological rest frame — rather than purely heliocentric orbital
speed — requires un-binned daily/weekly anisotropy series where the
Keplerian and CMB net-speed waveforms separate cleanly.

**Falsifiable Physics:** This falsification test rejects
the galactic hypothesis (Solar Apex null, r = +0.006) while documenting
perihelion-locked heliocentric orbital-velocity coupling (GLOBAL r =
−0.888; Southern Hemisphere S / S_Quiet / S_Storm hitting the exact
1/34 = 0.0294 circular-shift directional floor).

**Assessment:** The directional scan (descriptive peak r =
+0.7465, fixed aphelion-tangent r = +0.7377, full-sky LEE FFT surrogate
p = 0.882) provides a clean descriptive phase characterization complementing
the perihelion-locked 25-year orbital-speed modulation (GLOBAL r = −0.888;
Southern exact circular-shift directional p = 0.0294), while
explicitly rejecting the Solar Apex (r = +0.006) and leaving cosmological
rest-frame identification open (Step 2.10).

**Geometric Interpretation: Fixed Pattern, Modulated Strength**

A subtle but critical finding from the geometric model comparison (§2.3.6)
is that the anisotropy does NOT behave like a simple ellipse rotating to
align with the local velocity vector. The explicit tilt-angle model failed
(r=-0.029), while the vertical modulation model succeeded (r=0.746). This
implies the spatial anisotropy pattern is relatively stable in azimuthal
direction (West-dominant), but its *strength* (EW/NS ratio) modulates
based on the vertical component of the net orbital velocity. This
fixed-pattern behavior is consistent with coupling to the orbital velocity
field geometry rather than rotation of the local anisotropy pattern.

**Interpretation Note:** The observed correlation is consistent
with a physical coupling to Earth's orbital velocity field (phase-locked to
the annual cycle), but the underlying mechanism
remains to be established. Further investigation is required to determine
the precise nature of this coupling and its implications for the
understanding of temporal correlations.

**What is being correlated?**

**Y-axis:** The EW/NS ratio (East-West correlation length
divided by North-South correlation length). This directly measures the
*shape* of the anisotropy ellipse at any given time.

**X-axis:** Earth's orbital velocity around the Sun
(varying between 29.3-30.3 km/s).

**Physical Interpretation**: The shape of the spatial
anisotropy systematically changes over the course of a year, in lockstep
with Earth's orbital velocity. As Earth speeds up near perihelion
(January), the EW/NS ratio decreases (≈1.03); as it slows near aphelion
(July), the ratio increases (≈1.51). This ≈19% annual geometric
modulation (offset ≈ 1.41, amplitude ≈ 0.27) describes the change in the
*shape* of the coherence field (λEW/λNS)—a
topological shift in correlation structure, not a clock frequency variation.

Scale Comparison: 19% Anisotropy Ratio vs v²/c² ≈ 10⁻⁸

A naive v²/c² calculation yields:

v²/c² ≈ (30 km/s)² / (3×10⁸ m/s)² ≈ 10⁻⁸

Yet the analysis observes ~19% modulation of the anisotropy ratio. These are different
observables: v²/c² is a microscopic energetic amplitude, while the 19% is a
macroscopic covariance-shape parameter. The two cannot be directly compared
without a derived transfer function. The datum-projection mechanism
provides a qualitative framework for understanding this distinction:

**Not clock frequency shifts:** Individual clock
frequencies remain at standard GR levels (Δf/f ~ 10⁻¹⁰)

**Correlation topology:** The 19% modulation describes
the *ratio* of correlation lengths
(λEW/λNS), a dimensionless geometric parameter

**Network interferometry:** 474 stations with ~165M
pair combinations create a collective measurement. Like optical
interferometers detecting path differences of λ/1000 from photon
fluctuations orders of magnitude larger, network geometry amplifies
differential phase signals

**Processing transfer function:** Least-squares
estimation may differentially amplify geometric gradients while
suppressing common-mode signals

**Key insight:** The "amplification" is not a violation of
physics—it reflects the difference between measuring
*absolute frequency* (clock-level, ~10⁻¹⁰) versus
*correlation topology* (network-level, ~10⁻¹). Raw carrier-phase
analysis (§5.1) will quantify the true physical amplitude before
processing effects.

**Discriminating Orbital Coupling from Seasonal Confounds:**
The January peak could potentially arise from seasonal effects (ionospheric
TEC, temperature, network participation) that correlate with orbital
velocity. Two independent lines of evidence discriminate genuine orbital
coupling from seasonal artifacts:

**Orbital-Phase Direction (§4.1.2.1):** The modulation's
recovered direction lies ~6° from Earth's aphelion-velocity tangent
with ~16,000× variance ratio over the Solar-Apex directional template. Seasonal
ionospheric effects do not imprint a celestial annual-phase direction
phase-locked to the orbital velocity field.

**Ionospheric Null Controls (Paper 1):** Weak correlation
with F10.7 solar flux and Kp geomagnetic index (r = 0.12-0.13, p >
0.29), well below thresholds for ionospheric contamination. Multi-centre
study demonstrated robustness across solar cycles and geomagnetic
conditions.

The convergence of a stable in-ecliptic phase direction, ionospheric independence, and
phase-specific coupling supports genuine orbital modulation over seasonal
artifacts, though independent replication remains essential.

##### 4.1.2.2 Falsification of Systematic Errors: The Draconitic Test

A sophisticated counter-hypothesis exists in GNSS geodesy:
**"Draconitic Errors"**. First characterized by Ray et al.
(2007) and linked to Solar Radiation Pressure (SRP) modeling deficiencies by
Rodriguez-Solano et al. (2014), these errors manifest as spurious signals at
harmonics of the *GPS Draconitic Year (~351.4 days)*. Given
the proximity of this period to the Solar Year (365.25 days), discriminating
between true heliocentric coupling and this known systematic artifact is the
most critical validity test for the orbital correlation finding.

**The Beat-Period Discriminator:**

The interaction between the Solar Year (365.25d) and the GPS Draconitic Year
(351.4d) creates a mathematical "Beat Cycle" of approximately 25.4 years:

Tbeat = (365.25 × 351.4) / (365.25 - 351.4) ≈ 25.4 years

**Epoch-Weighted Folding Transfer:** The dataset covers 9,218
daily epochs over 25.3 years (2000–2025, 165,189,605 station pairs)—matching
one 25.4-year draconitic–solar beat cycle to within 0.4%. Over one full beat
cycle, a stationary 351.4-day draconitic sinusoid drifts through 359.4° of
phase relative to the solar calendar. Evaluating the exact modular folding
transfer operator across the 9,218 real observation epochs shows that
uniform daily weighting suppresses a stationary 351.4-day amplitude by
98.4% (amplitude transfer 0.0161, worst-case phase 0.0181, versus 0.985 for
a 365.25-day solar-year signal). However, because the IGS tracking network
expanded 13-fold over 2000–2025 (from ~3,081 pairs/day in 2000 to ~39,865
pairs/day in 2025), weighting by the actual daily pair counts reduces
stationary 351.4-day amplitude suppression to 47.7% (transfer 0.523,
worst-case phase 0.538). Moreover, because Pearson r is scale-invariant,
folding transfer suppresses amplitude rather than imposing a fixed
correlation ceiling on residual waveforms (the normalized residual of a
folded sinusoid can still align with a solar-year template up to |r| ≈ 1
at unfavourable initial phase).

**The Direct Period Discriminator:** Because real pair-count
growth prevents day-of-year folding alone from eliminating a stationary
draconitic harmonic, the decisive empirical discrimination is performed
directly on the unfiltered 9,218-day / 165,189,605-pair daily coherence
series without annual folding (Step 2.8 Test 3). Across a dense 170–205 day
forced-sinusoid scan, the spectrum peaks at 184.00 days; the physical
182.625-day semiannual period outperforms the 175.7-day GPS draconitic/2
harmonic by 8.74× in daily forced-sinusoid variance (ΔAIC = −44.1), with
phase-folded R² = 0.926 versus 0.359 and weighted Lomb–Scargle power ratio
8.75× (and stationary 175.7-day folding transfer into 182.625 days of
0.0119 uniform / 0.244 pair-weighted versus 0.997 self-control). Alongside
the perihelion-locked seasonal profile (GLOBAL r = −0.888; Southern
Hemisphere exact circular-shift directional p = 0.0294), this strongly
disfavours a stationary GPS draconitic contaminant. Nonstationary
orbit-model systematics—harmonics, evolving constellation geometry, or
era-dependent amplitudes—and separately processed per-constellation temporal
period separation (GPS 351.4 d vs GLONASS 423.4 d vs Galileo 357.0 d vs
BeiDou 361.0 d) remain open prospective tests; similarly, the 27-day
solar-rotation null (9,218-day forced R² = 0.0000, Step 2.2 r = 0.027)
serves as a frequency-selectivity control rather than a complete exclusion
of all solar-radiation-pressure harmonics.

**Summary of Draconitic Discriminators (Step 2.8):**

| Feature | Draconitic Prediction | Observed Signal & Transfer | Status |
| --- | --- | --- | --- |
| **Beat Folding Transfer** | 351.4 d drifts 359.4° over 25.3 yr (amplitude suppressed 98.4% uniform, 47.7% pair-weighted; no |r| ceiling) | Locked to perihelion (GLOBAL r = −0.888; Southern exact shift p = 0.0294); amplitude attenuation only | **PARTIAL (AMPLITUDE ONLY)** |
| **Reference Frame / Waveform** | Sun-Satellite Geometry (Local) | In-ecliptic aphelion-tangent phase (RA = 6°, Dec = +4°); Solar Apex null; Southern Step 2.10 favours pure |vorb| (ΔAIC = +8.25 vs CMB) | **DISFAVOURED** |
| **Same-Data 170–205 d Scan** | 175.7 days (GPS draconitic 2nd harmonic) | Peak at 184.00 d; 182.625 d beats 175.7 d by 8.74× daily variance (ΔAIC = −44.1), R² = 0.926 vs 0.359, Lomb–Scargle 8.75× | **STRONGLY DISFAVOURED** |
| **Multi-Constellation Period Test** | Constellation-specific draconitic periods (351.4 / 423.4 / 357.0 / 361.0 d) | Requires separately processed per-constellation time series (CODE MGEX is a combined-clock product) | **DEFERRED** |
| **27-Day Selectivity Control** | Solar-flux-locked 27 d surface rotation | Null at 27.275 d (9,218-day forced R² = 0.0000; Step 2.2 r = 0.027; selectivity control only) | **CONTROL PASSED** |

**Conclusion:** The unfiltered 9,218-day semiannual scan
(182.625 d vs 175.7 d, ΔAIC = −44.1, 8.74× daily variance ratio)
strongly disfavours a stationary GPS draconitic harmonic, while exact
epoch-weighted folding suppresses stationary 351.4-day amplitude by
47.7% (98.4% uniform). Nonstationary orbit-model systematics and
per-constellation temporal period separation remain open prospective
tests.

##### Systematic Exclusion of Alternative Hypotheses

The following table summarizes key alternative hypotheses and the
specific empirical controls that constrain each:

| Alternative Hypothesis | Empirical Constraint / Control | Section |
| --- | --- | --- |
| "Could be Draconitic error" | Unfiltered 9,218-day semiannual period discrimination (182.625 d beats 175.7 d GPS draconitic/2 by 8.74× variance, ΔAIC = −44.1) + 47.7% pair-weighted beat attenuation over 25.3 yr | §4.1.2.2 |
| "Seasonal ionospheric artifact" | Orbital-phase direction locked to celestial coordinates
(~16,000× variance ratio vs Solar Apex); no F10.7/Kp
correlation | §4.1.2.1 |
| "Processing-specific artifact" | 3-centre validation: R² = 0.92-0.97 (Bernese, NAPEOS, IGS combination) | §4.3.5 |
| "Local seasonal confound" | Hemisphere stratification: Global & SH trough at perihelion (r = −0.888, −0.792); unconstrained CODE NH summer-TEC-attenuated (r = +0.246), while Papers 3 & 14 recover in-phase NH/SH perihelion troughs | §3.2.4 |
| "Random chance" | Southern Hemisphere S / S_Quiet / S_Storm hit exact circular-shift floor (p = 1/34 = 0.0294; GLOBAL r = −0.888, IAAFT dir. p = 0.051), backed by 9,218-day semiannual scan (p = 8.1×10⁻⁶, ΔAIC = −44.1) and Paper 1 multi-centre replication | §3.2.1 |
| "Station density bias" | Anisotropy persists and strengthens after post-hoc density normalization (Normalized Ratio ≈
2.40) | §4.3.4 |
| "Generic ecliptic detection" | Best-fit direction explains ~210× more variance than other
ecliptic directions | §4.1.2.1 |
| "Single-constellation limitation" | MGEX multi-GNSS replication (Paper 14) confirms distance-structured spatial decay on combined multi-GNSS clocks (canonical isotropic λ = 1,925 ± 123 km, R² = 0.73–0.90; earlier 2020–2024 pilot λ = 3,042 ± 297 km, R² = 0.95); longitude-matched scale-ratio orbital coupling is significant (r = −0.623, p = 0.010 vs projected velocity), with model-free PA-difference corroboration (r = −0.881, p = 6.6×10⁻⁶), while monthly isotropic λ and the two anisotropy estimators remain non-decisive | §5.1 |

Each row represents a falsification opportunity. The consistency across
all tests strengthens the case for physical coupling.

#### 4.1.3 Event-Based Evidence: Planetary Alignments

Event-locked windows around planetary alignments are analyzed to test whether
the GNSS network responds to transient static gravitational configurations.
Under the estimator- and season-matched control suite (Step 2.6; §3.3.1),
all 47 eligible JPL outer-planet oppositions show no zero-lag ±15-day
mean-coherence pulse excess over 155 uniform random dates (1.07×, p = 0.43),
1,141 exact same-DOY seasonal calendar twins (p = 0.69; 500-ensemble median
p = 0.64), or under an identical free-centre Gaussian SNR control (1.20×,
p = 0.41). The broader 156-event alignment catalogue evaluated under the
pre-specified ±120-day free-centre Gaussian estimator (56/128 historical completed fits; 68/156 on interior-initialization replay)
characterizes estimator repeatability on the seasonal series and tests for
gravitational scaling (both GM/r² and GM/r³ null, p > 0.5).

**Multiplicity Note:** The ±120-day window was pre-specified,
but this does not calibrate the free-centre fit statistic: the fitted centre
and width are selected within each window, and all windows sample the same
autocorrelated seasonal series. Nominal Bonferroni and FDR counts from the
legacy catalogue are therefore descriptive diagnostics, not event-level
significance claims. Event specificity is assessed by the matched controls.

**Estimator- and Season-Matched Control and Baseline Catalogue Accounting:**

**Outer-planet opposition estimator-matched control (n = 47):**
Identical fixed-centre ±15-day contrasts yield 1.07× vs 155 uniform random
dates (p = 0.43) and 0.95× vs 1,141 exact same-DOY seasonal twins (p = 0.69;
overlap-free twins p = 0.71); identical free-centre Gaussian SNR fits yield
1.20× (p = 0.41)

**Free-centre catalogue provenance:** the archived run completed
128 fits and yielded 56 nominal ≥2σ fits; the interior-initialization replay
completed all 156 windows and yielded 68. These differ because the archived
initialization failed on 28 boundary cases; neither count is a calibrated
event-specific detection rate.

Together with the season-preserving controls of Paper 3 (Step 2.6b), these
estimator-matched tests confirm that free-centre Gaussian fits reflect
seasonal-curve sampling rather than discrete opposition impulses, consistent
with GNSS datum absorption of common-mode static planetary potentials.

**Descriptive free-centre replay counts (±120-day windows; not event-detection rates):**

**Mercury:** 41/80 nominal fits ≥2σ

- **Mars:** 6/12 nominal fits ≥2σ

- **Jupiter:** 8/23 nominal fits ≥2σ

- **Saturn:** 9/25 nominal fits ≥2σ

- **Venus:** 4/16 nominal fits ≥2σ

**Interpretation (Synodic Window-Overlap Sampling):** These planet-stratified values describe nominal fits from the same ±120-day (240-day span) free-centre search applied to each event window. They do not measure a discrete planetary impulse or establish a mass hierarchy; rather, differences across planets reflect how each planet's synodic cadence samples the underlying annual and semiannual seasonal coherence cycle (§3.2, §3.4):

**Mercury (88-day orbital / 116-day synodic period):** Each 240-day window spans 2.73 orbital periods (2.07 synodic cycles), so 80 conjunction windows heavily overlap across the 25.3-year span and repeatedly capture the annual/semiannual coherence crests (51.3% nominal ≥2σ).

**Venus (225-day orbital / 584-day synodic period):** Each 240-day window spans 1.07 orbital periods (16 windows across 25.3 years; 25.0% nominal ≥2σ).

**Mars (687-day orbital / 780-day synodic period):** Each 240-day window spans 0.35 orbital periods (12 windows; 50.0% nominal ≥2σ).

**Jupiter (4,333-day orbital / 399-day synodic period):** Each 240-day window spans 0.055 orbital periods (23 windows; 34.8% nominal ≥2σ).

**Saturn (10,759-day orbital / 378-day synodic period):** Each 240-day window spans 0.022 orbital periods (25 windows; 36.0% nominal ≥2σ).

Because a 240-day search window spans two thirds of a calendar year, an unconstrained Gaussian fit naturally latches onto the seasonal coherence modulation whenever an event window overlaps an annual or semiannual extremum, explaining why estimator-matched random dates yield comparable free-centre SNR (1.20 vs 1.00, p = 0.41; §3.3.1).

**Fitted Amplitude Dispersion:** Across the 56 nominal ≥2σ fits in the legacy run (and 68 in the interior-initialization replay), absolute fitted amplitudes span 0.3% to 4.0% (median ≈1.1%) of the coherence scale. This dispersion reflects variation in background seasonal phase, window overlap, and local station-pair sampling density across epochs rather than event-specific planetary forcing.

Absence of Classical Gravitational Scaling — Expected Consequence of Datum Projection:

Testing whether fitted amplitudes correlate with uniform gravitational potential (GM/r), gravitational acceleration (GM/r²), or tidal-gradient (GM/r³) predictions confirms a complete null across both the historical candidate set (N=56) and the complete interior-initialization replay (N=68 ≥2σ and all N=156 windows):

| Scaling Model | Pearson r | p-value | Spearman ρ | p-value |
| --- | --- | --- | --- | --- |
| **Uniform Potential (M/r, Replay N=68)** | −0.040 | 0.745 | −0.052 | 0.675 |
| **Gravitational (M/r², Historical N=56 / Replay N=68)** | −0.042 / −0.055 | 0.759 / 0.654 | −0.080 / −0.084 | 0.557 / 0.494 |
| **Tidal (M/r³, Historical N=56 / Replay N=68)** | −0.087 / −0.114 | 0.522 / 0.353 | −0.069 / −0.074 | 0.613 / 0.551 |

Uniform potential (M/r), gravitational acceleration (M/r²), and tidal gradient (M/r³) models all show null correlation (all p ≥ 0.35)

No planetary mass hierarchy: fitted window amplitudes reflect seasonal-curve sampling across Mercury (0.055 M⊕) through Jupiter (318 M⊕) rather than static potential depth

**Why This is Expected (Not a Failure):** The absence of mass
scaling is consistent with the expected datum projection of common-mode
components in IGS clock estimation.
CODE's processing pipeline (Dach et al. 2024) implements undifferenced
carrier-phase and pseudorange least-squares adjustment where receiver clock
parameters are estimated at each epoch by minimizing squared residuals
across all satellite observations. This architecture has two critical
consequences:

### The Geometric Filter: Addressing the Absence of Mass Scaling

The observation that planetary response correlates with alignment geometry
but not mass (e.g., no $GM/r^2$ scaling) is physically paradoxical only if
one assumes the network is measuring force. This is resolved by explicitly
defining the signal processing transfer function:

**Hypothesis: GNSS Processing as a High-Pass Geometric Transfer Channel**

The hypothesis is that standard GNSS processing algorithms act as a high-pass
filter for geometric information, removing energetic (common-mode) signals
while transmitting differential structure. This hypothesis is testable
via synthetic signal injection through the actual processing chain.

**Explanation:**

Leading common-mode clock components lie in the datum subspace, while
explicitly modelled orbital and relativistic terms are removed a priori.
The surviving differential covariance therefore need not retain simple
$M/r^2$ or $M/r^3$ scaling.

IGS/CODE solutions constrain the network to a stable realization of
the terrestrial reference frame (datum), absorbing common-mode
components at every epoch.

The "missing" mass signal is therefore not a failure of detection; it
is consistent with absorption by the datum constraint.

**Implication (if hypothesis holds):**

The retained signal would therefore be the differential kinematic signature
relative to the background frame. This residual would be sensitive only to the
geometric angle of incidence of the external perturbation (alignment),
not its absolute magnitude (mass). The network would act as an interferometer, not
a gravimeter. Validation requires synthetic signal injection, covariance
propagation, processing-era change-point tests, and shared-datum controls.

1. Explicit Relativistic Corrections (Removed A Priori):

Periodic eccentricity effect: $-\frac{\sqrt{\mu}}{c^2}e\sqrt{A}\sin
E$ explicitly removed from clock model (Kouba 2015; up to 44 ns for
GPS)

Constant gravitational redshift: Factory-adjusted satellite
frequencies account for ~38 µs/day altitude difference

Sagnac effect: Earth rotation correction (~133 ns equatorial
stations)

2. Implicit Least-Squares Suppression (Common-Mode
Filtering):

Network-wide frequency offsets (where all stations shift together)
lie in the datum subspace absorbed by clock estimation

Unmodelled network-common clock components lie in the datum
subspace; simple M/r² or M/r³ scaling therefore need not survive
in differential covariance

Differential signals (station-pair correlations) contribute
minimally to squared residual sum and survive processing

This hypothesised dual mechanism would create a natural dichotomy: energetic effects
(proportional to gravitational potential) would be removed, while geometric
effects (correlation structure, anisotropy patterns) would be preserved. The
datum-projection mechanism is consistent with cross-centre consistency across three analysis
centres using fundamentally different software implementations, though a definitive
test requires synthetic signal injection through the actual processing chain:

| Analysis Centre | Software | GM/r² Scaling | Correlation Pattern |
| --- | --- | --- | --- |
| CODE | Bernese GNSS Software | Absent | R²=0.970 |
| IGS Combined | Multi-centre weighted combination | Absent | R²=0.920 |
| ESA | Proprietary (independent Kalman filter) | Absent | R²=0.950 |

The consistency across software-diverse processing chains (R² = 0.920-0.970,
Paper 1; shared tracking network) supports that datum projection and common-mode suppression are
reproducible features of GNSS processing methodology, not a post-hoc
rationalization. If the "datum-projection suppresses mass signals" were merely
an excuse, different software implementations would show different results.
Cross-centre reproducibility shows that this suppression is not specific to
one software implementation; it does not by itself establish the physical
transfer mechanism.

Datum projection and common-mode suppression are reproducible features of
GNSS processing methodology; the specific transmission of a TEP covariance
signal remains a falsifiable transfer hypothesis to be tested by synthetic
signal injection.

**Predicted Behavior in Processed vs Raw Data:**

| Observable | Processed Data | Raw Carrier Phase | Status |
| --- | --- | --- | --- |
| GM/r² scaling | Absent (filtered) | May be recoverable in raw-link observables | Observed |
| Phase coherence structure | Preserved | Should persist | Observed |
| Orbital modulation | Detected (r=-0.888) | Should persist | Observed |
| Event detection rates | No mass scaling | Test pending | ? Unknown |

**Mechanism of Transmission (Why Signal Survives):**

The survival of these correlation structures has a concrete candidate mechanistic explanation in
the specific constraints applied in the Bernese GNSS Software (Dach et al.,
2015) used by CODE. The estimation process minimizes residuals using the
Undifferenced Ionosphere-Free Linear Combination (L3)—the
convention for all IGS precise clock products (Kouba, 2015). To resolve the
inherent rank deficiency in undifferenced processing, a
datum constraint must be applied: either a single reference
clock is held fixed, or equivalently a
zero-sum condition is enforced (∑ satellite clock
corrections = 0 at each epoch) (Ray et al., 2017). Both approaches force any
network-wide common-mode signal (such as a global gravitational potential
shift) into the reference timescale, effectively removing it from the
estimated clock parameters. However, differential signals—specifically the
*phase relationships* between receivers relative to this constrained
reference—are not targeted by this condition. Thus, the processing acts as a
specific filter: it is opaque to scalar potential shifts (energetic
coupling) but transparent to vector gradients (geometric coupling). The fixed-centre opposition test in Step 2.6 finds comparable contrasts at matched control dates.

**Critical Technical Confirmation:** The Bernese GNSS Software
documentation explicitly states that "zero-difference network solution
solving for all receiver and satellite clock parameters" is
"equivalent to a consistent double difference solution"
(Dach et al., 2015). Double-differencing is the standard technique that
*mathematically eliminates* common-mode signals (including receiver
clock biases and network-wide offsets) while preserving differential
observables. This equivalence confirms that CODE's undifferenced processing
inherently removes common-mode structure—exactly as the datum-projection
mechanism predicts.

**Quantitative Evidence for Differential Survival:**
Independent CME studies demonstrate this selectivity empirically. Li et al.
(2024) report that after common-mode filtering, interstation correlation
coefficients decrease from 0.50–0.71 to 0.29–0.38—a ~50% reduction.
Crucially, *significant residual correlation persists* (R ≈ 0.3).
This quantifies precisely what the argument predicts: common-mode signals
are suppressed, but differential structure (10-40% of original correlation
magnitude) survives the processing chain. The TEP signatures detected in this analysis
occupy this "transmitted" differential channel.

Addressing the "Convenient Shield" Critique: Is the Processing-Transfer
Hypothesis Falsifiable?

A skeptical reviewer might argue: "The datum-projection mechanism is
unfalsifiable—if mass scaling were present, you'd claim victory; since it's
absent, you claim the transfer removed it."

**This critique fails on empirical grounds:**

**1. Multi-Centre Validation (Paper 1):** Three
software-diverse analysis centres over substantially the same tracking
network (CODE: Bernese GNSS
Software; IGS: weighted multi-centre combination; ESA: proprietary software)
all showed:

• *Identical* absence of GM/r² scaling in planetary
events

• *Consistent* correlation patterns (R² =
0.920-0.970)

• *Same* lack of mass-dependent amplitude
hierarchy

If the "datum-projection suppresses mass signals" were a post-hoc excuse, this study
would expect different software implementations to show different results.
Instead, the consistency across software-diverse processing chains
*supports* that datum-projection of common-mode signals is a real, reproducible
feature of GNSS processing methodology.

**2. Falsifiable Prediction:** The datum-projection mechanism
makes a clear, testable prediction:

• **Processed data:** No GM/r² ordering of
event amplitudes (common-mode components absorbed by datum estimation) - Observed;
a weak continuous M/r² correlation persists in the daily series
(r = −0.099, p = 0.032)

• **Raw carrier-phase data:** Mass-dependent terms
are separately recoverable only in an explicitly referenced raw-link analysis;
not the claimed conformal covariance observable

This is explicitly acknowledged as a critical next step (§5.1). The proper test
of the datum-projection mechanism is whether injected common-mode and differential
signals pass through the processing pipeline as predicted—not merely whether raw
data lacks GM/r² scaling. This is the opposite of unfalsifiable—it's a concrete,
testable hypothesis with clear success/failure criteria.

**Conclusion:** The datum-projection mechanism is not a
"convenient shield"—datum projection and common-mode suppression are
established features of GNSS processing methodology (confirmed across
software-diverse products from three processing centres). Their specific
mapping of a TEP covariance signal into the observed residual structure
remains a falsifiable transfer hypothesis requiring synthetic-injection
validation. The consistency across processing centres strengthens, rather
than weakens, the case.

**Future Validation:** Simulation studies injecting known
synthetic signals into the GNSS processing pipeline would provide
independent verification of the claimed transfer behaviour. Such simulations,
while beyond the scope of this empirical study, represent an important
methodological validation step.

**Supporting Evidence from GNSS Literature:** The GNSS
community has independently documented the exact phenomena detected in this analysis—without
recognizing their physical significance. Li et al. (2024) note that "as the
distance increases, the impact of CME between stations gradually decreases"
with correlation diminishing "beyond approximately 2000 km"—qualitatively
consistent with the distance-dependent decay measured in this analysis (azimuth-averaged decay scale λ ≈ 3,210 km, cross-sector mean 4,201 km). Crucially, they
acknowledge "there is no consensus on the physical origin of CME."
Similarly, Chanard et al. (2020) report that surface loading models explain
only 30-50% of seasonal GNSS signals, with the remainder "only partially
understood." These documented but unexplained anomalies align qualitatively with
the present findings (see §4.1.7 for detailed correspondence).

#### 4.1.4 Geophysical Couplings: Earth's Own Rhythms

This section shows that the GNSS network is also coupled to Earth's own
rotational dynamics, providing a link between external gravitational
influences and internal geophysical processes.

**Nutation Signatures:**

**Physical Semiannual Coherence Component (182.625 d):** R² = 0.926 (100,000-shuffle bin-mean permutation p = 0.00013, F-test p = 8.1×10⁻⁶; 0.904 at legacy 182.6 d left-edge coordinates) across the complete unfiltered 165,189,605-pair record. At exact circular-mean bin phases (φ₀ = −26.6°), maxima occur near January 14 and July 16 and troughs near April 15 and October 15; crucially, on identical data the 175.7-day GPS draconitic/2 harmonic collapses to R² = 0.359 (p = 0.133), with an 8.74× daily forced-sinusoid variance ratio and 8.75× weighted Lomb–Scargle power ratio favouring 182.625 d. Phase alone does not discriminate against an equinox-linked coherence-degradation mechanism, and the ionospheric channel is bounded instead by the local-night and F10.7/Kp null controls.

**Main Nutation (18.6 years):** R² = 0.652 exact-phase (0.592 pair-weighted bins; 0.641 left-edge). A
preliminary nutation-aligned component is observed over 1.36 cycles —
each phase bin carries at most two independent cycle realizations, so
amplitude and phase are single-cycle-dominated — with the detection
priced against the phase-shuffled permutation null (p = 0.0010; the
point estimate exceeds the 99th null percentile), providing candidate
evidence for sensitivity to multi-decadal
astronomical structure pending full red-noise surrogate replication.

**Chandler Wobble (14-month polar motion):**

R² = 0.096. At the prescribed 433-day Chandler period, the network
exhibits a weak but phase-coherent response across approximately 21
cycles (phase stability = 0.72). Its amplitude falls below the primary
significance threshold (R² > 0.15), so it is treated as a
Chandler-consistent secondary signature rather than an independent
detection. The reduction from previous estimates reflects rigorous
period enforcement, favoring physical accuracy over overfitting.

Physical Interpretation: The GNSS timing field appears sensitive to Earth's
geophysical state. The observations indicate responses to both external
gravitational influences (planets, Sun, Moon) and internal dynamics
(rotation, precession, polar motion). This combination is not reproduced by
simple atmospheric or instrumental explanations considered here.

#### 4.1.5 Network-Wide & Sustained Dynamics

These analyses indicate a global, persistent component; local or
transient-only explanations do not account for all signatures evaluated.

**Network Mesh Coherence:** Score = 0.582, indicating
coordinated behavior across global stations.

**Smoothing window used:** 240 days, suggesting the effect
operates on seasonal timescales.

**Physical Interpretation**: The observed timing-covariance
modulation is a sustained, continuous seasonal and geophysical signal rather
than a series of discrete planetary-alignment pulses: estimator- and
season-matched controls on outer-planet oppositions (Step 2.6, §3.3.1) show
no zero-lag event excess ($p = 0.43\text{–}0.69$), while the continuous daily
network-coherence series retains only a weak exploratory covariance with the
composite planetary proxy ($r = -0.099$, $p = 0.032$ for mean coherence;
$r = +0.116$, $p = 0.012$ for inter-pair dispersion at $N_{\rm eff} \approx 472$, §3.5.1).

#### 4.1.6 Convergence and Physical Interpretation

The convergence of multiple signatures on systematic patterns is
summarized, with the data stream underlying each analysis made
explicit. The phenomenology is carried by two base observables: the
directional EW/NS anisotropy-ratio series (34 overlapping 30-day
windows) and the daily network-coherence series. Signatures derived
from the same observable are characterizations of one dataset, not
independent evidence streams:

**Spatial Anisotropy** establishes a stable geometric
structure persisting over decades (anisotropy-ratio observable,
§3.1)

**Orbital Motion** shows this structure varies with
Earth's heliocentric dynamics (annual modulation of the same
anisotropy-ratio series, §3.2.1)

**Directional Search** identifies a preferred
directional template at Earth's aphelion-velocity tangent (~18° from
the CMB antipode; the Solar-Apex template is rejected outright, while
the apex-anchored CMB template's anti-correlation is the predicted
signature of a net-speed coupling), characterizing the annual
phase of the same modulated
anisotropy series (§3.2.6), as is the hemisphere stratification
control (§3.2.4). The present fixed-magnitude directional scan does not measure the
relevant background-speed amplitude (§2.3.5); the Step 2.10 GLOBAL
CMB net-speed preference (ΔAIC = −8.40) does not replicate in Southern
hemisphere controls (ΔAIC = +8.25 favouring pure |vorb|) and
remains exploratory (§3.2.3)

**Planetary Events** serve as a selectivity and datum-projection
control on the daily-coherence series (§3.3 — estimator- and season-matched
controls across 47 eligible outer-planet oppositions confirm no zero-lag
±15-day mean-coherence impulse excess, p = 0.43–0.69, consistent with the
GM/r² and GM/r³ scaling nulls)

**Nutation/Chandler Wobble** show coupling to Earth's
rotational dynamics (daily-coherence series at prescribed
geophysical periods, §3.4)

**Network Coherence** shows coordinated behavior at global
scales (daily-coherence series, network-covariance statistic,
§3.5.1)

**Continuous Correlation** reveals sustained gravitational
influences (daily-coherence series, planetary-configuration
predictor, §3.5.2)

Taken together, these seven convergent findings reduce to two base
observables — the anisotropy-ratio modulation (items 1–3) and the
daily network-coherence series (items 4–7, each applying a distinct
physical predictor or prescribed period) — plus the genuinely
external replication supplied by Paper 1's multi-centre products and
the MGEX analysis. The evidence structure is therefore one strongly
modulated directional observable with several geometric
characterizations, a second independent coherence observable tested
against four distinct geophysical and planetary predictors, and
cross-dataset replication — consistent with
systematic coupling effects in GNSS timing networks. The directional
result (§4.1.2.1) is particularly significant: it transforms the
phenomenology from "velocity-dependent modulation" to "phase-locked
orbital-directional covariance," providing strong directional discrimination —
the Solar-Apex template is rejected at ~16,000× variance ratio and the
physical 369.82 km/s CMB-apex template is weak (r = −0.257), and Step 2.10's
hemispheric audit favours pure heliocentric orbital speed in the Southern
hemisphere (ΔAIC = +8.25), leaving cosmological rest-frame discrimination
open pending epoch-resolved tests.
The convergence of spatial, temporal, geophysical,
and directional signatures—each surviving rigorous statistical
validation—creates a phenomenological framework that warrants theoretical
interpretation. Several conventional explanations fail to reproduce this
multi-signature convergence, though further replication and raw-data
analysis remain essential for mechanistic understanding.

#### 4.1.7 Reinterpreting Known GNSS Anomalies: TEP as Unifying Framework

A remarkable feature of this analysis is that every major finding
corresponds to a documented but unexplained anomaly in the GNSS literature.
The geodetic community has spent decades cataloging these systematic
effects—filtering them as "errors" because no physical mechanism was
available to interpret them. TEP provides the first theoretical framework
that unifies these disparate anomalies under a single physical mechanism.

| Documented GNSS Anomaly | Literature Status | TEP Finding |
| --- | --- | --- |
| **Distance-dependent CME correlation** | "Correlation diminishes beyond ~2000 km" (Li et al. 2024);
*"no consensus on physical origin"* | λ ≈ 3,210 ± 389 km (azimuth-averaged exponential R² = 0.945; Gaussian R² = 0.965); sector dispersion 4,201 ± 1,967 km |
| **Unexplained seasonal signals** | "Surface loading models explain only 30-50%" (Chanard et al.
2020); *"remain only partially understood"* | Orbital velocity r = -0.888 (annual); Semiannual coherence
component R² = 0.926 (182.625 d) |
| **E-W vs N-S directional asymmetry** | "Significant variation patterns in N and E directions" (Li
et al. 2024) | EW:NS anisotropy = 2.16:1, stable over 25 years |
| **Spurious draconitic/orbital signals** | "Spurious periodic signals at harmonics of GPS draconitic
year" (Ray et al. 2007, cited in Chanard 2020) | Perihelion-locked orbital coupling (GLOBAL r = −0.888; Southern exact circular-shift p = 0.0294) and unfiltered 9,218-day semiannual separation (182.625 d vs 175.7 d, ΔAIC = −44.1) |
| **Unexplained clock frequency offset** | "Robust difference (58 ± 22 s) between GPS periodic
frequency and orbital period—reason remains unexplained" (Senior et al., Cheng et al. 2023) | Velocity-dependent time effects (TEP core prediction) |

**Key Insight: From "Noise" to Signal**

The GNSS processing methodology was designed to produce clean navigation
products, not to preserve subtle physical signals. Without a theoretical
framework to interpret distance-dependent correlations, seasonal
modulations, or directional anisotropies, these effects were classified as
"Common Mode Error" (CME) and filtered out.

**What the literature says:**

• "There is no consensus on the physical origin of CME" (Li et
al. 2024)

• Seasonal signals "remain only partially understood" (Chanard
et al. 2020)

• Clock frequency discrepancy "remains unexplained" (Cheng et
al. 2023)

**What TEP provides:** A unified physical
mechanism—velocity-dependent spacetime-geometry modulation—that predicts
distance-structured correlations, orbital coupling, directional anisotropy,
and sensitivity to gravitational configurations. Every documented anomaly
becomes an expected feature rather than unexplained noise.

**Implications:** If TEP is correct, decades of GNSS data
contain systematic temporal-gravitational signatures that have been
inadvertently filtered as "errors." The raw carrier-phase analysis proposed
in §5.1 would not only test the datum-projection mechanism but
potentially recover the full amplitude of these effects before common-mode
suppression. This represents a paradigm shift: the "noise" that geodesists
have spent years removing may itself be the signal of a new physical
phenomenon.

### 4.2 Continuity with the Multi-Centre Study

**Amplitude-scaling note (see §2.1.3).** Processed GNSS clock
products eliminate common-mode frequency shifts; consequently any
mass-proportional *GM ⁄ r²* signature is largely removed.
The phase-coherent, differential metrics employed here respond to differential
clock-sector covariance $C_A$ — a fluctuation-transfer channel distinct from
the static conformal-depth factor $S_A^{(\oplus)} \approx 0.65$ — not to absolute potential.
The datum-projection filter and pairwise screening decouple the
observed geometric amplitudes from simple
*GM ⁄ r²* expectations. Future raw-carrier analyses will
be required to test mass-scaling directly.

A critical validation of long-baseline recovery requires comparing this 25-year
CODE analysis to the multi-centre study. The multi-centre study established
comprehensive validation through 388 statistical tests across 19 families,
extensive null testing (temporal shuffle, spatial shuffle, phase
randomization), cross-centre validation (R² = 0.920-0.970), and rigorous
controls for ionospheric conditions, solar activity, and instrumental
effects. This study builds on that validated foundation by extending the
temporal baseline to access long-period phenomena. This section documents
claim-by-claim status:

**Replicated (Confirms Temporal Stability)**:

**Spatial Anisotropy**: EW > NS structure confirmed (Paper 1 typical λEW/λNS ≈ 0.55–2.03, peaks up to ~4.75, discussion quoting ~2.75×; this study EW/NS = 2.16, strength = 1.981 ± 0.23)

**Orbital Velocity Correlation**: Multi-centre study r = −0.571 to −0.793 across centres; long-span r = −0.888 (see §3.2 for numeric values)

**Planetary Event Channel**: The historical catalogue yielded
56 nominal ≥2σ fits among 128 completed fits; the interior-initialization
replay yields 68/156. These are descriptive free-centre outputs, not
family-wise event detections.
Estimator- and season-matched control (§3.3.1): across all 47 eligible
JPL outer-planet oppositions under identical fixed-centre ±15-day
windowing, planetary events show no significant excess over 155 uniform
random dates (1.07×, p = 0.43) or 1,141 exact same-DOY calendar twins
(p = 0.69), and identical free-centre Gaussian fits yield p = 0.41 —
confirming that free-centre catalogue counts reflect seasonal-curve
sampling rather than discrete opposition impulses (see §3.3, Paper 3
Step 2.6b).

**Strengthened (Higher Statistics)**:

**Event Statistics**: Expanded from 8 predeclared events to
156-event comprehensive survey (catalogue counts descriptive — §3.3)

**Orbital Coupling**: 25.3-year baseline vs 2.5
strengthens velocity correlation inference

**New (Long-Period Access)**:

**18.6-Year Nutation**: Preliminary — R² = 0.652 exact-phase (0.592 pair-weighted bins), permutation p = 0.0010 (1.36 cycles; cycle-limited amplitude; multi-centre
study: inaccessible)

**Long-baseline Aggregate Phase Coherence**: Signatures recovered consistently in the pooled 25.3-year day-of-year aggregate across 2+ solar
cycles (era-block decomposition pending)

**Replicated (Confirms Temporal Stability)**:

**Network Covariance Score (Collective Network Coherence)**: Index = 0.582,
consistent with multi-centre range (CODE: 0.624, IGS: 0.579, ESA: 0.602)

**Cross-Centre Validation Status**: The multi-centre study's
critical contribution was cross-centre validation (R² = 0.920-0.970 between
CODE, IGS, ESA), demonstrating the phenomenon is reproducible across the
processed products examined so far over 2.5 years. This study extends temporal
coverage but cannot confirm whether long-baseline signatures (18.6-year
nutation) are reproducible across other processing centres until IGS and ESA
archives extend backward. Cross-centre agreement establishes robustness across
processed-product pipelines, but does not alone determine the physical origin
because the centres share observations, conventions and some modeling assumptions.

### 4.3 Physical Interpretation

Within this picture, a distributed clock network such as GNSS is effectively
a detector of gradients and modulations in the temporal field. TEP broadly
predicts (i) direction‑dependent correlation structures aligned with the
system’s motion; (ii) velocity‑dependent modulation of correlation lengths;
and (iii) sensitivity to changing gravitational configurations. The present
work is a TEP‑motivated empirical investigation of whether such signatures
are present in long‑baseline GNSS timing data.

#### 4.3.1 Consistency with TEP Predictions

The observations align closely with Temporal Equivalence Principle
predictions across multiple convergent signatures:

**Predicted:** Correlation length modulation with orbital velocity and ecliptic apex declination

**Observed:** λ varies with orbital velocity (GLOBAL r =
−0.888; non-overlapping 30d subsets p = 1.19×10⁻⁵–7.51×10⁻⁴ [3.37–4.38σ],
exact 30d boxcar Neff = 11.33 p = 2.00×10⁻⁴ [3.72σ], boxcar
MC p₂s = 1.5×10⁻⁵ [4.33σ], residual Neff,resid =
6.79 AR(1) MC p₂s = 6.5×10⁻⁵ [3.99σ], conditional phase-only
FFT dir. p = 0.080 / IAAFT p = 0.051; Southern S / S_Quiet / S_Storm
<1° anti-phase lock pphase = 0.0018–0.0047 and exact
circular-shift directional p = 0.0294)

Assessment: Confirmed at 3.4–4.4σ under window-overlap and residual-ACF nulls and <1° Southern perihelion phase lock across 25.3 yr; corroborated on raw RINEX in Paper 3 and multi-GNSS MGEX in Paper 14

**Predicted:** Non-linear gravitational coupling in
correlation structure (not classical GM/r² in absolute frequencies)

**Observed:** Matched-date controls find no excess for the fixed-centre opposition contrast. The legacy free-centre fits are descriptive.

Assessment: Consistent with TEP expectations when classical
gravitational signatures are removed by processing but phase-coherent
correlation structure survives

**Predicted:** Geometric anisotropy aligned with motion:
spherical-horizon projection across the 474-station network ($\langle|\phi|\rangle = 36.88^\circ$, $\varepsilon = 23.44^\circ$) predicts $\mathcal{R}_{\rm EW/NS} = 2.13$ (mean lat) and $2.02$ (ensemble)

**Observed:** E-W elongation (2.16:1 ratio, 1.5% match; strength 1.981 ± 0.23, 0.19σ match) consistent with
Earth's orbital plane

Assessment: Quantitatively confirmed (1.5% / 0.19σ agreement, zero free parameters)

**Predicted:** Global field-like behavior

**Observed:** Network coherence score 0.582 across 102 non-overlapping 90-day windows (104 pipeline bins)

Assessment: Consistent with TEP expectations

**Predicted:** Multi-scale temporal coupling

**Observed:** Signatures from hours (events) to decades
(nutation)

Assessment: Consistent with TEP expectations

#### 4.3.1.1 Order-of-Magnitude Considerations

The 19% geometric modulation observed in EW/NS ratios is a network-level
anisotropy ratio rather than a fractional clock-frequency amplitude. A naive
v²/c² estimate yields ~10⁻⁸ for orbital speeds, but this quantity is not
directly comparable to the observed anisotropy ratio because the two are
different observables: one is a microscopic energetic amplitude, the other
is a macroscopic covariance-shape parameter projected through the GNSS
measurement and processing chain. The magnitude and sign of the GNSS
transfer function remain to be calibrated with raw/RINEX data and
end-to-end signal injection. For the detailed architecture, see §2.1.3.2.

**Context:** A naive kinematic benchmark at orbital velocity is
v²/c² ≈ 10⁻⁸. The observed anisotropy ratio (EW/NS = 2.16; strength = 1.981 ± 0.23)
and ~19% seasonal modulation are dimensionless geometric covariance-shape
parameters governed by the spherical-horizon projection of the ecliptic
velocity vector across the 474-station network ($\langle|\phi_{\rm lat}|\rangle = 36.88^\circ$,
$\varepsilon = 23.44^\circ$; `step_2_11_horizon_anisotropy_derivation.json`),
which yields $\mathcal{R}_{\rm EW/NS} = 2.13$ at the network mean latitude
($1.5\%$ agreement) and $2.02$ across the station ensemble ($0.19\sigma$
agreement), while raw RINEX carrier-phase and synthetic end-to-end transfer
validation are completed in Paper 3 (TEP-GNSS-RINEX).

The Interferometer Analogy: Moiré Patterns in Spacetime

The large observed modulation (19% change in anisotropy shape) arising from
a tiny kinematic input ($\Delta v/c \approx 10^{-4}$) is physically
intuitive as a geometric analogy, though not a quantitative derivation:

**Interferometer, not Gravimeter:** A gravimeter measures
*potential energy* (amplitude), which requires massive energy
transfer. An interferometer measures
*phase relationships* (information), which can be extremely sensitive
to geometry.

**The Moiré Effect:** Consider two stiff mesh grids overlaid. A
microscopic rotation of one grid produces macroscopic "Moiré fringes" that
shift dramatically across the entire surface. The energy required to rotate
the grid is negligible, but the structural consequence (the fringe shift) is
huge.

By analogy, the GNSS correlation field may behave like such a "stiff" geometric structure.
The 19% modulation would then be a Moiré-like
fringe shift in the correlation pattern driven by the subtle kinematic
rotation of Earth's orbital velocity vector. This analogy provides physical
intuition but does not constitute a quantitative resolution of the
$10^{-7}$-to-19% gap; that requires end-to-end signal injection through the
actual processing chain.

**Resolution: Information Resonance vs. Force Coupling**

This distinction provides a possible qualitative interpretation of the
apparent conflict between the "stiff" response
(19% modulation) and the "weak" coupling (no mass scaling):

**Amplitude = Energy (Suppressed):** Simple energetic
couplings ($GM/r^2$) are consistent with absorption by datum estimation
(see §2.1.3); their absence in differential covariance is expected
under a priori relativistic modelling.

**Phase = Information (Transmitted):** The network detects
the *information content* of the gravitational
configuration—specifically, the synchronization geometry.

This could account for why the observed response does not follow a simple
planetary-mass hierarchy. The network may not be weighing the planets (force
coupling); it may be detecting the coherence resonance of their alignment
events (information resonance).

#### Open Question: Quantitative Geometric Coupling Theory

While the datum-projection mechanism is consistent with the *apparent* discrepancy
by distinguishing energetic from geometric observables, a complete
theoretical framework should derive the expected magnitude of geometric
coupling (correlation ratio modulation) from first principles. The
current framework predicts:

**Qualitative:** Geometric coupling should modulate
with velocity ✓ (confirmed: r = -0.888)

**Qualitative:** Anisotropy should align with motion ✓
(confirmed: EW > NS, orbital-phase direction in ecliptic)

**Quantitative:** Magnitude of ratio modulation →
requires extended theory

Raw carrier-phase analysis (§5.1) will provide critical constraints: if
the 19% modulation persists in minimally processed raw data, it reflects genuine
physical coupling; if it diminishes, the processing chain may contribute
to the observed amplitude through differential transmission effects.
Either outcome advances theoretical understanding.

These mechanisms remain hypotheses requiring validation through raw
carrier-phase analysis and multi-constellation comparison. The phase
relationships (orbital coupling, the orbital-phase direction, planetary events) are
reproducible across the processed products examined so far; their raw-data origin
remains to be established, and the amplitude scaling remains
an open question addressed in §5.1-5.2.

#### 4.3.1.2 Resolution of Gravitational Scaling Anomaly (Step 2.3 Analysis)

Post-hoc physical modeling (Step 2.3) confirmed the absence of classical
gravitational scaling. Analysis of 156 planetary event windows revealed no
significant correlation between fitted modulation amplitudes and tidal
parameters ($M/r^3$) or gravitational field strength ($M/r^2$):

- **Amplitude vs Tidal ($M/r^3$):** $r = -0.087$ ($p = 0.522$)

- **Amplitude vs Gravity ($M/r^2$):** $r = -0.042$ ($p = 0.759$)

Together with the estimator- and season-matched null controls of Step 2.6
(§3.3.1), which find no zero-lag pulse excess at outer-planet oppositions
relative to uniform random dates ($p = 0.43$) or exact seasonal calendar
twins ($p = 0.69$), this absence of mass-over-distance scaling confirms that
discrete planetary alignments do not produce classical tidal or potential
pulses in processed GNSS clock products. The nominal free-centre window fits
instead sample the underlying seasonal covariance curve without $GM/r^2$
ordering, consistent with common-mode datum absorption of static
gravitational potentials while the differential kinematic covariance
signatures persist.

**Consistent with Processing-Transfer Hypothesis (§2.1.3):** The absence of
mass scaling is consistent with the hypothesised high-pass transfer nature of GNSS
processing described in §2.1.3. If the energetic component (proportional
to $GM/r^2$) is suppressed by least-squares adjustment, the surviving signal
would be phase-coherence geometry, which depends on alignment rather than
mass. This interpretation remains a hypothesis pending synthetic signal injection
through the actual processing chain.

#### Theoretical Interpretation: The Network as a Covariance-Stress Detector

Standard GNSS processing imposes a global synchronization solution on a
spatially structured temporal-covariance field. The residual covariance
can therefore probe open-path conformal clock-sector covariance $C_A$. It does not by
itself establish synchronization non-integrability; residual closed-loop
holonomy remains a separate observable. In the isotropic-conformal
shorthand ($\sigma = -1$, $B = 0$) or in a frame comoving with $U_\mu$, the
synchronization holonomy vanishes ($\oint d\ln A = 0$ for a smooth field);
on Paper 0's canonical $\sigma = 1$ reciprocal metric, however, Earth's motion
relative to $U_\mu$ produces a zero-parameter sidereal kinematic-reciprocal
holonomy floor even at $B_{\rm eff} = 0$ ($3.83 \times 10^{-21}$ s reference;
$5.08 \times 10^{-21}\text{–}1.51 \times 10^{-20}$ s MEO), while transverse
derivative-disformal coupling $B_{\rm eff} \neq 0$ adds an orthogonal
solar-diurnal circulation channel (Paper 0, Paper 9). The GNSS covariance
channel measures the A-sector (conformal) response, distinct from the
closed-loop triangle holonomy tests.

**Processed Data as a Covariance Observable:**

**Raw Carrier Phase (Local):** Dominated by classical
GR (~10⁻¹⁰) and atmospheric delays. Local pointlike physics retains
the GR/Lorentz limit and locally measured c remains invariant.
Nevertheless, raw multi-station and open-path observables may retain
conformal clock-sector covariance. Raw analysis therefore provides
a direct test of the covariance before analysis-centre transfer.

**Processed Residuals (Global):** By removing local
effects (where TEP=GR) and enforcing network closure, processing
acts as a band-pass channel for the global covariance structure
(where the conformal clock-rate field produces distance-structured
correlations).

In this view, the processed network solution is not merely a data
source, but the interferometer itself, with the residuals representing
the clock-sector covariance $C_A$ projected through
the GNSS measurement channel. This is consistent with the TEP
prediction of distance-dependent correlations (Paper 0, §10.E) using precisely the
phase-coherent network analysis specified by the theory. The disformal
holonomy prediction (Paper 0, §10.A–B) requires dedicated closed-loop experiments
and is not tested by this open-path covariance channel.

#### 4.3.2 Ruling Out Conventional Effects

**Atmospheric/Ionospheric:**

Would produce distance-dependent effects: not observed (anisotropy is
scale-invariant)

Would correlate with solar activity: not observed (weak correlation r =
0.12-0.13, p > 0.29, below contamination threshold)

Would show diurnal patterns: not observed (effects persist across all
local times)

**Instrumental/Systematic:**

Would affect individual stations: not observed (signal requires pair
correlations)

Would be constant over time: not observed (clear annual and
longer-period modulations)

Would correlate with equipment changes: not observed (consistent across
receiver upgrades)

**Tidal/Loading:**

Would follow lunar/solar periods exactly: not observed (phase lags
observed)

Would scale with mass directly: not observed (no correlation with GM/r²
predictions)

Would affect position more than timing: not observed (timing
correlations dominant)

#### 4.3.3 Selectivity of Detections: Theory-Consistent Pattern

The dataset shows a selective detection pattern that is highly informative
about the underlying mechanism. The system does not respond to every
periodic signal, but specifically to those with
*heliocentric gravitational significance*:

**Detected (Heliocentric/Gravitational):**

**Orbital Velocity:** Strongest signal (r=-0.888),
tracking Earth's motion around the Sun.

**Planetary Alignments:** the fixed-centre opposition contrast is consistent with the matched nulls.

**Nutation:** Coupling to Earth's inertial
orientation shifts (18.6-year, semiannual).

**Not Detected (Surface/Local):**

**Solar Rotation (27-day):** No signal. Rules out
solar wind or magnetic coupling, which rotate with the Sun.

**Lunar Standstill:** No signal. Rules out simple
tidal declination geometry.

**The Lunar Nuance: Cycle vs. Event**

The distinction between the detected 18.6-year Nutation Cycle (R²=0.652) and
the null 2025 Standstill Event is scientifically instructive.

**Detected (Nutation):** The system responds to the
*continuous dynamic* of Earth's axis wobbling over 18.6
years.

**Null (Standstill):** The system does
*not* show a sharp pulse merely because the Moon reaches a
coordinate extreme (maximum declination).

This suggests the coupling is driven by inertial dynamics (the wobble
itself) rather than static geometry (where the moon is in the sky). This
dynamic selectivity strengthens the physical case against simple atmospheric
artifacts.

**Interpretation**: This selectivity is
*theory-consistent*. The system ignores surface phenomena (solar
rotation) and pure coordinate geometry (lunar standstill) but couples
strongly to orbital dynamics and inertial orientation. Within TEP, coupling
arises from the spacetime/gravitational configuration that co-varies with
orbital dynamics, not from surface features. This specificity argues
strongly against generic "noise" or "systematic error" explanations, which
would be unlikely to discriminate between solar rotation and orbital motion.

##### Summary: Inertial Interferometer, Not Gravimeter

The pattern of detections and non-detections characterizes what this
network is and is not:

**Amplitude-blind at event level, weakly coupled at baseline level:**
No GM/r² ordering across planetary events (Mercury ≈ Jupiter
response rates), while a weak continuous M/r² correlation persists
in the daily series (r = −0.099, p = 0.032)

**Unresponsive to solar surface phenomena:** 27-day
rotation null

**Indifferent to static geometry:** Lunar standstill
null

**Exquisitely sensitive to kinematic dynamics:**
Orbital velocity (r=-0.888), nutation (R²=0.926), orbital-phase
direction (r=0.746)

This selectivity profile defines the network as an inertial
interferometer—measuring velocity-dependent correlation geometry—not a
gravimeter measuring force. The directional result (~16,000× variance
ratio over the Solar-Apex template) identifies a preferred covariance direction
in the ecliptic plane: the aphelion-velocity tangent (~6° separation,
fixed r = +0.738) — the descriptive annual phase of the heliocentric
orbit-coupled modulation (Step 2.10's GLOBAL-only CMB net-speed
ΔAIC = −8.40 does not replicate in Southern controls and remains
exploratory). The scan does not fix the background-speed magnitude
and therefore measures the annual-phase direction rather than a
physical speed scale.

#### 4.3.3.1 Falsification Scorecard: Theory vs. Alternative Hypotheses

The strength of this work lies not merely in finding patterns consistent
with TEP, but in actively testing alternative explanations where different
hypotheses predict different outcomes. Table 4.3.3.1 summarizes seven
independent tests where TEP expectations and competing explanations make
distinct, testable predictions. While this does not rule out all possible
alternatives (e.g., subtle processing effects specific to CODE's 25-year
pipeline evolution), it demonstrates that several plausible artifact
mechanisms are inconsistent with the data:

| Falsification Test | TEP Prediction | Alternative Hypothesis | Result | Assessment |
| --- | --- | --- | --- | --- |
| **Orbital velocity correlation** | Strong (r > 0.85) | Weak/absent (random) | GLOBAL r = −0.888 (non-overlapping 30d p = 1.19×10⁻⁵–7.51×10⁻⁴; boxcar Neff = 11.33 p = 2.00×10⁻⁴, MC p₂s = 1.5×10⁻⁵; residual AR(1) MC p₂s = 6.5×10⁻⁵; conditional FFT dir. p = 0.080, IAAFT p = 0.051); Southern <1° anti-phase lock & exact shift p = 0.0294 | TEP-compatible; random fluctuation disfavoured |
| **Mass scaling (GM/r²)** | Absent (absorbed by datum-projection) | Present (classical gravity) | No correlation (r=-0.042, p=0.76) | TEP-compatible; classical scaling disfavoured |
| **Solar rotation coupling** | Absent (surface phenomenon) | Present (solar wind/magnetic) | Null result (p > 0.05) | TEP-compatible; solar wind hypothesis disfavoured |
| **Hemisphere asymmetry** | None (heliocentric kinematic) | Strong anti-phase (seasonal) | SH & Global perihelion trough; in-phase NH/SH in Papers 3 & 14 | TEP-compatible; seasonal hypothesis disfavoured |
| **Space weather dependence** | Weak (background effect) | Strong (ionospheric artifact) | No F10.7/Kp correlation (Paper 1) | TEP-compatible; ionospheric hypothesis disfavoured |
| **Processing-centre consistency** | High (physical signal) | Low (software-specific artifact) | R² = 0.92-0.97 (software-diverse products within the shared IGS ecosystem) | TEP-compatible; simple artifact hypothesis disfavoured |
| **Anisotropy long-baseline consistency** | Stable over decades | Degrading (transient artifact) | Stable 25 years (EW:NS = 2.16) | TEP-compatible; transient hypothesis disfavoured |

**Table 4.3.3.1:** Seven independent falsification tests
comparing TEP expectations against alternative hypotheses (processing
artifact, environmental confounding, random fluctuation). In all cases,
observations are consistent with TEP expectations while specific alternative
hypotheses are disfavoured. Each test represents a distinct opportunity for
the TEP framework to fail; the consistent pattern across orthogonal tests
strengthens the case that observed signatures reflect systematic physical
coupling rather than the tested artifact mechanisms or noise. Note: This
does not rule out all possible alternative explanations (e.g., subtle
CODE-specific effects or unknown systematics), but demonstrates that several
plausible, testable alternatives are inconsistent with the data.

#### 4.3.4 Null-Model Systematics: Explicit tests that fail

To address the possibility that the observed signatures arise from artefacts
of network geometry or simple temporal structure, explicit null
models were evaluated and their qualitative predictions compared against the data. Each
model fails to reproduce the core triad of observations: (i) persistent E–W
> N–S anisotropy (EW:NS = 2.16), (ii) strong orbital-velocity coupling (r =
-0.888 with perihelion/aphelion phasing), and (iii) identical calendar
phasing in both hemispheres (Paper 1, §3.4).

**Table 4.3.4: Null Model Predictions vs. Observations**

| Null Model | Predicted Pattern | Observed Reality | Match? |
| --- | --- | --- | --- |
| **Station density bias** | Static or slowly varying λ | Annual λ modulation (19% amplitude) tracking orbital
velocity (r=-0.888) | No |
| **Hemisphere-specific effects** | Opposite Jan/Jul phasing (NH vs SH) | Global & SH perihelion trough; unconstrained CODE NH summer-TEC-attenuated; in-phase NH/SH troughs in Papers 3 & 14 | No |
| **Local seasonal (temperature)** | NH/SH anti-phased by 6 months | Same calendar phase (Paper 1 §3.4) | No |
| **Ionospheric (F10.7/Kp)** | Correlation with solar indices | No F10.7 correlation (Paper 1) | No |
| **Processing batch effects** | Step changes at algorithm updates | Smooth continuous evolution | No |
| **Random temporal structure** | ~5% false positives under an independent-points null (α=0.05) — invalid on the autocorrelated seasonal series; season-preserving null ~53–66% (Paper 3, Step 2.6b) | free-centre fit counts are estimator diagnostics, not catalogue detection rates;
47 eligible oppositions null under estimator- and season-matched
±15-day controls (1.07× vs uniform dates p = 0.43; same-DOY twins p = 0.69) | Null / selectivity control (datum-absorbed) |
| **Isotropic noise** | Equal λ all directions | 3.3× range (West/North) | No |

**Conclusion:** All tested conventional models fail to
reproduce the joint constraints of: (1) orbital velocity phase locking, (2)
hemisphere identity, and (3) persistent E-W/N-S directional anisotropy across networks and processing modes. While this does not definitively exclude unknown
systematic effects, it substantially narrows the space of plausible
alternative explanations.

**Station-layout geometry (pair-density anisotropy):**

*Assumption:* Uneven station distribution by azimuth
induces apparent anisotropy (e.g., more stations in US/Europe
create EW bias).

*Outcome:* Can bias absolute λ estimates, but does not
impose a coherent annual phase tied to perihelion/aphelion. A
static geometry bias cannot "breathe" with a 19% annual
modulation.

*Mismatch:* Fails to generate r = -0.888 with orbital
velocity or same-phase hemispheres; density effects are static
or slowly varying, not heliocentric.

**Empirical Rebuttal (Step 2.3):** Post-hoc
normalization of correlation lengths by station pair density
reveals that the EW > NS anisotropy persists and strengthens
(Normalized Ratio ≈ 2.40) after accounting for sampling bias.
This confirms the directional structure is not an artifact of
receiver distribution.

**Global common-mode/whitening bias:**

*Assumption:* A network-wide filter or common-mode
removal introduces artificial correlations.

*Outcome:* Produces isotropic or filter-axis-aligned
effects without the observed orbital-phase locking.

*Mismatch:* Cannot produce the specific
perihelion/aphelion phasing with identical calendar timing
across hemispheres recovered in direct phase-alignment estimators
(Papers 1, 3, 14); any local-seasonal proxy would flip phase
between hemispheres, which is not observed.

Seasonal effects (ionospheric TEC, temperature, network
participation):

*Assumption:* Annual variations in ionospheric Total
Electron Content (TEC), atmospheric conditions, or network
participation drive the observed modulation.

*Limitation:* Global ionospheric TEC does peak in January
(both hemispheres) due to Sun-Earth distance, making hemisphere
stratification insufficient to rule out this confound.

*Primary Discriminants:*

**Directional Specificity:** Ionospheric
effects do not imprint a celestial direction locked to
the orbital-velocity phase (best fit ~6° from the
aphelion tangent). The ~16,000× variance ratio
over the Solar Apex template provides geometric
discrimination.

**Ionospheric Null Controls:** Weak
correlation with F10.7 solar flux and Kp geomagnetic
indices (r = 0.12-0.13, p > 0.29, Paper 1 validation),
well below ionospheric contamination thresholds.

**Multi-Centre Consistency:** Three
software-diverse processing centres on the shared
tracking network, using different
ionospheric models, show consistent correlation patterns
(R² = 0.920-0.970).

Space Weather / Solar Cycle (Ionospheric Scintillation):

*Assumption:* High solar activity (F10.7 max) increases
ionospheric noise, creating spurious decorrelation patterns.

*Outcome:* Anisotropy should disappear or randomize
during solar maximum or geomagnetic storms.

*Mismatch:*
**Step 2.2 Geomagnetic Stratification:** Anisotropy
persists robustly in "Quiet" conditions (Kp $\lt$ 3) and is
present across all 2.5 solar cycles. The signal is not a
byproduct of storm-time ionospheric turbulence.

#### 4.3.5 Processing-Chain Bounds (qualitative)

The analysis qualitatively assesses whether plausible processing steps could jointly
account for the observed patterns. The following classes were considered:

**Reference frame updates and clock datum choices:** Affect
absolute levels and slow drifts but do not impose heliocentric annual
phasing with identical hemispheric timing.

**Common-mode removal and detrending/whitening:** Can
reduce variance isotropically or along processing axes; insufficient to
create persistent E–W > N–S correlation-length ratios tied to orbital
velocity.

**Editing/quality-control rules and batch processing:** May
introduce step changes or batch-specific patterns; these do not produce
the continuous, phase-coherent annual modulation synchronized with
perihelion/aphelion.

**Spectral Specificity Argument:** Processing artifacts are
typically broadband (noise) or aliased to sampling frequencies
(daily/weekly). It is highly improbable that a generic least-squares
processing chain would accidentally generate a coherent signal at
exactly the 18.6-year lunar nutation period (R² = 0.652) or the 433-day
Chandler wobble period, as these geophysical frequencies are not
inherent to the algorithmic structure.

**Methodological Bounds: Processing Constraints**

The CODE clock products are derived from least-squares estimation (LSE)
using Bernese GNSS Software with specific constraints that bound the
solution space (Dach et al., 2021; Villiger et al., 2019). These constraints
act as known filters:

**Zero-Mean Datum:** The reference timescale is defined
by a zero-mean condition over the satellite constellation (Schaer et
al., 2021). This removes the scalar common-mode (absolute time) but
explicitly *preserves* the differential vector structure of
the clock field.

**Integer Ambiguity Resolution:** CODE products employ
ambiguity fixing (integer clocks). This imposes a strict discrete
constraint on phase biases (0, 1, 2 cycles). A "drifting" processing
artifact would be inconsistent with these integer boundaries, making
"smeared" artifacts mathematically improbable.

**Helmert Orthogonality:** Reference frames are aligned
via 7-parameter Helmert transformations (rigid body
rotation/translation/scale). These transformations are linear and
global; they cannot mathematically produce the observed internal
deformation field (E-W > N-S anisotropy) or the specific 18.6-year
nutation coupling.

**Systematic Consistency:**

The robustness of the findings lies in the simultaneous presence of seven
convergent signatures within this preserved differential structure. Because
several signatures share annual or longer-period structure, their probabilities
are not combined into a single joint p-value:

E-W > N-S anisotropy (2.16:1) —
*orthogonal to Helmert frame alignment*

Orbital velocity correlation (r = -0.888) —
*orthogonal to LSE parameters*

Same-phase hemispheric response —
*rules out local station-dependent errors*

Planetary free-centre fit diagnostic (56/128 historical; 68/156 replay; fixed-centre opposition test consistent with matched nulls) —
*transient vs continuous background*

Semiannual coherence component (R² = 0.926 at 182.625 d) —
*geophysical frequency matching (nutation/orbital harmonic)*

18.6-year lunar nutation coupling (R² = 0.652 exact-phase; 0.592 pair-weighted) —
*long-period stability*

433-day Chandler wobble period —
*Chandler-consistent secondary response at the prescribed period*

The convergence of these signatures, each orthogonal to specific processing
constraints, supports a physical origin rather than algorithmic artifacts,
pending independent confirmation.

Software Diversity and Cross-Centre Reproducibility: Evidence Against Algorithmic Artifacts

Paper 1's multi-centre cross-validation (R² = 0.920-0.970 over 2.5 years)
demonstrates software- and estimator-diverse corroboration within the
shared IGS tracking ecosystem. The three product families employ
different estimation architectures:

**CODE:** Bernese GNSS Software (double-difference
processing)

**IGS combined:** analysis-centre combination product
(clock-combination of the contributing AC submissions, not a
standalone estimator)

**ESA:** Proprietary processing chain (distinct Kalman
filter implementation)

These products employ different state-vector formulations, stochastic
models, and convergence criteria, and agreement between them
substantially reduces the likelihood of a CODE/Bernese-specific
implementation artifact. However — consistent with the provenance matrix
of §2.1.1 — all analysis-centre products draw on substantially the same
tracking network, constellation geometry, and IGS datum conventions;
within-ecosystem agreement therefore cannot exclude shared-network
systematics. It is this residual shared error budget, not a hypothesis of
identical artifacts across independent estimators, that motivates the
raw-RINEX (Paper 3) and broadcast-SPP (Paper 33) estimation-chain-independent
tests.

**Contrast with known artifacts:** Well-documented GNSS
processing artifacts (multipath, antenna phase center errors, tropospheric
modeling) exhibit centre-specific signatures precisely because each software
handles them differently. The present findings show the opposite: centre-independent
patterns (R² > 0.92), globally coherent structure (mesh score 0.58), and
orbital phase-locking (r = -0.888).

*Conclusion:* While raw carrier-phase reanalysis remains essential
for amplitude quantification, the joint constraints from anisotropy
structure, orbital-velocity phasing, and hemisphere same-phase behavior are
not reproduced by these processing classes. A quantitative bounds table
(mechanism × signature) is planned for a follow-on technical note.

### 4.4 Implications and Open Questions

These findings raise several important questions for fundamental physics:

**Nature of the Coupling:** The orbital velocity
correlation (see §3.2 for numeric values) survives multiple controls,
is replicated across three analysis centres in Paper 1, in raw-RINEX
positioning in Paper 3, and in the MGEX phase-alignment contrast in
Paper 14, and is difficult to explain via conventional systematics,
indicating that Earth's heliocentric motion couples to GNSS timing
correlations in ways not accounted for in standard models.

**Planetary event test:** The fixed-centre opposition contrast is consistent with matched dates. Free-centre catalogue fits are descriptive and show no significant GM/r² scaling.

#### 4.4.2 Physical Plausibility Cross-Check

Clarifying Effect Size: Correlation Topology vs Frequency Shift

The ≈19% annual modulation and 0.3–4% planetary event responses describe
changes in *correlation structure* (the ratio λEW/λNS
and coherence between station pairs), not clock frequency shifts. Individual
clock frequencies remain at standard GR levels (Δf/f ~ 10⁻¹⁶–10⁻¹⁰). The
distinction is fundamental: frequency is a scalar quantity measured at
individual clocks, while coherence is a relational property measured between
clock pairs. Network geometry can amplify differential phase signals that
would be imperceptible in single-clock frequency measurements. The analogy
is interferometry: optical interferometers detect path differences of λ/1000
despite photon wavelength fluctuations orders of magnitude larger.

**Gravitational Scaling & Instrumental Noise:**

Critiques question why the absence of GM/r² scaling is interpreted as
consistent with TEP rather than a null result. This interpretation is
grounded in the specifics of GNSS relativity modeling:

**A Priori Removal:** Standard GNSS processing
explicitly models and removes classical relativistic effects,
including the periodic Sagnac effect and eccentricity-induced
redshift modulations (Ashby, 2003).

**Parameter Absorption:** As demonstrated by the
Galileo gravitational redshift experiment (Delva et al., 2018), any
unmodeled mean gravitational frequency shift is absorbed into the
estimated clock bias parameters and removed from the residuals.

**Signal-to-Noise:** The observed 1.1% modulation in
coherence structure represents a macroscopic change in network
correlation, not a microscopic frequency shift. This structural
modulation is orders of magnitude above the instrumental noise floor
(Allan deviation σy(τ) ≈ 10⁻¹⁵
for IGS H-masers), ruling out simple thermal noise or oscillator
instability as the cause.

**Conclusion:** The absence of simple M/r² or M/r³ scaling
is consistent with a priori relativistic modelling and datum absorption
of network-common clock components. The macroscopic network covariance that survives—and
which couples to Earth's orbital velocity—is therefore non-linear
or structural (vector/tensor), consistent with the TEP prediction of
geometric correlation coupling rather than energetic potential coupling.

**Question:** Are the observed effect magnitudes physically
reasonable for gravitational coupling at Earth's surface?

**Order-of-Magnitude Comparison:**

| Quantity | Standard GR Effect | Observed GNSS Effect | Ratio |
| --- | --- | --- | --- |
| **Gravitational time dilation** | Δf/f ~ gh/c² ≈ 1.1×10⁻¹⁸ (1 cm altitude) | N/A (different observable) | - |
| **Velocity time dilation** | Δf/f ~ v²/c² ~ 10⁻¹⁰ (GPS satellites) | N/A (different observable) | - |
| **Tidal potential** | $GM_{\rm moon}/r^3 \sim 10^{-7}\text{ m/s}^2$ | N/A (different observable) | - |
| **Correlation length** | No standard prediction | λT ~ 4,000 km (Earth radius scale) | Earth-scale |
| **Anisotropy modulation** | No standard prediction | 19% variation in *geometric ratio* | Geometric parameter (not energetic) |
| **Planetary event amplitude** | Clock rate: Δf/f ~ 10⁻¹⁶ | Coherence: 17–86% (mean 54%) | Dimensionally distinct |

**Key Insights:**

**Correlation length is Earth-scale:** $\lambda \sim 4{,}000\text{ km} \approx 0.6 \times R_{\rm Earth}$ is consistent with a phenomenon operating at planetary scales,
not local atmospheric ($\lambda \sim \text{km}$) or interplanetary ($\lambda \gg 10{,}000\text{ km}$)
regimes.

**Anisotropy modulation exceeds naive predictions:** The
19% anisotropy ratio is a macroscopic covariance-shape parameter, not
directly comparable to the microscopic v²/c² ~ 10⁻⁸ energetic amplitude.
The transfer function between these observables remains to be derived.

**Planetary event amplitudes are dimensionally distinct:**
GPS coherence modulations (dimensionless correlation structure) cannot
be directly compared to GR clock rate predictions (Δf/f). The absence of
GM/r² scaling indicates either novel physics or datum-projection
transfer, testable via raw data analysis.

**Network coordination is global but partial:** Mesh score
= 0.582 indicates 58% coherent, 42% incoherent behavior—consistent with
a global influence partially masked by local noise, not 100%
deterministic control.

**Plausibility Assessment:** All observed magnitudes fall
within physically reasonable ranges for Earth-scale gravitational coupling
phenomena. The amplitude discrepancies (point 2) and scaling anomalies
(point 3) require resolution through raw data analysis but do not invalidate
the statistical detections or multi-signature convergence.

The nominal free-centre candidates span 0.3% to 4.0% in coherence units. Matched control dates give comparable fixed-centre opposition contrasts, and the fitted amplitudes show no significant GM/r² scaling (§3.3).

Discriminating Against Seasonal and Solar Confounds:

Critiques suggest the orbital velocity correlation (r = -0.888) might arise
from global seasonal effects (e.g., ionospheric TEC) or solar activity
cycles. The data provides four specific discriminators that rule these out:

**Phase Mismatch (Equinox vs. Perihelion):** Global
mean Total Electron Content (TEC) and neutral atmosphere density
exhibit a well-known *semiannual* anomaly peaking at the
Equinoxes (March/September) due to the Russell-McPherron effect. In
contrast, the observed orbital correlation strictly tracks the
*annual* Perihelion-Aphelion cycle (orbital speed peaking, and EW/NS anisotropy troughing, near January 4). This
phase mismatch (Jan vs March) falsifies the hypothesis that global
ionospheric seasonal averages drive the signal.

**Period and Phase Discriminants in the Semiannual Channel:** The Russell–McPherron semiannual ionospheric anomaly produces peak disturbance near the equinoxes (March 20/21 and September 22/23), with minima at the solstices. Using exact pair-weighted circular mean bin phases (φ₀ = −26.6° relative to 2000-01-01) on the complete unfiltered 165,189,605-pair record, the fitted 182.625-day semiannual sinusoid (R² = 0.926, F-test p = 8.1×10⁻⁶, 100,000-shuffle bin-mean permutation p = 0.00013) places maxima near January 14 and July 16 and troughs near April 15 and October 15 (remaining negative at the equinoxes: cos = −0.61 on March 20 and −0.67 on September 22). Phase alone therefore cannot exclude an equinoctial ionospheric mechanism; the operative discriminants are instead the same-data period discrimination favouring 182.625 d over the 175.7 d GPS draconitic/2 harmonic (R² = 0.926 vs 0.359; 8.74× daily forced-sinusoid variance ratio; 8.75× weighted Lomb–Scargle power ratio, Step 2.7), persistence across five 5-year eras and outlier/weighting sensitivity controls, and the local-night persistence bound and F10.7/Kp null controls (§3.4.1, Paper 1), which limit any ionospheric share of the coherence signal to a small fraction.

**Solar Cycle Stability:** The dataset spans 2.5 solar
cycles (2000-2025). High solar activity (F10.7 maxima) increases
ionospheric scintillation and noise, which would theoretically
*degrade* coherence. Yet, the structural anisotropy and
orbital correlation persist robustly across solar maximums and
minimums, indicating the signal is not a byproduct of space weather
noise.

**Pre-Specified Windows:** The ±120-day interval is the
primary descriptive window; additional widths are sensitivity checks.
The earlier Step 2.9 binomial calculation used only the 128 historical
fits with archived event dates and treated a non-overlapping subset as
independent. That assumption does not account for the shared seasonal
series, and 28 failed records lacked event dates. Its tail probability is
therefore not used as evidence. Event specificity is instead evaluated by
the estimator- and season-matched controls in §3.3.1 and Paper 3, Step 2.6b.

##### Absence of Gravitational Scaling

The lack of correlation between observed GPS coherence modulations and GM/r²
scaling suggests two possibilities:

**Novel Phenomenon:** The coherence modulation may not be a
direct gravitational effect described by classical GR tidal potentials,
but rather a distinct phenomenon with different scaling properties

**Unknown Transfer Function:** There may be an intermediate
coupling mechanism that modulates the gravitational signal in a
non-linear or frequency-dependent manner, obscuring the underlying GM/r²
relationship

##### Processing Centre Correction Considerations

GNSS analysis centres (CODE, IGS, ESA) apply systematic error corrections
during clock estimation with the explicit goal of producing a
self-consistent, globally synchronized clock ensemble. In practice, this
means that structured amplitude deviations in individual clocks are prime
candidates for removal or attenuation, whereas subtle correlation structure
in inter-station phase relationships is less directly targeted by standard
correction pipelines. If these centers detect and partially correct for
planetary gravitational effects without recognizing their physical origin,
several observations become explicable:

**Observed amplitudes:** May represent residuals from
incomplete corrections rather than full physical signal

**Multi-centre correlation (R²=0.920-0.970):** Similar
correction strategies across centers produce consistent residual
patterns

**Temporal variations:** Changes in processing algorithms
over 25-year period may affect amplitude estimates

This framework naturally reconciles two key findings of this study: (i) the
absence of GM/r² scaling in planetary event amplitudes, and (ii) the robust
detection of distance-structured correlations and orbital modulation in
phase-coherence metrics. If amplitude-like components of the underlying
signal are preferentially removed by analysis-centre corrections, while
residual coherence structure survives in the cross-spectral domain, then one
expects weak or distorted amplitude scaling but persistent, reproducible
patterns in the correlation field. The methodology adopted here—focusing
primary inferences on phase-coherence and distance structure, and treating
absolute modulation depths as provisional and processing-sensitive—follows
directly from this consideration.

##### Discriminating Tests Required

Distinguishing between processing artifacts and physical effects requires:

**Raw carrier phase analysis:** Bypass all processing
centre corrections to measure signal amplitudes in minimally processed raw data

**Processing documentation review:** Examine systematic
error correction algorithms for planetary gravitational corrections

**Correction time series analysis:** Correlate applied
corrections with planetary positions to identify deliberate
compensations

**Multi-constellation testing:** Compare GNSS, GLONASS,
Galileo, BeiDou to verify cross-centre reproducibility

##### Current Assessment

**Robust findings (independent of processing):**

The legacy catalogue has 56 nominal ≥2σ fits among 128 completed fits;
the interior-initialization replay has 68 among all 156 windows. Neither
count is an event-specific detection statistic because the pulse centre and
width are selected on an autocorrelated seasonal series. Estimator- and
season-matched controls on 47 eligible outer-planet oppositions (§3.3.1)
show no zero-lag pulse excess (p = 0.43 uniform, p = 0.69 twins; matched
Gaussian diagnostic p = 0.41).

Planet-stratified nominal replay fit counts are descriptive (§3.3.1);
they do not establish event-specific responses.

- Absence of GM/r² scaling (see §3.3)

- Multi-centre consistency in detection patterns

**Uncertain findings:** The following items are sensitive to
processing choices and will be quantitatively resolved only with raw data
validation.

- Absolute amplitude estimates

- Modulation depth magnitudes

- Physical mechanism interpretation

**Conclusion:** Estimator- and season-matched controls confirm
that processed GNSS clock products show no discrete zero-lag
planetary-alignment pulses ($p = 0.43\text{–}0.69$, Step 2.6) and no
$GM/r^2$ event scaling, consistent with datum-projection removal of
common-mode static potentials, whereas distance-structured correlation decay,
orbital-speed anisotropy modulation, and multi-centre cross-spectral
coherence persist robustly. Raw carrier-phase and oscillator-tier analyses
remain essential to separate open-path physical covariance from
analysis-centre transfer functions.

**Spatial Structure:** The anisotropic correlation field
(E-W:N-S = 2.16) persists across 25 years and aligns approximately with
Earth's orbital plane. Whether this reflects propagation effects,
processing biases, or a genuine geometric coupling remains to be
further resolved by raw carrier-phase analysis, separately processed
per-constellation tests, synthetic end-to-end injection through the
actual processing chain, and independent external replication —
raw-RINEX/SPP consistency and combined multi-GNSS product tests are
reported in Papers 3 and 14.

**Global Coordination:** Network covariance score (index =
0.582) demonstrates coordinated behavior across the 474-station network.
This could indicate a global field-like influence, though alternative
explanations (correlated processing, shared reference frames,
propagation modes) require systematic investigation.

**Multi-Scale Temporal Structure:** The presence of
covariance structure across timescales from sub-diurnal and seasonal bands
to multi-year cycles (182.625-day and 18.6-year nutation) suggests the phenomenon operates across multiple
temporal regimes. The physical mechanism enabling this multi-scale behaviour
requires derivation.

**Geophysical Integration:** The strong nutation coupling
(R² = 0.926 semiannual at 182.625 d, R² = 0.652 for 18.6-year) indicates the timing
correlation field is sensitive to Earth's rotational state. This dual
sensitivity to both external (planetary) and internal (geophysical)
dynamics requires explanation.

**Theoretical Framework:** While observations are broadly
consistent with TEP predictions (velocity-dependent correlation
modulation, geometric anisotropy), no quantitative theoretical model yet
predicts the specific effect sizes, modulation depth distribution, or
anisotropy ratios. Development of a predictive theory is critical for
advancing beyond empirical description.

### 4.5 Theoretical Implications

**Implications for Fundamental Physics:**

1. Evidence for Velocity-Dependent Spacetime Geometry:

• Orbital velocity correlation (r = -0.888) suggests spacetime geometry
affects clock coherence

• E-W vs N-S anisotropy indicates directional sensitivity to motion

• Consistent with theories predicting velocity-dependent time-flow
gradients

**2. Non-Local Correlations:**

• Correlation length ~4,000 km exceeds conventional atmospheric effects

• Suggests field-like influence operating at planetary scales

• Not explainable by local environmental factors alone

**3. Non-Classical Event Catalogue:**

• Planetary event windows show repeatable coherence modulation without GM/r² scaling

• Matched controls provide no evidence for a zero-lag outer-planet opposition pulse; the free-centre catalogue remains descriptive

• May indicate novel gravitational interaction mechanism

**4. Constraints on Theories:**

• Any viable theory must explain: orbital correlation + datum-absorbed event nulls +
nutation coupling

• Must reproduce observed anisotropy ratios (EW:NS = 2.16)

• Must account for absence of conventional gravitational scaling

**Relationship to TEP Framework:** The observed phenomenology
is qualitatively consistent with TEP predictions of velocity-dependent
correlation modulation and distance-structured anisotropy. The absence of
GM/r² scaling in planetary event amplitudes is consistent with the
datum-projection transfer hypothesis: GNSS least-squares processing removes
network-wide frequency offsets (where gravitational mass scaling would
manifest), while preserving phase-coherence structure (where the observed
correlations reside). This provides a candidate explanation for why amplitude
scaling is absent while correlation structure persists—a feature, not a flaw.
These results are consistent with TEP's core predictions and establish
quantitative targets (e.g., the 2.16:1 anisotropy ratio, the -0.888 orbital
correlation coefficient) for future independent validation.

### 4.5.1 Researcher Degrees of Freedom

The analysis pipeline is rich and has evolved across Papers 1 and 2. To
maintain transparency about potential bias:

**Pre-Specified Elements (Paper 1):**

• Core TEP predictions (velocity-dependent anisotropy, distance-structured
correlations)

• Exponential decay model for correlation lengths

• Bonferroni and FDR multiple testing corrections

**Exploratory Elements (Papers 1–2):**

• Specific nutation periods tested (18.6-year, semiannual, annual)

• Planetary event window sizes (±60, ±90, ±120, ±180, ±240 days)

• Network covariance scoring methodology

• Information resonance interpretation

**Mitigation:**

• Primary inferences use pre-declared ±120-day window for planetary
events

• Multi-window analyses explicitly labelled "robustness-only"

• Cross-centre validation (Paper 1) provides corroboration of core findings
across software-diverse processing chains on the shared tracking network

• Null results (solar rotation, lunar standstill) demonstrate selectivity,
not universal detection

### 4.6 Limitations and Caveats

**Note on Multiple Testing Structure:** This study involves
multiple analyses with different statistical frameworks: (1)
*Pre-specified core tests*, including orbital correlation;
(2) *Targeted exploratory geophysical tests*, including the
nutation periods; (3) *Parameter estimation* (grid search for
reference frame direction—not 65,341 independent hypothesis tests);
(4) *Planetary-event selectivity controls* combining the estimator- and
season-matched 47-event outer-planet control suite with GM/r² and GM/r³ scaling
nulls across the 156-event baseline catalogue. The overall family-wise error rate across all analyses is not
straightforward to calculate because different analyses test different
hypotheses using different methodologies. The primary pre-specified
statistical claim in the temporal domain is the unfiltered 9,218-day
semiannual period discrimination (182.625 d R² = 0.926, p = 8.1×10⁻⁶,
100,000-shuffle permutation p = 0.00013 vs 175.7 d draconitic/2 R² = 0.359,
ΔAIC = −44.1), paired with the spatial anisotropy, kernel-form selection,
and perihelion-locked orbital-velocity modulation (GLOBAL r = −0.888;
non-overlapping 30d subsets p = 1.19×10⁻⁵–7.51×10⁻⁴ [3.37–4.38σ], exact 30d
boxcar Neff = 11.33 p = 2.00×10⁻⁴ [3.72σ], boxcar MC
p₂s = 1.5×10⁻⁵ [4.33σ], residual Neff,resid = 6.79
AR(1) MC p₂s = 6.5×10⁻⁵ [3.99σ], conditional single-cycle FFT
directional p = 0.080 / IAAFT p = 0.051; Southern S / S_Quiet / S_Storm
<1° perihelion anti-phase lock pphase = 0.0018–0.0047 and exact
circular-shift directional p = 0.0294), while the estimator-matched
outer-planet control (p = 0.43 uniform, p = 0.69 twins) serves as a clean
selectivity null against narrow static-potential impulses. The 18.6-year
nutation fit (R² = 0.652 exact-phase, F-test p = 0.0086, permutation p = 0.0010) provides targeted
long-period geophysical evidence and is explicitly preliminary.
The in-ecliptic directional search (replicated to ~2° in raw RINEX,
Paper 3) and 8-sector anisotropy profile characterize the geometric
structure of the annual modulation.

**Single Analysis Centre (Temporal Depth Trade-off):** This
study uses only CODE data to access the 25-year archive required for
long-period analysis (18.6-year nutation, 21 Chandler cycles). While the
multi-centre study established cross-centre validation (R² =
0.920-0.970) over 2.5 years, replication of these long-baseline findings
with IGS and ESA products (when sufficient historical data becomes
available) remains necessary to definitively exclude processing-specific
artifacts in the long-baseline signatures.

Orbital Velocity Correlation - Seasonal Confound
Discrimination:
The folded orbital correlation (GLOBAL r = −0.888; non-overlapping 30d
subsets p = 1.19×10⁻⁵–7.51×10⁻⁴, boxcar Neff = 11.33 p =
2.00×10⁻⁴, boxcar MC p₂s = 1.5×10⁻⁵, residual AR(1) MC
p₂s = 6.5×10⁻⁵, conditional FFT directional p = 0.080 / IAAFT
p = 0.051; Southern S / S_Quiet / S_Storm <1° anti-phase lock and exact
circular-shift directional p = 0.0294) survives window size
variations, multiple detrending methods, and bootstrap robustness
checks. However, orbital velocity correlates with many annual phenomena
(solar distance, ionospheric TEC, network participation). Three
independent discriminants support genuine orbital coupling over seasonal
artifacts: (1) Directional Specificity: The modulation's
recovered direction lies ~6° from the aphelion-velocity tangent
with ~16,000× variance ratio over the Solar Apex directional template—ionospheric effects do
not imprint a celestial annual-phase direction; (2)
Ionospheric Null Controls: No correlation with F10.7
solar flux or Kp geomagnetic indices (Paper 1 validation); (3)
Multi-Centre Consistency: Three software- and estimator-diverse
products within the shared IGS tracking ecosystem, using different
ionospheric models, show identical patterns (R² =
0.920-0.970) — reducing the likelihood of a CODE-specific artifact,
though shared network/datum systematics remain live alternatives. Note: Hemisphere stratification alone is insufficient to
rule out global ionospheric TEC (which peaks in January for both
hemispheres); the orbital-phase direction provides the primary geometric
discriminant.

**Planetary event analysis:** The free-centre scan is a descriptive fit diagnostic (56/128 completed historical fits; 68/156 on replay), not an event-detection count. The fixed-centre tests on 47 eligible oppositions give p = 0.43 against uniform dates, p = 0.69 against seasonal twins, and p = 0.41 for the matched Gaussian diagnostic, showing that this estimator's outputs are not specific to planetary dates.

**Unknown Systematics:** Unknown systematic effects cannot
be definitively ruled out, though any such effect would need to:

- Correlate with Earth's orbital velocity (see §3.2)

- Respond to orbital phase with locked in-ecliptic orientation

- Couple to Earth's semiannual nutation/orbital component with R² = 0.926 (182.625 d; legacy left-edge R² = 0.904)

- Produce coordinated global network responses

Show no correlation with solar activity, ionospheric conditions,
or known geophysical variables

This combination of requirements makes conventional explanations
highly unlikely, but not definitively excluded.

**Theoretical Gap:** While TEP provides a qualitative
framework, no complete theoretical model yet quantitatively predicts:

- The absence of GM/r² gravitational scaling

- The pulse-to-baseline ratio distribution (17–86%, mean 54%)

- The E-W:N-S anisotropy ratio (2.16)

- The orbital velocity correlation coefficient magnitude

Developing such a quantitative theory is critical for advancing from
empirical detection to physical understanding.

**Temporal Coverage:** The 18.6-year nutation cycle has
only 1.4 complete cycles in the 25.3-year dataset, limiting statistical
power for this specific signature. Longer baselines (50+ years) would
provide definitive confirmation.

**Raw Data Access:** Analysis uses post-processed clock
products. Access to raw GNSS measurements would allow investigation of
whether the phenomenon originates in the satellite-ground propagation or
ground clock stability.

## 5. Conclusions: Empirical Evidence for Systematic Gravitational Coupling

#### Evidential Hierarchy and Longitudinal Scope

This 25.3-year longitudinal analysis tests the quantitative predictions of the Temporal Equivalence Principle (TEP) across decadal timescales and separates the empirical findings by inferential tier:

**Longitudinal Findings and Cross-Product Corroboration:** Within the 25.3-year CODE precise-clock record, the distance-structured correlation scale ($\lambda = 3{,}210 \pm 389$ km), 3D spatial anisotropy ($\text{EW/NS} = 2.16$), unfiltered 9,218-day semiannual physical-period coherence ($R^2 = 0.926$ at 182.625 d, $p = 8.1\times 10^{-6}$, vs $R^2 = 0.359$ at 175.7 d on identical unfiltered data, $\Delta\text{AIC} = -44.1$), perihelion-locked orbital-velocity coupling (GLOBAL $r = -0.888$; strictly non-overlapping 30-day decimated subsets $r = -0.930, -0.867, -0.857$, $p = 1.19\times 10^{-5}\text{–}7.51\times 10^{-4}$ [$3.37\text{–}4.38\sigma$]; exact 30-day boxcar window-overlap $N_{\rm eff} = 11.33$, parametric $p = 2.00\times 10^{-4}$ [$3.72\sigma$], boxcar MC $p_{2\rm s} = 1.5\times 10^{-5}$ [$4.33\sigma$]; Paper 14-consistent regression-residual $N_{\rm eff,resid} = 6.79$ at $\rho_1(\varepsilon) = 0.6672$, parametric $p_{2\rm s} = 0.0091$ [$2.61\sigma$], AR(1) MC $p_{2\rm s} = 6.5\times 10^{-5}$ [$3.99\sigma$]; conditional single-cycle phase-only FFT directional $p = 0.080$ / IAAFT $p = 0.051$ with raw-series $N_{\rm eff} = 1.96 \le 2$; Southern Hemisphere S, S_Quiet, and S_Storm locking to perihelion anti-phase within $0.32\text{–}0.85^\circ$ [$p_{\rm phase} = 0.0018\text{–}0.0047$] and hitting exact circular-shift directional $p = 1/34 = 0.0294$; in-sample free-phase sinusoid preferred on GLOBAL by $\Delta\text{AIC} = 11.2$), and the in-ecliptic orbital-phase direction ($\sim 6^\circ$ from Earth's aphelion-velocity tangent, corroborated to $\sim 2^\circ$ in raw RINEX, Paper 3) stand as primary longitudinal signatures.

**Cross-Pipeline Replication Structure:** Companion analyses confirm signal recovery across three software-diverse GPS analysis centres ($R^2 = 0.92\text{–}0.97$, Paper 1) and raw-RINEX single-point positioning without precise-product filtering (Paper 3). In the held-out 2025–2026 combined multi-constellation MGEX product (Paper 14), the isotropic correlation scale replicates directly ($\lambda = 1{,}925 \pm 123$ km, $R^2 = 0.731$). Short-longitude ($\Delta\text{lon} \lt 30^\circ$) EW phase alignment retains descriptive dominance ($+0.379$ vs $+0.045$, ratio $8.35\times$; climate-cell-matched EW$-$NS contrast $+0.085$), but the inference is estimator-specific: distance-matched anisotropy ($p = 0.132$), the shared-fit scale-ratio anisotropy ($p = 0.198$), and monthly isotropic-scale modulation ($p = 0.647$) remain non-decisive. Orbital coupling nevertheless replicates in the longitude-matched scale-ratio channel ($r = -0.623$, $p = 0.010$) and the model-free cell-matched PA difference ($r = -0.881$, $p = 6.6\times10^{-6}$; AR(1) surrogate $p = 5.0\times10^{-5}$). These significant orbital-coupling channels are not erased by the non-decisive isotropic and anisotropy estimators. The earlier unfiltered full-range fit was diluted by $60\text{–}120^\circ$ diurnal solar-zenith anti-phase (station-clustered $p = 0.49$); within-MGEX estimator selection remains a qualification, and MGEX supplies secondary cross-product corroboration rather than an independent replication of the 25.3-year CODE record.

**Scoped and Preliminary Channels:** Hann-windowed oscillator-tier stratification across 44.34M 2023–2025 CODE pairs (Step 2.12; Paper 40) confirms positive static distance-matched $\text{EW}>\text{NS}$ coherence on pure Tier 3/4 H-maser/Cs/UTC pairs ($\langle\Delta C_{\rm DM}\rangle = +0.0260$ in solar/lunar-free $[35, 500]\,\mu\text{Hz}$) while demonstrating that their full-band perihelion peak ($r = +0.853$) arises from 1–2 cpd harmonics and that subdiurnal $[35, 500]\,\mu\text{Hz}$ perihelion-trough modulation persists in-phase across both hemispheres on global (DM $r = -0.849$ Global, $-0.888$ SH, $-0.607$ NH) and Tier 1 quartz (DM $r = -0.734$ Global, $-0.811$ SH) networks, motivating longer multi-year pure-maser baselines to resolve distance-matched annual modulation on sparse atomic subnetworks ($2.0/8$ occupied SH radial bins). The 18.6-year nutation modulation ($R^2 = 0.652$ exact-phase, $0.592$ pair-weighted bins, F-test $p = 0.0086$, permutation $p = 0.0010$ over 1.36 cycles) is reported as preliminary and cycle-limited; raw carrier-phase processing and non-GNSS optical-fiber / two-way satellite time-transfer links provide the next cross-technology tests (see §5.1 for explicit falsification criteria).

### Summary of Empirical Achievements

This study establishes long-baseline recovery of systematic GNSS timing correlations over a 25.3-year aggregate and reveals new long-period signatures through extended baseline analysis. Building on the multi-centre study's comprehensive validation framework (388 statistical tests, extensive null testing, cross-centre validation R² = 0.920-0.970), the detected phenomenology is shown to be robust, consistent across the full baseline, and extends to previously inaccessible geophysical regimes.

| Observable | Key Finding | Status |
| --- | --- | --- |
| **Temporal Topology Correlation Length (λT)** | Azimuth-averaged λ = 3,210 ± 389 km (cross-sector dispersion: 4,201 ± 1,967 km, spread 2,314–7,664 km; Gaussian/squared-exponential preferred, R² = 0.965 vs exponential R² = 0.945; consistent with terrestrial saturation anchor *R**T*(*M*⊕) ≈ 4,146 km; cross-product family ~1.0–4.8×10³ km, Paper 14) | Consistent with terrestrial saturation anchor; power-law ruled out |
| **Spatial Anisotropy** | EW/NS = 2.16, strength = 1.981 ± 0.23 (SE); pair-count isotropic-null statistic p $\lt$ 10⁻¹⁵ (descriptive — pair observations are not independent; clustered resampling interval reported in §3.1.1) | Replicated across GPS centres (Paper 1); in MGEX (Paper 14), corroborated in the $\Delta\text{lon}\lt 30^\circ$ phase-alignment (PA) statistic ($8.35\times$) while the full-range exponential correlation-length fit is diluted ($p=0.49$) |
| **Orbital Velocity Coupling** | GLOBAL r = −0.888 (95% CI (Fisher z): [−0.94, −0.79]; non-overlapping 30d subsets p = 1.19×10⁻⁵–7.51×10⁻⁴ [3.37–4.38σ]; exact 30d boxcar Neff = 11.33, p = 2.00×10⁻⁴ [3.72σ], boxcar MC p₂s = 1.5×10⁻⁵ [4.33σ]; residual Neff,resid = 6.79, AR(1) MC p₂s = 6.5×10⁻⁵ [3.99σ]; conditional phase-only FFT dir. p = 0.080, IAAFT p = 0.051); Southern S / S_Quiet / S_Storm <1° anti-phase lock (pphase = 0.0018–0.0047) and exact circular-shift dir. p = 0.0294 | Confirmed across 25.3-yr seasonal profile (3.4–4.4σ window/residual nulls; Southern <1° perihelion lock); corroborated in MGEX ($r=-0.881$, AR(1) $p=5.0\times 10^{-5}$) and Step 2.12 subdiurnal $[35, 500]\,\mu\text{Hz}$ control (all-clock DM $r=-0.849$ Global, $-0.888$ SH, $-0.607$ NH; Tier 1 quartz DM $-0.734$ / $-0.811$ SH; Tier 3/4 atomic static $\langle\Delta C_{\rm DM}\rangle = +0.0260$ verified) |
| **Directional Search (Orbital Phase)** | Descriptive peak r = +0.7465 (RA=6°, Dec=+4°; fixed aphelion-tangent r = +0.7377, ~6° separation; full-sky LEE FFT surrogate p = 0.882); physical 369.82 km/s CMB template r = −0.257; Solar Apex null (r = +0.006); Step 2.10 GLOBAL CMB ΔAIC = −8.40 fails Southern hemisphere controls (ΔAIC = +8.25 favouring pure |vorb|) | Descriptive Annual-Phase Localization; Solar Apex Rejected; CMB Frame Unconfirmed |
| **Planetary Alignment Coupling** | 47 eligible oppositions null under estimator- and season-matched ±15d controls (1.07×, p = 0.43 uniform; same-DOY twins p = 0.69; matched Gaussian p = 0.41; GM/r² and GM/r³ null); secondary continuous baseline mean r = −0.099 (p = 0.032) / exploratory variability r = +0.116 (p = 0.012); 156-event free-centre scan descriptive | Matched opposition controls null; free-centre catalogue descriptive |
| **18.6-Year Nutation** | R² = 0.652 exact-phase (0.592 pair-weighted bins), F-test p = 0.0086, permutation p = 0.0010 (1.36 cycles observed; preliminary) | Preliminary / requires red-noise validation |
| **Semiannual Coherence Component** | R² = 0.926 at 182.625 d, p = 8.1×10⁻⁶ (perm. p = 0.00013, 50 cycles observed across all 165,189,605 pairs; vs R² = 0.359 at 175.7 d GPS draconitic/2, 8.74× daily variance ratio) | New Detection |
| **Collective Network Dynamics** | Network covariance score = 0.582; constructive interference dominant | Replicated |
| **25.3-Year Aggregate Phase Coherence** | Consistent signatures across the pooled 25.3-year day-of-year aggregate (era-block decomposition pending) | Consistent (aggregate) |

This work confirms the multi-centre study over 25.3 years and extends it to long-period regimes. The distance-structured correlation signatures are recovered consistently across the 25.3-year aggregate and are not transient artifacts. Building on the multi-centre study's rigorous validation framework (388 statistical tests, comprehensive null testing, cross-centre validation R² = 0.920-0.970), the extended baseline enables investigation of long-period geophysical phenomena inaccessible in shorter datasets, revealing a positive preliminary 18.6-year nutation-aligned component (R² = 0.652 exact-phase, 0.592 pair-weighted bins, observed over 1.36 cycles; F-test p = 0.0086, permutation p = 0.0010, cycle-limited) and documenting ~21.2 Chandler wobble cycles.

In the temporal domain, the strongest period-resolved discrimination is the unfiltered 9,218-day / 165.2M-pair semiannual coherence component at 182.625 days (R² = 0.926, F-test p = 8.1×10⁻⁶, 100,000-shuffle permutation p = 0.00013), which beats the 175.7-day GPS draconitic/2 harmonic by 8.74× in daily forced-sinusoid variance (ΔAIC = −44.1). Complementing this, the folded 34-bin orbital velocity correlation (GLOBAL r = −0.888, 95% CI (Fisher z): [−0.94, −0.79]; ≈19% annual geometric modulation of EW/NS) tracks Earth's heliocentric speed across window size variations, detrending methods, and bootstrap resampling. Separating the deterministic Keplerian predictor from window-overlap and estimation noise yields strictly non-overlapping 30-day decimated subset correlations r = −0.930, −0.867, −0.857 (two-sided p = 1.19×10⁻⁵ to 7.51×10⁻⁴, 3.37–4.38σ), exact 30-day boxcar window-overlap Neff = 11.33 (parametric p = 2.00×10⁻⁴, 3.72σ; 365-day boxcar MC p₂s = 1.5×10⁻⁵, 4.33σ), and Paper 14-consistent regression-residual Neff,resid = 6.79 at ρ₁(ε) = 0.6672 (parametric p₂s = 0.0091, 2.61σ; residual-matched AR(1) MC p₂s = 6.5×10⁻⁵, 3.99σ), while conditional single-cycle phase-only nulls (granting the 84.3% annual harmonic amplitude a priori, where raw-series Bartlett Neff = 1.96 ≤ 2) yield GLOBAL FFT directional p = 0.080 (two-sided p = 0.160) and IAAFT directional p = 0.051, and all three Southern Hemisphere strata (S: r = −0.792; S_Quiet: r = −0.775; S_Storm: r = −0.667) lock to perihelion anti-phase within 0.32–0.85° (pphase = 0.0018–0.0047) and hit the exact 1/34 = 0.0294 circular-shift directional resolution floor (IAAFT directional p = 0.026–0.030). Combined with Paper 1's cross-centre reproducibility, Paper 3's raw-RINEX confirmation, and Paper 14's multi-GNSS replication, this establishes robust orbital-kinematic modulation.

In the planetary channel, the estimator- and season-matched control suite (Step 2.6) evaluates all 47 eligible JPL outer-planet oppositions (2000–2024) with identical fixed-centre ±15-day model-free contrasts and finds no significant excess over 155 uniform random dates (1.07×, Mann-Whitney p = 0.43) or 1,141 exact same-DOY seasonal calendar twins (p = 0.69; 500-ensemble median p = 0.64), and no excess under an identical free-centre Gaussian SNR fit (1.20×, p = 0.41). Together with the absence of GM/r² (p = 0.76) and GM/r³ (p = 0.52) scaling, these results identify datum-projection selectivity: narrow zero-lag static-potential impulses do not appear in the processed coherence residuals, while the continuous daily potential correlations remain secondary. The 156-event free-centre catalogue is retained only as an estimator diagnostic: the archived run produced 56 nominal ≥2σ fits among 128 completed fits after 28 boundary-initialization failures, and an interior-initialization replay produces 68 nominal fits among 156 windows. Neither count establishes event locking; this interpretation is consistent with the matched opposition controls and Paper 3 (Step 2.6b).

The nutation coupling (R² = 0.926 physical semiannual coherence component at 182.625 d vs 0.359 at 175.7 d; preliminary R² = 0.652 for 18.6-year), network covariance score (index = 0.582), and persistent anisotropic structure (EW/NS = 2.16 over 25 years) — three distinct observables — provide convergent evidence for systematic, globally coordinated patterns in the GNSS timing correlation field.

#### Convergence Argument: Multi-Signature Synthesis

**Primary Temporal & Kinematic Signatures:**

- Physical semiannual coherence component (182.625 d, unfiltered 9,218-day / 165.2M-pair archive): R² = 0.926, F-test p = 8.1×10⁻⁶, permutation p = 0.00013 (vs 175.7 d GPS draconitic/2 R² = 0.359; 8.74× daily variance ratio, ΔAIC = −44.1)

- Orbital Velocity Coupling (folded 34-bin cycle): GLOBAL r = −0.888 (non-overlapping 30d subsets p = 1.19×10⁻⁵–7.51×10⁻⁴ [3.37–4.38σ]; exact 30d boxcar Neff = 11.33, p = 2.00×10⁻⁴ [3.72σ], boxcar MC p₂s = 1.5×10⁻⁵ [4.33σ]; residual Neff,resid = 6.79, AR(1) MC p₂s = 6.5×10⁻⁵ [3.99σ]; conditional single-cycle phase-only FFT two-sided p = 0.160 / directional p = 0.080, IAAFT directional p = 0.051)

- Southern Hemisphere perihelion replication: S (r = −0.792), S_Quiet (r = −0.775), and S_Storm (r = −0.667) lock within 0.32–0.85° of 180° perihelion anti-phase (pphase = 0.0018–0.0047) and each rank #1 of 34 circular shifts (exact directional p = 0.0294; IAAFT directional p = 0.026–0.030; boxcar MC p₂s = 6.95×10⁻⁴ to 0.011)

**Robust Multi-Signature Convergence:**

- Physical semiannual coherence component (182.625 d): R² = 0.926 (92.6% variance explained across 12 exact-phase bins vs R² = 0.359 at 175.7 d draconitic/2)

- 18.6-Year Nutation: Preliminary — R² = 0.652 exact-phase (0.592 pair-weighted bins), F-test p = 0.0086, permutation p = 0.0010 (1.36 cycles; cycle-limited)

- 3D Spatial Anisotropy: Strength = 1.981 (pair-count null p $\lt$ 10⁻¹⁵; clustered resampling carries the inference)

- Planetary Opposition Selectivity Control: 47 eligible outer-planet oppositions show no zero-lag ±15-day pulse excess under estimator- and season-matched controls (p = 0.43 uniform, p = 0.69 same-DOY twins; GM/r² null — consistent with GNSS datum absorption; see §3.3)

- Collective Network Dynamics: Network covariance score = 0.582 (replicates multi-centre range)

- Multi-centre consistency: R² = 0.920-0.970 between CODE/IGS/ESA

**Convergence Quantification:**

- Orbital correlation (folded 34-bin cycle): GLOBAL r = −0.888 (non-overlapping 30d subsets p = 1.19×10⁻⁵–7.51×10⁻⁴ [3.37–4.38σ]; exact 30d boxcar Neff = 11.33 p = 2.00×10⁻⁴ [3.72σ], boxcar MC p₂s = 1.5×10⁻⁵ [4.33σ]; residual AR(1) MC p₂s = 6.5×10⁻⁵ [3.99σ]; conditional FFT dir. p = 0.080, IAAFT dir. p = 0.051); Southern S / S_Quiet / S_Storm <1° anti-phase lock (pphase = 0.0018–0.0047) and exact circular-shift dir. p = 0.0294

- Orbital-phase direction (descriptive): scan r = +0.7465, fixed zero-free-parameter aphelion-tangent r = +0.7377 (~6° from aphelion tangent; full-sky LEE FFT surrogate p = 0.882); physical 369.82 km/s CMB-apex template r = −0.257; Solar Apex null (r = +0.006, p = 0.97); Step 2.10 GLOBAL CMB net-speed ΔAIC = −8.40 is exploratory and fails Southern hemisphere replication (ΔAIC = +8.25 favouring pure |vorb|)

- Physical semiannual coherence component (182.625 d): F-test p = 8.1×10⁻⁶ (bin-mean permutation p = 0.00013)

- 18.6-year nutation: F-test p = 0.0086 (bin-mean permutation p = 0.0010)

- Outer-planet opposition selectivity control: null under estimator- and season-matched ±15-day contrasts (1.07×, p = 0.43 uniform; p = 0.69 twins — §3.3)

- Paper 1 multi-centre validation: R² = 0.92-0.97 (software-diverse products from three processing centres over 2.5 years)

**Multi-Signature Convergence:** The signatures carry different inferential weights and are not all independent detections. Distance-structured covariance, spatial anisotropy, and orbital-speed coupling (3.4–4.4σ under window-overlap and residual-ACF nulls, with <1° Southern perihelion anti-phase locking and exact 1/34 circular-shift rank) are primary longitudinal results; the exact-period semiannual component is strongly resolved; nutation is preliminary and cycle-limited; the annual-phase direction is descriptive with a non-significant full-sky look-elsewhere test; and the matched outer-planet opposition control is null, leaving only the secondary continuous planetary-potential associations. Because the orbital and semiannual signals share annual structure, their probabilities cannot be multiplied without a joint covariance model; they are therefore not combined into a single joint p-value. Combined with 25.3-year aggregate consistency (this study), Paper 1's software- and estimator-diverse corroboration (Bernese, IGS combination product, ESA NAPEOS), Paper 3's raw-RINEX recovery, Paper 14's multi-constellation MGEX cross-product corroboration, and successful falsification tests (solar rotation null), this multi-signature structure supports systematic physical coupling over random chance or pipeline-specific artifacts, with non-GNSS optical-fiber and two-way satellite time-transfer links providing the next cross-technology tests.

**Study Scope:** This temporal extension builds on the multi-centre study's rigorous validation to demonstrate long-baseline recovery and access long-period signatures. (1) Single-centre analysis (CODE) provides the 25-year baseline necessary for 18.6-year nutation detection; the multi-centre study established cross-centre reproducibility over 2.5 years. (2) Orbital velocity coupling is established through hemisphere stratification (Paper 1 §3.4), which discriminates heliocentric effects from local seasonal confounders. (3) The estimator- and season-matched outer-planet control (Step 2.6; 47 eligible oppositions, p = 0.43–0.69) establishes a clean selectivity null against narrow zero-lag static-potential impulses, confirming that the surviving signals reside in directional orbital-kinematic covariance rather than static gravimetric pulses.

#### Multi-Constellation Replication (Paper 14)

Dedicated analysis of multi-GNSS products provides multi-constellation validation:

- **Canonical Multi-GNSS Decay:** In the dedicated multi-GNSS study (Paper 14) on the CODE MGEX product (COD0MGXFIN, 2025–2026, 466 provenance-verified days, 1.82 million pair-days), the bounded spatial decay is recovered with canonical isotropic correlation length λ = 1,925 ± 123 km (R² = 0.731 overall, rising to R² = 0.86–0.90 for baselines above 500 km).

- **Pilot Cross-Centre Analyses:** Earlier exploratory multi-centre pilot analyses (2020–2024) across GFZ (GBM), Wuhan (WUM), and JPL products yielded λ = 3,042 ± 297 km (R² = 0.95), with consistent spatial coherence across GPS, GLONASS, and BeiDou pairs.

- **Scale Dependence and Invariance:** As established in Paper 14, the fitted numerical value of λ depends on the observable definition and clock-combination filter (multi-GNSS joint clock combination vs single-constellation PPP), whereas the bounded thousands-of-kilometres exponential decay structure is preserved across all products, excluding scale-free power laws.

- **Orbital Metric Status:** Paper 14 resolves orbital coupling estimator-specifically. The longitude-matched monthly $\lambda_{\rm EW}/\lambda_{\rm NS}$ ratio gives $r = -0.623$, $p = 0.010$ against projected orbital velocity, and the model-free PA difference gives $r = -0.881$, $p = 6.6\times 10^{-6}$. Monthly isotropic $\lambda$ remains unmodulated ($p = 0.647$), while distance-matched anisotropy ($p = 0.132$) and scale-ratio anisotropy ($p = 0.198$) are non-decisive.

This replication across independent multi-GNSS processing chains and multi-constellation networks confirms that bounded thousands-of-kilometres spatial correlation is an intrinsic property of GNSS timing residuals rather than an artifact of single-constellation GPS processing.

The convergence of long-baseline recovery (25.3 years), multi-signature consistency (unfiltered semiannual period separation at ΔAIC = −44.1, perihelion-locked orbital anisotropy, 18.6-year nutation, collective network coherence), Paper 1's cross-centre validation (R² = 0.92–0.97 across software-diverse products from three processing centres), Paper 3's raw-RINEX confirmation, Paper 14's multi-constellation replication, and autocorrelation-preserving phase-null audits provides convergent empirical support for systematic gravitational coupling. The folded orbital velocity correlation (GLOBAL r = −0.888; Southern Hemisphere S, S_Quiet, and S_Storm at exact circular-shift directional p = 0.0294) persists across the 25.3-year aggregate, while full multi-orbit statistical significance on the anisotropy channel awaits year-resolved 25-orbit regression. The 18.6-year nutation coupling (R² = 0.652 exact-phase, observed over 1.36 cycles; F-test p = 0.0086, permutation p = 0.0010, cycle-limited) provides preliminary evidence for GNSS-based detection at this period. Raw carrier-phase analysis, separately processed per-constellation solutions, and non-GNSS optical-clock link comparisons represent direct extensions for testing unsuppressed coupling amplitudes across independent timing architectures.

**Characterization: Inertial Interferometer**. The selectivity of detections reveals what this network fundamentally measures: planetary-event amplitudes show no GM/r² ordering while a weak continuous M/r² correlation (r = −0.099, p = 0.032) persists in the daily baseline — an interferometric channel with residual amplitude coupling rather than a gravimeter; the network is unresponsive to solar surface phenomena (rotation null), and indifferent to static geometry (lunar standstill null)—but exquisitely sensitive to kinematic dynamics (orbital velocity, nutation, orbital-phase direction). This selectivity profile characterizes the network as an inertial interferometer measuring velocity-dependent correlation geometry, not a gravimeter measuring force. The directional search locates the descriptive annual-phase covariance direction in the ecliptic plane ~6° from Earth's orbital-velocity tangent at aphelion (fixed r = +0.738; Solar Apex null at r = +0.006), complementing the hemisphere-validated heliocentric orbital-speed coupling (r = −0.888; Southern hemisphere r = −0.79, outperforming the exploratory GLOBAL CMB net-speed composite by ΔAIC = +8.25 in Step 2.10).

These empirical findings have broader implications:

**For Physics:** 

- Documenting systematic correlations between GNSS timing and gravitational/kinematic states provides new constraints for theoretical models of spacetime geometry

- **Orbital-Phase Covariance Direction:** The localization of Earth's aphelion-velocity tangent as the descriptive annual-phase direction (fixed r = +0.738; rejecting the Solar Apex at r = +0.006; full-sky LEE FFT surrogate p = 0.882) shows that local temporal correlations carry a stable annual phase locked to heliocentric orbital geometry. On the magnitude channel (Step 2.10), while |vCMB + vorb(t)| improves GLOBAL in-sample AIC by ΔAIC = −8.40, it fails Southern hemisphere controls (ΔAIC = +8.25 favouring pure |vorb|) and direction/speed uniqueness checks, so it motivates epoch-resolved daily/weekly frame tests rather than establishing a CMB-frame identification.

- **Reference Frame Coupling:** Direction-locked covariance in distributed clock synchronization — replicated in raw-RINEX positioning (Paper 3) and across hemispheres — links network-scale temporal correlations directly to heliocentric orbital geometry, consistent with dynamical-time frameworks in which local clock transport couples to the ambient gravitational landscape

- **Terrestrial Evidence for Directional Covariance:** This reports directional evidence for orbit-phase-locked covariance across ground-based GNSS timing networks (comprising atomic frequency standards and quartz-disciplined receivers; Paper 40, B40-TEP-QTZ), further dissected by the 2023–2025 Hann-windowed oscillator-tier and subdiurnal $[35, 500]\,\mu\text{Hz}$ audit in §3.2.4 (Step 2.12: static $\text{EW} > \text{NS}$ anisotropy $\langle\Delta C_{\text{DM}}\rangle = +0.0260$ verified on pure H-maser/Cs/UTC pairs once 1–2 cpd harmonics are excised, alongside in-phase Northern and Southern subdiurnal perihelion-trough modulation across the global [DM $r = -0.849$ Global, $-0.888$ SH, $-0.607$ NH] and quartz [DM $r = -0.734$ Global, $-0.811$ SH] networks, while motivating longer multi-year pure-maser and optical-link baselines to resolve distance-matched annual modulation on sparse atomic subnetworks)

- **For Metrology:** Demonstrating that distributed GNSS timing networks exhibit coordinated variations sensitive to orbital and geophysical dynamics suggests new approaches to precision timing

- **For Technology:** Motivating development of correlation-based detection methods complementing traditional single-clock stability metrics

### 5.1 Future Work

**Critical Priority (Methodological Validation)**:

**Raw Carrier Phase Analysis (Testing Ξ Asymmetry):** Collaborate with IGS to access raw GNSS observations under independent minimal processing to test a *different* TEP prediction:

- **Objective:** Detect one-way link asymmetry $\Xi_{AB}$ (Paper 0, §10.D) rather than network correlation $C(r)$ (Paper 0, §10.E)

- **Challenge:** Separating TEP signal from ~10⁸× larger classical effects (GR, atmosphere)

- **Outcome:** If null, favours a conformal-dominant Earth-scale branch and places a stronger bound on the non-exact/disformal (B) sector; if positive, provides evidence for one-way non-reciprocal transport

**Processing Centre Documentation Review:** Examine systematic error correction algorithms:

- Review CODE, IGS, ESA processing documentation for planetary/orbital corrections

- Analyze correction time series for correlation with planetary positions

- Identify changes in processing algorithms over 25-year period

- **Would clarify:** Whether centers are unconsciously correcting for detected signals

**Highest Priority (Further Strengthening)**:

**Multi-Centre Long-Baseline Replication:** When IGS/ESA extend historical archives:

- Replicate 25-year analysis with IGS and ESA products

- Compare CODE, IGS, ESA results for long-period signatures (18.6-yr nutation, Chandler)

- **Would strengthen:** Confirms heliocentric velocity coupling independent of radial distance variations

**Planetary Event Physical Modeling:** Model events with gravitational predictors:

- **Gravitational scaling tests:** Neither M/r² nor M/r³ shows significant correlation with event amplitude (all p > 0.5), consistent with GNSS processing suppression of classical gravitational signatures

- Distance-normalize all events to standard range

- **Estimator- and season-matched null control:** Across all 47 eligible outer-planet oppositions, identical ±15-day contrasts show no excess over uniform random dates (1.07×, p = 0.43) or 1,141 same-DOY calendar twins (p = 0.69), confirming datum-projection suppression of narrow static-potential pulses

- Model phase-dependence (approach vs recession)

- **Would strengthen:** Mechanistic interpretation of observed non-classical scaling pattern (absence of GM/r² dependence)

**High Priority (Methodological Validation)**:

**Anisotropy Network Geometry Controls:**

- **Grid-Balanced Subsampling:** Repeat analysis on a spatially decimated network (e.g., one station per 500x500km grid cell) to remove density biases (US/Europe dominance).

- Stratify by latitude band to test equatorial vs polar differences

- Normalize by station pair density per azimuth

- Control for time-varying network configuration

- Test whether anisotropy varies with local solar time

**Network Coherence Mechanistic Tests:**

- Extend the forward-modelled co-visibility and satellite-clock error kernel tests (completed in Paper 1 §4.6 and Paper 14 Step 3.2) across the full 25.3-year historical archive

- Compare stations in same vs different processing batches

- Synthetic data with identical processing chain but randomized positions

**Raw Carrier-Phase Analysis:** Extend the raw-RINEX pseudorange/SPP recovery (Paper 3) to raw carrier-phase observables, enabling:

- Direct measurement of unsuppressed phase-coherence amplitude

- Separation of propagation effects from clock stability at carrier-phase precision

- Single-constellation carrier-phase comparisons without combined-clock datum coupling

**Medium Priority (Extensions & Replications)**:

- **Per-Constellation Carrier-Phase Testing:** Extend the combined multi-constellation MGEX confirmation (Paper 14) to separately processed single-constellation GLONASS, Galileo, BeiDou, and QZSS carrier-phase solutions

- **Optical Clock Networks:** Test with higher-precision systems (ACES, T-TEL, PTB–SYRTE–INRIM fibre links)

- **Historical Extension:** Analyze 1994-2000 IGS data for 1.7 complete 18.6-year cycles

- **Theoretical Development:** Quantitative models predicting specific effect sizes, scaling relations, anisotropy ratios

### 5.2 Final Remarks

The global GNSS infrastructure, designed for navigation, provides a tool for investigating systematic patterns in distributed timing networks. Building on the multi-centre study's comprehensive validation, this 25-year analysis shows that the detected signatures are recovered consistently across the 25.3-year aggregate and extend to long-period geophysical phenomena. The unfiltered 9,218-day physical semiannual coherence component at 182.625 days (R² = 0.926 vs 0.359 at 175.7 d GPS draconitic/2, ΔAIC = −44.1), the perihelion-locked orbital velocity modulation (GLOBAL r = −0.888; Southern Hemisphere S, S_Quiet, and S_Storm hitting the exact 1/34 = 0.0294 circular-shift directional floor), and the preliminary 18.6-year nutation-aligned component (R² = 0.652 exact-phase, pending red-noise validation) provide empirical evidence consistent with velocity-dependent spacetime-geometry modulation as predicted by the Temporal Equivalence Principle.

The convergence of multiple signatures—spatial anisotropy, orbital coupling, geophysical integration, and network coordination, distributed across two base observables per the dependence map of §4.1.6—creates a robust phenomenological framework that substantially constrains simple artifact explanations. Paper 1's software- and estimator-diverse cross-centre reproducibility (R²>0.92 over 2.5 years) and synthetic-injection / datum-projection controls (Steps 3.9, 5.1, 5.2), Paper 3's raw-RINEX pseudorange recovery, Paper 14's multi-constellation MGEX cross-product corroboration, and this study's 25.3-year aggregate consistency and solar-rotation null collectively establish the signal across independent processing architectures and observation epochs. Raw carrier-phase analysis and non-GNSS optical-clock link comparisons represent the direct next-stage tests for measuring unsuppressed coupling amplitudes outside standard space-geodetic clock products.

Perhaps the deepest insight is methodological: the Earth itself has been transformed into an interferometer. By distributing 474 GNSS ground timing stations (combining atomic frequency standards and quartz-disciplined receivers) across the planet's surface and observing their correlation structure over a quarter century, a planetary-scale detector has been constructed—sensitive not to the energetic *weight* of gravity, but to the geometric *shape* of spacetime. The network measures not gravitational force, but synchronization geometry. In doing so, it reveals that time, at its most fundamental, does not flow uniformly but *dances* with the motion of celestial bodies—a pirouetting rhythm woven through matter, motion, and the fabric of spacetime itself.

## 6. Analysis Package

Complete Reproducible Pipeline for 25-Year Long-Baseline Analysis

This work provides a complete, reproducible 5-step pipeline for testing TEP predictions using 25.3 years of GNSS data (2000-2025), extending the multi-centre study to investigate long-baseline consistency and long-period phenomena:

## Pipeline Overview

*Optimized for local high-performance computing with extended temporal coverage*

Complete source code & documentation
[https://github.com/matthewsmawfield/TEP-GNSS-II](https://github.com/matthewsmawfield/TEP-GNSS-II)

### Setup: Clone Repository ~1 minute

Command: `git clone https://github.com/matthewsmawfield/TEP-GNSS-II.git`

Enter `cd TEP-GNSS-II` and run `python -m pip install -r requirements.txt` in a Python 3.11 environment. Run the commands below from the repository root.

### Five-step CODE analysis

The driver runs Steps 1.1 through 2.2 in sequence. The default output namespace is `code_longspan_2000_2025`. For the separate draconitic check on the published daily series, run `python scripts/steps/step_2_8_draconitic_falsification.py`.

#### Execution Commands Primary Options

**Complete pipeline (default 2000-2025):**

`python scripts/steps/code_longspan_steps_1_1_to_2_2.py`

**Custom date range:**

`python scripts/steps/code_longspan_steps_1_1_to_2_2.py --date-start 2000-03-01 --date-end 2025-06-30`

**View all options:**

`python scripts/steps/code_longspan_steps_1_1_to_2_2.py --help`

#### Pipeline Steps (1.1 → 1.2 → 2.0 → 2.1 → 2.2):

- **Step 1.1:** Data acquisition and preprocessing from CODE GNSS archive

- **Step 1.2:** Quality control and coordinate processing

- **Step 2.0:** Correlation analysis and aggregate statistics

- **Step 2.1:** Geospatial processing and pair-level analysis

- **Step 2.2:** Comprehensive temporal and astronomical analysis

#### Analysis Outputs:

- **Temporal Coverage:** 25.3 years (1 March 2000 to 30 June 2025)

- **Station Network:** 474 unique GNSS receivers

- **Pair Analysis:** 165,189,605 station-pair observations

- **Long-Period Detection:** 18.6-year nutation, Chandler wobble (433-day)

- **Planetary Events:** 56/128 historical completed fits and 68/156 interior-initialization replay fits (descriptive only); matched fixed-centre opposition controls are null

- **Validation Framework:** Cross-centre consistency (Paper 1) + 25.3-year aggregate consistency + Monte Carlo surrogate testing

**Expected Runtime:** ~12-24 hours total (all 5 steps) on 16+ core system

**Storage Requirements:** ~15-20 GB for pair-level data files

#### System Requirements Local HPC

- **CPU:** 16+ cores recommended (parallel processing across 5 pipeline steps)

- **RAM:** 32GB+ minimum, 64GB+ recommended for large dataset processing

- **Storage:** 100GB+ available (15-20 GB for pair-level data, rest for outputs)

- **Network:** Internet access for GNSS data download from IGS servers

- **Python:** 3.11 with the dependencies in requirements.txt

Recommended system: 32+ cores, 64GB+ RAM, 100GB+ storage

#### Key Differences from Paper 1

- **Temporal Coverage:** 25.3 years vs 2.5 years (10× extension)

- **Analysis Centre:** Single-centre (CODE) vs multi-centre (CODE/IGS/ESA)

- **Focus:** Long-baseline stability and long-period phenomena vs cross-centre validation

- **New Capabilities:** 18.6-year nutation detection, enhanced planetary statistics

- **Validation:** 25.3-year aggregate consistency vs cross-centre consistency

- **Computational:** Local HPC vs cloud-based (GCP) deployment

Note: Paper 1's comprehensive validation framework (388 statistical tests, null testing, cross-centre consistency) is adopted and extended with temporal validation.

### Citation and Access

**Repository:** [https://github.com/matthewsmawfield/TEP-GNSS-II](https://github.com/matthewsmawfield/TEP-GNSS-II)

**License:** Creative Commons Attribution 4.0 International

**Data Access:** GNSS clock products from CODE analysis centre via IGS FTP servers

**Documentation:** Complete analysis code, usage examples, validation reports, and analysis results

**Dependencies:** Python 3.11 with the dependencies in requirements.txt

## Supplementary Materials

### Supplementary Table S1: Multi-Resolution Convergence Analysis

Verification of directional-search coordinate stability across four grid resolutions. Full-sky look-elsewhere calibration across 100,000 autocorrelation-preserving FFT phase-randomized surrogates (Step 2.5) returns scan-corrected p = 0.882 (surrogate 95th percentile r = 0.935), confirming that the grid scan provides descriptive annual-phase localization rather than a standalone p < 10⁻⁵ detection.

| Resolution | Sky Coverage | r | Directional-rank p | Best Fit (RA, Dec) | CMB Sep | Improvement |
| --- | --- | --- | --- | --- | --- | --- |
| 10° | 703 directions | 0.707 | 0.002 | RA=0°, Dec=0° | 166.1° | baseline |
| **5°** | **2,701 directions** | **0.744** | **$\lt$ 0.0001** | **RA=10°, Dec=+5°** | **158.0°** | **+5.14%** |
| 2.5° | 10,585 directions | 0.744 | 0.0004 | RA=7°, Dec=+5° | 160.9° | +0.05% |
| **1°** | **65,341 directions** | **0.746** | **$\lt$ 0.0001** | **RA=6°, Dec=+4°** | **161.8°** | **+0.38%** |

**Interpretation:** Results converge monotonically across a 93-fold range in grid density with diminishing returns (+5.14% → +0.05% → +0.38%), indicating asymptotic approach to a correlation limit. The marginal 0.38% improvement at 1° resolution despite 6× more grid points (10,585 → 65,341) confirms convergence. All four resolutions identify the same in-ecliptic direction near the aphelion velocity tangent — ~18° from the CMB antipode, far from the Solar Apex — with best-fit locations showing stability (RA: 0°→10°→7°→6°; Dec: 0°→+5°→+5°→+4°). The 5° resolution captures 99.6% of the achievable correlation while remaining computationally efficient and consistent with standard practice in cosmological frame studies (Planck ~10°; WMAP ~5-10°). The 1° ultra-high resolution analysis (65,341 directions) provides additional verification and is used for publication figures. The systematic monotonic improvement with finer resolution, combined with asymptotic convergence and location stability, indicates the signal is robust rather than a numerical artifact. CMB-apex separation remains ~158–166° across all resolutions (at the physical 369.82 km/s dipole speed, the CMB-apex template gives r = −0.257, and Step 2.10's GLOBAL-only ΔAIC = −8.40 fails Southern hemisphere controls at ΔAIC = +8.25), while Solar Apex separation remains consistently high (~90°), inconsistent with the galactic hypothesis.

#### Convergence Assessment

- **Monotonic Improvement:** r increases systematically across 93-fold grid density range (0.707 → 0.744 → 0.744 → 0.746)

- **Asymptotic Convergence:** Improvement pattern shows diminishing returns (+5.14% → +0.05% → +0.38%), confirming approach to physical limit

- **Location Stability:** Best-fit coordinates are stable across all resolutions (RA: 0°→10°→7°→6°; Dec: 0°→+5°→+5°→+4°)

- **Direction Consistency:** All four resolutions recover the same in-ecliptic direction ~160° from the CMB apex (~18° from its antipode) and ~6° from the aphelion velocity tangent; Solar Apex remains ~90° away

- **Look-Elsewhere Calibration:** Rescanning the full sky across 100,000 autocorrelation-preserving FFT phase-randomized surrogates yields scan-corrected p = 0.882 (surrogate 95th percentile r = 0.935); fixed zero-free-parameter aphelion-tangent r = +0.738 (top 26/65,341 grid directions on the folded seasonal curve, exact circular-shift rank 4/34).

- **Highest Resolution Verification:** 1° resolution (65,341 directions) provides additional verification with the sharpest localization (RA=6°, Dec=+4°) and highest correlation (r=0.746)

**Computational Cost vs. Benefit:** While 1° resolution requires 24× longer processing than 5° (65,341 vs 2,701 grid points), it yields only 0.4% total correlation improvement (0.744 → 0.747), confirming 5° captures 99.6% of achievable correlation and represents optimal precision-efficiency balance for routine analysis. The 1° ultra-high resolution verification is used for final publication figures to demonstrate absolute thoroughness.

**Reproducibility Statement:** This pipeline provides complete reproducibility for the 25-year long-baseline analysis presented in this manuscript. All code, data processing steps, validation procedures, and analysis parameters are fully documented and version-controlled. The analysis builds upon the validated methodology from the multi-centre study while extending temporal coverage to enable investigation of long-baseline consistency and long-period geophysical phenomena.

## References

Ashby, N. (2003). Relativity in the Global Positioning System. *Living Reviews in Relativity*, 6(1), 1-42.
Delva, P., Puchades, N., Schönemann, E., et al. (2018). A gravitational redshift test using eccentric Galileo satellites. *Physical Review Letters*, 121(23), 231101.
Hofmann-Wellenhof, B., Lichtenegger, H., & Wasle, E. (2008). *GNSS–Global Navigation Satellite Systems: GPS, GLONASS, Galileo, and more*. Springer-Verlag Wien.
Schaer, S., Villiger, A., Arnold, D., et al. (2021). The CODE ambiguity-fixed clock and phase bias analysis products: generation, properties, and performance. *Journal of Geodesy*, 95, 87.
Smawfield, M. L. (2025). *Temporal Equivalence Principle: Dynamic Time & Emergent Light Speed*. Preprint (Jakarta). Zenodo. DOI: [10.5281/zenodo.16921911](https://doi.org/10.5281/zenodo.16921911) (Paper 0)
Smawfield, M. L. (2025). *Global Time Echoes: Distance-Structured Correlations in GNSS Clocks*. Preprint (Jaipur). Zenodo. DOI: [10.5281/zenodo.17127229](https://doi.org/10.5281/zenodo.17127229) (Paper 1)
Smawfield, M. L. (2025). *Global Time Echoes: 25-Year Analysis of CODE Precise Clock Products*. Preprint (Cairo). Zenodo. DOI: [10.5281/zenodo.17517141](https://doi.org/10.5281/zenodo.17517141) (Paper 2 — this work)
Smawfield, M. L. (2025). *Global Time Echoes: Raw RINEX Consistency Test*. Preprint (Kathmandu). Zenodo. DOI: [10.5281/zenodo.17860166](https://doi.org/10.5281/zenodo.17860166) (Paper 3)
Smawfield, M. L. (2025). *Temporal-Spatial Coupling in Gravitational Lensing: A Reinterpretation of Dark Matter Observations*. Preprint (Tortola). Zenodo. DOI: [10.5281/zenodo.17982540](https://doi.org/10.5281/zenodo.17982540) (Paper 4)
Smawfield, M. L. (2025). *Global Time Echoes: Empirical Synthesis*. Preprint (Singapore). Zenodo. DOI: [10.5281/zenodo.18004832](https://doi.org/10.5281/zenodo.18004832) (Paper 5)
Smawfield, M. L. (2025). *Temporal Topology Saturation Scale: Cross-Scale Consistency of $\rho_T$*. Preprint (New Delhi). Zenodo. DOI: [10.5281/zenodo.18064365](https://doi.org/10.5281/zenodo.18064365) (Paper 6)
Smawfield, M. L. (2025). *The Soliton Wake: Exploring RBH-1 as a Temporal Topology Candidate*. Preprint (Blantyre). Zenodo. DOI: [10.5281/zenodo.18059250](https://doi.org/10.5281/zenodo.18059250) (Paper 7)
Smawfield, M. L. (2025). *Global Time Echoes: Optical-Domain Consistency Test via Satellite Laser Ranging*. Preprint (Mombasa). Zenodo. DOI: [10.5281/zenodo.18064581](https://doi.org/10.5281/zenodo.18064581) (Paper 8)
Smawfield, M. L. (2025). *What Do Precision Tests of General Relativity Actually Measure?*. Preprint (Istanbul). Zenodo. DOI: [10.5281/zenodo.18109760](https://doi.org/10.5281/zenodo.18109760) (Paper 9)
Smawfield, M. L. (2026). *Temporal Equivalence Principle: Suppressed Density Scaling in Globular Cluster Pulsars*. Preprint (Caracas). Zenodo. DOI: [10.5281/zenodo.18165798](https://doi.org/10.5281/zenodo.18165798) (Paper 10)
Smawfield, M. L. (2026). *The Cepheid Bias: Resolving the Hubble Tension*. Preprint (Kingston upon Hull). Zenodo. DOI: [10.5281/zenodo.18209702](https://doi.org/10.5281/zenodo.18209702) (Paper 11)
Smawfield, M. L. (2026). *Temporal Equivalence Principle: A Unified Resolution to the JWST High-Redshift Anomalies*. Preprint (Kos). Zenodo. DOI: [10.5281/zenodo.19000827](https://doi.org/10.5281/zenodo.19000827) (Paper 12)
Smawfield, M. L. (2026). *Temporal Equivalence Principle: Temporal Shear Recovery in Gaia DR3 Wide Binaries*. Preprint (Kilifi). Zenodo. DOI: [10.5281/zenodo.19102061](https://doi.org/10.5281/zenodo.19102061) (Paper 13)
Smawfield, M. L. (2026). *Global Time Echoes: MGEX Multi-GNSS Clock Replication, 2025–2026*. Preprint (Suva). Zenodo. DOI: [10.5281/zenodo.20572726](https://doi.org/10.5281/zenodo.20572726) (Paper 14)
Smawfield, M. L. (2026). *TEP-PPP: Operational Time Echoes — Phase-Resolved Spatial Clock Priors for GNSS Outage Bridging*. Preprint (Pune). Zenodo. DOI: [10.5281/zenodo.23704945](https://doi.org/10.5281/zenodo.23704945) (Paper 33)
Smawfield, M. L. (2026). *Temporal Equivalence Principle: Lunar Tidal Modulation in Piezoelectric Quartz and Atomic GNSS Clocks*. Preprint (Zanzibar). Zenodo. DOI: [10.5281/zenodo.25837726](https://doi.org/10.5281/zenodo.25837726) (Paper 40, B40-TEP-QTZ)
Teunissen, P. J., & Montenbruck, O. (Eds.). (2017). *Springer Handbook of Global Navigation Satellite Systems*. Springer International Publishing.
Villiger, A., Dach, R., Prange, L., et al. (2019). A flexible strategy for handling the datum and initial bias in GNSS clock estimation. *Journal of Geodesy*, 93, 1773–1786.
Dach, R., Schaer, S., Arnold, D., Brockmann, E., Kalarus, M., Lasser, M., Stebler, P., & Jäggi, A. (2024). CODE final product series for the IGS. Astronomical Institute, University of Bern. DOI: [10.48350/197025](https://doi.org/10.48350/197025).
Kouba, J. (2015). A guide to using International GNSS Service (IGS) products. Available at: [UsingIGSProductsVer21_cor.pdf](https://files.igs.org/pub/resource/pubs/UsingIGSProductsVer21_cor.pdf).
Kouba, J., & Héroux, P. (2001). Precise point positioning using IGS orbit and clock products. *GPS Solutions*, 5(2), 12-28.
Petit, G., & Luzum, B. (Eds.). (2010). IERS Conventions (2010). *IERS Technical Note No. 36*. Frankfurt am Main: Verlag des Bundesamts für Kartographie und Geodäsie.
Elsheikh, M., Iqbal, U., Noureldin, A., & Korenberg, M. (2023). The implementation of precise point positioning (PPP): A comprehensive review. *Sensors*, 23(21), 8874. DOI: [10.3390/s23218874](https://doi.org/10.3390/s23218874).
Gendt, G., & Schmid, R. (2005). A common-coordinate approach to global GPS analysis. *IGS Technical Report 2004*, 131-141.
Steigenberger, P., Montenbruck, O., Dach, R., et al. (2021). CODE reprocessing 1995-2020: improved GPS orbits and clocks. *Journal of Geodesy*, 95, 65.
International GNSS Service. (2023). *IGS Technical Report 2023*, Chapter 7: Clock Product Generation.
Ray, J., Gurtner, W., & Coleman, M. J. (2017). RINEX Extensions to Handle Clock Information, Version 3.04. *International GNSS Service*. Available at: [https://files.igs.org/pub/data/format/rinex_clock304.txt](https://files.igs.org/pub/data/format/rinex_clock304.txt).
Theiler, J., Eubank, S., Longtin, A., Galdrikian, B., & Farmer, J. D. (1992). Testing for nonlinearity in time series: the method of surrogate data. *Physica D: Nonlinear Phenomena*, 58(1-4), 77-94. DOI: [10.1016/0167-2789(92)90102-S](https://doi.org/10.1016/0167-2789(92)90102-S).
Welch, P. D. (1967). The use of fast Fourier transform for the estimation of power spectra: A method based on time averaging over short, modified periodograms. *IEEE Transactions on Audio and Electroacoustics*, 15(2), 70-73.
Li, A., Wang, Y., & Guo, M. (2024). Analysis of the Spatial Distribution and Common Mode Error Correlation in a Small-Scale GNSS Network. *Sensors*, 24(17), 5731. DOI: [10.3390/s24175731](https://doi.org/10.3390/s24175731).
Chanard, K., Métois, M., Rebischung, P., & Avouac, J.-P. (2020). A warning against over-interpretation of seasonal signals measured by the Global Navigation Satellite System. *Nature Communications*, 11, 1375. DOI: [10.1038/s41467-020-15100-7](https://doi.org/10.1038/s41467-020-15100-7).
Cheng, W., Nie, G., & Zhu, J. (2023). Characterizing Periodic Variations of Atomic Frequency Standards via Their Frequency Stability Estimates. *Sensors*, 23(11), 5356. DOI: [10.3390/s23115356](https://doi.org/10.3390/s23115356).
Senior, K. L., Ray, J. R., & Beard, R. L. (2008). Characterization of periodic variations in the GPS satellite clocks. *GPS Solutions*, 12, 211-225. DOI: [10.1007/s10291-008-0089-9](https://doi.org/10.1007/s10291-008-0089-9).
Ray, J., Altamimi, Z., Collilieux, X., & van Dam, T. (2007). Anomalous harmonics in the spectra of GPS position estimates. *GPS Solutions*, 12, 55-64. DOI: [10.1007/s10291-007-0067-7](https://doi.org/10.1007/s10291-007-0067-7).
Rodriguez-Solano, C. J., Hugentobler, U., Steigenberger, P., & Lutz, S. (2014). Reducing the draconitic errors in GNSS geodetic products. *Journal of Geodesy*, 88, 559–574. DOI: [10.1007/s00190-014-0704-1](https://doi.org/10.1007/s00190-014-0704-1).
Amiri-Simkooei, A. R. (2013). On the nature of GPS draconitic year periodic pattern in multivariate position time series. *Journal of Geophysical Research: Solid Earth*, 118, 3500–3511. DOI: [10.1002/jgrb.50199](https://doi.org/10.1002/jgrb.50199).
Griffiths, J., & Ray, J. (2009). On the precision and accuracy of IGS orbits. *Journal of Geodesy*, 83, 277–287. DOI: [10.1007/s00190-008-0237-6](https://doi.org/10.1007/s00190-008-0237-6).
Rebischung, P., Altamimi, Z., Ray, J., & Garayt, B. (2016). The IGS contribution to ITRF2014. *Journal of Geodesy*, 90, 611–630. DOI: [10.1007/s00190-016-0897-6](https://doi.org/10.1007/s00190-016-0897-6).

### Data Sources

Johnston, G., Riddell, A., & Hausler, G. (2017). The International GNSS Service. In P. J. G. Teunissen & O. Montenbruck (Eds.), *Springer Handbook of Global Navigation Satellite Systems* (1st ed., pp. 967-982). Cham, Switzerland: Springer International Publishing. [https://doi.org/10.1007/978-3-319-42928-1_33](https://doi.org/10.1007/978-3-319-42928-1_33).
Dach, R., Lutz, S., Walser, P., & Fridez, P. (Eds.). (2015). *Bernese GNSS Software Version 5.2*. Astronomical Institute, University of Bern, Switzerland. Available at: [http://www.bernese.unibe.ch/](http://www.bernese.unibe.ch/).
Folkner, W. M., Williams, J. G., Boggs, D. H., Park, R. S., & Kuchynka, P. (2014). The Planetary and Lunar Ephemerides DE430 and DE431. *IPN Progress Report 42-196*, Jet Propulsion Laboratory, California Institute of Technology. Available at: [https://ipnpr.jpl.nasa.gov/progress_report/42-196/196C.pdf](https://ipnpr.jpl.nasa.gov/progress_report/42-196/196C.pdf).
Astropy Collaboration, Price-Whelan, A. M., Lim, P. L., Earl, N., et al. (2022). The Astropy Project: Sustaining and Growing a Community-oriented Open-source Project and the Latest Major Release (v5.0) of the Core Package. *The Astrophysical Journal*, 935(2), 167. [https://doi.org/10.3847/1538-4357/ac7c74](https://doi.org/10.3847/1538-4357/ac7c74).
Astropy Collaboration, Robitaille, T. P., Tollerud, E. J., et al. (2013). Astropy: A community Python package for astronomy. *Astronomy & Astrophysics*, 558, A33. [https://doi.org/10.1051/0004-6361/201322068](https://doi.org/10.1051/0004-6361/201322068).

## How to cite

**Cite as:** Smawfield, M. L. (2025). Global Time Echoes: 25-Year Analysis of CODE Precise Clock Products. Preprint (Cairo). Zenodo. DOI: 10.5281/zenodo.17517141

**BibTeX:**

```
@misc{Smawfield_TEP_GNSS_Longspan_2025,
author = {Matthew Lukin Smawfield},
title = {Global Time Echoes: 25-Year Analysis of CODE Precise Clock Products (v0.25 Cairo)},
year = {2025},
publisher = {Zenodo},
doi = {10.5281/zenodo.17517141},
url = {https://doi.org/10.5281/zenodo.17517141},
note = {Preprint}
}
```

## Data Availability

### Primary Data Sources

**GNSS Clock Products:** CODE (Center for Orbit Determination in Europe) final clock solutions (30-second epochs, CLK format) processed by the Astronomical Institute, University of Bern (AIUB) as part of the International GNSS Service (IGS). Data are freely available under IGS Terms of Use.

- **Source:** [http://ftp.aiub.unibe.ch/CODE/](http://ftp.aiub.unibe.ch/CODE/)

- **Temporal Coverage:** March 1, 2000 – June 30, 2025 (25.3 years, 9,218 days)

- **Format:** RINEX 3 CLK (compressed: .gz or .Z)

- **License:** Freely available for scientific use. Users must cite IGS and CODE appropriately (see Johnston et al., 2017; Steigenberger et al., 2021)

- **Terms of Use:** [IGS Data and Product Disclaimer](https://igs.org/wp-content/uploads/2020/09/IGS-Data-and-Product-Disclaimer-and-Terms-of-Use-200805.pdf)

**Station Coordinates:** IGS Network station coordinates obtained from the IGS station metadata JSON file, providing ITRF2020 Cartesian coordinates (X, Y, Z) for all active and former IGS stations.

- **Source:** [IGS Network Metadata (JSON)](https://files.igs.org/pub/station/general/IGSNetworkWithFormer.json)

- **Coverage:** 474 unique physical receivers (814 total station codes including legacy 4-character and extended 9-character variants)

- **License:** Freely available under IGS Terms of Use

**Planetary Ephemeris:** High-precision planetary positions computed using JPL Development Ephemeris DE432s via Astropy's solar system ephemeris interface. DE432s provides planetary and lunar positions from 1550 to 2650 CE with meter-level accuracy.

- **Source:** NASA Jet Propulsion Laboratory (JPL) via Astropy

- **Ephemeris Version:** DE432s (short-span, optimized for modern era)

- **Reference:** Folkner et al. (2014), IPN Progress Report 42-196

- **Access:** [JPL Planetary Ephemeris Export](https://ssd.jpl.nasa.gov/planets/eph_export.html)

- **License:** Public domain (U.S. Government work)

### Software and Analysis Tools

**Analysis Code:** Python pipeline (TEP-GNSS-II) available under CC BY 4.0 at [GitHub: TEP-GNSS-II](https://github.com/matthewsmawfield/TEP-GNSS-II). Includes data acquisition, preprocessing, statistical validation, and figure generation scripts.

**Key Dependencies:**

- **Astropy:** Astronomical calculations and ephemeris access (Astropy Collaboration, 2013, 2022)

- **NumPy/SciPy:** Numerical computing and statistical analysis

- **Pandas:** Data manipulation and time series analysis

- **Matplotlib:** Scientific visualization

### Multi-Constellation Cross-Validation Data (MGEX)

**MGEX Clock Products:** Dedicated replication of multi-GNSS clock correlation (Paper 14) uses CODE MGEX final products (COD0MGXFIN, 2025–2026, 466 provenance-verified days, 1.82 million pair-days; canonical λ = 1,925 ± 123 km). Earlier exploratory cross-centre comparisons (2020–2024) include:

- **CODE (COD0MGXFIN):** Primary multi-GNSS replication dataset (Paper 14); R² = 0.731–0.900, λ = 1,925 ± 123 km across GPS, GLONASS, Galileo, and BeiDou

- **GBM (GFZ Potsdam):** Exploratory multi-centre pilot; R² = 0.950, λ = 3,042 ± 297 km

- **WUM (Wuhan University):** Exploratory multi-centre pilot; R² = 0.911, λ = 2,009 km

- **JPL (NASA):** Exploratory multi-centre pilot; R² = 0.929, λ = 1,829 km

- **Source:** [CODE FTP](http://ftp.aiub.unibe.ch/CODE/) and [GFZ MGEX FTP](ftp://ftp.gfz-potsdam.de/GNSS/products/mgex/)

- **Constellations:** GPS, GLONASS, Galileo, BeiDou

### Derived Products and Supplementary Materials

**Analysis Results:** Comprehensive JSON output files, processed correlation data, and extended figures available in the [Zenodo record (DOI: 10.5281/zenodo.17517141)](https://zenodo.org/records/17517141).

**Data Attribution:** By using data from this study, users agree to cite the original data providers (IGS, CODE/AIUB, JPL) as well as this work. All data sources are freely available for scientific research under their respective terms of use.

## Declarations

**Funding:** This work received no specific grant from any funding agency in the public, commercial, or not-for-profit sectors.

**Competing Interests:** The author declares no competing financial interests.

**Author Contributions:** M.L.S. designed the study, performed all analyses, and wrote the manuscript.

## Contact

For questions, comments, or collaboration opportunities regarding this work, please contact:

**Matthew Lukin Smawfield**

[matthew@mlsmawfield.com](mailto:matthew@mlsmawfield.com)

---

*This document was automatically generated from the TEP-GNSS research site. For the interactive version with figures and enhanced formatting, visit: https://mlsmawfield.com/tep/gnss-ii/*

*Source code and data available at: https://github.com/matthewsmawfield/TEP-GNSS*
