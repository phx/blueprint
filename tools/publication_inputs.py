"""Path/content fingerprints and non-executing committed-tree verification."""
import hashlib
import json
import os
import re
from urllib.parse import quote
from pathlib import Path
import subprocess

BUILD = "data/publication/build.json"
VALIDATION = "data/publication/validation.json"
FRAGMENTS = ("paper/generated/validation.md", "paper/generated/validation.tex")
BLOCKS = ("README.md", "paper/README.md")
START, END = b"<!-- validation:start -->", b"<!-- validation:end -->"
GENERATED = ("docs/papers/", "paper/generated/", "data/publication/")
# Reject obsolete compatibility copies even when checking another committed tree.
def public_pdf(name):
    return bool(re.fullmatch(r"(?:[0-9]{2,}\. [^/]+|TLDR-ELI5|THE_DIVINE_BLUEPRINT|"
                             r"RECURSIVE_[A-Z_]+|INVARIANT_PRESERVING_TRANSLATION)\.pdf", name))


def stem(paper):
    return f'{paper["ordinal"]:02}. {paper["title"]}'


TREES = ("code", "paper", "tools", "docs", "ELI5_grade_school", "artifacts",
         "experiments", "data", ".github", ".githooks")
FILES = ("README.md", "requirements.txt", "Pipfile", "Pipfile.lock",
         "pyproject.toml", "conftest.py", ".coveragerc", "pytest.ini", "setup.cfg",
         "tox.ini", "CITATION.cff", "LICENSE", "logo.png", ".gitignore")
SKIP = {"__pycache__", ".pytest_cache", ".hypothesis", ".benchmarks", "htmlcov",
        ".mypy_cache", ".venv", ".DS_Store", ".coverage", ".env"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def encoded(obj):
    return (json.dumps(obj, sort_keys=True, indent=2, allow_nan=False) + "\n").encode()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def inventory(files):
    return {name: sha(data) for name, data in files.items()}


def digest(files):
    return sha(encoded(inventory(files)))


def managed(data, block=b"", index=b""):
    if b"<!-- series:start -->" in data or b"<!-- series:end -->" in data:
        require(data.count(b"<!-- series:start -->") == data.count(b"<!-- series:end -->") == 1,
                "ambiguous series index")
        data, n = re.subn(rb"<!-- series:start -->.*?<!-- series:end -->",
                          lambda _: b"<!-- series:start -->\n"+index+b"<!-- series:end -->", data, flags=re.S)
        require(n == 1, "need one series index")
    left, sep, rest = data.partition(START)
    _, end, right = rest.partition(END)
    require(sep and end and data.count(START) == data.count(END) == 1,
            "need exactly one ordered validation block")
    return left + START + b"\n" + block + END + right


def included(name):
    p = Path(name)
    if name.startswith("code/tests/") and p.suffix == ".py":
        return "__pycache__" not in p.parts
    return ((public_pdf(name) or name in FILES or p.parts[0] in TREES)
            and not SKIP.intersection(p.parts)
            and not p.name.startswith(".coverage.") and p.suffix not in (".pyc", ".pyo"))


def working(root):
    result = {}
    for name in (*FILES, *(p.name for p in root.glob("*.pdf") if public_pdf(p.name))):
        path = root / name
        require(not path.is_symlink(), "symlink: " + name)
        if path.is_file():
            result[name] = path.read_bytes()
    for folder in TREES:
        require(not (root/folder).is_symlink(), "symlink: " + folder)
        for base, dirs, files in os.walk(root / folder):
            dirs[:] = sorted(set(dirs) - ({"__pycache__"} if root/"code/tests" in (Path(base),*Path(base).parents) else SKIP))
            for entry in dirs + files:
                path = Path(base) / entry
                name = path.relative_to(root).as_posix()
                if included(name):
                    require(not path.is_symlink(), "symlink: " + name)
                    if entry in files:
                        result[name] = path.read_bytes()
    return result


def committed(oid, root):
    def git(*args, payload=None):
        return subprocess.check_output(["git", *args], cwd=root, input=payload)

    commit = git("rev-parse", "--verify", "--end-of-options", oid+"^{commit}").strip()
    objects = {}
    for entry in git("ls-tree", "-rz", commit).split(b"\0")[:-1]:
        info, path = entry.split(b"\t", 1)
        name = path.decode()
        if included(name):
            mode, kind, key = info.split()
            require(kind == b"blob" and mode.startswith(b"100"), "non-file: " + name)
            objects[name] = key
    raw = git("cat-file", "--batch", payload=b"\n".join(objects.values()) + b"\n")
    result, pos = {}, 0
    for name, oid in objects.items():
        end = raw.index(b"\n", pos)
        key, kind, size = raw[pos:end].split()
        require(key == oid and kind == b"blob", "unexpected git blob")
        result[name] = raw[end+1:end+1+int(size)]
        pos = end + 2 + int(size)
    return result


def authored(files):
    return {k: managed(v) if k in BLOCKS else v for k, v in files.items()
            if not k.startswith(GENERATED) and not public_pdf(k)}


def validation_inputs(inputs):
    # Tests read the foundation, claim proofs, educational path and normalized README.
    return {k: v for k, v in inputs.items() if not k.startswith((
        "paper/shared/", "paper/recursive-generative-ontology/", "paper/tldr-eli5/", "paper/README.md",
        "paper/review.json", "paper/BUILD.md", "paper/papers.json", "CITATION.cff", "logo.png"))}


def current(series):
    """One identity per current draft, independent of its number of formats."""
    rows = sorted((p for p in series["papers"] if p["current"] and
                   p["status"] in {"research draft", "published"}),
                  key=lambda p: p["ordinal"])
    seen, ordinals = set(), set()
    for p in series["papers"]:
        if p["status"] in {"archived","private"}:
            continue
        n = p["ordinal"]
        require(type(n) is int and n > 0 and n not in ordinals and p["id"] not in seen,
                "duplicate or invalid research reservation")
        ordinals.add(n)
        seen.add(p["id"])
    seen.clear()
    for p in rows:
        require(p["kind"] == "research" and p["id"] not in seen
                and set(p["depends_on"]) <= seen, "series order or dependency: "+p["id"])
        seen.add(p["id"])
    guide = series.get("companion")
    if guide and guide["current"]:
        require(guide["kind"] == "explanatory_companion" and
                guide["depends_on"] == [p["id"] for p in rows], "update companion coverage")
    return {**series, "papers": rows}


def listing(series, path):
    prefix = "../" if path == "paper/README.md" else ""
    rows = series["papers"]
    guide = series.get("companion")
    companions = int(bool(guide and guide["current"]))
    drafts = sum(p["status"] == "research draft" for p in rows)
    summary = f'{drafts} research drafts'
    if drafts < len(rows):
        summary += f', {len(rows)-drafts} published papers'
    summary += " and one explanatory companion" if companions else " and no explanatory companion"
    lines = [f'**{summary}** ({len(rows)+companions} current documents).', ""]
    for p in rows:
        links = [f'[PDF]({prefix}{quote(p["compatibility"])})',
                 f'[source]({prefix}{p["source"]})']
        if "reader" in p:
            links.append(f'[reader]({prefix}{quote(p["reader"])})')
        links.append(f'[{p["claims"]}]({prefix}data/extension_claims.json)')
        lines.append(f'{p["ordinal"]}. **{p["title"]} v{p["version"]}**. '
                     + p["question"] + " " + " / ".join(links))
    if companions:
        lines.extend(["", f'[{guide["title"]} v{guide["version"]}]({prefix}{guide["compatibility"]})'
                      f' / [source package]({prefix}{guide["bundle"]})'
                      f' / [reference index]({prefix}{series["references"]})'])
    return ("\n".join(lines)+"\n").encode()


def targets(inputs):
    series = current(json.loads(inputs["paper/papers.json"]))
    require(series.get("companion", {}).get("current"), "current TLDR companion is required for publication")
    paths = [*BLOCKS, VALIDATION, *FRAGMENTS]
    for p in series["papers"]:
        require(p["source"] in inputs, "missing manuscript")
        root_pdf = stem(p)+".pdf"
        require(public_pdf(root_pdf), "unsafe paper title")
        require(p.get("compatibility") == root_pdf and p["pdf"] == "docs/papers/" + root_pdf,
                "bad PDF paths for paper " + p["id"])
        paths.extend([p["pdf"], root_pdf])
        if p["id"] != "I":
            require(p["reader"] == "docs/papers/"+stem(p)+".md", "bad reader path: "+p["id"])
            paths.append(p["reader"])
    guide = series["companion"]
    require(guide["source"] == "paper/tldr-eli5/guide.json" and guide["source"] in inputs,
            "missing companion manuscript")
    require(guide["compatibility"] == "TLDR-ELI5.pdf"
            and guide["pdf"] == "docs/papers/TLDR-ELI5.pdf"
            and guide["reader"] == "docs/papers/TLDR-ELI5.md"
            and guide["navigation"] == "docs/papers/TLDR-ELI5.build.json",
            "bad companion paths")
    require(guide["bundle"] == "docs/papers/TLDR-ELI5-source.zip" and
            series["references"] == "data/publication/references.json", "bad declared outputs")
    paths.extend([guide["bundle"], series["references"]])
    paths.extend(guide[k] for k in ("compatibility", "pdf", "reader", "navigation"))
    require(len(set(paths)) == len(paths) and all(".." not in Path(p).parts for p in paths),
            "duplicate or unsafe output")
    return set(paths)


def completion(inputs, outputs):
    require(set(outputs) == targets(inputs), "incomplete output set")
    evidence = json.loads(outputs[VALIDATION])
    key = evidence.pop("snapshot_id")
    require(key == sha(encoded(evidence)), "invalid snapshot ID")
    require(evidence["validation_input_digest"] == digest(validation_inputs(inputs)),
            "validation inputs changed")
    require(evidence["gates"] == dict(test_exit_code=0, coverage_passed=True,
                                      required_checks_passed=True), "failed gate")
    for name in filter(public_pdf, outputs):
        require(outputs[name] == outputs["docs/papers/" + name], "root PDF mismatch: " + name)
    for name in BLOCKS:
        require(outputs[name] == managed(inputs[name], outputs[FRAGMENTS[0]],
                                          listing(current(json.loads(inputs["paper/papers.json"])), name)),
                "edited validation block: " + name)
    return encoded({"schema_version": 1, "snapshot_id": key,
                    "publication_input_digest": digest({**inputs, VALIDATION: outputs[VALIDATION]}),
                    "outputs": inventory(outputs)})


def verify(files):
    inputs = authored(files)
    outputs = {k: v for k, v in files.items() if k in BLOCKS or public_pdf(k)
               or k.startswith(GENERATED) and k != BUILD}
    manifest = current(json.loads(inputs["paper/papers.json"]))
    if "review" in manifest:
        from series_references import reviewed
        reviewed(inputs, manifest)
    require(completion(inputs, outputs) == files.get(BUILD), "stale publication manifest")


def pre_push(lines, root):
    checked = set()
    for line in lines:
        _, oid, _, _ = line.split()
        if set(oid) == {"0"} or oid in checked:
            continue
        verify(committed(oid, root))
        checked.add(oid)
    return len(checked)
