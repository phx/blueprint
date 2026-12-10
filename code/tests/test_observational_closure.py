"""Independent finite, algebraic and bounded oracles for ROC-001..012."""
from itertools import combinations, product
from math import pi

import numpy as np
import pytest
import sympy as sp

from core import observational_closure as c, participation as iv, translation as ipt
from core.errors import ValidationError
from core.observations import reconstruct
from core.self_replication import equation18

close = np.testing.assert_allclose


def test_task():
    assert c.witness([0,0],[0,0]) is None
    assert c.witness([0,0],[0,1]) == (0,1)
    for x,y in [([],[]),([1],[])]:
        with pytest.raises(ValidationError):
            c.witness(x,y)
    for w,h in [([],[]),([1],[0]),([0],[.2]),([0],[])]:
        with pytest.raises(ValidationError):
            c.refine(w,h)
    A = np.diag([1,-1])
    for row in np.eye(2):
        assert ipt.observed_update(row[None,:], A).transform is not None
    assert ipt.observed_update([[1,1]], A).transform is None
    assert c.witness([1,1],[1,-1]) == (0,1)
    L = np.array([[1],[1]])
    assert reconstruct(L[:1],L).residual < 1e-14
    assert reconstruct([[1,0]],np.eye(2)).transform is None
    bits = list(product(range(2), repeat=2))
    xor = [a^b for a,b in bits]
    for leaf in zip(*bits):
        assert sorted(zip(leaf,xor)) == bits
        assert c.witness(leaf,xor)
    assert c.witness(bits,xor) is None


def partitions(n, prefix=()):
    if len(prefix) == n:
        yield prefix
    else:
        for i in range(max(prefix, default=-1)+2):
            yield from partitions(n, prefix+(i,))


def test_refinement():
    checked = 0
    for n in range(1,5):
        states = range(n)
        pairs = list(combinations(states,2))
        partitions_as_pairs = [{(i,j) for i,j in pairs if t[i]==t[j]} for t in partitions(n)]
        for w in product(states,repeat=n):
            stable = [p for p in partitions_as_pairs if all(
                w[i]==w[j] or tuple(sorted((w[i],w[j]))) in p for i,j in p)]
            for h in product(range(2), repeat=n):
                checked += 1
                result = c.refine(w,h)
                rounds = result["rounds"]
                assert len(rounds)-2 <= n-len(set(h)) and rounds[-1] == rounds[-2]
                final = rounds[-1]
                same = {(i,j) for i,j in pairs if final[i]==final[j]}
                assert same in stable
                assert all(p <= same for p in stable if all(h[i]==h[j] for i,j in p))
                assert result["witnesses"] == [(i,j,c.distinguish(w,h,i,j)) for i,j in pairs]
                for i in states:
                    assert result["output"][final[i]] == h[i]
                    assert result["transition"][final[i]] == final[w[i]]
                renamed = c.refine([n-1-j for j in reversed(w)], [1-x for x in reversed(h)])
                assert c.canonical(reversed(renamed["rounds"][-1])) == final
    assert checked == 4330


def test_acquisition():
    w = list(range(1,8))+[0]
    for h,counts in [([1]+7*[0],[2,3,4,5,6,7,8,8]),([0,1]*4,[2,2]),([0]*4+[1]*4,[2,4,6,8,8])]:
        r = c.refine(w,h)
        assert [len(set(row)) for row in r["rounds"]] == counts
        for start in range(8):
            stream = [h[(start+n)%8] for n in range(8)]
            seen = list(c.beliefs(w,h,stream))
            for n, possible in enumerate(seen):
                assert (start+n)%8 in possible
                assert list(c.beliefs(w,h,stream[:n+1]))[-1] == possible
    assert [len(t) for t in c.beliefs(w,[1]+7*[0],[0]*7)] == [7,6,5,4,3,2,1]
    with pytest.raises(ValidationError,match="Inconsistent"):
        list(c.beliefs(w,[1]+7*[0],[1,1]))
    high = [i//4 for i in range(8)]
    s = [(x,int(i%4==3)) for i,x in enumerate(high)]
    assert [a^b for a,b in s] == [high[i] for i in w]
    assert s[1]==s[2] and (s[w[1]],s[w[2]]) == ((0,0),(0,1))
    assert c.witness(s,[s[j] for j in w])
    assert c.witness(s,[high[w[j]] for j in w])
    assert c.witness([(x,i%4) for i,x in enumerate(high)], w) is None


def test_linear():
    I = sp.eye(4)
    A = I[[1,2,0,3],:]
    x,y,z,h = [I[i,:] for i in range(4)]
    B = lambda *rows:c.basis(A,sp.Matrix.vstack(*rows))
    assert [sp.Matrix.vstack(*(x*A**j for j in range(k))).rank() for k in (1,2,3)] == [1,2,3]
    assert B(x) == B(x+y,z) == B(B(x)) == I[:3,:]
    assert B(B(x,y),h) == B(x,B(y,h)) == B(x,y,h) == B(I) == I
    assert B(0*x).rows == 0 and B(h) == h
    assert B(x).row_join(sp.zeros(3,0)).nullspace() == [h.T]
    swap = sp.Matrix([[0,1],[1,0]])
    assert c.basis(swap,swap[:1,:]) == c.basis(swap,swap[1:,:]) == sp.eye(2)
    assert c.basis(swap,sp.zeros(1,2)).rows == 0
    tiny = sp.Matrix([[1,0],[1,sp.Rational(1,10**14)]])
    assert c.basis(sp.eye(2),tiny) == sp.eye(2)
    assert c.numerical(np.eye(2),np.array(tiny,float))[0].shape == (1,2)
    rows, report = c.numerical(np.array(A,float),np.array(x,float))
    close(rows.conj().T @ rows,np.diag([1,1,1,0]))
    close(report["matrix"] @ np.array(h.T,float),0)
    assert report["prediction"].residual < 1e-12
    for bad in (None,lambda a:a*a,np.eye(4),A[:2,:],sp.Matrix([[.5]])):
        with pytest.raises(ValidationError):
            c.basis(bad,x)
    with pytest.raises(ValidationError):
        c.numerical(lambda x:x**2,x)
    with pytest.raises(ValidationError):
        c.numerical(np.eye(3),np.eye(2))


def test_harmonics():
    for n in (4,8,30):
        for ms in [(6,),(10,),(15,),(6,6),(6,10),(10,15),(6,10,14),c.HARMONICS]:
            values = c.codebook(ms,n)
            assert len(set(values))*c.ambiguity(ms,n) == n
            for r in range(1,31):
                failed = c.witness(values,c.codebook([r],n))
                assert (failed is None) == (r%c.ambiguity(ms,n)==0)
                root = np.exp(2j*pi/c.ambiguity(ms))
                close(c.harmonics(root,ms),1,atol=1e-13)
                assert np.isclose(root**r,1) == (r%c.ambiguity(ms)==0)
    assert c.ambiguity([15],4)==1 and c.ambiguity([15])==15
    for bad in [(),(0,),(-1,),(.5,)]:
        with pytest.raises(ValidationError):
            c.ambiguity(bad)
    with pytest.raises(ValidationError):
        c.codebook([1],0)
    assert c.harmonics(1j,[4])[0]==1
    for j,(a,b,d) in enumerate(c.codebook(c.HARMONICS)):
        assert (a+b-d)%30 == (a-(d-b))%30 == (8*(2*a-b)-d)%30 == j
        assert (3*(2*a-b)-a)%30 == (5*(2*a-b)-b)%30 == 0
        assert (2*(d-b)-b)%30 == (3*(d-b)-d)%30 == 0
        u = np.exp(2j*pi*j/30)
        leaves = c.harmonics(u)
        close(leaves,np.exp(2j*pi*np.array([a,b,d])/30),atol=2e-14)
        for tree in c.WEIGHTS:
            estimate,residuals = c.decode(leaves,tree)
            close(estimate,u,atol=1e-13)
            close(residuals,0,atol=1e-13)
        assert c.central(leaves,c.HARMONICS,[1]*3)[0] == [j]
    for u in (.1,0,np.nan,np.inf):
        with pytest.raises(ValidationError):
            c.harmonics(u)
    for tree,mid in (("flat",4),("unknown",None)):
        with pytest.raises(ValidationError):
            c.decode(leaves,tree,mid)
    for w in ([1],[1,0,1]):
        with pytest.raises(ValidationError):
            c.central(leaves,c.HARMONICS,w)
    assert len(c.central([1],[6],[1])[0])==6
    with pytest.raises(ValidationError):
        c.central([1],[6],[1],n=0)
    shifted = leaves.copy()
    shifted[0] *= np.exp(2j*pi*6/30)
    assert not np.isclose(c.decode(shifted,"flat")[0],u)
    assert not np.isclose(c.decode(leaves[::-1],"flat")[0],u)


def test_noise():
    m = np.array(c.HARMONICS)
    for (name,weights), gain, bound in zip(c.WEIGHTS.items(),[3,3,321,246],[3,3,25,22]):
        assert np.dot(weights,m)==1
        close(c.gaussian(weights,np.eye(3)),[gain,2*(1-np.exp(-gain/2))])
        assert c.gaussian(weights,np.outer(m,m))[0]==1
        errors = np.sign(weights)*.01
        u = np.exp(.27j)
        leaves = c.harmonics(u)*np.exp(1j*errors)
        result,r = c.decode(leaves,name)
        close(np.angle(result/u),bound*.01)
        assert max(r)>.001
        close(c.decode(c.harmonics(u*np.exp(.3j)),name)[0],u*np.exp(.3j))
        if name!="flat":
            for bits in range(1,9):
                z = c.decode(leaves,name,bits,7)[0]
                assert abs(np.angle(z/u)) <= bound*.01+abs(weights[1])*pi/2**bits+pi/128+1e-13
    for S in ([[1,1],[0,1]],np.diag([-1,1]),[[1]]):
        with pytest.raises(ValidationError):
            c.gaussian([1,1],S)
    with pytest.raises(ValidationError):
        c.quantized(1,0)
    close(c.quantized(1j,1),-1,atol=1e-14)
    close(c.quantized(-1j,1),1)
    for bits in range(1,7):
        for t in np.linspace(-pi,pi,101):
            assert abs(np.angle(c.quantized(np.exp(1j*t),bits)*np.exp(-1j*t)))<=pi/2**bits+1e-14
    for v in (1e-14,0,.01):
        with pytest.raises(ValidationError):
            c.unit(v,.01)
    for k in (1,.1,.01):
        v = c.unit(k+.001j,.001)
        assert abs(v**15-1) <= 15*abs(v-1)+1e-14 <= 30*.001/k+1e-14


def test_depth():
    J,T,H,U = ipt.joint_system(.5)
    rho = np.diag([1.,0.])
    rotate = lambda r: U@r@U.conj().T
    for depth in range(1,9):
        weights = [.5]*depth
        k = 3.**-depth
        out,logk = c.channel_stack(rho,weights)
        close(logk,np.log(k))
        close(out,np.diag([1+k,1-k])/2)
        step = c.channel_stack(rotate(rho),weights)[0]
        close(step,rotate(out),atol=1e-14)
        close(np.linalg.norm(step-out,ord="nuc")/2,k/np.sqrt(2))
        encoded = c.channel_stack(J@rho@J.T,weights)[0]
        close(encoded,J@out@J.T)
        close(T@encoded,encoded)
        close(np.trace(H@encoded),2)
        pre = np.diag([1+3**depth,1-3**depth])/2
        assert pre[1,1]<0
        close(c.channel_stack(pre,weights)[0],rho,atol=2e-12)
        twice = c.channel_stack(step,weights)[0]
        close(np.linalg.norm(twice-np.eye(2)/2,ord="nuc"),k*k,atol=1e-14)
    lost,logk = c.channel_stack(rho,[.5]*700)
    assert np.exp(logk)==0 and np.isfinite(logk)
    assert abs(lost[0,0]-lost[1,1]) < 1e-12


def test_bounds():
    # W0(x)=Kx; Wj(x)=Kx+bj; bj=ell_j*b_prev + eps_j saturates each inequality.
    for K in (.5,1.,2.):
        defect,data,forecast = c.budget([2,.5],[.25,.125],[.5,.25],K,6,.5,1.)
        assert (defect,data)==(.25,1.5)
        x,y = 0.,.5
        for _ in range(6):
            x,y = K*x,K*y+.25
        assert forecast == y-x
    assert c.budget([3],[0],[0],1,10)==(0,0,0)
    with pytest.raises(ValidationError):
        c.budget([1],[],[0],1,1)
    assert abs(c.unit(1e-10)-c.unit(-1e-10))==2


def test_costs():
    for merge, expected in [(None,(6,6)),((1,2),(6,9)),((0,1),(5,10))]:
        counts = c.costs(30,c.HARMONICS,merge)
        assert counts["widths"]==[3,2,1] and counts["decoded"]==5
        assert (counts["root"],counts["traffic"])==expected
    with pytest.raises(ValidationError):
        c.costs(30,c.HARMONICS,(1,1))


def test_sector():
    for n in (8,30):
        a = np.sin(pi/n)/(np.sin(pi/n)+np.cos(pi/n))
        J,T,H,U = ipt.joint_system(a)
        for j in range(n):
            t = pi*j/n
            f = iv.state(t)
            u = np.exp(2j*t)
            step = equation18(J@f,alpha=a,phase=pi/2)
            assert step.status=="valid"
            close(step.child,J@U@f,atol=2e-15)
            close(step.overlap,np.cos(pi/n))
            close(T@step.child,step.child,atol=1e-14)
            close(np.vdot(step.child,H@step.child),2)
            est = c.decode(c.harmonics(u),"Q5")[0]
            reconstructed = np.array([[1+est.real,-1j*est.imag],[1j*est.imag,1-est.real]])/2
            close(J@reconstructed@J.T,np.outer(J@f,(J@f).conj()),atol=1e-14)
            if n==8:
                close(a,1-1/np.sqrt(2))
                assert (u.real>(1+1/np.sqrt(2))/2)==(j==0)
                assert (np.sin(2*t+pi/8)<0)==(j>=4)
    for s in (-1,1):
        action = iv.turn(s*pi/4,pi/4+s*pi/16)
        close(np.exp(4j*action["successor"]),np.exp(s*1j*pi/4))


def test_saved_observation():
    import json
    from pathlib import Path
    data = json.loads((Path(__file__).resolve().parents[2]/"artifacts/observation-v1/data.json").read_bytes())
    assert data["L1"]["flat"] == data["L1"]["tree"]
    for j,row in enumerate(data["H1"]["decoders"]):
        assert row["first"]==row["second"]==row["flat"]==row["alternative"]==j
    for name in ("independent","common"):
        trials = data["H2"][name]["raw"]
        for case in trials:
            for decoder,delta in case["unwrapped"].items():
                close(case["losses"][decoder], 4*np.sin(delta/2)**2,atol=1e-13)
        if name=="common":
            assert max(max(row["off_image"]) for row in trials)<1e-12
    for item in data["H2"]["precision"]:
        assert item["max_rad"]<=item["bound"]+1e-12
    search = data["B1"]
    assert len(search["designs"])==20
    assert all(t["j"]%2==0 for t in search["trials"]["calibration"])
    assert all(t["j"]%2==1 for t in search["trials"]["test"])
    for i,row in enumerate(search["designs"]):
        score = row["calibration"]["mse"]
        dominated = any((x["ambiguity"]<=row["ambiguity"] and x["calibration"]["mse"]<=score)
                        and (x["ambiguity"]<row["ambiguity"] or x["calibration"]["mse"]<score)
                        for x in search["designs"])
        assert (i in search["frontier"]) != dominated
        assert len(row["test"]["losses"]) == len(search["trials"]["test"])
        close(row["test"]["mse"],np.mean(row["test"]["losses"]))
    assert data["F"]["carry"]["collision"]==[1,2]
    assert data["T1"][-1]["underflow"]
