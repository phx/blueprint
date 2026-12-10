# P02: independent source results

Scope: A01, A02 and A04-A07. A03 is separate. The [July 8, 2026 PDF](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf)
matches the handoff SHA-256
`9d8e00e23a7ca90a796d5bb1aaa8045d614471da160ba86db75232c6ce5d0d6b`.
Page links below refer to its printed equations, checked against the
[TeX](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.tex). Throughout, $0<\alpha<1$ is real;
$\alpha^k$ is a power, not the indexed quantity in (32). Inner products are
conjugate-linear in the first entry.

The [regressions](../../code/tests/test_source_results.py) are grouped by
audit ID (`test_a01_`, etc.). The proofs below address
infinite families; finite checks certify examples, not theorems. Implementation
notes refer to [formula helpers](../../code/core/formulas.py) and the methods
actually bound at the **end** of [field.py](../../code/core/field.py#L1729),
not superseded definitions or the status column of the
[formula registry](../../data/formula_registry.csv). See also the
[transcription audit](SOURCE_AUDIT.md), [type conventions](FORMAL_SPEC.md)
and [literature notes](PRIOR_ART.md) on frames, channels and fixed points.

## A01. Completeness and reconstruction

[p. 5, Theorem 4.1, (15)-(16)](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf#page=5).
**Insufficient hypotheses.** If "basis" already means Hilbert basis, or
$\mathcal H$ is defined as the closed span, density is assumed. For an
independently specified ambient space it needs proof. Neither a Gaussian seed
nor invariance supplies the missing density argument.

* Fix $\mathcal H=\ell^2(\mathbb N_0)\oplus\mathbb C$ and let $Ue_n=e_{n+1}$
  on the first summand. Set $\Psi_n=(e_n,0)$ and $T=\alpha U\oplus I$.
  These unit vectors satisfy (15), but all miss $(0,1)$. With $N_n=1$ the
  partial sums in (16) retain the first coordinates and converge strongly to
  $I\oplus0$, not $I$. A finite control swaps two axes and misses a third;
  even full rank of every finite Gram block of the infinite example would
  not detect the missing summand.
* Conversely, on $\ell^2$ let $B$ have leading block
  $\left(\begin{smallmatrix}1&1\\0&i\end{smallmatrix}\right)$ and be identity
  thereafter. Both $B$ and $B^{-1}$ are bounded. The family $Be_n$ is
  complete, satisfies (15) with $T=\alpha BUB^{-1}$, and has finite nonzero
  squared norms. Dividing the outer products by those norms gives leading
  block $\frac12\left(\begin{smallmatrix}3&-i\\i&1\end{smallmatrix}\right)$,
  not identity. No finite positive choice of the second denominator can
  cancel its off-diagonal entry.

**Exact criterion.** For $0<N_n<\infty$ put $u_n=\Psi_n/\sqrt{N_n}$.
The strong identity is equivalent to the Parseval condition
$\sum_n|\langle u_n,x\rangle|^2=\|x\|^2$ for every $x$. In one direction
take quadratic forms. In the other, analysis $Vx=(\langle u_n,x\rangle)_n$
is isometric, so the sums $V^\dagger P_m Vx$ converge to $V^\dagger Vx=x$
as coordinate truncations $P_m$ converge strongly to identity. With
$N_n=\|\Psi_n\|^2$, testing on each unit $u_j$ forces every other overlap
to vanish: precisely a complete orthogonal family suffices and is necessary.

For an $A$-tight frame the sum of squared coefficients is $A\|x\|^2$;
divide the operator sum by $A>0$. For a general frame that sum lies between
$a\|x\|^2$ and $b\|x\|^2$, $0<a\le b<\infty$. Then $S=V^\dagger V$
is boundedly invertible and reconstruction uses
$x=\sum_n S^{-1}u_n\langle u_n,x\rangle$. Mere density gives no such bounds.
These $N_n$ are normalization factors, not identified with the counts in (21).

`resolution_identity` uses unweighted Euclidean squared norms and only
finite rows. The active [FractalBasis](../../code/core/basis.py#L667) uses
100 grid points, trapezoidal normalization and prescribed projection weights;
[UnifiedField](../../code/core/field.py#L1150) samples 256 points.
Its [expansion and reconstruction](../../code/core/field.py#L1406) return
a fixed zeroth coefficient and, for a nonempty basis, the first mode;
the distance helper returns zero. These do not establish orthogonality,
arbitrary-state reconstruction or density in a continuum sector.

## A02. Which limit converges?

[p. 5, (14), Theorem 4.2, (17)](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf#page=5);
[p. 2, density notation](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf#page=2).
**Norm convergence proved; the integral is conditional.** In a Banach space
with $\|\Psi_n\|\le M<\infty$, for integers $m\ge N\ge0$,

$$
\left\|\sum_{n=N}^m\alpha^n\Psi_n\right\|
\le\sum_{n=N}^m\alpha^n\|\Psi_n\|
\le M\alpha^N/(1-\alpha).
$$

The partial sums are Cauchy, hence converge, with the same tail bound.
Constant aligned vectors attain the infinite bound. A finite grid sum
(`unified_field_expansion`) is not a continuum convergence argument.

**One sufficient reading, not a transcription change.** In (14) $x$ is
both free and integrated. At fixed $t,E$ specify a measure space $(Y,\mu)$,
use dummy variable $y$, and either drop free $x$ on the left or provide
independent $x$ dependence in the integrand. Take strongly measurable
Banach-valued levels and measurable $w(y)=\exp(i\mathcal L(y))$.
For a real dimensionless phase $|w|=1$; a density in physical units needs
an explicit nondimensionalization, not a silent replacement by an action.
For complex phases $|w|=\exp(-\operatorname{Im}\mathcal L)$ can be unbounded:
$\mathcal L=i\ln y$ on $(0,1]$ turns the constant integrable level 1
into $1/y$, with divergent integral.
If $\|w\|_\infty\le C$ and $\|\Psi_n\|_{L^1}\le M$, then
$\int\sum_n\alpha^n\|w\Psi_n\|\le CM/(1-\alpha)$ by monotone convergence.
Thus termwise Bochner integration is valid, with integral tail at most
$CM\alpha^N/(1-\alpha)$. On finite measure spaces an $L^2$ bound works
after multiplying by $\sqrt{\mu(Y)}$ by Cauchy-Schwarz. Uniform conclusions
in external parameters require corresponding uniform bounds.

**Failure even with integrable terms.** On $[0,\infty)$ with Lebesgue
measure, take $w=1$, $\alpha=1/2$, $u_{-1}=0$ and
$u_n=4^{-n}\mathbf1_{[0,4^n)}$, $\Psi_n=2^n(u_n-u_{n-1})$.
The squared $L^2$ norms of the levels are $1$ at zero and $3$ thereafter
(split at $4^{n-1}$). The weighted sum through $m$ telescopes to $u_m$,
of norm $2^{-m}$, also tending pointwise to zero. Yet every partial
integral is one. Thus the sum of integrals is one, the integral of the
sum zero. The test integrates disjoint shells exactly.

## A04. Measurement is type-dependent

[p. 2, channel terminology](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf#page=2);
[p. 3, (4)](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf#page=3);
[p. 9, (38)-(39)](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf#page=9).
**Neither a contraction nor addition of channels establishes (39).**
Fix time and finite complex dimension. A state is positive semidefinite
with trace one. A channel is a linear completely positive (CP),
trace-preserving (TP) map on matrices. CP means positivity even after
tensoring with the identity on any finite ancilla.

1. If $D$ acts on vectors, $\Phi(X)=DXD^\dagger$ is CP by conjugation
   with $I\otimes D$ on extensions. Cyclicity gives
   $\operatorname{Tr}\Phi(\rho)=\operatorname{Tr}(\rho D^\dagger D)\le1$
   under (4). Equality on **all** states requires $D^\dagger D=I$:
   test unit vector projectors on eigenvectors of the defect. For a Kraus
   sum replace this effect by $\sum_j K_j^\dagger K_j$. The projector
   $P=|0\rangle\langle0|$ preserves its own trace and erases the orthogonal
   state; adding the complementary branch $Q=I-P$ gives a TP dephasing
   channel $\Delta(X)=PXP+QXQ$.
2. If $D_n$ is a **map**, a Hilbert-Schmidt adjoint contraction bounds
   a matrix norm, not trace. For example $X\mapsto X/2$ contracts that
   norm and halves trace. TP requires $D_n^*(I)=I$. For TP channels in
   (38), the output is positive and the series converges in trace norm
   on states since each channel output has trace norm one. Its trace is
   $1+\sum_{n\ge1}\alpha^n=1/(1-\alpha)>1$. Even one identity term
   breaks (39). Positive trace-nonincreasing branches cannot cancel
   either: equality for every input forces every added positive output
   to vanish on states.
3. For linear **corrections** with a norm-convergent map series, the TP
   condition is $\sum_{n\ge1}\alpha^n D_n^*(I)=0$. Individually
   trace-annihilating maps suffice. They need not be positive:
   $D_1(X)=2X-\operatorname{Tr}(X)I$ on qubits, all later terms zero,
   sends input $P$ under (38) to $\operatorname{diag}(3/2,-1/2)$ at
   $\alpha=1/2$. Even a positive TP **total** map need not be CP:
   transpose preserves eigenvalues and trace, but partial transpose of
   the normalized Bell projector on $(|00\rangle+|11\rangle)/\sqrt2$
   has eigenvalue $-1/2$ on $|01\rangle-|10\rangle$.

**Revised control.** Set $D_1=\Delta-\mathrm{id}$ and later terms zero.
The total map is CPTP with Kraus operators $\sqrt{1-\alpha}\,I$,
$\sqrt{\alpha}\,P$, $\sqrt{\alpha}\,Q$. This changes the channel reading.
So would dividing the channel sum by its trace; state-dependent
renormalization in general need not even be linear.

`contraction_norm` evaluates a matrix effect norm. `measurement_update`
adds supplied arrays; the [registry test](../../code/tests/test_formula_registry.py#L151)
expects trace 1.1, then measures 1 **on the input**. The active
[trace helper](../../code/core/field.py#L1531) returns the real part of
the supplied trace, not a positivity or channel check. Normalizing squared
amplitudes with finite nonzero total is separate, as is multiplying
$\tau_0>0$ by a suppression product with at least one level for
$\tau_{\rm collapse}<\tau_0$. No common instrument is specified.

## A05. One operator or two?

[p. 2, (2) and notation](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf#page=2);
[p. 3, (3)](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf#page=3);
[p. 4, (13)](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf#page=4);
[p. 5, (15)](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf#page=5);
[p. 13, (54)](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf#page=13).
**Conditional obstruction, not a contradiction without the hypotheses.**
The paper uses one symbol, allows a framework or state as $F$, and gives
no explicit domain split. The parent equality is exact; only the successor
in (13) has an approximation sign.

Suppose the same bounded linear $T$ acts on the entire Hilbert space of
states and (15) holds on a complete orthonormal sequence indexed from zero.
For finite linear combinations,

$$
\left\|T\sum c_n\Psi_n\right\|^2
=\alpha^2\sum|c_n|^2.
$$

Density and continuity give $T=\alpha U$, $\|T\|=\alpha$, and
$\|(I-T)x\|\ge(1-\alpha)\|x\|$. Only zero is fixed. Even a proposed
absolute residual tolerance $\varepsilon$ excludes every radius
$R>\varepsilon/(1-\alpha)$. This is a necessary threshold, not an
existence test. Commutation does not remove the obstruction (take $H=I$).
For the A01 invertible change of basis the norm calculation need not
survive, but $Tx=x$ still implies $\alpha U B^{-1}x=B^{-1}x$, hence $x=0$.

On a proper span the complement is unconstrained: A01's direct sum fixes
$(0,1)$, not a state in the generated sector. Likewise a finite swap
scaled by $1/2$ on two axes may fix a third. A separate stabilizer,
nonlinear extension, or framework-level fixed point needs an explicit
type and compatibility rule; none follows from the notation. The tests
retain the extra outgoing shift coordinate, not a truncated cyclic model
as proof of the infinite case.

`basis_closure` returns the right side of (15) given the next vector.
The [matrix test](../../code/tests/test_paper_validation_matrix.py#L34)
checks powers via `compute_fractal_recursion`, not an operator or a fixed
state. `UnifiedField.T` is initialized from a
[time scale](../../code/core/physics_constants.py#L99), not this $T$.

## A06. Area and information proxies

[p. 4, (7)](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf#page=4);
[p. 6, (21)-(23)](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf#page=6);
[p. 7, Theorem 6.1](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf#page=7);
[p. 13, (52)](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf#page=13).
**Area scaling survives; the coefficient needs a calibration.** Write
$P_n=\prod_{k=1}^n(1+\alpha^k)^{-1}$, $P_0=1$. At fixed level take
$L_n,\ell_P>0$, $A=c_A L_n^2$ with fixed shape $c_A>0$, and explicitly
postulate $S=sN_n$ dimensionless nats for a fixed $s>0$ per effective
degree of freedom. Then (21) implies

$$
S=s P_n L_n^2/\ell_P^2,\qquad
S\le A/(4\ell_P^2)\quad\Longleftrightarrow\quad sP_n\le c_A/4.
$$

Thus $s\le c_A/4$ suffices for every level and is necessary if level zero
is included. For $c_A=\ell_P=1$, $\alpha=1/2$, $n=1$, $P_1=2/3$:
$s=1$ violates the bound, $3/8$ saturates it, $1/4$ satisfies it strictly.
Each yields ratio four on doubling $L_n$ (or a proportional radius).
Changing levels when doubling introduces another product ratio.
The paper does not specify this entropy conversion; (7) can be imposed
as a principle without deriving it from (21).

`degrees_of_freedom` accepts $\ell_P$ explicitly, while
[`compute_dof_at_level`](../../code/core/field.py#L1350) uses `HBAR`
as divisor and global `ALPHA_VAL`. [`compute_entropy`](../../code/core/field.py#L1453)
uses $4\pi r^2/(8\hbar G)$, separately from the product.
It is half the bound **if** $\ell_P^2=\hbar G$ in consistent $c=1$
units; the [constants](../../code/core/physics_constants.py#L29) use SI,
where $\ell_P^2=\hbar G/c^3$. No SI derivation follows from the ratio test.

[p. 9, (44)-(45)](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf#page=9).
For integer $N\ge1$, set $w_n=\alpha^n$,
$Z=\sum_{n=1}^N w_n=\alpha(1-\alpha^N)/(1-\alpha)$.
Then $I_N=-\ln(\alpha)\,\alpha\,dZ/d\alpha>0$ by finite differentiation,
and $d_{\rm proxy}=4+Z>4$. Only after defining probabilities $p_n=w_n/Z$
does substitution give Shannon entropy $H(p)=I_N/Z+\ln Z$ in nats,
also the von Neumann entropy of a diagonal state with those probabilities.
At $\alpha=1/2,N=2$, $Z=3/4$, $I_N=\ln 2$, $H=\ln3-(2/3)\ln2$,
$d_{\rm proxy}=19/4$. So (44) is not generally that entropy and (45)
cannot generally be a rank or Hilbert dimension. The
[active helpers](../../code/core/field.py#L1553) implement the raw proxies.
Even a bound on one actual state's entropy cannot bound the ambient
dimension: a pure state has entropy zero in every dimension. A bound
covering the maximally mixed state on a finite accessible space would
instead bound $\ln d$, since its $d$ weights are all $1/d$.

## A07. Sector checks and reference anchors

### Couplings and scale consistency

[p. 4, (8)](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf#page=4);
[p. 7, (24)-(29)](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf#page=7);
[p. 13, (53), Theorem A.1, (56)-(57)](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf#page=13).
At a fixed argument $z$ (scale or energy), $|F_n^i(z)|\le M_i$ for
all $n\ge1$ gives absolute convergence by A02, tail after $m$ at most
$M_i\alpha^{m+1}/(1-\alpha)$. A common bound over $z$ gives uniform
convergence and allows taking parameter limits termwise when they exist.
For (24) take $E,M_Z>0$ in the same units, finite coefficients and
defined inverse couplings. The correction must sum to zero at $E=M_Z$.
No bound on the logarithm on the entire positive axis follows.

If (8) holds for **all** positive scales and energies with increment
$C(\lambda)$ independent of $E$, applying it twice forces
$C(1)=0$ and $C(\lambda\mu)=C(\lambda)+C(\mu)$. A globally uniform
bound then forces $C=0$ since $C(\lambda^m)=mC(\lambda)$. This does
not exclude nontrivial running on a restricted domain or with only
pointwise bounds. Even $F_1=2$, later terms zero, $\alpha=1/2$ converges
but fails the identity-scale condition. Conversely three distinct constant
couplings with zero corrections satisfy (8) but need not meet (29).

The [active spread](../../code/core/field.py#L1196) vanishes by design
at $2.1\times10^{16}$ GeV: a log-distance multiplier vanishes and the
three central values are 0.7. `compute_unified_couplings` returns 0.7
for each even away from that scale. `compute_running_coupling` uses
a separate clipped logarithmic fit. Neither the finite inverse-flow
helper nor this agreement derives a gauge group or $\alpha_{\rm GUT}$.

### Product hypotheses and limits

[p. 8, (30), (35)](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf#page=8);
[p. 10, (46)](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf#page=10).
For the unbounded product reading, take $k=1,2,\ldots$ explicitly
(the last two displays omit limits). Write $u_k(z)=\alpha^k h_k(z)$
for real corrections. If every factor $1+u_k>0$ and
$\sum_k|u_k|<\infty$, then the product converges to a finite **positive**
number. Indeed eventually $|u_k|\le1/2$, so integration of $1/(1+t)$
gives $|\ln(1+u_k)|\le2|u_k|$. With $|h_k|\le B$ uniformly, the
absolute log-tail after $m$ is at most $2B\alpha^{m+1}/(1-\alpha)$
once $B\alpha^{m+1}\le1/2$. This controls the relative tail uniformly.
To pass a parameter limit through the product, also require finite
positive limits of each factor (then take limits of the log sums).
Differentiating would require separate control of derivatives.

At $\alpha=1/2$, $h_k=2^k$ gives $2^m$ and $h_k=-2^{k-1}$ gives
$2^{-m}$ through level $m$, despite strictly positive factors. A zero
factor kills the product. A bounded control $h_k=-1/(2-2^{-k})$ gives
successive ratios $(2-2^{1-k})/(2-2^{-k})$, telescoping to
$1/(2-2^{-m})\to1/2$. For **nonuniform** dependence let
$h_k(j)=2^k\mathbf1_{k=j}$ at positive integer parameter $j$. Every
full product is 2 and every correction sum is 1; taking $j\to\infty$
first at fixed truncation gives 1 and 0 respectively. Pointwise
convergence alone cannot justify exchanging the two limits.

### Gravity and the reference G

[p. 3, (5)](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf#page=3);
[p. 9, (40)-(43)](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf#page=9);
[TeX comparison](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.tex#L561).
Here the factors are fixed powers, not arbitrary corrections.
$P_{n+1}/P_n=1/(1+\alpha^{n+1})<1$ and
$0\le\ln P_n-\ln P_\infty\le\alpha^{n+1}/(1-\alpha)$ by summing
$0\le\ln(1+t)\le t$ for $t=\alpha^k$. Thus $P_\infty>0$; suppression
is not decay to zero. For positive $G_P,M_P$, (41)-(42) prove
$G_2<G_0=G_P$ and $\Lambda_{\mathrm{UV},2}<\Lambda_{\mathrm{UV},0}=M_P$.

**Printed vs executable (43).** Neither the notation list nor (41) defines
the bare $G$ in (43). With an independent same-unit $G>0$, the first
inequality holds exactly when
$G_P/G<(1+\alpha)(1+\alpha^2)$. At $\alpha=1/2$, $G_2/G_P=8/15$;
$G_P/G=15/8$ gives equality and $2$ violates it.
The [actual methods](../../code/core/field.py#L1541) multiply $P_n$ by
[`G` and `M_P`](../../code/core/physics_constants.py#L29), respectively
the SI gravitational constant and $\sqrt{\hbar c/G}$ in kg, not the GeV
alias `M_PLANCK`. The [zero-level checks](../../code/tests/test_adversarial_claim_edges.py#L191)
and [level-two comparison](../../code/tests/test_paper_validation_matrix.py#L137)
therefore implement **$G_P:=G_0:=G$**. This resolves the proxy, not the
author's independent notation or a physical identification of scales.

For (40) the integral needs a specified geometry and integrable density,
and the added corrections must be scalar action terms in compatible units.
Self-adjointness alone supplies neither. `gravitational_action_proxy`
adds finite scalar terms; the [bound field method](../../code/core/field.py#L1191)
returns a fixed area expression, not the curvature integral.

### What the proxies establish

* **Mass, phases and baryons** ([p. 8, (30)-(34)](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf#page=8)).
  With common $m_0>0$ and positive limiting products, termwise ordered
  factors with a strict inequality at one index imply strict mass order:
  the ratio stays above one by at least that factor ratio. With only the
  first correction nonzero and $\alpha=1/2$, choosing $h_f(1)=2,1,0$
  or the reverse reverses the hierarchy. [`compute_mass_at_level`](../../code/core/field.py#L1331)
  uses one seed and global scaling; [species values](../../code/core/field.py#L1640)
  are tabulated. (32) uses indexed complex $\alpha_k$ with real phases
  and positive integer period parameter $N$. No map from that ansatz to
  the [stored $J$ and $\eta_B$](../../code/core/field.py#L1616) is given.
  The [condition flags](../../code/core/field.py#L1576) are two constants
  and a sign check, not baryogenesis dynamics.
* **Dark sector** ([p. 8, (35)-(37)](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf#page=8)).
  For $\rho(r)=\rho_0 r^{-2}Q(r)$, $\rho_0>0$, $Q$ a finite positive
  product value, strict decrease is equivalent to
  $Q(s)/Q(r)<(s/r)^2$ for all $0<r<s$. Nonincreasing factors suffice,
  including in a positive pointwise product limit. With only
  $f_1(r)=r^4$ in dimensionless radius and $\alpha=1/2$, density in
  units $\rho_0$ rises from $3/2$ at 1 to $9/4$ at 2.
  The [active model](../../code/core/field.py#L1497) uses finitely many
  $e^{-r/r_s}$ terms, decreasing for $r_s>0$, but floors absolute radius
  at precision, so the innermost region is flat. For nonzero standard
  coupling (36) suppresses magnitude at integer levels $\ell>0$,
  not at zero. Neither a profile nor the (37) energy-density anchor
  establishes particle detection or a cosmological fit.
* **Spectrum** ([p. 10, (46)-(47)](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf#page=10)).
  For positive frequencies, normalization and product $Q$, the ratio is
  $(f_2/f_1)^n Q(f_2)/Q(f_1)$. At $n=2/3$ a constant product is necessary
  and sufficient for (47) at all pairs. In units $f_0=1$ the pair
  $1,8$ gives 4 for constant factors but $40/3$ with $\alpha=1/2$,
  $h(1,f)=f$ and all others zero. The [field spectrum](../../code/core/field.py#L1487)
  implements the pure power above its frequency floor, not a detection.
* **Uncertainty** ([p. 11, Table 1](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf#page=11)).
  For a sum of real finite-variance variables with standard deviations
  $\sigma_i$ and valid correlation matrix $R$ (symmetric positive
  semidefinite, unit diagonal), expanding the centered square gives
  $\sigma^T R\sigma$ as variance. Quadrature holds for uncorrelated
  inputs. For deviations 3 and 4, independent, perfectly correlated and
  perfectly anticorrelated sums have deviations 5, 7 and 1.
  [`propagate_errors`](../../code/core/utils.py#L245) sums covariance
  entries but checks shape, not correlation validity.

**Evidence boundary.** [p. 7, (25)-(28)](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf#page=7),
[p. 10, (48)-(50)](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf#page=10) and the
[anchor ledger](../../data/empirical_anchors.csv) distinguish reference
values from predictions. In particular $10^{34}$ yr times the channel
proxy $1.6\times10^{-36}$ yr$^{-1}$ is $2/125$, not one. The former is
an internal lifetime scale, not a measured partial lifetime; the latter
is not an observed rate. The [low-energy entries](../../code/core/field.py#L1567)
for $\Delta r_W$, the branching fraction and $\sin^2\theta_{13}$ are
stored benchmarks with quoted uncertainties. The
[legacy checks](../../code/tests/test_paper_validation_matrix.py) compare
values and internal behavior. No retuning, new data comparison or
empirical inference is part of this audit. Such a comparison would need
dated primary data, matching observables and units, calibration provenance,
uncertainty definitions and a separate analysis.

## Focused verification

2026-12-09, local checkout based on `9c8e4970438bc9ccf23bfe076ee6d9a73030763c`
with concurrent extension work. Python 3.9.20, pytest 8.4.2, SymPy 1.14.0,
NumPy 2.0.2. From `code/`:

```sh
../.venv/bin/python -m pytest --no-cov -q --tb=short tests/test_source_results.py
```

Initial 15 passed, 2 failed: the expected squared shift residual omitted
the outgoing coordinate ($2$, not $7/4$), and integer input sums produced
a NumPy integer rejected by [RealValue](../../code/core/types.py#L1688).
Correcting the expectation and using exactly representable float inputs
gave 17 passes. With the complex-phase and pure-state cases added:
**19 passed, exit 0**. The integer-input limitation remains in legacy code.
No full suite or coverage measurement in this audit.

Deterministic exact matrix, rational and symbolic examples use no random
seed. Stored floats are checked as stored, not inferred measurements.
The short binary64 Newton, UV and spectral ratio checks allow eight
machine epsilons relative for rounded factors, powers and division, zero
absolute floor. They do not establish uniform numerical accuracy. Passing
counterexample tests means the corresponding unrestricted inference fails.
