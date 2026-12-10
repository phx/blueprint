"""One canonical run; deterministic evidence separate from volatile diagnostics."""
from importlib.metadata import version
import json
import os
import platform
import subprocess
import sys

from publication_inputs import digest, encoded, require, sha, validation_inputs


def environment(stage):
    require(platform.python_version() == "3.9.20", "use Python 3.9.20")
    pins = (stage / "tools/publication-requirements.txt").read_text().splitlines()
    for pin in pins:
        name, wanted = pin.split("==")
        require(version(name) == wanted, "expected " + pin)
    return {"python": platform.python_version(), "packages": pins}


def outcome(phases):
    if any(p["outcome"] == "rerun" for p in phases):
        return "reruns"
    if any(p["outcome"] == "failed" and p["phase"] != "call" for p in phases):
        return "errors"
    for p in phases:
        if p["details"].startswith("[XPASS(strict)]"):
            return "xpassed"
        if p["outcome"] == "failed":
            return "failed"
        if p["xfail"] is not None:
            return "xfailed" if p["outcome"] == "skipped" else "xpassed"
        if p["outcome"] == "skipped":
            return "skipped"
    if [(p["phase"], p["outcome"]) for p in phases] != [
            ("setup","passed"), ("call","passed"), ("teardown","passed")]:
        return "errors"
    return "passed"


def evidence(inputs, env, report, cov, exit_code):
    cases = report["cases"]
    counts = dict.fromkeys(("passed", "failed", "errors", "skipped", "xfailed",
                            "xpassed", "reruns"), 0)
    for phases in cases.values():
        counts[outcome(phases)] += 1
    counts.update(collected=len(cases), deselected=len(report["deselected"]),
                  collection_errors=len(report["collection"]))
    require(exit_code == report["exit"] == 0 and counts["passed"] > 0
            and report["selected"] == len(cases)
            and not any(counts[k] for k in counts.keys() - {"collected","passed","skipped","xfailed"}),
            f"failed or incomplete suite: {counts}, exit {exit_code}")
    totals = cov["totals"]
    source = {"code/"+f: inputs["code/"+f] for f in cov["files"]}
    require(source and all(f.startswith("code/core/") for f in source), "wrong coverage scope")
    n = totals["num_statements"]
    require(n > 0 and totals["covered_lines"] == n and totals["missing_lines"] == 0
            and totals["percent_covered"] == 100, "active-core coverage failed")
    warnings = {"documented": [], "unexpected": []}
    for node, category, message in sorted(report["warnings"]):
        known = (node == "tests/test_integration.py::TestPhysicsWorkflow::test_cross_section_calculation"
                 and category == "IntegrationWarning" and "subdivisions (50)" in message)
        warnings["documented" if known else "unexpected"].append(
            {"node": node, "category": category, "message": message.splitlines()[0]})
    tests = {k:v for k,v in inputs.items() if k.startswith("code/tests/")}
    result = dict(schema_version=1, validation_scope="full_research_suite",
                  validation_input_digest=digest(validation_inputs(inputs)),
                  test_inventory_digest=sha(encoded([sorted(cases), digest(tests)])),
                  environment_digest=sha(encoded(env)), outcomes=counts, warnings=warnings,
                  coverage=dict(scope="core statement coverage under code/.coveragerc",
                                source_inventory_digest=digest(source), statements=n,
                                covered=totals["covered_lines"], missed=totals["missing_lines"],
                                percentage=totals["percent_covered"]),
                  gates=dict(test_exit_code=exit_code, coverage_passed=True, required_checks_passed=True))
    return dict(result, snapshot_id=sha(encoded(result)))


def run(stage, inputs, log):
    env = environment(stage)
    cmd = [sys.executable, "-m", "pytest", "-q", "--tb=short", "-p", "publication_report",
           "--cov-report=json:"+str(log/"coverage.json")]
    (log/"environment.json").write_bytes(encoded(dict(env, command=cmd, platform=platform.platform())))
    process_env = {k:v for k,v in os.environ.items()
                   if not k.startswith(("PYTEST_", "COV_CORE_", "COVERAGE_", "PYTHON"))}
    process_env.update(PYTHONPATH=str(stage/"tools"), PYTHONHASHSEED="0",
                       PUBLICATION_REPORT=str(log/"phases.json"), MPLCONFIGDIR=str(log/"mpl"))
    with (log/"pytest.log").open("wb") as output:
        proc = subprocess.run(cmd, cwd=stage/"code", env=process_env, stdout=output,
                              stderr=subprocess.STDOUT)
    if proc.returncode:
        print((log/"pytest.log").read_text()[-4500:])
        raise RuntimeError("pytest or coverage failed; inspect " + str(log))
    return evidence(inputs, env, json.loads((log/"phases.json").read_bytes()),
                    json.loads((log/"coverage.json").read_bytes()), proc.returncode)


def summary(record):
    o, c = record["outcomes"], record["coverage"]
    warnings = sum(map(len, record["warnings"].values()))
    return (f"Repository-wide validation: {o['passed']} passed, {o['skipped']} skipped, "
            f"{o['xfailed']} expected failures, {warnings} warning(s). "
            f"Active core: {c['statements']} statements, {c['missed']} missed, "
            f"{c['percentage']:.2f}% statement coverage. "
            "These are software checks, not empirical proof.")
