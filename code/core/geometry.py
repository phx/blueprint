"""Finite-state controls for the extension. No interpretation of physical units."""
from dataclasses import dataclass

import numpy as np

from .errors import ValidationError
from .self_replication import _as_complex_array, _norm, equation18


@dataclass(frozen=True)
class Geometry:
    amplitude: float
    distance: float
    aligned: float
    angle: float


def geometry(left, right):
    """Vector distances include magnitudes; angle compares rays only."""
    f, g = (_as_complex_array(x, minimum=1) for x in (left, right))
    r, h = _norm(f), _norm(g)
    if f.shape != g.shape or not np.finfo(float).tiny <= min(r, h) <= max(r, h) < np.inf:
        raise ValidationError("Need two matching vectors with resolvable nonzero norms")
    z = np.vdot(f/r, g/h)
    s = float(abs(z))
    if s > 1 + 64 * len(f) * np.finfo(float).eps:
        raise ArithmeticError("Overlap outside roundoff budget")
    phase = complex(z.real/s, -z.imag/s) if s else 1.
    # atan2 retains small angles even when binary64 overlap rounds to one.
    angle = np.arctan2(_norm(g/h - z*(f/r)), s)
    return Geometry(s, _norm(f-g), _norm(f-phase*g), float(angle))


def trajectory(seed, parameters, *, limit=256):
    """Yield parameter/step pairs through the first failure; no implicit retry."""
    if not isinstance(limit, int) or not 0 <= limit <= 4096:
        raise ValidationError("History limit must be between 0 and 4096")
    current = seed
    for _, choices in zip(range(limit), parameters):
        step = equation18(current, **choices)
        yield dict(choices), step
        if step.status != "valid":
            break
        current = step.child


def span_profile(columns, *, rtol=1e-12):
    """Report SVD data and numerical rank, never an exact dimension claim."""
    matrix = np.asarray(columns, dtype=complex)
    if (matrix.ndim != 2 or not matrix.size or not np.isfinite(matrix).all()
            or not 0 < rtol < 1):
        raise ValidationError("Need a finite column matrix and 0 < rtol < 1")
    sv = np.linalg.svd(matrix, compute_uv=False)
    if not np.isfinite(sv).all():
        raise ValidationError("Singular values out of range; rescale input")
    return sv, int(np.sum(sv > rtol * sv[0]))
