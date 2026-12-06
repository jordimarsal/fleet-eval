I'll start by examining the current state of the relevant files to understand what markup changes T4/T5 introduced and how the parity fixture currently looks.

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
scripts/distill-parity.mjs
</parameter>
</function>
</tool_call>