"""Finite correspondence models, IPT-001 through IPT-008. No empirical calibration."""
import math

import numpy as np

from .errors import ValidationError
from .observations import reconstruct
from .scale_models import scale_action


def observed_update(observation, evolution, *, rtol=1e-12):
    """Solve B L = L A on im(L); a fitted extension need not be unique."""
    L, A = np.asarray(observation), np.asarray(evolution)
    if L.ndim != 2 or A.shape != (L.shape[1], L.shape[1]):
        raise ValidationError("Evolution must act on the observation's source space")
    return reconstruct(L, L @ A, rtol=rtol)


def scale_coordinates(t, energy, t0, energy0):
    """Return dimensionless dilation and orbit coordinate for joint scaling."""
    scale_action(t0, energy0, 1)
    scale_action(t, energy, 1)
    dilation = t / t0
    return dilation, (energy / energy0) / dilation


def error_bound(n, epsilon, K, initial=0.):
    """Finite comparison recurrence. The uniform residual and Lipschitz bound are inputs."""
    if not isinstance(n, int) or not 0 <= n <= 100000 or not all(
            0 <= x < math.inf for x in (epsilon, K, initial)):
        raise ValidationError("Need finite nonnegative bounds and 0..100000 steps")
    error = initial
    for _ in range(n):
        error = K * error + epsilon
    return error


def _weight(alpha):
    if not 0 < alpha < 1:
        raise ValidationError("Expected a mixing parameter strictly between zero and one")


def kraus(matrix, operators):
    """Evaluate a finite channel on a matrix; require TP on the entire input space."""
    value, ops = np.asarray(matrix, complex), np.asarray(operators, complex)
    if (ops.ndim != 3 or not ops.size or value.shape != (ops.shape[2],)*2
            or not np.isfinite(ops).all() or not np.isfinite(value).all()):
        raise ValidationError("Need finite Kraus matrices with matching source")
    adjoints = ops.conj().transpose(0, 2, 1)
    effect = (adjoints @ ops).sum(axis=0)
    if not np.allclose(effect, np.eye(len(value)), rtol=0, atol=1e-12):
        raise ValidationError("Incomplete Kraus family")
    return (ops @ value @ adjoints).sum(axis=0)


def geometric_channel(matrix, alpha, levels, tail):
    """IPT-005 v1: include level zero through N and an explicit CPTP residual."""
    _weight(alpha)
    if not len(levels):
        raise ValidationError("Level zero required")
    result = kraus(matrix, tail) * alpha**len(levels)
    for n, ops in enumerate(levels):
        term = kraus(matrix, ops)
        if term.shape != result.shape:
            raise ValidationError("All channels need the same target")
        result += (1-alpha) * alpha**n * term
    return result


def cyclic_observation(matrix, alpha):
    """IPT-006/007: mixture with one cyclic shift. Geometric sum only on swap sector."""
    _weight(alpha)
    d = len(matrix)
    if d not in (2, 4):
        raise ValidationError("Use a pair or the four-sample C21 system")
    eye = np.eye(d)
    return kraus(matrix, [eye / np.sqrt(1+alpha),
                          np.sqrt(alpha/(1+alpha)) * np.roll(eye, 1, axis=0)])


def joint_system(alpha):
    """Return embedding, projection, chosen H, and unitary on the encoded pair only."""
    _weight(alpha)
    J = np.tile(np.eye(2), (2,1)) / np.sqrt(2)
    S = np.roll(np.eye(4), 1, axis=0)
    X = np.eye(2)[::-1]
    U = ((1-alpha)*np.eye(2) + 1j*alpha*X) / np.hypot(1-alpha, alpha)
    return J, (np.eye(4)+S@S)/2, 2*np.eye(4)+S+S.T, U
