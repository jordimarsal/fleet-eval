FILES
src/atalaia/system.py
src/atalaia/api.py
web/app.js
tests/test_system.py
tests/test_api_ram.py
harness/specs/f8_ram_summary/APPROVAL
harness/specs/f8_ram_summary/design.md
harness/specs/f8_ram_summary/requirements.md
harness/specs/f8_ram_summary/review.md
harness/specs/f8_ram_summary/tasks.md
harness/progress/impl_f8_ram_summary.md
harness/feature_list.json

TASKS
T1: Create system module with read_meminfo function
    depends_on: none
    refs: R1, R2, R5
T2: Add GET /api/system endpoint to FastAPI app
    depends_on: T1
    refs: R1, R2, R5
T3: Write backend tests for meminfo parsing and API endpoint
    depends_on: T2
    refs: R1, R2, R5
T4: Extend UI renderSummary to display total RAM of up entries and free RAM from /api/system
    depends_on: T2
    refs: R3, R4
T5: Ensure UI displays em-dash placeholder for unavailable values
    depends_on: T4
    refs: R4
T6: Update feature list and create harness spec artifacts
    depends_on: T3, T5
    refs: R1, R2, R3, R4, R5

GATES
- `pytest tests/test_system.py tests/test_api_ram.py -v` passes (covers R1, R2, R5)
- Manual or automated check that `GET /api/system` returns `{"free_ram_mb": <int|null>}` with no subprocess/Docker calls in the handler path (R5)
- Inject malformed/missing `/proc/meminfo` in test; confirm response is 200 with `free_ram_mb: null` (R2)
- Browser/E2E check: top bar shows summed `ram_mb` of up entries plus free RAM value, refreshed on poll interval (R3)
- Verify each unavailable field renders as `—` in the DOM (R4)
- `python harness/tools/check-traceability.py --feature f8_ram_summary` exits 0