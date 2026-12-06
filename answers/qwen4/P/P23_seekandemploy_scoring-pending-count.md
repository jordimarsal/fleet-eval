FILES
src/seekandemploy/repository.py
src/seekandemploy/web/catalogs.py
src/seekandemploy/scoring/views.py
src/seekandemploy/web/templates/partials/scoring_progress.html
tests/test_repository.py
tests/test_web_scoring_progress.py

TASKS
T1: Add `count_unscored_matches` to repository module
    depends_on: none
    refs: R1, R2

T2: Add localized strings for pending and up-to-date states in both catalogs
    depends_on: none
    refs: R13, R14, R16

T3: Update scoring progress fragment template for idle/pending/up-to-date rendering
    depends_on: T1, T2
    refs: R3, R4, R5, R6, R7, R8, R9, R10, R11, R12, R15

T4: Wire view logic to call `count_unscored_matches` when no scoring pass is running
    depends_on: T1, T2, T3
    refs: R4, R5, R6, R7, R8, R9, R10, R11, R12, R15

T5: Write unit tests for `count_unscored_matches`
    depends_on: T1
    refs: R1, R2

T6: Write integration tests for the scoring-progress fragment across all store-snapshot states
    depends_on: T4
    refs: R3, R4, R5, R6, R7, R8, R9, R10, R11, R12, R13, R14, R15, R16, R17

GATES
- Run full test suite (`pytest`) and confirm zero failures.
- Confirm no new Alembic migration file exists (R17).
- Verify EN and ES catalogs have identical key sets including the two new keys.
- Manually inspect rendered HTML of `/scoring/progress` in each state (running with progress>0, running with total=0, idle with pending matches, idle with no unscored matches) to confirm correct element presence/absence.