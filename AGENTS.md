# Publication completion rule

After a coherent change to tests (including edits, additions, removals and
renames), implementation, data, claims, configuration or publication inputs,
run `.venv/bin/python tools/research_publication.py sync`, then
`.venv/bin/python tools/research_publication.py check` and review the rendered
pages. Report measured results and snapshot before declaring readiness.
Focused runs cannot refresh the series. Never hand-edit generated figures,
weaken validation gates or regenerate the historical edition. No automatic
commit, push or release.
