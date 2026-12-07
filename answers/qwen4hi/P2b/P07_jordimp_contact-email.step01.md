I'll start by examining the existing evidence/progress infrastructure and related docs to understand the expected format before recording Task 0 mailbox evidence.

<tool_call>
<function=glob>
<parameter=pattern>
harness/**/*
</parameter>
</function>
</tool_call>
<tool_call>
<function=read_file>
<parameter=path>
docs/deploy-dns-checklist.md
</parameter>
</function>
</tool_call>
<tool_call>
<function=read_file>
<parameter=path>
src/config.ts
</parameter>
</function>
</tool_call>