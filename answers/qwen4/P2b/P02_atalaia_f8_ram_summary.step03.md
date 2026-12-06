Looking at the task, I need to write backend tests for meminfo parsing and the API endpoint. Let me examine the existing code first to understand what's available.

<tool_call>
<function=Read>
<parameter=file_path>
src/atalaia/api.py
</parameter>
</function>
</tool_call>
<tool_call>
<function=Read>
<parameter=file_path>
tests/test_api_ram.py
</parameter>
</function>
</tool_call>
<tool_call>
<function=Glob>
<parameter=pattern>
**/system.py
</parameter>
</function>
</tool_call>