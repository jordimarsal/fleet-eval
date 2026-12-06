FILES
html_report.py
tests/test_html_report.py

TASKS
T1: Split pool into live and retired row sets at render entry
    depends_on: none
    refs: R1, R8
    Partition input rows using existing `_retired_stems()`; pass `live_rows` and `retired_rows` separately through the rendering pipeline so no downstream section can accidentally mix them.

T2: Implement pure-CSS tab bar with two panes (Board / Retired)
    depends_on: T1
    refs: R1, R2, R3, R12
    Add a hidden radio-input + label pair driving CSS `:checked ~ .pane { display:block }`. Board pane is checked by default (no JS needed). When `retired_rows` is empty, omit the entire tab bar and retired pane markup — render board content directly. Keep the single inline `<script>` budget intact; no new external resources.

T3: Compute KPI strip from live rows only
    depends_on: T1
    refs: R5
    Move or guard the Best-overall / Fastest-gen / Lowest-latency / Newest-model computations to operate exclusively on `live_rows`. The KPI strip renders inside the Board pane only.

T4: Build Recommendations section from live rows, positioned after KPI strip
    depends_on: T3
    refs: R6, R4
    Render recommendations (derived from live-row scores) between the KPI strip and the "Weighted global" ranking table, inside the Board pane. The Retired pane omits both sections entirely.

T5: Sort per-dimension lists best-to-worst in both panes
    depends_on: T1
    refs: R7
    Within every dimension sub-list (code, agent, tools, speed_ms, gen_tps, prompt_tps), sort descending for higher-is-better metrics and ascending for latency. Apply identically to Board and Retired pane row orderings.

T6: Add record-only notice to Retired pane header
    depends_on: T2
    refs: R9
    Emit a visible paragraph at the top of the Retired pane stating that these models are retired from the bench, unable to run again — a historical record only.

T7: Dual-count models chip when retired rows exist
    depends_on: T1
    refs: R10
    When `retired_rows` is non-empty, render the header chip as e.g. `18 models (+16 retired)`; otherwise keep the single total unchanged.

T8: Restrict task-sets chip links to Board-pane set blocks
    depends_on: T2
    refs: R11
    Compute which task signatures have corresponding set-block anchors inside the Board pane. Signatures appearing only among retired rows are rendered as plain text (no `<a href>`). The chip itself lives in the shared header area but its links target only Board-pane block IDs.

T9: Update tests for all new behaviors
    depends_on: T1, T2, T3, T4, T5, T6, T7, T8
    refs: R1–R12
    Add/modify test cases covering: tab presence/absence based on retired-row existence; default-visible Board pane; KPI computed from live-only; Recommendations position and absence in Retired pane; dimension sort order in both panes; record-only notice text; dual-count chip format; task-set link vs plain-text logic; self-contained constraint (≤1 script, no external URLs); graceful degradation with JS disabled (CSS-only switch verified by structural assertions).

GATES
1. `python -m pytest tests/test_html_report.py -v` — all existing and new tests pass.
2. `python -m pytest tests/ -v` — full suite green, no regressions.
3. Structural assertion: generated HTML contains at most one `<script` tag, zero `src=` attributes, zero `http://` or `https://` references (self-contained contract).
4. Manual smoke: render a pool with mixed live+retired rows → open in browser without JavaScript → confirm tab switching works via CSS alone, Board is visible by default, Retired pane has no KPI/recommendations sections.
5. Render a pool with only live rows → confirm no tab bar, no retired pane, single models count in header chip.