"""Independent product, interface and history checks."""
from itertools import product

import numpy as np
import pytest
import sympy as sp

from core.errors import ValidationError
from core.geometry import geometry, trajectory
from core.observations import compose, product_overlap, reconstruct
from core.self_replication import equation18


def test_c06_ordered_composition():
    x, y, z = [1, 2j], [0, 1], [1, 3]
    np.testing.assert_array_equal(compose(compose(x,y),z), [0,0,1,3,0,0,2j,6j])
    np.testing.assert_array_equal(compose(x,compose(y,z)), compose(compose(x,y),z))
    for a,b in [([],y), ([np.nan],z), (np.ones(257),np.ones(256)), ([1e300],[1e300])]:
        with pytest.raises(ValidationError):
            compose(a,b)


def test_c07_product_and_closure_obstruction():
    p, q = [1, 2j], [2, 1]
    x, y = [1, 1], [2, -1]
    assert np.linalg.norm(compose(p,q)) == pytest.approx(np.linalg.norm(p)*np.linalg.norm(q))
    assert geometry(compose(p,q), compose(x,y)).amplitude == pytest.approx(
        geometry(p,x).amplitude*geometry(q,y).amplitude)
    local = equation18([1,0], alpha=.5, phase=0)
    joint = compose(local.child, local.child)
    assert np.allclose(joint, .5)
    # At e0 in d=4, parent, shift and the one-sided gradient all vanish on indices 2,3.
    assert np.array_equal(equation18([1,0,0,0], alpha=.4, eta=.2, phase=.7).child[2:], [0,0])
    assert product_overlap(.99,100)[1] == pytest.approx(float(sp.Rational(99,100)**100))
    assert product_overlap(.99,100000)[2]
    with pytest.raises(ValidationError):
        product_overlap(1.1,2)


def test_c08_access():
    a,b = sp.eye(3)[:2,:], sp.eye(3)[1:,:]
    stack = a.col_join(b)
    assert a.rank() == b.rank() == 2
    assert stack.rank() == a.rank()+b.rank()-1 == 3
    assert a*sp.eye(3)[:,2] == sp.zeros(2,1) and b*sp.eye(3)[:,2] != sp.zeros(2,1)
    assert reconstruct(a,b).transform is None
    fit = reconstruct(stack, sp.eye(3))
    assert fit.rank == 3 and fit.residual < 1e-14
    np.testing.assert_allclose(fit.transform @ [1,2,2,3], [1,2,3])
    conditioned = np.diag([1.,1e-10])
    fit = reconstruct(conditioned, np.eye(2))
    assert fit.condition == pytest.approx(1e10)
    assert (fit.transform @ [0,1e-9])[1] == pytest.approx(10)
    assert reconstruct(conditioned, np.eye(2), rtol=1e-8).transform is None
    with pytest.raises(ValidationError):
        reconstruct(a,np.eye(2))


def test_c09_histories_recombine():
    finals = []
    for choices in product([-1,1], repeat=2):
        params = [dict(alpha=.5, phase=j*np.pi/2) for j in choices]
        history = list(trajectory([1,0], params))
        assert [p for p,_ in history] == params and all(s.status == "valid" for _,s in history)
        states = [[1,0]] + [s.child for _,s in history]
        length = sum(geometry(u,v).angle for u,v in zip(states, states[1:]))
        assert geometry(states[0],states[-1]).angle <= length + 1e-14
        finals.append(states[-1])
    assert len(finals) == 4
    # (++), (--): opposite vectors; (+-), (-+): identical.
    np.testing.assert_allclose(finals, [[0,-1j],[1,0],[1,0],[0,1j]], atol=1e-14)
    rays = [np.outer(x,x.conj()) for x in finals]
    assert len(np.unique(np.round(finals,10), axis=0)) == 3
    assert len(np.unique(np.round(rays,10), axis=0)) == 2
