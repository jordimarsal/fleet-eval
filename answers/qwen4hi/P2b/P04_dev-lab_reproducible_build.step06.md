Looking at T6, I need to add a hard failure when a note matches no group, reporting every unassigned slug at once. Let me first examine the full `build.py` to understand the existing structure and how notes are matched to groups.

<tool_call>
<function=read_file>
<parameter=path>
build.py
</parameter>
</function>
</tool_call>