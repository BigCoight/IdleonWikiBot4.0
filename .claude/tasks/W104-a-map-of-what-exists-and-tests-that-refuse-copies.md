# Task W104 — A map of what exists, and tests that refuse copies

**Model:** Sonnet 5.5 · **Effort:** high · **Size:** M

GOAL: a worker finds the shared helper for a need by reading one short generated file, and a branch that copies one anyway fails a test that names the helper to use. No worker reads the codebase to learn what exists.

RULES: [`context/decisions/manageable-code.md`](../context/decisions/manageable-code.md), [`standards/merge_review.md`](../standards/merge_review.md). The maintainer, 2026-10-27: workers need a way to know what exists, without reading the whole codebase, so `said()` is not written a 42nd time.

- **The catalogue.** A command (`idleonwikibot library`) writes `docs/library.md`: the public functions and classes of the shared modules (`core/**`, `models/types.py`, `facts/shapes/`, the repository and subject bases, `tests/conftest.py`'s fixtures), grouped by need (game text, numbers, places, parse-tree nodes, pictures and page names, rules, wiki I/O, tests, …), one line each: name, module, the docstring's first sentence. Grouping is drawn from the modules' places, not typed per function. A few hundred lines at most.
- **It cannot drift.** A test regenerates it and fails if `docs/library.md` differs.
- **Banned patterns, each naming its seam.** A test with one table: a pattern (a regex over the package), where it is allowed, and the helper to use instead, in the failure message. Start with `.replace("_", " ")` outside `models/types.py` → `spaced()`, a `'%.10g'` / `.10g` number format → `numbers.figure`, a hand-typed world name → `places.world_names()`, and the pairs W98, W100 and W101 folded. Each later duplicate adds a row.
- **No new identical functions.** `review-measure` as a test: a function whose normalised body equals another's fails, apart from a named exception list that only shrinks (what W101 leaves, ideally none).
- **The same kind of guard for the package's other habits** (measured 2026-10-27), each a test that fails on a new case, with today's cases fixed or in an exception list that only shrinks:
  - no import of another module's private `_name` (113 today): a shared function gets a public name where it belongs;
  - the layers hold: `models` ← `repos` / `facts` ← `subjects` ← `core/cli`, `core/tools`, and inside `core/` the order W106 sets (its cycles listed in the exception list until W106 breaks them) (13 breaks today, e.g. `models/formula.py` importing upward, `repos/misc/event_box_fold.py` importing `core.wiki`, `core/cli` importing subjects);
  - no dead function (about 84 defined and never called, e.g. `_despace`, `call_for`, `states_effect`, `is_craftable`): deleted after a check that nothing reaches them by name;
  - no `Wiki._call` outside the client (22 today): a named client method per kind of call, so pacing, retries and the safety refusals have one door;
  - no `print()` in library code outside commands (28) and no bare `except Exception` (17): a command reports, a library returns or raises.
- **The pointers.** `CLAUDE.md` and each `.claude/rules/*.md` say: before writing a helper, search `docs/library.md`. `standards/merge_review.md` adds the three tests to the gate. The dispatch prompt template names `docs/library.md` in READ for every task.

READ: `idleonwikibot/core/tools/checks/review_measure.py`; `CLAUDE.md`; `.claude/rules/`; `tests/test_file_sizes.py` (the shape of an exception list that only shrinks).

TOUCH: a new command module in `idleonwikibot/core/tools/`, `docs/library.md`, new tests, `CLAUDE.md`, `.claude/rules/*.md`, `.claude/standards/merge_review.md`.

NOT: moving or splitting files (W101); folding the remaining duplicates (W101).

OPEN QUESTIONS: none.

DONE WHEN: `docs/library.md` is generated and tested current; the banned-pattern and identical-function tests pass on `main` and fail on a planted copy (shown in the commit body); the pointers are in place; `.claude/logs/W104.md` is written; the ready message is sent in the form `standards/merge_review.md` gives.
