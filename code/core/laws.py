"""Restricted finite law models, not a matrix encoding of general Equation 18."""
from dataclasses import dataclass

import numpy as np

from .errors import ValidationError
from .geometry import Geometry, geometry


def law_geometry(left, right):
    """Row-wise vectorization implements the Hilbert-Schmidt inner product."""
    a, b = (np.asarray(x, complex) for x in (left, right))
    if a.ndim != 2 or a.shape != b.shape or a.shape[0] != a.shape[1]:
        raise ValidationError("Expected equal square matrices")
    return geometry(a.ravel(), b.ravel())


def reflection(angle):
    c, s = np.cos(angle), np.sin(angle)
    return np.array([[c, s], [s, -c]])


def rotation(angle):
    c, s = np.cos(angle), np.sin(angle)
    return np.array([[c, -s], [s, c]])


@dataclass(frozen=True)
class PairStep:
    state: np.ndarray
    law: np.ndarray
    state_change: Geometry
    law_change: Geometry


def coupled_step(state, law, delta):
    """C16: transport the law first, then apply it to the original state."""
    f, u = np.asarray(state, complex), np.asarray(law, complex)
    if (f.shape != (2,) or u.shape != (2, 2) or not np.isfinite(delta)
            or not np.allclose(u.conj().T @ u, np.eye(2), atol=1e-12, rtol=0)):
        raise ValidationError("Expected a two-state, unitary law and finite angle")
    v = rotation(delta/2)
    new = v @ u @ v.T
    child = new @ f
    return PairStep(child, new, geometry(f, child), law_geometry(u, new))


def rule_step(index, state):
    """C19 finite description: update a reflection index on a 16-point orbit.

    Reject off-curve pairs rather than assuming admissibility on all states.
    """
    if type(index) is not int or not 0 <= index < 16:
        raise ValidationError("Rule must be an integer in 0..15")
    f = np.asarray(state, complex)
    s = index*np.pi/8
    if f.shape != (2,) or not np.allclose(f, rotation(s)[:, 0], atol=1e-12, rtol=0):
        raise ValidationError("State does not match rule domain")
    successor = (index + 1) % 16
    return successor, reflection(successor*np.pi/4 - np.pi/8) @ f
