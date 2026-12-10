![The Divine Blueprint](logo.png)

# The Divine Blueprint

## Plain-Language Summary

Can a pattern keep its shape while every point on it moves? Picture a mark
traveling around a circle. The circle stays put. A camera can follow the
mark, blur it, or lose it entirely. **When can you predict the next picture
from the picture you have?**

Suppose three clocks show the same hidden hand moving at six, ten and
fifteen times its speed. Each reading leaves several possible positions.
Together they pinpoint the hand in the ideal model. What changes when
the clocks share the same error? See [the comparison](docs/papers/05.%20Recursive%20Observational%20Closure.md#section-noise).
The physical proposal is conjectural. Internal checks are not empirical proof. Some restricted models work; others
fail for small, exact examples.

**Start with [TLDR-ELI5, the illustrated companion](TLDR-ELI5.pdf).**
Follow one dancer through three different windows, or jump straight from an
equation to its explanation. Also available: [readable text](docs/papers/TLDR-ELI5.md),
[grade-by-grade introductions](ELI5_grade_school/README.md) and the [series index](paper/README.md).

<!-- series:start -->
**5 research drafts and one explanatory companion** (6 current documents).

1. **The Divine Blueprint v2.0**. Which original relations need extra assumptions? [PDF](01.%20The%20Divine%20Blueprint.pdf) / [source](paper/THE_DIVINE_BLUEPRINT.tex) / [A01-A07](data/extension_claims.json)
2. **Recursive Generative Ontology v1.0**. When can succession continue, even as rules change? [PDF](02.%20Recursive%20Generative%20Ontology.pdf) / [source](paper/recursive-generative-ontology/manuscript.md) / [reader](docs/papers/02.%20Recursive%20Generative%20Ontology.md) / [C01-C21](data/extension_claims.json)
3. **Invariant-Preserving Translation v1.0**. What survives a change of scale or observation? [PDF](03.%20Invariant-Preserving%20Translation.pdf) / [source](paper/invariant-preserving-translation/manuscript.md) / [reader](docs/papers/03.%20Invariant-Preserving%20Translation.md) / [IPT-001 to IPT-008](data/extension_claims.json)
4. **Recursive Participatory Dynamics v1.0**. When can memory restore prediction, or interaction align two moving states? [PDF](04.%20Recursive%20Participatory%20Dynamics.pdf) / [source](paper/recursive-participatory-dynamics/manuscript.md) / [reader](docs/papers/04.%20Recursive%20Participatory%20Dynamics.md) / [RPD-001 to RPD-010](data/extension_claims.json)
5. **Recursive Observational Closure v1.0**. What can a group predict that its members cannot see alone? [PDF](05.%20Recursive%20Observational%20Closure.pdf) / [source](paper/recursive-observational-closure/manuscript.md) / [reader](docs/papers/05.%20Recursive%20Observational%20Closure.md) / [ROC-001 to ROC-012](data/extension_claims.json)

[TLDR-ELI5 v1.2](TLDR-ELI5.pdf) / [source package](docs/papers/TLDR-ELI5-source.zip) / [reference index](data/publication/references.json)
<!-- series:end -->

## The Generative Operator

The five organizing relations are proposals, not five established laws:

```text
F(x, lambda t, lambda E) = lambda^D F(x, t, E)
S <= A / (4 l_P^2)
g_i(lambda E) = g_i(E) + sum alpha^n F_n^i(lambda)
F = T[F]
W[F] -> F'
```

A fixed point stays put under T. The proposed W mixes the parent, a shifted
copy and a gradient with strength eta times alpha times mu. Restoring the
parent's norm does not guarantee a related successor. In the two-coordinate
example (1,2) becomes (-2,1): same length, zero overlap. A strict step needs
both parallel and perpendicular components. See the [implementation](code/core/self_replication.py)
and [edge cases](code/tests/test_equation18.py).

The [joint construction](docs/extensions/JOINT_MODELS.md) gives an orbit
where every step works. Under one [observation rule](code/core/translation.py)
the orbit stays visible at lower contrast. Feeding the noise back repeatedly
instead erases the contrast. Neither construction establishes a new physical
dimension, physical energy conservation or a universal account of observation.

## Evidence and Limits

[Claim records](data/extension_claims.json) separate proofs, assumptions,
counterexamples and finite checks. The [formula registry](data/formula_registry.csv)
and [validation matrix](data/validation_matrix.csv) map numbered relations
to checks, including proxies. Reference anchors are not derived predictions.
Matching a [stored benchmark](data/empirical_anchors.csv) is not a physical discovery.
In practice, replacing a reference anchor with a derivation requires an explicit chain
from assumptions to observable. Even a future derivation still needs an independent
external comparison.

The project has organized its claims so precise contradictions can be found.
Failure to disprove something is not evidence for it. Critics do not carry the burden
of proof. In particular, non-executable claims need thresholds for becoming
testable. See [claim triage](data/claim_triage.csv), [terms](data/term_registry.csv)
and [adversarial review](data/adversarial_review.csv).

[Source audit](docs/extensions/SOURCE_AUDIT.md) compares the [July original](paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf)
with its [historical transcription](docs/extensions/THE_DIVINE_BLUEPRINT.corrected.md).
See also [finite results](docs/extensions/RESULTS.md), [controls](artifacts/extension-v1/manifest.json),
[prior art](docs/extensions/PRIOR_ART.md) and [open work](docs/extensions/ROADMAP.md).

## Reproduce

<!-- validation:start -->
Repository-wide validation: 360 passed, 0 skipped, 0 expected failures, 1 warning(s). Active core: 2398 statements, 0 missed, 100.00% statement coverage. These are software checks, not empirical proof.

Snapshot: 1d7c5633771303972fbab28301edec898d2d37cb721a830e321d761e89ba0b8d
<!-- validation:end -->

The 100% gate covers active core statements only. A passing test can reproduce
a counterexample. The SciPy subdivision warning is not evidence of convergence.
See [measured evidence](data/publication/validation.json) and [file hashes](data/publication/build.json).

From the project root in the [pinned environment](paper/BUILD.md):

```sh
.venv/bin/python tools/research_publication.py sync
.venv/bin/python tools/research_publication.py check
```

The first command runs the full suite and rebuilds all current editions.
The second regenerates in isolation and compares bytes. [Testing](code/docs/testing.md)
and [API](code/docs/api.md) cover development use.

[How to cite](CITATION.cff) · [License](LICENSE)
