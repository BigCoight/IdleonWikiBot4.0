# Task W108 — Guards that run themselves, so the code never slides back

**Model:** Sonnet 5.5 · **Effort:** high · **Size:** M

GOAL: every guard W104 and the cleanup add runs on its own, on every commit and every push, so a regression is stopped by a machine, not noticed by a person; and the codebase's health is one command whose numbers only move one way.

RULES: [`context/decisions/manageable-code.md`](../context/decisions/manageable-code.md), [`standards/merge_review.md`](../standards/merge_review.md). The maintainer, 2026-10-27: "We have to make sure that our codebase never gets this bad again."

- **One fast guard suite.** A pytest marker (`guard`) on every static check that needs no generated data: file and function sizes, banned patterns, identical functions, private imports, the layer order, dead code, the `Any` ratchet, `docs/library.md` current, override headers, the constants guard. It runs in under a minute.
- **A pre-commit hook** (`.pre-commit-config.yaml` or a git hook the repository installs with one command) running ruff, mypy on the changed files and the guard suite. A commit that breaks a guard is refused locally, the master's own commits included.
- **GitHub Actions on every push and pull request**: the guard suite and ruff on the whole package. A red check on `main` is visible on the repository; a contributor's pull request (as #11 was) is checked before it is merged.
- **A `health` command** printing the numbers the ratchets hold (files over 400 lines, long functions, `Any` per layer, identical-function groups, private imports, layer breaks, pending constants, ported formulas, hand-written fact readers, known failures on `main`), each with its limit. `standards/merge_review.md` asks for its output in every ready message, before and after.
- **`main` is green or its failures are listed.** `tests/KNOWN_FAILURES.md` (written by hand on 2026-10-27 from one full run: 491 failures, 401 of them stale facts history; read it first) becomes generated from one full run; the 15 failures whose cause is not yet read are read and fixed or assigned; the facts-invariant guard tells stale data ("run facts-history") from a code fault. It lists each failing test with its cause and the task that fixes it; a test on the list is not re-run on `main` by a worker to compare. The list only shrinks: a new failure on `main` is fixed the same day or becomes the next task.

- **`facts-history` fingerprints the code it read at the start of the run**, so a merge landing mid-run (W101's did, leaving 272 stale records) cannot leave its history stale; a run that sees the code change under it says so.

READ: `tests/conftest.py`; `.github/workflows/tournament-record.yml` (the existing workflow); `docs/library.md`; W104's guard tests.

TOUCH: `tests/**` (markers), `.github/workflows/`, the hook config, `idleonwikibot/core/cli/` (the `health` command), `docs/`, `.claude/standards/merge_review.md`.

NOT: fixing the failures themselves (each goes to its task).

OPEN QUESTIONS: none.

DONE WHEN: the guard suite runs in under a minute; the hook refuses a planted breach (shown in the commit body); the workflow is green on `main` and red on a planted breach on a branch; `health` prints every number with its limit; `tests/KNOWN_FAILURES.md` is generated and the gate points at it; docs updated; `.claude/logs/W108.md` written; the ready message sent in the form `standards/merge_review.md` gives.
