# Global Time Echoes: 25-Year Analysis of CODE Precise Clock Products

**Publication website for TEP-GNSS-II (Paper 2)**

**Author:** Matthew Lukin Smawfield  
**Version:** v0.23 (Cairo)  
**Date:** 12 December 2026
**Status:** Preprint

## Overview

This is the website for Paper 2 of the TEP-GNSS project, which presents a 25-year confirmatory analysis using CODE analysis center data (165M+ station pairs).

## Current Findings

The canonical abstract, results, and conclusions are maintained in `components/abstract.html`, `components/section_3_results.html`, and `components/section_5_conclusions.html`; the repository-level `../README.md` is synchronized from that abstract. This site README does not maintain a second numerical summary.

In particular, the current manuscript reports dependence-aware orbital-coupling controls, the resolved exploratory status of the GLOBAL CMB seasonal cue, and estimator-specific MGEX corroboration. Consult those canonical sections for the current numbers and qualifications.

## Development

```bash
# Install dependencies
npm install

# Development server with live reload
npm run dev

# Build for production
npm run build

# View built site
npm run serve:dist
```

## Deployment

This site is deployed as part of the unified TEP-GNSS deployment. Use the root-level `deploy-all.sh` script to deploy both Paper 1 and Paper 2 together.

```bash
cd ..
./deploy-all.sh
```

## URLs

- **Production**: https://mlsmawfield.com/tep/gnss-ii/
- **Paper 1**: https://mlsmawfield.com/tep/gnss-i/

## Structure

See `../MULTI_PAPER_STRUCTURE.md` for the complete multi-paper site architecture.

---

**Part of the TEP-GNSS research project**  
**Repository**: https://github.com/matthewsmawfield/TEP-GNSS
