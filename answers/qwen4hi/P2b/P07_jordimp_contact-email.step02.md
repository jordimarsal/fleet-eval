I'll start by reading the current state of the relevant files to understand what I'm working with.

<tool_call>
<function=Read>
<parameter=file_path>
src/config.ts
</parameter>
</function>
</tool_call>
<tool_call>
<function=Read>
<parameter=file_path>
src/data/content.ts
</parameter>
<parameter=limit>
60
</parameter>
</function>
</tool_call>
<tool_call>
<function=Read>
<parameter=file_path>
src/data/types.ts
</parameter>
</function>
</tool_call>