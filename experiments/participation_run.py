"""Small deterministic audit. Only --new writes, and only to a new directory."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys
from math import pi, sin, cos, atan2

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/"code"))
from core import participation as p


CONFIG = dict(seed=1909, observations=32, shots=256, train=[.1,.4,.9], held=[.2,.8,1.2],
              weights=[.25,.5,.75], boundary=[1e-14,1e-6,1-1e-6,1-1e-14],
              bits=[1,2,4,8], sector=pi/8, base=pi/4, gain=1/8, atol=p.TOL,
              precision="float64/complex128", protocol="ideal unless specified; angles in radians",
              features="current, previous; disjoint trajectories; one-step, clean target")


def learning(a, rng):
    c = p.circle(a)[0]
    train, held = [np.array([p.ideal(t,a,CONFIG["observations"]) for t in CONFIG[key]])
                   for key in ("train","held")]
    result = {}
    for protocol in ("ideal","ensemble"):
        x,z = (train,held) if protocol == "ideal" else [
            p.ensemble(r,CONFIG["shots"],rng)[0] for r in (train,held)]
        features = p.design(z,2)[0]
        truth = p.design(held,2)[1]
        models = dict(persistence=[1.,0.], present=[p.fit(x,1)[0],0.],
                      fitted=p.fit(x,2).tolist(), oracle=[2*c,-1.])
        loss = {k:float(np.mean((features @ w-truth)**2)) for k,w in models.items()}
        result[protocol] = dict(weights=models, mse=loss, erased_self_mse=0.,
                                erased_target_mse=float(np.mean(truth**2)),
                                training=x.tolist(), observations=z.tolist())
    np.testing.assert_allclose(result["ideal"]["weights"]["fitted"], [2*c,-1], atol=p.TOL)
    return result


def history(a):
    c,s,sv,k = p.circle(a)
    A = np.array([[c,s],[-s,c]])
    view = p.access([0,1],[A,A])
    t = atan2(3,4)/2
    z = p.ideal(t,a,CONFIG["observations"])
    y,pred = p.causal(z[:-2],z[1:-1],a)
    actual = np.sin(2*(t+np.arange(1,len(z)-1)*atan2(a,1-a)))
    memory = []
    for b in CONFIG["bits"]:
        code,decoded = p.quantize(z,b)
        estimate = p.causal(decoded[:-2],decoded[1:-1],a)[0]
        error = max(abs(estimate-actual))
        memory.append(dict(bits=b, length=2, logical_bits=b*2, dtype="uint32",
                           predictor_bits=128, distinct_pairs=len(set(zip(code[:-2],code[1:-1]))),
                           max_error=error, bound=(1+abs(c))/(s*(2**b-1))))
    budget = []
    for b, length in ((8,1),(4,2)):
        codes, decoded = p.quantize(z,b)
        x, _ = p.design([decoded],length)
        # Known-law predictors; only the record, not the coefficients, is quantized.
        weights = [c] if length == 1 else [2*c,-1.]
        budget.append(dict(bits=b, length=length, logical_bits=b*length, dtype=str(codes.dtype),
                           predictor_bits=64*length, weights=weights,
                           one_step_mse=float(np.mean((x @ weights-z[2:])**2))))
    return dict(alpha=a, singular=sv, condition=k, structural_rank=2,
                effective_rank=view["recovery"].rank, present_rank=1,
                z=z.tolist(), max_y_error=max(abs(y-actual)), amplification=1/sv[-1],
                recurrence=max(abs(pred-z[2:])), memory=memory, fixed_budget=budget)


def observe(rng):
    probe = p.ideal(pi/4,.5,CONFIG["observations"])
    means,se = p.ensemble(probe,CONFIG["shots"],rng)
    rho = np.array([[1,-1j],[1j,1]])/2
    U = p.joint_system(.5)[3]
    _,dephased = p.instrument(rho)
    # A single conditional path with retained signs; no fresh preparations here.
    path = []
    for _ in probe:
        sign = 1 if rng.random() < rho[0,0].real else -1
        prob,rho = p.sequential(rho,.5,[sign])
        path.append([sign,prob])
    sensors = {}
    truth = np.array([.6,.8])
    for name,L in (("complementary",np.eye(2)), ("duplicate",np.array([[0,1],[0,1]]))):
        view = p.access(L,[np.eye(2)])
        samples = p.ensemble(L @ truth,CONFIG["shots"]//2,rng)[0]
        sensors[name] = dict(shots_each=CONFIG["shots"]//2, readings=samples.tolist(),
                             rank=view["recovery"].rank, overlap=2-view["recovery"].rank,
                             estimate=(np.linalg.pinv(L) @ samples).tolist())
    return dict(ideal=probe.tolist(), fresh=means.tolist(), standard_error=se.tolist(),
                sequence=path, discarded_next_z=float(2*(U @ dephased @ U.conj().T)[0,0].real-1),
                sensors=sensors)


def policies():
    results = {}
    for name,policy in (("constant",lambda t:p.feedback(t,epsilon=0)),
                        ("smooth",p.feedback), ("jump",p.discontinuous)):
        t = 0.
        rows = results[name] = []
        for _ in range(CONFIG["observations"]):
            row = policy(t)
            rows.append(dict(protocol="ideal Z", observation=cos(2*t), **{
                k:v for k,v in row.items() if k not in ("protocol","observation")}))
            t = row["successor"]
            if t is None:
                break
    return results


def interactions(rng):
    results = []
    for initial in (pi/8,-pi/16,pi/2):
        for mode in ("independent","coupled","random-sign","repulsive"):
            t,u = 0.,initial
            rows = []
            for n in range(CONFIG["observations"]):
                d,r,c,P = p.aggregate(t,u)
                k = CONFIG["gain"]*dict(independent=0,coupled=1,repulsive=-1,
                                          **{"random-sign":rng.choice([-1,1])})[mode]
                a,b = p.pair(t,u,k,CONFIG["base"])
                row = dict(delta=d, R=r, kappa=k, status=[a["status"],b["status"]])
                rows.append(row)
                if None in (a["successor"],b["successor"]):
                    break
                t,u = a["successor"],b["successor"]
                _,_,new_C,new_P = p.aggregate(t,u)
                row["product_defect"] = abs(new_P+P)
                row["factor_defect"] = None if c is None or new_C is None else abs(new_C-1j*c)
                if mode == "coupled" and abs(initial) <= CONFIG["sector"]:
                    q = 1-4*CONFIG["gain"]*cos(2*CONFIG["sector"])
                    assert abs(d) <= abs(initial)*q**n+p.TOL
                    assert row["factor_defect"] < p.TOL
            results.append(dict(mode=mode, initial=initial, rows=rows,
                                rejected=sum(r["status"] != ["valid","valid"] for r in rows)))
    return results


def experiment():
    rng = np.random.default_rng(CONFIG["seed"])
    raw = p.diffuse([[1,0],[0,-1j]],[[0,1],[0,0]],.5)
    assert raw[0].status == "zero_raw_update"
    v = pi/16
    nonclosure = [p.aggregate(t+3*v,-t+5*v)[1] for t in (-v,v)]
    return dict(history=[history(a) for a in CONFIG["weights"]+CONFIG["boundary"]],
                observation=observe(rng), feedback=policies(), pairs=interactions(rng),
                raw_status=[x.status for x in raw], heterogeneous_R=nonclosure,
                learning={str(a):learning(a,rng) for a in CONFIG["weights"]},
                distance=[p.ray_distance(p.state(0),p.state(t)) for t in (0,v,pi/2)])


def encode(value):
    return (json.dumps(value, allow_nan=False, sort_keys=True, indent=2)+"\n").encode()


def main():
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--check", action="store_true")
    group.add_argument("--new", type=Path)
    args = parser.parse_args()
    data = encode(experiment())
    files = ["experiments/participation_run.py"]+[
        f"code/core/{m}.py" for m in ("participation","observations","self_replication",
                                        "geometry","translation","scale_models")]
    manifest = encode(dict(model="participation-v1", config=CONFIG, numpy=np.__version__,
                           claims=[f"RPD-{i:03}" for i in range(1,11)],
                           source_sha256={k:sha256((ROOT/k).read_bytes()).hexdigest() for k in files},
                           outputs={"data.json":sha256(data).hexdigest()}))
    if args.new:
        args.new.mkdir(parents=True, exist_ok=False)
    for name, content in (("data.json",data),("manifest.json",manifest)):
        if args.new:
            (args.new/name).write_bytes(content)
        elif (ROOT/"artifacts/participation-v1"/name).read_bytes() != content:
            sys.exit("stale participation-v1 "+name)


if __name__ == "__main__":
    main()
