# Recursive Participatory Dynamics

James Robert Austin via The Elohim Network

Paper IV v1.0; 2026-12-09; research draft; Generated edition

*Observation, memory, feedback and collective structure in a restricted generative system*

**Abstract.** A single height does not tell us which way a point on a
wheel is moving. Does its previous height help? On an encoded circle with
known rotation we recover the ray from two ideal readings. A sequence of
projective measurements on one system can instead erase the very distinction
we need. A second construction couples two moving rays: locally their
separation contracts while a common heading evolves autonomously. Neither
memory nor interaction is implicit in the foundation. These are conditional
results and reproducible controls, not an identification of physical laws.

## <a id="section-system"></a>1. A common test case

Use Paper I v2.0, Equation 18, with gradient disabled, phase
$\pi/2$, cyclic shift and conjugating inner product $f^\dagger g$.
A03 requires both parallel and perpendicular raw components nonzero.
In the pair extension let $X$ exchange coordinates, $Y,Z$ be the usual
Pauli matrices, $0<a=\alpha<1$, and $f(t)=(\cos t,i\sin t)^T$.
Write $\theta=\operatorname{atan2}(a,1-a)$. Since $X^2=I$, normalization gives

$$
 U=\frac{(1-a)I+iaX}{\sqrt{(1-a)^2+a^2}}=e^{i\theta X},
 \qquad Uf(t)=f(t+\theta).
$$

Thus the overlap is $\cos\theta\in(0,1)$. The vector has period $2\pi$ in
$t$, the ray period $\pi$. For the actual four-sample roll $S$, set
$Jf=(f,f)/\sqrt2$. Then $SJ=JX$, $JJ^\dagger=T=(I+S^2)/2$ and
$J^\dagger(2I+S+S^\dagger)J=2I+2X$. Hence every encoded state is fixed
by $T$ with chosen $H$ expectation 2. This is not an energy law. See
Paper II v1.0, Section 5 (C17-C18), C21 and IPT-007.

The density $ff^\dagger=(I+yY+zZ)/2$ has $q=(y,z)^T=(\sin 2t,\cos 2t)^T$.
With $c=\cos 2\theta$, $s=\sin 2\theta$, addition gives

$$
 q'=Aq,\quad A=\begin{pmatrix}c&s\\-s&c\end{pmatrix},\quad
 z=Lq,\quad L=(0,1).
$$

## <a id="section-records"></a>2. What was read? (RPD-001)

An ideal simulator can read $z$ without changing the state. On a fresh
ensemble prepared separately at each time, a sign $b=\pm1$ has probability
$(1+bz)/2$. Its square is one, so the mean of $N$ independent signs has
expectation $z$ and variance $(1-z^2)/N$. Neither protocol is sequential
measurement of one unknown system.

For the third protocol measure **before** each rotation. With
$P_b=(I+bZ)/2$, the branch $P_b\rho P_b$ is completely positive (CP)
and trace nonincreasing. Its trace is the probability; divide by it only
when positive. Such conditioning generally is nonlinear, though each
nonzero rank-one branch here returns the fixed $P_b$. Discarding the
outcome gives the trace-preserving channel
$D_Z(\rho)=(\rho+Z\rho Z)/2$. See [Watrous (2018)](https://cs.uwaterloo.ca/~watrous/TQI/), chapter 2.

The two initial $Y$ eigenstates have equal first sign laws. After sign $b$
the next sign $d$ has probability $(1+bdc)/2$, by applying $A$ to
$(0,b)$. Multiplying these transitions proves identical laws for every
record length, all fair independent signs at half weight. Yet at half
weight $+Y$ rotates to $-Z$ undisturbed, whereas measurement with the
sign forgotten leaves $I/2$ and zero next mean. Repeated noise in
Paper III v1.0, Section 6 is yet another experiment.

## <a id="section-memory"></a>3. Two readings, one ray (RPD-002)

<a id="theorem-two-records"></a>

**Theorem 1.** For the ideal known constant circle rule, two
consecutive heights suffice for present-ray recovery and next-height prediction.

**Proof.** Invert $A$ once: $z_{n-1}=s y_n+c z_n$. Substitution gives

<a id="equation-recurrence"></a>

$$
 y_n=(z_{n-1}-cz_n)/s,\qquad z_{n+1}=2cz_n-z_{n-1}.\tag{ 1 }
$$

The history column $(z_{n-1},z_n)^T$ therefore advances by rows
$(0,1),(-1,2c)$. At half weight the example beginning at $(3/5,4/5)$
reads $4/5,-3/5,-4/5,3/5,4/5$. A single zero can precede either sign.
The alternative $(cz_n-z_{n+1})/s$ is retrospective, not a causal feature.
No global phase is recovered. Off this circle the $X$ component stays
invisible: both $X$ eigenstates give zero forever.

**Conditioning.** The two forward rows $L,LA$ have unit lengths and
inner product $c$. The row Gram eigenvalues are $1\pm |c|$, so the
singular values are their square roots. Evaluate stably with
$D=(1-a)^2+a^2$, $c=(1-2a)/D$, $s=2a(1-a)/D$ and
$\sigma_{\min}=s/\sqrt{1+|c|}$. Thus $\kappa_2=(1+|c|)/s$,
equal to three at both quarter weights ($c=\pm4/5,s=3/5$).
The inverse error bound $\|e\|_2/\sigma_{\min}$ is sharp along the
least left singular vector. Causal scalar error is bounded by
$(|e_{n-1}|+|c||e_n|)/s$; retrospectively replace the first error by
$|e_{n+1}|$. Exact rank is two inside the interval. Comparing $A=\pm I$
gives rank one outside the strict model.

## <a id="section-prediction"></a>4. Prediction without identification (RPD-003)

For a known linear law stack $\mathcal O_k=[L;LA;\ldots;LA^{k-1}]$
vertically. Equal records mean a difference in its kernel. Trivial
kernel gives full initial-state recovery and is necessary on the entire
vector space ([Boyd (2008)](https://ee263.stanford.edu/archive/observ.pdf)). Prediction alone requires exactly

$$
 \ker\mathcal O_k\subseteq\ker(LA^k)
 \quad\Longleftrightarrow\quad
 \operatorname{rank}\mathcal O_{k+1}=\operatorname{rank}\mathcal O_k.
$$

Indeed, assigning $\mathcal O_k x\mapsto LA^k x$ is well defined precisely
when differences vanish at the next output, equivalently when the added
rows are in the old span. This is IPT-001 on histories. Even the zero
sensor predicts itself. Subtract known forced responses before inversion
and add the next forced response back. For varying laws use ordered
products $A_{j-1}\cdots A_0$. Substitution of the previous inverse gives

$$
 z_{n+1}=(c_n+s_n c_{n-1}/s_{n-1})z_n-(s_n/s_{n-1})z_{n-1}
$$

when $s_{n-1}\ne0$. Weight one half followed by one quarter
gives $-0.96$ instead of $-0.8$ from the preceding example. Neither
powers of a fixed matrix nor a fitted residual certify generic normalized
succession, changing policies or identification of an unknown law.

## <a id="section-sensors"></a>5. Two partial maps (RPD-004)

For synchronized sensors the stacked row space is the sum of row spaces:
extend a basis of their intersection to each basis. Rank is the sum
minus intersection dimension. In a static comparison, $(x,y)$ and
$(y,z)$ give $2+2-1=3$; neither determines the other. Identity evolution
is not strict succession. On the circle, separate ensembles estimating
$y,z$ give complementary access. Delay $y$ by a quarter cycle at half
weight and it just repeats $z$. Unknown axis alignment also breaks the
inference. Sharing 256 shots equally, duplicates can average noise but
cannot supply a missing coordinate. No simultaneous exact single-copy
readout is assumed.

## <a id="section-feedback"></a>6. Steering a turn (RPD-005)

Add ideal classical feedback $\theta(t)=\theta_0+\varepsilon\cos 2t$
and choose $a=\sin\theta/(\cos\theta+\sin\theta)$. Require
$0<\theta_0-|\varepsilon|\le\theta_0+|\varepsilon|<\pi/2$.
Both strict margins survive. At the excluded extremes either novelty or
overlap vanishes. For $2|\varepsilon|<1$ the lift $h(t)=t+\theta(t)$
has derivative $1-2\varepsilon\sin 2t>0$ and
$h(t+\pi)=h(t)+\pi$. Continuity and degree one give onto; monotonicity
also gives injectivity. Thus the circle is preserved setwise.

For $(\theta_0,\varepsilon)=(\pi/4,1/8)$ the separation of $0,\pi/4$
shrinks to $\pi/4-\varepsilon$; the adjacent interval ending at $\pi/2$ also shrinks,
whereas the interval from $\pi/2$ to $3\pi/4$ expands. This is not a common unitary. In fact the orthogonal pairs
$0,\pi/2$ and $\pi/4,3\pi/4$ initially average to $I/2$ but only the
second pair remains orthogonal. A single linear channel cannot give both
averages. Sampled feedback is a different stochastic rule.

Choose instead $\pi/8$ for $z\ge0$, $3\pi/8$ otherwise. The candidate
preimages of $\pi/2$ are $3\pi/8,\pi/8$, each in the wrong branch.
Strictness alone does not give onto. Even continuation can fail off this
circle: averaging the first axis with its swap works once, then half-weight
subtraction gives zero.

## <a id="section-interaction"></a>7. Moving together (RPD-006)

A fallible proposal adds $\kappa\sum_j a_{ij}(F_j-F_i)$ to each raw
update before parent-norm normalization. Weights and gain are dimensionless;
$j$ feeds $i$ synchronously in a common vector gauge. Independent phase
changes matter. With one unit edge, $a=\kappa=1/2$, $F_i=e_1$,
$F_j=-i e_2$, the correction $(-e_1-i e_2)/2$ exactly cancels the
valid raw $(e_1+i e_2)/2$. Reject, do not retry.

<a id="theorem-local-pair"></a>

**Theorem 2.** On a consistent local lift let
$\Delta=\arg(e^{2i(t_2-t_1)})/2$, $|\Delta|\le\delta<\pi/4$.
Use synchronous increments $\theta_0\pm\kappa\sin 2\Delta$ (plus for
node one), with both extreme turns strictly acute and $0<\kappa\le1/4$.
This requires both quadratures: $\sin 2\Delta=y_2 z_1-z_2 y_1$.
Each turn uses the weight conversion above.

**Proof.** The sum advances by $2\theta_0$. The difference map
$g(d)=d-2\kappa\sin 2d$ fixes zero; its derivative lies between zero and
$q=1-4\kappa\cos 2\delta<1$ throughout the sector. The mean value
theorem gives invariance and $|\Delta_n|\le q^n|\Delta_0|$. Thus
$R=|e^{2it_1}+e^{2it_2}|/2=|\cos\Delta|$ tends to one while each ray
moves strictly. We use $(\theta_0,\kappa,\delta)=(\pi/4,1/8,\pi/8)$.
Zero gain leaves separation unchanged; negative gain repels locally.
Antiphase $\Delta=\pi/2$ persists exactly with $R=0$. There is no
global or arbitrary-graph theorem.

## <a id="section-heading"></a>8. A smaller moving system (RPD-007)

On that sector the phasor sum is $2e^{i(t_1+t_2)}\cos\Delta$.
Normalizing gives $C'=e^{2i\theta_0}C$ regardless of separation.
The local update therefore respects fibers of $C$. Antiphase has no
heading. The product $P=e^{2it_1}e^{2it_2}$ is global and rotates by
$4\theta_0$, discarding even the sign of the heading.

Change models to independent turns $3\pi/16,5\pi/16$. Swapping initial
angles $-\pi/16,\pi/16$ preserves $(P,R)$, yet next radii are respectively
$\cos(\pi/4)$ and 1. No autonomous update on that pair of summaries
exists here. A conserved value (chosen expectation), invariant set
(circle), local attractor (diagonal), recurrent path (half-weight ray)
and predictive factor (heading) are different assertions.

## <a id="section-distance"></a>9. Which distance? (RPD-008)

Normalize nonzero complex vectors. Then $d=\arccos|f^\dagger g|$
is symmetric and vanishes exactly on equal rays by Cauchy-Schwarz.
Align phases to a middle unit vector. For adjacent angles $u,v$,
parallel components contribute $\cos u\cos v$ and the perpendicular
term has magnitude at most $\sin u\sin v$. Thus overlap is at least
$\cos(u+v)$ when the sum is acute; otherwise $d\le\pi/2$ suffices.
This proves the triangle inequality. On raw vectors it is a pseudometric;
on the circle it gives $\arccos|\cos(t-u)|$. The code uses the equivalent
two-argument arctangent and rejects overlap overshoot above $64d_0$
machine epsilons for ambient dimension $d_0$. The pair occupies two complex
directions even inside four samples; the manifold has one real parameter.
Sensor rank, plot dimension and physical spatial dimension are distinct.

## <a id="section-learning"></a>10. A blind forecast (RPD-009)

Fit the next height by batch least squares on columns current and previous,
never time, future readings or hidden coordinates. Full column rank makes
$(2c,-1)$ the unique noiseless solution by the recurrence. The present
alone cannot separate the two zero heights. Freeze two binary64 weights
and keep two readings at inference; fitting additionally stores design
and targets. Nothing the learner does changes the orbit.

With 32 readings per trajectory, train at $t=0.1,0.4,0.9$, evaluate
at $0.2,0.8,1.2$ radians. This gives 90 one-step scores per weight,
not recursive rollouts. At half weight, ideal held-out mean squared errors
against clean targets are approximately 1 (persistence), 0.5 (fitted
present), and below $10^{-28}$ for fitted history and oracle. For fresh
256-shot readings, fitted history gives about 0.0024 in this seeded run.
Noisy regressors can bias coefficients. An erased record predicts its own
zero perfectly and misses the motion. None of this measures consciousness.

## <a id="section-bits"></a>11. Finite pages (RPD-010)

With $1\le b\le24$ logical bits use $2^b$ evenly spaced levels from
$-1$ to 1. Saturate outside; round halfway up in binary64, store codes
as unsigned 32-bit integers. On the interval the exact half spacing is
$1/(2^b-1)$, hence causal error at most
$(1+|c|)/(s(2^b-1))$ apart from roundoff. Two codes cost $2b$
logical bits, separate from 128 coefficient bits. At eight logical bits
compare one precise height with two four-bit heights: precision cannot
remove a present-only ambiguity, and nearby pairs can still collide.
On the 32-reading half-weight example from Paper IV v1.0, Section 3,
predicting from the decoded present with $cz_n$ gives clean one-step
mean squared error 0.5, versus about 0.00222 using the decoded pair
in the recurrence. These fixed predictors cost 64 and 128 extra bits
respectively. The comparison holds record bits, not total storage, fixed.
A $B$-bit store separates at most $2^B$ alternatives by counting, not
necessarily that many. Neither exact continuum recovery nor a physical
area law follows. One bit corresponds to $\ln 2$ nats.

## <a id="section-evidence"></a>12. Compatibility and replay

<a id="table-scope"></a>

**Table 1.** These rows extend the [earlier matrix](../../docs/extensions/JOINT_MODELS.md#compatibility-matrix).
A dash means not applicable; unknown means not established. Encoded
means fixed by $T$, chosen mean 2, not attraction. Here stability distinguishes fixed support from attraction. No row supplies an
empirical system or a physical energy constraint.

~~~
Model          Norm / strict     Stability, H     Map and access
General (18)   if valid / test    unknown          partial; nonlinear in general
Circle U       yes / yes         encoded          onto unitary; CPTP on states
Ideal z        - / -             no disturbance   linear; two means suffice
Fresh shots    - / -             fresh inputs     random; not exact inversion
Sequential Z   - / no guarantee  disturbed        CP branches; see protocol
Feedback       yes / yes         encoded          smooth onto; not one channel
Pair           yes / yes         local alignment  full access; not onto sector
Heading        unit / rotates    no separation    onto rotation; loses detail
Two-lag fit    - / -             external record  linear; needs two readings
Finite codes   - / -             external record  many-to-one; not exact
~~~

CPTP denotes completely positive trace preserving. Unitary conjugation and the discarded-outcome channel are CPTP.
The latter is not invertible and keeps the encoded support and chosen mean
for these inputs. Measurement need not keep the original pure orbit.
The smooth selector is invertible on rays, the jump selector is not onto.
Pair motion is nonlinear and its local sector maps strictly inside itself;
the heading evolves invertibly but its extraction is many-to-one. Classical summaries are not asserted to be quantum instruments.

[Repository](https://github.com/phx/blueprint) and [series](../../paper/README.md).
See the [claims](../../data/extension_claims.json), [kernel](../../code/core/participation.py),
[controls](../../code/tests/test_participation.py), [raw data](../../artifacts/participation-v1/data.json)
and [configuration and hashes](../../artifacts/participation-v1/manifest.json).
The bounded design spans well-conditioned and near-singular cases, eight
half-weight ray cycles and matched pair starts with fixed, random-sign,
zero and negative gains. Seed 1909; binary64; relative rank cutoff
$10^{-12}$. At $a=10^{-14}$ the exact rank is two but the effective
rank is one: maximum hidden-coordinate error about 0.006 versus recurrence
residual below $10^{-15}$. Numerical drift at antiphase is not a new law.
A physical test would require calibrated preparations, independently
known increments and held-out sign statistics distinguishing disturbance
from fresh sampling. Broader emergence remains open.

~~~
.venv/bin/python experiments/participation_run.py --check
.venv/bin/python tools/research_publication.py check
~~~

[Validation](../../data/publication/validation.json) and [completion](../../data/publication/build.json).
AI assisted drafting, implementation and audit. Independent review is open.

Repository-wide validation: 348 passed, 0 skipped, 0 expected failures, 1 warning(s). Active core: 2247 statements, 0 missed, 100.00% statement coverage. These are software checks, not empirical proof.

Snapshot: 4677a3875c5127abcc63cb40154d7289f1889f0006aa2e0ad8f0dab90e37fd43

## References

- [Boyd, S. (2008). Observability and state estimation. EE263, Lecture 19, Stanford University.](https://ee263.stanford.edu/archive/observ.pdf)
- [Watrous, J. (2018). The Theory of Quantum Information. Cambridge University Press, chapters 2, 3 and 5.](https://cs.uwaterloo.ca/~watrous/TQI/)
