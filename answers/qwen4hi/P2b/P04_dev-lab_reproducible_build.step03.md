Looking at T3, I need to add a `BuildError` exception class and a `main()` guard so failures print one clean line to stderr and exit 1 without a traceback. Let me first examine the full current state of `build.py`.

<tool_call>
<function=Read>
<parameter=file_path>
/home/user/build.py
</parameter>
</function>
</tool_call>