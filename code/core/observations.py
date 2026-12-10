"""Finite product and linear-access models, added assumptions C06-C09."""
from dataclasses import dataclass
from typing import Optional

import numpy as np

from .errors import ValidationError
from .geometry import span_profile


def compose(left, right):
    """Ordered parents own disjoint factors. The interface is the joint vector."""
    a, b = (np.asarray(x, dtype=complex) for x in (left, right))
    if (a.ndim != 1 or b.ndim != 1 or not a.size or not b.size
            or a.size*b.size > 65536 or not np.isfinite(a).all() or not np.isfinite(b).all()):
        raise ValidationError("Expected finite nonempty factors, product at most 65536")
    with np.errstate(over="ignore", invalid="ignore"):
        result = np.kron(a, b)
    if not np.isfinite(result).all():
        raise ValidationError("Product out of range")
    return result


def product_overlap(s: float, count: int):
    """Return natural log amplitude, amplitude and underflow flag (positive s)."""
    if not 0 < s <= 1 or not isinstance(count, int) or not 1 <= count <= 10**12:
        raise ValidationError("Require 0 < s <= 1 and count in 1..10^12")
    log_s = count * np.log(s)
    value = np.exp(log_s)
    return log_s, value, bool(value == 0)


@dataclass(frozen=True)
class Interface:
    transform: Optional[np.ndarray]
    singular_values: np.ndarray
    rank: int
    condition: float
    residual: float
    gain: float


def reconstruct(source, target, *, rtol=1e-12):
    """Fit B source = target; residual is relative Frobenius error.

    A non-None map only asserts a fit at this cutoff, never robustness to noise.
    """
    a, b = (np.asarray(x, dtype=complex) for x in (source, target))
    sv, rank = span_profile(a, rtol=rtol)
    if b.ndim != 2 or not b.size or a.shape[1] != b.shape[1] or not np.isfinite(b).all():
        raise ValidationError("Expected a finite target with the same input space")
    transform = b @ np.linalg.pinv(a, rcond=rtol)
    residual = np.linalg.norm(transform @ a - b) / (np.linalg.norm(b) or 1.)
    condition = sv[0]/sv[-1] if rank == len(sv) else np.inf
    return Interface(transform if residual <= rtol else None, sv, rank, condition,
                     residual, np.linalg.norm(transform, ord=2))
