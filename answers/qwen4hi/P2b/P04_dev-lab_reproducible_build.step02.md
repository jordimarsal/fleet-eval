Looking at T2, I need to repoint `VENDORS` and `FONTS_SRC` in `build.py` from `/tmp/opencode/*` to in-repo paths under `vendor/`. Let me first examine how these variables are actually used in the build script before changing them.

<tool_call>
<function=Read>
<parameter=file_path>
/home/user/build.py
</parameter>
</function>
</tool_call>