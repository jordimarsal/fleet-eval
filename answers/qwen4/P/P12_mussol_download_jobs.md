FILES
src/mussol/downloads/__init__.py
src/mussol/downloads/errors.py
src/mussol/downloads/job_status.py
src/mussol/downloads/job.py
src/mussol/downloads/service.py
src/mussol/api/app.py
src/mussol/api/dtos.py
main.py
tests/test_download_job.py
tests/test_download_service.py
tests/test_api.py
harness/progress/impl_download_jobs.md

TASKS
T1: Define JobStatus enum and download error types
    depends_on: none
    refs: R1, R8

T2: Implement DownloadJob entity with guarded state transitions and progress tracking
    depends_on: T1
    refs: R2, R7

T3: Implement DownloadService with URL resolution fan-out and staged pipeline execution
    depends_on: T1, T2
    refs: R3, R4, R7, R8

T4: Add HTTP routes, request/response DTOs, and problem+json error handling
    depends_on: T3
    refs: R5, R6

T5: Wire application entry point to bind server on 127.0.0.1 only
    depends_on: T4
    refs: R6

GATES
- `pytest tests/test_download_job.py tests/test_download_service.py tests/test_api.py -v` passes all new and existing tests
- `python harness/tools/check-traceability.py --feature download_jobs` reports zero gaps (all R1–R8 covered)
- `bash harness/tools/audit-security.sh --stack=python` exits 0 (no HIGH findings)
- Manual smoke: start app via `main.py`, confirm it binds only on 127.0.0.1; POST an unsupported URL returns a `problem+json` body with no jobs created; POST a valid YouTube URL creates one queued job per track and the job progresses through downloading → transcoding → completed