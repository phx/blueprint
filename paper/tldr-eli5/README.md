# TLDR-ELI5

[Illustrated PDF](../../TLDR-ELI5.pdf) | [Text](../../docs/papers/TLDR-ELI5.md) |
[Navigation and source hashes](../../docs/papers/TLDR-ELI5.build.json)

Edit [guide.json](guide.json) for the chapters, claim IDs, glossary and source
locators, [figures.py](figures.py) for the diagrams and [build_guide.py](build_guide.py)
for layout and export. Keep the bundled Noto Sans faces and [license](fonts/LICENSE.txt)
together. The readable Markdown is generated, not another source.

Use the [series environment](../BUILD.md) and run from the project root:

```sh
.venv/bin/python tools/research_publication.py sync
.venv/bin/python tools/research_publication.py check
```

The renderer receives the current validation results and source fingerprints
from the staged build. Companion-only edits invalidate publication freshness;
they do not change the scientific test inputs. The page map is for navigation,
not evidence of a physical result. Review source locators, worked examples and
claims whenever the papers change, even if the version numbers have not changed.
Review the scientific dependencies in [the ledger](../review.json) before
changing any review fingerprint. The [source ZIP](../../docs/papers/TLDR-ELI5-source.zip)
contains these sources, fonts, licenses, pins, inventory, review and the exact
resolved input. From the extracted root with the pinned environment, create
`docs/papers/` and run `python paper/tldr-eli5/build_guide.py < resolved.json`
to inspect that edition. This replay is not a publication update.

The wheel, clock, budget, contrast and steering figures in Part V read
selected traces from [observation-v1](../../artifacts/observation-v1/data.json)
via the resolved input. The routing table compares independent slot errors
with a single error before the clocks split. See the [run configuration](../../artifacts/observation-v1/manifest.json)
for the seeds and domains. No figure draws new samples.

## Import reference

The supplied December 9 companion has 71 pages, 42 chapters and 19 diagrams.
The original ZIP specified ReportLab 4.4.9. Its unmodified renderer reproduced
all 71 reference pages with the series pin (5.0.0), compared via Poppler PNGs
at 800 pixels on the long edge. The synchronized edition updates provenance,
page references and software results. Downloads are not build inputs.

- Supplied PDF SHA-256: `8b291d8e87434e28396d0273e58ca46d8e4c71c34f509f027c9cf2c6cec3bb5f`
- Supplied ZIP SHA-256: `4ef0f12629e6f48f352138545839f40dbebadb878e739d896c850e2bc87aee8f`
