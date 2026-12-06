FILES
src/config.ts
src/data/content.ts
src/lib/seo.ts
src/lib/llms.ts
scripts/qa-content.mjs
harness/progress/impl_contact-email.md
tasks.md
src/config.spec.ts
tests/home.spec.ts
tests/departments.spec.ts
src/lib/seo.spec.ts
src/lib/llms.spec.ts
src/lib/llms-endpoint.spec.ts
src/lib/__snapshots__/llms-endpoint.spec.ts.snap

TASKS
T1: Provision mailbox and record DNS evidence
    depends_on: none
    refs: R6, R8
T2: Define CONTACT_EMAIL literal in src/config.ts and wire SITE.email references
    depends_on: T1
    refs: R7, R1
T3: Update unit tests to pin new email value across config, SEO, and llms builders
    depends_on: T2
    refs: R4, R5, R7
T4: Refresh llms-endpoint snapshot oracle
    depends_on: T3
    refs: R5
T5: Add E2E assertions for footer pill mailto href and front-desk contact row
    depends_on: T2
    refs: R2, R3
T6: Extend qa-content gate to scan dist HTML visible text for gmail.com
    depends_on: T2
    refs: R1

GATES
1. `rg -n "gmail" src dist` returns zero matches (R1).
2. `rg -n "hello@jordimp.net" src dist` confirms the new address is present only where expected (R6 inverse check passes — feature unblocked).
3. `vitest run` — all unit tests pass including `src/config.spec.ts`, `src/lib/seo.spec.ts`, `src/lib/llms.spec.ts`, `src/lib/llms-endpoint.spec.ts` (R4, R5, R7).
4. `playwright test tests/home.spec.ts` — `.footer-desk .pill[href^="mailto:"]` has correct href on `/en/`, `/es/`, `/ca/` (R2).
5. `playwright test tests/departments.spec.ts` — front-desk contact-row value and copy button data-copy equal `hello@jordimp.net` in all three locales (R3).
6. `node scripts/qa-content.mjs` exits 0 with no `gmail.com` found in sources or built HTML (R1).
7. Manual review of `harness/progress/impl_contact-email.md`: provider name, free tier stated, MX/SPF dig output recorded, forwarded test message confirmed received (R6, R8).