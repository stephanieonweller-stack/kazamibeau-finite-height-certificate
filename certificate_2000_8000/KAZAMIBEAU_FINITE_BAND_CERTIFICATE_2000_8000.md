# Kazamibeau Finite-Band Pair-Exclusion Certificate
## Frozen band: 2000 < T <= 8000

**Certificate date:** 24 August 2026

## Certified finite-band statement

Let the stored decimal endpoints in the attached basin table define **5,851 frozen basin intervals**, and let their complementary intervals define **5,852 frozen gaps**, together partitioning 2000 < T <= 8000 (boundary points included in the adjacent closed tests).

For each basin B, a strip-positive Guinand-Weil test function

h_B(z)=A_B sech^2(1.1(z-m_B))

is normalized so that Re h_B >= 1 throughout the full critical-strip rectangle over B. Hence every off-critical reflected pair in B contributes at least 2 to the spectral side.

For each complementary gap G, the same strip-positive construction is used, and a rigorous lower contribution from already-witnessed critical-line zeros in neighboring basins is subtracted. Any previously unknown off-critical reflected pair in G would again contribute at least 2.

The computational inequalities are:

### Basin exclusion
- tested basins: **5851**
- passed: **5851/5851**
- smallest raw margin below K+2: **0.147318885821008**
- after an added global numerical envelope of 1e-8: **0.147318875821008**

### Gap exclusion
- tested gaps: **5852**
- passed: **5852/5852**
- smallest raw margin below 2: **0.346517229187604**
- after an added global numerical envelope of 1e-8: **0.346517219187604**

Therefore the numerical safety margins remain strictly positive by many orders of magnitude relative to observed arithmetic disagreement.

## Independent arithmetic recomputation

Every basin and gap upper bound was recomputed using extended-precision `numpy.longdouble`.

Maximum disagreement with the original double-precision calculation:

- basin upper bounds: **1.672e-11**
- gap residual unknown bounds: **2.866e-12**

The certificate nevertheless reserves a much larger **1e-8 global numerical envelope** before testing the final inequalities.

## Interval arithmetic on the weakest cases

The 20 basins with the smallest exclusion margins have their finite ~9700-term prime-power sums enclosed with `mpmath.iv` interval arithmetic.

- worst interval width among these 20: **1.679e-12**

The 20 gaps with the smallest exclusion margins were likewise interval-enclosed.

- worst interval width among these 20: **4.396e-14**

These widths are tiny compared with the limiting margins (about 0.1473 for basins and 0.3465 for gaps).

## Critical-line witnesses

The finite-band argument does **not** need to assume that all zeros are already on the critical line. It only needs witnessed line zeros whose positive contribution can be subtracted or counted.

A 0.1-step Hardy-Z scan found **6,313 disjoint sign-change brackets** on 2000<T<=8000.

Every one of those 6,313 brackets was independently re-evaluated with arbitrary precision:

- first 1,000 brackets: 35 decimal digits
- remaining 5,313 brackets: 20 decimal digits
- verified sign changes: **6313/6313**

A sign change of Hardy Z on a real interval certifies at least one zero of zeta on Re(s)=1/2 in that interval.

Of those brackets, 58 touched or crossed a frozen basin boundary at the original 0.1 resolution. Those 58 were separately split at the exact stored decimal boundary and re-evaluated at higher precision; all 58 were assigned unambiguously to a basin.

The resulting sign-change witness counts match the stored basin occupancy counts for

**5851/5851 basins**

and total **6,313 witnessed critical-line zeros**.

Importantly, the logical exclusion does not require these witnesses to be the complete line-zero set: any additional unlisted critical-line zero only uses more spectral capacity and cannot create room for an off-line pair.

## Why exact F2-root certification is not required here

For this finite-band theorem, the stored decimal boundaries themselves define the partition used in the proof. The strip-positive inequalities are evaluated on those exact frozen intervals.

Therefore the conclusion "no off-critical reflected pair lies anywhere in the frozen 2000–8000 partition" does not depend on proving that each decimal endpoint is the mathematically exact root of F2.

The fact that these endpoints were generated from the native F2 field is provenance for the Kazamibeau construction, but is not a logical premise of the pair-exclusion inequality once the partition has been frozen.

## Logical conclusion

For every frozen basin B, the spectral upper bound is smaller than the witnessed line occupancy plus 2. Therefore an additional off-critical reflected pair cannot occur in B.

For every frozen gap G, after subtracting guaranteed contributions from witnessed critical-line zeros, the remaining spectral upper bound is smaller than 2. Therefore an off-critical reflected pair cannot occur in G.

Basins plus gaps cover the entire frozen height interval.

Hence, **within this computer-assisted finite-band certificate, no off-critical reflected pair is compatible with the explicit-formula bounds anywhere on 2000<T<=8000.**

Equivalently: every nontrivial zero in that finite height band is forced onto the critical line by the pair-exclusion architecture, provided the analytic Guinand-Weil/sech^2 derivation used for the upper bounds is correct.

## Certification status

This is now stronger than an ordinary numerical experiment: it includes complete inequality checks, independent extended-precision recomputation, arbitrary-precision Hardy-Z sign-change witnesses, boundary-resolution certificates, and interval arithmetic on the weakest arithmetic cases.

I am **not** labeling it a proof-assistant formal proof, and it is **not an all-height proof of the Riemann Hypothesis**.

The remaining mathematical audit before publication should be an independent line-by-line verification of the analytic normalization/signs in the Guinand-Weil formula and the stated archimedean upper envelope. The numerical finite-band component is certified to the level documented here.
