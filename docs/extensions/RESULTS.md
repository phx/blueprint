# Evidence report: extension-v1

Read the [Paper II](../../paper/recursive-generative-ontology/manuscript.md), [claim ledger](../../data/extension_claims.json),
[phase log](status.log), [source reconciliation](SOURCE_AUDIT.md) and
[compatibility table](JOINT_MODELS.md#compatibility-matrix) together.
No external measurements were used. Original registry statuses refer to
their legacy checks; superseding mathematical qualifications are in the
extension ledger, not retroactive edits of the paper.

## Reproduce

Use the existing Python environment (versions in the log) or install
the project requirements in a separate environment. From the root:

```bash
.venv/bin/python experiments/extension_run.py tmp/extension-replay
```

Choose a fresh output directory for every run. From code/:

```bash
../.venv/bin/python -m pytest -q --tb=short
```

The [manifest](../../artifacts/extension-v1/manifest.json) records the
base commit, local code hashes, runtime, sampling seed 18057 and output
hashes. Local edits are not in the base commit alone. Compare the
[JSON data](../../artifacts/extension-v1/data.json) and
[figure](../../artifacts/extension-v1/controls.png) to a replay. Two local
runs agreed byte-for-byte; font, BLAS and platform changes may affect bytes.
The numerical checks compare with tolerances; the saved artifacts are
checksummed independently. All computations are bounded by fixed loop
sizes in the runner (no search to convergence or unbounded allocation).
The only sampled comparison uses 64 six-coordinate complex Gaussian
inputs, alpha uniform on [.1,.9), phase uniform on [-pi,pi), eta zero.
Other examples are designed deterministic cases. No emergence statistic
was fit to the output and no emergence claim is made.

## Results by evidence type

| IDs | Analytical result | Exact or symbolic checks | Finite evidence and limitations |
|---|---|---|---|
| A01-A02 | Orthogonal completeness or Parseval required for the stated identity; absolute series convergence does not justify arbitrary integration | Missing direction, dual frame, telescoping mass escape | Finite basis code is not a density proof |
| A03 | Two nonzero projections necessary and sufficient | (1,2) to (-2,1), zero overlap; cancellation; 3-coordinate control | Rounded 5/9 gives unresolved overlap 1.11e-16, not a success. Dyadic case reports orthogonal |
| A04-A07 | Channel reading fails trace; scaled ONB shift precludes nonzero fixed point; area coefficient and sector limits conditional | Projectors, shift, entropy and product counterexamples | Reference consistency only; no channel-specific rate or density detection |
| C01-C05 | Geometry, eigenbasis average, sibling Gram formula, Bessel and triangular span | SymPy eigenvalues, orthogonal pair, rational minors | Average at .2 unresolved on attempt 34, distance to limit 2.87e-8. At step 14, d=10, alpha=.02, exact rank 10, SVD rank 8 at 1e-12 |
| C17-C18 | Restricted circle onto by inverse translation | Exact A* A, U^4=-I, U^8=I, symbolic shift and inverse | Maximum vector error 1.48e-14 or less over two 64-step traces. Irrational target a=0.6686534945, s=0.4440158403, distance=1.0544990846 |
| C06-C09 | Ordered finite composition assumed; product overlap, kernel criterion, path bound | Stacked ranks 2+2-1=3, exact missing direction | .99^100 = .3660323413 amplitude; .99^100000 underflows. Stacked residual 1.93e-16 or less; missing mode .7071. Four paths, three vectors, two rays |
| C10-C12 | Contraction bound, Euler relation, positive product limit | Rational affine iterates, symbolic scaling and sums | 1e-8 log-tail target tested through alpha=.999. Pure state in d=128 has zero entropy |
| C13-C16 | Conjugacy invariants, conditional tower depth, restricted coupled orbit | Pauli involution, integer tower | Fixed versus transported outcomes differ. An initially admissible pair can stall at step two |
| C19-C21 | Finite evaluator, induction, joint projected model | Four-coordinate operator identities checked exactly | 32 indexed steps, 16 embedded steps. Chosen expectation 2, no physical identification |

The 64 seeded matrix comparisons had maximum vector error below 1.87e-15.
They test only the zero-gradient specialization. The gradient stencil has
a separate complex endpoint test. See [formal specification](FORMAL_SPEC.md)
for numerical tolerances, [source results](SOURCE_RESULTS.md) for A01-A07
(except A03), [derivations](DERIVATIONS.md) for state proofs and
[joint models](JOINT_MODELS.md) for the remaining hypotheses.

## Review and residual risks

An independent agent review of P01-P04 found no flaw in the restricted
state derivations but reproduced four numerical issues: float32 phase
promotion, reported child overlap inconsistent with the acceptance test,
subnormal phase division or overflow in norms, and nonfinite singular
values masquerading as zero rank. Regression tests now require binary64
parameter arithmetic, checking the returned child, safe componentwise
phase alignment and rejection of unrepresentable spectra. This is not
expert peer review. The source audit and literature comparison were
separate agent tasks. The ledger keeps formal independent review pending.

The full suite also exposed a legacy velocity unit ambiguity. A single
argument to the boost context now always means beta, two arguments mean
a sampled beta interval. SI callers divide by c before calling. This changes
the old value-dependent behavior, not the gamma formula or test tolerance.
The metadata-based energy-density proxy is not a general stress tensor.
The pre-existing SciPy subdivision warning and integer-input limitation
in the source audit remain unresolved. No anchor tuning, empirical
promotion, optional persona adapter or deployment was performed.
