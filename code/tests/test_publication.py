"""Fixture-only publication gates. No read or write of live validation totals."""
import copy
import json
from pathlib import Path
import subprocess
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2]/"tools"))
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


def sample(root):
    series = {"papers":[], "companion": dict(
        source="paper/tldr-eli5/guide.json", compatibility="TLDR-ELI5.pdf",
        pdf="docs/papers/TLDR-ELI5.pdf", reader="docs/papers/TLDR-ELI5.md",
        navigation="docs/papers/TLDR-ELI5.build.json")}
    files = {TEST:b"one",CORE:b"unit",CONFIG:b"gate",PROOF:b"x",HIST:b"old",TEMPLATE:b"template"}
    for roman, name in inputs.ROOT_PDFS.items():
        p = dict(id=roman, source=f"paper/{roman}.md", pdf=f"docs/papers/{name}",
                 compatibility=name)
        files[p["source"]] = b"authored"
        if roman != "I":
            p["reader"] = p["pdf"][:-4]+".md"
        series["papers"].append(p)
    files[series["companion"]["source"]] = b"guide"
    files["paper/papers.json"] = inputs.encoded(series)
    for name in inputs.BLOCKS:
        files[name] = b"authored\n"+inputs.START+b"\n"+inputs.END+b"\n"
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
        outputs[k] = inputs.managed(files[k],md)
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
    for name in [*inputs.BLOCKS, *inputs.PUBLIC_PDFS]:
        assert b"2 passed" in fresh[name] and b"1 passed" in original[name]
    for name in inputs.PUBLIC_PDFS:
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
    series = dict(revision="date", papers=[dict(id="I", version="2")])
    chapter = dict(id="I01", formula_ids=list(range(1,58)),
                   items=[dict(label=f"Equation ({n})") for n in range(1,58)])
    part2 = dict(id="II01", claim_ids=[f"C{i:02}" for i in range(1,22)])
    part3 = dict(id="III01", claim_ids=[f"IPT-{i:03}" for i in range(1,9)])
    guide = dict(editions=dict(revision="date", versions={"I":"2"}),
                 parts={"I":[chapter], "II":[part2], "III":[part3]}, editorial=dict(ending=[]))
    assert len(pub.companion_chapters(guide, series)) == 3
    for part in (part2, part3):
        part["claim_ids"].append(part["claim_ids"][0])
        with pytest.raises(ValueError, match="claim coverage"):
            pub.companion_chapters(guide, series)
        part["claim_ids"].pop()
    chapter["items"].pop()
    with pytest.raises(ValueError, match="formula index"):
        pub.companion_chapters(guide, series)
    series["revision"] = "new"
    with pytest.raises(ValueError, match="review companion"):
        pub.companion_chapters(guide, series)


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
    for path in [inputs.BUILD, inputs.VALIDATION, *inputs.PUBLIC_PDFS,
                 "docs/papers/TLDR-ELI5.md", "docs/papers/TLDR-ELI5.build.json",
                 "docs/papers/RECURSIVE_GENERATIVE_ONTOLOGY.md"]:
        bad = files.copy()
        del bad[path]
        with pytest.raises(ValueError):
            inputs.verify(bad)
    for path in inputs.PUBLIC_PDFS:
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
        if name == "docs/papers/" + inputs.ROOT_PDFS["II"]:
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
    pub.write(tmp_path,inputs.ROOT_PDFS["III"],b"old edition")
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
