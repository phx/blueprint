"""Generate bounded, deterministic mathematical controls; run from repository root."""
import argparse
import hashlib
import json
import platform
import subprocess
import sys
from itertools import repeat
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from core import formulas
from core.geometry import geometry, span_profile, trajectory
from core.laws import law_geometry, reflection, rotation
from core.observations import product_overlap, reconstruct
from core.scale_models import log_product
from core.self_replication import equation18

SEED = 18057


def records():
    data = {}
    f = np.array([1., 0.])
    angles = np.linspace(0, np.pi, 33)
    data["geometry"] = [dict(t=t, s=m.amplitude, s2=m.amplitude**2,
                             distance=m.distance, aligned=m.aligned)
                        for t in angles for m in [geometry(f, rotation(t) @ f)]]
    cases = [("seed", f, .5, 0.), ("clone", [1,1], .5, 0.),
             ("cancel", [1,1], .5, np.pi), ("A03", [1,2], 5/9, np.pi),
             ("dyadic", [4097,-4095], (2**24+1)/2**25, 0.),
             ("near", [1,1], .5, np.pi+1e-15), ("zero", [0,0], .5, 0.)]
    data["decisions"] = []
    for label, seed, a, p in cases:
        row = equation18(seed, alpha=a, phase=p)
        data["decisions"].append(dict(label=label, seed=list(seed), alpha=a, phase=p,
                                      status=row.status, overlap=row.overlap,
                                      raw_margin=row.raw_margin, tolerance=row.tolerance))
    data["average"] = []
    for n, (_, row) in enumerate(trajectory(f, repeat(dict(alpha=.2,phase=0)), limit=80), 1):
        r = .6**n
        expected = np.array([1+r,1-r])/np.sqrt(2*(1+r*r))
        data["average"].append(dict(n=n, x=row.child[0].real, y=row.child[1].real,
                                    ref_x=expected[0], ref_y=expected[1], status=row.status,
                                    residual=np.linalg.norm(row.child-expected),
                                    to_limit=np.linalg.norm(row.child-2**-.5)))
    data["siblings"] = []
    for alpha in [.5,.25]:
        children = [equation18(f, alpha=alpha, phase=t).child for t in angles]
        gram = np.abs(np.asarray(children).conj() @ np.asarray(children).T)**2
        data["siblings"].append(dict(alpha=alpha, phases=angles.tolist(), gram=gram.tolist()))
    data["span"] = []
    cols = [np.eye(10)[0]]
    for n in range(15):
        sv, rank = span_profile(np.column_stack(cols))
        data["span"].append(dict(n=n, exact=min(n+1,10), effective=rank,
                                 singular=sv.tolist(), wrap=n>=10))
        step = equation18(cols[-1],alpha=.02,phase=0.)
        if step.status != "valid":
            raise ArithmeticError(step.status)
        cols.append(step.child)
    data["product"] = [dict(count=n, log_amp=log, amplitude=s, underflow=flag)
                       for n in (1,10,100,1000,10000,100000)
                       for log,s,flag in [product_overlap(.99,n)]]
    a,b = np.eye(3)[:2], np.eye(3)[1:]
    data["access"] = []
    for name,source,target in [("stack", np.vstack([a,b]), np.eye(3)), ("missing",a,b),
                               ("ill", np.diag([1,1e-10]), np.eye(2))]:
        fit = reconstruct(source,target)
        data["access"].append(dict(name=name, singular=fit.singular_values.tolist(),
                                   residual=fit.residual, gain=fit.gain, condition=fit.condition,
                                   possible=fit.transform is not None))
    data["scale"] = []
    for n in range(1,31):
        log_p, tail = log_product(.8,n)
        data["scale"].append(dict(n=n, log_p=log_p, tail=tail,
                                  proxy=formulas.information_content(.8,n),
                                  log_capacity=n*np.log(2.)))
    data["law"] = []
    for t in angles:
        v, z = rotation(t/2), reflection(0.)
        law = v @ z @ v.T
        data["law"].append(dict(t=t, overlap=law_geometry(z,law).amplitude,
                                hs=np.linalg.norm(law), fixed=abs(f @ law @ f)**2,
                                transported=abs((v @ f) @ law @ (v @ f))**2))
    data["circle"] = []
    for theta in [np.pi/4,np.pi/(2*np.sqrt(2))]:
        alpha = .5 if theta == np.pi/4 else np.sin(theta)/(np.sin(theta)+np.cos(theta))
        params = dict(alpha=alpha,phase=np.pi/2)
        for n, (_, row) in enumerate(trajectory(f, repeat(params), limit=64),1):
            if row.status != "valid":
                raise ArithmeticError(row.status)
            expected = [np.cos(n*theta),1j*np.sin(n*theta)]
            dist = geometry(f,row.child)
            data["circle"].append(dict(theta=theta,alpha=alpha,n=n,vector=dist.distance,
                                      ray=dist.angle, overlap=row.overlap,
                                      residual=np.linalg.norm(row.child-expected)))
    # Fixed-seed regression against matrix multiplication; no inference from sample frequency.
    rng = np.random.default_rng(SEED)
    errors = []
    for _ in range(64):
        x = rng.normal(size=6) + 1j*rng.normal(size=6)
        a,p = rng.uniform(.1,.9),rng.uniform(-np.pi,np.pi)
        step = equation18(x,alpha=a,phase=p)
        matrix = (1-a)*np.eye(6) + a*np.exp(1j*p)*np.eye(6)[:,[1,2,3,4,5,0]]
        g = matrix @ x
        if step.status != "valid":
            raise ArithmeticError(step.status)
        errors.append(np.linalg.norm(step.child-g*np.linalg.norm(x)/np.linalg.norm(g)))
    data["matrix_errors"] = errors
    return data


def plot(data, path):
    fig, axs = plt.subplots(6, 2, figsize=(13,20), layout="constrained")
    fig.suptitle("Finite mathematical controls  |  dimensionless, no physical mapping", fontsize=17)
    def lines(ax, rows, x, ys, title, xlabel):
        for y in ys:
            ax.plot([r[x] for r in rows],[r[y] for r in rows], label=y, lw=1.6)
        ax.set(title=title, xlabel=xlabel)
        ax.legend(fontsize=8, ncol=2)
    a = axs.ravel()
    lines(a[0],data["geometry"],"t",["s","s2","distance","aligned"],"C01  Unit vectors in the plane","angle (rad)")
    for i,row in enumerate(data["decisions"]):
        a[1].scatter(i,row["status"],color="#007970",s=50)
    a[1].set_xticks(range(7),[r["label"] for r in data["decisions"]],rotation=25)
    a[1].set_title("A03  Swap cases, gradient off")
    lines(a[2],data["average"],"n",["x","y","ref_x","ref_y"],"C02  Swap average, alpha = 0.2","step (exact references overlay iterates)")
    a[2].lines[2].set_linestyle("--")
    a[2].lines[3].set_linestyle("--")
    image = a[3].imshow(np.hstack([r["gram"] for r in data["siblings"]]),vmin=0,vmax=1,
                        origin="lower",extent=(0,2,0,1),aspect="auto")
    a[3].axvline(1,color="white")
    a[3].set_xticks([0,.5,1,1.5,2],["0",".5","1 | 0",".5","1"])
    a[3].set(title="C03  Squared Gram magnitudes: alpha 0.5 | 0.25",
             xlabel="phase / pi (each panel)", ylabel="phase / pi")
    fig.colorbar(image, ax=a[3])
    lines(a[4],data["span"],"n",["exact","effective"],"C05  Cyclic d=10, alpha=.02, SVD cutoff 1e-12","step (wrap at 10)")
    lines(a[5],data["product"],"count",["log_amp"],"C07  Natural log amplitude, s = .99","number of factors")
    a[5].set_xscale("log")
    a[6].bar([r["name"] for r in data["access"]],[r["residual"] for r in data["access"]])
    a[6].set(title="C08  Relative reconstruction residual, cutoff 1e-12",
             xlabel="ill-conditioned fit has gain 1e10")
    lines(a[7],data["scale"],"n",["tail","proxy","log_capacity"],
          "C12  Log tail bound, proxy (.8), conditional nats","depth n; capacity assumes d = 2^n, mixed")
    lines(a[8],data["law"],"t",["overlap","hs","fixed","transported"],
          "C14  HS metrics and first outcome probability","reflection parameter (rad)")
    for j,tag in enumerate(["rational","irrational target"]):
        rows=data["circle"][64*j:64*j+17]
        for k,style in [("ray","--"),("vector","-")]:
            a[9].plot([r["n"] for r in rows],[r[k] for r in rows],style,label=tag+" "+k)
    a[9].set(title="C18  Return: ray angle (rad) and vector distance",
             xlabel="step; theta = pi/4 or pi/(2 sqrt(2))")
    a[9].legend(fontsize=8,ncol=2,loc="upper center")
    a[9].set_ylim(-.1,2.65)
    rows = data["average"]
    a[10].semilogy([r["n"] for r in rows], [r["to_limit"] for r in rows])
    a[10].axvline(rows[-1]["n"], color="red", linestyle="--", label=rows[-1]["status"])
    a[10].set(title="C02  Distance to symmetric limit, alpha = .2", xlabel="attempted step")
    a[10].legend(fontsize=8)
    for i,tag in enumerate(["pi/4","pi/(2 sqrt(2))"]):
        a[11].plot([r["n"] for r in data["circle"][64*i:64*i+64]],
                   [r["residual"] for r in data["circle"][64*i:64*i+64]],label=tag)
    a[11].set(title="C18  Error against angle addition", xlabel="step")
    a[11].legend(fontsize=8)
    fig.savefig(path,dpi=120)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path, help="new run directory")
    out = parser.parse_args().output
    out.mkdir(parents=True,exist_ok=False)
    data = records()
    (out/"data.json").write_text(json.dumps(data,allow_nan=False,indent=1,default=float)+"\n")
    plot(data,out/"controls.png")
    paths = [Path(__file__).resolve(), *sorted((ROOT/"code/core").glob("*.py")),
             ROOT/"docs/extensions/JOINT_MODELS.md"]
    digest = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    info = dict(seed=SEED, python=platform.python_version(), numpy=np.__version__,
                platform=platform.platform(), matplotlib=matplotlib.__version__,
                base=subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True).strip(),
                source_sha256={str(p.relative_to(ROOT)):digest(p) for p in paths},
                outputs={name:digest(out/name) for name in ["data.json","controls.png"]},
                limits="64 circle steps per angle, 64 sampled d=6 cases, d<=10 explicit states, 33 phases, no dense tower",
                defaults="complex128, eta=0, mu=1, e0 unless stated; all dimensionless",
                command=".venv/bin/python experiments/extension_run.py <new-directory>")
    (out/"manifest.json").write_text(json.dumps(info,indent=2)+"\n")
    print(info["outputs"])


if __name__ == "__main__":
    main()
