FILES
src/seekandemploy/applications_report.py
src/seekandemploy/cli.py
src/seekandemploy/web/routes_applications.py
src/seekandemploy/web/templates/dashboard.html
src/seekandemploy/web/static/styles.css
tests/test_applications_report.py
tests/test_applications_cli.py
harness/progress/current.md

TASKS
T1: Extract shared STALE_DAYS constant and process-silence helper into applications_report
    depends_on: none
    refs: R5
T2: Mark stale rows in HTML snapshot with `stale` class and highlighted days
    depends_on: T1
    refs: R1
T3: Add live/stale count header to Active section matching CLI criteria
    depends_on: T1
    refs: R2
T4: Show `written off` chip on rows whose latest event is a write-off note
    depends_on: T1
    refs: R3
T5: Exclude write-off notes from staleness clock computation
    depends_on: T1
    refs: R4
T6: Update unit tests for report, CLI, and HTML rendering
    depends_on: T1, T2, T3, T4, T5
    refs: R1, R2, R3, R4, R5
T7: Write completion progress notes
    depends_on: T6
    refs: R1, R2, R3, R4, R5

GATES
- `pytest tests/test_applications_report.py -v` passes (constant identity, silence helper, write-off exclusion)
- `pytest tests/test_applications_cli.py -v` passes (`apply list --stale 21` output matches header counts)
- `grep -rn "STALE_DAYS" src/seekandemploy/` resolves to exactly one definition site
- Manual diff of rendered `applications.html`: stale rows carry class `stale`, written-off rows show chip, Active header reads `N live · M stale >21d`
- `make lint && make typecheck` clean