---
paths:
  - "tests/**"
---

# Tests: invariants on every build, exact values in cuts

**Seam:** `tests/conftest.py` fixtures: `cut` and `cut_build` / `cut_source` for the build a module's values were cut from (`tests/cuts.py`; re-cut with `pytest <module> --cut-fixtures`), `newest` for an invariant on the newest extracted build, `tmp_build` for a throwaway build, `tests/pages.py` `page_of` for a subject's page.

**Before writing a helper:** search `docs/library.md` (every shared function by need). A copy of one fails `tests/test_banned_patterns.py`, `tests/test_identical_functions.py` or `tests/test_package_habits.py`, each naming the helper to use.

**Check:** run the touched test files only, in the background while the next piece is worked on, never after each small edit (`-n auto` only for many files); a fresh worktree has no `generated/`, so about nine failures there are missing data, not the change.

- No test names a build number; no expected value follows a patch.
- A fixture is written once in `conftest.py`, not per file.
- `tests/test_file_sizes.py` keeps every Python file under 400 lines; a split removes its row.
