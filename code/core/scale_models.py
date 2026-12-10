"""Finite contraction, scale and log-domain controls C10-C12, C15."""
import math

from .errors import ValidationError


def contraction_bound(residual, q):
    if not (0 <= q < 1 and 0 <= residual < math.inf):
        raise ValidationError("Need a finite residual and a nonnegative contraction factor below one")
    return residual / (1-q)


def scale_action(t, energy, factor):
    """Positive scales act on positive t and E."""
    if not all(0 < x < math.inf for x in (t, energy, factor)):
        raise ValidationError("Expected positive finite coordinates and scale")
    return factor*t, factor*energy


def log_product(alpha, n):
    """Log of source suppression factor and upper bound on omitted log tail."""
    if not 0 < alpha < 1 or not isinstance(n, int) or not 0 <= n <= 100000:
        raise ValidationError("Expected 0 < alpha < 1 and integer depth 0..100000")
    log_p = -math.fsum(math.log1p(alpha**k) for k in range(1, n+1))
    return log_p, alpha**(n+1)/(1-alpha)


def truncation_depth(alpha, tolerance):
    """Depth sufficient in exact arithmetic; float evaluation is not an interval proof."""
    if not 0 < alpha < 1 or not 0 < tolerance < 1:
        raise ValidationError("Require alpha and tolerance in (0,1)")
    n = math.ceil((math.log(tolerance)+math.log1p(-alpha))/math.log(alpha))-1
    return max(0, n)


def capacity_depth(d, budget):
    """Largest level within a log capacity, None if no base, inf if d=1."""
    if not isinstance(d, int) or d < 1 or not 0 <= budget < math.inf:
        raise ValidationError("Require a positive integral dimension and a finite budget in nats")
    if d == 1:
        return math.inf
    base = math.log(d)
    if budget < base:
        return None
    # Compare by binary exponent and mantissa to avoid boundary rounding of log2.
    top, e = math.frexp(budget)
    bottom, b = math.frexp(base)
    return e-b-int(top < bottom)
