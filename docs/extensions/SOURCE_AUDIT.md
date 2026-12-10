# P00: source reconciliation, 2026-12-09

* Canonical original: [PDF](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.pdf), 260311 bytes, 14 pages,
  SHA-256 `9d8e00e23a7ca90a796d5bb1aaa8045d614471da160ba86db75232c6ce5d0d6b`.
  Identical to the handoff fingerprint for THE_DIVINE_BLUEPRINT(5).pdf, despite the filename.
* [Editable LaTeX](../../paper/archive/2026-07-08/THE_DIVINE_BLUEPRINT.tex) SHA-256
  `0bfee7db786777d47010ab15ea37babf6ddb7875ec54482edda7e7a02fe49292`.
  Repository renderer runs pdfLaTeX twice and copies the output. To avoid that copy,
  ran twice from the root with pdfTeX 1.40.26 (TeX Live 2024):
  `pdflatex -interaction=nonstopmode -halt-on-error -output-directory=/private/tmp/blueprint-audit.i6BIJd /Users/phx/git/blueprint/paper/THE_DIVINE_BLUEPRINT.tex`
  (substitute a new temporary directory when repeating). Both passes exited 0.
  Compared `pdftoppm -png -r 120` for both PDFs: 14/14 corresponding PNGs
  byte-identical. Both `pdftotext -layout` streams hash to
  `39f132779847c6ffecc326e9b2f4d570ef90256a414fabe36c6ce1646759ac1e`.
  This verifies content, not uniqueness of the source or identical build timestamps.
* Handoff SHA-256 `ca92ff82c874d649666818eaa1661ae0ce3923cf40d5d02f168c53ef25221ed1`.
  Prior THE_DIVINE_BLUEPRINT.md (22279 bytes, expected SHA-256
  `87d02acb5c67d9afaafc6e7720d7b92c1f1778fb7093a50fbc44659bc8fee15a`)
  not found in checkout or Downloads. No line diff against that file is claimed.
  Missing (53), 56 tags, power/index substitutions and damaged prose are reported
  by the handoff. [New transcription](THE_DIVINE_BLUEPRINT.corrected.md) uses
  verified source throughout, including separate title, author, date, headings,
  tables, references, macros expanded and unnumbered triage display retained.
  Original claims (including "pair" for three entries, ambiguous G and Theorem 5.1)
  are not rewritten here. See the separate mathematical audit.

## Display reconciliation

All rows matched the PDF via the full-page rebuild. Numbers refer to displays,
not CSV row positions. Check the expanded bodies with test_transcription.py.
The original registry groups several displays together; its internal status
does not certify a proof. The page 7 prose reference to (21) is not a new tag.

| Display | PDF page | Original formula ID | Check / correction |
|---:|---:|---|---|
| 1 | 2 | `architecture_synthesis` | two lines, one number |
| 2 | 2 | `fixed_point_generative_relation` | matches |
| 3 | 3 | `operator_commutator` | matches |
| 4 | 3 | `decoherence_contraction` | matches |
| 5 | 3 | `curvature_self_adjoint` | matches |
| 6 | 3 | `fractal_self_similarity` | matches |
| 7 | 4 | `holographic_bound` | matches |
| 8 | 4 | `recursive_coupling` | matches |
| 9 | 4 | `generative_relation` | matches |
| 10 | 4 | `norm_preservation` | matches |
| 11 | 4 | `bounded_similarity` | matches |
| 12 | 4 | `positive_residual` | matches |
| 13 | 4 | `recursive_generative_architecture` | matches |
| 14 | 5 | `unified_field_expansion` | matches |
| 15 | 5 | `basis_closure` | matches |
| 16 | 5 | `resolution_identity` | matches |
| 17 | 5 | `convergence_tail_bound` | matches |
| 18 | 5 | `w_operator` | matches |
| 19 | 6 | `self_similarity_overlap` | matches |
| 20 | 6 | `generative_sequence` | matches |
| 21 | 6 | `degrees_of_freedom` | power `alpha^k` |
| 22 | 6 | `boundary_dimension` | matches |
| 23 | 6 | `area_entropy_ratio` | matches |
| 24 | 7 | `inverse_coupling_flow` | matches |
| 25 | 7 | `gut_predictions` | matches |
| 26 | 7 | `gut_predictions` | matches |
| 27 | 7 | `gut_predictions` | matches |
| 28 | 7 | `gut_predictions` | matches |
| 29 | 7 | `coupling_spread` | matches |
| 30 | 8 | `mass_product` | power `alpha^k` |
| 31 | 8 | `fermion_ordering` | matches |
| 32 | 8 | `cp_phase` | indexed `alpha_k` |
| 33 | 8 | `jarlskog_baryon` | matches |
| 34 | 8 | `sakharov_conditions` | logical list |
| 35 | 8 | `dark_matter_density` | power `alpha^k` |
| 36 | 8 | `dark_matter_coupling` | matches |
| 37 | 8 | `dark_energy_density` | matches |
| 38 | 9 | `measurement_update` | matches |
| 39 | 9 | `measurement_checks` | matches |
| 40 | 9 | `gravitational_action` | power `alpha^k` |
| 41 | 9 | `newton_uv_products` | power `alpha^k` |
| 42 | 9 | `newton_uv_products` | power `alpha^k` |
| 43 | 9 | `bounded_newton_uv` | matches |
| 44 | 9 | `information_content` | matches |
| 45 | 9 | `framework_dimension` | matches |
| 46 | 10 | `gw_spectrum` | power `alpha^k` |
| 47 | 10 | `gw_power_law_ratio` | matches |
| 48 | 10 | `low_energy_values` | matches |
| 49 | 10 | `low_energy_values` | matches |
| 50 | 10 | `low_energy_values` | matches |
| 51 | 13 | `conclusion_compact_core` | matches |
| 52 | 13 | `conclusion_compact_core` | matches |
| 53 | 13 | `conclusion_compact_core` | restored, repeats (8) |
| 54 | 13 | `conclusion_compact_core` | matches |
| 55 | 13 | `conclusion_compact_core` | matches |
| 56 | 13 | `appendix_coupling_convergence` | matches |
| 57 | 13 | `appendix_convergence_bound` | matches |
