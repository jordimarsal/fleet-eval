FILES
src/seekandemploy/connectors/sync.py
src/seekandemploy/collection.py
tests/test_connectors_sync.py
tests/test_collection.py

TASKS
T1: Add `skipped` field to `SyncResult` dataclass in sync module
    depends_on: none
    refs: R4

T2: Wrap per-payload `map_offer` call in try/except ValueError inside `sync_source`; skip failed payloads, increment skipped counter, continue loop; propagate non-ValueError exceptions (ConnectorError, parse-level ValueError, config-level ValueError, transport errors) unchanged
    depends_on: T1
    refs: R1, R8, R9, R10, R11

T3: Ensure `sync_source` persists one `JobOffer` per successfully mapped payload via `upsert_job_offer` and sets source status to `active` on normal completion (including when all payloads were skipped); does not mark source as failed for per-payload ValueErrors alone
    depends_on: T2
    refs: R2, R3, R7

T4: Add warning log with `%s` placeholders naming the source and reporting skipped count when at least one payload was skipped during `sync_source`
    depends_on: T2
    refs: R14

T5: Set source status to `error` and roll back uncommitted `JobOffer` changes when `sync_source` raises `ValueError` or `ConnectorError`
    depends_on: T2
    refs: R12, R13

T6: Add `skipped` field to `SourceRun` dataclass in collection module; populate it from `SyncResult.skipped` after calling `sync_source`
    depends_on: T1
    refs: R5

T7: Add `skipped` property to `CollectionResult` that sums `skipped` across all contained `SourceRun` instances
    depends_on: T6
    refs: R6

T8: Write unit tests for `sync_source`: skip-on-ValueError-and-continue, persist-only-successful-offers, active-status-on-all-skipped, propagate-config/parse/transport-errors, error-status-and-rollback-on-failure, warning-log-formatting
    depends_on: T3, T4, T5
    refs: R1, R2, R3, R4, R7, R8, R9, R10, R11, R12, R13, R14

T9: Write unit tests for `SourceRun.skipped` and `CollectionResult.skipped` propagation
    depends_on: T6, T7
    refs: R5, R6

GATES
- Run full test suite (`pytest`) with zero failures.
- Verify no existing tests regress (especially `test_connectors_sync.py`, `test_collection.py`).
- Confirm `SyncResult` has a `skipped` field defaulting to 0.
- Confirm `SourceRun` has a `skipped` field defaulting to 0.
- Confirm `CollectionResult.skipped` is a computed property summing source runs.
- Grep for `%s` in the new warning log call to confirm placeholder style.
- Manually inspect that config-level and parse-level `ValueError` are NOT caught by the per-payload handler (they propagate).