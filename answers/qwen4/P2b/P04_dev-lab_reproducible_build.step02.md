Looking at T2, I need to repoint `build.py` vendor/font paths from `/tmp/opencode/...` to in-repo locations. Let me first examine the full `build.py` to understand how these constants are used before making changes.

<tool_call>
<function=Read>
<parameter=file_path>
/tmp/build.py
</parameter>
</function>
</tool_call>