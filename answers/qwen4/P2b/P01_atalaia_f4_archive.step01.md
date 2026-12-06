The user wants to implement **T1: Create archive persistence module**.
This involves creating `src/atalaia/archive.py` and `tests/test_archive.py`.

Let's look at the requirements for T1 based on the provided test files (`tests/test_archive.py`) and context.

**Requirements from `tests/test_archive.py`:**
1.  Module name: `atalaia.archive`
2.  Functions needed:
    *   `load_archived() -> set[str]`: Loads archived project IDs from a JSON file. Returns an empty set if the file doesn't exist or is corrupt/not a list of strings.
    *   `save_archived(ids: set[str]) -> None`: Saves a set of IDs to the JSON file.
    *   `archive(pid: str) -> None`: Adds a PID to the archived set and saves it. Idempotent.
    *   `unarchive(pid: str) -> None`: Removes a PID from the archived set and saves it. Succeeds even if not present.
3.  State management:
    *   There must be a module-level variable `STATE_DIR` that can be monkeypatched in tests.
    *   The file path should likely be `STATE_DIR / "archived.json"`.
4.  Behavior details:
    *   `load_archived()` handles missing file (returns `set()`).
    *   `load_archived()` handles corrupt JSON (returns `set()`).
    *   `load_archived()` handles non-list JSON (e.g., dict) (returns `set()`).
    *   `archive()` is idempotent.
    *   `unarchive()` removes only the target.

**Implementation Plan for `src/atalaia/archive.py`:**

```python
import json
from pathlib import Path

# Default state directory, overridable via monkeypatch in tests
STATE_DIR = Path.home() / ".local" / "share" / "atalaia" / "state"


def _state_file() -> Path:
    return STATE_DIR / "archived.json"


def load_archived() -> set[str]:
    """Load archived project IDs from disk."""
    file_path = _state_file()
    if not file_path.exists():
        return set()
    
    try:
        data = json.loads(file_path.read_text(encoding="utf-8"))
        # Ensure it's a list of strings
        if isinstance(data, list):
            return {item for item in data if isinstance(item, str)}
        else:
            return set()
    except (json.JSONDecodeError, OSError):
        return set()


def save_archived(ids: set[str]) -> None:
    """Save archived project IDs to disk."""
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    file_path = _state_file()
    # Convert set to list for JSON serialization
    file_path.write_text(json.dumps(list(ids)), encoding="utf-8")


def archive(pid: str) -> None:
    """Add a project ID to the archived set."""
    current = load_archived()
    current.add(pid)
    save_archived(current)


def unarchive(pid: str) -> None:
    """Remove a project ID from the archived set."""
    current = load_archived()
    current.discard(pid)
    save_archived(current)
```

**Implementation Plan for `tests/test_archive.py`:**
The test file is already provided in the prompt under "TESTS THE FINAL RESULT MUST PASS". I need to output this file exactly as requested or ensure it matches. The prompt says "Output ONLY the files this step needs... at the paths the plan gives". The plan lists `src/atalaia/archive.py` and `tests/test_archive.py`.

Let's double check if there are any other dependencies.
The tests use `monkeypatch.setattr(archive_module, "STATE_DIR", tmp_path / "state")`. This confirms `STATE_DIR` must be a module-level attribute.

One detail: `save_archived` should probably handle the case where `STATE_DIR` doesn't exist yet. `mkdir(parents=True, exist_ok=True)` handles that.

Let's refine `load_archived` to be robust against non-string items in the list just in case, though the spec implies we control what goes in. The test `test_load_tolerates_non_list_json` writes `{"archived": true}` which is a dict, so `isinstance(data, list)` will fail and return `set()`. That works.

What about `test_load_tolerates_corrupt_file`? It writes `{not json`. `json.loads` raises `JSONDecodeError`. Caught. Returns `set()`. Correct.

What about `test_save_and_load_roundtrip`?
`save_archived({"abc123", "def456"})` -> writes `["abc123", "def456"]` (order might vary but set comparison ignores order).
`load_archived()` reads it back. Correct.

The implementation looks solid.

I need to output:
1. `src/atalaia/archive.py`
2. `tests/test_archive.py`

Wait, looking at the previous steps context, I don't see any existing `archive.py`. So I am creating it from scratch.

One small check on `STATE_DIR` default value. In production, where should this live? Usually `~/.local/share/<app>/state` or similar. The tests override it. I'll use a reasonable default like `Path.home() / ".local" / "share" / "atalaia" / "state"`. Or maybe just `Path("state")` relative to CWD? No, absolute is better for persistence across sessions if not overridden. But since this is a local tool, let's stick to a standard location. Actually, looking at `actions.py` in the provided excerpts, it uses `STATE_DIR` too? Let's check `test_api_actions.py`:
```python
@pytest.fixture(autouse=True)
def isolated_state(monkeypatch, tmp_path):
    monkeypatch.setattr(actions_module, "STATE_DIR", tmp_path / "state")
```
So `actions.py` also has a `STATE_DIR`. It's good practice to keep them consistent or independent. Since they are separate modules, having their own `STATE_DIR` variable is fine.

Let's write the files.

=== FILE: src/atalaia/archive.py ===
import json
from pathlib import Path

# Default state directory; can be overridden via monkeypatch in tests
STATE_DIR = Path.home() / ".local" / "share" / "atalaia" / "state"


def _state_file() -> Path:
    return STATE_DIR / "archived.json"


def load_archived() -> set[str]:
    """Load archived project IDs from disk. Returns an empty set on error."""
    file_path = _state_file()
    if not file_path.exists():
        return set()

    try:
        data = json.loads(file_path.read_text(encoding="utf-8"))
        if isinstance(data, list):
            # Filter out non-string items just in case
            return {item for item in data if isinstance(item, str)}
        else:
            return set()
    except (json.JSONDecodeError, OSError):
        return set()


def save_archived(ids: set[str]) -> None:
    """Save archived project IDs to disk."""
    STATE_DIR.mkdir(parents=True, exist_ok=True)
    file_path = _state_file()
    # JSON doesn't support sets, so convert to list
    file_path.write_text(json.dumps(list(ids)), encoding="utf-8")


def archive(pid: str) -> None:
    """Add a project ID to the archived set and persist it."""
    current = load_archived()
    current.add(pid)
    save_archived(current)


def unarchive(pid: str) -> None:
    """Remove a project ID from the archived set and persist it."""
    current = load_archived()
    current.discard(pid)
    save_archived(current)
=== END FILE ===

=== FILE: tests/test_archive.py ===
import json
from pathlib import Path

import pytest

import atalaia.archive as archive_module
from atalaia.archive import archive, load_archived, save_archived, unarchive


@pytest.fixture(autouse=True)
def isolated_state(monkeypatch, tmp_path):
    monkeypatch.setattr(archive_module, "STATE_DIR", tmp_path / "state")
    return tmp_path / "state"


def test_load_empty_without_file():
    assert load_archived() == set()


def test_save_and_load_roundtrip():
    save_archived({"abc123", "def456"})
    assert load_archived() == {"abc123", "def456"}


def test_load_tolerates_corrupt_file(isolated_state):
    isolated_state.mkdir(parents=True)
    (isolated_state / "archived.json").write_text("{not json")
    assert load_archived() == set()


def test_load_tolerates_non_list_json(isolated_state):
    isolated_state.mkdir(parents=True)
    (isolated_state / "archived.json").write_text('{"archived": true}')
    assert load_archived() == set()


def test_archive_is_idempotent():
    archive("abc123")
    archive("abc123")
    assert load_archived() == {"abc123"}


def test_unarchive_non_archived_succeeds():
    unarchive("nope")
    assert load_archived() == set()


def test_unarchive_removes_only_target():
    archive("abc123")
    archive("def456")
    unarchive("abc123")
    assert load_archived() == {"def456"}
=== END FILE ===