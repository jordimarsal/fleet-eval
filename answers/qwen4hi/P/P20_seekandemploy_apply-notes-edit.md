FILES
src/seekandemploy/cli.py
src/seekandemploy/repository.py
tests/test_applications_cli.py

TASKS
T1: Add `update_application_notes` repository function
    depends_on: none
    refs: R1, R2, R5, R6
T2: Implement `apply notes` CLI subcommand with flag validation and dispatch
    depends_on: T1
    refs: R1, R2, R3, R4, R7, R8
T3: Write tests for notes-edit CLI covering all requirements
    depends_on: T2
    refs: R1, R2, R3, R4, R5, R6, R7, R8

GATES
- `pytest tests/test_applications_cli.py -v` passes all new tests
- `pytest --tb=short -x` full suite green (no regressions)
- Manual smoke: `seekandemploy apply notes 999 --set "hello"` exits 0, prints glance line + report path, HTML snapshot regenerated
- Manual smoke: `seekandemploy apply notes 999 --clear` persists NULL
- Manual smoke: `seekandemploy apply notes 99999 --set x` prints error to stderr, exit code 1, HTML untouched
- Manual smoke: both flags or neither → usage error, exit code 2
- Verify no row appended to `application_event` after a successful edit
- Verify status/company/title/url/salary/applied_date/source fields unchanged after edit