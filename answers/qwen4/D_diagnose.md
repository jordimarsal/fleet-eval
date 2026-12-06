## Root Cause

`_debrief_sink()` uses `project.feature_list.project.name` (always `"demo"` across all tests) as the directory name under a shared `BW_DEBRIEF_ROOT`, so when multiple tests run in the same process they collide on the same artifact path; the first test to finish writes a `result:` line, and subsequent tests resume that file via `_resume()`, which sets `_finished = True`, causing every later `step()` call to raise `"episode already finished"`.

## Minimal Fix

In **`cli.py::_debrief_sink`**, make the per-project subdirectory unique by incorporating something test-isolation-aware — the simplest correct change is to include the project's own root path hash or the exec timestamp in the base lookup scope. However, the *smallest* targeted fix is in **`debrief_log.py::find_open_episode`**: it should only consider episodes whose header matches the current invocation context (e.g., matching `run_id` prefix or creation time within the current session), **or** more precisely, the real bug is that `exec_id` granularity is only minutes (`%H%MZ`). Two tests running within the same minute produce the same `exec_id`, hitting the same path.

The minimal one-line fix: **change the `exec_id` format string in `_debrief_sink` from `%Y%m%dT%H%MZ` to `%Y%m%dT%H%M%S%fZ`** (adding seconds + microseconds) so concurrent/sequential invocations never collide on the same directory. This eliminates the shared-path collision without altering any other logic.