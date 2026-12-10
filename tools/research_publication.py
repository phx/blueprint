"""Build and verify the local series. No network or publication side effects."""
import argparse
from io import BytesIO
from urllib.parse import unquote
from zipfile import ZipFile, ZipInfo
import series_references as refs
from datetime import datetime, timezone
import json
import math
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from publication_inputs import (BLOCKS, BUILD, FRAGMENTS, GENERATED, VALIDATION,
                                authored, current, listing, completion, encoded, managed, pre_push,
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
        file, _, fragment = unquote(link).partition("#")
        path = ((root/name).parent/file).resolve()
        require(root in path.parents and (path.is_file() or path == root/BUILD), f"{name}: broken link {link}")
        if fragment and path.suffix == ".md":
            body = path.read_text()
            anchors = set(re.findall(r'<a id="([^"]+)">', body))
            for title in re.findall(r"^#+ (.+)$", body, re.M):
                anchors.add(re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-"))
            require(fragment in anchors, f"{name}: missing destination {link}")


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


def companion_chapters(content, series, index):
    parts = content["parts"]
    order = [p["id"] for p in series["papers"]]
    require(list(parts) == order == [p["id"] for p in content["editorial"]["parts"]],
            "review companion parts and document order")
    numbers = []
    for chapter in parts["I"]:
        labels = [int(m[1]) for item in chapter["items"]
                  if (m := re.match(r"Equation \((\d+)\)", item["label"]))]
        require(labels == chapter["formula_ids"], "formula index mismatch: "+chapter["id"])
        numbers.extend(labels)
    require(numbers == list(range(1,58)), "incomplete companion equation coverage")
    for section in order[1:]:
        expected = sorted(key.split(":")[-1] for key in index if key.startswith(section+":claim:"))
        claims = [key for sc in parts[section] for key in sc["claim_ids"]]
        require(sorted(claims) == expected, "incorrect claim coverage in part "+section)
    chapters = [sc for group in parts.values() for sc in group] + content["editorial"]["ending"]
    require(len({sc["id"] for sc in chapters}) == len(chapters), "duplicate guide chapter")
    for owner, scenes in parts.items():
        for sc in scenes:
            for key in sc.get("claim_ids", []):
                require(owner+":claim:"+key in sc["targets"], "wrong claim target "+sc["id"])
            for n in sc.get("formula_ids", []):
                require(f"I:equation:original-{n}" in sc["targets"], "wrong equation target "+sc["id"])
    for sc in chapters:
        require(sc["targets"] and all(t in index and index[t]["edition"] == "current" for t in sc["targets"]),
                "review unresolved target in "+sc["id"])
    return chapters


def bundle(files):
    buffer = BytesIO()
    with ZipFile(buffer, "w") as archive:
        for name in sorted(files):
            entry = ZipInfo(name, date_time=(2000, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, files[name])
    return buffer.getvalue()


def build_companion(stage, series, record, pages, log, index):
    guide = series["companion"]
    content = json.loads((stage/guide["source"]).read_bytes())
    chapters = companion_chapters(content, series, index)
    papers = {p["id"]:p for p in series["papers"]}
    ed = content["editorial"]
    ed.update(version="Explanatory companion v"+guide["version"], date=series["revision"])
    ed["reading"][1]["text"] = " ".join(
        f'{p["id"]}: {p["title"]} v{p["version"]}.' for p in papers.values()
    )+" Each source line identifies the paper, result and first relevant PDF page. The original equation numbers belong to Paper I."
    ed["closing"] = str(len(papers)+1)
    for n, group in enumerate([*content["parts"].values(), ed["ending"]], 1):
        for j, sc in enumerate(group, 1):
            sc["display"] = f"{n}.{j:02d}"
    displays = {sc["id"]:sc["display"] for sc in chapters}
    for note in ed["reading"]:
        note["text"] = re.sub(r"\{scene:([\w-]+)\}", lambda m:displays[m[1]], note["text"])
    content["source_date_epoch"] = os.environ["SOURCE_DATE_EPOCH"]
    content["named"] = []
    evidence = json.loads((stage/"artifacts/participation-v1/data.json").read_bytes())
    half = next(h for h in evidence["history"] if h["alpha"] == .5)
    errors = {r["length"]:format(r["one_step_mse"], ".3g") for r in half["fixed_budget"]}

    def labels_in(value):
        if isinstance(value, str):
            value = value.replace("{single_error}", errors[1]).replace("{pair_error}", errors[2])
            return re.sub(r"\{number:([\w:-]+)\}", lambda m: index[m[1]]["number"], value)
        if isinstance(value, list):
            return [labels_in(x) for x in value]
        if isinstance(value, dict):
            return {k:labels_in(v) for k,v in value.items()}
        return value
    for sc in chapters:
        sc.update(labels_in(sc))
        labels = []
        for key in sc["targets"]:
            owner, kind, identity = key.split(":")
            target = index[key]
            number = target["number"]
            label = {"equation":"Eq.", "theorem":"Th.", "section":"Sec.", "claim":""}.get(kind,kind)
            labels.append(f'{owner} {label} {number} (p. {target["page"]})')
            if kind in ("theorem","corollary","definition") or (owner != "I" and kind == "equation"):
                content["named"].append(f'{owner} {kind} {number}: {sc["display"]}')
        sc["source"] = "; ".join(labels)
    pair = next(run for run in evidence["pairs"] if run["mode"] == "coupled"
                and run["initial"] == math.pi/8)
    content["examples"] = dict(history=half["z"][:5],
                               pair=[r["delta"] for r in pair["rows"][:6]])
    obs = json.loads((stage/"artifacts/observation-v1/data.json").read_bytes())
    bank = obs["B1"]
    content["examples"]["closure"] = dict(
        groups=obs["H1"]["groups"], marker=obs["F"]["marker"]["rounds"],
        carry=obs["F"]["carry"], ranks=obs["L1"]["ranks"], steering=obs["D1"],
        errors=[obs["H2"][k]["empirical"] for k in ("independent", "common")],
        precision=[(row["decoder"], row["bits"], row["max_rad"])
                   for row in obs["H2"]["precision"]],
        costs=bank["exact_costs"], layer=next(r for r in obs["T1"] if r["depth"] == 1),
        teams=[bank["designs"][i]["orders"] for i in bank["frontier"]])
    counts, coverage = record["outcomes"], record["coverage"]
    content["validation"] = dict(
        passed=counts["passed"], skipped=counts["skipped"], xfailed=counts["xfailed"],
        statements=coverage["statements"], missed=coverage["missed"],
        coverage_percent=coverage["percentage"], warnings=sum(map(len, record["warnings"].values())),
        snapshot=record["snapshot_id"], provenance="Shared series run: data/publication/validation.json")
    content["outputs"] = guide
    for part in content["editorial"]["parts"]:
        paper = papers[part["id"]]
        part["subtitle"] = paper["title"]
        part["source"] = f'Paper {paper["id"]} v{paper["version"]}, {pages[part["id"]]} pages.'
    sources = content["sources"] = []
    for paper in series["papers"]:
        label = "Paper "+paper["id"]
        filename = paper["compatibility"]
        reference = (f"{series['author']}. {paper['title']}. {label} v{paper['version']}, "
                     f"{paper['status']}, {series['revision']}. {pages[paper['id']]} pages. {filename}.")
        sources.append(dict(label=label, edition=label+" v"+paper["version"], filename=filename, reference=reference,
                            sha256=sha((stage/paper["pdf"]).read_bytes())))
    package = {k:v for k,v in authored(working(stage)).items() if k.startswith(guide["assets"])
               or k in ("paper/papers.json",series["review"],"tools/publication-requirements.txt")}
    package["resolved.json"] = encoded(content)
    write(stage, guide["bundle"], bundle(package))
    subprocess.run([sys.executable, guide["renderer"]], cwd=stage,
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
    rendered_pages = text.split("\f")
    figure = 0
    for sc in chapters:
        for kind in sc["figures"]:
            figure += 1
            key = f'guide:figure:{sc["id"]}-{kind}'
            require(key not in index, "duplicate figure "+key)
            matches = [i for i,page in enumerate(rendered_pages, 1) if f"Figure {figure}." in page]
            require(len(matches) == 1, "missing or ambiguous figure caption: "+key)
            index[key] = dict(source=guide["source"], edition="current", version=guide["version"],
                              page=matches[0],
                              number=str(figure), pdf=guide["pdf"], chapter=sc["id"],
                              chapter_page=nav["nav_pages"][sc["id"]], targets=sc["targets"])
    index["guide:figure:compass"] = dict(source=guide["source"], edition="current",
        version=guide["version"], pdf=guide["pdf"], page=nav["nav_pages"]["compass"],
        targets=["IV:table:scope"], number=None)
    for edition in (text, (stage/guide["reader"]).read_text()):
        flat = re.sub(r"\s+", "", edition)
        require("{validation." not in flat and "\ufffd" not in flat and
                '{number:' not in flat and flat.count(record["snapshot_id"]) == 1 and
                all(src["sha256"] in flat for src in sources), "missing companion evidence")
    subprocess.run(["pdftoppm","-scale-to","800","-png",pdf,log/"guide"], check=True)
    write(stage, guide["compatibility"], pdf.read_bytes())


def build(stage, inputs, record, log):
    series = current(json.loads(inputs["paper/papers.json"]))
    names = targets(inputs)
    for name in names:
        (stage/name).parent.mkdir(parents=True, exist_ok=True)
    write(stage, VALIDATION, encoded(record))
    md, tex = fragments(record)
    for name, data in zip(FRAGMENTS,(md,tex)):
        write(stage,name,data)
    for name in BLOCKS:
        write(stage,name,managed(inputs[name],md,listing(series,name)))
    require(all(b"<!-- series:start -->" in inputs[k] for k in BLOCKS), "missing series index")
    pages = {}
    index = refs.catalog(inputs, series)
    for p in series["papers"]:
        pdf = render(stage,p,series,log,index)
        write(stage,p["pdf"],pdf)
        write(stage,p["compatibility"],pdf)
        pages[p["id"]] = check_pdf(stage,p,series,record,log)
        refs.locate(stage/p["pdf"], p["id"], index)
    build_companion(stage,series,record,pages,log,index)
    write(stage, series["references"], encoded(index))
    for name in names:
        if name.endswith(".md"):
            check_links(stage,name)
            refs.check_prose((inputs[name] if name in BLOCKS else (stage/name).read_bytes()).decode(),name)
    for name in ("paper/BUILD.md","paper/tldr-eli5/README.md","ELI5_grade_school/README.md","code/docs/api.md"):
        check_links(stage,name)
    for name, data in inputs.items():
        if name.startswith(("ELI5_grade_school/", "code/docs/", "paper/tldr-eli5/")) and name.endswith(".md"):
            refs.check_prose(data.decode(),name)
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
    series = current(json.loads(inputs["paper/papers.json"]))
    refs.reviewed(inputs,series)
    subprocess.run([sys.executable,"experiments/observation_run.py","--check"],cwd=stage,check=True)
    subprocess.run([sys.executable,"experiments/participation_run.py","--check"],cwd=stage,check=True)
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
