# Index del corpus P — què hi ha a cada tasca

Per a cada tasca hi ha TRES llocs (mai es barregen):

1. **`prompts/P/<task>.md`** — el PROMPT exacte del planner: requirements aprovats (Rn), titol de la feature, arbre del repo al pre_ref i digest de codi. MAI hi ha la veritat.
2. **`corpus/plans/<task>.json`** — la VERITAT + metadades: pre_ref (estat anterior), post_ref (commit real), commits de la feature i `truth.files` (els fitxers que REALMENT es van tocar).
3. **Spec humana al repo font** — `~/Documents/CV/projects/<repo>/harness/specs/<feature>/`: `requirements.md` (el text complet dels Rn) i `tasks.md` (la descomposició humana Tn amb depends_on i refs).

P2b executa aquestes tasques pas a pas: el planner fa el pla (guardat a `answers/<slug>/P/<task>.md`), l'executor fix l'executa pas a pas al sandbox (worktree al pre_ref) i la nota són els tests reals del post_ref.

| task | repo | feature | pre_ref | reqs | T humanes | fitxers veritat | fitxers de test |
|---|---|---|---|---|---|---|---|
| P01_atalaia_f4_archive | atalaia | f4_archive | 576dc29b | 10 | 6 | 18 | 8 |
| P02_atalaia_f8_ram_summary | atalaia | f8_ram_summary | b94ecda5 | 5 | 3 | 15 | 8 |
| P03_dev-lab_readme_smoke | dev-lab | readme_smoke | 59ecddf0 | 2 | 3 | 13 | 7 |
| P04_dev-lab_reproducible_build | dev-lab | reproducible_build | 8edb3914 | 6 | 5 | 17 | 6 |
| P05_ggufbench_report_polish | ggufbench | report_polish | 4740e729 | 12 | 5 | 13 | 5 |
| P06_jordimp_cmd-code-copy | jordimp | cmd-code-copy | 56c3ecdb | 4 | 3 | 7 | 1 |
| P07_jordimp_contact-email | jordimp | contact-email | 18b74fca | 8 | 6 | 14 | 9 |
| P08_jordimp_dept-panel-cta-first | jordimp | dept-panel-cta-first | a68ec72f | 5 | 3 | 3 | 0 |
| P09_jordimp_front-desk-positioning | jordimp | front-desk-positioning | e6b37adb | 17 | 7 | 9 | 5 |
| P10_jordimp_front-foundation | jordimp | front-foundation | 04e6e93e | 21 | 8 | 5 | 3 |
| P11_jordimp_harness-skills-highlight | jordimp | harness-skills-highlight | 1ace9680 | 4 | 3 | 3 | 1 |
| P12_mussol_download_jobs | mussol | download_jobs | af3cd9b9 | 8 | 5 | 15 | 10 |
| P13_mussol_enrichment_state_coloring | mussol | enrichment_state_coloring | 57be5366 | 12 | 5 | 4 | 1 |
| P14_mussol_interpreter_filter_sort | mussol | interpreter_filter_sort | 57c7cc8e | 5 | 3 | 8 | 3 |
| P15_quantdelta_core_contract | quantdelta | core_contract | b5b7936d | 12 | 12 | 3 | 0 |
| P16_quantdelta_core_measurement_v2 | quantdelta | core_measurement_v2 | 03e174fa | 8 | 6 | 10 | 3 |
| P17_quantdelta_llamacpp_backend_hardening | quantdelta | llamacpp_backend_hardening | 76754016 | 11 | 9 | 13 | 8 |
| P18_seekandemploy_applications-html-stale | seekandemploy | applications-html-stale | a2d9ab89 | 5 | 4 | 18 | 8 |
| P19_seekandemploy_apply-list-stale | seekandemploy | apply-list-stale | f44c90ec | 5 | 3 | 17 | 7 |
| P20_seekandemploy_apply-notes-edit | seekandemploy | apply-notes-edit | d889fc6d | 8 | 4 | 10 | 5 |
| P21_seekandemploy_connector-description-enrichment | seekandemploy | connector-description-enrichment | dd751703 | 6 | 4 | 17 | 8 |
| P22_seekandemploy_resilient-offer-mapping | seekandemploy | resilient-offer-mapping | eb65ffce | 14 | 8 | 9 | 5 |
| P23_seekandemploy_scoring-pending-count | seekandemploy | scoring-pending-count | a1295495 | 17 | 12 | 17 | 7 |
