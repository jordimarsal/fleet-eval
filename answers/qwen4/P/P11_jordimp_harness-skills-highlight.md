FILES
src/data/content.ts
src/data/content.spec.ts

TASKS
T1: Add skills-install highlight and metrics to harness-standard entry
    depends_on: none
    refs: R1, R2, R3, R4
T2: Assert new highlight line in content spec for all locales
    depends_on: T1
    refs: R1, R4
T3: Assert new metric `{ value: '6', label: 'skills' }` in content spec
    depends_on: T1
    refs: R2
T4: Verify no forbidden words and no collateral field changes
    depends_on: T1
    refs: R3, R4

GATES
1. `npx vitest run src/data/content.spec.ts` — all existing assertions pass unchanged; new assertions from T2–T4 are green.
2. `git diff --stat` confirms only `highlights` and `metrics` of the `harness-standard` entry changed in `content.ts`; no other project entries or fields touched.
3. Grep the added highlight strings for `/Anthropic/i` and `/registry/i` — zero matches (R4).
4. Full test suite (`npx vitest run`) passes with no regressions.