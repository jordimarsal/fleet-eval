I'll examine the existing spec artifacts and progress records to understand the conventions before closing out T11.

<tool_call>
<function=Bash>
<parameter=command>
ls -la harness/specs/apply-list-stale/ 2>/dev/null && echo "---EXISTS---" || echo "---MISSING---"
</parameter>
<parameter=description>
Check if apply-list-stale spec directory exists
</parameter>
</function>
</tool_call>
<tool_call>
<function=Bash>
<parameter=command>
cat harness/tools/check-traceability.py 2>/dev/null | head -80; echo "====VALIDATE===="; cat harness/tools/validate-feature-list.py 2>/dev/null | head -60
</parameter>
<parameter=description>
Read traceability and feature list validation tools
</parameter>
</function>
</tool_call>