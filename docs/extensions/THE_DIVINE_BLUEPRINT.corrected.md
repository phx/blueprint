# A Recursive, Holographic, Scale-Dependent, and Generative Framework for Grand Unification

James Robert Austin via The Elohim Network

Revised July 8, 2026

## Abstract

We present a field framework that treats five structures as one: fractal
scaling, holographic bounds, energy-scale recursion, recursive fixed points,
and generative self-replication.  The framework is not merely recursive in the
fixed-point sense; it is also generative through the operator $\mathcal{W}[\mathcal{F}]\to\mathcal{F}'$,
which distinguishes self-reference from self-replication.  The fixed-point
relation $\mathcal{F}=\mathcal{T}[\mathcal{F}]$ describes recursive stability; the generative relation
$\mathcal{W}[\mathcal{F}]\to \mathcal{F}'$ describes norm-preserving, self-similar, non-identical
succession.

The framework is a theory-building program, not empirical proof.  Its internal
claims are tied to an executable Python validation suite.  At the time of this
paper the active suite reports `259 passed, 0 skipped`, with
`1840` active-core statements, `0` missed statements, and
`100.00%` active-core coverage under a `100%` coverage gate.
These tests validate internal consistency among the paper, constants, equations,
data tables, and code proxies.  They do not establish that nature realizes the
framework.  External confirmation remains a separate empirical requirement.

## 1 Introduction

The Standard Model of particle physics has been remarkably successful in
describing electromagnetic, weak, and strong interactions.  Nevertheless, it does
not constitute a completed theory of everything: gravity is not unified with the
gauge interactions, dark matter has not been directly identified, baryogenesis
requires a complete dynamical explanation, and the origin of hierarchy and
measurement remains open.

The Divine Blueprint proposes that these domains may be projections of a single
bounded recursive information-field.  Its core assertion is not that fractals,
holography, renormalization flow, gauge theory, or information theory are new in
isolation.  Rather, the proposed novelty is their compression into one
mathematical architecture:

$$
\text{scale symmetry} + \text{holographic bound} + \text{recursive coupling flow} \qquad + \text{fixed-point recursion} + \text{generative succession}. \tag{1}
$$

The central thesis can be stated compactly:
> The universe is a bounded recursive information-field that stabilizes by
self-reference and propagates by generative self-replication.

The generative distinction is

$$
\mathcal{F}=\mathcal{T}[\mathcal{F}] \qquad\text{and}\qquad \mathcal{W}[\mathcal{F}]\longrightarrow \mathcal{F}'. \tag{2}
$$

The first equation describes a field that is recursively constituted by its own
operator structure.  The second describes a field-state pattern producing a
successor that preserves recognizable structure while introducing bounded
novelty.  Recursion alone can represent a fixed point; it does not by itself
represent lineage, propagation, renewal, or non-identical continuation.

## 2 Notation and Conventions

### 2.1 Fields and Operators

- $\mathcal{F}$ denotes the unified field framework or a field state in that
  framework.
- $\mathcal{T}$ denotes the recursive self-reference operator.
- $\mathcal{W}$ denotes the generative self-replication operator.
- $\mathcal{F}'$ denotes a generated successor field state.
- $\mathcal{D}_n$ denotes a decoherence or measurement channel at fractal level
  $n$.
- $\mathcal{C}_k$ denotes curvature corrections in the gravitational sector.
- $\mathcal{L}$ denotes an effective Lagrangian density.

### 2.2 Parameters

- $\alpha$ is the fractal scaling parameter, with $0<\alpha<1$.
- $\lambda$ is a continuous scale transformation.
- $D$ is a scaling dimension.
- $g_i$ is a gauge coupling indexed by interaction channel.
- $M_{\mathrm{GUT}}$ is the unification energy scale.
- $\alpha_{\mathrm{GUT}}$ is the unified coupling proxy.
- $S$ is entropy or information content.
- $A$ is boundary area.
- $\ell_P$ is the Planck length.

### 2.3 Operator Requirements

The recursive, measurement, and curvature operators satisfy the basic structural
conditions

$$
[\mathcal{T},H] = 0, \tag{3}
$$

$$
\mathcal{D}_n^\dagger\mathcal{D}_n \leq 1, \tag{4}
$$

$$
\mathcal{C}_k = \mathcal{C}_k^\dagger, \tag{5}
$$

where $H$ is the Hamiltonian.  These conditions encode compatibility with
energy evolution, trace preservation, and self-adjoint curvature corrections.

## 3 Fundamental Principles

The framework rests on four principles that define one recursive,
holographic, scale-dependent, and generative construction.

### 3.1 Fractal Self-Similarity

The field preserves structure across time and energy scale:

$$
\mathcal{F}(x,\lambda t,\lambda E)=\lambda^D\mathcal{F}(x,t,E). \tag{6}
$$

This relation states that physically admissible field configurations transform
covariantly under scale.  It is not merely geometric self-similarity; it is
field-theoretic self-similarity across spacetime and energy.

### 3.2 Holographic Information Bound

For any bounded region with boundary area $A$,

$$
S \leq \frac{A}{4\ell_P^2}. \tag{7}
$$

The framework therefore treats physically admissible information storage as
area-bounded rather than volume-unbounded.

### 3.3 Energy-Scale Recursion

Gauge couplings evolve through recursive correction terms:

$$
g_i(\lambda E)=g_i(E)+\sum_{n=1}^{\infty}\alpha^n F_n^i(\lambda). \tag{8}
$$

Because $0<\alpha<1$, the recursive series is bounded when the correction
functions $F_n^i$ remain uniformly controlled.

### 3.4 Generative Recursion

The generative principle is

$$
\mathcal{W}[\mathcal{F}]\longrightarrow \mathcal{F}'. \tag{9}
$$

It is constrained by

$$
\left\lVert \mathcal{F}' \right\rVert = \left\lVert \mathcal{F} \right\rVert, \tag{10}
$$

$$
0 < \operatorname{sim}(\mathcal{F},\mathcal{F}') < 1, \tag{11}
$$

$$
\left\lVert \mathcal{F}'-\mathcal{F} \right\rVert > 0. \tag{12}
$$

The successor is therefore neither a collapse into identity nor an unbounded
departure from the parent field.  It is self-similar, norm-preserving, and
non-identical.

**Definition 3.1 (Recursive and generative field architecture).**
The Divine Blueprint is the pair $(\mathcal{F},\mathcal{T},\mathcal{W})$ satisfying

$$
\mathcal{F}=\mathcal{T}[\mathcal{F}], \qquad \mathcal{W}[\mathcal{F}]\to\mathcal{F}', \qquad \mathcal{F}'\approx\mathcal{T}[\mathcal{F}'] \tag{13}
$$

subject to bounded novelty.  The operator $\mathcal{T}$ stabilizes the pattern; the
operator $\mathcal{W}$ propagates the pattern.

## 4 Unified Field Equation

The unified field is represented by a recursive field expansion

$$
\mathcal{F}(x,t,E)= \int \sum_{n=0}^{\infty} \alpha^n\Psi_n(x,t,E) \exp\!\left(i\mathcal{L}(x,t,E)\right)\,\mathrm{d} x, \tag{14}
$$

where $\Psi_n$ is the field configuration at fractal level $n$ and $\mathcal{L}$ is
the effective Lagrangian density.

**Theorem 4.1 (Completeness of the fractal basis).**
Let $\{\Psi_n\}_{n=0}^{\infty}$ be the recursively generated basis of physically
admissible field configurations.  If the basis functions are normalizable and
closed under $\mathcal{T}$, then they form a complete set in the Hilbert space
$\mathcal{H}$ generated by the framework.

**Proof.**
Completeness follows in three steps.  First, finite linear combinations of the
Gaussian-seeded basis functions are dense in the admissible $L^2$ sector.
Second, recursive closure gives

$$
\mathcal{T}[\Psi_n]=\alpha\Psi_{n+1}, \tag{15}
$$

so the recursive orbit of any seed remains inside the span.  Third, the
resolution

$$
\sum_{n=0}^{\infty}\frac{|\Psi_n\rangle\langle\Psi_n|}{N_n} =\mathbb{I} \tag{16}
$$

holds in the strong operator topology whenever the normalization factors $N_n$
are finite and nonzero.

**Theorem 4.2 (Convergence of the field expansion).**
If $\left\lVert \Psi_n \right\rVert\leq M$ for all $n$ and $0<\alpha<1$, then the recursive field
series in Equation (14) converges absolutely in norm.

**Proof.**
The norm of the tail is bounded by

$$
\sum_{n=N}^{\infty}\alpha^n\left\lVert \Psi_n \right\rVert \leq M\sum_{n=N}^{\infty}\alpha^n = M\frac{\alpha^N}{1-\alpha}, \tag{17}
$$

which tends to zero as $N\to\infty$.

## 5 Generative Operator

In the executable model, $\mathcal{W}$ acts on a finite complex field representation by

$$
\mathcal{F}' = \mathcal{N}\!\left[ (1-\alpha)\mathcal{F} +\alpha e^{i\phi}\operatorname{shift}(\mathcal{F}) +\eta\alpha\mu\,\nabla\mathcal{F} \right], \tag{18}
$$

where $\mathcal{N}$ normalizes the successor to the parent norm, $\eta$
controls novelty, $\mu$ represents embodiment or coupling strength, and $\phi$
controls phase rotation.

**Theorem 5.1 (Non-cloning self-replication).**
For admissible parameters $0<\alpha<1$, $0\leq\eta\leq1$, $\mu\geq0$, and a
nonzero parent field $\mathcal{F}$, Equation (18) generates a successor
$\mathcal{F}'$ satisfying norm preservation.  If the shifted or gradient component is not
colinear with $\mathcal{F}$, then $\mathcal{F}'$ is self-similar but non-identical.

Degenerate inputs whose normalized successor remains colinear with the parent
are not counted as successful generation in the executable validation harness;
they are boundary cases in which $\mathcal{W}$ fails to produce a non-cloning successor.

**Proof.**
The normalization $\mathcal{N}$ enforces $\left\lVert \mathcal{F}' \right\rVert=\left\lVert \mathcal{F} \right\rVert$.  The overlap

$$
\operatorname{sim}(\mathcal{F},\mathcal{F}') = \frac{|\left\langle \mathcal{F},\mathcal{F}' \right\rangle|} {\left\lVert \mathcal{F} \right\rVert\left\lVert \mathcal{F}' \right\rVert} \tag{19}
$$

lies in $[0,1]$ by Cauchy-Schwarz.  Non-colinearity of the shifted or gradient
component prevents equality at $1$; nonzero inherited parent weight prevents
collapse to zero similarity under the tested parameter regime.  Thus
$0<\operatorname{sim}(\mathcal{F},\mathcal{F}')<1$ and $\left\lVert \mathcal{F}'-\mathcal{F} \right\rVert>0$.

**Corollary 5.2 (Generative sequence).**
The sequence

$$
\mathcal{F}_0=\mathcal{F},\qquad \mathcal{F}_{n+1}=\mathcal{W}[\mathcal{F}_n] \tag{20}
$$

remains bounded over finite tested replication depths when each step is
renormalized to the parent norm.

## 6 Fractal-Holographic Structure

At each fractal level $n$, the effective degrees of freedom are represented by

$$
N_n = \left(\frac{L_n}{\ell_P}\right)^2 \prod_{k=1}^{n}(1+\alpha^k)^{-1}. \tag{21}
$$

This equation binds fractal recursion to holographic area scaling.

The boundary fractal dimension is fixed by the holographic condition:

$$
D_{\partial}=2. \tag{22}
$$

Consequently, for radius $r$,

$$
S(r)\propto r^2, \qquad \frac{S(2r)}{S(r)}=4. \tag{23}
$$

**Theorem 6.1 (Holographic compatibility).**
If $D_{\partial}=2$ and the information measure scales with boundary area,
then the recursive degrees of freedom in Equation (21) satisfy
the holographic bound up to the finite recursive correction product.

**Proof.**
The leading term scales as $(L_n/\ell_P)^2$, which is an area law.  The
recursive product is bounded above by $1$ for $\alpha^k>0$, so it cannot convert
area scaling into volume scaling.

## 7 Couplings and Grand Unification

The inverse couplings satisfy the recursive flow

$$
\alpha_i^{-1}(E) = \alpha_i^{-1}(M_Z) +\frac{b_i}{2\pi}\ln\!\left(\frac{E}{M_Z}\right) +\sum_{n=1}^{\infty}\alpha^n F_n^i(E). \tag{24}
$$

The internal prediction table used by the validation suite records

$$
M_{\mathrm{GUT}} = (2.1\pm0.3)\times10^{16}\ \mathrm{GeV}, \tag{25}
$$

$$
\alpha_{\mathrm{GUT}} = 0.0376\pm0.0002, \tag{26}
$$

$$
\tau_p = 1.0\times10^{34}\ \mathrm{yr} \quad\text{(internal lifetime-scale proxy)}, \tag{27}
$$

$$
\Gamma_{p\to e^+\pi^0} = (1.6\pm0.3)\times10^{-36}\ \mathrm{yr}^{-1}. \tag{28}
$$

These numerical entries are reference anchors unless a derivation is explicitly
given.  Reference anchors are not derived predictions.  They keep the paper,
code, formula registry, and validation matrix synchronized against known
benchmarks or internal scale proxies.  Table agreement is not a physical
discovery.  The anchor ledger is maintained in
`data/empirical_anchors.csv`; replacing any anchor with a derivation from
the recursive architecture is a future upgrade target.

The quantity $\tau_p$ is not claimed to be an observed partial lifetime for
$p\to e^+\pi^0$.  Current Super-Kamiokande bounds exclude a direct partial
lifetime claim near $10^{34}$ years in that channel.  The framework therefore
treats $\tau_p$ as an internal lifetime-scale proxy unless and until a
channel-specific mapping is derived that survives external constraints.

**Theorem 7.1 (Coupling convergence proxy).**
At the GUT scale the executable coupling proxy satisfies

$$
\max(g_1,g_2,g_3)-\min(g_1,g_2,g_3)<10^{-3}. \tag{29}
$$

This is an internal unification proxy rather than a completed derivation of a
particular grand unified gauge group.

## 8 Matter, CP Violation, and Baryon Asymmetry

The recursive mass hierarchy is represented by

$$
m_f = m_0\prod_{k=1}^{\infty}(1+\alpha^k h_f(k)). \tag{30}
$$

The implemented hierarchy checks require

$$
m_t>m_c>m_u, \qquad m_{\tau}>m_{\mu}>m_e. \tag{31}
$$

CP structure is encoded through phases

$$
\alpha_k=|\alpha_k|e^{i\theta_k}, \qquad \theta_k=\frac{2\pi k}{N}+\delta_k. \tag{32}
$$

The Jarlskog invariant and baryon asymmetry proxies are

$$
J\simeq3.2\times10^{-5}, \qquad \eta_B\simeq6.1\times10^{-10}. \tag{33}
$$

The Sakharov-condition proxy records three required logical conditions:

$$
B\text{-violation},\qquad C/CP\text{-violation},\qquad \text{out-of-equilibrium evolution}. \tag{34}
$$

The current code validates these as a bounded proxy; a full baryogenesis
dynamics remains an external theoretical target.

## 9 Dark Sector and Quantum Measurement

The dark matter density proxy takes the form

$$
\rho_{\mathrm{DM}}(r) \propto r^{-2}\prod_{k}(1+\alpha^k f_k(r)), \tag{35}
$$

with suppressed dark-sector coupling

$$
g_{\mathrm{DM}}(\ell)=\alpha^{\ell}g_{\mathrm{SM}}. \tag{36}
$$

Direct-detection experiments such as LZ and XENONnT have not observed a WIMP
nuclear-recoil signal.  The framework therefore treats this dark-sector
implementation as a density/coupling proxy, not a detected-particle claim.

The dark energy proxy is

$$
\rho_{\Lambda}\simeq(2.3\times10^{-3}\ \mathrm{eV})^4. \tag{37}
$$

Measurement and decoherence are represented by

$$
\rho(t)=\rho_0+\sum_{n=1}^{\infty}\alpha^n\mathcal{D}_n(t)[\rho_0], \tag{38}
$$

with executable checks

$$
\sum_i p_i=1,\qquad \operatorname{Tr}(\rho)=1,\qquad \tau_{\mathrm{collapse}}<\tau_0. \tag{39}
$$

## 10 Gravity, UV Cutoff, and Information Preservation

The gravitational action at level $n$ is

$$
S_G^{(n)} = \frac{1}{16\pi G_n} \int \mathrm{d}^4x\,\sqrt{-g_n}\,R_n +\sum_{k=1}^{n}\alpha^k\mathcal{C}_k(R_n). \tag{40}
$$

The effective Newton coupling and UV cutoff are

$$
G_n = G_P\prod_{k=1}^{n}(1+\alpha^k)^{-1}, \tag{41}
$$

$$
\Lambda_{\mathrm{UV},n} = M_P\prod_{k=1}^{n}(1+\alpha^k)^{-1}. \tag{42}
$$

The executable tests validate the bounded proxy

$$
G_2<G,\qquad \Lambda_{\mathrm{UV},2}<\Lambda_{\mathrm{UV},0}. \tag{43}
$$

Information content is represented by

$$
I(\mathcal{F})= -\sum_{n=1}^{N}\alpha^n\ln(\alpha^n), \tag{44}
$$

with

$$
I(\mathcal{F})>0, \qquad \dim(\mathcal{F})=4+\sum_{n=1}^{N}\alpha^n>4. \tag{45}
$$

## 11 Gravitational-Wave Spectrum and Low-Energy Signatures

The gravitational-wave spectrum proxy is

$$
\Omega_{\mathrm{GW}}(f) = \Omega_0\left(\frac{f}{f_0}\right)^n \prod_k(1+\alpha^k h(k,f)). \tag{46}
$$

The current executable implementation validates the power-law relation

$$
\Omega_{\mathrm{GW}}(f)\propto f^{2/3}, \qquad \frac{\Omega_{\mathrm{GW}}(f_2)} {\Omega_{\mathrm{GW}}(f_1)} = \left(\frac{f_2}{f_1}\right)^{2/3}. \tag{47}
$$

This is a spectral proxy, not a claimed stochastic-background detection.

The low-energy signature proxies include

$$
\Delta r_W = (37.979\pm0.084)\times10^{-3}, \tag{48}
$$

$$
B(B_s\to\mu^+\mu^-) = (3.09\pm0.19)\times10^{-9}, \tag{49}
$$

$$
\sin^2\theta_{13} =0.0218\pm0.0007. \tag{50}
$$

These values must remain under continuous comparison with current precision
averages.

## 12 Executable Validation

The framework is paired with an executable validation matrix:

| | |
|---|---|
| Ledger | `data/validation_matrix.csv` |
| Formula registry | `data/formula_registry.csv` |
| Paper-code tests | `code/tests/test_paper_validation_matrix.py` |
| Traceability tests | `code/tests/test_documentation_traceability.py` |

The active validation suite reports

| | |
|---|---|
| Tests | `259 passed, 0 skipped` |
| Statements | `1840 total, 0 missed` |
| Coverage | `100.00%` |

Table 1: Paper-to-code validation ledger summary.

| Paper claim | Executable validation |
|---|---|
| Fractal Self-Similarity | Bounded $\alpha^n$ recursion and scaling dimension. |
| Holographic Information Bound | Entropy scales with boundary area, including $S(2r)/S(r)=4$. |
| GUT predictions | $M_{\mathrm{GUT}}$, $\alpha_{\mathrm{GUT}}$, and internal $\tau_p$ reference table match the paper. |
| Coupling convergence | $\max(g_i)-\min(g_i)<10^{-3}$ at the GUT scale. |
| Mass hierarchy | Quark and lepton ordering proxies are preserved. |
| CP and baryon asymmetry | $J\simeq3.2\times10^{-5}$ and $\eta_B\simeq6.1\times10^{-10}$ are exposed in code. |
| Dark sector | Density decreases with radius and coupling is recursively suppressed. |
| Measurement | Probabilities normalize and density-matrix trace is preserved. |
| Gravity and UV cutoff | Recursive Newton coupling and UV cutoff decrease under tested conditions. |
| Gravitational-wave spectrum | The $f^{2/3}$ power-law proxy is verified. |
| Generative operator | $\mathcal{W}[\mathcal{F}]\to\mathcal{F}'$ preserves norm, produces novelty, and remains bounded over finite sequences. |
| Uncertainty propagation | Independent uncertainties combine in quadrature, with a correlated extension. |

Passing tests validate consistency, boundedness, synchronization, conservation
laws in the implemented proxies, and numerical agreement with tracked reference
tables.  They do not prove that the external universe is described by the
framework.  That step requires independent empirical confrontation.

Formula-level traceability is maintained separately from the claim-level ledger:
every displayed mathematical relation in this paper is registered in
`data/formula_registry.csv`, mapped to a code implementation, and tied to
an associated passing pytest function.

Numerical reference anchors are maintained separately in
`data/empirical_anchors.csv`.  That ledger records which values are
calibration targets, known benchmarks, or internal scale proxies rather than
derived predictions.  A passing test for a reference anchor proves only that the
paper, code, and ledgers agree about the same value; it does not prove that the
value has been generated by the theory.

### 12.1 Claim triage protocol

The validation apparatus also includes `data/claim_triage.csv`.  This
ledger records how critiques are routed before they are answered or converted
into repository changes:

$$
  \text{claim}\to\text{class}\to\text{required evidence}\to
  \text{repository action}\to\text{response rule}.
$$

The active classes are executable internal claims, bounded proxies,
formalization gaps, external empirical targets, non-executable context, and
presentation risks.  This is a necessary boundary condition: non-executable
claims require thresholds rather than blanket acceptance or blanket dismissal.
Only claims that have been converted into explicit mathematical or
computational form are allowed to enter the paper-to-code validation chain.

## 13 Falsification Criteria

The framework is falsifiable in several ways:

1. Coupling measurements deviate from the predicted recursive flow beyond
  allowed uncertainty.
1. A physically mapped proton-decay channel is excluded by external
  lifetime/rate constraints.
1. Gravitational-wave data show no compatible spectral structure where the
  model requires one.
1. Holographic area-law behavior fails in a domain required by the model.
1. Recursive scaling fails to converge for physically admissible parameter
  choices.
1. Generative recursion cannot produce stable self-similar non-identical
  successors under any meaningful field representation.

The first hostile checks are proton decay, dark-matter direct detection,
coupling unification, low-energy precision signatures, and stochastic
gravitational-wave spectra.  These are not cosmetic caveats.  They are the
places where the framework should be attacked first.

## 14 Conclusion

The Divine Blueprint proposes a unified mathematical architecture based on
recursion, holography, scale-dependence, and generative self-replication.  Its
compact form is

$$
\mathcal{F}(x,\lambda t,\lambda E) = \lambda^D\mathcal{F}(x,t,E), \tag{51}
$$

$$
S \leq \frac{A}{4\ell_P^2}, \tag{52}
$$

$$
g_i(\lambda E) = g_i(E)+\sum_{n=1}^{\infty}\alpha^nF_n^i(\lambda), \tag{53}
$$

$$
\mathcal{F} = \mathcal{T}[\mathcal{F}], \tag{54}
$$

$$
\mathcal{W}[\mathcal{F}] \longrightarrow \mathcal{F}'. \tag{55}
$$

The presence of $\mathcal{W}$ changes the framework from a fixed-point recursive model
into a generative theory of self-similar succession.  In this view, identity,
physical law, scale, information, and propagation are treated as projections of
one bounded recursive field.  The code now validates every executable claim used
by this paper with zero skipped tests and full active-core coverage.  The
next stage is external confrontation: sharpening predictions, replacing proxies
with full derivations, and identifying measurements that can decisively falsify
or support the theory.

## A Convergence Details

**Theorem A.1 (Coupling evolution convergence).**
Assume $|F_n^i(\lambda)|\leq M_i$ for all $n$.  Then

$$
\sum_{n=1}^{\infty}\alpha^nF_n^i(\lambda) \tag{56}
$$

converges absolutely for $0<\alpha<1$.

**Proof.**
The series is bounded by the geometric series

$$
\sum_{n=1}^{\infty}|\alpha^nF_n^i(\lambda)| \leq M_i\sum_{n=1}^{\infty}\alpha^n = M_i\frac{\alpha}{1-\alpha}. \tag{57}
$$

## B Validation Boundary

The validation layer proves internal consistency of the mathematical proxies.
It does not prove external physical truth.  This distinction is essential.  The
repository checks that equations, constants, data tables, and code agree with
one another; the external world must still decide whether the framework is more
than a coherent candidate.

## C References

### References

1. Particle Data Group, *Review of Particle Physics*.

2. CERN, *The Standard Model*, CERN Science.

3. Planck Collaboration, *Planck 2018 results. VI. Cosmological parameters*.

4. Super-Kamiokande Collaboration, *Search for proton decay via
$p\to e^+\pi^0$ and $p\to\mu^+\pi^0$ with an enlarged fiducial volume in
Super-Kamiokande I-IV*, Phys. Rev. D 102, 112011; arXiv:2010.16098.

5. LUX-ZEPLIN Collaboration, *Dark Matter Search Results from 4.2 Tonne-Years
of Exposure of the LUX-ZEPLIN Experiment*, Phys. Rev. Lett. 135, 011802;
arXiv:2410.17036.

6. XENON Collaboration, *First Dark Matter Search with Nuclear Recoils from
the XENONnT Experiment*, Phys. Rev. Lett. 131, 041003; arXiv:2303.14729.

7. Ivan Esteban et al., *NuFit-6.0: Updated global analysis of three-flavor
neutrino oscillations*, JHEP 12, 216; arXiv:2410.05380.

8. Mateusz Czaja and Mikolaj Misiak, *Current Status of the Standard Model
Prediction for the $B_s\to\mu^+\mu^-$ Branching Ratio*, arXiv:2407.03810.

9. Federico De Lillo and Jishnu Suresh, *Estimating Astrophysical Population
Properties using a multi-component Stochastic Gravitational-Wave Background
Search*, arXiv:2310.05823.

10. Project validation suite and ledger:
`code/tests/` and `data/validation_matrix.csv`.
