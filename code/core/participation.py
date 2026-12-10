"""RPD-001..010: declared observers and added policies on the C21 circle."""
from math import cos, pi, sin, sqrt

import numpy as np

from .errors import ValidationError
from .geometry import geometry
from .observations import reconstruct
from .self_replication import assess_update, equation18, raw_update
from .translation import joint_system, kraus

TOL = 1e-12
PROJECTORS = np.array([np.diag([1., 0.]), np.diag([0., 1.])])


def state(t):
    return np.array([cos(t), 1j*sin(t)])


def circle(alpha):
    """Return c, s, decreasing singular values and 2-condition of two records."""
    if not 0 < alpha < 1:
        raise ValidationError("Strict succession requires an interior weight")
    d = (1-alpha)**2 + alpha**2
    c, s = (1-2*alpha)/d, 2*alpha*(1-alpha)/d
    high = sqrt(1+abs(c))
    low = s/high
    return c, s, (high, low), (1+abs(c))/s


def ideal(t, alpha, steps):
    """Noninvasive simulation; advance by the actual encoded pair unitary."""
    U = joint_system(alpha)[3]
    f = state(t)
    record = []
    for _ in range(steps):
        record.append(float(abs(f[0])**2 - abs(f[1])**2))
        f = U @ f
    return np.array(record)


def ensemble(z, shots, rng):
    """Independent fresh shots for each supplied expectation; return means and SEs."""
    values = np.asarray(z, float)
    if (not isinstance(shots, int) or shots < 1 or not np.all(abs(values) <= 1+TOL)):
        raise ValidationError("Expected positive shots and physical expectations")
    values = values.clip(-1, 1)  # only correct binary64 endpoint roundoff
    return 2*rng.binomial(shots, (1+values)/2)/shots-1, np.sqrt((1-values**2)/shots)


def instrument(rho, outcome=None):
    """Z readout before rotation. None discards the result; impossible branch has no state."""
    r = np.asarray(rho, complex)
    if (r.shape != (2, 2) or not np.isfinite(r).all() or abs(r.trace()-1) > TOL
            or not np.allclose(r, r.conj().T, atol=TOL, rtol=0)
            or np.linalg.eigvalsh(r)[0] < -TOL or outcome not in (None, 1, -1)):
        raise ValidationError("Expected a density matrix and a valid Z outcome")
    if outcome is None:
        return 1., kraus(r, PROJECTORS)
    P = PROJECTORS[int(outcome == -1)]
    probability = float(np.trace(P @ r).real)
    if not 0 <= probability <= 1:
        raise ValidationError("Branch probability outside [0,1]")
    return probability, P.copy() if probability else None


def sequential(rho, alpha, outcomes):
    """Probability of this ordered record and state after its last rotation."""
    U = joint_system(alpha)[3]
    probability = 1.
    for result in outcomes:
        if result not in (-1, 1):
            raise ValidationError("Selective record must contain signs")
        p, post = instrument(rho, result)
        if post is None:
            return 0., None
        probability *= p
        rho = U @ post @ U.conj().T
    return probability, rho


def causal(previous, present, alpha, next_alpha=None):
    """Estimate current y and predict next z; no future observation argument."""
    c, s, _, _ = circle(alpha)
    y = (previous-c*present)/s
    if next_alpha is None:
        return y, 2*c*present-previous
    a, b, _, _ = circle(next_alpha)
    return y, a*present-b*y


def access(L, transitions, inputs=None, *, rtol=TOL):
    """k transitions; observe before each, predict after last. Inputs are state offsets."""
    L = np.atleast_2d(np.asarray(L, complex))
    A = np.asarray(transitions, complex)
    n = L.shape[1]
    if A.ndim != 3 or not len(A) or A.shape[1:] != (n, n):
        raise ValidationError("Supply nonempty ordered square transitions")
    offsets = np.zeros((len(A), n)) if inputs is None else np.asarray(inputs, complex)
    if offsets.shape != (len(A), n) or not np.isfinite(offsets).all():
        raise ValidationError("Expected one known finite offset per step")
    product, offset = np.eye(n), np.zeros(n)
    rows, bias = [], []
    for transition, control in zip(A, offsets):
        rows.append(L @ product)
        bias.append(L @ offset)
        product, offset = transition @ product, transition @ offset+control
    O = np.vstack(rows)
    recovery = reconstruct(O, np.eye(n), rtol=rtol)
    prediction = reconstruct(O, L @ product, rtol=rtol)
    null = np.linalg.svd(O, full_matrices=True)[2][recovery.rank:].conj().T
    return dict(matrix=O, bias=np.concatenate(bias), next_bias=L @ offset,
                recovery=recovery, prediction=prediction, null=null, rtol=rtol)


def turn(t, theta):
    """Test the actual Eq. 18 action. Never advance on rejection."""
    if not 0 < theta < pi/2:
        raise ValidationError("Turn outside the open quadrant")
    alpha = sin(theta)/(cos(theta)+sin(theta))
    step = equation18(state(t), alpha=alpha, phase=pi/2)
    return dict(t=t, theta=theta, alpha=alpha, status=step.status, overlap=step.overlap,
                tolerance=step.tolerance, raw_norm=float(np.linalg.norm(step.raw)),
                successor=t+theta if step.status == "valid" else None)


def feedback(t, base=pi/4, epsilon=1/8, *, estimate=None):
    if not 0 < base-abs(epsilon) <= base+abs(epsilon) < pi/2:
        raise ValidationError("Policy permits a non-strict step")
    z = cos(2*t) if estimate is None else estimate
    if not abs(z) <= 1:
        raise ValidationError("Invalid estimate")
    return dict(turn(t, base+epsilon*z), observation=z, base=base, epsilon=epsilon,
                protocol="ideal Z" if estimate is None else "sampled Z")


def discontinuous(t):
    return turn(t, pi/8 if cos(2*t) >= 0 else 3*pi/8)


def diffuse(fields, weights, kappa, alpha=.5):
    """Dimensionless, synchronous; W[i,j] from j into i, shared vector gauge."""
    F, W = np.asarray(fields, complex), np.asarray(weights, float)
    if (F.ndim != 2 or W.shape != (len(F), len(F)) or not (W >= 0).all()
            or not np.isfinite(W).all() or not 0 <= kappa < np.inf):
        raise ValidationError("Invalid graph")
    result = []
    for f, row in zip(F, W):
        raw = raw_update(f, alpha=alpha, phase=pi/2)
        coupled = raw+kappa*(row @ (F-f))
        scale = np.linalg.norm(f) or 1.
        budget = 1+kappa*(row @ np.linalg.norm(F-f, axis=1))/scale
        result.append(assess_update(f, coupled, budget=budget))
    return result


def pair(t, u, kappa=1/8, base=pi/4):
    """Synchronous full (y,z) access, not a Z-only observer."""
    if not 0 < base-abs(kappa) <= base+abs(kappa) < pi/2:
        raise ValidationError("Unsafe phase interaction")
    shift = kappa*(sin(2*u)*cos(2*t)-cos(2*u)*sin(2*t))
    return turn(t, base+shift), turn(u, base-shift)


def aggregate(t, u):
    a, b = np.exp(2j*np.array([t, u]))
    delta = np.angle(b*a.conjugate())/2
    radius = abs(a+b)/2
    return delta, radius, (a+b)/(2*radius) if radius > TOL else None, a*b


def ray_distance(f, g):
    return geometry(f, g).angle


def design(records, lags):
    """Independent rows are trajectories. Never join the end of one to another."""
    z = np.asarray(records, float)
    if lags not in (1, 2) or z.ndim != 2 or z.shape[1] < 3 or not np.isfinite(z).all():
        raise ValidationError("Need finite trajectories with at least three observations")
    x = np.stack([z[:, 1:-1], z[:, :-2]], axis=-1).reshape(-1, 2)
    return x[:, :lags], z[:, 2:].ravel()


def fit(records, lags):
    x, y = design(records, lags)
    weights, _, rank, _ = np.linalg.lstsq(x, y, rcond=TOL)
    if rank != lags:
        raise ValidationError("Rank deficient training data")
    return weights


def quantize(z, bits):
    """1..24 logical bits; saturating binary64 encoder, ties to higher level."""
    z = np.asarray(z, float)
    if type(bits) is not int or not 1 <= bits <= 24 or not np.isfinite(z).all():
        raise ValidationError("Expected finite data and 1..24 bits")
    maximum = (1 << bits)-1
    code = np.floor((z.clip(-1, 1)+1)*maximum/2+.5).astype(np.uint32)
    return code, 2.*code/maximum-1
