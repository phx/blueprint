"""Generative self-replication operator for recursive field states.

The fixed-point form, ``F = T[F]``, captures recursive self-reference. The
generative step, ``W[F] -> F'``, lets a parent field produce a distinct
successor that preserves the recognizable pattern while introducing controlled
novelty.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List, Optional, Sequence, Union

import numpy as np

from .errors import ValidationError
from .physics_constants import ALPHA_VAL
from .types import WaveFunction

FieldLike = Union[Sequence[complex], np.ndarray, WaveFunction]


@dataclass(frozen=True)
class ReplicationMetrics:
    """Measurements comparing a parent field to its generated successor."""

    parent_norm: float
    child_norm: float
    overlap: float
    residual: float
    novelty: float


@dataclass(frozen=True)
class ReplicationResult:
    """Container for ``W[F] -> F'`` outputs."""

    parent: np.ndarray
    child: np.ndarray
    metrics: ReplicationMetrics


def _as_complex_array(field: FieldLike, minimum: int = 3) -> np.ndarray:
    """Convert supported field containers to a one-dimensional complex array."""
    if isinstance(field, WaveFunction):
        values = field.psi
    else:
        values = field

    array = np.asarray(values, dtype=complex)
    if array.ndim != 1:
        raise ValidationError("Field must be one-dimensional")
    if array.size < minimum:
        raise ValidationError(f"Field must contain at least {minimum} samples")
    if not np.all(np.isfinite(array)):
        raise ValidationError("Field values must be finite")
    return array


def _validate_parameters(alpha: float, novelty: float, embodiment: float, phase: float):
    """Validate operator parameters."""
    if not all(isinstance(x, (int, float, np.integer, np.floating)) and abs(x) <= np.finfo(float).max
               for x in (alpha, novelty, embodiment, phase)):
        raise ValidationError("Parameters must be finite real scalars")
    alpha, novelty, embodiment, phase = map(float, (alpha, novelty, embodiment, phase))
    if not 0.0 < alpha < 1.0:
        raise ValidationError("alpha must satisfy 0 < alpha < 1")
    if not 0.0 <= novelty <= 1.0:
        raise ValidationError("novelty must satisfy 0 <= novelty <= 1")
    if embodiment < 0.0:
        raise ValidationError("embodiment must be non-negative")
    return alpha, novelty, embodiment, phase


def _norm(values: np.ndarray) -> float:
    with np.errstate(over="ignore"):
        return float(np.hypot.reduce(np.abs(values)))


def field_norm(field: FieldLike) -> float:
    """Return the Euclidean norm of a field state."""
    values = _as_complex_array(field)
    return _norm(values)


def normalize_like(field: np.ndarray, target_norm: float) -> np.ndarray:
    """Normalize ``field`` to match ``target_norm``."""
    norm = _norm(field)
    if norm < np.finfo(float).tiny or not np.isfinite(norm) or not np.isfinite(target_norm) or target_norm <= 0:
        raise ValidationError("Cannot normalize a zero or non-finite field")
    return (field / norm) * target_norm


@dataclass(frozen=True)
class Step:
    """Numerical decision. Only valid steps may advance a strict trajectory."""

    status: str
    raw: Optional[np.ndarray] = None
    child: Optional[np.ndarray] = None
    raw_margin: Optional[float] = None
    overlap: Optional[float] = None
    perpendicular: Optional[float] = None
    norm_error: Optional[float] = None
    tolerance: Optional[float] = None


def raw_update(field: FieldLike, *, alpha: float, phase: float,
               eta: float = 0., mu: float = 1.) -> np.ndarray:
    """Eq. 18 before normalization; d=2 is an explicit swap extension."""
    alpha, eta, mu, phase = _validate_parameters(alpha, eta, mu, phase)
    f = _as_complex_array(field, minimum=2)
    # Exact quadrants for the documented symbolic phase inputs.
    factor = {np.pi: -1, -np.pi: -1, np.pi / 2: 1j, -np.pi / 2: -1j}.get(
        phase, np.exp(1j * phase))
    raw = (1 - alpha) * f + alpha * factor * np.roll(f, 1)
    if eta and mu:
        grad = np.gradient(f)
        if _norm(grad):
            raw += eta * alpha * mu * normalize_like(grad, _norm(f))
    return raw


def assess_update(field: FieldLike, raw: FieldLike, *, budget: float = 1.) -> Step:
    """Classify a candidate using its relative size and two projection margins."""
    f = _as_complex_array(field, minimum=2)
    g = _as_complex_array(raw, minimum=2)
    if f.shape != g.shape or budget < 1 or not np.isfinite(budget):
        raise ValidationError("Mismatched state shapes or invalid scale budget")
    r, h = _norm(f), _norm(g)
    if not r:
        return Step("zero_parent")
    if not h:
        return Step("zero_raw_update", g, raw_margin=0.)
    tol = 64 * len(f) * np.finfo(float).eps
    if min(r, h) < np.finfo(float).tiny or not np.isfinite(max(r, h)):
        return Step("numerically_unresolved", g, tolerance=tol)
    margin = (h / r) / budget
    if margin <= tol or not np.isfinite(margin):
        return Step("numerically_unresolved", g, raw_margin=margin, tolerance=tol)
    child = normalize_like(g, r)
    child_norm = _norm(child)
    if not np.finfo(float).tiny <= child_norm < np.inf:
        return Step("numerically_unresolved", g, raw_margin=margin, tolerance=tol)
    u, v = f / r, child / child_norm
    projection = np.vdot(u, v)
    s = float(abs(projection))
    perp = _norm(v - projection * u)
    error = abs(child_norm / r - 1)
    threshold = tol / min(margin, 1.)
    if s == 0:
        status = "orthogonal_successor"
    elif perp == 0 or np.array_equal(child, f) or np.array_equal(child, -f):
        status = "collinear_successor"
    elif min(s, perp) <= threshold or s >= 1 or error > tol:
        status = "numerically_unresolved"
    else:
        status = "valid"
    return Step(status, g, child, margin, s, perp, error, threshold)


def equation18(field: FieldLike, *, alpha: float, phase: float,
               eta: float = 0., mu: float = 1.) -> Step:
    """Attempt one step; never retry, inject noise or repair an invalid outcome."""
    f = _as_complex_array(field, minimum=2)
    alpha, eta, mu, phase = _validate_parameters(alpha, eta, mu, phase)
    if not np.any(f):
        return Step("zero_parent")
    if not np.finfo(float).tiny <= _norm(f) <= np.finfo(float).max:
        return Step("numerically_unresolved")
    with np.errstate(over="ignore", invalid="ignore"):
        if eta and mu:
            grad_norm = _norm(np.gradient(f))
            floor = max(np.finfo(float).tiny, 64 * len(f) * np.finfo(float).eps * _norm(f))
            if not np.isfinite(grad_norm) or 0 < grad_norm <= floor:
                return Step("numerically_unresolved")
        g = raw_update(f, alpha=alpha, phase=phase, eta=eta, mu=mu)
    if not np.all(np.isfinite(g)):
        return Step("numerically_unresolved")
    return assess_update(f, g, budget=1 + eta * alpha * mu)


def _validate_nontrivial_successor(parent: np.ndarray, child: np.ndarray) -> None:
    """Require ``F'`` to be self-similar without collapsing into a clone."""
    outcome = assess_update(parent, child)
    if outcome.status != "valid":
        raise ValidationError(outcome.status)


def self_similarity(parent: FieldLike, child: FieldLike) -> float:
    """Compute normalized pattern overlap in ``[0, 1]``."""
    parent_values = _as_complex_array(parent)
    child_values = _as_complex_array(child)
    if parent_values.shape != child_values.shape:
        raise ValidationError("Fields must have matching shapes")

    r, h = _norm(parent_values), _norm(child_values)
    if min(r, h) < np.finfo(float).tiny or not np.isfinite(max(r, h)):
        raise ValidationError("Cannot compare zero or unresolved norms")
    return float(abs(np.vdot(parent_values / r, child_values / h)))


def generative_operator(
    field: FieldLike,
    *,
    alpha: float = ALPHA_VAL,
    novelty: float = 0.1,
    embodiment: float = 1.0,
    phase: float = np.pi / 7,
) -> np.ndarray:
    """Apply the generative ``W`` operator to produce ``F'``.

    The operator combines three pieces:

    - a recursive reflection of the parent field,
    - a translated/phase-shifted copy representing propagation, and
    - a bounded gradient term representing generative novelty.

    The result is normalized to the parent norm so replication is measurable
    without changing total amplitude.
    """
    parent = _as_complex_array(field)
    step = equation18(parent, alpha=alpha, phase=phase, eta=novelty, mu=embodiment)
    if step.status != "valid":
        raise ValidationError(step.status)
    return step.child


def replication_metrics(parent: FieldLike, child: FieldLike) -> ReplicationMetrics:
    """Measure norm preservation, overlap, residual, and novelty."""
    parent_values = _as_complex_array(parent)
    child_values = _as_complex_array(child)
    if parent_values.shape != child_values.shape:
        raise ValidationError("Fields must have matching shapes")

    parent_norm = _norm(parent_values)
    child_norm = _norm(child_values)
    if parent_norm == 0:
        raise ValidationError("Cannot measure zero-norm parent")

    residual = _norm(child_values - parent_values) / parent_norm
    overlap = self_similarity(parent_values, child_values)
    novelty = max(0.0, min(1.0, 1.0 - overlap))
    return ReplicationMetrics(
        parent_norm=parent_norm,
        child_norm=child_norm,
        overlap=overlap,
        residual=residual,
        novelty=novelty,
    )


def replicate_field(
    field: FieldLike,
    *,
    alpha: float = ALPHA_VAL,
    novelty: float = 0.1,
    embodiment: float = 1.0,
    phase: float = np.pi / 7,
) -> ReplicationResult:
    """Generate ``F'`` from ``F`` and return validation metrics."""
    parent = _as_complex_array(field)
    child = generative_operator(
        parent,
        alpha=alpha,
        novelty=novelty,
        embodiment=embodiment,
        phase=phase,
    )
    return ReplicationResult(
        parent=parent.copy(),
        child=child,
        metrics=replication_metrics(parent, child),
    )


def replicate_wavefunction(
    wavefunction: WaveFunction,
    *,
    alpha: float = ALPHA_VAL,
    novelty: float = 0.1,
    embodiment: float = 1.0,
    phase: float = np.pi / 7,
) -> WaveFunction:
    """Apply ``W`` to a :class:`WaveFunction` while preserving metadata."""
    if not isinstance(wavefunction, WaveFunction):
        raise ValidationError("replicate_wavefunction requires a WaveFunction")

    result = replicate_field(
        wavefunction,
        alpha=alpha,
        novelty=novelty,
        embodiment=embodiment,
        phase=phase,
    )
    quantum_numbers = dict(wavefunction.quantum_numbers)
    quantum_numbers["generation"] = int(quantum_numbers.get("generation", 0)) + 1
    quantum_numbers["generative_overlap"] = result.metrics.overlap
    quantum_numbers["generative_residual"] = result.metrics.residual

    return WaveFunction(
        psi=result.child,
        grid=wavefunction.grid.copy(),
        mass=wavefunction.mass,
        quantum_numbers=quantum_numbers,
    )


def replication_sequence(
    seed: FieldLike,
    *,
    steps: int,
    alpha: float = ALPHA_VAL,
    novelty: float = 0.1,
    embodiment: float = 1.0,
    phase: float = np.pi / 7,
) -> List[np.ndarray]:
    """Generate a finite sequence ``F, F', F'', ...``."""
    if steps < 0:
        raise ValidationError("steps must be non-negative")

    current = _as_complex_array(seed).copy()
    sequence = [current]
    for _ in range(steps):
        current = generative_operator(
            current,
            alpha=alpha,
            novelty=novelty,
            embodiment=embodiment,
            phase=phase,
        )
        sequence.append(current)
    return sequence


def sequence_metrics(sequence: Iterable[FieldLike]) -> List[ReplicationMetrics]:
    """Return pairwise metrics for a replication sequence."""
    values = [_as_complex_array(item) for item in sequence]
    return [
        replication_metrics(values[index], values[index + 1])
        for index in range(len(values) - 1)
    ]


__all__ = [
    "Step",
    "assess_update",
    "raw_update",
    "equation18",
    "ReplicationMetrics",
    "ReplicationResult",
    "field_norm",
    "normalize_like",
    "replicate_field",
    "replicate_wavefunction",
    "replication_metrics",
    "replication_sequence",
    "self_similarity",
    "sequence_metrics",
    "generative_operator",
]
