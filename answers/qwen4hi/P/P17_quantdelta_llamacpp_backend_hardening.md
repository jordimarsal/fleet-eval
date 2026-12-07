FILES
src/quantdelta/backends/llamacpp/backend.py
src/quantdelta/backends/llamacpp/config.py
src/quantdelta/backends/llamacpp/errors.py
src/quantdelta/backends/llamacpp/manifest.py
tests/unit/backends/llamacpp/conftest.py
tests/unit/backends/llamacpp/test_metrics.py
tests/unit/backends/llamacpp/test_config.py
tests/unit/backends/llamacpp/test_manifest.py
tests/unit/backends/llamacpp/test_run.py
tests/unit/backends/llamacpp/test_backend.py
docs/decisions/llamacpp-backend-command-semantics.md

TASKS
T1: Harden Prometheus exposition parser regex and value handling
    depends_on: none
    refs: R1, R3, R4
T2: Fix memory recognition to use only `_bytes` suffix with finiteness guard
    depends_on: T1
    refs: R5
T3: Implement manifest sha256 caching and per-call fingerprint resolution
    depends_on: none
    refs: R6
T4: Add thread-safe locking for concurrent run/metrics/manifest calls
    depends_on: T3
    refs: R7
T5: Validate base_url in LlamaCppConfig using urllib.parse
    depends_on: none
    refs: R8
T6: Record finish_reason=length or empty content as success with error=None
    depends_on: none
    refs: R9
T7: Document amended R29 scope (config vs adapter constants) in ADR
    depends_on: none
    refs: R10
T8: Increase stub server listen backlog and add 300-run concurrency test
    depends_on: T1, T4
    refs: R11

GATES
- `pytest tests/unit/backends/llamacpp/test_metrics.py -v` passes all parser cases including scientific notation, leading `+`, NaN/+Inf/-Inf tokens, decimal timestamps, braces-in-quotes label values, escaped quotes, and malformed-line error messages.
- `pytest tests/unit/backends/llamacpp/test_config.py -v` passes all URL validation cases: case-insensitive scheme normalization, non-empty hostname, port range 1–65535, whitespace rejection, query/fragment rejection, userinfo rejection, path prefix preservation, trailing slash stripping.
- `pytest tests/unit/backends/llamacpp/test_manifest.py -v` confirms sha256 is computed once across repeated calls and engine_version reflects a fingerprint observed after the first call.
- `pytest tests/unit/backends/llamacpp/test_backend.py -v` includes the 300-run / 64-thread concurrency test proving zero lost updates on successful-run counters and an exact `tokens_per_second` ratio; test completes offline in under 30 seconds.
- `pytest tests/unit/backends/llamacpp/ -v` full suite passes with no regressions.
- `grep -n "memory" src/quantdelta/backends/llamacpp/backend.py` shows no substring heuristic for memory detection—only `_bytes` suffix matching remains.
- ADR at `docs/decisions/llamacpp-backend-command-semantics.md` contains the amended R29 scope paragraph distinguishing configuration-sourced values from fixed adapter constants (HTTP route suffixes, sampling defaults).