FILES
src/lib/cmd-code.ts
src/lib/cmd-code.spec.ts
src/components/site/CmdCode.astro
src/pages/[lang]/projects/[slug].astro
src/pages/[lang]/departments/[dept].astro
src/styles/site.css
tests/fixtures/parity.json

TASKS
T1: Pure segmentation helper with unit tests
    depends_on: none
    refs: R3, R4
T2: CmdCode component wrapping command in `<code>` with copy affordance
    depends_on: T1
    refs: R1, R2
T3: CSS rules for `.cmd-copy` code element and copy icon
    depends_on: T2
    refs: R1
T4: Integrate CmdCode into project detail page rendering surface
    depends_on: T2
    refs: R1, R2, R3
T5: Integrate CmdCode into department page rendering surface
    depends_on: T2
    refs: R1, R2, R3
T6: Update parity fixture to reflect new markup
    depends_on: T4, T5
    refs: R3

GATES
- `npx vitest run` passes fully (including F17 content assertions unchanged)
- `git diff src/data/content.ts` is empty; `git diff src/lib/__snapshots__/llms-endpoint.spec.ts.snap` is empty
- Built dist scan (`grep -r '<code' dist/en/projects/*/index.html dist/es/departments/tooling/index.html`) confirms `<code` wraps the install command on all three locales
- Built CSS contains `.cmd-copy` rules referencing monospace font-family, background-color, and border properties
- Manual browser pass: hover reveals copy icon, click writes exact command text to clipboard, "copied" label appears briefly
- Keyboard focus on the code element also reveals the copy affordance
- Command text remains selectable as plain text inside the `<code>` element
- `npx playwright test tests/smoke.spec.ts` green with updated parity fixture