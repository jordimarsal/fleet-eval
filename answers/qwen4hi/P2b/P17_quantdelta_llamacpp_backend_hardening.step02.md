Looking at T2, I need to fix memory recognition to use only `_bytes` suffix with finiteness guard. Let me examine the current backend.py implementation first.

<tool_call>
<function=read_file>
<parameter=path>
src/quantdelta/backends/llamacpp/backend.py
</parameter>
</function>
</tool_call>