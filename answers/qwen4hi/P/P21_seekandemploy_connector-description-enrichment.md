FILES
src/seekandemploy/connectors/workable.py
src/seekandemploy/connectors/smartrecruiters.py
src/seekandemploy/connectors/base.py
src/seekandemploy/models.py
src/seekandemploy/repository.py
src/seekandemploy/migrations/versions/0010_add_job_offer_description_column.py
tests/fixtures/workable/enrichment_payload.json
tests/fixtures/smartrecruiters/job_detail.json
tests/test_connectors_workable.py
tests/test_connectors_smartrecruiters.py
tests/test_collection.py

TASKS
T1: Add description column to JobOffer model and migration
    depends_on: none
    refs: R1, R4
T2: Implement Workable enrichment — single batch request per source/cycle with graceful failure
    depends_on: T1
    refs: R1, R2, R3
T3: Enforce authoritative listing in Workable sync — remove offers absent from payload v1
    depends_on: T1
    refs: R6
T4: Implement SmartRecruiters detail fetch — extract description from jobAd.sections.jobDescription.text with graceful failure
    depends_on: T1
    refs: R4, R5
T5: Unit tests for Workable connector (enrichment, error handling, offer pruning)
    depends_on: T2, T3
    refs: R1, R2, R3, R6
T6: Unit tests for SmartRecruiters connector (detail extraction, error handling)
    depends_on: T4
    refs: R4, R5
T7: Integration-level collection test verifying end-to-end persistence of descriptions
    depends_on: T5, T6
    refs: R1, R4

GATES
- `pytest tests/test_connectors_workable.py tests/test_connectors_smartrecruiters.py -v` passes all new and existing tests.
- `pytest tests/test_collection.py -v` passes; no regressions in collection runner.
- `alembic upgrade head` applies migration 0010 cleanly on a fresh database; `alembic downgrade -1` reverses it.
- Grep confirms exactly one enrichment HTTP call per source cycle in Workable connector (mock transport assertion).
- Verify that a failed enrichment request leaves offers persisted with NULL description and emits a WARNING log without aborting other sources.
- Verify that an offer present in the DB but absent from the latest Workable payload v1 is removed (or not inserted) — no stale closed offers remain.
- `ruff check src/seekandemploy/connectors/workable.py src/seekandemploy/connectors/smartrecruiters.py` reports zero lint errors.