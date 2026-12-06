FILES
web/app.js
web/styles.css
tests/test_web.py
harness/progress/impl_enrichment_state_coloring.md

TASKS
T1: Add deriveEnrichmentState helper function in web/app.js
    depends_on: none
    refs: R1, R2, R3, R12
T2: Build enrichment marker inside updateRow from derived state
    depends_on: T1
    refs: R4, R8, R9, R10
T3: Add enrichment badge CSS rules using existing palette tokens only
    depends_on: T1
    refs: R5, R6, R7, R11
T4: Verify buildRow builds no marker and enrichButton is unchanged
    depends_on: T2
    refs: R4, R10
T5: Write tests for all three derivation branches and marker rendering
    depends_on: T1, T2, T3
    refs: R1, R2, R3, R4, R5, R6, R7, R8, R9, R10, R11, R12
T6: Run full test suite and confirm no regressions or new dependencies
    depends_on: T5
    refs: R11, R12

GATES
- `pytest tests/test_web.py` passes (all new and existing web tests green)
- `pytest tests/test_download_service.py` passes (no backend regression)
- `pytest tests/test_api.py` passes (DTO shape unchanged per AC-12.2)
- `grep -n 'album\|date' web/app.js` returns zero hits in the diff (AC-12.1)
- `grep -rn '#[0-9a-fA-F]\{3,6\}' web/styles.css` shows no new hex literals beyond pre-existing ones (AC-11.1)
- `test_page_has_no_external_network_dependencies` stays green (AC-11.2)
- `test_scripts_use_safe_sinks_only` stays green (AC-11.2)
- Manual inspection: `buildRow` contains no marker construction; `updateRow` is sole site (AC-4.1, AC-4.2)