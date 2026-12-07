FILES
src/lib/cmd-code.ts
src/lib/cmd-code.spec.ts
src/components/site/CmdCode.astro
src/pages/[lang]/projects/[slug].astro
src/pages/[lang]/departments/[dept].astro
src/styles/site.css
tests/fixtures/parity.json

TASKS
T1: Land red colocated spec for highlight-line segmentation
    depends_on: (none)
    refs: R4
T2: Implement pure cmd-code segmentation helper (match / no-match / command at line start / command at line end), no escaping in helper
    depends_on: T1
    refs: R4, R3
T3: Build CmdCode.astro reusing the existing [data-copy] contract unmodified (code text + copy control bound to exact command, hover/focus reveal, copied feedback, locale-neutral labels kept out of content.ts)
    depends_on: T2
    refs: R1, R2, R3
T4: Add .cmd-copy rules to site.css (mono font, background, border, reveal-on-hover/focus-within, copied state, night-mode tokens)
    depends_on: T3
    refs: R1
T5: Route highlight lines through CmdCode on the project detail and tooling department surfaces, leaving non-matching lines as plain selectable text
    depends_on: T3, T4
    refs: R1, R2, R3
T6: Rebuild dist and regenerate tests/fixtures/parity.json via scripts/distill-parity.mjs; confirm llms.txt / llms-full.txt output and the llms snapshot are byte-identical
    depends_on: T5
    refs: R3
T7: Audit change scope and regression-run the suites (F17 content assertions untouched and green, src/data/content.ts and src/scripts/copy.ts unmodified)
    depends_on: T6
    refs: R3

GATES
npx vitest run — full unit suite green, including new src/lib/cmd-code.spec.ts (red-first evidence captured) and all F17 content/spec assertions with no test edits.
npm run build (astro build) succeeds for all locales; no Astro escaping or hydration warnings from the new component.
Dist scan of built project detail pages and the tooling department page in en/es/ca: `<code` wraps the install command, surrounding prose stays outside it, and the command text is present verbatim and selectable.
Built CSS bundle contains the `.cmd-copy` rules (monospace font stack, background, border) and the hover/focus reveal + copied-state selectors.
Markup scan: each rendered command carries a `data-copy` affordance whose bound value equals the exact command string (no trimming, no double escaping).
Manual pass on a preview server: pointer hover reveals the icon, keyboard focus reveals it, activation writes the exact command to the clipboard and shows visible "copied" feedback; night mode contrast unchanged.
npx playwright test against the preview build — smoke/parity fixture assertions, departments and projects specs all green after regenerating tests/fixtures/parity.json.
llms parity gate: regenerated llms.txt / llms-full.txt are byte-identical and src/lib/__snapshots__/llms-endpoint.spec.ts.snap shows no diff.
Diff-scope gate: git diff --name-only limited to the seven files listed above; src/data/content.ts, src/scripts/copy.ts and F17 specs untouched.
Repo quality gates per package.json / CI: typecheck + lint, scripts/check-links.mjs, scripts/collect-quality.mjs, sonar scan clean, .githooks/pre-push and qa.yml/quality.yml workflows pass.