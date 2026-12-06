FILES
docs/model-field-notes.md
docs/fleet.md

TASKS
T1: Write model field notes document
    depends_on: none
    refs: R7, R12
T2: Add fleet link to model field notes in docs/fleet.md
    depends_on: T1
    refs: R6

GATES
- `grep -riE 'gguf|llama|kv[-_ ]?cache' docs/` returns no matches (R6 applies to all src/, but new docs must not introduce engine vocabulary either).
- `markdown-link-check docs/fleet.md` passes — every relative link resolves to an existing file.
- `markdown-link-check docs/model-field-notes.md` passes — internal links are valid.
- Manual review confirms model field notes enumerate every RunRecord attribute listed in R7 and reference SCHEMA_VERSION per R12.
- Existing test suite (`pytest tests/`) still passes with zero regressions (no source files changed).