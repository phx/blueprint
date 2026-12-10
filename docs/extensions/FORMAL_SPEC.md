# Finite model and numerical decisions (P01, A03)

| Symbol | Meaning here |
|---|---|
| $F,G$ | Vectors in $\mathbb C^d$; not the integrated field (14). Nonzero for ray, overlap and generation. |
| $\langle F,G\rangle$ | $\sum_j\bar F_j G_j$, conjugate-linear first (vdot); $R=\sqrt{\langle F,F\rangle}$. |
| $s$ | Absolute inner product divided by both norms, an amplitude. Neither $s$ nor $s^2$ measures inherited information. |
| Phase | At fixed norm identify $F\sim e^{i\chi}F$ for ray comparisons, not vector distance. General rays discard positive scale too. |
| $T$ | A specified state map. Only identify with basis recursion (15) under A05 assumptions. Approximate means $\|TF-F\|\le\varepsilon$ for stated absolute tolerance; no default fit. |
| $W$ | Partial strict successor; defined on steps meeting (10)-(12). Normalized update without the strict predicate is a different map. Stability (13) requires a separate T. |
| $D_n,C_k$ | Channel versus Kraus matrix requires a choice (A04); self-adjoint correction in (5) is not itself a Hamiltonian. |
| $\alpha$ | Real scaling parameter in (0,1); not the indexed gauge couplings or complex phases (32). |
| Dimensions | Ambient complex d, real manifold dimension, exact cumulative span, SVD rank at stated cutoff, map rank, scaling exponent, boundary exponent (22), proxy (45) and spatial dimension are distinct. |
| Entropy | Natural logs, dimensionless nats for actual distributions or density matrices; divide by ln 2 for bits. No $k_B$ factor. (44) is a proxy. |

## Equation 18

For complex128 arrays, $S f_j=f_{(j-1)\bmod d}$ (forward roll).
The gradient has unit sample spacing, centered interior, forward/backward
endpoints, **not** wrapped; grid metadata is not used. Rescale a nonzero
gradient to parent norm, leave zero unchanged. This map is not generally
linear. Phase is finite real radians. Use $0\le\eta\le1,\mu\ge0$.
The legacy generative_operator keeps d >= 3, novelty = eta, embodiment = mu,
and its original defaults. Explicit equation18 accepts d >= 2 (hence swap at
two); defaults eta=0, mu=1 and requires alpha and phase. d=1 has no strict rays.

**Revision to Theorem 5.1.** Let $g=(1-\alpha)F+\alpha e^{i\phi}SF+
\eta\alpha\mu\,\mathrm{grad}(F)$. For $F\ne0$, decompose
$g=aF+v$ with $a=\langle F,g\rangle/R^2$, $v\perp F$. The raw update
is normalizable iff $g\ne0$. Then $N_F(g)=Rg/\|g\|$ and
$s^2=|a|^2R^2/(|a|^2R^2+\|v\|^2)$. Thus strict generation holds **iff**
$a\ne0$ and $v\ne0$. Norm follows by normalization and positive distance
already follows from strict overlap. A component alone cannot certify either.

A03: swap, (1,2), alpha=5/9, phase pi, eta=mu=0 yields (-2,1)/3 raw,
(-2,1) normalized, dot zero, norms sqrt(5). Same phase with (1,1), alpha=1/2
cancels. Even at d=3, (1,-1,0), alpha=2/3, phase=eta=0 gives (1,1,-2)/3,
orthogonal. Repeating (1,2) twice embeds the swap example at d=4.
These refute universal sufficiency, not existence. No quantum copying,
energy conservation, attraction or forward closure follows.

## Precision policy

raw_update, normalize_like and assess_update expose separate operations.
The step record has a candidate, not authorization to advance unless valid.
Parameter/shape errors raise ValidationError. Exact floating zero parent/raw,
zero projection or exactly collinear results are diagnostics at that precision,
not exact proofs. The literals +/- pi and +/- pi/2 denote exact quadrants.
Other phases use the library exponential. Use rational/symbolic controls for
boundary classification. No retries. Each strict trajectory stops at first failure.

Use hypot accumulation; base tolerance $b=64d\,\epsilon_{64}$ is a conservative
roundoff heuristic for vector reductions, not a certified interval. The raw
margin $m=\|g\|/[R(1+\eta\alpha\mu)]$ compares against a triangle bound.
Reject unresolved scale (subnormal norms, overflow, $m\le b$) and small
nonzero gradients at or below $bR$ when active. Require relative norm error
at most b and normalized parallel and perpendicular magnitudes both above
$b/\min(m,1)$ with computed overlap strictly below one. Unlike the old
fixed 1e-12 clone cutoff this screens both endpoints and cancellation.
Unresolved results include near-zero overlap from rational inputs rounded
to binary64. Precision loss is not mathematical stagnation.
