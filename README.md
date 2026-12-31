# Global Time Echoes: 25-Year Analysis of CODE Precise Clock Products

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.17517141.svg)](https://doi.org/10.5281/zenodo.17517141)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
![Global Time Echoes: 25-Year Analysis](site/public/header-image.webp)

**Author:** Matthew Lukin Smawfield  
**Version:** v0.25 (Cairo)  
**First published:** 3 November 2025 · **Last updated:** 31 December 2026
**Status:** Preprint  
**DOI:** [10.5281/zenodo.17517141](https://doi.org/10.5281/zenodo.17517141)  
**Website:** [https://mlsmawfield.com/tep/gnss-ii/](https://mlsmawfield.com/tep/gnss-ii/)  
**Paper Series:** TEP Series · Group B (II. Global Time Echoes: GNSS Atomic Clock Networks) · Paper 2 (`B2`)

## Abstract

<!-- Generated from site/components/abstract.html; update the manuscript source, then run tools/sync_current_corpus_readmes.py. -->

Analysis of 25.3 years of global GNSS timing data (165.2 million station-pair observations) documents persistent velocity-dependent correlations in atomic clock networks. Critically, this work proposes that standard GNSS processing algorithms, designed to remove energetic (common-mode) errors via datum constraints, inadvertently preserve the subtle, geometry-dependent (differential) correlations that are the focus of this work.

Building on the multi-centre study's validation (R²=0.92-0.97 between CODE, IGS, ESA), the extended temporal baseline confirms long-baseline recovery and enables investigation of long-period geophysical phenomena inaccessible in shorter baselines.

The analysis examines seven signatures and controls.

(1) Spatial anisotropy persists with EW>NS (global EW/NS ratio=2.16, strength=1.981 ± 0.23 resampling SE, integrated 25.3-year aggregate).

(2) The folded 34-bin seasonal anisotropy ratio tracks Earth's orbital velocity (GLOBAL r = −0.888, 95% CI (Fisher z) [−0.94, −0.79], ≈19% annual geometric ratio modulation). Separating the deterministic Keplerian predictor from window-overlap and estimation noise yields strictly non-overlapping 30-day decimated subset correlations r = −0.930, −0.867, −0.857 with two-sided p = 1.19×10⁻⁵ to 7.51×10⁻⁴ [3.37–4.38σ], exact 30-day boxcar window-overlap Bartlett N_eff = 34/3 = 11.33 giving parametric two-sided p = 2.00×10⁻⁴ [3.72σ] and exact 365-day indicator-projection MC p_2s = 1.5×10⁻⁵ [4.33σ; directional p = 5.0×10⁻⁶, 4.42σ]. The regression-residual Bartlett correction used in Paper 14, at observed ρ_1(ε) = 0.6672 [matching the theoretical 2/3 window overlap], gives unfloored N_eff,resid = 6.79, parametric p_2s = 0.0091 / directional p = 0.0046 [2.61σ], and residual-matched AR(1) MC p_2s = 6.5×10⁻⁵ [3.99σ; directional p = 4.0×10⁻⁵, 3.94σ].

Under conditional single-cycle phase-only nulls that grant the existence and 84.3% amplitude of the annual wave a priori—where raw-series Bartlett N_eff = 1.96 ≤ 2—GLOBAL FFT phase randomization gives two-sided p = 0.160 / directional p = 0.080 and IAAFT gives directional p = 0.051, while all three Southern Hemisphere strata—S at r = −0.792, S_Quiet at r = −0.775, and S_Storm at r = −0.667—lock to perihelion anti-phase within 0.32–0.85° [p_phase = 0.0018–0.0047] and hit the exact 1/34 = 0.0294 circular-shift directional resolution floor with IAAFT directional p = 0.026–0.030.

(3) A multi-resolution full-sky directional search down to 1° resolution recovers a descriptive annual-phase direction at RA=6°, Dec=+4° (scan r=+0.7465 vs. zero-free-parameter fixed aphelion-tangent r=+0.7377, top 0.04% of grid directions on the folded seasonal curve; full-sky look-elsewhere FFT surrogate p=0.88) coincident with Earth's orbital velocity tangent at aphelion (~6°), excluding the Solar Apex template (r=+0.006, R²=0.003%) while the physical 369.82 km/s CMB-dipole template is weak and anti-phase (r=−0.257, R²=6.6%). On the magnitude channel (Step 2.10), the a-priori |v_CMB + v_orb(t)| template improves GLOBAL in-sample AIC by ΔAIC = −8.40 (r = −0.914) over |v_orb(t)|, but fails hemispheric replication (Southern hemisphere strongly favours pure heliocentric orbital speed by ΔAIC = +8.25 and lower held-out CV RMSE 0.353 vs 0.369; Northern hemisphere r = +0.263) and is non-unique in direction (rank 206/2,376) and speed, so it is reported as an exploratory GLOBAL seasonal-phase cue rather than a CMB-frame identification.

(4) Planetary-alignment control tests across 47 eligible JPL outer-planet oppositions (2000–2024) find no zero-lag ±15-day mean-coherence pulse excess under estimator- and season-matched controls (ratio 1.07× vs 155 uniform random dates, p = 0.43; exact same-DOY calendar twins p = 0.69; matched free-centre Gaussian diagnostic p = 0.41); GM/r² and GM/r³ amplitude scalings are also null (all p > 0.5), consistent with GNSS datum absorption of common-mode static potentials. The archived 156-window free-centre scan yielded 56 nominal ≥2σ fits from 128 completed fits; replay with the interior initialization now in Step 2.2 completes all 156 fits and yields 68 nominal ≥2σ outputs. Both are estimator diagnostics on the seasonal curve, not event-locked detections.

(5) The data show preliminary coupling to 18.6-year lunar nutation (R²=0.652 exact circular-mean phase, 0.592 pair-weighted bins, over 1.36 cycles; F-test p=0.0086, permutation p=0.0010, single-cycle-dominated). A separate semiannual coherence component appears at 182.625 days (R²=0.926, F-test p=8.1×10⁻⁶, 100,000-shuffle bin-mean permutation p=0.00013 across the complete unfiltered 165,189,605-pair record; decisively favoured over the 175.7-day GPS draconitic/2 harmonic at R²=0.359, p=0.133, with an 8.74× daily forced-sinusoid variance ratio and 8.75× weighted Lomb–Scargle power ratio).

(6) The collective network covariance score (0.582) falls within the multi-centre range.

(7) Null results for solar rotation (27-day) and lunar standstill are consistent with selectivity for orbital-gravitational phenomena over surface features.

The 19% modulation describes changes in the geometric shape of the correlation field (ratio of spatial correlation lengths), not clock frequency variations; individual clock-rate effects remain at standard GR-modelled fractional-frequency levels.

On the held-out MGEX product the distance-structured coherence replicates (λ = 1,925 ± 123 km, R² = 0.731); the longitude-matched scale-ratio channel couples to projected orbital velocity (r = −0.623, p = 0.010), and the model-free PA difference reaches r = −0.881, p = 6.6×10⁻⁶. Distance-matched anisotropy (p = 0.132), scale-ratio anisotropy (p = 0.198), and monthly isotropic-scale modulation (p = 0.647) remain non-decisive. In-sample, a free-phase annual sinusoid is preferred over the velocity template (ΔAIC = 11.2); the signature is therefore reported as an annual modulation phased near the apsides.

Observed patterns are compatible with key TEP expectations: the recovered spatial correlation length (azimuth-averaged isotropic exponential $\lambda = 3,210 \pm 389$ km, with cross-sector directional dispersion $\bar{\lambda}_T = 4,201 \pm 1,967$ km across eight azimuthal sectors) lies within the pre-specified 1,000–10,000 km search window (Paper 0 §10.E); across products the fitted scale is conditioned by clock-product construction and estimator settings (reported product-level values ~1.0–4.8×10$³$ km; MGEX $\lambda = 1,925 \pm 123$ km, Paper 14), with the same band-ordered profile recovered in each product and consistent with the geometric saturation radius $R_T(M_\oplus) \approx 4,146$ km calibrated on this scale (Paper 6). Model discrimination is primarily established through kernel-form selection (Gaussian and squared-exponential kernels preferred by AIC/BIC with $R² = 0.965$, exponential $\Delta$AIC = 12.8 and $R² = 0.945$, strongly ruling out scale-free power-law forms with $\Delta$AIC > 30), velocity-dependent anisotropy ($r = -0.888$), and geometric alignment (EW/NS = 2.16). The absence of GM/r² scaling is physically consistent with the datum-projection mechanism in which common-mode components are absorbed by GNSS estimation while differential geometric structure is transmitted (validated via synthetic signal injection and product-conditioned forward kernels in Paper 1, raw-RINEX pseudorange controls in Paper 3, and multi-GNSS MGEX product-error kernels in Paper 14). Raw carrier-phase analysis, separately processed per-constellation solutions, and independent external replication represent the critical next steps.

The empirically derived spatial correlation length $\lambda_T$ (the Temporal Topology covariance scale) is a GNSS-sector covariance scale obtained after environmental projection and processing transfer. It is not the screening operator $\mathcal{S}_\Sigma(\mathcal{E})$ itself and should not be identified numerically with response coefficients from other TEP channels. In the near-Earth environment, this correlation length acts as the macroscopic geometric proxy for the continuous saturation of Temporal Topology, anchoring the differential clock correlations without committing to specific subatomic microphysics.

The primary result is 25.3-year aggregate consistency of distance-structured covariance and EW/NS anisotropy. The in-ecliptic orbital-phase direction, planetary event response, and nutation couplings are secondary covariance-structure signatures requiring held-out replication.

†Smawfield, M. L. (2025). Global Time Echoes: Distance-Structured Correlations in GNSS Clocks. Zenodo. https://doi.org/10.5281/zenodo.17127229

Current manuscript source: [abstract.html](site/components/abstract.html).

## Key Findings

The current findings, numerical results and comparison assumptions are reported in [3. Results](site/components/section_3_results.html), [5. Conclusions](site/components/section_5_conclusions.html). The abstract above is synchronized from the current manuscript.

## The TEP Research Program

| Paper | Repository | Title | DOI |
|-------|-----------|-------|-----|
| **Paper 0** | [TEP](https://github.com/matthewsmawfield/TEP) | Temporal Equivalence Principle: Dynamic Time & Emergent Light Speed | [10.5281/zenodo.16921911](https://doi.org/10.5281/zenodo.16921911) |
| **Paper 1** | [TEP-GNSS](https://github.com/matthewsmawfield/TEP-GNSS) | Global Time Echoes: Distance-Structured Correlations in GNSS Clocks | [10.5281/zenodo.17127229](https://doi.org/10.5281/zenodo.17127229) |
| **Paper 2** | **TEP-GNSS-II** (This repo) | Global Time Echoes: 25-Year Analysis of CODE Precise Clock Products | [10.5281/zenodo.17517141](https://doi.org/10.5281/zenodo.17517141) |
| **Paper 3** | [TEP-GNSS-RINEX](https://github.com/matthewsmawfield/TEP-GNSS-RINEX) | Global Time Echoes: Raw RINEX Validation of Distance-Structured Correlations in GNSS Clocks | [10.5281/zenodo.17860166](https://doi.org/10.5281/zenodo.17860166) |
| **Paper 4** | [TEP-GL](https://github.com/matthewsmawfield/TEP-GL) | Temporal-Spatial Coupling in Gravitational Lensing: A Reinterpretation of Dark Matter Observations | [10.5281/zenodo.17982540](https://doi.org/10.5281/zenodo.17982540) |
| **Paper 5** | [TEP-GTE](https://github.com/matthewsmawfield/TEP-GTE) | Global Time Echoes: Empirical Validation of the Temporal Equivalence Principle | [10.5281/zenodo.18004832](https://doi.org/10.5281/zenodo.18004832) |
| **Paper 6** | [TEP-UCD](https://github.com/matthewsmawfield/TEP-UCD) | Temporal Topology Saturation Scale: Cross-Scale Consistency of ρ_T | [10.5281/zenodo.18064365](https://doi.org/10.5281/zenodo.18064365) |
| **Paper 7** | [TEP-RBH](https://github.com/matthewsmawfield/TEP-RBH) | The Soliton Wake: Exploring RBH-1 as a Temporal Topology Candidate | [10.5281/zenodo.18059250](https://doi.org/10.5281/zenodo.18059250) |
| **Paper 8** | [TEP-SLR](https://github.com/matthewsmawfield/TEP-SLR) | Global Time Echoes: Optical-Domain Consistency Test via Satellite Laser Ranging | [10.5281/zenodo.18064581](https://doi.org/10.5281/zenodo.18064581) |
| **Paper 9** | [TEP-EXP](https://github.com/matthewsmawfield/TEP-EXP) | What Do Precision Tests of General Relativity Actually Measure? | [10.5281/zenodo.18109760](https://doi.org/10.5281/zenodo.18109760) |
| **Paper 10** | [TEP-COS](https://github.com/matthewsmawfield/TEP-COS) | The Temporal Equivalence Principle: Suppressed Density Scaling in Globular Cluster Pulsars | [10.5281/zenodo.18165798](https://doi.org/10.5281/zenodo.18165798) |
| **Paper 11** | [TEP-H0](https://github.com/matthewsmawfield/TEP-H0) | The Cepheid Bias: Resolving the Hubble Tension | [10.5281/zenodo.18209702](https://doi.org/10.5281/zenodo.18209702) |
| **Paper 12** | [TEP-JWST](https://github.com/matthewsmawfield/TEP-JWST) | The Temporal Equivalence Principle: A Unified Resolution to the JWST High-Redshift Anomalies | [10.5281/zenodo.19000827](https://doi.org/10.5281/zenodo.19000827) |
| **Paper 13** | [TEP-WB](https://github.com/matthewsmawfield/TEP-WB) | The Temporal Equivalence Principle: Temporal Shear Recovery in Gaia DR3 Wide Binaries | [10.5281/zenodo.19102061](https://doi.org/10.5281/zenodo.19102061) |
| **Paper 15** | [TEP-EFA](https://github.com/matthewsmawfield/TEP-EFA) | Temporal Equivalence Principle: Clock-Sector Response in the Earth Flyby Anomaly | [10.5281/zenodo.19454862](https://doi.org/10.5281/zenodo.19454862) |
| **Paper 16** | [TEP-J0437](https://github.com/matthewsmawfield/TEP-J0437) | Synchronization Holonomy in Pulsar Scintillation | [10.5281/zenodo.19454619](https://doi.org/10.5281/zenodo.19454619) |
| **Paper 17** | [TEP-LLR](https://github.com/matthewsmawfield/TEP-LLR) | Lunar Laser Ranging and the Nordtvedt Effect | [10.5281/zenodo.19446028](https://doi.org/10.5281/zenodo.19446028) |

## Key Results

The current results and their comparison assumptions are reported in [3. Results](site/components/section_3_results.html), [5. Conclusions](site/components/section_5_conclusions.html). The abstract above is synchronized from the current manuscript.

## Repository Structure

```
TEP-GNSS-II/
├── scripts/
│   ├── steps/                      # Analysis pipeline
│   │   ├── step_1_1_code_longspan.py
│   │   ├── step_2_0_code_longspan.py
│   │   ├── step_2_1_code_longspan.py
│   │   ├── step_2_2_code_longspan.py  # Main geospatial-temporal analysis
│   │   ├── step_2_5_dual_motion_geometry.py
│   │   ├── step_2_6_null_control.py
│   │   └── step_2_8_draconitic_falsification.py
│   └── utils/                      # Shared utilities
├── site/                           # Academic manuscript site
│   ├── components/                 # HTML section files
│   ├── public/                     # Static assets
│   └── dist/                       # Built site output
├── results/
│   ├── figures/                    # Generated plots
│   └── outputs/                    # Analysis results (JSON)
├── logs/                           # Execution logs
├── 2-TEP-GNSS-II-v{version}-{codename}.md  # Auto-generated markdown
└── VERSION.json                    # Version metadata
```

## Installation

```bash
# Clone repository
git clone https://github.com/matthewsmawfield/TEP-GNSS-II.git
cd TEP-GNSS-II

# Install dependencies
pip install -r requirements.txt
```

## Analysis Pipeline

### Core Analysis Steps

Run `python scripts/steps/code_longspan_steps_1_1_to_2_2.py` for the five core steps in the default `code_longspan_2000_2025` namespace. Use `--help` for dates and namespace options. The separate Step 2.8 check reads the published daily series in `results/outputs/code_longspan/` or `results/outputs/`.

For individual steps using their own defaults, run the following commands.

```bash
# Step 1.1: Data acquisition and provenance
python scripts/steps/step_1_1_code_longspan.py

# Step 1.2: Quality control and coordinates
python scripts/steps/step_1_2_code_longspan.py

# Step 2.0: Correlation analysis
python scripts/steps/step_2_0_code_longspan.py

# Step 2.1: Geospatial processing
python scripts/steps/step_2_1_code_longspan.py

# Step 2.2: Comprehensive geospatial-temporal analysis
python scripts/steps/step_2_2_code_longspan.py

# Step 2.5: CMB frame validation
python scripts/steps/step_2_5_dual_motion_geometry.py

# Step 2.6: Null control tests
python scripts/steps/step_2_6_null_control.py

# Step 2.8: Draconitic falsification
python scripts/steps/step_2_8_draconitic_falsification.py
```

## Data Sources

### GNSS Clock Products
- **Provider:** CODE (Center for Orbit Determination in Europe)
- **Source:** http://ftp.aiub.unibe.ch/CODE/
- **Coverage:** March 1, 2000 – June 30, 2025 (25.3 years, 9,218 days)
- **Station Pairs:** 165.2 million measurements
- **Unique Stations:** 474 physical receivers (814 total station codes)
- **Citation:** Steigenberger et al. (2021), Johnston et al. (2017)

### Planetary Ephemeris
- **Source:** NASA JPL Development Ephemeris DE432s
- **Provider:** Jet Propulsion Laboratory via Astropy
- **Coverage:** 1550-2650 CE with meter-level accuracy
- **Citation:** Folkner et al. (2014), Astropy Collaboration (2013, 2022)

## Citation

```bibtex
@article{smawfield2025globaltimeechoes25year,
  title={Global Time Echoes: 25-Year Analysis of CODE Precise Clock Products},
  author={Smawfield, Matthew Lukin},
  journal={Zenodo},
  year={2025},
  doi={10.5281/zenodo.17517141},
  url={https://doi.org/10.5281/zenodo.17517141},
  note={Preprint v0.25 (Cairo)}
}
```

### Theoretical Framework Citation

```bibtex
@article{smawfield2025tep,
  title={Temporal Equivalence Principle: Dynamic Time & Emergent Light Speed},
  author={Smawfield, Matthew Lukin},
  year={2025},
  doi={10.5281/zenodo.16921911},
  url={https://doi.org/10.5281/zenodo.16921911}
}
```

## License

This repository is distributed under the **Creative Commons Attribution 4.0 International License (CC-BY-4.0)**. See [LICENSE](LICENSE) for details.

## Contact

**Author:** Matthew Lukin Smawfield  
**Email:** matthew@mlsmawfield.com  
**ORCID:** [0009-0003-8219-3159](https://orcid.org/0009-0003-8219-3159)

## Related Work

- [Paper 0: TEP Theory](https://doi.org/10.5281/zenodo.16921911) - Foundational framework
- [Paper 1: Multi-Center Validation](https://doi.org/10.5281/zenodo.17127229)
- [Paper 3: Raw RINEX Validation](https://doi.org/10.5281/zenodo.17860166)
- [TEP-GTE: Synthesis Manuscript](https://doi.org/10.5281/zenodo.18004832)

---

## Open Science Statement

These are working preprints shared in the spirit of open science—all manuscripts, analysis code, and data products are openly available under Creative Commons and MIT licenses to encourage and facilitate replication. Feedback and collaboration are warmly invited and welcome.

---

**Contact:** matthew@mlsmawfield.com  
**ORCID:** [0009-0003-8219-3159](https://orcid.org/0009-0003-8219-3159)
