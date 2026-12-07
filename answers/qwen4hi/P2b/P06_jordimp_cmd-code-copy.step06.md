I'll start by examining the key files relevant to T6 — the distill-parity script, the parity fixture, the llms snapshot, and how the build/dist works.

<tool_call>
<function=Read>
<parameter=file_path>
scripts/distill-parity.mjs
</parameter>
</function>
</tool_call>
<tool_call>
<function=Read>
<parameter=file_path>
tests/fixtures/parity.json
</parameter>
</function>
</tool_call>
<tool_call>
<function=Read>
<parameter=file_path>
src/lib/__snapshots__/llms-endpoint.spec.ts.snap
</parameter>
</function>
</tool_call>