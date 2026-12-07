Looking at T1, I need to commit vendor inputs into the repo under `vendor/`. Let me first examine what's currently available and how build.py references these paths.

<tool_call>
<function=Read>
<parameter=file_path>
/tmp/opencode/build.py
</parameter>
</function>
</tool_call>
<tool_call>
<function=Bash>
<parameter=command>
ls -la /tmp/opencode/vendors/ 2>/dev/null; echo "---FONTS---"; ls -la /tmp/opencode/fonts/ 2>/dev/null; echo "---VENDOR DIR IN REPO?---"; ls -la /tmp/opencode/vendor/ 2>/dev/null || echo "no vendor dir yet"
</parameter>
<parameter=description>
List source vendor dirs and check for existing vendor dir
</parameter>
</function>
</tool_call>