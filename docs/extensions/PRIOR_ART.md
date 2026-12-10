# P10: Prior-art comparison

This targeted review compares the [source equations](THE_DIVINE_BLUEPRINT.corrected.md)
and [finite model](FORMAL_SPEC.md) with published results and research manuscripts.
Claim IDs follow the handoff; citation numbers refer to the linked versions.
Applications to Equation (18) below are local deductions, not claims made by the
cited authors. This is not a priority determination or a report of test results.

## Rays and orthogonal alternatives (A03, C01, C03, C04, C09)

H.-J. Sommers and K. Zyczkowski, [*Bures volume of the set of mixed quantum
states*](https://arxiv.org/pdf/quant-ph/0304041) (2005 version), Eq. (2.1),
use the Fubini-Study distance $\arccos\sqrt{\kappa}$ for unit representatives
of complex rays. Here $s$ is normalized absolute overlap and $\kappa=s^2$,
so the angle is $\arccos s$ and its triangle
inequality bounds endpoint distance by the sum of step angles.
R. Balan and D. Zou, [*On Lipschitz Analysis and Lipschitz Synthesis for the
Phase Retrieval Problem*](https://arxiv.org/pdf/1506.02092) (2015), Prop. 3.1(i),
give metrics on vectors modulo unit phase. For equal norm $R>0$, their $D_2$
is $\min_\chi\|F-e^{i\chi}G\|=R\sqrt{2(1-s)}$ by maximizing the real cross term.
Without alignment that term uses $\operatorname{Re}\langle F,G\rangle$.
Restoring norm alone excludes neither $s=0$ nor $s=1$.

R. Melrose, [MIT 18.102, Lecture 10](https://ocw.mit.edu/courses/18-102-introduction-to-functional-analysis-spring-2009/resources/mit18_102s09_lec10/)
(2009), Eq. (10.1), gives Bessel's inequality for a finite orthonormal family;
completeness is unnecessary. For a unit parent and $N$ such outputs each with
amplitude at least $s_0>0$, $N\le\min(d,\lfloor s_0^{-2}\rfloor)$. From
$e_0$, the half-weight swap with $\eta=0$ and phases $0,\pi$ gives
$(1,\pm1)/\sqrt2$, attaining equality at $s_0=1/\sqrt2$.
These are two parameter choices, not two outputs of one deterministic step.

## Frames and cyclic spans (A01, C02, C05)

O. Christensen and M. Hasannasab, [*Operator representations of frames:
boundedness, duality, and stability*](https://arxiv.org/pdf/1704.08918)
(2017), Sec. 1 after (1.3), give canonical dual reconstruction. For a frame
with positive lower and finite upper bounds the frame operator $B$ is
invertible; the canonical dual vectors are $B^{-1}u_n$. With $N_n>0$ and
$u_n=\Psi_n/\sqrt{N_n}$, Eq. (16) requires $B=\sum_n u_nu_n^\dagger=I$
in the strong operator topology (a Parseval frame on the ambient space).
Density alone fails: $e_0,(e_0+e_1)/\sqrt2$
span $\mathbb C^2$ but their projector sum has off-diagonal entry $1/2$.

K. M. Soodhalter, [*Block Krylov subspace recycling for shifted systems with
unrelated right-hand sides*](https://arxiv.org/pdf/1412.0393) (2015 version),
Eqs. (1.2), (2.2), records invariance of a Krylov span under adding a scalar
multiple of the identity, with nonzero collinear seeds. At $\eta=\phi=0$,
$A=\alpha(S+((1-\alpha)/\alpha)I)$ with $0<\alpha<1$. Scaling the matrix
rescales each power by a nonzero factor, so
$K_{n+1}(A,e_0)=K_{n+1}(S,e_0)=\operatorname{span}\{S^ke_0:0\le k\le n\}$.
The cyclic roll visits each coordinate before repeating. Normalizing nonzero
iterates preserves exact rank $\min(n+1,d)$, not numerical conditioning or
strict admissibility. At $d=2,\alpha=1/2$, the normalized update repeats
its first output, so the strict trajectory stops.

C. Cabrelli, U. Molter, V. Paternostro and F. Philipp, [*Dynamical Sampling
on Finite Index Sets*](https://arxiv.org/pdf/1702.03384) (2017), Thm. 4.1,
give a second check: in complex dimension $d$, powers $0,\ldots,d-1$ of a
linear map applied to finitely many seeds form a frame iff the seed span
projects onto each eigenspace of the adjoint. Here $e_0$ has nonzero
projection onto every one-dimensional Fourier mode.

The **infinite** history fails the frame test. For all nonnegative powers
of a bounded linear map, Lemma 3.1 requires $(A^\dagger)^n x\to0$ for every
$x$ if the orbit family is a frame. Here $A^\dagger$ fixes the constant
mode. For normalized iterates there is a simpler obstruction: summing a
Bessel bound over an orthonormal basis of $\mathbb C^d$ would make
$\sum_n\|F_n\|^2$ finite, impossible for infinitely many unit vectors.

## Invariant circle (C17, C18)

W.-C. Cheung and C. Godsil, [*Perfect state transfer in cubelike
graphs*](https://arxiv.org/pdf/1010.4721), *Linear Algebra Appl.* 435 (2011),
2468-2474, between Lemma 2.2 and Thm. 2.3, derive
$e^{itP}=\cos t\,I+i\sin t\,P$ for $P^2=I$ and discuss the two-vertex graph.
Its adjacency matrix is the swap $X$. In the two-coordinate extension of
Eq. (18), $\eta=0,\phi=\pi/2$ give $A=(1-\alpha)I+i\alpha X$ and
$A^\dagger A=((1-\alpha)^2+\alpha^2)I$. Parent-norm restoration thus gives
exactly this propagator at $\theta=\arctan(\alpha/(1-\alpha))$ for $0<\alpha<1$.

On $F(t)=(\cos t,i\sin t)$ the update adds $\theta$; subtracting it supplies
the inverse. This proves set equality on a real circle, not attraction.
Adjacent overlap is $\cos\theta\in(0,1)$ there; swap eigenrays instead give
one. Vector returns require $n\theta\in2\pi\mathbb Z$, ray returns only
$n\theta\in\pi\mathbb Z$: periods eight and four at $\alpha=1/2$.

J. Beck, W. W. L. Chen and Y. Yang, [*New Kronecker-Weyl type equidistribution
results and Diophantine approximation*](https://arxiv.org/pdf/2106.14001)
(2021), Eq. (1.1) and the following paragraph, recall uniform distribution
modulo one from any starting point for an irrational increment. G. Turer's
[expository proof](https://math.uchicago.edu/~may/REU2019/REUPapers/Turer.pdf)
(2019), Thm. 3.1, suffices for density. At $\theta=\pi/(2\sqrt2)$ both
$\theta/(2\pi)$ and $\theta/\pi$ are irrational, so both orbits are dense
and nonperiodic. A finite plot proves neither.

Turer's ref. [2], K. Khanin and A. Teplinsky, [*Herman's Theory
Revisited*](https://arxiv.org/pdf/0707.0075), *Invent. Math.* 178 (2009),
333-344, Thm. 1, treats smooth conjugacy **to** a rotation. An
orientation-preserving $C^{2+a}$ circle diffeomorphism with rotation number satisfying
$|\rho-p/q|\ge c q^{-2-\delta}$ for all rationals ($c>0$, $0<\delta<a\le1$)
admits a $C^{1+a-\delta}$ conjugacy. C18 is already a rigid rotation in
the displayed coordinate. Neither result establishes a circle for general
gradient terms.

## Unitary conjugacy (C13, C14, C16, C20)

E. Nielsen et al., [*Gate Set Tomography*](https://arxiv.org/pdf/2009.07301),
*Quantum* 5, 557 (2021), Eq. (15), transform preparations by an invertible
superoperator, effects by its inverse on the right, and gates by similarity.
The factors cancel in circuit probabilities. Unitary basis change is the
special case $M(\rho)=V\rho V^\dagger$. On matrices, $U\mapsto VUV^\dagger$
preserves spectrum and Hilbert-Schmidt products by similarity and trace
cyclicity. For Pauli matrices, $V=e^{-itY/2}$ gives
$VZV^\dagger=\cos t\,Z+\sin t\,X$. Hold preparation $e_0$ and computational
basis measurement fixed: replacing only $Z$ changes the probability of
outcome $e_1$ from zero to $\sin^2t$. A fixed Hamiltonian need not commute
with the rotated law. C16's coupled update is an additional model.

## Channels and entropy (A04, A06, C12, C15)

B. Schumacher, [*Sending quantum entanglement through noisy
channels*](https://arxiv.org/pdf/quant-ph/9604023) (1996), Eqs. (2)-(3)
and Appendix, and J. Watrous, *The Theory of Quantum Information* (2018),
[Cor. 2.27](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), characterize
finite-dimensional channels by $\Phi(\rho)=\sum_j K_j\rho K_j^\dagger$
with $\sum_jK_j^\dagger K_j=I$. For a single operation
$\rho\mapsto D\rho D^\dagger$, $D^\dagger D\le I$ guarantees only trace nonincrease on
positive inputs. If instead every $D_n$ in Eq. (38) is a channel and
$\rho_0$ has trace one, the total trace is $1/(1-\alpha)>1$ for
$0<\alpha<1$. Traceless corrections change the model; the resulting map
would still need a complete positivity check to qualify as a channel.

Watrous, [Def. 5.17 and Prop. 5.22](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf):
apply nonnegative relative entropy to $\rho$ and $I/d$ to obtain
$H(\rho)\le\log_2 d$ bits, with equality at $I/d$. Multiply by $\ln 2$ for
nats. A bound $B$ implies $\ln d\le B$ only with an assumption covering
the maximally mixed state, not from one pure state. Eq. (44)'s weights
are not generally probabilities.

## Fixed points and descriptions (A05, C10, C19)

S. Banach, [*Sur les operations dans les ensembles abstraits et leur
application aux equations integrales*](https://www.impan.pl/en/publishing-house/journals-and-series/fundamenta-mathematicae/all/3/0/92453/sur-les-operations-dans-les-ensembles-abstraits-et-leur-application-aux-equations-integrales),
*Fund. Math.* 3 (1922), 133-181, Sec. 2, Thm. 6 (collected reprint,
pp. 330-331), proves existence by iteration in a complete normed setting.
In the metric formulation a self-map of a nonempty complete space with
uniform Lipschitz factor $0\le q<1$ has a unique fixed point $x_*$. The
triangle inequality gives $(1-q)d(x,x_*)\le d(x,Tx)$. If Eq. (15) specifies
a bounded linear scaled unilateral shift on a complete orthonormal basis,
$q=\alpha$ and only zero is fixed. A projection fixing a nonzero subspace
is not such a contraction.

A. M. Turing, [*On Computable Numbers*](https://theory.stanford.edu/~trevisan/cs172-07/turing36.pdf)
(1936), Secs. 5-7, separates a machine description from the universal
machine simulating it. S. A. Terwijn, [*Generalizations of the Recursion
Theorem*](https://arxiv.org/pdf/1803.10843) (2018), Thm. 1.1, restates
Kleene's result: in a standard numbering of partial computable functions,
every total computable index transformation $f$ has some $e$ with
$\varphi_{f(e)}=\varphi_e$, not necessarily $f(e)=e$. Neither theorem
guarantees a fixed code within C19's restricted rule set, convergence of
its updates, or admissibility under its externally specified evaluator.

## Review limits

The research papers above include standard background results; their authors
are not necessarily the originators. Melrose, Turer and Watrous are teaching
references. The original Weyl and Kleene proofs were not checked directly.
Still open are searches for the exact normalized parameterization with the
strict overlap filter, the coupled state-law curve, and the joint C21 model.
This review does not cover every extension, physical mapping or empirical
anchor. Neither component results nor gaps in this search establish novelty.

## Translation (Paper III v1.0)

IPT-001 and IPT-004 derive the elementary factor and geometric-error
arguments directly. IPT-002 specializes the inner-product identity; IPT-003
uses joint homogeneity, not an independent physical law. For IPT-005 to
IPT-008 use Watrous, [Chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf)
(Theorem 2.22, complete positivity and Kraus/Choi representations; trace
preservation is additional) and [Chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf)
(state discrimination and trace norm). The mixture and period-two embedding
are specified models, not results attributed to Watrous. No priority search
establishes uniqueness of this choice.

## Participation

RPD-003 uses the stacked observation matrix and known-input subtraction of
[Boyd, EE263 lecture 19](https://ee263.stanford.edu/archive/observ.pdf).
RPD-001 uses the states, channels and instruments of
[Watrous, chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf).
The ray metric, least squares and counting argument are standard. The contribution
is a worked comparison on the same restricted orbit with explicit failure cases.
The added control and pair rules are choices, not claims of priority.


## Observational closure

ROC-001/002 use the IPT-001 factor test. ROC-003 is deterministic
output minimization, not [Hopcroft's optimized algorithm](https://www.cs.cmu.edu/~cdm/resources/Hopcroft1971.pdf)
or the stochastic past equivalence of [Shalizi and Crutchfield](https://arxiv.org/abs/cond-mat/9907176).
ROC-004 uses [Boyd's observability space](https://ee263.stanford.edu/archive/observ.pdf)
with numerical cautions from [Higham, chapter 20](https://epubs.siam.org/doi/10.1137/1.9780898718027.ch20).
ROC-005/006 apply elementary Bezout identities and Gaussian characteristic
functions, not new algebra. For ROC-008/010 see [Watrous](https://cs.uwaterloo.ca/~watrous/TQI/)
and [Tishby et al.](https://arxiv.org/abs/physics/0004057) on channels and
task relevance. No priority claim. ROC-007/009/011/012 are scoped controls
and synthesis; see the [draft](../../paper/recursive-observational-closure/manuscript.md).
