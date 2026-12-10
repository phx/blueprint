# Added models, proofs and joint compatibility

## C06-C09: composition, observation and memory

**C06.** Add finite ordered binary trees. A leaf owns a finite vector and
local transition rules; a node owns two disjoint factors, their ordered
tensor vector and a pair of local rule descriptions. The interface exposes
the vector; no interaction or shared memory is inferred. Leaves have this
recursive type and joining two well-typed trees produces the same type,
so finite structural induction suffices. Code implements the vector
interface only (65536 coordinates max); no universal entity engine. This
construction assumes composition; it does not derive it from T and W,
or define infinite trees, cycles or spontaneous organization.

**C07.** Expand the coordinate sum of a tensor inner product and factor:
$\langle a\otimes b,c\otimes d\rangle=\langle a,c\rangle\langle b,d\rangle$.
Take self-products then absolute normalized values for multiplicative
norms and amplitudes. Identical local amplitudes give $s^N$, computed as
$\exp(N\ln s)$ for positive s with a zero-underflow flag. Separate alternatives
have no joint conserved norm budget. An infinite limit may be zero.
Nonlinear local dynamics has no automatic tensor extension on entangled
states. Even on products, two local equal-weight zero-phase swaps send
$e_0\otimes e_0$ to four entries of 1/2. In the fixed lexicographic ordering,
the four-sample roll, parent and gradient of $e_0$ all lie in the first two
coordinates. Thus **no** Eq. 18 parameters in that representation produce
the product output. Changing shift or encoding would change the question.

**C08.** Given matrices A,B on a common finite vector space, access is
$Af$ and access dimension is rank. If $B=QA$, then $\ker A\subseteq\ker B$
and rank B cannot exceed rank A. Conversely define $Q(Af)=Bf$ on the image;
kernel inclusion makes this well defined. Extend linearly on a complement.
Stacking adds row spaces, hence ranks add minus intersection dimension.
For (x,y) versus (y,z) these are 2+2-1=3, but neither alone determines
the other (test the missing coordinate). Numerical reconstruction uses
$BA^+$ at relative singular cutoff 1e-12 and tests the relative Frobenius
residual (absolute for zero target). Report singular values, retained
rank, condition and operator gain: a diagonal 1e-10 mode amplifies 1e-9
noise to 10; at cutoff 1e-8 it is dropped. No inference of perception.

**C09.** Apply the ray triangle inequality successively (choose optimal
phases along the path and apply the sphere inequality). Endpoint distance
is at most total length. The two independent choices of signed eighth
turns here mean **angles +/- pi/4** on C18. In two steps the four records
end at angles $-\pi/2,0,0,\pi/2$: three vectors, two rays, all paths
length $\pi/2$. The present state loses ancestry. The streaming API emits
parameter copies and outcomes, including first failure, by default at most
256, hard limit 4096. Recording a trajectory of n vectors costs O(nd);
a generator alone does not retain it. Succession is not a physical clock.

## C10-C12: stability and scale

**C10.** Assume a self-map on a nonempty complete metric space with
Lipschitz constant $0\le q<1$. Consecutive iterate distances decrease
geometrically; the tail is bounded by first omitted distance divided
by $1-q$. Completeness and continuity give a fixed limit; the contraction
inequality implies uniqueness. For $TF=F$, triangle inequality gives
$(1-q)d(F,F')\le d(F',TF')$. This is sharp: $T(x)=b+qx$ on the real line,
$F=b/(1-q)$. A scalar memory for a constant observed input b and zero
start is $M_n=b(1-q^n)/(1-q)$ by substitution. It is contractive in memory,
not a model of awareness. Large q near one weakens the residual bound.
A nonzero orthogonal projection is norm one and fixes its entire range.

**C11.** On $t,E>0$ use the multiplicative positive-real action
$(t,E)\mapsto(\lambda t,\lambda E)$ with inverse factor $1/\lambda$.
Equation (6) implies $b^{-uD}F(x,b^ut,b^uE)=F(x,t,E)$ for $b>0,b\ne1$,
$u=\log_b\lambda$. Differentiate at one for $C^1$ fields:
$tF_t+EF_E=DF$. Example $t^2 E$, D=3. This amplitude change is not W.
Quotienting by all positive scales discards the common scale, retaining
$t/E$; adding only integer translations of u leaves a circle of log phases
via $e^{2\pi i u}$. Neither adds a spatial axis. A lossy map lacks a group inverse.

**C12.** For a single $0<a<1$, $P_n=\prod_{k=1}^n(1+a^k)^{-1}$.
The positive log terms $\ln(1+a^k)\le a^k$ have summable tail, so $P_n$
decreases to a **positive** limit with
$0\le\ln P_n-\ln P_\infty\le a^{n+1}/(1-a)$. Solve this bound for the
depth; log1p and accurate summation reduce error. Floating bounds can
underflow, not certified enclosures. The implementation caps summation at
100000 terms; do not round a larger required depth down. Differentiate
$\sum_{n=1}^N a^n=a(1-a^N)/(1-a)$ then multiply by $-a\ln a$ for (44):
$-a\ln a[1-(N+1)a^N+Na^{N+1}]/(1-a)^2$. Add 4 to the original sum for
(45). Neither is the entropy/capacity assumption below.

Only **if** all d directions are accessible and the maximally mixed state
is covered by a bound B in nats, its d probabilities $1/d$ give
$\ln d\le B$. Thus $N\le\min(\lfloor e^B\rfloor,\lfloor s^{-2}\rfloor)$
for C04 under these assumptions. Compare logs instead of exponentiating.
A pure state has zero entropy for any d. Continuous rays are not a set
of mutually orthogonal registers. No map from (21) to such a state count
has been established.

## C13-C16: laws

**C13.** In finite complex dimension d the matrix units are orthonormal
under $\mathrm{Tr}(A^\dagger B)$, giving a complex space of dimension
$d^2$. Row flattening realizes this product. Neither nonlinear normalized
updates nor arbitrary infinite-dimensional unitaries belong automatically
(the latter have infinite sum of squared column norms). Under
$U'=VUV^\dagger$ with V unitary, $U'^\dagger U'=V U^\dagger U V^\dagger$;
trace cyclicity and similarity preserve HS norm and spectrum. Commuting
V gives no change, and Z can become -Z or X, failing strict law overlap.
$I_2$ and $\mathrm{diag}(\sqrt2,0)$ share HS norm but only one is unitary.
HS, spectral norm and expectation of H are different quantities.

**C14.** With Pauli Z,X, $L(t)=\cos t Z+\sin t X$ is self-adjoint.
$ZX+XZ=0$ and $Z^2=X^2=I$ give $L^2=I$, so period at most two.
HS overlap with Z is $|\cos t|$. Applied to $e_0$ the column is
$(\cos t,\sin t)$; **assuming** squared-coordinate measurements the
probabilities are their squares. Keeping H=Z fixed, its expectation
becomes $\cos(2t)$, and $[L,Z]$ need not vanish. Transport preparation,
observable and law together by V instead: adjacent $V^\dagger V$ cancel
in every expectation and commutators transform by conjugation. A complex
finite unitary has an eigenvector by the characteristic polynomial,
hence fails universal ray novelty.

**C15.** Repeated squaring gives $d_n=d_0^{2^n}$ by induction, not the
dimension of a unitary manifold or of space. Under C12's additional
assumption at every level, $2^n\ln d_0\le B$. For $d_0>1$ no base fits
when $B<\ln d_0$; otherwise maximum depth is
$\lfloor\log_2(B/\ln d_0)\rfloor$. At one the bound imposes no depth
limit but no strict ray change exists. Use exponent comparisons, not
dense towers. Budgets and logarithms are subject to rounding at equality.

**C16.** Write $f(s)=(\cos s,\sin s)$ and take $V=R_{\delta/2}$, the real
rotation equal to $\exp(-i\delta Y/2)$ for Pauli Y. Multiplication gives
$VL(t)V^*=L(t+\delta)$ and $L(t)f(s)=f(t-s)$. On the curve
$t=2s-\delta/2$ first conjugate, then apply the new law. This adds
$\delta/2$ to s and preserves the curve relation. Subtraction is the inverse.
For $0<\delta<\pi/2$ state and law overlaps are respectively
$\cos(\delta/2)$ and $\cos\delta$, strictly interior. Off curve, starting
at $(e_0,Z)$ gives angles $(\delta,\delta)$ after one valid step, then
$(\delta,2\delta)$: the state stalls. This is not universal closure.

## C19-C21: rules and compatibility

**C19.** A finite description i modulo 16 requires state $f(i\pi/8)$.
Increment first, evaluate $L(i'\pi/4-\pi/8)$ on the old state. This is
C16 at delta pi/4, hence closed in exact arithmetic. The evaluator,
domain and progression are supplied externally. Binary64 checks use
absolute tolerance 1e-12; no assertion of arbitrarily long numerical
closure. A code for selected laws is not a linear injection of all
$d^2$ coordinates into d for d>1.

**C20.** If a self-map G preserves J, induction gives
$J(G^{n+1}x)=J(G^nx)=J(x)$. Here use the vector of state norm and law
spectrum on C16, and the quadratic form below. The family L has the
same spectrum throughout but different fixed-basis predictions. Equality
of J defines an equivalence relation by equality of its values. A quotient
of a single level set by that relation is a singleton by definition.

**C21.** A nontrivial joint construction in the original sample domain.
Let S be the four-coordinate cyclic roll, $T=(I+S^2)/2$,
$H=2I+S+S^\dagger$. Since $S^4=I$, T is an orthogonal projection,
$[T,H]=0$ and H has eigenvalues 0,2,2,4. Duplicate the C18 pair:
$J(x,y)=(x,y,x,y)/\sqrt2$. Then $J^\dagger J=I$, $JJ^\dagger=T$,
$SJ=JX$. Thus the actual (18) with zero gradient and phase pi/2
intertwines via J with C18. The domain $J\mathscr M$ maps onto itself
and T fixes it, so (13) is exact there. On the range of T, the normalized
linear restriction is unitary **and** commutes with H, hence preserves
$\langle H\rangle$ (2 throughout this orbit). The same normalized matrix
is not unitary on the full ambient space. This H is chosen, not measured.
The projection is not the scaled basis shift in A05.

### Compatibility matrix

Dash = not supplied, not a pass. s denotes adjacent amplitude; fixed-basis
measurements are dimensionless. No row verifies (14), gauge or gravity
sectors. Only the C21 row claims joint (3), (10)-(13), (18)-(19).
C18 and C21 require exact domain restrictions, not arbitrary inputs.

| Model / domain | T | W or other update | H / conservation | Observation | Scale | Entropy |
|---|---|---|---|---|---|---|
| A03, finite nonzero fields | - | (18) partial; cancellation and s=0,1 | - | s | - | - |
| C02, swap seed | - | (18) averaging, can stall | - | coordinates | - | - |
| C03-04, alternatives | - | parameter choices / general orthogonal family | - | Gram | - | - |
| C05, cyclic d | - | normalized powers; strict separate | - | span | - | - |
| C06-07, product vectors | - | independent factors, not closed as one roll | - | factors | - | - |
| C08-09, finite access / paths | - | supplied records | - | linear / path length | - | - |
| C10, scalar memory | contraction | - | - | residual | - | - |
| C11, positive t,E | - | - | - | homogeneous amplitude | positive action | - |
| C12,C15, accessible d assumed | - | - | - | count | - | mixed, nats |
| C13-14, unitary family | - | conjugation, eigenrays fail | fixed Z can change expectation | projectors | - | - |
| C16,C19, curve / cycle | - | law first, strict on curve | - | state and law s | - | - |
| C17, real circle | - | rotation, onto | - | angle | - | - |
| C18, complex pair circle | - | (18) onto, strict | - | s | - | - |
| C21, period-two embedding of C18 | projection | (18) onto, strict | chosen H preserved | quadratic form | - | - |

Reduction to just T and W, closure across all levels and necessary emergence
remain open. Encoding extra rules inside two functions would not prove them.
