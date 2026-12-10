"""Independent algebraic and finite controls C01-C05 and C17-C18."""
from itertools import repeat
from math import comb

import numpy as np
import pytest
import sympy as sp

from core.geometry import geometry, span_profile, trajectory
from core.errors import ValidationError
from core.self_replication import equation18, raw_update


def test_c01_phase_geometry():
    f = np.array([1j, 2, 3j])
    g = np.array([2j, 3j, -1])
    assert np.vdot(f, g) == 2+9j
    for phase in [0, .141, 1.9, np.pi]:
        y = g*np.exp(1j*phase)
        m = geometry(f, y)
        assert m.amplitude == pytest.approx(np.sqrt(85)/14)
        assert m.angle == pytest.approx(np.arccos(np.sqrt(85)/14))
        assert m.aligned**2 == pytest.approx(28-2*np.sqrt(85))
        assert m.distance**2 == pytest.approx(28-2*np.real((2+9j)*np.exp(1j*phase)))
    assert geometry([1], [-1]).distance == 2
    assert geometry([1], [-1]).aligned == 0
    assert geometry([1], [2j]).angle == 0
    assert geometry([1, 0], [0, 1]).angle == pytest.approx(np.pi/2)
    assert geometry([1, 0], [1e-320, 1]).aligned == pytest.approx(np.sqrt(2))
    with pytest.raises(ValidationError):
        span_profile([[1.4e308,1.4e308],[0,1.4e308]])
    for other in [[0], [1, 2]]:
        with pytest.raises(ValidationError):
            geometry([1], other)


def test_c01_impossible_overlap_is_not_clipped(monkeypatch):
    monkeypatch.setattr(np, "vdot", lambda x, y: 1.001)
    with pytest.raises(ArithmeticError, match="roundoff"):
        geometry([1], [1])


def test_c02_averaging():
    a = sp.Symbol("a", real=True)
    assert sp.Matrix([[1-a, a], [a, 1-a]]).eigenvals() == {1: 1, 1-2*a: 1}
    for alpha in [.0001, .2, .5, .7, .9999]:
        args = dict(alpha=alpha, phase=0)
        steps = list(trajectory([1, 0], repeat(args), limit=80))
        for n, (_, step) in enumerate(steps, 1):
            x = (1 - 2*alpha)**n
            expected = np.array([1+x, 1-x])/np.sqrt(2*(1+x*x))
            np.testing.assert_allclose(step.child, expected, atol=2e-14)
        if alpha == .5:
            assert len(steps) == 2 and steps[-1][1].status != "valid"
        if alpha == .2:
            assert len(steps) < 80 and steps[-1][1].status != "valid"
        for sign in [-1, 1]:
            assert equation18([1, sign], **args).status != "valid"
    with pytest.raises(ValidationError):
        list(trajectory([1, 0], [], limit=4097))


def test_c03_siblings():
    for a in [.2, .5, .7]:
        p = a*a/((1-a)**2 + a*a)
        for t, u in [(0, np.pi), (.12, 2.3), (.4, .4)]:
            x, y = [equation18([1, 0], alpha=a, phase=v) for v in (t, u)]
            assert x.status == y.status == "valid"
            assert abs(np.vdot(x.child, y.child))**2 == pytest.approx(
                1 - 4*p*(1-p)*np.sin((t-u)/2)**2, abs=2e-15)
    siblings = sp.Matrix([[1, 1], [1, -1]])/sp.sqrt(2)
    assert siblings.H*siblings == sp.eye(2)
    assert siblings[0, 0] == siblings[0, 1] == 1/sp.sqrt(2)


def test_c04_bessel():
    for d in (1, 2, 5):
        family = sp.eye(d)
        f = sp.ones(d, 1)/sp.sqrt(d)
        assert family.H * family == sp.eye(d)
        squares = [abs(f.dot(v))**2 for v in family.columnspace()]
        assert sum(squares) == 1 and d == sp.floor(1/min(squares))
        assert (min(squares) == 1) == (d == 1)


def test_c05_shift():
    for d in [2, 3, 6]:
        a = sp.Rational(1, 3)
        S = sp.eye(d)[:, [*range(1, d), 0]]
        A = (1-a)*sp.eye(d) + a*S
        cols = []
        f = np.eye(d)[0]
        for n in range(d+2):
            exact = A**n * sp.eye(d)[:, 0]
            cols.append(exact)
            assert sp.Matrix.hstack(*cols).rank() == min(n+1, d)
            if n < d:
                assert exact == sp.Matrix([comb(n,k)*a**k*(1-a)**(n-k)
                                           for k in range(d)])
            np.testing.assert_allclose(f, np.array(exact/exact.norm(), float).ravel(), atol=2e-15)
            step = equation18(f, alpha=float(a), phase=0)
            assert step.status == "valid"
            f = step.child
        assert cols[d][0] == (1-a)**d + a**d
        assert sp.Matrix.hstack(*cols[:d]).det() == a**(d*(d-1)//2)
        padded = np.eye(d+2)[0]
        for _ in range(d):
            padded = raw_update(padded, alpha=1/3, phase=0)
        assert padded[d] == pytest.approx((1/3)**d)
        assert padded[0] == pytest.approx((2/3)**d)
    matrix = np.array([[1., 1-1e-10], [0., 1e-10]])
    assert span_profile(matrix)[1] == 2
    assert span_profile(matrix, rtol=1e-8)[1] == 1
    assert abs(np.linalg.qr(matrix)[1][1, 1]) == pytest.approx(1e-10, abs=1e-18)
    with pytest.raises(ValidationError):
        span_profile([1])


def test_c17_rotation_and_inverse():
    for theta in [np.pi/4, np.pi/(2*np.sqrt(2))]:
        c, s = np.cos(theta), np.sin(theta)
        R = np.array([[c, -s], [s, c]])
        for t in np.linspace(0, 2*np.pi, 11):
            f = np.array([np.cos(t), np.sin(t)])
            np.testing.assert_allclose(R.T @ (R @ f), f, atol=3e-16)
            assert geometry(f, R @ f).amplitude == pytest.approx(c)


def test_c18_exact_circle():
    a, t, theta = sp.symbols("a t theta", real=True)
    X = sp.Matrix([[0, 1], [1, 0]])
    A = (1-a)*sp.eye(2) + sp.I*a*X
    assert sp.simplify(A.H*A - ((1-a)**2+a**2)*sp.eye(2)) == sp.zeros(2)
    U = sp.cos(theta)*sp.eye(2) + sp.I*sp.sin(theta)*X
    f = lambda v: sp.Matrix([sp.cos(v), sp.I*sp.sin(v)])
    assert sp.trigsimp(U*f(t) - f(t+theta)) == sp.zeros(2, 1)
    assert sp.trigsimp(U.H*f(t) - f(t-theta)) == sp.zeros(2, 1)
    assert sp.trigsimp(f(t).dot(f(t+theta), hermitian=True)) == sp.cos(theta)
    quarter = U.subs(theta, sp.pi/4)
    assert quarter**4 == -sp.eye(2) and quarter**8 == sp.eye(2)
    assert (1/(2*sp.sqrt(2))).is_irrational


def test_c18_raw_and_orbit():
    irrational = np.pi/(2*np.sqrt(2))
    for theta in [np.pi/4, irrational, .01, 1.56]:
        a = .5 if theta == np.pi/4 else np.sin(theta)/(np.sin(theta)+np.cos(theta))
        if theta == irrational:
            np.testing.assert_allclose([a, np.cos(theta), 2*np.sin(theta/2)],
                                       [.6686534945, .4440158403, 1.0544990846],
                                       rtol=0, atol=6e-11)
        params = dict(alpha=a, phase=np.pi/2)
        f = lambda t: np.array([np.cos(t), 1j*np.sin(t)])
        for sign in [1, -1]:
            assert equation18([1, sign], **params).status != "valid"
        rows = list(trajectory(f(0), repeat(params), limit=64))
        assert len(rows) == 64
        for n, (_, row) in enumerate(rows, 1):
            assert row.status == "valid"
            expected = f(n*theta)
            np.testing.assert_allclose(row.raw, expected*np.hypot(1-a, a), rtol=0, atol=3e-14)
            np.testing.assert_allclose(row.child, expected, rtol=0, atol=3e-14)
            assert row.overlap == pytest.approx(np.cos(theta))
            assert np.linalg.norm(row.child-f((n-1)*theta)) == pytest.approx(2*np.sin(theta/2))
            if theta == np.pi/4:
                assert (geometry(f(0), row.child).angle < 1e-12) == (n % 4 == 0)
                assert (np.linalg.norm(f(0)-row.child) < 1e-12) == (n % 8 == 0)
