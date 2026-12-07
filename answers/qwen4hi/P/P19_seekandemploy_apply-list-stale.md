FILES
harness/specs/apply-list-stale/requirements.md
harness/specs/apply-list-stale/design.md
harness/specs/apply-list-stale/tasks.md
harness/specs/apply-list-stale/traceability.txt
src/seekandemploy/repository.py
src/seekandemploy/staleness.py
src/seekandemploy/cli.py
tests/test_staleness.py
tests/test_applications_cli.py
README.md
docs/architecture.md
skills/seekandemploy/SKILL.md

TASKS
T1: Write approved spec artifacts for apply-list-stale
    depends_on: (none)
    refs: R1, R2, R3, R4, R5
T2: Add read-only repository query returning open applications with their last-movement timestamp
    depends_on: T1
    refs: R1, R3, R4
T3: Add staleness module: days-since-last-movement math and stale-row selection/ordering helpers
    depends_on: T2
    refs: R1, R3
T4: Parse `--stale DAYS` in the CLI and reject invalid values and `--all` combinations with exit 2
    depends_on: T1
    refs: R4
T5: Render the stale listing rows (id, company/role, applied_at, last movement, visible days) sorted by age descending
    depends_on: T3, T4
    refs: R1
T6: Emit the closing counters `stale: X of N open applications (> DAYS days since the last event)` and `live: Y`
    depends_on: T5
    refs: R2
T7: Guarantee strict read-only behaviour on the list path (no appended event, no snapshot rewrite, no `report:` line)
    depends_on: T5
    refs: R5
T8: Unit-test the staleness module (last-event reset, boundary at exactly DAYS, ordering, closed-status filtering)
    depends_on: T3
    refs: R1, R3, R4
T9: Extend CLI tests for flag parsing, incompatibility exit 2, row output, footer counts, and no-mutation assertions
    depends_on: T5, T6, T7
    refs: R1, R2, R3, R4, R5
T10: Document the new flag in README, architecture notes, and the tracker skill
    depends_on: T5, T6
    refs: R1, R2, R4
T11: Close the feature: traceability check, full verification gates, progress record
    depends_on: T8, T9, T10
    refs: R1, R2, R3, R4, R5

GATES
- Formatting/lint clean: `ruff format --check .` and `ruff check src tests`.
- Types clean: `mypy src tests --strict` with no new errors.
- Targeted suite green: `pytest -q tests/test_staleness.py tests/test_applications_cli.py`.
- Full suite green with the project coverage threshold from pyproject/Makefile unchanged or improved (`pytest --cov=seekandemploy`).
- Acceptance run on a seeded temp database: `apply list --stale 7` prints rows ordered by age descending with visible days, then exactly `stale: X of N open applications (> DAYS days since the last event)` and `live: Y`; exit code 0.
- Incompatibility gate: `apply list --stale 7 --all` writes an error message to stderr and exits 2; non-integer / zero / negative DAYS likewise exit 2 without touching data.
- Last-movement gate (R3): an application applied long ago but with a recent `note` event is absent from the stale list and counted in `live`.
- Exclusion gate (R4): rejected and withdrawn applications appear in neither the rows nor N; N equals the number of open applications.
- No-mutation gate (R5): sha256 of `applications.jsonl` and of the snapshot file are byte-identical before/after the command, no new row in the events table, SQLite cache fingerprint untouched, and stdout contains no line beginning with `report:`.
- Traceability: `python harness/tools/check-traceability.py` passes for harness/specs/apply-list-stale; `python harness/tools/validate-feature-list.py` passes.
- Static analysis protocol: `harness/tools/sonar-review.sh` reports no new issues on changed files when Sonar credentials are available.
- Commit hygiene: message validated by `harness/tools/commit-msg` as `feat(cli): apply list --stale DAYS mechanizes the live-process count`; progress recorded under harness/progress/.