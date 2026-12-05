# Kazamibeau Finite-Height Zeta Certificate (2000 < T ≤ 8000)

Data, reports and replay scripts for the computer-assisted finite-height certificate in **The Kazamibeau Field: Prime Phase DNA** by Stephanie L. Onweller, Zenodo [10.5281/zenodo.22088542](https://doi.org/10.5281/zenodo.22088542).

> **Scope, in the author's words:** "This is a finite-height computer-assisted theorem, not an all-height proof of RH." It is independent research and has not been peer-reviewed. Please reproduce it and report problems.

## What the certificate says

On the band 2000 < T ≤ 8000 the frozen partition has **11,703 regions: 5,851 basins and 5,852 gaps**. For each region, a strip-positive Guinand–Weil test function h(z) = A·sech²(1.1(z − m)) is normalized so that any off-critical pair of zeta zeros would add at least 2 to the spectral side. Every interval-enclosed exclusion inequality passes, so under the audited normalization and the stated interval-arithmetic environment, every nontrivial zeta zero in the band lies on the critical line.

From `certificate_2000_8000/KAZAMIBEAU_COMPLETE_INTERVAL_CERTIFICATION_STATUS_2000_8000.json`:

| | Count | Passed | Minimum certified margin |
|---|---|---|---|
| Basins | 5,851 | 5,851 | 0.1473188855088979 |
| Gaps | 5,852 | 5,852 | 0.3229386963175817 |

Hardy Z sign-change witnesses: 6,313. Interval engine: `mpmath.iv` (16-digit interval precision in chunk certification, prime-power sums through 10⁵). Double-precision bounds were cross-checked with `numpy.longdouble` (see the cross-check CSVs and `KAZAMIBEAU_FINITE_BAND_CERTIFICATE_2000_8000.md`).

## Layout

| Path | Contents |
|---|---|
| `certificate_2000_8000/` | Certificate statement, basin and gap interval certificates (CSV), critical-line occupancy certificate, Hardy Z sign-change brackets, long-double cross-checks, analytic audit, status JSON, and the *Kazamibeau Riemann Finite-Band Supplement* (PDF and LaTeX) |
| `provenance/` | Level-4 recomputation and interval-certification scripts (`*.py`), original audit manifests, and the original full-record LaTeX sources |
| `frontier/` | Supplementary later-stage tables (heat-flow parameter map, critical wall cells, Herglotz witnesses and others). These support follow-on questions and are not part of the finite-height theorem |
| `DATA_DICTIONARY.md` | Column definitions for the tables |
| `CONTINUITY_LOCK_PUBLIC_COMPLETE.md` | What is settled and what is left open for public continuation |
| `PACKAGE_SHA256.csv` | SHA-256 checksums from the original Zenodo package |

**Not included:** `frontier/KAZAMIBEAU_FULL_STRIP_TRANSVERSE_POSITIVITY_REFINED_COVER.csv` (about 95 MB, over GitHub's 50 MB limit for comfortable hosting). It is in the Zenodo package at [10.5281/zenodo.22088542](https://doi.org/10.5281/zenodo.22088542).

## Reproduce

The scripts in `provenance/` need Python 3 with `mpmath` and `numpy`. The main paper is in **[one-framework-research/spectral-kazamibeau](https://github.com/stephanieonweller-stack/one-framework-research/tree/main/spectral-kazamibeau)**.

## License

Data, reports and papers: CC BY 4.0. Code: MIT. See [`LICENSE.md`](LICENSE.md).
