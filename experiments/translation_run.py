"""Replay IPT-005..008 against analytic predictions. No stochastic inputs."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"code"))
from core.translation import cyclic_observation, geometric_channel, joint_system
from core.self_replication import equation18


def experiment():
    eye = np.eye(2)
    rows = []
    for a in (.1,.5,.85):
        J,T,H,U = joint_system(a)
        k, theta = (1-a)/(1+a), np.arctan2(a,1-a)
        f, tau = J[:,0], np.diag([1.,0.])
        prev = cyclic_observation(np.outer(f,f),a)
        for n in range(1,33):
            step = equation18(f,alpha=a,phase=np.pi/2)
            if step.status != "valid":
                raise ArithmeticError(step.status)
            f = step.child
            obs = cyclic_observation(np.outer(f,f.conj()),a)
            tau = cyclic_observation(U@tau@U.conj().T,a)
            low = J.T@obs@J
            levels = [[eye if j%2 == 0 else eye[::-1]] for j in range(n+1)]
            approx = geometric_channel(np.outer(J.T@f,J.T@f.conj()),a,levels,[eye])
            err = np.linalg.norm(low-approx,ord="nuc")/2
            if err > a**(n+1)+1e-12:
                raise ArithmeticError("tail bound")
            actual = [np.linalg.norm(low-eye/2,ord="nuc"),
                      np.linalg.norm(tau-eye/2,ord="nuc"),
                      np.linalg.norm(obs-prev,ord="nuc")/2,
                      np.trace(H@obs).real]
            np.testing.assert_allclose(actual,[k,k**n,k*np.sin(theta),2],rtol=0,atol=1e-12)
            np.testing.assert_allclose(T@obs@T,obs,rtol=0,atol=1e-12)
            rows.append([a,n,*[round(float(x),9) for x in actual+[err]]])
            prev = obs
    return {"columns":["alpha","step","observed_radius","repeated_radius",
                       "adjacent_distance","H_mean","tail_distance"],"rows":rows}


def encode(obj):
    return (json.dumps(obj,sort_keys=True,indent=2)+"\n").encode()


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check",action="store_true")
    mode.add_argument("--new",type=Path)
    args = parser.parse_args()
    data = encode(experiment())
    paths = ["experiments/translation_run.py","code/core/translation.py",
             "code/core/self_replication.py","code/core/observations.py",
             "code/core/scale_models.py","code/core/geometry.py"]
    manifest = encode(dict(claims=["IPT-005","IPT-006","IPT-007","IPT-008"],
        numpy=np.__version__,atol=1e-12, decimals=9, seed=None,
        source_sha256={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in paths},
        outputs={"data.json":hashlib.sha256(data).hexdigest()}))
    if args.new:
        args.new.mkdir(parents=True,exist_ok=False)
    for name, result in [("data.json",data),("manifest.json",manifest)]:
        if args.new:
            (args.new/name).write_bytes(result)
        elif (ROOT/"artifacts/translation-v1"/name).read_bytes() != result:
            sys.exit("stale translation experiment: "+name)


if __name__ == "__main__":
    main()
