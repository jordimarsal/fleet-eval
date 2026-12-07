FILES
src/atalaia/archive.py
tests/test_archive.py
src/atalaia/api.py
tests/test_api_archive.py
web/index.html
web/app.js
web/style.css
harness/specs/f4_archive/APPROVAL
harness/specs/f4_archive/design.md
harness/specs/f4_archive/requirements.md
harness/specs/f4_archive/tasks.md
harness/progress/impl_f4_archive.md
harness/feature_list.json

TASKS
T1: Create archive persistence module
    depends_on: none
    refs: R1, R6, R10
T2: Add archive/unarchive API endpoints and archived field to project payloads
    depends_on: T1
    refs: R2, R3, R4, R5
T3: Write backend tests for archive module and API endpoints
    depends_on: T1, T2
    refs: R1, R2, R3, R4, R5, R6, R10
T4: Implement UI tabs with counts and filtered views
    depends_on: T2
    refs: R7, R9
T5: Add arxivar/desarxivar actions in detail drawer
    depends_on: T2, T4
    refs: R8, R9
T6: Write harness spec artifacts and update feature list
    depends_on: T1, T2, T3, T4, T5
    refs: R1, R2, R3, R4, R5, R6, R7, R8, R9, R10

GATES
- `python -m pytest tests/test_archive.py tests/test_api_archive.py -v` passes (covers R1–R6, R10)
- Manual smoke: POST /api/projects/{id}/archive returns 202; repeat call still 202; unknown id returns 404; unarchive mirrors behaviour
- GET /api/projects list payload contains `"archived": true|false` on every item
- Delete state file mid-session → server continues serving with empty archived set (R6)
- Browser check: two tabs render with correct counts; actius tab hides archived items; arxivats tab hides non-archived items (R7)
- Detail drawer shows "Arxivar" for active project, "Desarxivar" for archived one; clicking toggles state and next refresh reflects new tab assignment (R8, R9)
- `git diff --stat` confirms no files inside scanned project trees were modified (R10)
- `harness/init.sh` exits 0