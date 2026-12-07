Looking at T4, I need to add a fail-fast required-input check for vendor files. Let me first examine the current state of `build.py` and related files to understand what's been done so far.

<tool_call>
<function=read_file>
<parameter=path>
build.py
</parameter>
</function>
</tool_call>
<tool_call>
<function=glob_files>
<parameter=pattern>
vendor/**/*
</parameter>
</function>
</tool_call>