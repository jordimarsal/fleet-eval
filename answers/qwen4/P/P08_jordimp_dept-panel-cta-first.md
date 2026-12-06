FILES
src/components/site/DeptPanel.astro
src/styles/site.css
tests/fixtures/parity.json

TASKS
T1: Restructure DeptPanel markup — move CTA buttons above panel body content
    depends_on: none
    refs: R1
T2: Add scoped CSS for filled yellow department CTA buttons with sweep disabled
    depends_on: T1
    refs: R2
T3: Add scoped CSS to disable fill-sweep overlay on project cards inside panels and provide calmer hover/focus affordance
    depends_on: T1
    refs: R3
T4: Add scoped CSS for reduced card sizing inside department panels (padding 12px, gap 8px, summary font-size 0.88rem) while keeping tap-target ≥ 44px
    depends_on: T1
    refs: R4
T5: Regenerate parity fixture and verify no regressions outside panels
    depends_on: T1, T2, T3, T4
    refs: R5

GATES
1. `npm run build` succeeds without errors or warnings.
2. Dist scan: a script over `dist/{en,es,ca}/index.html` asserts that inside every `.dept-panel` the first `.btn` element occurs before any of `.cards`, `.ledger`, `.prose`, `.pills`, `.q-plaque-copy`.
3. Built CSS contains `.dept-panel__cta .btn { background: var(--y1)` and its `::before` is disabled (`display:none` or equivalent).
4. Built CSS contains `.dept-panel .card::before` sweep-disabled rule; hover transform ≤ 2px translateY with shadow ≤ 5px; focus outline unchanged.
5. Built CSS contains scoped sizing rules: padding 12px, gap 8px, summary font-size 0.88rem on cards inside `.dept-panel`; rendered card link height > 44px (F16 tap-target respected).
6. `/projects` index page visual diff shows zero changes to project card styling.
7. `llms.txt` and `llms-full.txt` output byte-identical to pre-change build.
8. `npx vitest run` — all unit tests green.
9. `npm run distill:parity` produces a fixture whose diff covers only panel markup order (CTA position change); no other content drift.
10. `git diff --stat` limited to `DeptPanel.astro`, `site.css`, and `tests/fixtures/parity.json`.