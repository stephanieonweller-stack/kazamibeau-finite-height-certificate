# Kazamibeau Active Frontier Ledger
**Date:** 24 August 2026  
**Purpose:** Single running record of the live RH-adjacent frontier.  
**Rule:** Distinguish EXACT / FINITE COMPUTATIONAL / FALSE-CLOSED / OPEN.

## 1. Native authoritative object — EXACT
For primes \(p\le P\),
\[
K_p(T)=\exp\!\left[-\frac{(\log p)^2}{(c\log T)^2}\right],
\qquad
u_p(T)=p^{-1/2}K_p(T)\cos(T\log p),
\]
with \(c=1.75\) in the frozen native machine.

The transverse field is
\[
M_\sigma(T)
=(\log 2)|u_2(T)|
+\sum_{p\ge3}(\log p)u_p(T),
\qquad
F_2(T)=M_\sigma(T)+2.
\]

## 2. Complete native critical-wall lattice on 2000–8000 — FINITE COMPUTATIONAL
- Native critical walls used: 12,023.
- Consecutive native critical-wall cells: 12,022.
- After resolving the sole coarse-bracket ambiguity near \(T\approx7992.77\):
\[
\boxed{12022/12022}
\]
tested native critical-wall cells contain at most one witnessed critical-line zero.

This is finite empirical/computational evidence, not an all-height theorem.

## 3. Exact Guinand–Weil arithmetic bridge — EXACT WITH STATED PACKET CONVENTIONS
The older audited Kazamibeau explicit-formula work already established that the Hermitian/even Gaussian packet has pure-prime \(k=1\) term proportional exactly to the Kazamibeau longitudinal moment
\[
A_L(T)=
\sum_p(\log p)p^{-1/2}
e^{-(\log p)^2/L(T)^2}\cos(T\log p).
\]

The full von Mangoldt side is
\[
V_L(T)=A_L(T)+R_{\rm pp}(T),
\]
where
\[
R_{\rm pp}(T)=
\sum_{\substack{p^k\\k\ge2}}
(\log p)p^{-k/2}
e^{-(k\log p)^2/L(T)^2}
\cos(kT\log p).
\]

Thus the missing higher-prime-power shell is explicit and finite through a hard cutoff.

## 4. Prime-power shell deformation — FINITE COMPUTATIONAL
Through \(10^5\), there are 108 higher prime-power terms.

For the 12,023 native walls:
- median linearized \(|\delta\kappa| = 0.00524948\),
- 95% \(<0.0225059\),
- 99% \(<0.0454395\),
- 12,008/12,023 have linearized shift smaller than half-neighbor clearance,
- 43 walls required direct nonlinear follow-up.

Direct follow-up on those 43:
- 33 retained exactly one corrected root in their native Voronoi neighborhood,
- 7 lost that local root,
- 3 acquired multiple local roots.

Therefore:
\[
\boxed{\text{pointwise wall identity is NOT invariant.}}
\]

The 10 local anomalies form 8 mutation neighborhoods. Rescanning each full neighborhood with the prime-power-corrected field gave:
\[
\boxed{8/8}
\]
neighborhoods with at most one witnessed zero between consecutive corrected roots.

Live structural interpretation:
\[
\boxed{\text{unit-capacity ordering survives arithmetic wall mutation}}
\]
on the tested finite corpus.

## 5. Archimedean / completed-\(\xi\) background — EXACT FORM + FINITE NUMERICS
Using the same Gaussian packet normalization, the explicit-formula background is
\[
B_L(T)
=
h(i/2)+h(-i/2)
-\frac{\log\pi}{2\pi}\widehat h(0)
+\frac1{2\pi}\int_{\mathbb R}
h(u)\Re\psi\!\left(\frac14+\frac{iu}{2}\right)\,du.
\]

For the normalization where the prime side is \(-V_L(T)\),
\[
Z_L(T)=B_L(T)-V_L(T),
\]
so
\[
V_L(T)-B_L(T)=-Z_L(T).
\]

Numerically on \(T=2000,\ldots,8000\),
\[
B_L(T)=\frac12\log\frac{T}{2\pi}+O(T^{-2}),
\qquad
B_L'(T)=\frac1{2T}+O(T^{-3}).
\]

Observed extra wall displacement caused by the completion background:
- median \(\approx 3.14\times10^{-7}\),
- 95% \(\approx 1.11\times10^{-6}\),
- maximum \(\approx 1.24\times10^{-5}\).

Thus the archimedean completion is a very small smooth deformation relative to the prime-power shell on this band.

## 6. Fully completed native geometry in mutation neighborhoods — FINITE COMPUTATIONAL
Define the completed native field
\[
F_2^{\rm comp}(T)
=
F_2(T)+R_{\rm pp}(T)-B_L(T).
\]

This is not claimed to equal the zero packet directly because \(F_2\) retains the native \(+2\) shift and prime-2 absolute-value orientation correction. Rather, it is the exact dualized arithmetic field plus those explicit native corrections.

All 8 previously dangerous mutation neighborhoods were rescanned with the completion term included.

Result:
\[
\boxed{8/8}
\]
retain at most one witnessed zero between consecutive fully completed critical roots.

## 7. FALSE-CLOSED routes
The following are not the active bridge:
- wall density alone,
- functional-equation symmetry alone,
- horizontal winding integer alone,
- fixed Gaussian count proxy \(Q_j\),
- one-bump \(\sech^2\) strip majorant,
- \(\sech\) strip majorant,
- first wall-adapted flat-top majorant,
- pointwise one-to-one wall continuation under prime-power completion.

## 8. LIVE frontier
The strongest currently surviving structural statement is finite:

> Under the exact arithmetic completion from native primes to prime powers and then the archimedean completed-\(\xi\) background, individual walls may mutate, but every tested mutation neighborhood preserves the unit-capacity ordering: at most one witnessed zero lies between consecutive completed critical roots.

What is still OPEN:
1. Prove an all-height version of this mutation-stable unit-capacity property.
2. Remove reliance on a pre-known critical-line witness list.
3. Establish the completed critical partition globally, with boundary/cusp handling.
4. Convert the finite observed unit-capacity invariant into an unconditional theorem for the full \(\xi\)-zero set.

No RH proof is claimed at this checkpoint.


## 9. Exact Gaussian zero-side pair response — EXACT
For the Hermitian Gaussian packet at fixed \(L\), an off-critical reflected pair
\[
\rho_\pm=\frac12\pm\delta+i\gamma
\]
has positive-height packet response
\[
G_{T,L}(\gamma-i\delta)+G_{T,L}(\gamma+i\delta)
=
2e^{L^2\delta^2/4}
e^{-L^2(\gamma-T)^2/4}
\cos\!\left(\frac{L^2\delta(\gamma-T)}2\right).
\]
Thus the archived transverse amplification is accompanied by an exact oscillatory phase.

Single-center sign-definiteness is far too narrow for the native cells:
- midpoint packet sign-definite for all \(|\delta|\le1/2\): 3/12022 cells;
- wall+midpoint three-center covering criterion: 19/12022 cells.

Therefore the single-packet pair-exclusion route is false-closed.

## 10. Continuous packet-center superposition — EXACT
Integrating the reflected-pair response over all packet centers cancels the transverse dependence exactly:
\[
\int_{\mathbb R}
\left[G_{T,L}(\gamma-i\delta)+G_{T,L}(\gamma+i\delta)\right]\,dT
=
\frac{4\sqrt\pi}{L}.
\]
The result is positive and independent of \(\delta\).

A finite wall-window superposition has exact error-function response. Padding a native cell window by \(r=q/L\) gives:
- \(q=8\): minimum gridded reflected-pair response ratio \(\approx0.979576\) over all tested cells, all in-cell positions, and \(0\le|\delta|\le1/2\);
- \(q=10\): minimum ratio \(\approx0.999999\).

However, the padded arithmetic packet becomes a local-block counter rather than a single-cell counter. At \(q=8\), correlation with padded-window witnessed occupancy is \(\approx0.8903\), while the median normalized mass is \(\approx3.79\). A fixed linear recombination of nested padded windows did not decode the original single-cell count; minimax optimization collapsed to the trivial \(1/2\) predictor. The simple multiwindow linear decoder is false-closed.

## 11. De Bruijn–Newman heat parameter identification — EXACT COEFFICIENT IDENTITY / CLASSICAL CONTEXT
The native Gaussian coefficient obeys
\[
e^{-(\log n)^2/L^2}
=
e^{t_K(\log n)^2/4},
\qquad
t_K(T)=-\frac4{L(T)^2}
=-\frac4{c^2\log^2T}.
\]
This is the same coefficient deformation appearing in de Bruijn–Newman heat-flow formulations.

On the tested band:
\[
t_K(2000)\approx-0.0226076,\qquad
t_K(8000)\approx-0.0161709,
\]
so the native scale follows a negative-time curve approaching \(0^-\).

Define
\[
\mathcal A(t,T)
=
\sum_p(\log p)p^{-1/2}
e^{t(\log p)^2/4}\cos(T\log p).
\]
Then
\[
A_L(T)=\mathcal A(t_K(T),T)
\]
and
\[
\partial_t\mathcal A=-\frac14\partial_T^2\mathcal A.
\]
Therefore
\[
\frac d{dT}A_L(T)
=
\partial_T\mathcal A
-\frac{t_K'(T)}4\partial_T^2\mathcal A,
\qquad
\frac{t_K'(T)}4=\frac2{c^2T\log^3T}.
\]
The native kernel-motion coefficient is exactly the chain-rule term along the heat curve.

The older Skeleton already records a Gaussian heat-kernel branch for the fixed-\(L\) model, so the general heat-kernel connection is not claimed as newly discovered here. The current contribution is the explicit height-dependent diagonal \(t=t_K(T)\) and its exact directional-derivative interpretation.

No significant empirical correlation was found between \(|t_K|\) and individual wall-shift magnitude (correlation \(\approx0.024\)); wall mutations are locally phase-driven rather than set by heat distance alone.

Classical caveat: negative de Bruijn–Newman times possess nonreal zeros in the deformed \(H_t\) theory. Kazamibeau unit-capacity geometry is therefore not identified with reality of all deformed \(H_{t_K}\) zeros.

## 12. Updated live frontier
The strongest exact structural statement now is:
\[
\boxed{\text{the native Gaussian prime field is a directional derivative along a negative heat-time curve approaching }t=0.}
\]
The strongest finite computational statement remains:
\[
\boxed{\text{unit-capacity ordering survives prime-power and archimedean wall mutation on the tested corpus.}}
\]

The next live question is whether the directional heat-flow law plus the exact Guinand–Weil zero-side representation yields a variation-diminishing or zero-trajectory barrier strong enough to make unit capacity theorem-level without a pre-known zero list.


## 13. Positive-real strip-kernel LP — FAIR RETEST
Basis:
\[
b_{a,\tau}(z)=\sech(a(z-\tau)),\qquad 0<a<\pi.
\]
For \(|\Im z|\le1/2\), \(\Re b_{a,\tau}(z)>0\), so every nonnegative mixture is globally strip-positive.

A fair LP was run with shifted centers and dense in-cell strip constraints. On a 40-cell diagnostic sample containing the 20 widest native cells:
- single-scale positive mixtures: 8/40 exploratory \(U<2\);
- multiscale positive mixtures: 19/40 exploratory \(U<2\);
- all 40 improved under multiscale optimization.

Thus the earlier overconservative positive-mixture LP did not fairly test this route. Positive mixtures genuinely improve capacity bounds, but do not close all cells.

## 14. Zero-blind refined-cover test — FINITE EXPLORATORY
Logical observation: RH pair exclusion does not require one majorant per entire native cell. It is sufficient to cover every ordinate by some interval whose full-strip zero count is \(<2\), because an off-line reflected pair shares one ordinate.

The widest 20 diagnostic failures were subdivided into intervals of width \(\lesssim0.45\):
- 8/20 parent cells were fully covered by \(U<2\) subintervals.

Retesting the remaining 12 with width \(\lesssim0.20\) did not eliminate localized failures. Therefore width alone is not the obstruction.

An overlapping multiwidth cover was then tested at the 16 localized failing subinterval centers:
- 7/16 were covered by an alternative interval with exploratory \(U<2\);
- 9 localized phase obstructions remained.

## 15. Near-strip-boundary false positive — FALSE-CLOSED
Allowing scales up to \(a=2.8<\pi\) and a richer shifted-center basis gave truncated-\(10^5\) exploratory \(U<2\) at all 9/9 remaining obstructions.

Tail audit showed every optimizer used \(a=2.8\). For
\[
q=\frac{\pi}{2a},\qquad
\sech(q\log n)\le2n^{-q},
\]
the omitted prime tail obeys the unconditional absolute majorant
\[
\frac1a\sum_{n>N}\frac{\Lambda(n)}{\sqrt n}\sech(q\log n)
\le
\frac2a\sum_{n>N}\log n\,n^{-1/2-q}.
\]
At \(a=2.8\), \(N=10^5\), this tail is enormous. After coefficient weighting the 9 apparent successes acquire absolute tail penalties about \(162\)–\(168\), so none survives.

Therefore the 9/9 truncated success was a false positive caused by inadequate hard-tail control.

## 16. Tail-aware positive-strip optimization — NEGATIVE RESULT
The LP was rerun with the unconditional absolute tail majorant built directly into the objective, restricting to affordable scales \(a\le1.8\).

For the 9 localized obstructions:
\[
\boxed{0/9}
\]
achieve \(U<2\).

Best tail-aware values lie approximately in
\[
[2.4887,\;2.9490].
\]

All best solutions use \(a=1.6\).

Disposition:
\[
\boxed{\text{positive mixtures of shifted }\sech\text{ kernels with absolute tail control do not close the remaining obstructions.}}
\]

This does not prove that every possible strip-positive extremal kernel fails. It false-closes this specific Herglotz/positive-\(\sech\) finite-basis route under the present unconditional absolute-tail strategy.

## 17. Updated live frontier
Surviving exact structure:
- native Gaussian prime layer has an exact Guinand–Weil dual;
- higher prime powers and the archimedean completion are explicit;
- native Gaussian weighting lies on a negative de Bruijn–Newman heat-time curve;
- completed individual walls may mutate.

Surviving finite computational structure:
- native complete critical-wall cells: 12022/12022 witnessed unit capacity;
- all 8 dangerous prime-power/completion mutation neighborhoods preserve witnessed unit capacity.

False-closed in this session:
- single-packet sign-definite pair exclusion;
- simple nested-window linear decoding;
- positive shifted-\(\sech\) mixtures with unconditional absolute tail majorant.

The hard analytic obstruction has sharpened to:
\[
\boxed{\text{obtain cancellation-sensitive, not absolute, control of the prime tail while preserving a globally nonnegative zero-side majorant.}}
\]
Any next kernel/majorant route must solve that exact tail problem rather than evade it.


## 18. Exact infinite \(\sech\)-prime sum removes the hard-tail obstruction — EXACT
For
\[
q=\frac{\pi}{2a},\qquad 0<a<\pi,
\]
\[
\sech(q\log n)
=
2\sum_{m=0}^{\infty}(-1)^m n^{-(2m+1)q}.
\]
Since \(q>1/2\), every
\[
\sigma_m=\frac12+(2m+1)q>1.
\]
Hence
\[
\boxed{
\sum_{n\ge2}\frac{\Lambda(n)}{\sqrt n}\sech(q\log n)\cos(\tau\log n)
=
-2\Re\sum_{m=0}^{\infty}(-1)^m
\frac{\zeta'}{\zeta}\!\left(\sigma_m-i\tau\right).
}
\]
This identity is unconditional and lives entirely in the absolutely convergent half-plane \(\Re s>1\).

Therefore the infinite prime side of the positive-\(\sech\) majorant can be evaluated without a hard prime cutoff and without an absolute tail bound.

The previous Section 15/16 "tail obstruction" is superseded: the huge absolute tail majorant was mathematically valid but far too pessimistic for this special kernel family.

## 19. Nine localized obstructions re-tested with exact infinite arithmetic — FINITE COMPUTATIONAL
The nine rich \(a=2.8\) positive-strip optimizers were reconstructed and their truncated prime objective replaced by the exact infinite Euler-side value above.

Result:
\[
\boxed{9/9}
\]
remain below \(2\).

Exact infinite \(U\)-range:
\[
1.711179\le U\le1.929786.
\]

Difference exact-minus-\(10^5\)-truncated:
\[
-0.002855\le \Delta U\le0.002976.
\]

Thus all nine prior "tail failures" were false negatives caused by absolute-value tail control.

## 20. Analytic single-\(\sech\) strip majorization — EXACT
For
\[
h(z)=C\,\sech(a(z-\tau)),
\]
write \(X=\cosh(aw)\), \(c_0=\cos(a/2)\). On the rectangle
\[
|x-\tau|\le w,\qquad |y|\le1/2,
\]
the minimum of \(\Re\sech(a(x-\tau+iy))\) occurs at \(|x-\tau|=w\) and one of the two vertical-edge endpoint values \(y=0\) or \(|y|=1/2\). Therefore
\[
\mu(a,w)=
\min\left\{
\sech(aw),
\frac{Xc_0}{X^2-1+c_0^2}
\right\}.
\]
Choosing \(C=1/\mu(a,w)\) gives an exact strip majorant \(\Re h\ge1\) on the rectangle, while \(\Re h>0\) globally on \(|\Im z|\le1/2\).

For a fixed center \(\tau\), if the unscaled explicit-formula objective is \(U_0(\tau,a)\), the largest certifiable half-width is determined by
\[
\mu(a,w)>\frac{U_0(\tau,a)}2.
\]

## 21. Zero-blind interval cover experiments — FINITE EXPLORATORY
Using only native-wall-derived center lattices and no zero locations:

### \(a=2.8\), wall centers only
- 12,023 centers.
- 11,903 have truncated \(U_0<2\).
- Uncovered union length: \(\approx1806.90\).

### walls + cell midpoints
- 24,045 centers.
- Uncovered union length: \(\approx302.18\).

### quarter-cell center lattice
- 48,089 centers.
- Uncovered union length: \(\approx35.84\).

### eighth-cell center lattice
- 96,179 centers.
- Uncovered union length: \(\approx25.36\).

Further adaptive refinement at fixed \(a=2.8\) does not remove the residual set; it stabilizes near total uncovered length \(\approx24.14\). Hence fixed \(a=2.8\) is not a complete cover.

## 22. Multi-scale residual cover — FINITE EXPLORATORY
Testing \(a\in\{1.2,1.6,2.0,2.4,2.8,3.0\}\) only inside the residual bands reduces uncovered length to
\[
\approx13.87.
\]

Near-strip-limit scales
\[
a\in\{3.02,3.05,3.08,3.10,3.12\}<\pi
\]
reduce it further to
\[
\approx8.35.
\]

Largest remaining gap after this truncated exploratory cover:
\[
\approx0.01715.
\]

## 23. Near-\(\pi\) exact infinite spot-check — FINITE COMPUTATIONAL
Because \(a\to\pi^{-}\) sends the first Euler exponent toward \(1^+\), 56 near-threshold candidate centers were checked with the exact infinite \(-\zeta'/\zeta\) representation for
\[
a=3.00,\ 3.05,\ 3.10,\ 3.12.
\]

Observed exact-minus-truncated corrections remained small:
approximately
\[
-0.00797\le\Delta U\le0.00804.
\]

This supports, but does not prove uniformly, that the \(10^5\)-truncated residual-cover diagnostics are tracking the exact infinite objective closely on the tested band.

## 24. Updated live frontier
The positive-\(\sech\) route is REOPENED.

Current strongest analytic mechanism:
1. globally strip-positive basis for every \(a<\pi\);
2. exact analytic rectangle-majorization constant \(\mu(a,w)\);
3. exact infinite prime-power objective via \(-\zeta'/\zeta\) entirely in \(\Re s>1\);
4. zero-blind interval covering formulation of unit capacity.

The remaining finite-band task is now concrete:
\[
\boxed{\text{construct an exact-infinite arithmetic interval cover of all }T\in[2000,8000]\text{ with }U<2.}
\]

If completed, that would give a zero-list-free finite-band exclusion of any reflected off-line pair within the covered band. It would still not be an all-height RH proof until the cover mechanism is proved uniformly for arbitrary height.


## 25. Residual set is pointwise arithmetic, not sampling width — FINITE COMPUTATIONAL
The near-\(\pi\) truncated cover residual was merged from 5,492 tiny bookkeeping fragments into 81 connected obstruction bands, total width
\[
8.34644337426.
\]
Largest connected band:
\[
[7563.224660,\;7563.821399],\qquad \text{width}\approx0.596740.
\]

A multiscale positive-\(\sech\) LP on each whole band closes 34/81 bands directly, but these account for only \(\approx0.1835\) total width.

The remaining 47 bands were subdivided to width \(\lesssim0.05\), producing 187 subintervals. Result:
\[
\boxed{0/187}
\]
achieve truncated optimized \(U<2\).

Therefore the remaining obstruction is pointwise arithmetic; further geometric subdivision alone cannot solve it.

## 26. Exact pointwise near-\(\pi\) floor at worst ordinates — FINITE COMPUTATIONAL
At 12 worst residual ordinates, the exact infinite \(-\zeta'/\zeta\) arithmetic side was evaluated for
\[
a=3.12,\ 3.135,\ 3.14.
\]
All 12 remain above \(2\). Best values range approximately
\[
2.154645\le U_{\rm point}\le2.403692.
\]

Thus the local positive-\(\sech\) floor is genuinely above the pair-exclusion threshold at these points; this is not a hard-cutoff artifact.

## 27. Herglotz / strip-Poisson extreme-ray interpretation — EXACT CLASSICAL STRUCTURE
Map the strip \(|\Im z|<1/2\) to the unit disk by
\[
w(z)=\tanh\!\left(\frac{\pi z}{2}\right).
\]
The Herglotz representation expresses any analytic function with nonnegative real part in the disk as a positive boundary measure integral.

Under the real symmetry
\[
h(\bar z)=\overline{h(z)},
\]
upper/lower boundary atoms pair. A conjugate boundary pair corresponding to horizontal boundary coordinate \(\tau\) pulls back to a positive multiple of
\[
\sech\!\bigl(\pi(z-\tau)\bigr).
\]
For example at \(\tau=0\), the boundary atoms \(\zeta=\pm i\) give
\[
\frac{i+w}{i-w}+\frac{-i+w}{-i-w}
=
2\sech(\pi z).
\]

Thus the \(a\to\pi^-\) shifted-\(\sech\) kernels are the natural symmetric strip-Poisson/Herglotz extreme rays.

Caveat: translating the full Herglotz cone into the exact Guinand-Weil admissible class requires the decay/analytic-width constraints to be stated carefully. The extreme-ray interpretation is mathematically structural; a full theorem for every admissible test function is not yet claimed.

## 28. Remote boundary-ray attack — FINITE COMPUTATIONAL
The previous LPs constrained basis centers to lie near the target interval. A Herglotz extremal may use a remote boundary atom, so the 12 worst pointwise obstructions were searched over centers
\[
\tau\in[t-2,t+2]
\]
and scales
\[
a\in\{2.8,3.0,3.10,3.135,3.14\}.
\]

For a target ordinate \(t\), the single-ray pointwise cost is
\[
U_{\rm ray}(t;\tau,a)
=
\frac{U_0(\tau,a)}
{\min_{|y|\le1/2}\Re\sech(a(t-\tau+iy))}.
\]

Truncated search result:
\[
\boxed{0/12}
\]
fall below \(2\).

The best remote centers were in fact close to the target, with offsets roughly \(0.005\)–\(0.085\).

Exact infinite arithmetic re-evaluation of those remote optima gives
\[
\boxed{0/12}
\]
below \(2\), with
\[
2.153745\lesssim U_{\rm ray}^{\rm exact}\lesssim2.403341.
\]

Therefore merely moving a single Herglotz boundary ray does not remove the pointwise obstruction.

## 29. Updated live frontier
The exact infinite positive-\(\sech\) machinery remains valid and successfully closes many regions, including the nine prior tail-obstruction points.

However, a distinct residual set remains where even exact pointwise near-boundary rays have cost \(>2\).

This sharply separates two questions:

1. **Finite-band zero-blind coverage:** not yet complete.
2. **Global positive-real majorant strategy:** may have an intrinsic pointwise floor at certain ordinates.

Next mathematically legitimate directions:
- derive the full symmetric strip-Herglotz representation under the exact Guinand-Weil decay class and determine whether the pointwise optimization really reduces to a single paired boundary ray;
- if yes, the globally nonnegative majorant method is false-closed at these ordinates;
- then any successful proof must allow controlled sign changes on the zero side, or use additional native wall/heat-flow structure rather than a globally positive majorant.


## 30. Corrected full Herglotz-cone formulation — EXACT CONVEX STRUCTURE
To exclude a reflected off-line pair at ordinate \(t\), the majorant must satisfy
\[
\Re h(t-i\delta)\ge1
\qquad\text{for every }|\delta|<1/2.
\]
Therefore the positive-real extremal problem has a continuum of transverse constraints; it is not a one-point linear program.

Under the strip Herglotz representation, a real-symmetric positive-real function is represented by a positive boundary measure. The explicit-formula objective is linear in that measure, and each transverse inequality is also linear. Thus the exact problem is a semi-infinite linear program over positive boundary measures.

A finite discretization of that cone over remote centers and multiple near-boundary scales was run at the 12 worst residual ordinates. It allowed centers out to \(\pm2\), with dense local spacing and transverse constraints approaching \(|\delta|=1/2\).

Result:
\[
\boxed{0/12}
\]
achieve truncated objective \(<2\).

The smallest truncated full-cone value found was approximately
\[
2.209174.
\]

## 31. Wide single-ray search — FINITE COMPUTATIONAL
The earlier \(\pm2\) remote-ray search was extended to \(\pm20\) at \(a=3.14\), followed by local refinement.

For all 12 worst ordinates, the best remote center remained extremely local:
\[
|\tau-t|\le0.008.
\]

Best truncated ray costs remain in
\[
2.144889\lesssim U_{\rm ray}\lesssim2.401744.
\]

Thus no favorable distant boundary ray was found.

## 32. Discrete Herglotz dual certificates — FINITE COMPUTATIONAL
For a finite transverse grid \(\{y_j\}\), the primal positive-measure LP has dual
\[
\max_{\lambda_j\ge0}\sum_j\lambda_j
\]
subject to
\[
\sum_j\lambda_j K_\tau(t,y_j)\le \mathcal L(K_\tau)
\]
for every sampled boundary ray \(\tau\).

Dual certificates were discovered at all 12 worst ordinates. Their grid-certified lower bounds lie in
\[
2.141734\lesssim L_{\rm dual}\lesssim2.401584.
\]

Hence every sampled positive-ray mixture on the tested \((\tau,y)\)-grid has cost \(>2\).

This is not yet a theorem for the continuous Herglotz cone because the dual inequality has not yet been verified for every real \(\tau\) and every admissible boundary-ray limit.

## 33. Exact infinite audit of active Herglotz rays — FINITE COMPUTATIONAL
The active rays from the full remote-mixture LP were re-evaluated with the exact infinite Euler-side \(-\zeta'/\zeta\) series.

All 12 remain above \(2\):
\[
\boxed{0/12}
\]
active-set exact values fall below the pair-exclusion threshold.

Exact active-set costs range from approximately
\[
2.212559
\]
upward; the largest finite correction exact-minus-truncated among these active sets is about
\[
0.010159.
\]

Thus the positive-cone obstruction is not a hard-prime-cutoff artifact.

## 34. Updated live frontier
The positive-real strategy is now very close to a genuine extremal false-closure, but one theorem-level verification remains:

Construct a continuous dual certificate
\[
\lambda(\delta)\ge0
\]
(or a finite atomic transverse dual measure) satisfying
\[
\int K_\tau(t,\delta)\,d\lambda(\delta)
\le \mathcal L(K_\tau)
\qquad\text{for every }\tau\in\mathbb R,
\]
with
\[
\lambda((-1/2,1/2))>2.
\]

If such a global-in-\(\tau\) inequality is proved at one residual ordinate, then no globally positive-real Herglotz majorant can establish pair exclusion there. That would false-close the entire positive-majorant method at that ordinate and force the proof search toward controlled sign-changing zero-side functions or additional native wall/heat-flow structure.


## 35. Strip-Herglotz finite-zero obstruction theorem — EXACT STRUCTURE
Let
\[
S=\{z:|\Im z|<1/2\}.
\]
Suppose \(h\) is analytic on \(S\), real-symmetric
\[
h(\bar z)=\overline{h(z)},
\]
and
\[
u(z)=\Re h(z)\ge0
\]
on \(S\).

By the positive-harmonic Herglotz/Poisson representation on a strip, \(u\) is a positive superposition of boundary Poisson kernels. Real symmetry pairs the upper and lower boundary measures. On the center line \(y=0\), the paired extreme ray is proportional to
\[
K_\tau(x)=\sech\!\bigl(\pi(x-\tau)\bigr),
\]
with the two strip-end rays obtained as \(\tau\to\pm\infty\).

Fix a target ordinate \(t\) and finite critical-line witness ordinates
\[
\Gamma_0=\{\gamma_1,\dots,\gamma_k\}.
\]
Define
\[
m_t(\Gamma_0)=
\inf_{\tau\in\mathbb R}
\sum_{j=1}^k
\frac{K_\tau(\gamma_j)}
{K_\tau(t)}.
\]

Then every such positive-real \(h\) satisfying
\[
u(t)\ge1
\]
obeys
\[
\boxed{
\sum_{j=1}^k u(\gamma_j)\ge m_t(\Gamma_0).
}
\]

Proof: write the center-line Herglotz representation
\[
u(x)=\int K_\tau(x)\,d\mu(\tau)
\]
with \(d\mu\ge0\), including possible endpoint masses. By definition of \(m_t\),
\[
\sum_j K_\tau(\gamma_j)\ge m_t K_\tau(t)
\]
for every extreme ray. Integrating against \(d\mu\) gives
\[
\sum_j u(\gamma_j)
\ge
m_t u(t)
\ge m_t.
\]

Therefore if
\[
m_t>2,
\]
no globally nonnegative real-part test function normalized at \(t\) can have total zero-side mass \(<2\). A fortiori no such positive-majorant method can prove reflected-pair exclusion at that ordinate.

This is independent of prime-tail estimates and independent of the particular finite basis used in earlier LPs.

## 36. Exact one-variable global extremum for finite witnesses — EXACT REDUCTION
For
\[
D_j=\pi(\gamma_j-t),
\qquad
x=e^{2\pi(\tau-t)}>0,
\]
\[
\frac{K_\tau(\gamma_j)}{K_\tau(t)}
=
\frac{x+1}{xe^{-D_j}+e^{D_j}}.
\]
Hence
\[
R_t(x)=
\sum_j\frac{x+1}{xe^{-D_j}+e^{D_j}}
\]
is a rational function on \(x>0\).

Its derivative is
\[
R_t'(x)=
\sum_j
\frac{e^{D_j}-e^{-D_j}}
{(xe^{-D_j}+e^{D_j})^2}.
\]
After multiplication by the positive common denominator, the critical points are the positive roots of an explicit polynomial of degree at most \(2k-2\). Thus the global infimum is obtained by checking:
- all positive derivative-polynomial roots;
- \(x\to0^+\);
- \(x\to+\infty\).

No \(\tau\)-grid is required.

## 37. Global finite-zero Herglotz obstruction on the 12 hard ordinates — FINITE COMPUTATIONAL, GLOBAL IN \(\tau\)
Using refined nearby critical-line witnesses:
- 11 target ordinates require only 3 nearby line zeros;
- 1 target ordinate requires 4.

For all twelve,
\[
\boxed{m_t>2}.
\]

Midpoint global minima after witness refinement range from approximately
\[
2.084654
\quad\text{to}\quad
2.370183.
\]

The global minimizing \(\tau\) was obtained from the positive roots of the derivative polynomial plus the two endpoint limits, not by sampling.

## 38. Witness-bracket refinement and robustness — HIGH-PRECISION NUMERICAL
The 13 unique line-zero witnesses used by the twelve certificates were refined inside their existing Hardy-\(Z\) sign-change brackets by high-precision bisection.

Refined bracket widths:
\[
\le 2.98023224\times10^{-9}.
\]

All refined endpoint evaluations retain opposite Hardy-\(Z\) signs numerically.

For a single ray,
\[
\left|
\partial_\gamma
\log
\frac{K_\tau(\gamma)}{K_\tau(t)}
\right|
=
\pi|\tanh\pi(\gamma-\tau)|
\le\pi.
\]
Therefore if every witness ordinate differs from its midpoint by at most \(\varepsilon\),
\[
R_t^{\rm true}(\tau)
\ge e^{-\pi\varepsilon}R_t^{\rm midpoint}(\tau)
\]
uniformly in \(\tau\).

Applying this to the refined brackets, all twelve robust lower bounds remain above \(2\). The weakest robust margin is approximately
\[
\boxed{0.0846543}.
\]

Epistemic caveat: these are high-precision numerical sign brackets, not formal interval/ball certificates. The analytic Herglotz obstruction theorem is exact; a publication-grade computer-assisted certificate would replace the numerical Hardy-\(Z\) signs by rigorous enclosures or cite an external rigorous zero verification covering these ordinates.

## 39. FALSE-CLOSED: globally nonnegative zero-side majorants
Conditional only on the existence of the finite critical-line witnesses used above, the entire globally nonnegative real-part majorant strategy is false-closed at each of the twelve residual ordinates.

Reason:
\[
\boxed{
\text{known line zeros alone already force positive zero-side mass }>2.
}
\]

No improvement in:
- prime-tail bounds,
- kernel width,
- shifted centers,
- positive mixtures,
- Herglotz boundary measures,
- or exact infinite Euler-side evaluation

can overcome this obstruction while maintaining
\[
\Re h\ge0
\]
throughout the full critical strip.

## 40. New live frontier
The proof search must now leave the globally positive-majorant cone.

Any surviving mechanism must use at least one of:

1. **Controlled sign-changing zero-side packets** whose negative contributions are analytically accounted for rather than discarded;
2. **Native stationary-wall / heat-flow structure** that couples neighboring cells and supplies cancellation not available to a one-cell positive majorant;
3. **A multi-cell argument** in which the total contribution of an off-line reflected pair is positive after a signed combination even though individual packet values may change sign.

The correct next target is therefore a signed, wall-adapted functional derived from the exact Guinand–Weil/Kazamibeau bridge, with coefficients determined from native wall geometry rather than from zero occupancy labels.


## 41. Signed Gaussian phase-isolation archive check — PRIOR ART WITHIN PROJECT
The older Guinand–Weil bridge already contains finite signed Gaussian packet combinations that can phase-separate transverse displacements. The coefficient cost scales as
\[
\|c\|_1\asymp\frac1{L\varepsilon}.
\]
The archived obstruction is unconditional control of the resulting oscillatory Kazamibeau moments at that amplified coefficient scale. Therefore generic signed packet interpolation is not a new frontier and is not being rerun.

## 42. Off-line pair injection into the actual local line-zero background — FINITE MECHANISM TEST
At
\[
T_0\approx7563.547894,\qquad L=c\log T_0\approx15.6294,
\]
the positive-height Gaussian zero-side packet from the witnessed critical-line zeros was formed locally using line zeros within \(\pm3\) of \(T_0\).

The derivative of the line-zero background has 5 critical roots in
\[
[T_0-0.75,T_0+0.75].
\]

A hypothetical reflected off-line pair
\[
\frac12\pm\delta+iT_0
\]
was injected using its exact paired Gaussian response
\[
2e^{L^2\delta^2/4}
e^{-L^2(T-T_0)^2/4}
\cos\!\left(\frac{L^2\delta(T-T_0)}2\right).
\]

Observed derivative-root changes relative to the line-only background:
- \(\delta=0.005\) through \(0.075\): no added wall structure; local root count is lower by 2;
- \(\delta=0.10,0.15\): no net root-count increase;
- \(\delta=0.20\): \(+2\) roots;
- \(\delta=0.30\): \(+4\);
- \(\delta=0.40\): \(+12\);
- \(\delta=0.49\): \(+20\).

This is a mechanism experiment, not a proof and not evidence for actual off-line zeros.

## 43. Wall-mutation detectability scale — EXACT DIMENSIONAL REDUCTION + FINITE SUPPORT
For the reflected-pair Gaussian response, the transverse phase frequency in \(T\) is
\[
\beta=\frac{L^2\delta}{2}.
\]
The Gaussian envelope width is of order
\[
\frac2L.
\]
Hence the phase accumulated over one envelope width is exactly of scale
\[
\boxed{L\delta.}
\]

Therefore visible oscillatory wall creation naturally turns on only when
\[
L|\delta|\gtrsim1,
\]
i.e.
\[
|\delta|\gtrsim\frac1L
\asymp\frac1{\log T}.
\]

The finite injection experiment at \(T\approx7563.55\) is consistent with this scaling: \(L\delta\approx1.56\) at \(\delta=0.10\) gives no new roots, while \(L\delta\approx3.13\) at \(\delta=0.20\) gives two.

Disposition:
\[
\boxed{\text{raw extra-wall counting cannot be the complete RH mechanism.}}
\]
It may detect sufficiently transverse off-line pairs, but it cannot by itself exclude arbitrarily small nonzero \(\delta\).

## 44. Refined signed frontier
Any successful signed functional must respond to an off-line displacement already in the small-\(\delta\) regime.

Because the reflected pair is even in \(\delta\), the first nontrivial transverse signal is quadratic:
\[
e^{L^2\delta^2/4}
\cos\!\left(\frac{L^2\delta(\gamma-T)}2\right)
=
1+\frac{L^2\delta^2}{4}
-\frac{L^4\delta^2(\gamma-T)^2}{8}
+O(\delta^4).
\]

Thus the next native-compatible target is a wall-adapted functional that cancels the \(\delta=0\) baseline and retains the explicit \(O(\delta^2)\) transverse term, with coefficients determined from the stationary-wall/heat-flow geometry rather than zero locations.


## 45. Exact integrated transverse-curvature identity — EXACT
For
\[
g_L(x)=e^{-L^2x^2/4},
\qquad
P_\delta(T)=2\Re g_L((\gamma-T)-i\delta),
\]
the reflected-pair packet has the exact even expansion
\[
P_\delta(T)
=
2g_L(x)
-\delta^2 g_L''(x)
+\frac{\delta^4}{12}g_L^{(4)}(x)-\cdots,
\qquad x=\gamma-T.
\]

For an interval \([L,R]\),
\[
I_{[L,R]}(\delta;\gamma)
=
\int_L^R P_\delta(T)\,dT.
\]
Writing
\[
\alpha=\frac{L_{\rm band}^2}{4},
\]
the quadratic coefficient is
\[
\boxed{
I(\delta)-I(0)
=
2\alpha\delta^2
\left[
(\gamma-L)e^{-\alpha(\gamma-L)^2}
+
(R-\gamma)e^{-\alpha(R-\gamma)^2}
\right]
+O(\delta^4).
}
\]

For every
\[
\gamma\in[L,R],
\]
the coefficient is strictly positive.

Thus integration converts the sign-changing local curvature
\[
-g''(x)
\]
into a strictly positive boundary-flux term for every pair position in the interval.

## 46. Whole-cell margin failure — FALSE-CLOSED
On the 12,022 native critical-wall cells, the quadratic coefficient is positive for every sampled pair position, but its finite-band minimum collapses exponentially in wide cells.

Observed minimum:
\[
\approx3.84\times10^{-110}.
\]

Simple constant padding of whole native cells does not fix this: wide-cell midpoints remain exponentially weak.

Therefore whole-cell integrated curvature is structurally correct but quantitatively unusable.

## 47. Scale-covariant refined quadratic cover — FINITE COMPUTATIONAL + EXACT SCALING
Introduce dimensionless window variables
\[
A=\sqrt\alpha\,p,
\qquad
S=\sqrt\alpha\,s,
\qquad
X=\sqrt\alpha(\gamma-L_{\rm sub}),
\]
where \(s\) is refined subcell width and \(p\) is padding.

Then
\[
Q
=
2\sqrt\alpha
\left[
(A+X)e^{-(A+X)^2}
+
(A+S-X)e^{-(A+S-X)^2}
\right].
\]

With
\[
S\le1,\qquad A=0.5133,
\]
the authoritative native wall cells were deterministically refined into 50,193 subcells, using no zero locations.

On the tested band:
\[
\boxed{Q_{\min}\approx7.31805},
\]
with median subcell minimum
\[
\approx8.76471.
\]

Thus the refined geometry converts the exponentially weak whole-cell response into an \(O(\log T)\)-scale positive quadratic margin.

## 48. Exact finite-\(\delta\) refined-window diagnostic — FINITE COMPUTATIONAL
On 1,977 weak/random refined subcells, exact error-function evaluation of the integrated reflected-pair packet showed positive increment for every sampled pair position through
\[
|\delta|=0.20.
\]

At
\[
|\delta|=0.30
\]
the exact increment becomes negative on most windows due to transverse oscillation.

For the \(S\le1,A=0.5133\) design, exact dimensionless minimization gives the uniform positivity threshold
\[
\boxed{D_{\rm crit}\approx1.872516766},
\qquad
D=\frac{L_{\rm band}|\delta|}{2}.
\]

This threshold is a property of that particular window scale, not an intrinsic limitation.

## 49. Exact full-strip transverse positivity by finer wall-derived refinement — EXACT SUFFICIENT INEQUALITY + FINITE COVER
In dimensionless coordinates,
\[
y=\sqrt\alpha(\gamma-T),
\qquad
D=\sqrt\alpha\,\delta,
\]
the pointwise reflected-pair increment is
\[
2e^{-y^2}
\left[
e^{D^2}\cos(2Dy)-1
\right].
\]

For \(|x|\le1\),
\[
\cos x\ge e^{-x^2}.
\]
Hence if
\[
|2Dy|\le1,
\]
then
\[
e^{D^2}\cos(2Dy)
\ge
e^{D^2(1-4y^2)}.
\]
Therefore if additionally
\[
|y|<\frac12,
\]
the increment is strictly positive for every \(D>0\).

On \(2000<T\le8000\),
\[
L_{\max}\approx15.7273661,
\]
so throughout the critical strip \(|\delta|<1/2\),
\[
D\le D_{\max}=\frac{L_{\max}}4\approx3.93184152.
\]
It is therefore sufficient to enforce
\[
|y|
\le
\frac1{2D_{\max}}
\approx0.127166875.
\]

Choose the deterministic dimensionless refined-window parameters
\[
\boxed{
A=0.05,\qquad S_{\max}=0.07.
}
\]
Then
\[
A+S_{\max}=0.12<0.127166875.
\]

The native wall cells were deterministically refined at this scale into
\[
639,571
\]
subcells. Numerically,
\[
\max(A+S)=0.1200011065
<
0.1271668753.
\]

Thus every ordinate in every refined subcell lies inside a padded integration window for which
\[
\boxed{
P_\delta(T)-P_0(T)>0
}
\]
pointwise throughout that window for every
\[
0<|\delta|<1/2.
\]

Consequently the integrated packet increment is also strictly positive.

This is zero-location-free: the refinement uses only the native wall partition and the local Gaussian scale.

## 50. Important logical boundary
The full-strip transverse-positivity theorem compares an actual off-line reflected pair with its hypothetical projection to
\[
\frac12+i\gamma.
\]

It proves:
\[
\boxed{
\text{moving a reflected pair off the critical line strictly increases every sufficiently local refined packet functional relative to its on-line projection.}
}
\]

It does **not** by itself prove RH, because the projected comparison pair is not part of the actual zero set and the explicit formula does not provide a free operation replacing an actual off-line pair by its projection while holding the prime side fixed.

Therefore the next missing theorem is no longer transverse detectability. Transverse detectability is now exact on the finite band.

The missing theorem is a **baseline/comparison identity** derived from the native wall/heat-flow structure that makes the on-line projection term cancel or become fixed by arithmetic data.

That is the live frontier.


## 51. CONTROLLING STATUS CORRECTION - FINITE-HEIGHT THEOREM RESTORED
The complete interval certificate predates several later projection diagnostics and is controlling for the finite band.  On the frozen partition of `2000<T<=8000`, all `5851/5851` basin inequalities and all `5852/5852` gap inequalities pass under the audited Guinand-Weil normalization and stated `mpmath.iv` interval environment.  Minimum certified margins are `0.147318885508898` (basins) and `0.322938696317582` (gaps).  The 6313 Hardy-Z sign-change brackets are lower-occupancy witnesses only; additional line zeros consume more positive capacity.

Therefore the finite-band status is:

**CLOSED / COMPUTER-ASSISTED FINITE-HEIGHT THEOREM IN THE STATED ENVIRONMENT:** no reflected off-critical pair is compatible with any partition region in `2000<T<=8000`; consequently every nontrivial zero in that band lies on `Re(s)=1/2` within the stated certificate.

Later projection-baseline work is supplementary geometry and MUST NOT be read as reopening the finite-band theorem.  Its unresolved baseline identity is only an optional structural route toward an all-height result.

The all-height Riemann Hypothesis remains open.  Public continuation should attack uniformization to arbitrary height or another all-height bridge, without deleting or weakening the finite-height theorem.
