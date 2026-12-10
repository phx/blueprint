# Constructions and proof obligations

Notation and the corrected strict step are in [the specification](FORMAL_SPEC.md).
The statements below concern finite models unless expressly labeled otherwise.

## C01. What changes?

Write $z=\langle f,g\rangle$. The squared distance after multiplying g by
$e^{i\chi}$ is $R^2+H^2-2\Re(e^{i\chi}z)$ for norms R,H. Maximize the
real part at $|z|$ (any phase if zero). For equal norms this gives aligned
chord $R\sqrt{2(1-s)}$; ordinary distance instead uses $\Re z$. For positive
real inner product both equal $2R\sin(\theta/2)$, $\theta=\arccos s$.
The acute angle is the minimum real-sphere angle of unit representatives;
the quotient distance is well defined because phases act isometrically.
Implementation uses atan2 of orthogonal and parallel lengths, reporting
unclipped overlap. Neither constant norm nor vector distance guarantees
ray motion. A phase alone can give distance 2R.

## C02. Averaging

With swap X and zero phase/gradient the matrix $(1-a)I+aX$ acts by
$1,r=1-2a$ on $v_\pm=(1,\pm1)/\sqrt2$. Positive intermediate scalings
cancel after normalization. Starting at $(1,0)$ gives
$(v_++r^n v_-)/\sqrt{1+r^{2n}}$, tending to $v_+$ as $|r|<1$.
Negative r alternates the difference component. At half weight, step two
is collinear; the minus seed instead cancels on step one. Both eigenrays
fail strict novelty whenever defined. This is a normalized orbit result,
not an infinite strict trajectory or a universal attractor claim.

## C03-C04. Alternatives and bounds

For seed $(1,0)$ and shift X at zero gradient, normalize
$(1-a,a e^{i\phi})$. With $p=a^2/((1-a)^2+a^2)$ two outputs have inner
product $1-p+p e^{i\Delta}$. Its square modulus is
$1-4p(1-p)\sin^2(\Delta/2)$, zero exactly at half weight and opposite
phases. Then each overlaps the parent by $1/\sqrt2$. Different settings
are alternatives, not spontaneous branching.

For orthonormal children, subtract the parent's orthogonal projection
onto their span. The squared residual is $1-\sum s_j^2\ge0$ for a unit
parent. Hence $N\le\min(d,\lfloor s_{\min}^{-2}\rfloor)$ for a uniform
positive minimum. The uniform parent on N axes attains equality in Bessel;
this need not be realizable by (18). At d=1 strict novelty is impossible.
In infinite dimension normalize the sequence $(2^{-j})_{j\ge1}$: every
axis has positive overlap but the infimum is zero.

## C05. Occupied directions

For the same zero phase/gradient specialization and forward shift S, the
binomial theorem gives $A^n e_0=\sum_{k=0}^n{n\choose k}(1-a)^{n-k}a^ke_k$
before wraparound. The first m columns have triangular leading block with
determinant $a^{m(m-1)/2}$, unchanged in rank by nonzero rescalings.
Cyclic columns have nonnegative entries summing to one before normalization,
so never vanish. Exact cumulative dimension is $\min(n+1,d)$ even after
wraparound. For the unilateral shift on square-summable sequences every
finite prefix has the same triangular minor, giving n+1 with no wrap.
This concerns normalized iterates, not strict admissibility. A shrinking
singular value can fall below a declared relative cutoff (default 1e-12);
effective rank, support and spatial dimension are different questions.

## C17-C18. A moving invariant set

For $0<\theta<\pi/2$, rotation sends the real unit circle onto itself
by parameter translation with inverse subtraction. Every adjacent inner
product is $\cos\theta$ and no point is fixed. Likewise for swap X, eta=0,
phase $\pi/2$, $A=(1-a)I+iaX$ gives
$A^\dagger A=((1-a)^2+a^2)I$ since $X=X^\dagger$, $X^2=I$.
Here only, normalization reduces to a single linear unitary
$U=\cos\theta I+i\sin\theta X=\exp(i\theta X)$ with
$\theta=\operatorname{atan2}(a,1-a)$. Multiply by
$F(t)=(\cos t,i\sin t)$: the addition formulas give $F(t+\theta)$;
$U^\dagger$ gives $F(t-\theta)$. Thus the restricted strict domain maps
onto itself, with norm one, overlap $\cos\theta$ and distance
$2\sin(\theta/2)>0$. This is a real one-dimensional curve in complex
dimension two, not the whole sphere: swap eigenrays have overlap one.

Return requires $n\theta=0$ modulo $2\pi$ for vectors and modulo $\pi$
for rays. At a=1/2 the angle is $\pi/4$, so $U^4=-I$, $U^8=I$ with
minimal ray/vector periods four/eight. For $\theta=\pi/(2\sqrt2)$ choose
$a=\sin\theta/(\sin\theta+\cos\theta)$. The ratio to pi is irrational
(otherwise the ratio would imply rationality of $\sqrt2$, contradicting parity after
squaring a reduced fraction). Hence no period. Density follows by
[Turer, Theorem 3.1](https://math.uchicago.edu/~may/REU2019/REUPapers/Turer.pdf)
with turn $\theta/(2\pi)$; the ray quotient is continuous. Rotation
preserves arc length, hence normalized arc measure, independently of the
set-equality argument. No attraction, convergence, randomness, physical
clock or entropy production follows. Floating samples prove no irrationality.
