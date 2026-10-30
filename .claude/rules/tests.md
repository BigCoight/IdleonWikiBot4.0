---
paths:
  - "tests/**"
---

# Tests: invariants on every build, exact values in cuts

**Seam:** `tests/conftest.py` fixtures: `cut` and `cut_build` / `cut_source` for the build a module's values were cut from (`tests/cuts.py`; re-cut with `pytest <module> --cut-fixtures`), `newest` for an invariant on the newest extracted build, `tmp_build` for a throwaway build, `tests/pages.py` `page_of` for a subject's page.

**Before writing a helper:** search `docs/library.md` (every shared function by need). A copy of one fails `tests/test_banned_patterns.py`, `tests/test_identical_functions.py` or `tests/test_package_habits.py`, each naming the helper to use.

**Check:** `python -m idleonwikibot check` runs the test files that import a changed module (the import graph), never a grep across the repository for tests; in the background while the next piece is worked on, never after each small edit (`-n auto` only for many files); a fresh worktree has no `generated/`, so about nine failures there are missing data, not the change.

- No test names a build number; no expected value follows a patch.
- A fixture is written once in `conftest.py`, not per file.
- `tests/test_file_sizes.py` keeps every Python file under 400 lines; a split removes its row.

- Markers: `guard` is a static check of the code (the guard suite, about 13 s: every whole-package scan is `core/tools/checks/scan.py`, once per run); `archive` runs a whole build's repositories or an archived capture; `slow` parses a real bundle; `bonus_index` builds the bonus index over a cut (about 30 s a file). A guard test that needs a build is not a guard.
- A `__main__` module is never imported by a test: it runs its command.
- **Every expression typed.** Beyond `strict`, mypy with `Any` refused (`--disallow-any-expr`, `-explicit`, `-decorated`, `-unimported`) runs on the staged files at every commit and on the whole package in the `guards` workflow (`core/tools/checks/any_types.py`); each file's count in `tests/any_type_cases.toml` only falls, and a new file holds none.
- **What Pylance sees.** basedpyright in strict mode (`[tool.basedpyright]` in `pyproject.toml`, the configuration Pylance reads) runs on the staged files at every commit, in `check` and on the whole package in the `guards` workflow (`core/tools/checks/pyright_types.py`); each file's count per rule in `tests/pyright_cases.toml` only falls, and a new file holds none.
