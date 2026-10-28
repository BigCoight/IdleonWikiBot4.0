# Task W112 — Fast tests, independent of the game

**Model:** Sonnet 5.5 · **Effort:** high · **Size:** M

GOAL: tests fast enough to run without thinking about them, and independent of the game wherever the code under test is. The maintainer, 2026-10-28: the cleanup took two days of workers waiting on tests.

RULES: [`standards/merge_review.md`](../standards/merge_review.md) ("How a worker tests": never wait on tests); `.claude/rules/tests.md`.

Measured at filing (main ca22119cc, 24 cores, Windows):

- One 0.01 s test file took 10 s under the old `-n auto` default and 3 s in-process; main now runs in-process by default. The 3 s left is start-up and collection: find what it pays for.
- The guard suite (`python -m idleonwikibot guards`) takes about 45 s. `test_banned_patterns` scans the whole package in two tests (10.5 s each); `test_file_sizes` in four (3.5 to 8.9 s each); `test_identical_functions`, `test_package_habits` and `test_library` likewise.

Targets, each measured with `--durations` before and after:

- **The guard suite under 15 s.** Each whole-package scan (the parse, sizes, banned patterns, identical functions, habits, library) done once per session and shared by every guard test (a cached scan in `core/tools/checks/`, keyed on the files' contents, or a session fixture), never once per test. `health` reads the same scan.
- **A typical change's touched tests under 10 s.** The 50 slowest tests named in the report; each made fast, or marked (`slow`, `archive`) with why.
- **Start-up and collection.** `tests/conftest.py` and `tests/cuts.py` import lazily; collecting one file pays for nothing it does not use. Measure `pytest --co` on one file before and after.
- **Independent of the game, outside subjects.** A test of a fact, rule, model, repository or core module runs on a cut or a small fixture kept with the test (`cut`, `cut_build`, `tmp_build`), never on `generated/` or the installed bundle; one that truly needs a whole build is marked. Every unmarked test of those layers passes in a fresh worktree with no `generated/`. **Subject tests are W102's** (each subject it rebuilds gets its fixtures); leave them.
- `docs/guide.md` and `rules/tests.md` state the timings and what each marker means.

READ: `pytest.ini`; `tests/conftest.py`, `tests/cuts.py`; `idleonwikibot/core/tools/precommit.py`; `idleonwikibot/core/tools/checks/` (`health.py`, `review_measure`, the scanners the guard tests call); `tests/KNOWN_FAILURES.md`.

TOUCH: `tests/conftest.py`, `tests/cuts.py`, the guard tests, the non-subject tests that read `generated/`, `idleonwikibot/core/tools/checks/`, `pytest.ini`, `docs/`.

NOT: subject tests and subjects (W102); facts' code (W111; their tests only where a fixture replaces `generated/`); splitting long test files (W109, after W102).

OPEN QUESTIONS: none.

DONE WHEN: the guard suite and a typical touched-test run meet their targets, shown with `--durations` before and after; every unmarked non-subject test passes in a worktree without `generated/`; the test count is unchanged; `.claude/logs/W112.md` is written; the ready message is sent in the form `standards/merge_review.md` gives.
