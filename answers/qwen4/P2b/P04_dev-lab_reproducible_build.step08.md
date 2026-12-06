Let me examine the current state of the repository to understand what's been implemented so far.

<tool_call>
<function=read_file>
<parameter=limit>
100
</parameter>
<parameter=offset>
1
</parameter>
<parameter=path>
build.py
</parameter>
</function>
</tool_call>
<tool_call>
<function=glob_files>
<parameter=path>
vendor
</parameter>
<parameter=pattern>
**/*
</parameter>
</function>
</tool_call>