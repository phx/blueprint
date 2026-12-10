"""C10-C12 with independent reference expressions."""
import math
import numpy as np
import pytest
import sympy as sp

from core import formulas
from core.errors import ValidationError
from core.scale_models import (capacity_depth, contraction_bound, log_product,
                               scale_action, truncation_depth)


def test_c10_model_and_tight_bound():
    for q in (sp.Rational(0), sp.Rational(2,3), sp.Rational(9999,10000)):
        b, m = 2, 0
        fixed = b/(1-q)
        for n in range(10):
            assert m == b*(1-q**n)/(1-q)
            nxt = b + q*m
            assert contraction_bound(abs(nxt-m), q) == abs(fixed-m)
            m = nxt
    P = sp.diag(1,0)
    assert P**2 == P and P.norm(2) == 1
    with pytest.raises(ValidationError):
        contraction_bound(1,1)


def test_c11_covariance():
    t,e,l,k = sp.symbols("t e l k", positive=True)
    f = lambda t,e: t**2*e
    assert scale_action(*scale_action(t,e,l),k) == scale_action(t,e,k*l)
    assert f(*scale_action(t,e,l)) == l**3*f(t,e)
    assert t*sp.diff(f(t,e),t) + e*sp.diff(f(t,e),e) == 3*f(t,e)
    with pytest.raises(ValidationError):
        scale_action(1,2,0)


def test_c12_products_and_proxies():
    for a in [.01, .5, .95, .999]:
        n = truncation_depth(a, 1e-8)
        value, bound = log_product(a,n)
        more, _ = log_product(a,2*n+20)
        assert 0 <= value-more <= bound + 1e-12 and bound <= 1.000001e-8
        assert np.exp(log_product(a,10)[0]) == pytest.approx(formulas.recursive_product(1,a,10))
    for n in (1,3,10):
        a = sp.Rational(2,3)
        weighted = a*(1-(n+1)*a**n+n*a**(n+1))/(1-a)**2
        dim = 4+a*(1-a**n)/(1-a)
        assert weighted == sum(k*a**k for k in range(1,n+1))
        assert dim == 4+sum(a**k for k in range(1,n+1))
        assert formulas.information_content(float(a),n) == pytest.approx(-math.log(a)*float(weighted))
        assert formulas.framework_dimension(float(a),n) == pytest.approx(float(dim))
    for fn in [lambda: log_product(1,2), lambda: truncation_depth(.5,0)]:
        with pytest.raises(ValidationError):
            fn()


def test_c12_mixed_state_condition():
    d = 128
    pure, mixed = np.zeros(d), np.ones(d)/d
    pure[0] = 1
    entropy = lambda p: -sum(x*math.log(x) for x in p if x)
    assert entropy(pure) == 0 < 1 < entropy(mixed)
    assert entropy(mixed) == pytest.approx(math.log(d))
    assert capacity_depth(d,1) is None
