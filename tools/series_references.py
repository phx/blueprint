"""Resolve stable, edition-qualified targets; review content independently of layout."""
import json
import re
import subprocess

from publication_inputs import digest, encoded, require


def markers(source, owner):
    """The source order owns numbers; a name survives reordering."""
    result = {}
    counts = {}

    def mark(m):
        kind, name = m.groups()
        key = f"{owner}:{kind}:{name}"
        require(key not in result, f"duplicate target {key}")
        n = counts[kind] = 1 + counts.get(kind, 0)
        result[key] = dict(number=str(n), destination=kind+"-"+name)
        return f'<a id="{kind}-{name}"></a>{n}' if kind == "section" else str(n)
    return re.sub(r"\{\{(section|equation|theorem|table):([\w-]+)\}\}", mark, source), result


def foundation(source):
    targets = {}
    section = count = number = 0
    appendix = False
    for m in re.finditer(r"\\appendix|\\section\{([^}]+)\}|\\begin\{(definition|theorem|corollary)\}\[([^]]+)\]", source):
        if m[0] == r"\appendix":
            appendix, section = True, 0
            continue
        if m[1]:
            section += 1
            count = 0
            number = chr(64+section) if appendix else str(section)
            kind, name = ("appendix" if appendix else "section"), m[1]
            display, dest = number, f"{kind}.{number}"
        else:
            count += 1
            kind, name = m[2], m[3]
            display = f"{number}.{count}"
            dest = "theorem."+display
        stable = re.sub("[^a-z0-9]+", "-", name.lower()).strip("-")
        key = f"I:{kind}:{stable}"
        require(key not in targets, "duplicate "+key)
        targets[key] = dict(number=display, destination=dest)
    # The exact order and bodies are locked to the July TeX by test_transcription.
    for n in range(1, 58):
        targets[f"I:equation:original-{n}"] = dict(number=str(n))
    return targets


def resolve(source, targets, papers, location):
    def ref(m):
        key = m[1]
        owner, kind, _ = key.split(":")
        require(key in targets, f"{location}: unresolved current target {key}")
        item = targets[key]
        require(item.get("edition","current") == "current" and
                item.get("version",papers[owner]["version"]) == papers[owner]["version"],
                f"{location}: wrong edition {key}")
        return f'Paper {owner} v{papers[owner]["version"]}, {kind.title()} {item["number"]}'
    return re.sub(r"\{\{target:([\w:-]+)\}\}", ref, source)


def catalog(inputs, series):
    papers = {p["id"]:p for p in series["papers"]}
    index = {}
    for owner, p in papers.items():
        source = inputs[p["source"]].decode()
        require(p["renderer"] == "paper/render_blueprint_pdf.py" and p["renderer"] in inputs,
                "unsupported research renderer: "+owner)
        artifact = "artifacts/"+p["experiment"]+"/manifest.json"
        require(artifact in inputs, "missing experiment: "+artifact)
        index[owner+":experiment:"+p["experiment"]] = dict(
            source=artifact, version=p["version"], edition="current", number=p["experiment"],
            pdf=p["pdf"], destination="section.12" if owner=="I" else "section-evidence")
        entries = foundation(source) if owner == "I" else markers(source, owner)[1]
        for key, item in entries.items():
            index[key] = dict(item, edition="current", version=p["version"], source=p["source"],
                              pdf=p["pdf"], reader=p.get("reader"))
    for row in json.loads(inputs[series["registry"]])["claims"]:
        if not row.get("test_ids"):
            continue
        key = row["owning_paper"]+":claim:"+row["claim_id"]
        parent = row["owning_paper"]+":section:"+row["section_id"]
        require(parent in index and key not in index, "missing or ambiguous "+key+" in "+parent)
        index[key] = dict(index[parent], section=parent, number=row["claim_id"],
                          status=row["mathematical_status"], proof=row["proof_artifact"],
                          evidence=row["evidence_revision"])
    for key,path in series["archive"].items():
        require(path in inputs and path.startswith("paper/archive/"), "missing historical edition: "+key)
        index[key+":edition:archive"] = dict(edition=key, pdf=path, source=path)
    return index


def check_heading_pages(owner, index, pages):
    for key, row in index.items():
        if key.startswith(owner+":section:"):
            pattern = r"(?m)^\s*" + re.escape(row["number"]) + r"\.\s+\S"
            require(re.search(pattern, pages[row["page"]-1]),
                    f"{key}: heading missing from destination page {row['page']}")


def locate(pdf, owner, index):
    listing = subprocess.check_output(["pdfinfo", "-dests", pdf], text=True)
    pages = {name:int(page) for page,name in re.findall(r'^\s*(\d+) .*?"([^"]+)"', listing, re.M)}
    for key, row in index.items():
        if not key.startswith(owner+":"):
            continue
        if "destination" not in row:
            found = [name for name in pages if name.startswith("equation.") and
                     name.endswith("."+row["number"])]
            require(len(found) == 1, "ambiguous original equation "+key)
            row["destination"] = found[0]
        dest = row["destination"]
        require(dest in pages, f"{pdf}: missing {key} destination {dest}")
        row["page"] = pages[dest]
    if owner != "I":
        text = subprocess.check_output(["pdftotext",pdf,"-"], text=True)
        check_heading_pages(owner, index, text.split("\f"))


def impact(inputs, series):
    """Conservative dependencies. Counts, output labels and review metadata are not evidence."""
    upstream = {k:v for k,v in inputs.items() if k.startswith((
        "code/core/", "experiments/", "artifacts/", "docs/extensions/", "data/"))
        and not k.endswith(("status.log", "ROADMAP.md"))}
    for p in series["papers"]:
        upstream[p["source"]] = inputs[p["source"]]
    upstream["editions"] = encoded([(p["id"],p["title"],p["version"],p["experiment"],
                                     p["claims"],p["question"]) for p in series["papers"]])
    guide = series["companion"]
    content = json.loads(inputs[guide["source"]])
    dependencies = {}
    for part in [*content["parts"].values(), content["editorial"]["ending"]]:
        for scene in part:
            dependencies[scene["id"]] = scene["targets"]
    return dict(science=digest(upstream), explanations=digest({
        k:v for k,v in inputs.items() if (k.startswith(guide["assets"]) and k.endswith((".py",".json")))
        or k in ("README.md","paper/README.md","paper/shared/references.json")}),
        targets=dependencies)


def reviewed(inputs, series):
    record = json.loads(inputs[series["review"]])
    expected = impact(inputs, series)
    for name, value in expected.items():
        require(record.get(name) == value,
                f'{series["review"]}: stale {name}; review papers and TLDR scenes '
                + ", ".join(expected["targets"]) + f"; expected {name}={value}")
    require(record.get("outcome") == "reviewed" and all(
        record.get("reasons", {}).get(p["id"]) for p in series["papers"]),
        "record a reason for each reviewed part")
    return record


def check_prose(text, location):
    require(not re.search(r"\{\{(?:target|section|theorem|equation|table|ref|validation)\b", text),
            "unresolved token in "+location)
    for line in text.splitlines():
        if not line.startswith("Historical:"):
            require(not re.search(r"\b(?:three|four|five|3|4|5)[ -](?:(?:current|connected|research|source) )*(?:papers?|drafts?)\b", line, re.I),
                    "unmanaged paper count: "+location+": "+line[:80])
