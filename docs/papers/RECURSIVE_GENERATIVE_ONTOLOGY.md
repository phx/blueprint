# Recursive Generative Ontology

James Robert Austin via The Elohim Network

Paper II v1.0; 2026-12-09; research draft; Generated edition

*Dimensional Unfolding, Composition, Identity, Invariant Spaces, and Changing Laws*

**Abstract.** Can a rule leave a collection unchanged while moving each of
its members? We exhibit such a collection for a restricted form of Equation
(18), including an embedding that uses the original four-sample cyclic shift.
We also show why the paper's parameter restrictions do not guarantee even
one valid transition. We distinguish three questions: whether a successor
exists, whether the next transition is possible, and what can be inferred
from a sequence of successes. Results concern mathematical models only.

## <a id="section-scope"></a>1. Scope

The motivating contrast is between persistence of form and change of state.
An individual fixed point, an invariant set and a conserved statistic answer
different questions. To avoid a definitional success, we specify the domain
before testing the update and retain failed cases. The title does
not assert an ontology of nature or scientific priority.

## <a id="section-audit"></a>2. Source and corrections

The [reconciled paper](../../docs/extensions/THE_DIVINE_BLUEPRINT.corrected.md) reproduces the July
claims rather than silently correcting their hypotheses. [Source comparison](../../docs/extensions/SOURCE_AUDIT.md)
distinguishes powers in (21), (30), (35), (40)-(42), (46) from the index in
(32), and restores (53). Our A and C numbers are audit identifiers, not
additional original equations. [Prior-art notes](../../docs/extensions/PRIOR_ART.md) compare
standard results and identify searches still required.

## <a id="section-succession"></a>3. A criterion for succession

In Paper I v2.0, Equation 18, take nonzero complex columns of
length $d\ge 2$, with the swap at two an explicit extension. Use
$\langle x,y\rangle=x^\dagger y$, norm from this product and amplitude
$s=|\langle x,y\rangle|/(\|x\|\|y\|)$. At equal norm identify vectors
up to unit phase for ray comparisons. C01: minimizing vector distance
over phase maximizes the real cross term, giving $R\sqrt{2(1-s)}$.
A sign reversal alone can therefore move a vector by $2R$ while leaving
its ray still. Use cyclic shift, real phase, $0<\alpha<1$,
$0\le\eta\le1$ and $\mu\ge0$; the nonperiodic gradient uses one-sided
endpoints, centered interior and parent-norm rescaling unless zero.

Write $g$ for the raw update and $R=\|F\|>0$. On the stated complex
space, a valid strict step requires a nonzero component along F and
a nonzero component orthogonal to F. Indeed, orthogonal decomposition
gives $s^2=\|P_Fg\|^2/\|g\|^2$ when the denominator exists. Restoring R
does not alter that ratio. Equations (10)-(12) follow precisely when both
components survive. See [A03](../../docs/extensions/FORMAL_SPEC.md) for the nonlinear gradient,
finite-precision policy and explicit difference from Paper I v2.0, Theorem 5.1.

## <a id="section-examples"></a>4. Exact examples and obstructions

In two coordinates, opposite-phase mixing with weight 5/9 sends (1,2)
to (-2,1) after normalization. Both have norm $\sqrt5$, yet the overlap
vanishes. In three coordinates (1,-1,0) exhibits the same failure at
weight 2/3 with no phase reversal. In contrast, a half-weight average
of the first axis and its swap passes once and then stops. At opposite
phase settings two valid outcomes from a common parent can be mutually
orthogonal. The settings are alternatives; there is no branching rule.
The proofs of C04-C05 in [`docs/extensions/DERIVATIONS.md`](../../docs/extensions/DERIVATIONS.md)
give the Bessel bound and show
that cyclic-shift span can grow to d even while successive directions
become difficult to distinguish. This is occupied rank, not extra space.

C02-C05. For weight $a=\alpha$ the zero-phase average on a pair acts
by $1$ and $1-2a$ on the sum and difference axes. From the first
coordinate the normalized orbit therefore has relative difference
$(1-2a)^n$; approaching the sum ray does not imply indefinite strictness.
At half weight opposite phases yield orthogonal alternatives. For
orthonormal alternatives with parent overlaps at least $b>0$, the squared
projected length of a unit parent gives $Nb^2\le1$, also $N\le d$.
For the cyclic zero-phase rule from the first axis, the first $d$ raw
iterates starting at step zero give triangular columns with new entries
$a^j$ at step $j$. Rescaling nonzero columns preserves rank, hence
cumulative span $\min(n+1,d)$. Relative singular cutoff $10^{-12}$ can
report a smaller effective rank. Neither is the proxy (45).

## <a id="section-circle"></a>5. Recursive Generative Closure

C17-C18. Require a nonempty declared domain $M$ with $W(M)=M$, stronger
than forward invariance. Strict novelty excludes pointwise fixed rays.
Real rotation by an acute angle illustrates this distinction. For the
actual complex update, the following calculation proves surjectivity;
it does not establish attraction.

For zero gradient, quarter-turn mixing phase and two-coordinate swap X,
the raw matrix is a scalar times $\exp(i\theta X)$ where
$\tan\theta=\alpha/(1-\alpha)$ in the first quadrant. This involution-based
exponential is standard; see [Cheung and Godsil (2011)](https://arxiv.org/abs/1010.4721).
On $F(t)=(\cos t,i\sin t)$ it gives parameter addition by $\theta$.
The inverse subtracts the same angle. Each step has overlap $\cos\theta$,
but the set is unchanged. At half weight the ray returns in four steps
and the vector in eight. For $\theta=\pi/(2\sqrt2)$ the orbit is dense
by the irrational-rotation theorem (see [Turer (2019)](https://math.uchicago.edu/~may/REU2019/REUPapers/Turer.pdf), Theorem 3.1),
not by inspection of a plot.
Eigenrays outside this circle disprove a whole-space extension.

## <a id="section-composition"></a>6. Combining states and observations

C06-C09. Composition is an added rule on finite ordered trees: combine
two disjoint subtrees by the tensor product and retain their two local
rules. Joining well-typed children stays in the type by induction. There
is no supplied interaction. Expanding the inner product gives a product
of inner products. For separable vectors local overlaps multiply. The product of two local
axis averages, however, has four nonzero entries where any single original
four-coordinate update from the first axis can have at most two. This
is a concrete obstruction to one proposed closure rule. Linear access
is different again: seeing (x,y) and seeing (y,z) permit joint recovery
while neither observation determines the other. Two successive choices of signed quarter-pi steps give four histories that
recombine into three vectors and two rays. An observer who sees only the
present cannot in general identify its history. [Proofs C06-C09](../../docs/extensions/JOINT_MODELS.md)
make the added operations explicit.

## <a id="section-laws"></a>7. Changing laws or changing coordinates?

C13-C16, C19-C20. On linear operators take
$\langle A,B\rangle=\operatorname{Tr}(A^\dagger B)$ and its induced norm.
This does not turn nonlinear normalization into a matrix.
For Pauli matrices $X,Z$ and $L(t)=\cos t\,Z+\sin t\,X$, transport by a real rotation through
$\delta/2$ adds $\delta$ to t. Preparing the same axis and retaining
the same readout changes the first squared amplitude to $\cos^2 t$;
transporting both with the law cancels the change. This distinction is
familiar from gate-set tomography; see [Nielsen et al. (2021)](https://arxiv.org/abs/2009.07301) on gauge freedom.
In an added model, advance the law first and then apply it. On the curve
$t=2s-\delta/2$ the state angle advances by $\delta/2$ while the law
angle advances by $\delta$. Both move strictly for $0<\delta<\pi/2$.
A nearby question, closure of all initially admissible pairs, fails by
a two-step example in [C16](../../docs/extensions/JOINT_MODELS.md#c13-c16-laws).

## <a id="section-stability"></a>8. Stability, scale and capacity

C10-C12 and C15. A fixed point need not be stable or attracting.
For a contraction on a nonempty complete metric space,
the geometric bound on successive increments gives a Cauchy sequence;
continuity and strict contraction give existence and uniqueness. The
triangle inequality bounds distance to the fixed point by the residual
plus q times that distance. Thus a contraction with factor q confines a state of residual at most epsilon
to distance at most $\varepsilon/(1-q)$ from its fixed point. A projection
allows multiple fixed states but loses strict contraction.

Equation (6) scales time and energy together at fixed $x$, not the
fixed-point residual. For $0<\alpha<1$ the scalar suppression product
$P_n=\prod_{j=1}^n(1+\alpha^j)^{-1}$ has a positive limit:
$-\ln P_n$ increases but is bounded by $\sum_{j\ge1}\alpha^j=\alpha/(1-\alpha)$.
Area scaling
alone leaves its entropy coefficient undetermined. To infer a capacity
bound one must also cover the maximally mixed state, whose entropy is
$\ln d$ nats. A single pure state gives no such bound. See
[Watrous (2018)](https://cs.uwaterloo.ca/~watrous/TQI/), Chapter 5,
and [C10-C15](../../docs/extensions/JOINT_MODELS.md).

If all operator coordinates become independent states at each step,
$d_{n+1}=d_n^2$ gives $2^n\ln d_0\le B$ for a common accessible entropy
budget $B$ in nats. With $d_0>1$ the maximum depth is
$\lfloor\log_2(B/\ln d_0)\rfloor$ provided the base fits; otherwise no
level fits. The one-dimensional case has no strict novelty. Neither the
encoding nor the budget is supplied by area scaling alone.

C19 fixes an external evaluator: increment a residue $i$ modulo 16 and
apply the reflection with angle $i'\pi/4-\pi/8$ to the real state at
angle $i\pi/8$. Reflection sends angle $s$ to $t-s$, so this closes on
the next encoded state. A rule description is not its execution. C20:
any conserved statistic is constant along iterates by induction. Equal
spectra need not imply equal fixed-basis probabilities.

## <a id="section-joint"></a>9. A joint result and its limits

C21. Write $J(x,y)=(x,y,x,y)/\sqrt2$ so that $J^\dagger J=I$,
$JJ^\dagger=T$ and $SJ=JX$. Duplicate each coordinate pair with scale $1/\sqrt2$ and keep the actual
four-sample roll S. On those period-two vectors, S acts as a swap. The
projection $(I+S^2)/2$ fixes the embedded circle and commutes with the
chosen $H=2I+S+S^\dagger$. The restricted update is unitary and commutes
with H. This proves preservation of its expectation **by a separate
argument** from norm preservation. It does not identify H as physical
energy. The projection is not the scaled shift of (15). The
[compatibility matrix](../../docs/extensions/JOINT_MODELS.md#compatibility-matrix) lists the
constraints missing from this example, including an entropy mapping.

## <a id="section-evidence"></a>10. Reproducible evidence

Repository: [https://github.com/phx/blueprint](https://github.com/phx/blueprint).
Series index: [`paper/README.md`](../../paper/README.md).
Setup: [`paper/BUILD.md`](../../paper/BUILD.md).

**C01-C21.** Claim registry: [`data/extension_claims.json`](../../data/extension_claims.json).

- C01-C05 and C17-C18: [`docs/extensions/DERIVATIONS.md`](../../docs/extensions/DERIVATIONS.md).
- C06-C16 and C19-C21: [`docs/extensions/JOINT_MODELS.md`](../../docs/extensions/JOINT_MODELS.md).
- Symbolic and finite checks: [`docs/extensions/RESULTS.md`](../../docs/extensions/RESULTS.md).

**Replay from the root** into a new directory (seed 18057, 64 six-coordinate
samples and 64 circle steps per angle), then check the full series:

```
.venv/bin/python experiments/extension_run.py tmp/extension-replay
.venv/bin/python tools/research_publication.py check
```

Files: [`artifacts/extension-v1/data.json`](../../artifacts/extension-v1/data.json)
and [`artifacts/extension-v1/controls.png`](../../artifacts/extension-v1/controls.png)
with hashes in [`artifacts/extension-v1/manifest.json`](../../artifacts/extension-v1/manifest.json).
These runs test selected branches, not every permitted input.

Suite: [`data/publication/validation.json`](../../data/publication/validation.json).
Hashes: [`data/publication/build.json`](../../data/publication/build.json).

Repository-wide validation: 348 passed, 0 skipped, 0 expected failures, 1 warning(s). Active core: 2247 statements, 0 missed, 100.00% statement coverage. These are software checks, not empirical proof.

Snapshot: 4677a3875c5127abcc63cb40154d7289f1889f0006aa2e0ad8f0dab90e37fd43

AI assisted drafting, implementation and audit. Independent review is open.

## <a id="section-questions"></a>11. Interpretation and open questions

The earlier 0D-9D explanatory ladder, worlds as frequencies, Kether/Malkuth
octave analogy and singularity as invariant are interpretive prompts only.
There is no dimension assignment or physical identification here. A
recursive record is not consciousness. Distinct states are not evidence
of parallel worlds. A finite program describes selected rules, not an
explanation of the evaluator itself.

Paper IV v1.0, Section 7 adds a two-node rule, not a consequence
of tensor composition. Its local attraction is designed. A stronger
emergence experiment would still need interactions between
branches and a collective observable not fixed by the construction. Compare
the same initial ensemble under coupled, uncoupled and randomized controls,
with the statistic and rejection rule fixed in advance. The present work
tests representability and span, not spontaneous collective organization.

## <a id="section-translation"></a>12. From succession to translation

[Source audit A01-A07](../../docs/extensions/SOURCE_RESULTS.md) and [A03](../../docs/extensions/FORMAL_SPEC.md)
separate insufficient completeness assumptions, convergence of a series
versus its integral, and the conflict between additive channels and trace
one. No numerical anchor has been promoted to a prediction. Paper III v1.0, Section 5 and following, IPT-005 through IPT-007, asks a sharper
question: given two different underlying states with identical readouts,
must the *next* readouts agree? The answer depends on the observation,
even when the underlying evolution is unchanged. Independent data, calibrated
observables and rejection criteria would still be needed for physical claims.

## References

- [Cheung, W.-C. and Godsil, C. (2011). Perfect state transfer in cubelike graphs. arXiv:1010.4721v2.](https://arxiv.org/abs/1010.4721)
- [Nielsen, E., Gamble, J. K., Rudinger, K., Scholten, T., Young, K. and Blume-Kohout, R. (2021). Gate set tomography. Quantum 5, 557. arXiv:2009.07301.](https://arxiv.org/abs/2009.07301)
- [Turer, G. (2019). Dynamical Systems on the Circle. University of Chicago REU, Theorem 3.1.](https://math.uchicago.edu/~may/REU2019/REUPapers/Turer.pdf)
- [Watrous, J. (2018). The Theory of Quantum Information. Cambridge University Press, chapters 2, 3 and 5.](https://cs.uwaterloo.ca/~watrous/TQI/)
