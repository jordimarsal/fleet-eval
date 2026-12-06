I'll start by examining the current state of the key files to understand what needs to change.

<tool_call>
<function=Read>
<parameter=file_path>
src/config.ts
</parameter>
</function>
</tool_call>
<tool_call>
<function=Grep>
<parameter=pattern>
gmail|jordi\.marsal@|hello@jordimp|CONTACT_EMAIL
</parameter>
<parameter=output_mode>
content
</parameter>
<parameter=-n>
true
</parameter>
</function>
</tool_call>