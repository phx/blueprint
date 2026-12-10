"""Explicit pytest plugin for the full staged run. No writes from normal pytest."""
from collections import defaultdict
import json
import os
from pathlib import Path

cases = defaultdict(list)
deselected, collection, warnings = [], [], []


def pytest_collection_finish(session):
    for item in session.items:
        cases[item.nodeid] = []


def pytest_collectreport(report):
    if not report.passed:
        collection.append([report.nodeid, report.outcome, str(report.longrepr)])


def pytest_deselected(items):
    deselected.extend(item.nodeid for item in items)


def pytest_runtest_logreport(report):
    cases[report.nodeid].append({
        "phase": report.when, "outcome": report.outcome,
        "xfail": getattr(report, "wasxfail", None),
        "details": str(report.longrepr) if report.longrepr else "",
    })


def pytest_warning_recorded(warning_message, when, nodeid, location):
    warnings.append([nodeid, warning_message.category.__name__, str(warning_message.message)])


def pytest_sessionfinish(session, exitstatus):
    Path(os.environ["PUBLICATION_REPORT"]).write_text(json.dumps({
        "selected": session.testscollected, "cases": cases, "collection": collection,
        "deselected": deselected, "warnings": warnings, "exit": int(exitstatus)
    }, indent=2))
