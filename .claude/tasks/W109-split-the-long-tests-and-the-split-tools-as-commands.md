# Task W109 — Fast tests, the long ones split, and the split tools as commands

**Model:** Sonnet 5.5 · **Effort:** high · **Size:** L

GOAL: tests fast enough to run without thinking about them, and independent of the game wherever the code under test is; no test file over 400 lines, and splitting a file or a class is a command with tests, not a scratch script. W101's follow-up, as its session asked.

RULES: [`standards/merge_review.md`](../standards/merge_review.md) (including "How a worker tests"); [`context/decisions/area-system-layout.md`](../context/decisions/area-system-layout.md); the rules of `.claude/rules/tests.md`.

- **Fast tests first** (the maintainer, 2026-10-28: the cleanup took two days of workers waiting on tests). Measured at filing: one 0.01 s test file took 10 s under the old `-n auto` default (fixed on main: in-process by default); the guard suite takes about 45 s, of which `test_banned_patterns` scans the whole package twice (10.5 s per test) and `test_file_sizes` four times (3.5 to 8.9 s each). Targets, measured before and after with `--durations`:
  - **The guard suite under 15 s**: each whole-package scan (parse, sizes, banned patterns, identical functions, habits) done once per session and shared (a session fixture or a cached scan in `core/tools/checks/`), not once per test.
  - **A typical change's touched tests under 10 s**: the 50 slowest tests named, and each slow one either made fast or marked (`slow`, `archive`) with why.
  - **Game-independent where the code is**: a test of a reader, rule, model or subject runs on a cut or a small fixture kept with the test (`tests/conftest.py` `cut`, `tmp_build`), never on `generated/` or the installed bundle; a test that truly needs a whole build is marked, and a worktree with no `generated/` runs every unmarked test green.
  - `tests/conftest.py` and `tests/cuts.py` import lazily: collecting one file pays for nothing it does not use.
  - `docs/guide.md` and `rules/tests.md` state the timings and which marker means what.
- **The split tools first, as library commands with tests** (`core/tools/`): `split2.py` (move definitions to a sibling module, publish the names that cross, add the sibling imports) and `mixin_decl.py` (a mixin's `TYPE_CHECKING` declarations of its host), from `.claude/handoff/W101-tools/`, plus the importer rewrite `split.py`, `class_split.py`, `move_names.py` and `dedupe.py` carry. Each becomes one command (or one `split` command with modes), documented in `docs/commands.md`; the scratch folder is deleted once nothing needs it.
- **L6: the 22 test files over 400 lines** in `tests/test_file_sizes.py`, each split by what its parts test, each row leaving the list: `test_archive_inputs` 1425, `test_logic` 1361, `test_wiki_upload` 1282, `test_item_source_repo` 1006, `test_simplify` 965, `test_diffs` 902, `test_changelog_pages` 900, `test_changelog_hiding` 876, `test_sprites` 854, `test_app_views` 844, `test_questions` 617, `test_bonuses` 581, `test_save_slots` 573, `test_rederive_is_asked_for` 538, `test_cli` 517, `test_scene_code` 467, `test_enemy_group` 445, `test_archive` 441, `test_cost_formula` 429, `test_layout` 423, `test_wiki_changed_only` 410, `conftest` 410. A split test module runs the same tests (count them before and after); a fixture used by more than one file moves to `conftest.py`.
- **L4, the long functions in `tests/`**: split with the files.
- The other long functions go where their layer is rebuilt: subjects, repositories and models in W102, facts in W107, `core/` in W106. Each of those briefs names them.

READ: `docs/library.md`; `.claude/handoff/W101-tools/`; `tests/test_file_sizes.py`; `tests/conftest.py`.

TOUCH: `idleonwikibot/core/tools/`, `idleonwikibot/core/cli/` (the command), `tests/**`, `docs/`.

NOT: package code beyond the tools (W102, W106, W107).

OPEN QUESTIONS: none.

DONE WHEN: the guard suite and a typical touched-test run meet their targets, shown with `--durations` before and after; every unmarked test passes in a worktree without `generated/`; the split commands exist with tests and docs; no test file is on the size list; the test count is unchanged; `.claude/logs/W109.md` is written; the ready message is sent in the form `standards/merge_review.md` gives.
