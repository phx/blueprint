# Recursive Observational Closure

*Predictive identity, hierarchical integration, and the limits of collective observation*

**Abstract.** Three clocks run six, ten and fifteen times as fast as a
hidden hand. No clock alone gives the hand's position on a full turn.
Together they do. Two exact decoding trees can nonetheless have sharply
different sensitivities to independent errors, a distinction that disappears
for a shared input error (ROC-005/006). On finite deterministic systems we
also compute the smallest set of classes preserving a chosen output forever.
Knowing this quotient does not tell an observer its current class (ROC-003/007).
These are engineered classical descriptions on specified domains.

## {{section:task}}. Equal for which question? (ROC-001)

Take a nonempty set $M$, total $W:M\to M$, and output $h:M\to Y$.
For a partial rule first restrict to a forward-invariant domain of defined
iterations. A task may ask for a feature $p$, the full state, the next
output, a finite sequence or all future outputs including the present.
Observers receive only declared messages and causal records. A hierarchy
here is a finite rooted acyclic graph of calibrated maps at one time;
feedback requires its own timing and state.

**Fiber criterion.** A decoder for $p$ on $h(M)$ exists iff $h(x)=h(y)$
implies $p(x)=p(y)$. Necessity follows by decoding both; sufficiency
by assigning $h(x)\mapsto p(x)$, independent of representative.
Take $p=h\circ W$ for autonomous evolution ({{target:III:section:fiber}},
IPT-001). A constant screen predicts itself, but on two equiprobable
states it misses at least half the identity questions. For linear $H,P,A$
on a finite real or complex vector space, taking differences gives
$\ker H\subseteq\ker P$ for recovery and $A\ker H\subseteq\ker H$ for
autonomy. These are whole-space tests, not necessary ambient rank
conditions on a restricted codebook.

## {{section:pool}}. What reaches the root? (ROC-002)

Stack aligned leaf matrices into $L$; let $H=CL$. Then
$\ker L\subseteq\ker H$ and rank cannot increase. Equality of kernels
means exactly that $C$ is injective on $\mathrm{im}\,L$: apply the
condition to differences. Invert there and extend linearly on a
complement to obtain $RH=L$; conversely this identity gives the reverse
kernel inclusion. For $Lx=(x,x)$ discarding the second copy is lossless,
but only on its actual image.

On reachable images the same decoder argument works without linearity.
Substitute $C_jW_{j-1}=W_jC_j$ successively to get $CW_0=W_mC$ for
$C=C_m\cdots C_1$. Composing local inverses down a lossless tree recovers
the joint leaf record. End-to-end closure does not imply local closure:
under $\mathrm{diag}(1,-1)$ each coordinate closes, yet their sum sends
$(1,0),(0,1)$ to 1 and next to $1,-1$. Discarding the sum gives a closed
constant root. For fair independent bits each input has both XOR labels
equally often, thus zero information about XOR; the pair determines it.
Local deletion destroys a joint task. These are separate controls, not
strict circle steps. Uncorrected offsets, axis permutations and clock
lags can also spoil an otherwise valid decoder (RPD-004).

## {{section:refinement}}. A smallest predictive partition (ROC-003)

**Theorem {{theorem:minimal}}.** Equality of $(h(W^n x))_{n\ge0}$ defines
the coarsest forward-compatible equivalence retaining $h$.

**Proof.** Sequence equality is an equivalence, with the current output
as first entry. Left shift preserves equality, so the class has both a
well-defined successor and an output decoder. Any compatible equivalence
retaining $h$ retains each iterate by induction; its classes therefore
refine these. Minimality concerns this task, not personal identity.

Start with present labels. At each round group states by the pair of
current block and successor block. Round $k$ captures exactly times
$0,\ldots,k$: the pair joins two overlapping strings starting one tick
apart. Equality of partitions makes all following rounds redundant.
For $N$ states there are at most $N-|P_0|$ strict splits counted by
round, plus the unchanged comparison. Canonical first-occurrence labels
avoid dependence on numbering. Expected linear hashing cost per round
gives quadratic worst horizon cost under constant-cost label lookup;
scanning stored rounds for all distinguishing times adds at most cubic
work and quadratic storage. This is not the optimized automaton algorithm
of {{ref:hopcroft}}. Stochastic predictive histories in {{ref:predictive}}
are distinct from this known-state deterministic quotient.

Independently follow each state pair until a mismatch or a repeated pair;
determinism makes repetition definitive. Exhaustive tests cover all 4,330
binary-labeled maps on one through four states, checking all competing
stable partitions and relabelings. This does not imply finite termination
on continuous domains.

At runtime use $B_0=h^{-1}(o_0)$ and
$B_{n+1}=W(B_n)\cap h^{-1}(o_{n+1})$. By induction these are exactly the
possible current states. Empty means inconsistent. Identify a class only
when all possibilities agree. No future sample or starting index enters
the filter.

## {{section:linear}}. Closure before or after pooling (ROC-004)

For fixed linear $A$ in dimension $d$ and row space $U$, set

$$
 \mathcal C(U)=\sum_{j=0}^{d-1} UA^j.
$$

Cayley-Hamilton expresses $A^d$ in lower powers, so this space is invariant.
It contains $U$ and is contained in every invariant extension by induction.
Thus it is extensive, monotone and idempotent. Distributing multiplication
over sums gives $\mathcal C(U+V)=\mathcal C(U)+\mathcal C(V)$. Repeated
pooling, exact basis compression and closure give the same root space
in any grouping. **Not intersections:** under a two-coordinate swap
each coordinate row generates the plane but their intersection generates zero.

For $U=\mathrm{row}(L)$ the annihilator is
$\bigcap_{j<d}\ker LA^j$, invariant by the same recurrence and largest
invariant subspace inside $\ker L$. Replacing $L$ by the desired task $P$,
containment of $\ker H$ in this intersection characterizes all-future task
recovery, not autonomous updating of $H$. This reuses {{ref:boyd}} and
{{target:IV:section:prediction}}. Added rows require sensors, a simulator
or correctly aligned history. They do not come free with $Lx$.

Cyclically permuting three coordinates gives ranks 1, 2, 3 from the first.
A fourth fixed coordinate stays hidden. In L1 the simulated rows give
zero prediction residual but relative state residual 0.5. Two rows
$(1,0),(1,10^{-14})$ under identity have exact rank two but effective
rank one at relative SVD threshold $10^{-12}$. We use rational elimination
and a separate singular-value check, not normal equations ({{ref:higham}}).

## {{section:harmonics}}. Three incomplete views (ROC-005)

Use {{target:I:equation:original-18}} with gradient contribution disabled
($\eta=0$), phase $\pi/2$ and cyclic shift. On the C18 circle
$f(t)=(\cos t,i\sin t)^T$, a coordinate swap $X$ gives the normalized
step $e^{i\theta X}$, $\theta=\operatorname{atan2}(\alpha,1-\alpha)$,
$0<\alpha<1$. Thus $t'=t+\theta$ with amplitude overlap $\cos\theta$.
C21 ({{target:II:section:joint}}) embeds by $Jf=(f,f)/\sqrt2$.
The four-sample shift satisfies $SJ=JX$, $J^\dagger J=I$,
$JJ^\dagger=T$ and $J^\dagger HJ=2I+2X$ for $H=2I+S+S^\dagger$;
expectation 2 is a chosen invariant, not physical energy.

With $Y_{01}=-i$, set $u=z+iy=e^{2it}$ so
$\rho=(I+yY+zZ)/2$ and $u'=\lambda u$, $\lambda=e^{2i\theta}$.
This classical phase has two calibrated real components, insensitive
to global phase of $f$. Powers of expectations are generally nonlinear
in density and not single-copy observables or quantum channels.
We use exact simulator labels here, synthetic sensor errors below.
Independent preparations and sequential measurement with backaction
({{target:IV:section:records}}) are different protocols, not data in this run.

**Theorem {{theorem:gcd}}.** For positive orders $m_i$, joint observations
$Q_{m_i}(u)=u^{m_i}$ are equivalent on the circle to $Q_g$,
$g=\gcd_i m_i$. Each evolves by multiplication by $\lambda^{m_i}$.
Hence waiting cannot distinguish identical harmonic records.

**Proof.** Equal outputs mean $w=v/u$ satisfies $w^{m_i}=1$ for every
$i$. Raising to integer Bezout powers and multiplying gives $w^g=1$;
conversely $g$ divides every order. A primitive $g$th root shows the
task $Q_r$ is recoverable exactly when $g$ divides $r$. On an $N$-grid
also impose $w^N=1$: use $\gcd(N,m_1,\ldots,m_s)$ instead. Thus $Q_{15}$
alone distinguishes four equally spaced phases. At half weight $Q_4$
is stationary despite strict motion. Repeated copies do not shrink fibers.

Write $a=Q_6,b=Q_{10},d=Q_{15}$. Elementary algebra gives

$$
 u=ab/d=a/(d/b)=(a^2/b)^8/d . \tag{ {{equation:trees}} }
$$

The intermediate messages $Q_5=d/b$ and $Q_2=a^2/b$ recover their
respective children by powers $(2,3)$ and $(3,5)$. The reconstructed
density on the encoded sector is $J\rho J^\dagger$, not arbitrary
Bloch data. H1 uses $t_j=j\pi/N$, $\theta=\pi/N$,
$\alpha=\sin\theta/(\sin\theta+\cos\theta)$, update $j+1$ modulo $N$.
For $N=30$ exact labels $mj\bmod30$ give the following counts:

~~~
Orders         6    10    15    6,10    10,15    6,10,15
Classes        5     3     2      15        6         30
States/class   6    10    15       2        5          1
~~~

This is exact classical classification, not perfect discrimination of
nonorthogonal specimens. A phase offset on just the first leaf multiplies
the flat result by the same offset; an uncorrected one-tick delay has
the same problem.

## {{section:noise}}. Equal answers, different errors (ROC-006)

Perturb leaf phases by $\varepsilon=(\varepsilon_6,\varepsilon_{10},
\varepsilon_{15})$. The flat and $Q_5$ decoders have unwrapped error
$w\cdot\varepsilon$ with $w=(1,1,-1)$, the specified $Q_2$ decoder
has $(16,-8,-1)$. Using $d/Q_2^7$ instead gives $(-14,7,1)$.
For component errors at most $e$, choosing their signs to match the
weights attains the respective bounds $3e,25e,22e$. Shortest circular
distance never exceeds $\pi$. Exact input identities $a^5=b^3$ and
$b^3=d^2$ can fail before compression. H2 saves both residual magnitudes;
a compressed message need not retain them.

For centered phase errors with symmetric positive semidefinite covariance
$\Sigma$, expanding the square gives variance $v=w^T\Sigma w$.
With joint Gaussian errors the characteristic function gives

$$
 \mathbb E |\widehat u-u|^2=2(1-\mathbb E\cos(w\cdot\varepsilon))
 =2(1-e^{-v/2}).
$$

Independent equal-variance errors give multipliers 3, 321 and 246.
If all readings instead derive from $ue^{i\delta}$, the errors are
$(6,10,15)\delta$; all three weight vectors have dot product one with
the orders. Every decoder returns that same perturbed source.
Treating shared noisy quadratures as independent sensors would be wrong.

H2 uses eight draws at each of 30 phases, standard deviation 0.08 rad
per independent slot or for the common base. Mean squared chord losses:

~~~
                          flat/Q5      Q2      alternative    central
Independent, analytical   0.01911    1.28398     1.08977         -
Independent, sample       0.02026    1.32037     1.13765      0
Common base, analytical   0.00639    0.00639     0.00639         -
Common base, sample       0.00688    0.00688     0.00688      0.00838
~~~

Central minimizes the sum of squared chord residuals over the same 30
candidates with unit weights, no extra samples and lowest-index tie break
within $10^{-12}$. It exploits a known grid. Zero errors here are not a
guarantee. No inverse, tree or residual score is claimed optimal.


## {{section:cycle}}. The carry trap (ROC-007)

At $N=8$, $\alpha=1-1/\sqrt2$. The ray returns in eight steps,
the vector in sixteen. Threshold ideal $z$ above $(1+1/\sqrt2)/2$
for the zero marker; the nearest margin is $(1-1/\sqrt2)/2$.
The high bit is one when the mean of $\cos(\pi/8)Y+\sin(\pi/8)Z$
is negative: $\sin(2t+\pi/8)$ has minimum absolute value $\sin(\pi/8)$
on this grid. Errors strictly inside these margins keep the labels;
finite shots need not. F records every block and the final unchanged round:

~~~
Output             Block counts           Worst readings to know class
Zero marker        2 3 4 5 6 7 8 8                    7
Parity             2 2                                1
High bit           2 4 6 8 8                          4
~~~

A marker fixes phase immediately; seven zeros leave one possibility,
six still leave two. Parity identifies only a four-state set but toggles
exactly. The high bit changes every fourth step, so four samples locate
phase; three equal samples still have two possible endings.
All eight predictive states need three bits; the live belief set can
instead use an eight-bit mask and a temporary next mask.

Write $j=b_0+2b_1+4b_2$ and $c=b_0\land b_1$. The next high bit is
$b_2\oplus c$. Yet $j=1,2$ both send $(b_2,c)=(0,0)$, followed by
$(0,0),(0,1)$: their high bits two steps later differ. Even a central
decoder receiving only those two bits cannot roll this summary forward.
Sending the full lower pair with the high bit permits ordinary addition
modulo eight. Parity alone cannot answer the high-bit question.

## {{section:depth}}. Layers versus ticks (ROC-008)

Stack the IPT-006 channels of {{target:III:section:windows}}:

$$
 \Phi_a(\rho)=(\rho+aX\rho X)/(1+a),\qquad
 K_d=\prod_{j=1}^d(1-a_j)/(1+a_j).
$$

Each convex mixture of unitary conjugations is completely positive and
trace preserving (CPTP); composing Kraus families gives the same property
({{ref:watrous}}, chapter 2). Each commutes with the rotation and
multiplies $Y,Z$ by its factor since conjugation negates both.
The circle radius becomes $K_d$ and the trace distance of neighbors is
half the chord, $K_d|\sin\theta|$, by the two opposite eigenvalues of
the difference. The intertwiner $SJ=JX$ transports this calculation.

For interior weights the inverse amplifies transverse errors by $1/K_d$.
For nonempty stacks it sends pure positive $Z$ to eigenvalues
$(1\pm1/K_d)/2$, one negative. Algebraic inversion is not a positive
recovery channel on all inputs. With half weights, depth two yields
radius $1/9$ on every fresh frame; feeding that stack back three times
gives $1/729$. In T1 the computed density loses contrast by depth 64;
$3^{-700}$ underflows in binary64 although its logarithm remains finite.

## {{section:bounds}}. What errors survive? (ROC-009)

Let layer $C_j$ be $\ell_j$-Lipschitz on all compared reachable pairs
and let $\|C_jW_{j-1}z-W_jC_jz\|\le\epsilon_j$ uniformly there.
Insert the intermediate $C_j W_{j-1}$ applied to the previous representation.
The triangle inequality gives $D_j\le\ell_jD_{j-1}+\epsilon_j$,
$D_0=0$. Substitution and then IPT-004 with $K$-Lipschitz final update give

$$
 D_m\le\sum_{j=1}^m\epsilon_j\prod_{r>j}\ell_r,\qquad
 e_n\le K^ne_0+D_m\sum_{q=0}^{n-1}K^q .
$$

Separately, data errors $\delta_j$ obey the same layer recursion, giving
$E_0\prod_j\ell_j+\sum_j\delta_j\prod_{r>j}\ell_r$ as upper bound.
For sharp scalar examples on the real line take $C_jx=\ell_jx$,
$W_jx=Kx+b_j$, $b_0=0$, $b_j=\ell_jb_{j-1}+\epsilon_j$.
All offsets add with the same sign. Scales 2 and 1/2 with defects
1/4 and 1/8 yield 1/4 overall. Sample maxima alone cannot certify
uniform constants.

If $|v-ku|\le\delta<k$ for unit $u$, insert $v/k$ and use
$||v|-k|\le\delta$ to bound $|v/|v|-u|\le2\delta/k$.
Factoring the difference of unit powers bounds amplification by the
order. Opposite tiny inputs normalize two units apart; no uniform
extension through zero exists. We reject unresolved amplitudes.

## {{section:resources}}. Count the edges (ROC-010)

For finite variables with a specified law and Markov chain source to
messages to result, the mutual information chain rule gives
$I(S;Y)=I(S;Z)+I(S;Y\mid Z)$, hence no gain by processing alone.
See {{ref:watrous}}, chapter 5, and the relevance problem in {{ref:bottleneck}}.
Uniform phase labels give $\log_2$ of the number of equal-sized blocks
in bits; one bit is $\ln 2$ nats. This is not rank, physical dimension
or an area law. Counting words requires $\lceil\log_2 M\rceil$ bits
for $M$ alternatives, not a guarantee of distinguishability.

On the 30-grid the alphabets for orders 6, 10, 15, 2, 5 and 1 have
sizes 5, 3, 2, 15, 6 and 30, needing 3, 2, 1, 4, 3 and 5 bits.
Use synchronized, fixed-width, one-shot messages; count every edge.

~~~
Graph       Root input    Total bit-edges   Rounds    Root decoded
Flat             6               6             1          5
Via Q5           6               9             2          5
Via Q2           5              10             2          5
~~~

With separate input and output buffers allocated per node, peak node
and total allocated message bits are respectively 11/17, 11/23 and
10/25 (leaf buffers total six; internal buffers zero, six or nine).
Arithmetic uses two modular sums for flat or the first tree, plus two
constant multiplications for the second. Fixed encoding rules divide
residues by their alphabet spacing; no stored dictionary is needed.

For continuous phases use $2^b$ bins centered at multiples of
$2\pi/2^b$ modulo a turn, nearest with ties forward ($1\le b\le24$).
Worst circular error is $\delta_q=\pi/2^b$. With one rounded internal
edge the phase bounds become $3e+\delta_q$ and $25e+8\delta_q$;
add $\delta_q$ separately for a rounded root. No independence is needed.
With all messages rounded, flat costs $3b$ bit-edges, trees $4b$,
with root inputs $3b,2b$ and decoded size $b$. Under the same buffer
convention peak/total are $4b/7b$ and $3b/9b$. H2 at six bits gives
maximum wrapped errors 0.072 and 0.890 radians on this grid for the two trees.

## {{section:design}}. Bounded observer search (ROC-011)

B1 enumerates all 20 three-slot multisets from orders 6, 10, 14, 15.
Six bits per phase, independent Gaussian errors as in H2 before rounding.
Reuse each case's slot errors across designs. Minimize calibration mean
squared chord loss on the recovered grid point and exact ambiguity,
retaining every nondominated tie. Use eight draws per phase, calibrate
on even indices and evaluate on odd ones with a separate seed. No index
is a decoder input. The residual rule still searches **all** indices.

The calibration frontier contains $(6,10,15),(6,14,15),(10,14,15)$
and $(14,14,15)$. All four also had zero errors on 120 held-out cases
each. Triples $(6,6,6)$ and $(6,10,14)$ tied across candidate phases
in every case; with the stated tie rule their test losses were 2 and
about 2.13. Eight random multiset selections with replacement averaged
1.55 on those same tests. Dropping slot three of $(6,10,15)$ after
transmission restores the pair ambiguity despite spending 18 bits.
No missing or rejected trials. These are finite comparisons, not a
guarantee under a new noise process.

A centralized triple costs 18 incoming and transmitted bits in one
round; single/pair baselines cost 6/12. For $r$ slots the root needs
$6r+5$ message bits and total buffers $12r+5$. The grid scan takes
$30r$ residual terms per case, 432,000 over both triple splits.
Random baselines reuse the scores. The vectorized implementation also
uses a $30r$ complex128 bank, 30 binary64 scores, residual temporaries
and tie indices; these are not traffic. H2 uses unquantized complex128
samples instead of six-bit codes; a transmitted phase then costs 128
bits per edge with the same graph counts. Fixed grid, orders, unit
weights and shared calibration are setup, not sent. No fitted parameters,
history or warm-up in these comparisons. An unrestricted center can
simulate either tree; a smaller last hop need not save total resources.

## {{section:evidence}}. Compatibility and replay (ROC-012)

Change the law using the controller machinery of {{target:IV:section:feedback}}:
rotate by half-angle $\pi/4+(\pi/16)\operatorname{Im}u$ in the source.
The interval $[3\pi/16,5\pi/16]$ preserves strict steps. But $u=\pm i$
agree on $Q_2=-1$ and give next squares $e^{\pm i\pi/4}$.
This refutes unconditional portability of the quotient, not fixed-law closure.

**Table {{table:scope}}.** Extension to {{target:IV:table:scope}}.
All circle readouts inherit the unchanged moving source, not its norm
or strict overlap as properties of the messages. No physical constraints
are identified. Dash means inapplicable, unknown means unproved.

~~~
Model / protocol       Closure or recovery           Limit / dynamics
Generic (18)           test each step                H unknown; partial
C18, C21 unitary       invertible on circle          fixed support, H=2
Ideal powers           closed, gcd ambiguity         isometry; not CPTP data
Exact trees            invert on image               calibrated; finite costs
Independent errors     no exact coherent inverse     weight-sensitive
Common error           same shifted answer           base error remains
Grid thresholds        quotient predicts             margins, not one copy
Channel stack          covariant, attenuated         CPTP; inverse not positive
Belief update          causal with incoming symbol    many-to-one; finite mask
Feedback               strict, H=2, Q2 fails         added law; not fixed U
~~~

The unitary and its controlled steps preserve source norm and chosen
expectation on this sector. Fixed rotation is neutral, not attracting.
The feedback lift has derivative at least $1-\pi/8>0$ and degree one,
so remains invertible. Classical maps are not assigned quantum channel
status. See the [earlier matrix](../../docs/extensions/JOINT_MODELS.md#compatibility-matrix).

**Open question.** Can a system discover useful descriptions under
limited access? The exact hierarchy (ROC-005) and finite search (ROC-011)
supply the sensors and rules. Neither establishes spontaneous emergence,
a new physical law, consciousness or identification of an unknown update.

[Project](https://github.com/phx/blueprint), [series](../../paper/README.md),
[claims](../../data/extension_claims.json), [implementation](../../code/core/observational_closure.py),
[tests](../../code/tests/test_observational_closure.py),
[raw H1/H2, F, L1, T1, D1 and B1](../../artifacts/observation-v1/data.json),
[parameters and source hashes](../../artifacts/observation-v1/manifest.json).
F combines refinement, filter and carry controls. Binary64, relative
SVD and absolute tie tolerance $10^{-12}$; seeds 5101 through 5104.

~~~
.venv/bin/python experiments/observation_run.py --check
.venv/bin/python tools/research_publication.py check
~~~

[Validation](../../data/publication/validation.json) and [inventory](../../data/publication/build.json).
AI assisted drafting, implementation and audit. Independent review is open.

{{validation}}
