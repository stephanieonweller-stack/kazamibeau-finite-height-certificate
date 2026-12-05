# Kazamibeau Finite-Band Analytic Audit
## Independent line-by-line audit of the strip-safe pair-exclusion mechanism

**Audit date:** 24 August 2026

## Verdict

**Analytic architecture: PASS, with one publication-critical caveat.**

The Guinand-Weil normalization, Fourier coefficient, strip-positivity argument, prime-power tail bound, pole bound, archimedean envelope, and known-line subtraction all check out algebraically.

**Numerical formal-certification status: NOT YET COMPLETE in the strict interval-arithmetic sense.**

The current package interval-certifies the 20 weakest basin sums and 20 weakest gap sums and independently recomputes all remaining cases in extended precision with a large 1e-8 guard. That is strong numerical evidence, but it is not logically equivalent to interval/ball certification of every transcendental finite sum. The phrase “fully rigorous computer-assisted theorem” should therefore wait until all finite sums are enclosed by a rigorous interval/ball library, or an a priori certified floating-error theorem is supplied.

## 1. Guinand-Weil normalization — PASS

For an admissible test function h analytic in |Im z| <= 1/2+epsilon and decaying faster than 1/|z|^(1+delta), the unconditional zeta explicit formula is

sum_rho h((rho-1/2)/i)
=
h(i/2)+h(-i/2)
+
(1/(2pi)) integral h(u) Re psi(1/4+iu/2) du
-
(log pi)/(2pi) * hhat(0)
-
(1/(2pi)) sum_(n>=2) Lambda(n)/sqrt(n)
[ hhat(log n/(2pi)) + hhat(-log n/(2pi)) ].

The shifted sech^2 test is not even, but its even part gives the same full zero sum because the nontrivial zeros occur with conjugate/functional-equation symmetries. Equivalently one may use the standard non-even form above directly.

For

h_B(t)=A sech^2(a(t-m)),

with Fourier convention hhat(v)=integral h(t)e^(-2pi i t v)dt,

hhat(v)
=
A e^(-2pi i m v)
(2 pi^2 v/a^2)/sinh(pi^2 v/a).

At v=log n/(2pi), substitution into the explicit formula gives exactly the implemented arithmetic term

P_B
=
(A/a^2)
sum_(n>=2)
Lambda(n) log n / sqrt(n)
cos(m log n)
/sinh(pi log n/(2a)),

with spectral side

Arch_B + Pole_B - P_B.

**No missing factor of 2 or pi was found.**

## 2. Admissibility of sech^2 test — PASS

The poles of sech^2(a(z-m)) occur at

Im(z-m)=pi(1/2+k)/a.

For every parameter used in the basin/gap work, a<=1.3<pi/2, so the nearest poles satisfy

pi/(2a)>1/2.

Hence the test is analytic on a strip strictly wider than the required |Im z|<=1/2. Along horizontal lines inside that strip it decays exponentially, stronger than the polynomial decay required by Guinand-Weil.

## 3. Strip positivity — PASS

Writing X=a(x-m), Y=ay,

Re sech^2(X+iY)
=
[cosh^2(X)cos^2(Y)-sinh^2(X)sin^2(Y)]
/
[sinh^2(X)+cos^2(Y)]^2.

For |y|<=1/2 and a<pi/2, |Y|<pi/4. Therefore

cosh^2(X)cos^2(Y)-sinh^2(X)sin^2(Y)
=
cos^2(Y)+sinh^2(X)cos(2Y)
>0.

Thus Re h(z)>0 throughout the full critical-strip displacement, without RH.

For fixed |x-m|<=w, the real part decreases with |x-m|; as a function of |y| its only interior critical point is a maximum, so the rectangle minimum occurs at |x-m|=w and y=0 or |y|=1/2. The implemented normalization A=1/mu therefore guarantees

Re h(z)>=1

throughout the target rectangle.

An off-line reflected pair at one ordinate contributes at least 2.

## 4. Pole term — PASS

The exact pole contribution is

h(i/2)+h(-i/2)=2 Re h(i/2).

Using

|cosh(-am+ia/2)|^2
=
sinh^2(am)+cos^2(a/2)
>=sinh^2(am),

gives

|h(i/2)+h(-i/2)|
<=
2A/sinh^2(am),

which is the implemented positive upper bound.

## 5. Prime-power tail — PASS

The Fourier denominator supplies

1/sinh(c log n),  c=pi/(2a).

Since a<pi/2,

s=1/2+c>1,

so the prime-power series is absolutely convergent.

For n>P,

1/sinh(c log n)
=
2 n^(-c)/(1-n^(-2c))
<=
2 n^(-c)/(1-P^(-2c)).

With Lambda(n)<=log n, the omitted absolute tail is bounded by

(2A/a^2)/(1-P^(-2c))
sum_(n>P) (log n)^2 n^(-s),

and the positive decreasing sum is bounded by its first term plus the exact integral. The implemented closed form for that integral is correct.

## 6. Archimedean envelope — PASS

DLMF 5.11.2 gives

psi(z)=log z - 1/(2z) - 1/(12z^2) + R(z),

after retaining the k=1 Bernoulli term. The first neglected term has magnitude 1/(120|z|^4), and DLMF 5.11(ii) gives the complex remainder factor sec^5(arg(z)/2). For z=1/4+it/2, |arg z|<=pi/2, so sec^5(arg z/2)<=sqrt(2)^5.

The implemented logarithmic bound is globally valid:

sqrt(t^2+1/4)
<= |t|+1/2
<= m+1/2+|t-m|,

hence

log(sqrt(t^2+1/4)/(2pi))
<=
log((m+1/2)/(2pi))
+
|t-m|/(m+1/2).

The exact sech^2 identities

integral h = 2A/a,

integral |t-m|h = 2A log(2)/a^2

give the implemented log contribution.

On t>=m/2, the correction terms are bounded by

2/m + 4/(3m^2) + 256 C4/m^4,

where C4=sqrt(2)^5/120.

On t<m/2, the global |z|>=1/4 bound is used with the exact left-tail mass

A/a [1-tanh(am/2)].

The code slightly overcounts this tail rather than undercounting it, so the direction is safe.

As an independent numerical sanity check, direct digamma quadrature was run on the 20 weakest basin cases. In all 20, the analytic envelope remained above the direct integral. The smallest observed envelope surplus was

**0.000118101971889**.

This is a sanity check, not the proof; the proof is the inequality chain above.

## 7. Known-line subtraction in gaps — PASS

For a gap-centered real-line test,

h_G(x)=A sech^2(a(x-m_G))

is positive and decreases with |x-m_G|.

If a witnessed critical-line zero lies anywhere in a basin [L_j,R_j], then

h_G(gamma)
>=
A sech^2(a d_j),

d_j=max(|L_j-m_G|,|R_j-m_G|).

Multiplying by the number of disjoint Hardy-Z sign-change witnesses in that basin gives a rigorous lower bound for the contribution of those known line zeros.

Subtracting that lower bound from a rigorous upper bound for the full spectral sum leaves an upper bound for every unaccounted zero contribution. Additional unlisted line zeros only make the residual smaller relative to the possibility of an off-line pair, so completeness of the line-zero witness set is not required.

## 8. Hardy-Z witnesses — PASS as lower-bound witnesses

A sign change of the real Hardy Z-function across a bracket certifies at least one zero on Re(s)=1/2 in that bracket. The 6,313 brackets are disjoint and their endpoint signs were re-evaluated at arbitrary precision.

Therefore they certify at least 6,313 distinct line zeros. The argument uses them only as witnessed lower-bound occupancy, which is logically sufficient for pair exclusion.

## 9. Logical pair-exclusion implication — PASS

For a basin with K witnessed line zeros, if an off-line zero occurs at a height in the basin, functional-equation/conjugation symmetry forces a second off-line zero at the same height. Since the K witnessed line zeros and the off-line pair are distinct, the strip-positive spectral sum would be at least K+2.

Thus a certified upper bound

U_B<K+2

excludes every off-line pair in that basin.

For a gap, after subtracting guaranteed contributions of witnessed line zeros, any off-line pair in the gap would contribute at least 2. Therefore residual upper bound <2 excludes it.

Basins and complementary gaps partition the frozen height band, so both families together exclude an off-line pair at every ordinate in the band.

## 10. Publication-critical caveat

The analytic derivation now passes this audit.

The **remaining rigor issue is numerical enclosure**, not analytic normalization:

- 20 weakest basin finite sums: interval enclosed.
- 20 weakest gap finite sums: interval enclosed.
- all remaining sums: independently recomputed in long double, but not rigorously interval enclosed.
- the added 1e-8 global guard is conservative empirically, but it is not itself a theorem about libm transcendental rounding.

Therefore the strongest defensible wording today is:

> The analytic pair-exclusion inequality is correct, and every one of the 5,851 basin and 5,852 gap inequalities passes numerically with large margins; the weakest cases survive interval arithmetic. A complete computer-assisted proof certificate still requires rigorous enclosure of all remaining finite transcendental sums (or a certified forward-error bound for them).

Do **not** yet write “fully rigorous finite-height theorem” unless that last numerical-enclosure step is completed.

No all-height RH claim is made.
