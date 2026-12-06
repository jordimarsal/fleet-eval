FILES
src/seekandemploy/cli.py
tests/test_applications_cli.py

TASKS
T1: Add --stale DAYS argument to apply list subcommand with mutual exclusion against --all
    depends_on: none
    refs: R4
T2: Implement last-activity computation using max(applied_at, latest event timestamp) per open application
    depends_on: T1
    refs: R3
T3: Filter and sort stale applications — exclude closed statuses, keep only those exceeding DAYS threshold, order by age descending
    depends_on: T2
    refs: R1, R4
T4: Render output rows with visible days-since-last-event column and append summary line with stale/live counts
    depends_on: T3
    refs: R1, R2
T5: Verify read-only semantics — no events appended, no snapshot regenerated, no report: lines emitted
    depends_on: T4
    refs: R5
T6: Write unit tests covering stale filtering, event-reset logic, closed-app exclusion, --all conflict error, and summary format
    depends_on: T5
    refs: R1, R2, R3, R4, R5

GATES
- `pytest tests/test_applications_cli.py -v` passes all new and existing tests.
- Manual CLI invocation `apply list --stale 7` produces correct sorted output with day counts and summary line; exit code 0.
- Manual CLI invocation `apply list --stale 7 --all` prints error message and exits with code 2.
- No side effects observed: `applications.jsonl` unchanged after run (hash before/after identical), no new DB writes, stdout contains zero `report:` prefixed lines.
- Existing test suite (`pytest`) remains green with no regressions.