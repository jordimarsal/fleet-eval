I need to understand the current state of `build.py` fully before implementing T7. Let me read it and related files.

<tool_call>
<function=Read>
<parameter=file_path>
/home/user/build.py
</parameter>
</function>
</tool_call>
<tool_call>
<function=Bash>
<parameter=command>
ls -la /home/user/vendor/ 2>/dev/null; echo "---FONTS---"; ls -la /home/user/vendor/fonts/ 2>/dev/null; echo "---SRC Q---"; ls -la /home/user/src/questions/ 2>/dev/null
</parameter>
<parameter=description>
List vendor and questions dirs
</parameter>
</function>
</tool_call>