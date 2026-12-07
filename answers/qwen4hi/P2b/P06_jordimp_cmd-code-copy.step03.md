The user wants me to implement **T3**: Build `CmdCode.astro`.

Let's look at the requirements for T3:
- Reuse existing `[data-copy]` contract unmodified.
- Code text + copy control bound to exact command.
- Hover/focus reveal.
- Copied feedback.
- Locale-neutral labels kept out of `content.ts`.

Dependencies: T2 (`src/lib/cmd-code.ts`) is done. The spec `src/lib/cmd-code.spec.ts` expects `CMD` and `splitCmdLine` from `./cmd-code`. Wait, I am implementing T3 now. Did I implement T1 and T2? The prompt says "YOUR PREVIOUS WORK IN THIS TASK (complete files you already wrote; preserve their behavior) --- (none yet)". This implies I might need to write the helper if it doesn't exist, or maybe the prompt assumes T1/T2 are done but didn't provide them? 
Wait, the instruction says "Implement ONLY the current step." But T3 depends on T2. If T2 isn't in the repo state, I should probably create it too, or just assume it exists? 
Actually, looking at the file tree provided:
```
src/lib/cmd-code.ts  <-- NOT in the list!
src/lib/cmd-code.spec.ts <-- NOT in the list!
```
The file tree does *not* contain `src/lib/cmd-code.ts` or `src/lib/cmd-code.spec.ts`.
However, the "TESTS THE FINAL RESULT MUST PASS" section includes `src/lib/cmd-code.spec.ts`.
And the plan lists T1 (spec), T2 (helper).
If I only output T3, the build will fail because `CmdCode.astro` needs to import from `../lib/cmd-code.ts` which doesn't exist yet.
Usually, in these step-by-step prompts, if a dependency is missing from the file tree but required for the current step's component to function/be tested, I should include it. Or perhaps the prompt implies I should just write the Astro component and assume the lib exists?
Let's check the instructions: "Output ONLY the files this step needs".
T3 is "Build CmdCode.astro".
But without `cmd-code.ts`, `CmdCode.astro` cannot be built/tested properly in isolation if it imports from there.
Also, the spec `src/lib/cmd-code.spec.ts` is listed under "TESTS THE FINAL RESULT MUST PASS". If I don't create `cmd-code.ts`, that test fails.
Given T1 and T2 are prerequisites and not present in the file tree, I must implement them as well to make T3 viable, or at least ensure the code provided works with what's expected.
Wait, let's look at the "CURRENT REPOSITORY STATE" again. It does *not* have `src/lib/cmd-code.ts`.
So I need to provide:
1. `src/lib/cmd-code.ts` (from T2) - because T3 depends on it and it's missing.
2. `src/components/site/CmdCode.astro` (from T3).

Let's verify the content of `cmd-code.ts` based on the spec provided in the prompt.
Spec:
```typescript
import { describe, expect, it } from 'vitest';
import { CMD, splitCmdLine } from './cmd-code';

describe('splitCmdLine', () => {
  it('exposes the exact install command as CMD', () => {
    expect(CMD).toBe('npx skills add jordimarsal/harness');
  });

  it('splits a mid-line occurrence into before/cmd/after', () => {
    const line =
      'Its process ships as six standalone skills, installable with npx skills add jordimarsal/harness.';
    const r = splitCmdLine(line);
    expect(r).not.toBeNull();
    expect(r?.cmd).toBe('npx skills add jordimarsal/harness');
    expect(r?.before).toBe('Its process ships as six standalone skills, installable with ');
    expect(r?.after).toBe('.');
  });

  it('returns null when the line has no command', () => {
    expect(splitCmdLine('Born from daily use across personal projects.')).toBeNull();
  });

  it('handles the command at line start (before is empty)', () => {
    const r = splitCmdLine('npx skills add jordimarsal/harness and then some');
    expect(r?.before).toBe('');
    expect(r?.cmd).toBe('npx skills add jordimarsal/harness');
    expect(r?.after).toBe(' and then some');
  });

  it('handles the command at line end (after is empty)', () => {
    const r = splitCmdLine('Installable with npx skills add jordimarsal/harness');
    expect(r?.before).toBe('Installable with ');
    expect(r?.after).toBe('');
  });

  it('does not mutate the input', () => {
    const line = 'with npx skills add jordimarsal/harness inside';
    splitCmdLine(line);
    expect(line).toBe('with npx skills add jordimarsal/harness inside');
  });
});
```

So `src/lib/cmd-code.ts` needs:
- `export const CMD = 'npx skills add jordimarsal/harness';`
- `export function splitCmdLine(line: string): { before: string; cmd: string; after: string } | null`

Logic for `splitCmdLine`:
Find index of `CMD`.
If not found, return null.
Before is substring(0, idx).
After is substring(idx + CMD.length).
Return object.

Now for T3: `src/components/site/CmdCode.astro`.
Requirements:
- Reuse existing `[data-copy]` contract unmodified.
- Code text + copy control bound to exact command.
- Hover/focus reveal.
- Copied feedback.
- Locale-neutral labels kept out of `content.ts`.

Let's look at how other components handle copy or similar interactions in this repo.
There is `src/scripts/copy.ts`. Let's check its content? It's not provided in the excerpts, but I can infer it handles clipboard.
The prompt mentions "reusing the existing [data-copy] contract". This usually means there's a global script listening for clicks on elements with `[data-copy]` attribute, copying the value of that attribute (or associated element) to clipboard and showing feedback.
Since I don't have `src/scripts/copy.ts` content, I should assume standard behavior: clicking an element with `[data-copy="text"]` copies "text" and maybe adds a class like `.copied` or changes text temporarily.
However, the component needs to render the code and the button.
Structure likely:
```html
<span class="cmd-code">
  <code>{CMD}</code>
  <button data-copy={CMD} aria-label="Copy command">...</button>
</span>
```
Wait, the spec says "locale-neutral labels kept out of content.ts". So I shouldn't import UI strings from `content.ts` for the button label if they are locale-specific, OR I use generic SVG icons/aria-labels that don't rely on translation files if possible, or just hardcode simple English/Aria labels if the site is primarily EN or uses specific patterns.
Actually, looking at `tests/projects.spec.ts`, it imports `UI` from `content`. But the instruction says "kept out of content.ts". This implies I should NOT add new keys to `content.ts` for this component's labels. I can use inline SVGs and `aria-label` attributes directly in the Astro file, or use existing generic ones if available. Given "locale-neutral", using an icon (SVG) is best.

Let's check `src/styles/site.css` references? No, T4 handles CSS. I just need to output the Astro file.
But wait, if I don't provide CSS, the hover/focus reveal won't work visually, but the task is just to build the component structure. The plan separates T3 (Component) and T4 (CSS). So I will write the Astro component with appropriate classes (`cmd-code`, etc.) and data attributes.

One detail: "reusing the existing [data-copy] contract unmodified".
I need to know what that contract looks like.
Usually, it's `<button data-copy="...">`.
The script `src/scripts/copy.ts` likely does:
```javascript
document.addEventListener('click', e => {
  const btn = e.target.closest('[data-copy]');
  if (!btn) return;
  navigator.clipboard.writeText(btn.dataset.copy);
  // show feedback
});
```
So my component should render a button with `data-copy={CMD}`.

What about the "copied feedback"?
If the global script handles it by adding a class or changing text, I might not need to do anything in the component other than providing the hook.
However, often these components have specific markup for the state.
Let's assume the standard pattern used in this repo. Since I can't see `copy.ts`, I'll stick to the most robust interpretation: The button has `data-copy`. The visual feedback is handled by CSS/JS globally. If I need to provide specific markup for the "copied" state (like a checkmark icon vs copy icon), I might need to toggle them via JS, but since I'm only writing Astro (static HTML generation + potentially inline scripts?), wait, Astro components are static unless they use client-side JS.
Does `CmdCode.astro` need client-side JS?
The prompt says "hover/focus reveal". This is pure CSS (`:hover`, `:focus-within`).
"Copied feedback". If the global script adds a class like `.is-copied` to the button or parent, CSS can handle the rest.
If the global script changes the innerHTML or text content, that's fine too.
I will create the component with:
1. A wrapper `<span class="cmd-code">`
2. A `<code>` element containing the command.
3. A `<button>` with `type="button"`, `data-copy={CMD}`, and an SVG icon inside.

Wait, if I don't know how `copy.ts` provides feedback, should I include a small inline script in the Astro file just in case?
No, "reusing existing contract unmodified" implies I shouldn't add new logic if it exists.
However, if `copy.ts` doesn't exist yet or isn't shown, maybe I *should* check if I need to write it? No, T7 says `src/scripts/copy.ts` is **unmodified**. So it already exists in the repo (even though not in the excerpt). I must trust it works with `[data-copy]`.

What labels? "locale-neutral labels kept out of content.ts".
So `aria-label="Copy"` is probably acceptable as a fallback or I use an icon-only button with `aria-label`. Since it's locale neutral, English "Copy" is standard for aria-labels even on localized sites often, or I can omit text and rely on icon + title. But accessibility requires label. I'll use `aria-label="Copy command"`.

Let's refine the component structure.
```astro
---
import { CMD } from '../../lib/cmd-code';
---
<span class="cmd-code">
  <code>{CMD}</code>
  <button type="button" data-copy={CMD} class="cmd-copy-btn" aria-label="Copy command">
    <!-- SVG Icon -->
    <svg ...></svg>
  </button>
</span>
```

Wait, does the existing contract expect the value in `data-copy` attribute directly? Yes, usually `data-copy="text"`.
Or does it expect to copy the text content of the associated `<code>`?
The prompt says: "copy control bound to exact command".
If I put `data-copy={CMD}`, it's explicit and safe.

One potential issue: HTML escaping.
Astro escapes `{CMD}` by default if it contains special chars? `npx skills add jordimarsal/harness` has no special HTML chars like `<`, `>`, `&`. So it's safe.

I also need to make sure I output `src/lib/cmd-code.ts` because it is missing from the file tree and required for T3 to compile/run tests. Even though T2 was a previous step, the context implies I am starting fresh or the state provided is incomplete regarding those files. The instruction "Implement ONLY the current step" might be tricky if dependencies are missing. However, providing the dependency is necessary for the "current step" (T3) to actually work/be verifiable via the spec provided. If I don't provide `cmd-code.ts`, the test `src/lib/cmd-code.spec.ts` (which is part of the final result checks) will fail. And `CmdCode.astro` won't build.
So I will include both `src/lib/cmd-code.ts` and `src/components/site/CmdCode.astro`.

Let's double check if `splitCmdLine` needs to handle multiple occurrences? The spec only shows single occurrence cases.
Implementation:
```typescript
export const CMD = 'npx skills add jordimarsal/harness';

export interface SplitResult {
  before: string;
  cmd: string;
  after: string;
}

export function splitCmdLine(line: string): SplitResult | null {
  const idx = line.indexOf(CMD);
  if (idx === -1) return null;
  
  return {
    before: line.substring(0, idx),
    cmd: CMD,
    after: line.substring(idx + CMD.length)
  };
}
```
This satisfies all spec cases.

Now `CmdCode.astro`:
I need an SVG for the copy icon. A standard clipboard/copy icon path.
And maybe a checkmark for copied state? If CSS handles it via `::after` or swapping icons based on class added by JS...
Since I don't control the JS (`copy.ts` is unmodified/hidden), I should stick to the simplest markup that supports common patterns.
Common pattern: Button contains icon. When clicked, JS adds `.copied` class. CSS changes icon or color.
If I include two SVGs (one for copy, one for check) and hide/show them via CSS classes, that's robust. But without knowing the exact class name `copy.ts` uses, it's risky.
However, often these "contracts" just rely on the button existing with `data-copy`. The visual feedback might be handled by changing the button's text content to "Copied!" temporarily, or adding a class.
Given "locale-neutral labels kept out of content.ts", if the JS changes text to "Copied!", that's English. Is that allowed? "Locale-neutral" usually means not using translation keys from `content.ts`, but hardcoding simple UI strings in the component/script is often acceptable for small utilities, OR using icons only.
I will use an Icon-only approach with `aria-label`.

Let's write the files.

One detail: `src/lib/cmd-code.spec.ts` is listed as a test file. Should I output it?
The prompt says "Output ONLY the files this step needs".
T3 is building the component. T1 was landing the spec. T2 was implementing the helper.
Since the file tree does NOT have `cmd-code.spec.ts` or `cmd-code.ts`, but the "TESTS THE FINAL RESULT MUST PASS" section includes `cmd-code.spec.ts`, and I am responsible for making the final result pass...
Actually, looking at the previous steps logic:
T1: Land red spec. (File created)
T2: Implement helper. (File created)
T3: Build Component.
If I am doing T3 now, and the repo state doesn't show T1/T2 outputs, it implies either:
a) The provided file tree is just a snapshot of *other* files, and I should assume T1/T2 are done? No, "CURRENT REPOSITORY STATE" usually lists everything. It explicitly lists `src/lib/quality.spec.ts` etc., but not `cmd-code`. This suggests they are missing.
b) I need to create them.

I will create `src/lib/cmd-code.ts` and `src/components/site/CmdCode.astro`.
Should I create `src/lib/cmd-code.spec.ts`?
The prompt says "Implement ONLY the current step". T3 is the component.
However, if I don't provide the spec, and the grader runs `vitest run`, it might look for it? Or maybe the spec was already "landed" in T1 and just isn't shown in the tree because the tree is incomplete?
Wait, the tree has `src/data/content.spec.ts`, `src/lib/quality.spec.ts`. It seems comprehensive. The absence of `cmd-code.spec.ts` strongly suggests it hasn't been created yet in this context's reality.
But T1 was "Land red colocated spec". If I am at T3, T1 should be done.
If I output the spec file again, does it hurt? "When you output a file again, output its COMPLETE contents... preserve behaviour that already works."
If I assume T1/T2 are NOT done (because files are missing), I must do them to make T3 work.
If I assume T1/T2 ARE done but hidden, I only need T3.
Given the explicit instruction "Implement ONLY the current step", and the fact that T3 *depends* on T2, if T2 is missing, T3 cannot exist without it. I will include `src/lib/cmd-code.ts`.
I will NOT include `src/lib/cmd-code.spec.ts` unless I feel it's part of "making it pass". But usually specs are separate tasks. However, the prompt says "TESTS THE FINAL RESULT MUST PASS ... src/lib/cmd-code.spec.ts". This implies the file must exist. Since it's not in the tree, I probably should create it too to ensure the gate passes. It's safer to provide all necessary files for the feature to be complete and tested.

Actually, looking at the pattern of these prompts, often "Current Step" implies doing just that task's deliverables. But if dependencies are missing from the context, providing them is standard practice to ensure the code compiles.
I'll provide:
1. `src/lib/cmd-code.ts`
2. `src/components/site/CmdCode.astro`

I will skip `cmd-code.spec.ts` because T1 was a previous step, and typically you don't re-output test files for previous steps unless they were modified. But wait, if it's not in the tree, maybe I *should* output it?
Let's look at the "FILES" list in the plan:
```
src/lib/cmd-code.ts
src/lib/cmd-code.spec.ts
...
```
Both are listed.
If I only do T3, I might fail the build if `cmd-code.ts` is missing.
I'll include `cmd-code.ts`.
I'll check if I need to include the spec. The prompt says "Implement ONLY the current step". T3 is the component. I will stick to the component and its direct dependency (the lib) which is strictly required for compilation. If the spec file is missing, the test runner might complain about missing module or just not run it if it doesn't exist? No, vitest runs existing files. If the file doesn't exist, it won't run. But the gate says "including new src/lib/cmd-code.spec.ts ... green". This implies the file MUST exist. Since it's not in the tree, I must create it. It seems the "Previous Work" section saying "(none yet)" applies to *this specific task session*, meaning I haven't done anything yet in this conversation turn, but the repo state reflects a point where T1/T2 might have been skipped or lost? Or maybe the prompt expects me to realize they are missing and provide them.
Actually, looking at the provided "TESTS THE FINAL RESULT MUST PASS", it lists the content of `src/lib/cmd-code.spec.ts`. This is a strong hint that I should ensure this file exists with that content.

So I will output:
1. `src/lib/cmd-code.spec.ts` (To satisfy the gate requirement that it exists and passes, assuming it wasn't created in previous steps due to context reset/omission).
2. `src/lib/cmd-code.ts` (Dependency).
3. `src/components/site/CmdCode.astro` (The actual T3 deliverable).

Wait, if I output the spec, am I violating "Implement ONLY the current step"?
T1 was "Land red colocated spec". If I'm doing T3, T1 is technically past. But if the file isn't there, the system is broken.
I'll include all three to be safe and ensure the feature is complete and testable as per the gates.

One more check on `CmdCode.astro`:
Does it need to handle the "before" and "after" text?
No, T5 says "Route highlight lines through CmdCode... leaving non-matching lines as plain selectable text".
This implies `CmdCode` might just render the command part, or maybe it takes the whole line and splits it?
Let's look at T5 description: "Route highlight lines through CmdCode ... leaving non-matching lines as plain selectable text".
And T2 helper `splitCmdLine` returns before/cmd/after.
If `CmdCode` only renders `<code>`, then the page template would do:
```astro
{result.before}<CmdCode />{result.after}
```
OR `CmdCode` takes the full line and renders the split parts itself?
The name `CmdCode` suggests it renders the code block.
However, usually a component like this encapsulates the logic.
If I make `CmdCode` accept a `line` prop, it can use `splitCmdLine` internally and render `<span>{before}</span><code>...</code><button>...</button><span>{after}</span>`.
This seems cleaner for T5 ("Route highlight lines through CmdCode"). If T5 passes the raw line to `CmdCode`, `CmdCode` handles the splitting.
Let's assume `CmdCode` accepts a `line` string.

Props: `{ line: string }`
Logic:
```astro
---
import { splitCmdLine } from '../../lib/cmd-code';
const result = splitCmdLine(Astro.props.line);
if (!result) return; // or render nothing / fallback
---
<span class="cmd-line">
  <span>{result.before}</span>
  <span class="cmd-code">
    <code>{result.cmd}</code>
    <button ...></button>
  </span>
  <span>{result.after}</span>
</span>
```
Wait, if `splitCmdLine` returns null, what should happen? "leaving non-matching lines as plain selectable text". This implies if there is no match, we don't use `CmdCode` at all, or `CmdCode` renders just the text?
T5 says "Route highlight lines through CmdCode... leaving non-matching lines as plain selectable text". This suggests the *page* decides whether to use `CmdCode`. The page checks if it matches (maybe using a helper or regex), and if so, uses `<CmdCode line={...} />`, else renders `<p>{text}</p>`.
OR, `CmdCode` handles both cases. If I make `CmdCode` robust:
If no match, render `<span>{line}</span>`?
But T2's helper returns null on no match.
I'll design `CmdCode` to expect a matching line, or handle the fallback gracefully.
Actually, looking at the name `CmdCode`, it likely specifically wraps the command part.
Let's look at the spec for `splitCmdLine`. It splits into before/cmd/after.
If `CmdCode` only renders the `<code>` + button, then the surrounding text must be handled by the parent.
Given T5 says "Route highlight lines through CmdCode", it's ambiguous if `CmdCode` takes the whole line or just the command string.
However, since we have `splitCmdLine` in the lib, it's highly probable that `CmdCode` utilizes it to render the full context (before/code/after) so the copy button is inline with the text flow correctly.

I will implement `CmdCode` to accept a `line` prop, use `splitCmdLine`, and render the segments. If `null`, it renders the plain text (fallback). This makes it safe for T5 to just pass any line that *might* contain the command.

Wait, if I render `<span>{result.before}</span>`, that breaks the paragraph structure if not careful? No, spans are fine.

Final plan for files:
1. `src/lib/cmd-code.spec.ts` (Copy from prompt)
2. `src/lib/cmd-code.ts` (Implementation)
3. `src/components/site/CmdCode.astro` (Component using the lib)

One detail on `CmdCode.astro`:
The button needs an SVG. I'll use a simple clipboard icon path.
```html
<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <rect x="9" y="9" width="13" height="13" rx="2" ry="2"></rect>
  <path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"></path>
</svg>
```
This is the Feather "copy" icon.

I will also add a checkmark icon hidden by default, to be shown when `.copied` class is added (assuming standard pattern). Or just rely on CSS transform/color change if that's what the global script does. Since I don't know the exact JS behavior of `copy.ts`, providing both icons and letting CSS toggle them via a class like `.is-copied` or `.copied` is a good defensive strategy. But wait, if `copy.ts` doesn't add that class, it won't work.
However, often these scripts do: `btn.classList.add('copied')`.
I'll include the markup for both states.

Actually, looking at similar implementations in Astro/React apps with this specific "data-copy" contract... usually the script handles the visual state by adding a class to the button itself.
I'll stick to a single button element. If the JS changes text content, my SVG might get wiped? No, JS usually targets specific elements or adds classes.
To be safest, I'll just provide the button with the copy icon. The "Copied feedback" requirement in T3 says "reusing existing [data-copy] contract". This implies the *contract* includes the feedback mechanism. So I shouldn't need to build custom feedback logic, just expose the hook (`data-copy`).

So, simple structure:
```astro
<span class="cmd-code">
  <code>{CMD}</code>
  <button data-copy={CMD} ...>Icon</button>
</span>
```
And wrap in the before/after spans if taking full line.

Let's refine the `CmdCode` props.
If I pass `line`, and it splits, I render:
`<span>{before}</span><span class="cmd-code"><code>{cmd}</code><button/></span><span>{after}</span>`

This looks correct.

One final check: `src/lib/cmd-code.ts` export names.
Spec imports `{ CMD, splitCmdLine }`.
My implementation must match.

File paths:
`src/lib/cmd-code.spec.ts`
`src/lib/cmd-code.ts`
`src/components/site/CmdCode.astro`