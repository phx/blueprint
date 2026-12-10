"""Fixture-only publication gates. No read or write of live validation totals."""
import copy
import json
from pathlib import Path
import subprocess
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]/"tools"))
import series_references as refs
import publication_inputs as inputs
import publication_validation as validation
import research_publication as pub
import render_blueprint_pdf as renderer

TEST = "code/tests/test_t.py"
CORE = "code/core/unit.py"
CONFIG = "code/pytest.ini"
PROOF = "data/a.csv"
HIST = "paper/archive/original.pdf"
TEMPLATE = "paper/shared/article.tex"


ROOT_PDFS = {"I": "01. First.pdf", "II": "02. Second.pdf", "III": "03. Third.pdf"}
PUBLIC_PDFS = (*ROOT_PDFS.values(), "TLDR-ELI5.pdf")


def sample(root):
    series = {"papers":[], "references":"data/publication/references.json", "companion": dict(
        kind="explanatory_companion", current=True, depends_on=list(ROOT_PDFS),
        title="TLDR-ELI5", version="1", bundle="docs/papers/TLDR-ELI5-source.zip",
        source="paper/tldr-eli5/guide.json", compatibility="TLDR-ELI5.pdf",
        pdf="docs/papers/TLDR-ELI5.pdf", reader="docs/papers/TLDR-ELI5.md",
        navigation="docs/papers/TLDR-ELI5.build.json")}
    files = {TEST:b"one",CORE:b"unit",CONFIG:b"gate",PROOF:b"x",HIST:b"old",TEMPLATE:b"template"}
    for roman, name in ROOT_PDFS.items():
        p = dict(id=roman, ordinal=int(name[:2]), title=name[4:-4], kind="research",
                 status="research draft", version="1", question="Why?", claims="claim",
                 current=True, depends_on=[], source=f"paper/{roman}.md", pdf=f"docs/papers/{name}",
                 compatibility=name)
        files[p["source"]] = b"authored"
        if roman != "I":
            p["reader"] = "docs/papers/"+inputs.stem(p)+".md"
        series["papers"].append(p)
    files[series["companion"]["source"]] = b"guide"
    files["paper/papers.json"] = inputs.encoded(series)
    for name in inputs.BLOCKS:
        files[name] = b"authored\n<!-- series:start -->\n<!-- series:end -->\n"+inputs.START+b"\n"+inputs.END+b"\n"
    for path, data in files.items():
        pub.write(root,path,data)
    return files


def reports(n=1):
    phases = [dict(phase=p,outcome="passed",xfail=None,details="") for p in ("setup","call","teardown")]
    report = dict(selected=n,cases={f"t[{i}]":copy.deepcopy(phases) for i in range(n)},
                  warnings=[],exit=0,collection=[],deselected=[])
    cov = dict(files={"core/unit.py":{}},totals=dict(num_statements=2,covered_lines=2,
                                                      missing_lines=0,percent_covered=100.))
    return report,cov


def fixture_outputs(files):
    authored = inputs.authored(files)
    record = validation.evidence(authored,{},*reports(sum(k.startswith("code/tests/") for k in files)),0)
    md, tex = pub.fragments(record)
    outputs = dict.fromkeys(inputs.targets(authored),md)
    outputs[inputs.VALIDATION] = inputs.encoded(record)
    outputs[inputs.FRAGMENTS[1]] = tex
    for k in inputs.BLOCKS:
        outputs[k] = inputs.managed(files[k],md,inputs.listing(inputs.current(json.loads(files['paper/papers.json'])),k))
    outputs[inputs.BUILD] = inputs.completion(authored,outputs)
    return outputs


def publish(root):
    before = inputs.working(root)
    pub.finish(root,before,fixture_outputs(before),"sync")
    return inputs.working(root)


def test_change_removal_same_count_and_nonmutating_check(tmp_path):
    sample(tmp_path)
    original = publish(tmp_path)
    pub.finish(tmp_path,original,fixture_outputs(original),"check")
    assert original == inputs.working(tmp_path)
    for key in [TEST,CORE,CONFIG,PROOF,TEMPLATE,"README.md","paper/III.md"]:
        changed = {**original,key:original[key]+b"!"}
        with pytest.raises(ValueError):
            inputs.verify(changed)
        refreshed = fixture_outputs(changed)
        assert refreshed[inputs.BUILD] != original[inputs.BUILD]
        assert (refreshed[inputs.VALIDATION] == original[inputs.VALIDATION]) == (key==TEMPLATE)
    for change in [{}, {"code/tests/test_other.py":original[TEST]}]:
        files = {**original,**change}
        del files[TEST]
        with pytest.raises(ValueError):
            inputs.verify(files)
    pub.write(tmp_path,"code/tests/test_added.py",b"two")
    fresh = publish(tmp_path)
    assert fresh[HIST] == original[HIST]
    for name in [*inputs.BLOCKS, *PUBLIC_PDFS]:
        assert b"2 passed" in fresh[name] and b"1 passed" in original[name]
    for name in PUBLIC_PDFS:
        assert fresh[name] == fresh["docs/papers/" + name]


def test_companion_inputs_and_navigation_affect_publication_only(tmp_path):
    sample(tmp_path)
    original = publish(tmp_path)
    for path in ("guide.json", "build_guide.py", "figures.py", "fonts/NotoSans-Regular.ttf"):
        changed = {**original, "paper/tldr-eli5/"+path: b"edited"}
        with pytest.raises(ValueError, match="stale publication"):
            inputs.verify(changed)
        assert fixture_outputs(changed)[inputs.VALIDATION] == original[inputs.VALIDATION]
    with pytest.raises(ValueError, match="stale publication"):
        inputs.verify({**original, "docs/papers/TLDR-ELI5.build.json": b"stale"})


def test_companion_index_requires_each_relation_and_claim():
    series = dict(papers=[dict(id=k) for k in ("I","II","III")])
    chapter = dict(id="I01", formula_ids=list(range(1,58)),
                   targets=[f"I:equation:original-{n}" for n in range(1,58)],
                   items=[dict(label=f"Equation ({n})") for n in range(1,58)])
    parts = {"I":[chapter]}
    for owner, claim in (("II","C01"),("III","IPT-001")):
        parts[owner] = [dict(id=owner+"01",claim_ids=[claim],targets=[owner+":claim:"+claim])]
    guide = dict(parts=parts, editorial=dict(ending=[],parts=series["papers"]))
    index = {t:dict(edition="current") for group in parts.values() for sc in group for t in sc["targets"]}
    assert len(pub.companion_chapters(guide,series,index)) == 3
    parts["II"][0]["claim_ids"].append("C01")
    with pytest.raises(ValueError,match="claim coverage"):
        pub.companion_chapters(guide,series,index)
    parts["II"][0]["claim_ids"].pop()
    index["II:claim:C01"]["edition"]="historical"
    with pytest.raises(ValueError,match="unresolved"):
        pub.companion_chapters(guide,series,index)
    chapter["items"].pop()
    with pytest.raises(ValueError,match="formula index"):
        pub.companion_chapters(guide,series,index)


def test_series_policy_and_reference_ownership(tmp_path):
    files = sample(tmp_path)
    d = json.loads(files["paper/papers.json"])
    no_guide = dict(d)
    del no_guide["companion"]
    before = inputs.listing(inputs.current(no_guide), "README.md")
    after = inputs.listing(inputs.current(d), "README.md")
    assert b"3 research drafts" in before and b"3 research drafts" in after
    assert b"3 current documents" in before and b"4 current documents" in after
    with pytest.raises(ValueError,match="current TLDR"):
        inputs.targets({**files,"paper/papers.json":inputs.encoded(no_guide)})
    for status in ("archived","private"):
        d["papers"].append(dict(current=False,status=status))
    assert len(inputs.current(d)["papers"]) == 3
    d["papers"].append(dict(d["papers"][0], id="IV",title="Fourth",ordinal=4))
    with pytest.raises(ValueError, match="coverage"):
        inputs.current(d)
    d["companion"]["depends_on"].append("IV")
    listing = inputs.listing(inputs.current(d), "README.md")
    assert b"4 research drafts" in listing and b"5 current documents" in listing
    assert listing.index(b"Third") < listing.index(b"Fourth")
    # Only current research identities have ordinals; formats do not.
    assert len(inputs.current(d)["papers"]) == 4
    refs.check_prose("three observers\nHistorical: three papers / 328 tests","history")
    for text in ("all three papers","four research drafts","{{ref:unknown}}"):
        with pytest.raises(ValueError):
            refs.check_prose(text,"bad")
    papers = {"IV":dict(version="1")}
    for prefix, label in (("",1), ("{{theorem:early}}",2)):
        _, index = refs.markers(prefix+"{{theorem:move}}{{equation:new}}","IV")
        assert refs.resolve("{{target:IV:theorem:move}}", index,papers,"test").endswith(str(label))
        assert refs.foundation("")["I:equation:original-18"]["number"] == "18"
        with pytest.raises(ValueError,match="test"):
            refs.resolve("{{target:IV:theorem:gone}}",index,papers,"test")
    index["IV:theorem:move"]["version"]="obsolete"
    with pytest.raises(ValueError,match="wrong edition"):
        refs.resolve("{{target:IV:theorem:move}}",index,papers,"test")
    with pytest.raises(ValueError,match="duplicate"):
        refs.markers("{{section:a}}{{section:a}}","IV")


def test_reserved_ordinals_and_numbered_readers(tmp_path):
    files = sample(tmp_path)
    d = json.loads(files["paper/papers.json"])
    for n, k in [(4,"IV"), (5,"V"), (9,"IX"), (10,"X")]:
        p = dict(d["papers"][1], id=k, ordinal=n, title="New, "+k, source=f"paper/{k}.md")
        name = f"{n:02}. New, {k}"
        files[p["source"]] = b"source"
        p.update(compatibility=name+".pdf", pdf="docs/papers/"+name+".pdf",
                 reader="docs/papers/"+name+".md")
        d["papers"].append(p)
        d["companion"]["depends_on"].append(k)
    def outputs():
        return inputs.targets({**files,"paper/papers.json":inputs.encoded(d)})
    assert len([k for k in outputs() if k.endswith(".pdf") and "/" not in k]) == 8
    assert "01. First.pdf" in outputs() and "10. New, X.pdf" in outputs()
    d["papers"][3].update(current=False,status="reserved")
    d["companion"]["depends_on"].remove("IV")
    assert "04. New, IV.pdf" not in outputs() and "05. New, V.pdf" in outputs()
    assert b"05.%20New%2C%20V.md" in inputs.listing(inputs.current(d),"README.md")
    d["papers"][4]["title"] = "Renamed"
    with pytest.raises(ValueError,match="PDF paths"):
        outputs()
    d["papers"][4].update(pdf="docs/papers/05. Renamed.pdf", compatibility="05. Renamed.pdf")
    with pytest.raises(ValueError,match="reader path"):
        outputs()
    d["papers"][4]["reader"] = "docs/papers/05. Renamed.md"
    assert "docs/papers/05. Renamed.md" in outputs()


def test_destination_stays_with_heading_after_page_break():
    body = "\\hypertarget{section-bits}{%\n\\subsection{11. Finite pages}\\label{section-bits}}"
    fixed = renderer.anchored_headings(body)
    assert r"\subsection[11. Finite pages]{\hypertarget{section-bits}{}11. Finite pages}" in fixed
    row = dict(number="11",page=1)
    pages = ["10. Forecast\n", "11. Finite pages\n"]
    with pytest.raises(ValueError,match="IV:section:bits"):
        refs.check_heading_pages("IV", {"IV:section:bits":row}, pages)
    row["page"] = 2
    refs.check_heading_pages("IV", {"IV:section:bits":row}, pages)


def test_review_impact_and_deterministic_bundle(tmp_path):
    files = inputs.authored(sample(tmp_path))
    d = inputs.current(json.loads(files["paper/papers.json"]))
    d["review"] = "paper/review.json"
    for p in d["papers"]:
        p["experiment"] = "v1"
    guide = d["companion"]
    guide["assets"] = "paper/tldr-eli5/"
    sc = dict(id="scene", targets=["I:claim:A01"], story="two ideal records")
    content = dict(parts={"I":[sc]}, editorial=dict(ending=[]))
    files[guide["source"]] = inputs.encoded(content)
    files["artifacts/run.json"] = b"data"
    record = dict(refs.impact(files,d),outcome="reviewed",reasons=dict.fromkeys(ROOT_PDFS,"ideal only"))
    files[d["review"]] = inputs.encoded(record)
    assert refs.reviewed(files,d) == record
    assert pub.bundle(files) == pub.bundle(dict(reversed(list(files.items()))))
    for name in ("paper/I.md",PROOF,"artifacts/run.json",CORE,guide["source"]):
        changed = dict(files)
        changed[name] = files[name]+b"scope" if name != guide["source"] else files[name].replace(b"ideal",b"sampled")
        with pytest.raises(ValueError,match="stale"):
            refs.reviewed(changed,d)
    files[d["review"]] = inputs.encoded({"reviewed":True})
    with pytest.raises(ValueError):
        refs.reviewed(files,d)


def test_failed_gate_and_case_classification(tmp_path):
    files = sample(tmp_path)
    for kind in ("setup","call","teardown","collection","deselected","coverage","xpass",
                 "strict","rerun","exit","duplicate"):
        report,cov = reports(2)
        phases = report["cases"]["t[1]"]
        if kind in ("setup","call","teardown"):
            next(p for p in phases if p["phase"] == kind)["outcome"] = "failed"
        elif kind in ("collection","deselected"):
            report[kind].append("error")
        elif kind == "coverage":
            cov["totals"]["missing_lines"] = 1
        elif kind == "xpass":
            phases[1]["xfail"] = "reason"
        elif kind == "strict":
            phases[1].update(details="[XPASS(strict)] reason",outcome="failed")
        elif kind == "rerun":
            phases[1]["outcome"] = "rerun"
        elif kind == "duplicate":
            phases.extend(phases)
        with pytest.raises(ValueError):
            validation.evidence(files,{},report,cov,int(kind=="exit"))
    report,cov = reports(3)
    report["cases"]["t[1]"][1].update(outcome="skipped",xfail="reason")
    report["cases"]["t[2]"][0].update(outcome="skipped")
    counts = validation.evidence(files,{},report,cov,0)["outcomes"]
    assert counts["passed"] == counts["skipped"] == counts["xfailed"] == 1
    assert not (tmp_path/inputs.VALIDATION).exists()


def test_postbuild_inventory_and_links(tmp_path):
    sample(tmp_path)
    files = publish(tmp_path)
    for path in [inputs.BUILD, inputs.VALIDATION, *PUBLIC_PDFS,
                 "docs/papers/TLDR-ELI5.md", "docs/papers/TLDR-ELI5.build.json",
                 "docs/papers/02. Second.md","docs/papers/TLDR-ELI5-source.zip","data/publication/references.json"]:
        bad = files.copy()
        del bad[path]
        with pytest.raises(ValueError):
            inputs.verify(bad)
    for path in PUBLIC_PDFS:
        with pytest.raises(ValueError, match="root PDF mismatch"):
            inputs.verify({**files, path: b"stale edition"})
    for path in ["docs/papers/extra.pdf","README.md"]:
        bad = files.copy()
        bad[path] = bad.get(path,b"").replace(b"1 passed",b"9 passed")+b"!"
        with pytest.raises(ValueError):
            inputs.verify(bad)
    pub.write(tmp_path,"docs/papers/extra.md",b"[broken](missing.md)")
    with pytest.raises(ValueError,match="broken link"):
        pub.check_links(tmp_path,"docs/papers/extra.md")
    with pytest.raises(ValueError,match="unexpected"):
        pub.finish(tmp_path,inputs.working(tmp_path),fixture_outputs(files),"check")


def test_citations_and_portable_evidence_links(tmp_path):
    paper = dict(title="Draft", id="II", version="1", source="paper/draft.md", status="draft")
    series = dict(author="Author", revision="date")
    refs = {"key": ["Author (2026)", "Author (2026). Title.", "https://example.org/book"]}
    pub.write(tmp_path, "paper/shared/references.json", inputs.encoded(refs))
    pub.write(tmp_path, paper["source"], b"# Draft\n{{ref:key}} twice {{ref:key}}\n"
              b"[Proof](../../docs/proof.md#lemma)\n{{validation}}\n")
    md = renderer.reader(tmp_path, paper, series, "report")
    assert md.count("[Author (2026)]") == 2 and md.count("[Author (2026). Title.]") == 1
    assert "[key]" not in md and "(../../docs/proof.md#lemma)" in md
    linked = renderer.pdf_links(md, "docs/papers/draft.md")
    assert "[Proof](https://github.com/phx/blueprint/blob/master/docs/proof.md#lemma)" in linked
    assert linked.count("(https://example.org/book)") == 3


def test_no_partial_promotion(tmp_path,monkeypatch):
    sample(tmp_path)
    old = publish(tmp_path)
    pub.write(tmp_path,TEST,b"new")
    changed = inputs.working(tmp_path)
    with pytest.raises(ValueError,match="changed during"):
        pub.finish(tmp_path,old,fixture_outputs(old),"sync")
    actual = pub.write

    def fail(root,name,data):
        if name == "docs/papers/" + ROOT_PDFS["II"]:
            raise OSError("interrupted")
        actual(root,name,data)

    monkeypatch.setattr(pub,"write",fail)
    with pytest.raises(OSError):
        pub.finish(tmp_path,changed,fixture_outputs(changed),"sync")
    assert inputs.working(tmp_path) == changed
    monkeypatch.setattr(pub,"write",actual)
    stage = tmp_path/"tmp/stage"
    sample(stage)

    def broken(*args):
        raise RuntimeError("renderer failed")

    monkeypatch.setattr(pub.refs,"catalog",lambda *_:{})
    monkeypatch.setattr(pub,"render",broken)
    with pytest.raises(RuntimeError):
        pub.build(stage,inputs.authored(changed),json.loads(old[inputs.VALIDATION]),tmp_path)
    assert inputs.working(tmp_path) == changed


@pytest.mark.parametrize("setting", ["", None, "custom-hooks"])
def test_install_preserves_hook_activation(tmp_path, monkeypatch, setting):
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY",
                "GIT_COMMON_DIR", "GIT_CONFIG_COUNT", "GIT_CONFIG_PARAMETERS"):
        monkeypatch.delenv(key, raising=False)
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(tmp_path/"global.cfg"))
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")

    def git(*args):
        return subprocess.check_output(["git", *args], cwd=tmp_path, text=True).strip()

    git("init", "-q", "--template=")
    if setting is not None:
        git("config", "--global", "core.hooksPath", setting)
    legacy = ".git/hooks/pre-commit"
    pub.write(tmp_path, legacy, b"#!/bin/sh\nexit 1\n")
    (tmp_path/legacy).chmod(0o755)
    script = "tools/install_publication_hook.py"
    pub.write(tmp_path, script, (pub.ROOT/script).read_bytes())
    pub.write(tmp_path, ".githooks/pre-push", b"#!/bin/sh\nexit 0\n")
    (tmp_path/".githooks/pre-push").chmod(0o755)
    for _ in range(2):
        run = subprocess.run([sys.executable, script], cwd=tmp_path, capture_output=True)
        if setting == "custom-hooks":
            assert run.returncode != 0 and b"chain" in run.stderr
            assert git("config", "--get", "core.hooksPath") == setting
            assert not (tmp_path/".git/hooks/pre-push").exists()
            continue
        assert run.returncode == 0, run.stderr
        push = tmp_path/git("rev-parse", "--git-path", "hooks/pre-push")
        assert push.resolve() == tmp_path/".githooks/pre-push"
        commit = tmp_path/git("rev-parse", "--git-path", "hooks/pre-commit")
        assert commit.exists() == (setting is None)
    assert (tmp_path/legacy).read_bytes() == b"#!/bin/sh\nexit 1\n"
    assert (tmp_path/legacy).stat().st_mode & 0o111


def test_push_reads_objects_not_working_files(tmp_path,monkeypatch):
    # An isolated object database; no commits, tags or refs in the real project.
    for key in ("GIT_DIR","GIT_WORK_TREE","GIT_INDEX_FILE","GIT_OBJECT_DIRECTORY"):
        monkeypatch.delenv(key,raising=False)
    monkeypatch.setenv("GIT_CONFIG_GLOBAL","/dev/null")

    def git(*args):
        return subprocess.check_output(["git","-c","user.name=Fixture","-c","user.email=test@example.org",
                                        *args],cwd=tmp_path,text=True).strip()

    def snapshot():
        git("add",".")
        return git("commit-tree",git("write-tree"),"-m","fixture")

    git("init","-q","--template=")
    sample(tmp_path)
    publish(tmp_path)
    first = snapshot()
    pub.write(tmp_path,TEST,b"changed")
    stale = snapshot()
    publish(tmp_path)
    second = snapshot()
    pub.write(tmp_path,ROOT_PDFS["III"],b"old edition")
    stale_root = snapshot()
    publish(tmp_path)
    git("tag","-a","-m","annotation","release",second)
    tag = git("rev-parse","release")
    zero = "0"*40

    def rows(*oids):
        return [f"ref {oid} remote {zero}" for oid in oids]

    assert inputs.pre_push(rows(first,tag,zero,first),tmp_path) == 2
    with pytest.raises(ValueError,match="inputs changed"):
        inputs.pre_push(rows(second,stale),tmp_path)
    with pytest.raises(ValueError,match="root PDF mismatch"):
        inputs.pre_push(rows(stale_root),tmp_path)
