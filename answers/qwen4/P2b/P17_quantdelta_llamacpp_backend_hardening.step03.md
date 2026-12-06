Looking at T3, I need to understand what's required for manifest sha256 caching and per-call fingerprint resolution. Let me examine the current state of the relevant files.

<tool_call>
<function=read_file>
<parameter=path>
src/quantdelta/backends/llamacpp/backend.py
</parameter>
</function>
</tool_call>
<tool_call>
<function=read_file>
<parameter=path>
src/quantdelta/backends/llamacpp/manifest.py
</parameter>
</function>
</tool_call>
<tool_call>
<function=read_file>
<parameter=path>
tests/unit/backends/llamacpp/test_manifest.py
</parameter>
</function>
</tool_call>