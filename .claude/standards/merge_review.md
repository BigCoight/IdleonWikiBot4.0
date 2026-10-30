# Merge review and worker logs

The job is work that stays manageable, not only work that is done. Every branch is reviewed against this list before it merges; a branch that fails goes back to its worker with the findings.

## The review at every merge

Read the diff (`git diff main...<branch>`), not the change note alone.

| Check | Fails when |
| --- | --- |
| **Nothing repeated** | A helper re-implements one the package has: game text through `GameText` (`str(text)` is the readable form, `.raw` the shipped one), never a local `said()` or `replace("_", " ")`; numbers through the number templates; places through `places.toml`. Two new functions in the branch doing one job. |
| **No hand-placed values** | An override row, a typed name or a constant stands where the game holds the value. An override that is needed names what it controls and its evidence, and carries a check against each build. |
| **No unneeded constants** | A literal that the code could read (a count, a list, an index, a label) or that only one caller uses and could take as an argument. Needed constants live in one place per subject, named. |
| **Small files** | A Python file over 400 lines, or a function over about 60. Split by what it does, not by line count. Named exceptions live in one list in the size test. |
| **Placed where it belongs** | A model, repository or subject outside its place (`area/system/`, from `places.toml`). |
| **Docs follow the code** | A command, helper, seam, rule or layout the branch changed is not updated, in the same branch, in `docs/` (`commands.md`, `guide.md`), `CLAUDE.md`, the area rules and the standards; `docs/library.md` not regenerated (`library`). |
| **Subject shape** | A subject outside [the rules as they stand](../context/decisions/subject-pipeline.md): anything but declarations over repositories and display-only `Shown` columns; any pattern in that page's table; a row added to `tests/test_subject_shape.py`'s exception list, or its departure count risen. |
| **The worker's logs** | The two logs below are missing, or name something the branch should have abstracted itself. |

A restructure (a move, a split, a rename) merges alone, proven by identical output: the exported data and the wiki pages for the newest build byte-for-byte the same before and after.

## The gate's tests

They carry the `guard` marker and run with `python -m idleonwikibot guards` (about 45 seconds). `install-hooks` makes git run them, with ruff and mypy on the staged files, before every commit; the `guards` workflow runs them and ruff on every push and pull request. `health` prints every ratchet beside its limit; `tests/test_ratchets.py` fails one that rose or a limit left above its number.

A branch passes `tests/test_library.py` (the catalogue is current), `tests/test_banned_patterns.py` (a pattern with a helper is not written out again), `tests/test_identical_functions.py` (no two functions share a body) and `tests/test_package_habits.py` (no new private import across modules, upward import, dead function, `Wiki._call` outside the client, `print()` in library code or broad `except`). Each lists today's cases in an exception list that only shrinks; a new case is fixed with the helper its failure names, never added to a list.

## How a worker tests

Tests are run for what a change touches, not to be safe, and **never waited on** (the maintainer, 2026-10-28):

- **Tests run in the background.** Start them (`run_in_background`) and go on with the next piece of work; read the result when it comes. A worker never sits idle on a test run, and never re-runs tests after each small edit.
- **Batch changes before testing.** Make the whole piece (a subject, a rule, a split), then test it once. ruff and mypy on the touched files are the per-edit check; they take seconds.
- **Run in this process for a few files** (the default; `-n auto` only for many files): worker start-up costs more than a small file takes.
- **Once per piece of work** (a subject, an area, a restructure), before its commit: the touched test files and `output-compare`, once, in the background.
- **Tests by import only** (the maintainer, 2026-10-31): the tests a change runs are the test files that import a changed module, chosen by `check` from the import graph. Never a grep across the repository to find tests or callers, never test files picked by hand, never the whole suite.
- **Waiting is only for the last thing**: the run before the ready message, or a result the next step truly depends on.
- **Never the full suite**, and no slow, unrelated test re-run after every edit.

## The worker's two logs

Every task writes `.claude/logs/<task>.md` before it reports ready:

```
## Hardcoded
- <value> in <file:line>: why the game or the wiki cannot give it; what would let us drop it

## Likely needed elsewhere
- <function or pattern> in <file>: who else would use it; the shape a shared version takes
```

"None" is an answer; an empty heading is not. The master collects both logs at each merge into `.claude/logs/README.md`, and a repeated entry becomes a cleanup finding.

## The ready message

A worker reports in one message:

```
<task> READY <branch> <head> tested <hash>
Logs: .claude/logs/<task>.md
Health: <output of `health`, before and after>
Duplication: <each place the branch copies a pattern it found, or none>
```

## Keeping it this way

- **No hand plumbing, enforced.** The guard refuses game code in a string, a rule fed by hand, rounding or `""` fallbacks and untyped `getattr` reads outside the machinery (`tests/test_banned_patterns.py`, cases in `banned_pattern_cases.toml`). The commit hook runs the guards on every commit in every worktree; a commit made with `--no-verify`, a row added to any exception list, a count raised in one, a widened allowance or a weakened pattern in `tests/test_banned_patterns.py`, or a listed case that leaves one file and reappears in another (moved, not fixed) fails the merge and the branch goes back. A file a task rebuilds leaves every list it was on.
- **Every list is per file and per kind.** Banned patterns, shortcuts, subject-shape departures, `Any` types (by mypy error code), repeated reasons and sizes are each held per file and per kind, so a file cannot lower one kind by raising another, and one file's fix gives no room to another. `health`'s totals are a summary only.
- **Ratchets only move one way.** The size list, the `Any` counts, the identical-function and private-import exception lists, pending constants, ported formulas and known failures shrink; a branch that grows one fails.
- **`main` is green or its failures are listed** in `tests/KNOWN_FAILURES.md` with cause and fixing task. A worker never re-runs `main` to compare against a listed failure; `known-failures <junit.xml>` names the failures of a full run that the list does not. A new failure on `main` is fixed the same day or becomes the next task.
- **The master's commits pass the same gate.** No direct commit to `main` skips the hook or the guard suite.
- **A health check every ten merges.** The master runs `health`, compares it with the last, and files a review-only task (as W97 was) when a number rose or a new pattern appears in the workers' logs. No milestones: the check is by merge count.
