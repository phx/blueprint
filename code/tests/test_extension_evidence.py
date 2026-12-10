"""Keep proof, implementation and finite run evidence distinct and findable."""
import ast
import hashlib
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
RUN = ROOT / "artifacts/extension-v1"


def test_extension_ledger_links():
    ledger = json.loads((ROOT/"data/extension_claims.json").read_text())
    records = {r["claim_id"]: r for r in ledger["claims"]}
    assert len(records) == len(ledger["claims"])
    required = {f"A{i:02}" for i in range(1,8)} | {f"C{i:02}" for i in range(1,22)}
    translation = {f"IPT-{i:03}" for i in range(1,9)}
    required |= translation
    assert required <= records.keys()
    for key, r in records.items():
        assert r["empirical_status"] == "no_physical_inference"
        assert set(r["dependencies"]) <= records.keys()
        assert r["origin"] and r["statement"] and r["domain"] and r["limitations"]
        if key not in required:
            assert r["computational_status"] == "not_run" and not r["test_ids"]
            continue
        assert r["source_revision"] and r["owning_paper"]
        if key in translation:
            assert r["evidence_revision"] == "translation-v1" and r["owning_paper"] == "III"
            assert r["mathematical_status"] in {"conditional_derivation","explicit_construction"}
            assert all((ROOT/path).is_file() for path in r["experiment_artifacts"])
        else:
            assert r["evidence_revision"] == RUN.name
        assert key in (ROOT/r["proof_artifact"]).read_text()
        assert (ROOT/r["implementation_path"]).is_file()
        assert r["test_ids"]
        for node in r["test_ids"]:
            path, name = node.split("::")
            tree = ast.parse((ROOT/path).read_text())
            assert name in {n.name for n in tree.body if isinstance(n, ast.FunctionDef)}
    assert records["A03"]["mathematical_status"] == "refuted_as_stated"
    assert records["A03"]["computational_status"] == "counterexample_reproduced"


def test_recorded_experiment():
    manifest = json.loads((RUN/"manifest.json").read_text())
    for name, digest in manifest["outputs"].items():
        assert hashlib.sha256((RUN/name).read_bytes()).hexdigest() == digest
    data = json.loads((RUN/"data.json").read_text())
    assert len(data["matrix_errors"]) == 64 and max(data["matrix_errors"]) < 1e-13
    assert len(data["circle"]) == 128 and max(r["residual"] for r in data["circle"]) < 1e-12
    assert {r["status"] for r in data["decisions"]} == {
        "zero_parent","zero_raw_update","collinear_successor","orthogonal_successor",
        "numerically_unresolved","valid"}
    for row in data["law"]:
        assert np.isclose(row["fixed"],np.cos(row["t"])**2)
        assert np.isclose(row["transported"],1)
    for row in data["span"]:
        sv = np.array(row["singular"])
        assert row["effective"] == sum(sv > 1e-12*sv[0])
    assert any(r["effective"] < r["exact"] for r in data["span"])
    assert data["average"][-1]["status"] == "numerically_unresolved"
    assert data["product"][-1]["underflow"] is True
