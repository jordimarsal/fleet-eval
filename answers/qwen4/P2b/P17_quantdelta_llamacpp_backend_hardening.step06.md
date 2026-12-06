Looking at T6, I need to ensure `finish_reason=length` or empty content is recorded as success with `error=None`. Let me examine the current backend implementation first.

<tool_call>
<function=read_file>
<parameter=path>
src/quantdelta/backends/llamacpp/backend.py
</parameter>
</function>
</tool_call>