# Reproducing the series

Use a clean Python 3.9.20 virtual environment on macOS with the pinned
[packages](../tools/publication-requirements.txt). Use the original
[BasicTeX 2024](https://ftp.math.utah.edu/pub/tex/historic/systems/mactex/2024/)
March image (pdfTeX 1.40.26, Computer Modern, no package update),
[Pandoc 2.19.2](https://github.com/jgm/pandoc/releases/tag/2.19.2)
and Poppler tools. Use the macOS Intel binaries or Rosetta for Pandoc.
Install commands are in the [workflow](../.github/workflows/research-publication.yml).
There is no separate bibliography executable: the foundation keeps its source
bibliography and the extensions cite [shared records](shared/references.json)
with the ref token. Authored Markdown uses the double-braced validation token once.
Generated readers live at the same depth, so relative evidence links work
in both. Use the readers for local links. UTC, a fixed source epoch, omitted
PDF creation metadata and trailer IDs, relative job names and two passes
are mandatory. Compare raw bytes, not normalized text.

From the root:

```sh
python3.9 -m venv .venv
.venv/bin/python -m pip install -r tools/publication-requirements.txt
.venv/bin/python tools/research_publication.py sync
.venv/bin/python tools/research_publication.py check
```

Sync stages an input copy, runs the canonical suite from code with
the explicit [phase plugin](../tools/publication_report.py), replays the
[translation controls](../experiments/translation_run.py), renders,
checks and promotes. Each paper is rendered once. Its PDF in docs/papers/ and the copy with the
same filename at the project root must match byte for byte. Check repeats
the entire run without promotion.

After rendering the papers, the same build supplies the measured snapshot,
paper page counts and SHA-256 hashes to the [illustrated companion](tldr-eli5/README.md).
The PDF, root copy, Markdown and navigation map are part of the same completion
manifest. No second test run or separate manual copying is needed for the guide.

Inspect PNGs, text, raw coverage JSON, phases, logs and provenance in
tmp/publication/ (ignored). A failed run does not certify changed inputs.
A crash across file replacements can leave a mismatched old marker;
verification rejects it. Run sync again. Review before committing.
Keep historical experiments fixed. Generate a new experiment revision
in a new directory with the runner's --new option and review its inputs
and claims before changing the declared replay path.

A pass means one collected node with successful setup, call and teardown.
Skips and expected failures are separate. Unexpected passes, reruns,
deselection, collection problems, duplicate or missing cases, nonzero exits
or any missing active-core statements block promotion. See
[pytest reports](https://docs.pytest.org/en/stable/reference/reference.html)
and [coverage JSON](https://coverage.readthedocs.io/en/latest/commands/cmd_json.html).
Warnings remain visible. Check the numerical integration warning separately.

[Inputs](../tools/publication_inputs.py) include untracked files under the
listed source trees. SHA-256 covers sorted relative POSIX paths and raw
SHA-256 values encoded as sorted indented JSON with final LF. The test
digest covers node names and files, the validation digest covers the
tested inputs (including manuscripts read by tests), and publication
also covers rendering, the remaining sources and the result. Only the
managed validation and series blocks are normalized. Both commands rerun even for print-only
changes. The completion marker lists all generated outputs except itself;
mixed files are hashed in full. Time, base commit and dirty state stay local.
A hash detects drift, not malicious forgery. Clean CI rebuilds the evidence.

Install locally with `.venv/bin/python tools/install_publication_hook.py`.
With Git's default hooks directory, this adds only a pre-push link. If
`core.hooksPath` is empty, the installer selects a private publication-hooks
directory under the Git common directory for this repository only, leaving
inactive template hooks inactive. Other hook managers require manual chaining.
The [pre-push hook](https://git-scm.com/docs/githooks) checks committed tip
trees, not working files. Deletions skip; tags must peel to commits.
Local hooks can be bypassed. Configure research-publication as a required
check on protected branches separately. The workflow cannot block an
initial push.

## References and review

[Inventory](papers.json) orders current research drafts by ordinal; hidden
and archived rows and alternate formats do not add papers. TLDR is a separate
companion. A new paper must have an editorial part and complete claim coverage.
Original relation IDs I:equation:original-N are locked by the transcription test.
Markdown declarations such as `{{section:memory}}` use manuscript order.
Use `{{target:IV:section:memory}}` for cross-paper references. Guide targets
are current unless explicitly pinned as archival links. The July archive has
its own hash checks. Do not reuse retired IDs. Splits require migrating
callers and editorial review. Poppler confirms named destinations and pages
before the companion is laid out. See [generated targets](../data/publication/references.json).

[Review](review.json) binds the scientific inputs, evidence, paper text and
edition identities to all scenes, figures, tables and overview text. The
scope is deliberately conservative. Validation displays, layout-generated
numbers, the review itself and administrative logs are excluded from impact
hashes, not from overall build verification. A stale report requires reading
the affected material and recording reasons and corrected fingerprints;
neither sync nor check approves changes. Local ignored AGENTS.md governs
work practices, not a reproducible input present in clean checkouts.
The [participation replay](../experiments/participation_run.py) is checked
before pytest. Preserve the v1 artifacts when introducing a different model.

Paper V also replays [observation-v1](../experiments/observation_run.py)
before validation. In the inventory, ordinal reservations are independent
of included drafts. Each current reader uses the PDF stem, with literal
spaces on disk and escaped links. The previous_reader entries record the
retired II-IV reader names, not additional outputs. Include deletions when
reviewing the migration. Paper I retains its TeX source and archive.
