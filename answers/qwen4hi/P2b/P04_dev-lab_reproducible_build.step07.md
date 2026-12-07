Let me examine the current state of the relevant files to understand what's already implemented and what T7 requires.

<tool_call>
<function=read_file>
<parameter=limit>
200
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
src/questions
</parameter>
<parameter=pattern>
*.json
</parameter>
</function>
</tool_call>