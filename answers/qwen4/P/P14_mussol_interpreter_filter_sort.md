FILES
src/mussol/library/library_record.py
src/mussol/library/store.py
src/mussol/api/dtos.py
src/mussol/api/app.py
web/index.html
web/app.js
tests/test_library_store.py
tests/test_api.py
harness/specs/interpreter_filter_sort/APPROVAL

TASKS
T1: Add interpreter resolution logic to LibraryRecord
    depends_on: none
    refs: R1
T2: Persist and query interpreter in LibraryStore with filter/sort support
    depends_on: T1
    refs: R1, R3, R4
T3: Expose interpreter on library DTO and add filter/sort query parameters to GET /library
    depends_on: T2
    refs: R2, R3, R4
T4: Render interpreter on library cards and add filter input + sort controls to panel
    depends_on: T3
    refs: R2, R3, R4
T5: Preserve client-side filter and sort state across polling refreshes
    depends_on: T4
    refs: R5
T6: Write unit tests for interpreter persistence, API filtering/sorting, and record resolution
    depends_on: T3
    refs: R1, R2, R3, R4

GATES
- `pytest` passes (all existing and new tests green)
- `GET /library?artist=beatles&sort=title&direction=asc` returns filtered/sorted results with interpreter field present on every item
- Manual browser check: interpreter visible on each card; text filter narrows list; sort toggles direction; filter/sort survive 3+ poll cycles without reset
- `python3 harness/tools/check-traceability.py` reports full coverage of R1–R5