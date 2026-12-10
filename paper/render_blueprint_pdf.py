"""Series renderer. Direct invocation uses the publication gate."""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parents[1]
PREFIX = r"\pdfinfoomitdate=1\pdftrailerid{}\pdfsuppressptexinfo=15" + "\n"
REPO = "https://github.com/phx/blueprint"


def reader(root, paper, series, validation, index=None):
    source = (root/paper["source"]).read_text()
    if index is not None:
        from series_references import markers, resolve
        papers = {p["id"]: p for p in series["papers"]}
        source = resolve(source, index, papers, paper["source"])
        # Stable explicit anchors in Markdown, including labels inside display math.
        source = re.sub(r"(?m)^(.*?\{\{(theorem|table):([\w-]+)\}\}.*)$",
                        r'<a id="\2-\3"></a>'+"\n\n"+r'\1', source)
        source = re.sub(r"(?ms)^(\$\$\n(?:(?!\$\$).)*?\{\{equation:([\w-]+)\}\})",
                        r'<a id="equation-\2"></a>'+"\n\n"+r'\1', source)
        source, _ = markers(source, paper["id"])
    title = "# " + paper["title"]
    if not source.startswith(title+"\n") or source.count("{{validation}}") != 1:
        raise ValueError("missing title or validation token in " + paper["source"])
    refs = json.loads((root/"paper/shared/references.json").read_text())
    keys = set(re.findall(r"\{\{ref:(\w+)\}\}", source))
    if not keys:
        raise ValueError("missing citations")
    source += "\n## References\n\n"
    for key in sorted(keys, key=lambda k: refs[k][1]):
        citation, entry, url = refs[key]
        source = source.replace("{{ref:"+key+"}}", f"[{citation}]({url})")
        source += f"- [{entry}]({url})\n"
    byline = (f"{series['author']}\n\nPaper {paper['id']} v{paper['version']}; "
              f"{series['revision']}; {paper['status']}; Generated edition")
    return source.replace(title, title+"\n\n"+byline, 1).replace("{{validation}}", validation.strip())


def pdf_links(md, reader_path):
    # Resolve from the readable edition, retaining fragments in portable PDF links.
    base = f"{REPO}/blob/master/{reader_path}"
    return re.sub(r"\]\((\.\./[^)\s]+)\)", lambda m: "]("+urljoin(base, m[1])+")", md)


def anchored_headings(body):
    # Pandoc places the destination before the heading's page-break decision.
    # Put it on the printed line, keeping the bookmark text free of commands.
    return re.sub(r"\\hypertarget\{(section-[\w-]+)\}\{%\n"
                  r"\\subsection\{([^\n]+)\}\\label\{\1\}\}",
                  r"\\subsection[\2]{\\hypertarget{\1}{}\2}\\label{\1}", body)


def render(root, paper, series, log, index=None):
    key = paper["id"]
    if paper["format"] == "markdown":
        md = reader(root, paper, series, (root/"paper/generated/validation.md").read_text(), index)
        (root/paper["reader"]).write_text(md)
        md = re.sub(r'^## <a id="([^"]+)"></a>(.+)$', r'## \2 {#\1}', md, flags=re.M)
        md = re.sub(r'^<a id="([^"]+)"></a>$', r'\\hypertarget{\1}{}', md, flags=re.M)
        md = pdf_links(md, paper["reader"])
        md = re.sub(r"Snapshot: ([a-f0-9]{32})([a-f0-9]{32})", r"Snapshot: \1  \n\2", md)
        body = subprocess.check_output(["pandoc", "-f", "markdown-implicit_figures",
                                        "-t", "latex", "--wrap=none"], input=md, text=True)
        tex = (root/"paper/shared/article.tex").read_text().replace(
            "@@TITLE@@", paper["title"]).replace("@@AUTHOR@@", series["author"]).replace("@@BODY@@", anchored_headings(body))
    else:
        tex = (root/paper["source"]).read_text().replace(
            "@@EDITION@@", f'Paper {key} v{paper["version"]}, {paper["status"]}, {series["revision"]}')
        if index is not None:
            from series_references import resolve
            tex = resolve(tex, index, {p["id"]:p for p in series["papers"]}, paper["source"])
    name = "paper-"+key
    (root/(name+".tex")).write_text(PREFIX+tex)
    with (log/(name+".stdout")).open("wb") as out:
        for _ in range(2):
            subprocess.run(["pdflatex", "-no-shell-escape", "-interaction=nonstopmode",
                            "-halt-on-error", name+".tex"], cwd=root, check=True,
                           env=dict(os.environ, TEXMFVAR=str(log/'tex-cache')),
                           stdout=out, stderr=subprocess.STDOUT)
    transcript = (root/(name+".log")).read_text(errors="replace")
    if re.search(r"undefined references|Citation .* undefined|Missing character|Overfull \\[hv]box", transcript):
        raise ValueError("TeX diagnostic: " + str(root/(name+".log")))
    return (root/(name+".pdf")).read_bytes()


if __name__ == "__main__":
    subprocess.run([sys.executable, str(ROOT/"tools/research_publication.py"), "sync"], check=True)
