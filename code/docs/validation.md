# Validation Framework

The validation framework checks whether The Divine Blueprint is internally
coherent as a paper-code artifact.

## What Is Validated

- Registered formulas have code references and pytest coverage.
- Paper-facing claims in `data/validation_matrix.csv` have executable checks.
- The README, paper, registry, and matrix preserve the internal/external proof
  boundary.
- Each accepted `W[F] -> F'` step preserves norm, produces a non-identical
  successor, remains bounded across finite sequences, and records parent-child
  metrics.
- Core numerical helpers, value types, physics proxies, and edge cases are subject to
  the active-core statement coverage gate.

## What Is Not Validated

Passing tests do not prove that the external universe is described by this
framework. Several paper-facing claims are currently represented as bounded
proxies or reference-value proxies. Replacing those proxies with independent
derivations and empirical comparisons is the main scientific work ahead.

## Commands

```bash
cd code
python validate_all.py
./verify.sh --paper
./verify.sh --self-replication
```

See [current measured results](../../data/publication/validation.json) and the [series build guide](../../paper/BUILD.md).

## Adversarial Review Targets

- `data/formula_registry.csv`
- `data/validation_matrix.csv`
- `paper/THE_DIVINE_BLUEPRINT.tex`
- `core/formulas.py`
- `core/field.py`
- `core/self_replication.py`
- `tests/test_formula_registry.py`
- `tests/test_paper_validation_matrix.py`
- `tests/test_self_replication.py`
