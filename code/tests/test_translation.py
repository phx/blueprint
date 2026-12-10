"""Independent oracles and counterexamples for Paper III."""
import numpy as np
import pytest
import sympy as sp

from core.errors import ValidationError
from core.formulas import measurement_update
from core.geometry import geometry
from core.observations import reconstruct
from core.scale_models import scale_action
from core.self_replication import equation18, raw_update
from core.translation import (observed_update, scale_coordinates, error_bound,
                              geometric_channel, kraus, cyclic_observation, joint_system)

I = np.eye(2)
X, Y, Z = I[::-1], np.array([[0,-1j],[1j,0]]), np.diag([1,-1])
P, Q = np.diag([1.,0.]), np.diag([0.,1.])


def close(a, b):
    np.testing.assert_allclose(a, b, atol=1e-12, rtol=0)


def projector(f):
    return np.outer(f, f.conj())


def test_ipt001_fibers():
    L = I[:1]
    assert reconstruct(L, I[1:]).transform is None
    assert observed_update(L, X).transform is None
    A = np.array([[2,0],[1,1]])
    B = observed_update(L, A).transform
    for n in range(7):
        close(L @ np.linalg.matrix_power(A,n), np.linalg.matrix_power(B,n) @ L)
    close(L @ P, L)
    close(L @ P @ I[0], [1])
    close(L @ I[1], [0])
    close(observed_update(0*L,X).transform, [[0]])
    with pytest.raises(ValidationError):
        observed_update(L, np.ones((3,2)))


def test_ipt002_normalization():
    J, _, _, _ = joint_system(.3)
    f = I[0]
    params = dict(alpha=.3, phase=np.pi/2)
    g = raw_update(f, **params)
    for L in [J, 3j*J]:
        close(raw_update(L@f, **params), L@g)
        close(equation18(L@f, **params).child, L@equation18(f, **params).child)
        close(geometry(f,g).amplitude, geometry(L@f,L@g).amplitude)
    assert not np.allclose(raw_update(J@f,eta=1,**params), J@raw_update(f,eta=1,**params))
    # Conjugate raw map by an anisotropic change. Parent-norm restoration fails.
    L = np.diag([1,2])
    B = L @ (.7*I+.3j*X) @ np.linalg.inv(L)
    close(B@L@f,L@g)
    assert not np.isclose(geometry(f,g).amplitude,geometry(L@f,L@g).amplitude)
    assert not np.allclose(L@g/np.linalg.norm(g),L@g/np.linalg.norm(L@g))
    assert geometry(P@f,P@g).amplitude == 1


def test_ipt003_scale():
    t, e, u, v = sp.symbols("t e u v",positive=True)
    field = t**2*e + e**3
    q = e*u/(v*t)
    assert sp.simplify((t/u)**3*field.subs({t:u,e:v*q}, simultaneous=True)-field) == 0
    assert sp.simplify(t*field.diff(t)+e*field.diff(e)-3*field) == 0
    assert field.subs({t:2,e:2})+1 != 8*(field.subs({t:1,e:1})+1)
    close(scale_action(*scale_action(2,3,5),7),scale_action(2,3,35))
    close(scale_coordinates(2,3,1,2),scale_coordinates(2000,300,1000,200))
    close(scale_coordinates(10,15,1,2),[10,.75])
    with pytest.raises(ValidationError):
        scale_coordinates(1,1,0,1)


def test_ipt004_residual():
    for K in (.5,1,2):
        for n in range(10):
            exact = .25*K**n + .125*sum(K**j for j in range(n))
            x, y = .25, 0
            for _ in range(n):
                x, y = K*x+.125, K*y
            assert error_bound(n,.125,K,.25) == exact == x-y
            assert error_bound(n,0,K) == 0
    with pytest.raises(ValidationError):
        error_bound(1,1,-1)
    for h in (1e-4,1e-8):
        a, b = h*I
        close(np.linalg.norm(a/np.linalg.norm(a)-b/np.linalg.norm(b))/np.linalg.norm(a-b),1/h)


def test_ipt005_mixture():
    a = sp.Rational(3,4)
    p, q = sp.diag(1,0), sp.diag(0,1)
    assert p+a/(1-a)*(q-p) == sp.diag(-2,3)
    assert p+(1-a)*a/(1-a)*(q-p) == sp.diag(1-a,a)
    assert (p+a/(1-a)*p).trace() == 1/(1-a)
    close(measurement_update(P,.75,[P]).trace(),1.75)
    replacement = [Q,X@P]
    for N in (0,1,4,30):
        tail = .75**(N+1)
        levels = [[I]]+[replacement]*N
        out = geometric_channel(P,.75,levels,[I])
        close(out,measurement_update(P,.75,[.25*(Q-P)]*N))
        close(out.trace(),1)
        close(out,out.conj().T)
        assert min(np.linalg.eigvalsh(out)) >= 0
        close(np.linalg.norm(out-(.25*P+.75*Q),ord="nuc"),2*tail)
        close(geometric_channel(P,.75,levels,replacement),.25*P+.75*Q)
        close(.25*sum(.75**j for j in range(N+1)),1-tail)
    for invalid in (lambda: kraus(P,[P]), lambda: kraus(P,[]),
                    lambda: cyclic_observation(P,1),lambda: cyclic_observation(np.eye(3),.5),
                    lambda: geometric_channel(P,.5,[],[I]),
                    lambda: geometric_channel(P,.5,[[I]],[np.vstack([I,0*I])])):
        with pytest.raises(ValidationError):
            invalid()


def test_ipt006_exact():
    eye, x, y, z = sp.eye(2), sp.Matrix([[0,1],[1,0]]), sp.Matrix([[0,-sp.I],[sp.I,0]]), sp.diag(1,-1)
    a, t = sp.symbols("a t", positive=True)
    k = (1-a)/(1+a)
    f = sp.Matrix([sp.cos(t),sp.I*sp.sin(t)])
    phi = lambda r: (r+a*x*r*x)/(1+a)
    A, B = eye/sp.sqrt(1+a), sp.sqrt(a/(1+a))*x
    assert sp.simplify(A.H*A+B.H*B) == eye
    sigma = (eye+k*(sp.sin(2*t)*y+sp.cos(2*t)*z))/2
    assert sp.trigsimp(sp.simplify(phi(f*f.H)-sigma)) == sp.zeros(2)
    U = (eye+sp.I*x)/sp.sqrt(2)
    p = sp.diag(1,0)
    r = phi(p).subs(a,sp.Rational(1,2))
    assert r == sp.diag(2,1)/3 and (r*r).trace() == sp.Rational(5,9)
    assert (U*r*U.H-r)**2 == eye/18
    assert phi(sp.diag(2,-1)).subs(a,sp.Rational(1,2)) == p
    for sign, target in [(1,eye-p),(-1,p)]:
        rho = (eye+sign*y)/2
        assert (rho+z*rho*z)/2 == eye/2
        assert U*rho*U.H == target


def test_ipt007_joint_and_ipt008_observable():
    for a in (.1,.5,.85):
        J,T,H,U = joint_system(a)
        k, theta = (1-a)/(1+a), np.arctan2(a,1-a)
        f, tau = I[0], P
        for n in range(1,17):
            prev = cyclic_observation(projector(f),a)
            step = equation18(J@f,alpha=a,phase=np.pi/2)
            assert step.status == "valid"
            f = U@f
            close(step.child,J@f)
            sigma = cyclic_observation(projector(f),a)
            close(sigma,U@prev@U.conj().T)
            close(np.linalg.norm(sigma-prev,ord="nuc")/2,k*abs(np.sin(theta)))
            tau = cyclic_observation(U@tau@U.conj().T,a)
            axis = np.sin(2*n*theta)*Y+np.cos(2*n*theta)*Z
            close(sigma,(I+k*axis)/2)
            close(tau,(I+k**n*axis)/2)
            close((sigma+X@sigma@X)/2,I/2)
            lifted = cyclic_observation(projector(step.child),a)
            close(lifted,J@sigma@J.T)
            close(T@lifted@T,lifted)
            close(np.trace(H@lifted),2)
        for r in (P,(I+X)/2,(I-X)/2,(I+.4*X+.3*Y)/2):
            obs = cyclic_observation(r,a)
            close(np.trace(X@obs),np.trace(X@r))
            close(np.trace(H@cyclic_observation(J@r@J.T,a)),2+2*np.trace(X@r))
            close(cyclic_observation(U@r@U.conj().T,a),U@obs@U.conj().T)
