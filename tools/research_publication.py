"""Build and verify the local series. No network or publication side effects."""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from publication_inputs import (BLOCKS, BUILD, FRAGMENTS, GENERATED, VALIDATION,
                                authored, completion, encoded, managed, pre_push,
                                require, sha, targets, verify, working)
from publication_validation import run, summary

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/"paper"))
from render_blueprint_pdf import render


def write(root, name, data):
    path = root/name
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as temp:
        temp.write(data)
    tmp = Path(temp.name)
    try:
        tmp.chmod(0o644)
        tmp.replace(path)
    finally:
        tmp.unlink(missing_ok=True)


def fragments(record):
    key = record["snapshot_id"]
    tex = (summary(record).replace("%",r"\%") +
           r"\par Snapshot: \texttt{" + r"}\hfil\break\texttt{".join([key[:32],key[32:]]) + "}\n")
    return (summary(record)+"\n\nSnapshot: "+key+"\n").encode(), tex.encode()


def check_links(root, name):
    text = (root/name).read_text()
    require(not re.search(r"\{\{(?:validation|ref:)|@@\w+@@|:contentReference", text), name)
    for link in re.findall(r"\]\(([^)\s]+)\)", text):
        if link.startswith(("https://","http://","#")):
            continue
        path = ((root/name).parent/link.split("#")[0]).resolve()
        require(root in path.parents and (path.is_file() or path == root/BUILD), f"{name}: broken link {link}")


def check_pdf(root, p, series, record, log):
    pdf = root/p["pdf"]
    info = subprocess.check_output(["pdfinfo",pdf], text=True)
    text = subprocess.check_output(["pdftotext",pdf,"-"], text=True)
    (log/(pdf.stem+".txt")).write_text(text)
    for label, expected in (("Title",p["title"]), ("Author",series["author"])):
        require(re.search("^"+label+r":\s+"+re.escape(expected)+r"\s*$",info,re.M), label)
    flat = re.sub(r"\s+", "", text)
    require("{{validation}}" not in flat and "??" not in flat and "\ufffd" not in flat,
            "unresolved PDF content: "+p["id"])
    for item in (summary(record), record["snapshot_id"]):
        require(flat.count(re.sub(r"\s+", "", item)) == 1, "missing PDF evidence: "+item)
    require("v"+p["version"] in flat and series["revision"] in flat, "wrong PDF edition")
    if p["id"] == "I":
        require(all(f"({i})" in flat for i in range(1,58)), "missing equation label")
    subprocess.run(["pdftoppm","-scale-to","800","-png",pdf,log/p["id"]], check=True)
    return int(re.search(r"^Pages:\s+(\d+)", info, re.M)[1])


def companion_chapters(content, series):
    editions = content["editions"]
    require(editions["revision"] == series["revision"] and
            editions["versions"] == {p["id"]: p["version"] for p in series["papers"]},
            "review companion references for the new source editions")
    parts = content["parts"]
    numbers = []
    for chapter in parts["I"]:
        labels = [int(m[1]) for item in chapter["items"]
                  if (m := re.match(r"Equation \((\d+)\)", item["label"]))]
        require(labels == chapter["formula_ids"], "formula index mismatch: "+chapter["id"])
        numbers.extend(labels)
    require(numbers == list(range(1,58)), "incomplete companion equation coverage")
    for section, expected in (("II", [f"C{i:02}" for i in range(1,22)]),
                              ("III", [f"IPT-{i:03}" for i in range(1,9)])):
        claims = [key for sc in parts[section] for key in sc["claim_ids"]]
        require(sorted(claims) == expected, "incorrect claim coverage in part "+section)
    chapters = [sc for group in parts.values() for sc in group] + content["editorial"]["ending"]
    require(len({sc["id"] for sc in chapters}) == len(chapters), "duplicate guide chapter")
    return chapters


def build_companion(stage, series, record, pages, log):
    guide = series["companion"]
    content = json.loads((stage/guide["source"]).read_bytes())
    chapters = companion_chapters(content, series)
    counts, coverage = record["outcomes"], record["coverage"]
    content["validation"] = dict(
        passed=counts["passed"], skipped=counts["skipped"], xfailed=counts["xfailed"],
        statements=coverage["statements"], missed=coverage["missed"],
        coverage_percent=coverage["percentage"], warnings=sum(map(len, record["warnings"].values())),
        snapshot=record["snapshot_id"], provenance="Shared series run: data/publication/validation.json")
    content["outputs"] = guide
    for part in content["editorial"]["parts"]:
        part["source"] = part["source"].rstrip(".")+f", {pages[part['id']]} pages."
    sources = content["sources"] = []
    for paper in series["papers"]:
        label = "Paper "+paper["id"]
        filename = paper["compatibility"]
        reference = (f"{series['author']}. {paper['title']}. {label} v{paper['version']}, "
                     f"{paper['status']}, {series['revision']}. {pages[paper['id']]} pages. {filename}.")
        sources.append(dict(label=label, filename=filename, reference=reference,
                            sha256=sha((stage/paper["pdf"]).read_bytes())))
    subprocess.run([sys.executable, "paper/tldr-eli5/build_guide.py"], cwd=stage,
                   input=encoded(content), check=True)
    pdf = stage/guide["pdf"]
    nav = json.loads((stage/guide["navigation"]).read_bytes())
    text = subprocess.check_output(["pdftotext",pdf,"-"], text=True)
    (log/"TLDR-ELI5.txt").write_text(text)
    require(nav["snapshot_id"] == record["snapshot_id"] and nav["sources"] == sources
            and text.count("\f") == nav["pages"] and len(chapters) == nav["chapters"]
            and nav["figures"] == 1 + sum(len(sc["figures"]) for sc in chapters)
            and all(1 <= nav["nav_pages"][sc["id"]] <= nav["pages"] for sc in chapters),
            "companion navigation mismatch")
    for edition in (text, (stage/guide["reader"]).read_text()):
        flat = re.sub(r"\s+", "", edition)
        require("{validation." not in flat and "\ufffd" not in flat and
                flat.count(record["snapshot_id"]) == 1 and
                all(src["sha256"] in flat for src in sources), "missing companion evidence")
    subprocess.run(["pdftoppm","-scale-to","800","-png",pdf,log/"guide"], check=True)
    write(stage, guide["compatibility"], pdf.read_bytes())


def build(stage, inputs, record, log):
    series = json.loads(inputs["paper/papers.json"])
    names = targets(inputs)
    for name in names:
        (stage/name).parent.mkdir(parents=True, exist_ok=True)
    write(stage, VALIDATION, encoded(record))
    md, tex = fragments(record)
    for name, data in zip(FRAGMENTS,(md,tex)):
        write(stage,name,data)
    for name in BLOCKS:
        write(stage,name,managed(inputs[name],md))
    pages = {}
    for p in series["papers"]:
        pdf = render(stage,p,series,log)
        write(stage,p["pdf"],pdf)
        write(stage,p["compatibility"],pdf)
        pages[p["id"]] = check_pdf(stage,p,series,record,log)
    build_companion(stage,series,record,pages,log)
    for name in names:
        if name.endswith(".md"):
            check_links(stage,name)
    for name in ("paper/BUILD.md","paper/tldr-eli5/README.md","ELI5_grade_school/README.md"):
        check_links(stage,name)
    require(authored(working(stage)) == inputs, "staged input mutated")
    outputs = {k:(stage/k).read_bytes() for k in names}
    outputs[BUILD] = completion(inputs, outputs)
    verify({**working(stage), BUILD:outputs[BUILD]})
    return outputs


def finish(root, before, result, mode):
    require(working(root) == before, "inputs or outputs changed during build")
    extra = [k for k in before if k.startswith(GENERATED) and k not in result]
    require(not extra, f"unexpected generated files: {extra}")
    changed = sorted(k for k in result if before.get(k) != result[k] and k != BUILD)
    if mode == "check":
        require(not changed and result[BUILD] == before.get(BUILD), f"stale: {changed or [BUILD]}")
        verify(before)
        return
    written = []
    try:
        for key in changed:
            require(((root/key).read_bytes() if (root/key).exists() else None) == before.get(key),
                    "concurrent edit: "+key)
            write(root,key,result[key])
            written.append(key)
        now = working(root)
        require(now == {**before,**{k:result[k] for k in changed}}, "concurrent input change")
        verify({**now, BUILD:result[BUILD]})
        write(root,BUILD,result[BUILD])
        written.append(BUILD)
        verify(working(root))
    except BaseException:
        for key in reversed(written):
            if key in before:
                write(root,key,before[key])
            else:
                (root/key).unlink(missing_ok=True)
        raise


def execute(mode):
    if mode == "pre-push":
        print("Verified pushed commits:",pre_push(sys.stdin,ROOT))
        return
    os.environ.update(TZ="UTC",SOURCE_DATE_EPOCH="1796774400",FORCE_SOURCE_DATE="1")
    tmp = ROOT/"tmp/publication"
    tmp.mkdir(parents=True, exist_ok=True)
    log = Path(tempfile.mkdtemp(dir=tmp))
    print("Diagnostics:",log,flush=True)
    before = working(ROOT)
    inputs = authored(before)
    stage = log/"stage"
    for name, data in inputs.items():
        write(stage,name,data)
    start = datetime.now(timezone.utc)
    tools = {}
    for name, expected in (("pdflatex","1.40.26 (TeX Live 2024)"),("pandoc","pandoc 2.19.2")):
        tools[name] = subprocess.check_output([name,"--version"],text=True).splitlines()[0]
        require(expected in tools[name], "unexpected renderer: "+tools[name])
    provenance = dict(start=start.isoformat(), mode=mode, tools=tools,
                      base=subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True).strip(),
                      status=subprocess.check_output(["git","status","--porcelain","-uall"],cwd=ROOT,text=True))
    write(log,"provenance.json",encoded(provenance))
    result = run(stage,inputs,log)
    print(summary(result),result["snapshot_id"],flush=True)
    subprocess.run([sys.executable,"experiments/translation_run.py","--check"],cwd=stage,check=True)
    require(authored(working(stage)) == inputs, "validation or experiment changed an input")
    outputs = build(stage,inputs,result,log)
    finish(ROOT,before,outputs,mode)
    provenance["elapsed_seconds"] = (datetime.now(timezone.utc)-start).total_seconds()
    write(log,"provenance.json",encoded(provenance))
    print(mode,"verified",sorted(outputs))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["sync","check","pre-push"])
    try:
        execute(parser.parse_args().mode)
    except (RuntimeError,ValueError,KeyError,OSError,subprocess.CalledProcessError) as error:
        sys.exit(f"Publication check failed: {error}. Fix and run tools/research_publication.py sync; "
                 "include the results in the intended commit.")
