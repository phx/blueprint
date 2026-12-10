"""Content, not just numbering, of the reconciled July paper."""
import csv
import hashlib
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs/extensions"


def _canonical(body):
    body = re.sub(r"\\(F|T|W|C|D|Lag)(?![a-zA-Z])",
                  lambda m: r"\mathcal{" + m[1][0] + "}", body)
    body = body.replace(r"\MGUT", r"M_{\mathrm{GUT}}").replace(
        r"\aGUT", r"\alpha_{\mathrm{GUT}}")
    body = body.replace(r"\dd", r"\mathrm{d}").replace(r"\Tr", r"\operatorname{Tr}")
    body = body.replace(r"\inner{\mathcal{F}}{\mathcal{F}'}",
                        r"\left\langle\mathcal{F},\mathcal{F}'\right\rangle")
    body = re.sub(r"\\norm\{((?:\\mathcal\{F\}|[^{}])+)\}",
                  r"\\left\\lVert \1 \\right\\rVert", body)
    return re.sub(r"\s+|&|\\label\{[^}]+\}", "", body)


def test_verified_source_and_transcription():
    record = (DOCS / "SOURCE_AUDIT.md").read_text()
    source = ROOT / "paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.tex"
    for path in (source, source.with_suffix(".pdf")):
        assert hashlib.sha256(path.read_bytes()).hexdigest() in record
    md = (DOCS / "THE_DIVINE_BLUEPRINT.corrected.md").read_text()
    bodies = []
    for kind, group in re.findall(r"\\begin\{(align|equation)\}(.*?)\\end\{\1\}",
                                  source.read_text(), re.S):
        lines = group.replace(r"\nonumber\\", "").split("\\\\")
        bodies.extend(lines)
    displays = re.findall(r"^\$\$\n(.*?)\n\$\$$", md, re.S | re.M)
    assert len(bodies) == 57 and len(displays) == 58
    triage = displays.pop(50)
    assert _canonical(triage) == _canonical(source.read_text().split(r"\[")[1].split(r"\]")[0])
    for i, (original, corrected) in enumerate(zip(bodies, displays), 1):
        tag = r"\tag{" + str(i) + "}"
        assert corrected.endswith(tag)
        assert _canonical(original) == _canonical(corrected[:-len(tag)]), i
    with (ROOT / "data/formula_registry.csv").open() as handle:
        ids = {r["formula_id"] for r in csv.DictReader(handle)}
    rows = re.findall(r"^\| (\d+) \| (\d+) \| `(\w+)` \|", record, re.M)
    assert [int(i) for i, _, _ in rows] == list(range(1, 58))
    assert all(formula in ids for _, _, formula in rows)


def test_current_numbered_relations_keep_historical_content_and_order():
    def numbered(path):
        return re.findall(r"\\begin\{(align|equation)\}(.*?)\\end\{\1\}",
                          path.read_text(), re.S)

    assert numbered(ROOT/"paper/THE_DIVINE_BLUEPRINT.tex") == numbered(
        ROOT/"paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.tex")
