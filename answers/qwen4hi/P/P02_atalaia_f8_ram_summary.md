FILES
src/atalaia/detectors.py
src/atalaia/api.py
web/index.html
web/style.css
web/app.js
tests/test_detectors.py
tests/test_api_ram.py
tests/test_web_static.py
docs/architecture.md
harness/progress/impl_f6_ram.md

TASKS
T1: Add direct `/proc/meminfo` reader (`read_mem_available_mb`) to detectors
    depends_on: (none)
    refs: R1, R2, R5
T2: Expose `GET /api/system` returning `{"free_ram_mb": <int|null>}` wired to T1
    depends_on: T1
    refs: R1, R2, R5
T3: Backend tests — MemAvailable→MB conversion, missing file, malformed lines, non-numeric values, no Docker/subprocess invocation
    depends_on: T1, T2
    refs: R1, R2, R5
T4: Top bar markup for RAM summary slots (used total + free RAM spans) and styles
    depends_on: (none)
    refs: R3, R4
T5: Wire UI poll loop to fetch `/api/system` each cycle and render sum of `ram_mb` over `up` entries plus free RAM
    depends_on: T2, T4
    refs: R3
T6: Unavailable-value rendering helper so any null/missing value shows `—` in the top bar
    depends_on: T5
    refs: R4
T7: Static/web tests asserting summary element ids, em-dash fallbacks, and per-poll refresh hook
    depends_on: T5, T6
    refs: R3, R4
T8: Document `/api/system` contract and meminfo source in architecture notes
    depends_on: T2
    refs: R1, R5
T9: Record traceability rows (R1–R5 → tests/status done) in impl progress file
    depends_on: T3, T7, T8
    refs: R1, R2, R3, R4, R5

GATES
- `pytest -q` full suite green; new cases in tests/test_detectors.py and tests/test_api_ram.py pass.
- `GET /api/system` returns integer MB equal to `MemAvailable // 1024` on a host with real `/proc/meminfo`.
- Negative check: with meminfo path pointed at a missing file and at malformed content, response is HTTP 200 with `free_ram_mb: null` (no exception, no 500).
- Grep/AST check that the system-read code path imports/calls neither `subprocess` nor any Docker command (R5).
- UI manual/e2e check: top bar shows summed `ram_mb` of `up` entries and free RAM, values change across consecutive polls.
- UI negative check: with `/api/system` failing or fields null, top bar renders `—` for each unavailable value and never `NaN`, `undefined`, or `null`.
- `python3 harness/tools/check-traceability.py --all` exits 0 (no gaps) for f6_ram.
- `python3 harness/tools/validate-feature-list.py` exits 0.
- `bash harness/tools/audit-security.sh --stack=python` reports no HIGH findings.
- Existing endpoints (`/api/projects`, actions, archive, stop-all) unchanged; their test files still pass.