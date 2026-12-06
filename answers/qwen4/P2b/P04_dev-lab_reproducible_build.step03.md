Looking at T3, I need to add a vendor file guard to `build.py`. Let me first examine the current state of the relevant files.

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
<parameter=path>
.
</parameter>
</function>
</tool_call>