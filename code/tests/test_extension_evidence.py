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
    participation = {f"RPD-{i:03}" for i in range(1,11)}
    closure = {f"ROC-{i:03}" for i in range(1,13)}
    required |= translation | participation | closure
    assert required <= records.keys()
    for key, r in records.items():
        assert r["empirical_status"] == "no_physical_inference"
        assert set(r["dependencies"]) <= records.keys()
        assert r["origin"] and r["statement"] and r["domain"] and r["limitations"]
        if key not in required:
            assert r["computational_status"] == "not_run" and not r["test_ids"]
            continue
        assert r["source_revision"] and r["owning_paper"]
        if key in closure:
            assert r["evidence_revision"] == "observation-v1" and r["owning_paper"] == "V"
            assert all((ROOT/path).is_file() for path in r["experiment_artifacts"])
            assert r["experiment"] and r["tolerance_policy"]
        elif key in participation:
            assert r["evidence_revision"] == "participation-v1" and r["owning_paper"] == "IV"
            assert r["mathematical_status"] == "conditional_derivation"
            assert all((ROOT/path).is_file() for path in r["experiment_artifacts"])
        elif key in translation:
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


def test_recorded_participation():
    run = ROOT/"artifacts/participation-v1"
    manifest = json.loads((run/"manifest.json").read_text())
    assert hashlib.sha256((run/"data.json").read_bytes()).hexdigest() == manifest["outputs"]["data.json"]
    data = json.loads((run/"data.json").read_text())
    cfg = manifest["config"]
    assert set(cfg["train"]).isdisjoint(cfg["held"])
    history = {row["alpha"]: row for row in data["history"]}
    near = history[1e-14]
    assert near["structural_rank"] == 2 and near["effective_rank"] == 1
    assert near["recurrence"] < 1e-15 and near["max_y_error"] > .001
    for row in history.values():
        for item in row["memory"]:
            assert item["max_error"] <= item["bound"] + cfg["atol"]
        for item in row["fixed_budget"]:
            assert item["length"] * item["bits"] == item["logical_bits"] == 8
            assert item["predictor_bits"] == 64 * item["length"]
    single, pair = history[.5]["fixed_budget"]
    np.testing.assert_allclose([single["one_step_mse"],pair["one_step_mse"]],[.5,1/450])
    assert data["raw_status"] == ["zero_raw_update","valid"]
    groups = {}
    for run in data["pairs"]:
        groups.setdefault(run["initial"],set()).add(run["mode"])
        if run["mode"] == "coupled":
            if abs(run["initial"]) <= cfg["sector"]:
                assert max(row["factor_defect"] for row in run["rows"]) < cfg["atol"]
            else:
                assert run["rows"][0]["factor_defect"] is None
    assert len(groups) == 3
    assert all(m == {"independent","coupled","random-sign","repulsive"} for m in groups.values())
    assert data["learning"]["0.5"]["ideal"]["mse"]["fitted"] < 1e-28
