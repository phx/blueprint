"""Operator geometry and finite joint models C13-C16 and C19-C21."""
import math

import numpy as np
import pytest
import sympy as sp

from core.errors import ValidationError
from core.geometry import geometry
from core.laws import coupled_step, law_geometry, reflection, rotation, rule_step
from core.scale_models import capacity_depth
from core.self_replication import equation18


def test_c13_conjugacy_and_nonunitary():
    I = np.eye(2)
    bad = np.diag([np.sqrt(2),0])
    assert np.linalg.norm(I) == pytest.approx(np.linalg.norm(bad))
    assert not np.allclose(bad.T @ bad, I)
    u = np.diag([1j, -1])
    v = np.array([[1,1j],[1j,1]])/np.sqrt(2)
    w = v @ u @ v.conj().T
    np.testing.assert_allclose(w.conj().T @ w, I, atol=1e-14)
    np.testing.assert_allclose(np.poly(w), np.poly(u), atol=1e-14)
    s = abs(np.trace(u.conj().T @ w))/2
    assert 0 < s < 1 and law_geometry(u,w).amplitude == pytest.approx(s)
    z = reflection(0)
    assert law_geometry(z, -z).amplitude == pytest.approx(1)
    assert law_geometry(z, np.fliplr(I)).amplitude == 0
    with pytest.raises(ValidationError):
        law_geometry(I,[1,2])


def test_c14_fixed_basis_or_coordinate_change():
    t = sp.Symbol("t", real=True)
    c, s = sp.cos(t), sp.sin(t)
    z = sp.diag(1,-1)
    l = sp.Matrix([[c,s],[s,-c]])
    assert sp.trigsimp(l.H*l) == sp.eye(2) == sp.trigsimp(l*l)
    assert sp.trace(z*l)/2 == c
    assert l*sp.Matrix([1,0]) == sp.Matrix([c,s])
    theta = .6
    v, u, h = rotation(theta/2), reflection(theta), reflection(0)
    f = np.array([1.,0])
    np.testing.assert_allclose(v @ h @ v.T, u)
    np.testing.assert_allclose(abs(u @ f)**2,[np.cos(theta)**2, np.sin(theta)**2])
    assert not np.allclose(h @ u, u @ h)
    assert (u @ f) @ h @ (u @ f) != pytest.approx(f @ h @ f)
    P = np.outer(f,f)
    assert (u @ v @ f) @ (v @ P @ v.T) @ (u @ v @ f) == pytest.approx(1.)
    assert geometry(v @ f, u @ v @ f).angle < 1e-14


def test_c15_capacity():
    dims = [2]
    for _ in range(5):
        dims.append(dims[-1]**2)
    assert dims == [2,4,16,256,65536,4294967296] == [2**(2**n) for n in range(6)]
    for n,d in enumerate(dims):
        assert capacity_depth(2, math.log(d)) == n
        assert capacity_depth(2, math.nextafter(math.log(d),0)) == (n-1 if n else None)
    assert capacity_depth(1,0) == math.inf
    assert capacity_depth(2,1e300) == 997
    with pytest.raises(ValidationError):
        capacity_depth(0,1)


def test_c16_curve_and_off_curve():
    for delta in [np.pi/4, .34]:
        s = .45
        f = rotation(s)[:,0]
        u = reflection(2*s-delta/2)
        for _ in range(16):
            record = coupled_step(f,u,delta)
            f,u = record.state,record.law
            s += delta/2
            np.testing.assert_allclose(f,[np.cos(s),np.sin(s)], atol=1e-14)
            np.testing.assert_allclose(u,reflection(2*s-delta/2),atol=1e-14)
            assert record.state_change.amplitude == pytest.approx(np.cos(delta/2))
            assert record.law_change.amplitude == pytest.approx(np.cos(delta))
    f = np.array([1.,0])
    assert coupled_step(f,np.eye(2),.3).law_change.angle < 1e-14
    assert coupled_step(f,reflection(-.3),.3).state_change.angle < 1e-14
    # Admissible first pair need not have an admissible successor.
    first = coupled_step(f,reflection(0),.3)
    assert first.state_change.angle > .1 and first.law_change.angle > .1
    assert coupled_step(first.state,first.law,.3).state_change.angle < 1e-14
    with pytest.raises(ValidationError):
        coupled_step(f,np.zeros((2,2)),.3)


def test_c19_rule_description_and_c20_invariants():
    f, index = np.array([1.,0.]), 0
    for n in range(1,33):
        index, child = rule_step(index,f)
        assert index == n%16
        assert geometry(f,child).amplitude == pytest.approx(np.cos(np.pi/8))
        assert np.linalg.norm(child) == pytest.approx(1.)
        assert np.trace(reflection(index*np.pi/4-np.pi/8)) == pytest.approx(0.)
        f = child
    np.testing.assert_allclose(f,[1,0],atol=1e-14)
    for index,state in [(16,f),(0,[0,1])]:
        with pytest.raises(ValidationError):
            rule_step(index,state)


def test_c21_joint_subsystem():
    # True four-sample cyclic roll preserves the period-two subspace.
    S = sp.eye(4)[:,[1,2,3,0]]
    T = (sp.eye(4) + S**2)/2
    H = 2*sp.eye(4) + S + S.H
    assert T*T == T == T.H
    assert T.rank() == 2 and T*H == H*T and S*H == H*S
    assert H.eigenvals() == {0:1,2:2,4:1}
    U = (sp.eye(4)+sp.I*S)/sp.sqrt(2)
    assert T*U*T == U*T
    assert (U*T).H*(U*T) == T
    assert sp.simplify((U*T).H*H*(U*T) - T*H*T) == sp.zeros(4)
    assert U.H*U != sp.eye(4)
    H,T = np.array(H,complex), np.array(T,complex)
    f = np.array([1,0,1,0],complex)/np.sqrt(2)
    for _ in range(16):
        row = equation18(f,alpha=.5,phase=np.pi/2)
        assert row.status == "valid"
        f = row.child
        assert np.linalg.norm(T@f-f) < 1e-14
        assert np.vdot(f,H@f) == pytest.approx(2.)
        assert row.overlap == pytest.approx(1/np.sqrt(2))
