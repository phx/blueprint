# Invariant-Preserving Translation

James Robert Austin via The Elohim Network

Paper III v1.0; 2026-12-09; research draft; Generated edition

*What can we predict after we change the representation?*

**Abstract.** Imagine two moving states that look identical on a screen.
Must their next images agree? We give an exact criterion, an error bound
and three observations of the same orbit. One preserves motion at reduced
contrast. Another shows no motion. The third admits no autonomous prediction
from the present image alone. The construction uses the restricted dynamics
of Paper II v1.0, Section 9 (C21), not a postulate that all dynamics are
quantum channels. Equation numbers below refer to Paper I v2.0.

## <a id="section-fiber"></a>1. When a description can evolve (IPT-001)

**Conditional result.** Let each $W_i$ be a self-map on its declared
domain and $L:X_A\to X_B$. If $LW_A=W_BL$, then $LW_A^n=W_B^nL$:
the identity holds at zero, and right composition by $W_A$ followed by
one substitution proves the next step. For partial maps restrict to a
forward-closed domain first. Similarly $LT_A=T_BL$ and $T_Ax=x$ imply
$T_BLx=Lx$. This transfers fixed-point consistency, not stability or
attraction. Check $Lx\ne0$ separately for a nonzero field. A zero map
between linear systems can intertwine everything and reveal nothing.

A map on the image exists **if and only if**

$$
Lx=Ly \quad\Longrightarrow\quad LW_Ax=LW_Ay.
$$

Necessity follows by applying the observed update to the common value.
For sufficiency define it there by $Lx\mapsto LW_Ax$; the condition
makes the choice of representative irrelevant. Only onto that image
does this give a factor map; topological semiconjugacy also requires
continuity. Topological conjugacy requires a homeomorphism.

For linear $W_A=A$ and linear observation this says $A\ker L\subseteq
\ker L$, by subtraction. In the same way $P_B=LP_A$ for some linear
$L$ exactly when $\ker P_A\subseteq\ker P_B$: set $L(P_Ax)=P_Bx$
and extend on a complement. Two different coordinate projections have
equal rank but neither determines the other. The finite reconstruction
routine fits $BL=LA$ using a pseudoinverse and reports a relative residual
and conditioning (C08); small singular values make recovery fragile.

## <a id="section-geometry"></a>2. Which geometry survives? (IPT-002)

Take finite complex columns with inner product $x^\dagger y$. If
$L^\dagger L=cI$ for $c>0$, all inner products scale by $c$, norms by
$\sqrt c$ and absolute normalized overlaps stay unchanged. This is
sufficient, not a necessity claim. For a nonzero parent $f$ and nonzero
raw (18) output $g_A(f)$ suppose $g_B(Lf)=Lg_A(f)$. Then

$$
N_{Lf}(Lg_A(f))=\frac{\|Lf\|}{\|Lg_A(f)\|}Lg_A(f)=L N_f(g_A(f)).
$$

Strictness still requires both parallel and perpendicular components
(Paper I v2.0, Section 5, A03). IPT-007 supplies a working shift example.
The one-sided gradient stencil does not generally commute with duplication:
the pair $(1,0)$ has two equal differences, but the duplicated sequence
has zero interior differences. We set its coefficient to zero.

**Control.** Let $X$ swap two coordinates, $A=0.7I+0.3iX$, $f=e_0$,
$L=\operatorname{diag}(1,2)$ and $B=LAL^{-1}$. The raw maps intertwine,
but $\|LAf\|^2=0.85$ versus $\|Af\|^2=0.58$, while $\|Lf\|=1$.
Both normalized overlap and norm restoration therefore disagree.
Projecting instead onto the first coordinate makes the two rays identical.

## <a id="section-scale"></a>3. What scale hides (IPT-003)

**Deduction from (6).** Hold $x$ fixed and take $t,E,t_0,E_0>0$.
Write $r=t/t_0$, $q=(E/E_0)/r$ and $\Phi(x,q)=F(x,t_0,E_0q)$.
Simultaneously scaling time and energy by $1/r$ gives, and conversely is realized by,

$$
F(x,t,E)=r^D\Phi(x,q).
$$

Indeed multiplying both arguments by $\lambda>0$ multiplies $r$ by
$\lambda$ and fixes $q$. The profile is arbitrary on the section.
Changing units consistently changes neither ratio; changing reference
scales reparametrizes the section. For differentiable fields, differentiation
at $\lambda=1$ gives $tF_t+EF_E=DF$. In dimensionless coordinates
$t^2E+E^3$ has degree three; adding a constant one breaks that law.
The product $tE$ scales by $\lambda^2$. The axes, sign changes and
physical meaning of the action require separate assumptions.

## <a id="section-approximation"></a>4. Approximation over time (IPT-004)

**Bound.** Along the entire comparison orbit assume a one-step defect
$\|LW_Ax-W_BLx\|\le\varepsilon$ and a $K$-Lipschitz observed update
on the compared pairs, $K\ge0$. Add and subtract $W_BLx$ and use the
triangle inequality. Thus $e_{n+1}\le\varepsilon+Ke_n$, so induction gives

$$
e_n\le K^ne_0+\varepsilon\sum_{j=0}^{n-1}K^j .
$$

The sum is $n$ at one, bounded by $1/(1-K)$ below one, and
$(K^n-1)/(K-1)$ above one. Identity translation of the real maps
$Kx+\varepsilon$ and $Kx$ with ordered initial discrepancy attains
equality. No finite sample establishes the premise. Unit normalization
on raw vectors of norm at least $m>0$ is $2/m$-Lipschitz by adding and
subtracting one scaled vector and using the reverse triangle inequality.
At $he_0,he_1$ the distance ratio is $1/h$ for $h>0$. There is no
uniform bound down to cancellation. This is not a diamond-norm estimate.

## <a id="section-channels"></a>5. Keeping the trace is not enough (IPT-005)

Use finite matrices. States are positive semidefinite of trace one.
A channel is completely positive and trace preserving (CPTP). A sum
of conjugations by $K_j$ is completely positive even after extending by
an identity; $\sum K_j^\dagger K_j=I$ gives trace preservation by
cyclicity. See [Watrous (2018)](https://cs.uwaterloo.ca/~watrous/TQI/), Chapters 2 and 3, for definitions and trace distance
$D(\rho,\sigma)=\|\rho-\sigma\|_1/2$, with trace norm the singular-value sum.

Paper I v2.0, Section 9, (38) starts with the input and **adds** channel outputs
weighted by $\alpha^n$ from $n=1$. Its trace is $1/(1-\alpha)$ for
$0<\alpha<1$. The original array helper performs finite addition, not a
positivity test. Even subtracting identity in every term can fail:
replace every state by $Q=|1\rangle\langle1|$ (Kraus matrices
$|1\rangle\langle j|$ for $j=0,1$). At $\alpha=3/4$ the input
$P=|0\rangle\langle0|$ gives $P+3(Q-P)=\operatorname{diag}(-2,3)$.

**Changed definition, translation v1.** Choose CPTP maps between fixed
equal-size spaces and set

$$
\Phi_\alpha=(1-\alpha)\sum_{n=0}^\infty\alpha^n\mathcal E_n.
$$

Their positive Choi matrices have common trace equal to the input
dimension, hence the geometric sum converges in trace norm. Positivity
is closed and the trace constraint passes to the limit. For
$\mathcal E_0=\mathcal I$, summing the missing identity weights gives

$$
\Phi_\alpha=\mathcal I+\sum_{n\ge1}\alpha^n D_n^{\rm corr},
\qquad D_n^{\rm corr}=(1-\alpha)(\mathcal E_n-\mathcal I).
$$

These differences annihilate trace; they are not channels or Kraus
operators. No inequality (4) is assumed for them. Truncating after
$N$ gives weight $1-\alpha^{N+1}$. Supply a chosen CPTP tail with the
remaining weight. The exact conditional tail and the substitute both
output states, so their trace-norm difference is at most two. Thus the
error is at most $2\alpha^{N+1}$ in trace norm or $\alpha^{N+1}$ in
trace distance. With replacement levels after level zero, an identity
tail and input $P$, equality holds. No outcome register or measurement
instrument has been derived.

## <a id="section-windows"></a>6. A moving image and two failures (IPT-006)

On the restricted pair of Paper II v1.0, Section 5 (C18), use Pauli $X,Y,Z$
with $Y_{01}=-i$. Put $\theta=\operatorname{atan2}(\alpha,1-\alpha)$.
Choose the same weight for observation as for generation, an additional
assumption. The zero-gradient quarter-phase specialization is

$$
U=\frac{(1-\alpha)I+i\alpha X}{\sqrt{(1-\alpha)^2+\alpha^2}}
=e^{i\theta X},\qquad \mathcal U(\rho)=U\rho U^\dagger.
$$

For $\mathcal E_n(\rho)=X^n\rho X^n$, summing even and odd terms yields
$\Phi_\alpha(\rho)=(\rho+\alpha X\rho X)/(1+\alpha)$.
Kraus matrices $I/\sqrt{1+\alpha}$ and $\sqrt{\alpha/(1+\alpha)}X$
have effects summing to identity. Both commute with $U$, so observation
commutes with evolution. The adjoint fixes $X$, preserving its expectation.

For $F(t)=(\cos t,i\sin t)^\top$ put $\rho(t)=F(t)F(t)^\dagger$.
Conjugation by $X$ reverses $Y,Z$, hence with $k=(1-\alpha)/(1+\alpha)$,

$$
\sigma(t)=\Phi_\alpha(\rho(t))
=\tfrac12[I+k(\sin(2t)Y+\cos(2t)Z)].
$$

Subtracting consecutive matrices gives eigenvalues $\pm k|\sin\theta|$
by the chord formula and Pauli anticommutation. The trace distance
is therefore $k|\sin\theta|>0$. Observing each underlying state once gives
$\mathcal U^n\Phi_\alpha(\rho(0))$, radius $k$. Feeding each noisy output
back gives $(\Phi_\alpha\mathcal U)^n\rho(0)$, radius $k^n$, tending
to the center on this circle. Trace is not purity.

At half weight $\theta=\pi/4$, $k=1/3$, $\sigma(0)=\operatorname{diag}(2,1)/3$,
purity $5/9$ and adjacent distance $\sqrt2/6$. On $I,X,Y,Z$ the channel
multipliers are $1,1,k,k$, so it is algebraically invertible. Its inverse
takes $P$ to $\operatorname{diag}(2,-1)$ at half weight: no positive
recovery on all states.

**Controls.** Equal mixing with $X$ conjugation still commutes but
maps the entire circle to $I/2$. Equal mixing with $Z$ conjugation
also maps both $(I\pm Y)/2$ to $I/2$. Yet at half weight $UYU^\dagger=-Z$,
so their next observed states are respectively $Q$ and $P$. This
contradicts the fiber condition, even without numerical error.
Paper IV v1.0, Section 3 changes the observation to a pair of ideal
records. This restores prediction on the known circle, not for a sequence
of projective outcomes on one specimen. Neither protocol is repeated noise.

## <a id="section-joint"></a>7. Testing the same subsystem (IPT-007)

For the actual four-sample roll $S$, take $Jf=(f,f)/\sqrt2$,
$T=(I+S^2)/2$, $H=2I+S+S^\dagger$. Then $J^\dagger J=I$,
$JJ^\dagger=T$, $SJ=JX$. Thus (18) restricted to the encoded circle
agrees with $JU$ after normalization. For the embedding
$B(\rho)=J\rho J^\dagger$, choose

$$
\Psi(\omega)=\frac{\omega+\alpha S\omega S^\dagger}{1+\alpha}.
$$

Since $S$ is unitary this is CPTP on four coordinates. Substitution
gives $\Psi B=B\Phi_\alpha$, so the encoded observation is covariant
on the sector, preserving support. This is not the full geometric
roll sum off sector. Since $S$ commutes with $H$ and
$J^\dagger HJ=2I+2X$, the chosen expectation is preserved by both
operations and equals two on the circle.

**Compatibility matrix, C21 plus IPT-007.** Rows below follow from the
preceding identities and the [joint regression](../../code/tests/test_translation.py).

- Satisfied on the circle: original shift with zero gradient, phase
  $\pi/2$, norm one, overlap $\cos\theta$, exact fixed-point relation $Tf=f$.
- Satisfied on its linear span: restricted unitarity, commutation with
  the chosen $H$, channel trace and positivity, covariance, $X$ expectation.
- Failed globally: strict novelty on eigenrays; unitarity of the
  scalar-rescaled raw roll (off sector $S\ne S^\dagger$).
- Not modeled: physical energy identification, scale law, entropy budget,
  physical dimension, gravity and gauge dynamics.

## <a id="section-meaning"></a>8. Which meaning? (IPT-008)

Declare the extracted feature $J_A(\rho)=\operatorname{Tr}(X\rho)$ and
use the same rule $J_B$ after pair observation. Then
$J_B(\Phi_\alpha\rho)=J_A(\rho)$. This would be a weak test on the
circle alone, where it vanishes. The two $X$ eigenstates give opposite
values, while the $Z$ feature generally changes. What survives depends
on what one specifies.

**Interpretation only.** An analogy with language, Logos or THE WORD
asks what a translation should preserve. A statement, its encoding,
and the evaluator of a rule are different objects (Paper II, C19).
A conserved statistic supplies neither universal meaning nor evidence
of subjective experience or physical parallel worlds. AI assisted
drafting, code and audit. Agreement between assistants is not independent evidence.

## <a id="section-evidence"></a>9. Reproducible evidence

Repository: [https://github.com/phx/blueprint](https://github.com/phx/blueprint).
Series index: [`paper/README.md`](../../paper/README.md).
Setup: [`paper/BUILD.md`](../../paper/BUILD.md).

**IPT-001 through IPT-008.** Claim registry: [`data/extension_claims.json`](../../data/extension_claims.json).

- C21 subsystem: [`docs/extensions/JOINT_MODELS.md`](../../docs/extensions/JOINT_MODELS.md#compatibility-matrix).
- Implementation: [`code/core/translation.py`](../../code/core/translation.py).
- Regression tests: [`code/tests/test_translation.py`](../../code/tests/test_translation.py).

**Replay IPT-005 through IPT-008** from the root, then check the full series:

```
.venv/bin/python experiments/translation_run.py --check
.venv/bin/python tools/research_publication.py check
```

For each $\alpha\in\{0.1,0.5,0.85\}$, the runner checks radii, adjacent
distance, expectation and the tail bound for 32 steps at absolute tolerance
$10^{-12}$ before rounding to nine decimals. These finite comparisons do
not establish a universal mechanism.

- Data: [`artifacts/translation-v1/data.json`](../../artifacts/translation-v1/data.json).
- Run settings and hashes: [`artifacts/translation-v1/manifest.json`](../../artifacts/translation-v1/manifest.json).


Suite: [`data/publication/validation.json`](../../data/publication/validation.json).
Hashes: [`data/publication/build.json`](../../data/publication/build.json).

Repository-wide validation: 348 passed, 0 skipped, 0 expected failures, 1 warning(s). Active core: 2247 statements, 0 missed, 100.00% statement coverage. These are software checks, not empirical proof.

Snapshot: 4677a3875c5127abcc63cb40154d7289f1889f0006aa2e0ad8f0dab90e37fd43

## References

- [Watrous, J. (2018). The Theory of Quantum Information. Cambridge University Press, chapters 2, 3 and 5.](https://cs.uwaterloo.ca/~watrous/TQI/)
