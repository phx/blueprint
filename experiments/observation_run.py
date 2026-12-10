"""Paper V deterministic evidence. Run --new DIR once; --check compares bytes."""
import argparse
from hashlib import sha256
from itertools import combinations_with_replacement
import json
from math import pi
from pathlib import Path
import sys

import numpy as np
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"code"))
from core import observational_closure as roc, participation as iv, translation as ipt
from core.self_replication import equation18


CONFIG = dict(version="observation-v1", domains=[8,30], precision="binary64/complex128; exact integer labels",
              tolerance=iv.TOL, seed_noise=5101, seed_split=5102, seed_test=5103, seed_random=5104,
              sigma=.08, repetitions=8, precision_bits=[2,4,6,8,10], pool=[6,10,14,15],
              target="Z30 current index; squared chord risk; report lowest index on score ties within 1e-12",
              search="all 3-leaf multisets, 6 bits per leaf, no calibration fitting; score even phases; odd test",
              ranking="minimize calibration MSE and exact ambiguity; lexicographic tie order; retain equal objectives",
              acquisition="one synchronous classical phase per slot, common origin and units; 0 shots, no missing data or retries",
              noise="independent normal per slot incl duplicates; common mode multiplies one base error by orders",
              protocol="known classical labels or simulated expectations; not sequential projections",
              arithmetic="fixed codebooks and rules; no training, histories or warm-up except F2; see manuscript for costs")


def finite():
    rule = list(range(1,8))+[0]
    data = {}
    for name,h in dict(marker=[1]+[0]*7, parity=[0,1]*4, high=[0]*4+[1]*4).items():
        result = roc.refine(rule,h)
        oracle = [(i,j,roc.distinguish(rule,h,i,j)) for i in range(8) for j in range(i+1,8)]
        assert result["witnesses"] == oracle
        result["pair_oracle"] = oracle
        final = result["rounds"][-1]
        trials = []
        for j in range(8):
            record = h[j:]+h[:j]
            sets = list(roc.beliefs(rule,h,record))
            classes = [sorted({final[k] for k in group}) for group in sets]
            trials.append(dict(start_for_scoring=j, observations=record, possible=sets,
                               classes=classes, readings_needed=next(i+1 for i,s in enumerate(classes) if len(s)==1)))
        data[name] = dict(labels=h, trials=trials, **result)
    high = data["high"]["labels"]
    carry = [(x,int(j%4==3)) for j,x in enumerate(high)]
    full = [(x,j%4) for j,x in enumerate(high)]
    data["carry"] = dict(summary=carry, complete=full, next_high=[x^c for x,c in carry],
                         successor=[carry[j] for j in rule], collision=[1,2],
                         second_high=[high[rule[j]] for j in rule],
                         complete_update=[full[j] for j in rule], central_same_messages=carry)
    return data


def linear():
    A = sp.eye(4)[[1,2,0,3],:]
    I = sp.eye(4)
    x,h = I[:1,:],I[3:,:]
    left,right = roc.basis(A,x),roc.basis(A,h)
    tree = roc.basis(A,left.col_join(right))
    flat = roc.basis(A,x.col_join(h))
    assert flat == tree
    def rows(m):
        return np.array(m,int).tolist()
    def diagnostics(a,r):
        _,view = roc.numerical(a,r)
        info = view["recovery"]
        return dict(rank=info.rank, sigma=info.singular_values.tolist(), residual=info.residual,
                    condition=info.condition if np.isfinite(info.condition) else "infinite at cutoff",
                    prediction=view["prediction"].residual)
    return dict(A=rows(A), cyclic=rows(left), hidden=rows(h), tree=rows(tree), flat=rows(flat),
                acquisition="rows from simulator or aligned history; not computed from one sensor value",
                ranks=[int(sp.Matrix.vstack(*(x*A**j for j in range(i))).rank()) for i in (1,2,3)],
                lossy=dict(A=[[1,0],[0,-1]],parent=[1,1],witness=[[1,0],[0,1]],next=[1,-1]),
                cyclic_report=diagnostics(np.array(A,float),np.array(x,float)),
                near=diagnostics(np.eye(2),[[1,0],[1,1e-14]]), near_exact_rank=2)


def sector(n):
    a = np.sin(pi/n)/(np.sin(pi/n)+np.cos(pi/n))
    J,T,H,U = ipt.joint_system(a)
    rows = []
    for j in range(n):
        t = j*pi/n
        f = iv.state(t)
        u = np.exp(2j*t)
        step = equation18(J@f,alpha=a,phase=pi/2)
        assert step.status == "valid"
        obs = roc.harmonics(u)
        label = roc.codebook(roc.HARMONICS,n)[j]
        out = roc.decode(obs,"Q5")[0]
        rho = np.array([[1+out.real,-1j*out.imag],[1j*out.imag,1-out.real]])/2
        rows.append(dict(j=j, z=u.real, y=u.imag, label=label,
                         high_readout=np.sin(2*t+pi/8), status=step.status, overlap=step.overlap,
                         support=np.linalg.norm(T@step.child-step.child),
                         expectation=np.vdot(step.child,H@step.child).real,
                         label_error=max(abs(obs-np.exp(2j*pi*np.array(label)/n))),
                         step_error=np.linalg.norm(step.child-J@U@f),
                         density_error=np.linalg.norm(J@rho@J.T-np.outer(J@f,(J@f).conj()))))
    return dict(n=n, alpha=a, rows=rows)


def exact():
    groups = []
    for ms in [(6,),(10,),(15,),(6,10),(10,15),roc.HARMONICS,(6,6,6),(6,10,14)]:
        labels = roc.codebook(ms)
        groups.append(dict(orders=ms, labels=labels, classes=len(set(labels)),
                           ambiguity=roc.ambiguity(ms,30), circle=roc.ambiguity(ms),
                           blocks=roc.canonical(labels)))
    decoders = []
    for a,b,d in roc.codebook(roc.HARMONICS):
        mid5,mid2=(d-b)%30,(2*a-b)%30
        decoders.append(dict(Q5=mid5,Q2=mid2,flat=(a+b-d)%30,first=(a-mid5)%30,
                             second=(8*mid2-d)%30,alternative=(d-7*mid2)%30))
    return dict(groups=groups, decoders=decoders, sector30=sector(30), sector8=sector(8))


def robustness():
    rng = np.random.default_rng(CONFIG["seed_noise"])
    sigma = CONFIG["sigma"]
    m = np.array(roc.HARMONICS)
    data = {}
    for kind in ("independent","common"):
        cov = sigma**2*(np.eye(3) if kind=="independent" else np.outer(m,m))
        draws = []
        for j in range(30):
            u = np.exp(2j*pi*j/30)
            for _ in range(CONFIG["repetitions"]):
                e = rng.normal(0,sigma,3) if kind=="independent" else m*rng.normal(0,sigma)
                values = roc.harmonics(u)*np.exp(1j*e)
                candidates,score = roc.central(values,roc.HARMONICS,[1]*3)
                losses = dict(central=abs(np.exp(2j*pi*candidates[0]/30)-u)**2)
                unwrapped = {}
                for name,w in roc.WEIGHTS.items():
                    z,residual = roc.decode(values,name)
                    unwrapped[name] = float(e@w)
                    losses[name] = abs(z-u)**2
                draws.append(dict(j=j, errors=e.tolist(), off_image=residual, unwrapped=unwrapped,
                                  estimates=candidates, residual=score, losses=losses))
        data[kind] = dict(covariance=cov.tolist(), raw=draws, rejected=0, missing=0,
                          ties=sum(len(row["estimates"])>1 for row in draws),
                          analytic={k:roc.gaussian(w,cov) for k,w in roc.WEIGHTS.items()},
                          empirical={key:float(np.mean([r["losses"][key] for r in draws])) for key in losses})
    data["coefficients"] = roc.WEIGHTS
    data["adversarial"] = {}
    for name,w in roc.WEIGHTS.items():
        e = .01*np.sign(w)
        value,_ = roc.decode(np.exp(1j*e),name)
        data["adversarial"][name] = dict(errors=e.tolist(), angle=np.angle(value))
    data["precision"] = []
    for b in CONFIG["precision_bits"]:
        for name,w in roc.WEIGHTS.items():
            flat = name=="flat"
            errors = []
            for j in range(30):
                u = np.exp(2j*pi*j/30)
                values = [roc.quantized(z,b) for z in roc.harmonics(u)]
                z,_ = roc.decode(values,name,None if flat else b,b)
                errors.append(float(np.angle(z/u)))
            data["precision"].append(dict(bits=b,decoder=name,root_bits=b*(3 if flat else 2),
                    traffic=b*(3 if flat else 4),angles=errors,max_rad=max(map(abs,errors)),
                    bound=(sum(map(abs,w))+(0 if flat else abs(w[1]))+1)*pi/2**b))
    return data


def depth():
    J,T,H,U = ipt.joint_system(.5)
    rho = np.diag([1.,0.])
    results = []
    for d in (0,1,2,3,4,8,16,32,64,700):
        stack = [.5]*d
        out,logk = roc.channel_stack(rho,stack)
        k = np.exp(logk)
        encoded = roc.channel_stack(J@rho@J.T,stack)[0]
        step = roc.channel_stack(U@rho@U.conj().T,stack)[0]
        def radius(r):
            return float(np.ptp(np.linalg.eigvalsh(r)))
        fed = out
        feedback = [radius(fed)]
        for _ in range(2):
            fed = roc.channel_stack(U@fed@U.conj().T,stack)[0]
            feedback.append(radius(fed))
        results.append(dict(depth=d,K=k,log_K=logk, inverse_gain=str(3**d),
                    negative_eigenvalue=str((1-3**d)//2), fresh=[radius(out),radius(step)],
                    feedback=feedback, resolved=bool(k>iv.TOL), underflow=bool(k==0),
                    covariance=np.linalg.norm(step-U@out@U.conj().T),
                    distance=np.linalg.norm(out-step,ord="nuc")/2,
                    encoding=np.linalg.norm(encoded-J@out@J.T), support=np.linalg.norm(T@encoded-encoded)))
    return results


def change():
    rows = []
    for sign in (-1,1):
        row = iv.turn(sign*pi/4,pi/4+sign*pi/16)
        z = np.exp(4j*row["successor"])
        rows.append(dict(u_imag=sign,Q2=-1,fixed_next=1,adaptive_next=[z.real,z.imag],action=row))
    return rows


def design():
    pool = CONFIG["pool"]
    choices = list(combinations_with_replacement(pool,3))
    random = np.random.default_rng(CONFIG["seed_random"]).integers(len(choices),size=8)
    rows = []
    for ms,merge in [(roc.HARMONICS,None),(roc.HARMONICS,(1,2)),(roc.HARMONICS,(0,1))]:
        rows.append(roc.costs(30,ms,merge))
    trials = {}
    for offset,key in enumerate(("calibration","test")):
        rng = np.random.default_rng(CONFIG["seed_split"] if not offset else CONFIG["seed_test"])
        trials[key] = [dict(j=j,e=rng.normal(0,CONFIG["sigma"],3).tolist())
                       for j in range(offset,30,2) for _ in range(CONFIG["repetitions"])]
    def score(ms,split):
        selected,losses,ties = [],[],0
        for case in trials[split]:
            u = np.exp(2j*pi*case["j"]/30)
            noisy = roc.harmonics(u,ms)*np.exp(1j*np.array(case["e"][:len(ms)]))
            values = [roc.quantized(z,6) for z in noisy]
            indices,_ = roc.central(values,ms,[1]*len(ms))
            ties += len(indices)>1
            selected.append(indices[0])
            losses.append(abs(np.exp(2j*pi*indices[0]/30)-u)**2)
        return dict(selected=selected,losses=losses,mse=float(np.mean(losses)),
                    ties=ties,ambiguity_rate=ties/len(selected),missing=0,rejected=0)
    designs = [dict(orders=ms,ambiguity=roc.ambiguity(ms,30),calibration=score(ms,"calibration"))
               for ms in choices]
    def dominates(a,b):
        x,y = a["calibration"]["mse"],b["calibration"]["mse"]
        return (x<=y and a["ambiguity"]<=b["ambiguity"] and (x<y or a["ambiguity"]<b["ambiguity"]))
    frontier = [i for i,d in enumerate(designs) if not any(dominates(q,d) for q in designs)]
    for d in designs:
        d["test"] = score(d["orders"],"test")
    return dict(exact_costs=rows,designs=designs,frontier=frontier,random_indices=random.tolist(),
                trials=trials, single6=score((6,),"test"), partial=score((6,10),"test"),
                lossy="discard slot 3 of (6,10,15) after receipt: identical to partial; still 18 bits",
                resources="18 bits and three samples per triple, one round, 90 residual terms per case; "
                          "single/pair use 6/12 bits and 30/60 terms. No learned parameters.")


def encode(data):
    return (json.dumps(data,sort_keys=True,indent=2,allow_nan=False)+"\n").encode()


def main():
    parser = argparse.ArgumentParser()
    options = parser.add_mutually_exclusive_group(required=True)
    options.add_argument("--new",type=Path)
    options.add_argument("--check",action="store_true")
    args = parser.parse_args()
    data = encode(dict(H1=exact(),H2=robustness(),F=finite(),L1=linear(),T1=depth(),D1=change(),B1=design(),
                       bounds=roc.budget([2,.5],[.25,.125],[.5,.25],2,6,.5,1.)))
    paths = ["experiments/observation_run.py","tools/publication-requirements.txt"]+[
        f"code/core/{m}.py" for m in ("observational_closure","participation","translation",
                                        "geometry","self_replication","observations","scale_models")]
    manifest = encode(dict(config=CONFIG, claims=[f"ROC-{i:03}" for i in range(1,13)],
                           numpy=np.__version__,sympy=sp.__version__,python=sys.version.split()[0],
                           source_sha256={p:sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},
                           outputs={"data.json":sha256(data).hexdigest()}))
    if args.new:
        args.new.mkdir(parents=True,exist_ok=False)
    for name,value in (("manifest.json",manifest),("data.json",data)):
        if args.new:
            (args.new/name).write_bytes(value)
        elif (ROOT/"artifacts"/CONFIG["version"]/name).read_bytes()!=value:
            sys.exit("stale observation-v1 "+name)


if __name__=="__main__":
    main()
