FILES
harness/progress/impl_contact-email.md
src/config.ts
src/config.spec.ts
src/data/content.ts
src/data/content.spec.ts
src/components/site/FooterDesk.astro
src/components/site/DeptPanel.astro
src/pages/[lang]/departments/[dept].astro
src/lib/seo.ts
src/lib/seo.spec.ts
src/lib/llms.ts
src/lib/llms.spec.ts
src/lib/llms-endpoint.spec.ts
src/lib/__snapshots__/llms-endpoint.spec.ts.snap
scripts/qa-content.mjs
.github/workflows/qa.yml
tests/home.spec.ts
tests/departments.spec.ts
tests/fixtures/parity.json
docs/deploy-dns-checklist.md

TASKS
T1: Record Task 0 mailbox evidence (provider + free tier, MX/SPF dig output, forwarded test message) and unblock the feature only if present; otherwise keep `blocked` and stop before any source edit
    depends_on: (none)
    refs: R6, R8
T2: Add canonical `CONTACT_EMAIL` literal to `src/config.ts`, set `SITE.email = CONTACT_EMAIL`, pin both in new `src/config.spec.ts`
    depends_on: T1
    refs: R7
T3: Re-point `src/data/content.ts` `SITE.email` at the imported `CONTACT_EMAIL` (no second literal) and assert parity with `CONFIG_SITE` in `content.spec.ts`
    depends_on: T2
    refs: R7
T4: Replace the legacy address in the localized `FOOTER.email` label strings (and any other residual `src/` occurrence) with `hello@jordimp.net`, keeping the trilingual shape intact
    depends_on: T3
    refs: R1, R2
T5: Set email pill `href` to `mailto:hello@jordimp.net` in `FooterDesk.astro` and `DeptPanel.astro` while keeping the visible label as `FOOTER.email[lang]`; add `/en|es|ca` assertions to `tests/home.spec.ts`
    depends_on: T4
    refs: R2
T6: Render `hello@jordimp.net` as the front-desk contact-row value and its copy button `data-copy` from `CONTACT_EMAIL`; extend `tests/departments.spec.ts` for all three locales
    depends_on: T3
    refs: R3
T7: Emit `email: mailto:${CONTACT_EMAIL}` in `personJsonLd` (`src/lib/seo.ts`) and pin the literal in `src/lib/seo.spec.ts`
    depends_on: T2
    refs: R4
T8: Emit `hello@jordimp.net` in the `llms.txt` `- Email:` block and the `llms-full.txt` `Contact:` line; pin literals in `llms.spec.ts` / `llms-endpoint.spec.ts` and refresh the endpoint snapshot with `vitest -u`, reviewing that the diff is address-only
    depends_on: T2
    refs: R5
T9: Extend `scripts/qa-content.mjs` so `qa:content` scans `src/**` + `tests/**` sources and the visible text of every `dist/**/*.html` for the legacy domain, and wire it into `.github/workflows/qa.yml` after the build step
    depends_on: (none)
    refs: R1
T10: Sweep remaining legacy-address occurrences and regenerate committed oracles (`node scripts/distill-parity.mjs` → `tests/fixtures/parity.json`) so no stale value survives outside the single literal
    depends_on: T4, T5, T6, T7, T8
    refs: R1, R5
T11: Document the mail-routing setup (free-tier provider, forwarding rule/mailbox plan, MX + SPF/TXT records to add at the DNS host) in `docs/deploy-dns-checklist.md` and cross-link the evidence file
    depends_on: T1
    refs: R6, R8

GATES
1. Evidence gate (blocking): `harness/progress/impl_contact-email.md` names the provider, states the free tier used (forwarding rule or mailbox plan), contains the `dig` MX and SPF/TXT output for `jordimp.net`, and a confirmation that a test message reached the owner's inbox; no billing/payment method recorded. If any part is missing, halt — feature stays `blocked`, no source edits land, and `rg -n "hello@jordimp.net" src dist` must return nothing.
2. Single-source check: `rg -n "CONTACT_EMAIL" src/config.ts src/data/content.ts` shows exactly one literal definition and two references; `src/config.spec.ts` passes (`CONTACT_EMAIL === 'hello@jordimp.net'`, both `SITE.email`s equal it).
3. Unit tests: `npx vitest run` green, including new/updated `config.spec.ts`, `content.spec.ts`, `seo.spec.ts`, `llms.spec.ts`, `llms-endpoint.spec.ts`.
4. Snapshot review: `git diff -- src/lib/__snapshots__/llms-endpoint.spec.ts.snap` shows only the contact-address lines changed (no structural drift); re-run `npx vitest run` with no `-u` to confirm stability.
5. E2E: `npm run build && npx playwright test` green, specifically `tests/home.spec.ts` (footer + DeptPanel pills `mailto:` on `/en/`, `/es/`, `/ca/`) and `tests/departments.spec.ts` (front-desk row value and `data-copy` in all three locales).
6. Content hygiene: `rg -n "gmail" src tests dist` returns no match; `node scripts/qa-content.mjs` (or `npm run qa:content`) exits 0 after a fresh build; `rg -n "hello@jordimp.net" src dist` matches only via the single literal path plus rendered output.
7. Oracle integrity: `node scripts/distill-parity.mjs && git diff --exit-code tests/fixtures/parity.json` — regenerated fixture is byte-identical or its diff is limited to the address change.
8. Types/build/lint: `npx tsc --noEmit`, `npm run lint` (if defined) and `npm run build` clean; page count unchanged.
9. Link check: `node scripts/check-links.mjs` passes with the new `mailto:` hrefs treated as valid external/scheme links.
10. Requirement traceability: each of R1–R8 maps to at least one merged commit/test above; feature status moved from `blocked` to done only when gate 1 evidence is on file.