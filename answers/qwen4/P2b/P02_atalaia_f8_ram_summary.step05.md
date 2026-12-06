Looking at T5, I need to ensure the UI displays em-dash (`—`) placeholders for unavailable values. Let me examine what's already there and what might be missing.

The `fmtUptime` and `fmtRam` functions already return `"—"` for null/undefined. The `renderRamSummary` uses them. But I should verify all display paths handle unavailable values with em-dashes — particularly per-row fields like port, uptime, ram in the table rendering.

Let me check the full app.js to see how rows are rendered (the excerpt was cut off).

<tool_call>
<function=Read>
<parameter=file_path>
web/app.js
</parameter>
</function>
</tool_call>