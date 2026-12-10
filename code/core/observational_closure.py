"""Paper V. Exact finite observations are distinct from noisy classical phases."""
from itertools import combinations
from math import gcd, pi

import numpy as np
import sympy as sp

from . import participation as iv, translation as ipt
from .errors import ValidationError


def witness(summary, task):
    """One conflicting pair, or None if the task factors on this exact image."""
    if not len(summary) or len(summary) != len(task):
        raise ValidationError("Nonempty aligned tables required")
    seen = {}
    for i, label in enumerate(summary):
        j = seen.setdefault(label, i)
        if task[i] != task[j]:
            return j, i


def _model(rule, labels):
    if (not len(rule) or len(labels) != len(rule) or
            any(type(x) is not int or not 0 <= x < len(rule) for x in rule)):
        raise ValidationError("Require a total finite rule on the labeled indices")
    if any(type(y) not in (int, str, bool) for y in labels):
        raise ValidationError("Use exact integer or string observation symbols")


def canonical(labels):
    table = {}
    return tuple(table.setdefault(v, len(table)) for v in labels)


def refine(rule, labels):
    """Offline only. Round k sees the output through k; include the stable comparison."""
    _model(rule, labels)
    current = canonical(labels)
    rounds = [current]
    while True:
        new = canonical((current[i], current[j]) for i,j in enumerate(rule))
        rounds.append(new)
        if current == new:
            break
        current = new
    size = max(current)+1
    reps = [current.index(i) for i in range(size)]
    return dict(rounds=rounds, sizes=[current.count(i) for i in range(size)],
                output=[labels[i] for i in reps], transition=[current[rule[i]] for i in reps],
                witnesses=[(i,j,next((k for k,r in enumerate(rounds) if r[i]!=r[j]),None))
                           for i,j in combinations(range(len(rule)),2)])


def distinguish(rule, labels, i, j):
    """Pair-cycle oracle, independent of refinement."""
    _model(rule, labels)
    visited = set()
    while (i,j) not in visited:
        if labels[i] != labels[j]:
            return len(visited)
        visited.add((i,j))
        i,j = rule[i],rule[j]


def beliefs(rule, labels, record):
    """Causal filter from observations only. Never use a simulator index to break ties."""
    _model(rule, labels)
    possible = set(range(len(rule)))
    for n, symbol in enumerate(record):
        if n:
            possible = {rule[i] for i in possible}
        possible = {i for i in possible if labels[i] == symbol}
        if not possible:
            raise ValidationError(f"Inconsistent observation at {n}")
        yield tuple(sorted(possible))


def basis(A, rows):
    """Canonical exact closure on rational matrices, including the zero subspace."""
    if (not isinstance(A, sp.MatrixBase) or not isinstance(rows, sp.MatrixBase)
            or not A.rows or A.rows != A.cols or rows.cols != A.rows
            or not all(x.is_Rational for x in (*A,*rows))):
        raise ValidationError("Expected exact rational rows and a square linear rule")
    stack = sp.Matrix.vstack(*(rows*A**k for k in range(A.rows)))
    reduced, pivots = stack.rref()
    return reduced[:len(pivots), :]


def numerical(A, rows, rtol=iv.TOL):
    """Numerical row basis and IV diagnostics, not an exact rank certificate."""
    if not isinstance(A, np.ndarray) or A.ndim != 2 or not np.isfinite(A).all():
        raise ValidationError("Supply a finite transition matrix")
    view = iv.access(rows, [A]*len(A), rtol=rtol)
    return np.linalg.svd(view["matrix"], full_matrices=False)[2][:view["recovery"].rank], view


HARMONICS = (6,10,15)
WEIGHTS = {"flat":(1,1,-1), "Q5":(1,1,-1), "Q2":(16,-8,-1), "alternative":(-14,7,1)}


def ambiguity(powers, n=None):
    """Size of each fiber. Use n=None for the full circle."""
    if not len(powers) or any(type(m) is not int or m < 1 for m in powers):
        raise ValidationError("Supply positive integer harmonics")
    if n is not None and (type(n) is not int or n < 1):
        raise ValidationError("Expected positive integer codebook size")
    return gcd(n or 0, *powers)


def codebook(powers, n=30):
    ambiguity(powers,n)
    return [tuple((j*m)%n for m in powers) for j in range(n)]


def unit(v, uncertainty=0.):
    """Return direction only for resolved amplitudes."""
    if not 0 <= uncertainty < abs(v) < np.inf or abs(v) <= iv.TOL:
        raise ValidationError("Unresolved amplitude")
    return v/abs(v)


def phases(values):
    x = np.asarray(values,complex)
    if x.ndim != 1 or not x.size or not np.all(abs(abs(x)-1) <= iv.TOL):
        raise ValidationError("Expected finite unit phases")
    return x


def harmonics(u,powers=HARMONICS):
    ambiguity(powers)
    return phases([u])[0]**np.asarray(powers)


def quantized(z,bits):
    """Nearest circular grid anchored at zero; exact half-bin ties go forward."""
    if type(bits) is not int or not 1 <= bits <= 24:
        raise ValidationError("Expected 1..24 phase bits")
    step = 2*pi/(1<<bits)
    k = np.floor(np.angle(phases([z])[0])/step+.5)
    return np.exp(1j*step*(int(k)%(1<<bits)))


def decode(values, tree, internal=None, root=None):
    a,b,d = phases(values)
    if tree not in WEIGHTS or (tree=="flat" and internal is not None):
        raise ValidationError("Invalid decoder or nonexistent internal edge")
    residuals = (abs(a**5-b**3), abs(b**3-d**2))
    if tree == "flat":
        result = a*b/d
    else:
        mid = d/b if tree == "Q5" else a*a/b
        if internal is not None:
            mid = quantized(mid,internal)
        if tree == "Q5":
            result = a/mid
        else:
            result = mid**8/d if tree=="Q2" else d/mid**7
    return (result if root is None else quantized(result,root)), residuals


def central(values,powers,weights,n=30):
    """Return all residual minimizers within absolute score tolerance, in index order."""
    z = phases(values)
    w = np.asarray(weights,float)
    if len(powers)!=len(z) or w.shape!=z.shape or not np.all((w>0) & np.isfinite(w)):
        raise ValidationError("One positive weight per observation required")
    labels = codebook(powers,n)
    bank = np.exp((2j*pi/n)*np.asarray(labels))
    costs = (abs(bank-z)**2*w).sum(axis=1)
    return np.flatnonzero(costs <= costs.min()+iv.TOL).tolist(), float(costs.min())


def gaussian(weights, covariance):
    """Unwrapped phase variance and Gaussian squared chord risk."""
    w = np.asarray(weights,float)
    S = np.asarray(covariance,float)
    if (w.ndim != 1 or not w.size or S.shape != (w.size,w.size)
            or not np.isfinite(w).all() or not np.isfinite(S).all()
            or not np.array_equal(S,S.T) or
            np.linalg.eigvalsh(S)[0] < -iv.TOL*np.linalg.norm(S)):
        raise ValidationError("Expected symmetric positive semidefinite covariance")
    variance = max(0., float(w@S@w))
    return variance, -2*np.expm1(-variance/2)


def channel_stack(rho, weights):
    """C21 input: explicitly compose channels, retain log contrast through underflow."""
    out = rho
    log_k = 0.
    for a in weights:
        out = ipt.cyclic_observation(out,a)
        log_k += np.log1p(-a)-np.log1p(a)
    return out, log_k


def budget(lipschitz, defects, errors, K, steps, initial=0., data_initial=0.):
    """Separate one-step representation mismatch from data error and rollout."""
    if not len(defects)==len(lipschitz)==len(errors):
        raise ValidationError("One defect and error per layer")
    defect, data = 0., data_initial
    for scale, eps, rounding in zip(lipschitz,defects,errors):
        defect = ipt.error_bound(1,eps,scale,defect)
        data = ipt.error_bound(1,rounding,scale,data)
    return defect, data, ipt.error_bound(steps,defect,K,initial)


def costs(n, leaves, merge=None):
    """Fixed-width exact symbols. A merge names two input slots and their GCD output."""
    def bits(exponents):
        return (n//ambiguity(exponents,n)-1).bit_length()
    widths = [bits([m]) for m in leaves]
    total = root = sum(widths)
    internal = 0
    if merge is not None:
        i,j = merge
        if not 0 <= i < j < len(leaves):
            raise ValidationError("Choose two distinct ordered leaf slots")
        internal = bits([leaves[i],leaves[j]])
        root += internal-widths[i]-widths[j]
        total += internal
    return dict(widths=widths, root=root, traffic=total, internal=internal,
                decoded=bits(leaves), rounds=1+int(merge is not None))
