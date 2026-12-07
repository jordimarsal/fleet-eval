Let me look at the existing test infrastructure and build.py to understand what I'm working with.

<tool_call>
<function=read_file>
<parameter=limit>
100
</parameter>
<parameter=offset>
1
</parameter>
<parameter=path>
tests/build.test.js
</parameter>
</function>
</tool_call>
<tool_call>
<function=read_file>
<parameter=limit>
60
</parameter>
<parameter=offset>
1
</parameter>
<parameter=path>
package.json
</parameter>
</function>
</tool_call>