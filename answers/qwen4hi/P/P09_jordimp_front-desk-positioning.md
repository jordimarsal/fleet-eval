FILES
src/data/types.ts
src/data/content.ts
src/pages/[lang]/departments/[dept].astro
src/lib/__snapshots__/llms-endpoint.spec.ts.snap
tests/fixtures/parity.json

TASKS
T1: Add `OfferBlock` interface and wire into `FrontdeskPageContent` in types
    depends_on: none
    refs: R4
T2: Update HOME content — kicker, h1, stand across all locales
    depends_on: T1
    refs: R1, R2, R3
T3: Add localized `offer` block to FRONTDESK_PAGE in content.ts
    depends_on: T1
    refs: R4
T4: Update FRONTDESK_PAGE.cta across all locales
    depends_on: none
    refs: R5
T5: Update DEPTS.frontdesk.line and DEPTS.frontdesk.intro across all locales
    depends_on: none
    refs: R6, R7
T6: Update FOOTER.line across all locales
    depends_on: none
    refs: R8
T7: Update PAGES.home.description and PAGES.frontdesk.description (plain-text)
    depends_on: T2
    refs: R9, R10
T8: Append conflict-of-interest disclaimer to DEPTS.telemetry.intro
    depends_on: none
    refs: R11
T9: Render offer block on Front Desk department page template
    depends_on: T3
    refs: R14, R17
T10: Verify unchanged constraints — how steps, email, stylesheet
     depends_on: none
     refs: R12, R13, R17
T11: Regenerate parity oracle fixture from built site
     depends_on: T2, T3, T4, T5, T6, T7, T8, T9
     refs: R15
T12: Update llms endpoint snapshot for changed content
     depends_on: T5, T8
     refs: R16

GATES
- `npx tsc --noEmit` passes with zero type errors.
- `npm test` (vitest unit suite) passes; all existing specs green including `content.spec.ts`, `llms-endpoint.spec.ts`, `dept-blocks.spec.ts`.
- `npx playwright test tests/departments.spec.ts` passes — front desk page renders offer block with correct localized strings in en/es/ca.
- `npx playwright test tests/smoke.spec.ts` passes — parity assertions hold against regenerated fixture.
- `git diff tests/fixtures/parity.json` touches only title/description/h1/mainText of the three home routes, three Front Desk routes, three Telemetry routes and splash description; `_meta.counts` remains `{ "localeRoutes": 63, "pages": 65 }`.
- `grep -c 'jordi.marsal@gmail.com' src/data/content.ts src/config.ts` returns expected counts (email unchanged).
- `FRONTDESK_PAGE.how` array length is still 4 with identical keys/values across locales.
- `src/styles/site.css` shows no diff (`git diff --name-only | grep site.css` is empty).
- `npm run build && node scripts/distill-parity.mjs` completes without error and produces a clean diff matching R15 constraints.