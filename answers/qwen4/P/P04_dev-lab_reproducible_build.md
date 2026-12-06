FILES
vendor/marked.min.js
vendor/highlight.min.js
vendor/fonts/fonts-local.css
vendor/fonts/inter-v13-latin-ext.woff2
vendor/fonts/inter-v13-latin.woff2
vendor/fonts/fraunces-v8-subset.woff2
build.py
tests/build.test.js
package.json

TASKS
T1: Vendor and font files into repo
    depends_on: none
    refs: R1
T2: Repoint build.py vendor/font paths to in-repo locations
    depends_on: T1
    refs: R1
T3: Add missing/empty vendor file guard with clean error exit
    depends_on: T2
    refs: R2
T4: Add unassigned-note detection with non-zero exit reporting slugs
    depends_on: T2
    refs: R3
T5: Add extra-question schema validation with non-zero exit on failures
    depends_on: T2
    refs: R4
T6: Remove build date from generated output for reproducibility
    depends_on: T2
    refs: R5
T7: Implement --check flag running all validations without writing output
    depends_on: T3, T4, T5, T6
    refs: R6
T8: End-to-end sandbox tests for all hard-validation gates
    depends_on: T3, T4, T5, T6, T7
    refs: R2, R3, R4, R5, R6

GATES
- `python3 build.py --check` exits 0 (full content validation passes)
- `npm test` passes (includes new tests/build.test.js)
- Sandbox test: emptying a vendor file → exit ≠ 0, message names the path, no traceback
- Sandbox test: removing a note from all groups → exit ≠ 0, message lists unassigned slugs
- Sandbox test: injecting invalid question in extra JSON → exit ≠ 0, message names rejected questions
- Double-build reproducibility: two consecutive builds produce byte-identical sha256 hashes; footer contains no date string