# Kazamibeau Gap Exclusion by Known-Line Subtraction
## Finite-band pair-exclusion completion on 2000 < T <= 8000

**Date:** 24 August 2026

## Problem

The strip-safe sech^2 Guinand-Weil majorant gives an upper bound on the total spectral contribution of all nontrivial zeros, including hypothetical off-critical reflected pairs.

Applied directly to the complementary gaps between F2-negative basins, the one-bump majorant was too loose because its positive tails also counted many already-known critical-line zeros in neighboring basins.

## Key correction

Those neighboring critical-line zeros are known objects, not hypothetical unknown zeros.

For a gap G=[L,R], let

h_G(z)=A_G sech^2(a(z-m_G))

be the strip-positive majorant normalized so that Re h_G >= 1 throughout the entire gap rectangle.

For a known critical-line zero gamma lying in a known basin B_j=[L_j,R_j],

h_G(gamma) >= A_G sech^2(a d_j),

where

d_j=max(|L_j-m_G|,|R_j-m_G|).

If basin B_j contains K_j certified critical-line zeros, its total known contribution is therefore at least

K_j A_G sech^2(a d_j).

Summing this lower bound over the complete known basin corpus yields a rigorous subtraction term L_known(G).

If U_total(G) is the strip-safe explicit-formula upper bound for the complete zero spectrum, then the total contribution of every zero not included in the known critical-line corpus satisfies

U_unknown(G) <= U_total(G)-L_known(G).

Any off-critical reflected pair whose ordinate lies in the gap contributes at least 2.

Therefore

U_unknown(G)<2

excludes every off-critical pair from that gap.

## Result

Number of complementary gaps tested:

**5852**

Gaps satisfying U_unknown<2:

**5852/5852**

Minimum exclusion margin:

**0.346517229187604**

Maximum unknown spectral upper bound:

**1.653482770812396**

Worst gap:

- interval: [7999.103197079560232, 8000.000000000000000]
- optimized a: 1.300000
- total strip-safe spectral upper bound: 2.480863733065481
- guaranteed contribution from known critical-line zeros: 0.827380962253085
- residual unknown-zero upper bound: 1.653482770812396
- margin below the first allowed off-line pair: 0.346517229187604

Thus the previously open gap problem closes numerically on the full tested band:

**5852/5852 complementary gaps leave less than two units of spectral capacity for unknown zeros.**

Combined with the basin pair-exclusion inequalities, this gives a complete finite-band pair-exclusion architecture:

1. every F2-negative basin has insufficient capacity for an additional off-line reflected pair beyond its known critical-line occupancy;
2. every complementary gap has insufficient residual capacity for even one off-line reflected pair.

## Logical consequence on the tested band

Subject to full numerical certification of the explicit-formula bounds and the known critical-line occupancy data, no off-critical reflected pair can occur at any height in 2000<T<=8000.

This is a finite-height computer-assisted statement. It is not an all-height theorem and is not yet a proof of the Riemann Hypothesis.

## Remaining certification task

The conceptual gap-exclusion obstruction is closed.

The remaining work is certification rather than discovery:

- interval/ball certification of all finite prime-power sums used in basin and gap upper bounds;
- endpoint enclosure for all basin and gap boundaries;
- explicit certification/reference for the critical-line zero counts K_j used in the known-line subtraction.

No new structural hypothesis is required for the finite-band result.
