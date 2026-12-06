FILES
README.md
tests/readme.test.js
tests/build_smoke.test.js

TASKS
T1: Create README.md in Catalan with title, intro, "Com arrencar" and content map
    depends_on: none
    refs: R1
T2: Add readme structural test verifying existence, sections, and command literals
    depends_on: T1
    refs: R1
T3: Add build smoke-test that spawns `python3 build.py --check` and asserts exit 0
    depends_on: none
    refs: R2

GATES
- `npm test` passes all tests including new `readme.test.js` and `build_smoke.test.js`.
- `python3 build.py --check` exits 0 independently (no regressions).
- `harness/init.sh` completes successfully end-to-end.
- README.md contains a top-level heading (`# …`), an introductory paragraph, a section matching `## Com arrencar`, a section matching `## Mapa de continguts` (or equivalent), references to `harness/init.sh`, `python3 build.py`, `index.html`, `md/`, `proves.html`, and a pointer to `AGENTS.md`.