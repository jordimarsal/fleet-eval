I'll start by examining the key files to understand the existing structure before implementing T4.

<tool_call>
<function=Read>
<parameter=file_path>
src/pages/[lang]/projects/[slug].astro
</parameter>
</function>
</tool_call>
<tool_call>
<function=Bash>
<parameter=command>
ls -la src/components/site/ && echo "---CMD-CODE---" && ls -la src/lib/cmd-code.ts 2>/dev/null || echo "cmd-code.ts does NOT exist yet"
</parameter>
<parameter=description>
List site components and check cmd-code existence
</parameter>
</function>
</tool_call>