FILES
tsconfig.json
astro.config.mjs
package.json
src/styles/tokens.css
src/styles/global.css
src/layouts/BaseLayout.astro
src/components/SEO.astro
src/components/LocaleSwitcher.astro
src/components/ThemeToggle.astro
src/components/Monogram.astro
src/components/ProjectCard.astro
src/lib/i18n.ts
src/lib/i18n.spec.ts
src/i18n/ui.ts
src/content.config.ts
src/config.ts
src/env.d.ts
src/pages/index.astro
src/pages/[lang]/index.astro
src/pages/[lang]/projects/index.astro
src/pages/[lang]/projects/[slug].astro
vitest.config.ts
harness/feature_list.json
harness/CHECKPOINTS.md
harness/progress/current.md
harness/progress/history.md

TASKS
T1: Configure TypeScript strict mode, Astro config, and project scaffolding
    depends_on: (none)
    refs: R1, R3, R4
T2: Define design tokens in tokens.css with locked palette values
    depends_on: T1
    refs: R5
T3: Implement i18n library with L() fallback and locale types
    depends_on: T1
    refs: R10
T4: Complete ui dictionary with key-parity for en/es/ca and no empty strings
    depends_on: T3
    refs: R11, R21
T5: Write vitest tests for i18n fallback, ui key parity, and phone-number ban
    depends_on: T3, T4
    refs: R10, R11, R21
T6: Define typed content collections with Zod schemas and localized() helper
    depends_on: T1
    refs: R2, R13
T7: Validate all 11 project JSON entries (5 featured, 6 non-featured) against schema
    depends_on: T6
    refs: R2, R13, R14
T8: Implement BaseLayout with html[lang], slots, SEO meta, canonical link, and inline theme script
    depends_on: T2, T3, T4
    refs: R6, R7, R8, R20
T9: Implement ThemeToggle component with data-theme switching and localStorage persistence
    depends_on: T8
    refs: R9
T10: Implement LocaleSwitcher with hreflang links and aria-current on active locale
     depends_on: T8
     refs: R12
T11: Build projects index page with sorted sections, stack filter buttons, and inline filter script
     depends_on: T7, T8, T9, T10
     refs: R15, R16, R17, R18
T12: Build project detail page rendering name, year, summary, problem, highlights, stack, metrics, repo link
     depends_on: T7, T8
     refs: R19

GATES
1. `grep -q 'astro/tsconfigs/strict' tsconfig.json && npm run check` — 0 errors, 0 warnings (R1)
2. `npm run build && test -d dist/en` — exit 0; negative: remove a required field from any content JSON → Zod error naming the file (R2, R13)
3. `ls dist/en/index.html dist/es/index.html dist/ca/index.html && grep -q 'url=/en/' dist/index.html` (R3)
4. `find dist -name '*.html' ! -path 'dist/en/*' ! -path 'dist/es/*' ! -path 'dist/ca/*'` → exactly `dist/index.html` (R4)
5. `grep -q '#0b1220' src/styles/tokens.css && grep -q '#2dd4bf' src/styles/tokens.css && grep -q '#0d9488' src/styles/tokens.css && grep -q "'Inter Variable'" src/styles/tokens.css` (R5)
6. `for l in en es ca; do grep -o "<html lang=\"$l\"" dist/$l/projects/index.html; done` → one match per locale (R6)
7. `grep -F "localStorage.getItem('theme')" dist/en/projects/index.html` — inline script in `<head>` before bundled scripts (R7)
8. `grep -F "matchMedia('(prefers-color-scheme: light)')" dist/en/projects/index.html` (R8)
9. `grep -rlF 'document.getElementById("theme-toggle")' dist/ | wc -l` → 36 and `grep -rlF 'localStorage.setItem(t,e)' dist/ | wc -l` → 36 (R9)
10. `npx vitest run` — i18n fallback test passes (R10)
11. `npm run check` + `npx vitest run` — key-parity and non-empty tests pass (R11)
12. `grep -o 'hreflang="' dist/en/projects/index.html | wc -l` → 3 and `grep -q 'aria-current="true"' dist/en/projects/index.html` (R12)
13. Negative build check: delete `es` key from a localized field in any content JSON → build fails (R13)
14. `ls src/content/projects/*.json | wc -l` → 11; `grep -l '"featured": true' src/content/projects/*.json | wc -l` → 5 (R14)
15. `grep -o 'href="/en/projects/[a-z0-9-]*/"' dist/en/projects/index.html | wc -l` → 12 (11 cards + nav); ordering verified featured-first (R15)
16. `jq -r '.stack[]' src/content/projects/*.json | sort -u | wc -l` → 42; `grep -o 'data-stack=' dist/en/projects/index.html | wc -l` → 53; `grep -q 'data-reset' dist/en/projects/index.html` (R16)
17. Inline filter script contains card visibility toggle and aria-pressed update logic (R17, R18)
18. `ls dist/en/projects | wc -l` → 12; grep for github URL and `>Problem<` in detail page (R19)
19. `grep -q 'rel="canonical" href="https://jordimp.net/en/projects/"' dist/en/projects/index.html` (R20)
20. `! grep -rq '609 940 649' dist/` (R21)