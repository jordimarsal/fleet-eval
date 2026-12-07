Looking at T7, I need to write static/web tests asserting summary element ids, em-dash fallbacks, and per-poll refresh hook. Let me examine the existing web files and test conventions first.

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
<tool_call>
<function=Read>
<parameter=file_path>
web/app.js
</parameter>
</function>
</tool_call>