I'll start by examining the existing code to understand what "highlight-line" means in context, so my spec tests the right behavior. Let me look at the relevant source files.

<tool_call>
<function=Read>
<parameter=file_path>
src/data/content.ts
</parameter>
</function>
</tool_call>
<tool_call>
<function=Grep>
<parameter=pattern>
npx skills add|skills add|harness
</parameter>
<parameter=output_mode>
content
</parameter>
<parameter=-i>
true
</parameter>
</function>
</tool_call>