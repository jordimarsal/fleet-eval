I'll read the current state of the key files to understand what's been implemented and what T4 requires.

<tool_call>
<function=Read>
<parameter=file_path>
src/quantdelta/backends/llamacpp/backend.py
</parameter>
</function>
</tool_call>
<tool_call>
<function=Read>
<parameter=file_path>
src/quantdelta/backends/llamacpp/manifest.py
</parameter>
</function>
</tool_call>
<tool_call>
<function=Read>
<parameter=file_path>
tests/unit/backends/llamacpp/test_concurrency.py
</parameter>
</function>
</tool_call>