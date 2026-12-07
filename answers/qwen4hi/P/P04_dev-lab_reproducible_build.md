FILES
build.py
vendor/marked.min.js
vendor/highlight.min.js
vendor/fonts/fonts-local.css
vendor/fonts/inter-var-latin.woff2
vendor/fonts/fraunces-var-latin.woff2
tests/build.test.js
docs/verification.md
docs/conventions.md
harness/progress/impl_reproducible_build_vendors.md
index.html
p/*.html

TASKS
T1: Commit vendor inputs into the repo under `vendor/`
    depends_on: (none)
    refs: R1
T2: Repoint build.py VENDORS/FONTS_SRC to in-repo paths, drop `/tmp/opencode/*`
    depends_on: T1
    refs: R1
T3: Add BuildError + main() guard so failures print one clean line to stderr and exit 1 (no traceback)
    depends_on: (none)
    refs: R2, R3, R4, R6
T4: Fail-fast required-input check (missing or zero-byte marked/highlight/fonts-local.css/woff2), message names the offending path
    depends_on: T2, T3
    refs: R2
T5: Make output deterministic — remove build date from footer/templates and eliminate ordering/mtime nondeterminism
    depends_on: (none)
    refs: R5
T6: Hard failure when a note matches no group, reporting every unassigned slug at once
    depends_on: T3
    refs: R3
T7: Schema-validate extra questions (`src/questions/extra-*.json`) and report each rejected question with its reason
    depends_on: T3
    refs: R4
T8: Internal link checker over notes, emitted pages and referenced assets
    depends_on: T3
    refs: R6
T9: `--check` mode that runs all validators read-only, aggregates errors and exits non-zero on any of them
    depends_on: T4, T6, T7, T8
    refs: R6
T10: Sandbox end-to-end test suite (temp repo copy + corrupted fixtures) asserting exit codes, messages, no-write behaviour and byte-identical rebuilds
    depends_on: T5, T9
    refs: R2, R3, R4, R5, R6
T11: Regenerate site outputs with the new pipeline so committed HTML carries no build date
    depends_on: T2, T5
    refs: R1, R5
T12: Update verification/conventions docs and write the feature progress traceability note
    depends_on: T11
    refs: R1, R5, R6

GATES
1. `python3 build.py --check` → exit 0, prints group-assignment / question-validation / link-check results, writes nothing.
2. No-write gate: sha256 manifest + mtimes of `index.html`, `p/`, `assets/` captured before and after `build.py --check` are identical; no new files created.
3. Negative gates in throwaway sandbox copies (never mutating the real tree):
   a. truncate/delete `vendor/marked.min.js` → exit != 0, stderr contains `vendor/marked.min.js`, stderr does not contain `Traceback`.
   b. same for `vendor/highlight.min.js`, `vendor/fonts/fonts-local.css`, one `.woff2`.
   c. remove a slug from every GROUPS entry → exit != 0 listing that slug.
   d. corrupt one record in `src/questions/extra-*.json` → exit != 0 naming each rejected question.
4. Determinism gate: two full builds in the sandbox with different system dates produce byte-identical outputs (`sha256sum -c` over all emitted files); `grep -Ei 'build(ed)? (date|on)|[0-9]{4}-[0-9]{2}-[0-9]{2}' index.html` finds no build-date footer.
5. `grep -rn "/tmp/opencode" .` returns nothing outside docs/history notes.
6. `npm test` green, including the new `tests/build.test.js`; `git status` after tests shows only intended changes.
7. `python3 harness/tools/check-traceability.py` and `python3 harness/tools/validate-feature-list.py` pass; feature title recorded in `harness/progress/current.md`.