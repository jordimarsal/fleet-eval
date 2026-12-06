Looking at T2, I need to add a `GET /api/system` endpoint to the FastAPI app that returns `{"free_ram_mb": <int|null>}` using the `free_ram_mb` function from detectors (T1). Let me examine the full api.py first.

<tool_call>
<function=Read>
<parameter=file_path>
src/atalaia/api.py
</parameter>
</function>
</tool_call>
<tool_call>
<function=Grep>
<parameter=pattern>
def free_ram_mb|def parse_mem_usage|_RAM_CACHE
</parameter>
<parameter=path>
src/atalaia/detectors.py
</parameter>
<parameter=output_mode>
content
</parameter>
<parameter=-n>
true
</parameter>
</function>
</tool_call>