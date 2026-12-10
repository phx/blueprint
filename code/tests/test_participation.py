"""Independent small oracles and negative controls for the restricted models."""
from fractions import Fraction as Q
from itertools import product
from math import pi, cos, sin, atan2

import numpy as np
import pytest

from core import participation as p
from core.errors import ValidationError
from core.self_replication import equation18
from core.translation import joint_system

close = np.testing.assert_allclose


def test_instrument():
    for sign in (-1, 1):
        rho = np.array([[1, -sign*1j], [sign*1j, 1]])/2
        U = joint_system(.5)[3]
        close((U @ rho @ U.conj().T)[0,0], (1-sign)/2, atol=1e-15)
        _, mixed = p.instrument(rho)
        close(U @ mixed @ U.conj().T, np.eye(2)/2, atol=1e-15)
        for a in (-1, 1):
            prob, branch = p.instrument(rho, a)
            assert prob == .5 and np.trace(branch) == 1
            close(branch @ rho @ branch, prob*branch)
            for b in (-1, 1):
                expected = Q(1+a*b*Q(4,5), 4)
                mass, final = p.sequential(rho, .25, [a,b])
                close(mass, float(expected))
                assert np.linalg.eigvalsh(final).min() >= -1e-14
                close(np.trace(final), 1)
        for path in product([-1,1], repeat=4):
            close(p.sequential(rho, .5, path)[0], 1/16)
    assert p.sequential(np.diag([1,0]), .5, [-1]) == (0., None)
    with pytest.raises(ValidationError):
        p.instrument(np.diag([-1,2]))
    with pytest.raises(ValidationError):
        p.instrument(np.diag([-1e-14,1+1e-14]), 1)
    with pytest.raises(ValidationError):
        p.sequential(rho, .5, [0])
    rng = np.random.default_rng(42)
    means, se = p.ensemble([-1,0,1], 16, rng)
    close(means[[0,2]], [-1,1])
    close(se, [0,.25,0])
    with pytest.raises(ValidationError):
        p.ensemble(1.01, 10, rng)


def test_history():
    t = atan2(3,4)/2
    z = p.ideal(t, .5, 5)
    close(z, [.8,-.6,-.8,.6,.8])
    for n in range(1,4):
        close(p.causal(z[n-1], z[n], .5), [z[n-1], z[n+1]])
    for a in (0., 1.):
        with pytest.raises(ValidationError):
            p.circle(a)
    for a, sign in ((.25, 1), (.75,-1)):
        c,s,sv,k = p.circle(a)
        close([c,s,k],[sign*.8,.6,3])
        O = np.array([[0,1],[-s,c]])
        left, values, _ = np.linalg.svd(O)
        close(sv, values)
        for e in (np.array([.01,-.01]), .01*left[:,-1]):
            y_error = (c*e[0]-e[1])/s
            assert abs(y_error) <= (abs(c*e[0])+abs(e[1]))/s+1e-15
            assert np.linalg.norm(np.linalg.solve(O,e)) <= np.linalg.norm(e)/sv[-1]+1e-15
            err, _ = p.causal(*e,a)
            assert abs(err) <= (abs(e[0])+abs(c*e[1]))/s+1e-15
        close(np.linalg.norm(np.linalg.solve(O,e)), .01/sv[-1])
    assert p.circle(1e-15)[2][-1] > 0
    X = np.array([[0,1],[1,0]])
    U = joint_system(.25)[3]
    for sign in [-1,1]:
        r = (np.eye(2)+sign*X)/2
        close(U @ r @ U.conj().T,r,atol=1e-14)


def test_access():
    I = np.eye(2)
    A = np.array([[0,1],[-1,0]])
    for op in (I,-I):
        r = p.access([0,1],[op,op])
        assert r["recovery"].rank == 1 and r["prediction"].transform is not None
        close(r["matrix"] @ r["null"], 0, atol=1e-14)
    assert p.access([0,0],[A])["recovery"].rank == 0
    assert p.access([0,0],[A])["prediction"].residual == 0
    assert p.access([0,1],[A])["prediction"].transform is None
    assert p.access([0,1],[I+1e-14*A,I])["recovery"].rank == 1
    B = np.array([[.8,.6],[-.6,.8]])
    model = p.access([0,1],[A,B], [[1,2],[0,1]])
    initial = np.array([.6,.8])
    future = B @ (A @ initial+[1,2])+[0,1]
    close(model["prediction"].transform @ (np.array([.8,1.4])-model["bias"])
          + model["next_bias"], [future[-1]])
    close(p.causal(.8,-.6,.5,.25)[1], (B @ A @ initial)[1])
    assert not np.isclose(p.causal(.8,-.6,.5)[1], (B @ A @ initial)[1])
    for transitions,controls in (([],None), ([A], [[1]])):
        with pytest.raises(ValidationError):
            p.access([0,1],transitions,controls)


def test_collective():
    I = np.eye(3)
    a,b = I[:2],I[1:]
    rank = lambda L: p.access(L, [I])["recovery"].rank
    assert rank(a) == rank(b) == rank(np.vstack([a,a])) == 2
    assert rank(np.vstack([a,b])) == 3
    assert np.linalg.norm(b @ p.access(a,[I])["null"]) == 1
    # Delaying the y sensor by one quarter cycle duplicates present z.
    A = np.array([[0,1],[-1,0]])
    assert np.linalg.matrix_rank([[0,1], A[0]]) == 1
    assert not np.allclose(np.eye(2) @ [.6,.8], np.eye(2)[::-1] @ [.6,.8])
    assert p.access(np.eye(2),[A])["recovery"].rank == 2


def test_feedback():
    for t in np.linspace(-pi,pi,33):
        row = p.feedback(t)
        close(p.feedback(t+pi)["successor"],row["successor"]+pi)
        close(p.feedback(t,epsilon=0)["alpha"], .5)
        assert row["status"] == "valid"
        close(row["overlap"], cos(row["theta"]))
        J,T,H,U = joint_system(row["alpha"])
        f = J @ p.state(t)
        g = J @ p.state(row["successor"])
        close(equation18(f,alpha=row["alpha"],phase=pi/2).child,g,atol=2e-15)
        close(T @ g,g,atol=1e-14)
        close(np.vdot(g,H @ g),2,atol=1e-14)
        close(U @ p.state(t), p.state(row["successor"]),atol=1e-14)
    close(p.feedback(pi/4)["successor"]-p.feedback(0)["successor"],pi/4-1/8)
    for t in [3*pi/8,pi/8]:
        assert p.discontinuous(t)["successor"] != pi/2
    assert p.feedback(0,estimate=-1)["protocol"] == "sampled Z"
    assert p.turn(0,1e-14)["successor"] is None
    for action in (lambda:p.feedback(0,epsilon=pi/4), lambda:p.feedback(0,estimate=2),
                   lambda:p.turn(0,0),lambda:p.turn(0,pi/2)):
        with pytest.raises(ValidationError):
            action()
    first = equation18([1,0],alpha=.5,phase=0)
    assert first.status == "valid"
    assert equation18(first.child,alpha=.5,phase=pi).status == "zero_raw_update"


def test_interaction():
    edges = [[0,1],[0,0]]
    assert p.diffuse([[1,0],[0,-1j]],edges,.5)[0].status == "zero_raw_update"
    assert p.diffuse([[1,0],[0,1j]],edges,.5)[0].status == "orthogonal_successor"
    assert p.diffuse([[1,0],[0,-1j]],edges,0)[0].status == "valid"
    with pytest.raises(ValidationError):
        p.diffuse([[1,0]],edges,.5)
    with pytest.raises(ValidationError):
        p.pair(0,0,kappa=pi/4)
    t,u = 0.,pi/8
    q = 1-.5*cos(pi/4)
    for n in range(12):
        a,b = p.pair(t,u)
        assert a["status"] == b["status"] == "valid"
        x,y = a["successor"],b["successor"]
        close(x+y,t+u+pi/2)
        close(y-x,u-t-.25*sin(2*(u-t)),atol=1e-14)
        assert abs(y-x) <= q**(n+1)*pi/8
        t,u = x,y
    for k in (0,-.125):
        a,b = p.pair(0,pi/8,k)
        assert b["successor"]-a["successor"] >= pi/8-1e-14


def test_factor():
    for t,u in ((0,pi/8),(pi,pi/8),(0,pi/2)):
        delta,r,c,product = p.aggregate(t,u)
        a,b = p.pair(t,u)
        _,new_r,new_c,new_product = p.aggregate(a["successor"], b["successor"])
        close(new_product,-product,atol=1e-14)
        if c is None:
            assert new_c is None and new_r < 1e-14
        else:
            close(new_c,1j*c)
            close(r,cos(delta))
            assert new_r > r
    v = pi/16
    close(p.aggregate(-v,v)[1:],p.aggregate(v,-v)[1:])
    close([p.aggregate(t+3*v,-t+5*v)[1] for t in (-v,v)], [cos(pi/4),1])


def test_distance():
    f,g = np.eye(2)
    close(p.ray_distance(f,g),pi/2)
    close(p.ray_distance(f,3j*f),0)
    with pytest.raises(ValidationError):
        p.ray_distance(f,0*f)
    for t,u,v in np.random.default_rng(0).uniform(-pi,pi,(30,3)):
        a,b,c = 2j*p.state(t),-3*p.state(u),p.state(v)
        close(p.ray_distance(a,b),np.arccos(abs(cos(t-u))))
        close(p.ray_distance(a,b),p.ray_distance(b,a))
        assert p.ray_distance(a,b) <= p.ray_distance(a,c)+p.ray_distance(c,b)+1e-14


def test_prediction():
    train = [p.ideal(t,.25,32) for t in (.3,.8)]
    held = [p.ideal(1.,.25,32)]
    w = p.fit(train,2)
    close(w,[1.6,-1])
    x,y = p.design(held,2)
    close(x @ w,y,atol=1e-14)
    x2,_ = p.design([[1,0,-1],[-1,0,1]],1)
    close(x2,0)
    close(p.design([[1,0,-1],[-1,0,1]],1)[1], [-1,1])
    changed = np.array(held)
    changed[0,2] += 100
    close(p.design(changed,2)[0][0], x[0])
    for data in ([[0,0]], [[1,1,1]]):
        with pytest.raises(ValidationError):
            p.fit(data,2)


def test_memory():
    for b in range(1,6):
        levels = np.linspace(-1,1,2**b)
        codes, values = p.quantize(levels,b)
        close(values,levels,atol=1e-14)
        assert len(set(codes)) == 2**b
        _,grid = p.quantize(np.linspace(-1,1,1001),b)
        assert max(abs(grid-np.linspace(-1,1,1001))) <= 1/(2**b-1)+1e-14
    close(p.quantize([-2,0,.1,2],1)[0],[0,1,1,1])
    for b in [0,25,True]:
        with pytest.raises(ValidationError):
            p.quantize(0,b)
    prev,now = p.quantize([.01,-.01],4)[1]
    assert abs(p.causal(prev,now,1e-6)[0]) > 1e4
