I'll start by examining the existing code to understand what's available before writing the tests.

<tool_call>
<function=Bash>
<parameter=command>
ls -la src/seekandemploy/staleness.py 2>/dev/null && echo "---EXISTS---" || echo "---MISSING---"; ls -la tests/test_staleness.py 2>/dev/null && echo "---TEST EXISTS---" || echo "---TEST MISSING---"
</parameter>
<parameter=description>
Check if staleness module and test file exist
</parameter>
</function>
</tool_call>
<tool_call>
<function=Read>
<parameter=file_path>
src/seekandemploy/repository.py
</parameter>
</function>
</tool_call>