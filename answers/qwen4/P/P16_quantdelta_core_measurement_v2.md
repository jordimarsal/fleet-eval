FILES
src/quantdelta/core/models.py
src/quantdelta/core/__init__.py
src/quantdelta/core/ports.py
tests/unit/core/test_models.py
tests/unit/core/test_public_api.py
docs/decisions/additive-schema-evolution.md

TASKS
T1: Add TokenAlternative and TokenLogprob value types to models.py
    depends_on: none
    refs: R2
T2: Add optional logprobs field to TaskOutput
    depends_on: T1
    refs: R3
T3: Add TaskKL frozen value type to models.py
    depends_on: none
    refs: R4
T4: Extend Report with KL divergence fields and cross-field validation
    depends_on: T3
    refs: R5
T5: Change Scorer port signature from record-based to task+output keyword-only
    depends_on: none
    refs: R1
T6: Update core __init__ exports for new public surface
    depends_on: T1, T3, T4, T5
    refs: R7
T7: Verify serialization backward-compatibility and round-trip (no code change expected)
    depends_on: T4
    refs: R6
T8: Write ADR-008 documenting additive schema evolution policy
    depends_on: T7
    refs: R6
T9: Add comprehensive validation tests for all new types and rules
    depends_on: T1, T2, T3, T4, T5
    refs: R8
T10: Update public API snapshot test to pin new exports and Scorer signature
    depends_on: T6, T9
    refs: R7, R8

GATES
- `pytest tests/unit/core/` passes with zero failures.
- `python -c "from quantdelta.core import TokenAlternative, TokenLogprob, TaskKL"` succeeds.
- Public API snapshot (`EXPECTED_PUBLIC_SURFACE`) matches `core.__all__` exactly.
- Pre-feature Report JSON without KL fields parses via `from_json` with correct defaults.
- New Report with KL fields round-trips through `to_json` / `from_json` unchanged.
- Unknown top-level field in Report JSON still raises `InvalidDataError`.
- `RunRecord`, `to_jsonl`, `parse_jsonl` behavior is unmodified (existing serialization tests pass).
- Core import boundary holds: no `httpx`, no I/O imports, no adapter vocabulary in `quantdelta.core`.
- No new runtime dependencies added (`pyproject.toml` core extras unchanged).
- Every validation rule from R8 covered by at least one dedicated test case raising `InvalidDataError` with the expected field name.