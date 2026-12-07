Looking at T6, I need to add an unavailable-value rendering helper so any null/missing value shows `—` in the top bar. Let me examine the current state of the relevant files first.

<tool_call>
<function=Read>
<parameter=file_path>
web/app.js
</parameter>
</function>
</tool_call>
<tool_call>
<function=Read>
<parameter=file_path>
web/index.html
</parameter>
</function>
</tool_call>
<tool_call>
<function=Read>
<parameter=file_path>
tests/test_web_static.py
</parameter>
</function>
</tool_call>