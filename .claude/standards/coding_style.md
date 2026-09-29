# Coding style

These are not aspirations. They are what the existing code already does, and new
code is expected to match so the codebase reads as one voice.

**Re-measured 2026-08-31 at 4.49.0**, which is what a standard has to be if it is
going to be checked against anything. The package is **596 files and 62,799
lines**, `tests/` another **87 and 20,562**. Where a figure below has a date, it
is measured on that date and not carried forward from an earlier one.

## The pillar

**Fail loudly, fail fast.** This is the project's stated first principle and it
outranks convenience everywhere.

- A section that cannot be evaluated is recorded as `failed` with the reason, not
  skipped.
- A model that cannot be built from a row raises; the repository catches it,
  records a `version.problem(...)`, and moves on — so one bad row does not lose the
  other 400, but nobody can pretend it was fine.
- Never emit a plausible-looking value in place of a real one. `any` in TypeScript,
  a `None` that reads as zero, a guessed name — all of these are worse than an
  error, because they look like answers.
- `raise` in strict mode, `warn` otherwise. `Version(strict=True)` is the switch.

## Naming and layout

- `snake_case` modules, one module per concept. `models/world4/meal.py`,
  `repos/world4/meal_repo.py`.
- One model per file, one repository per file. **197 model files and 173 repo
  files** is the intended shape, not sprawl.
- Model fields are `snake_case`; the pydantic `alias_generator=to_camel` produces
  the camelCase the exports need. Do not hand-write aliases.
- A repository is `<System><Thing>Repo`, the system in the player's word
  (`SpelunkingUpgradeRepo`, `AlchemyBubbleRepo`); its model is `<System><Thing>`.
  A field is named for what the game does with its column, never `x<n>`.
- Constants that encode a column layout are named and module-level:
  `NAME, BONUS, CURSE, X1, X2 = range(5)`. Never index a row with a bare literal in
  the middle of an expression.

## Comments and docstrings

A docstring answers **what this does, what it guarantees, and what it refuses**.
Present tense, about the code as it is. **A reader who has never seen this
project's history must be able to read the module and use it correctly**, which
is the test the rest of this section serves.

State:

- what it does, and the constraint a caller must respect;
- what it guarantees, and what it refuses to do rather than guess;
- **the wrong answer that is still tempting today, as a rule.** *"`PatchNotesInfo`
  is a historical list, not updated per patch, and is not the source"* stops the
  next reader spending a day on it. That is specification, not history, and it is
  the most valuable line in the file.

Do not state:

- who asked for it, or when;
- a decision or task number;
- what the code used to do, or what a previous version of this project got wrong;
- what was rejected, unless the rejected option is what a reader would reach for
  now -- and then it is written as the rule above, not as the story of rejecting it.

**The rule that still binds stays; the story of how it was found goes.**
`.claude/context/decisions/` is where a decision's rule, reasoning and measurement
live, and the code does not cite it: a citation is a second place to look that
tells the reader nothing on its own. **A fact that exists only in a docstring is
moved there before the docstring loses it.**

Good examples already in the tree, quoted as the target register:

```python
#: A name the compiler invented. These are reshuffled on every build -- the same
#: temporary is `A` in one and `R` in the next -- so comparing them reports half
#: the rules as changed and hides the few that are.
```

```python
# Matched by the shape `_v<major>.<minor>`, never by row position: the row moves
# between builds.
```

Rules:

- Module docstrings say what the module is for and what problem it solves, in prose.
  Several are three or four paragraphs. **Formal is the target, not short** -- a
  module that does something subtle keeps its paragraph, written as specification.
- `Args:` / `Returns:` / `Raises:` blocks are the interface and always stay.
  `Raises:` is documented wherever a caller could reasonably be surprised.
- Use `#:` for attribute documentation on dataclass and model fields.
- **A comment on a test saying what would go wrong if the assertion changed is a
  live constraint, not history**, and stays.
- **`overrides/*.toml` headers are written for a person editing the file by hand**
  and keep whatever that person needs, evidence and dates included.
- Write `--` for an em dash. The codebase is consistent about this.
- British-ish plain English. No exclamation marks, no "simply", no "just".

## Length and depth

**Measured 2026-08-31 over the package.** Both numbers are counted a particular
way, and the way is the point: a cap measured wrongly moves code for nothing.

- **Function length is counted in lines of code** -- the docstring and the blank
  lines are not part of it. Counting them punishes the docstring rules above,
  and it produces answers nobody should act on: `sprites/animate.py:split` is 59
  lines and **11 of code**, under a 45-line docstring that is the most useful
  thing in the file. **60 functions of 2,285 exceed 40 lines of code (2.6%)**;
  counting the docstring instead gives 142, and the difference is 82 functions
  that are documented rather than long.
- **Depth is counted with `elif` chains flattened.** In Python's syntax tree an
  `elif` is an `if` inside the previous `else`, so a twelve-way dispatch chain
  measures twelve deep while being flat to a reader. `app/server.py:_route` is
  exactly that and measures **13 naively and 1 in fact**. Counted properly,
  **29 functions nest four or more deep and nothing in the tree reaches six**;
  23 of the 29 are 10-27 line methods in `repos/` whose nesting is a loop over
  rows containing a loop over columns, which is the shape the game's data has.

**Over the cap is allowed, and the reason is stated.** Six kinds account for
every one of the 60, and a function of one of these kinds does not repeat the
reason in its own docstring:

| Kind | Why the length is the clearest form |
| --- | --- |
| **argparse builders** -- `add_parser`, `_add_capture` | One block per flag, four lines each because the help text is a sentence. The function is exactly as long as the command has options, and half a command's interface in another function is worse. |
| **grammar dispatch** -- `logic/rewrite*.py`, `extract/evaluate.py` | One method per syntax node. Long because the grammar is. |
| **pipelines** -- `run_update`, `capture`, `release`, `cli/*.py:run`, `sweep.py:_one` | A named sequence of stages against one thing, where the order *is* the specification and a reader is there to see it start to finish. |
| **repository `build` methods** | One loop over the game's rows with a branch per column layout the section has. The shape is the data's, and a reader checks it against the section side by side. |
| **single-table renderers** -- most `render`, `markdown`, `_preamble` | A document with one heading and one table. There is no internal boundary to name, so extracting anything makes a helper called once, ten lines above its only caller. |
| **multi-section documents** -- `store/sprites.py:write_report` | *Not* exempt. Where the page has headings, each section is a function and the top-level function is the page's order. This is the one kind that gets split. |

**A function outside those six that exceeds the cap says why, in its own
docstring**, in the register decision 106 set on `run_update`: what would be
hidden by splitting it, not that it is long.

**Do not split to move the number.** A helper called once, ten lines above its
only caller, with no name of its own, has made the file longer and the reader's
job harder. The test is whether the extracted part has a name -- and a block
with a comment saying what it does usually does, in which case the comment is
the name and can go.

**Files: 400 lines.** Where a file is over it and its functions are not, the
file is what wants splitting and the split follows what the file already groups.

## Types

- `mypy --strict` must pass. It currently does, over **683 source files** --
  the package and `tests/` together.
- PEP 695 generics: `class Repository[T: Model]`.
- `StrEnum` for anything that reaches TypeScript; `IntEnum` where the game uses
  numbers.
- Prefer `X | None` over `Optional[X]`.
- Annotate every test function `-> None`.

## Tests

- `pytest`, **2,409 tests**, all passing. A change that breaks a test is a change
  that needs the test updated **deliberately**, with the expectation change
  explained -- not silenced.
- **Bare `pytest` runs every test across every core, in 41 seconds.** Nothing
  is deselected by default: the command a person forgets to type has to be the one
  that checks everything. Two markers subtract, and only when asked --
  `-m "not archive and not slow"` is **2,336 of the 2,409 in 16 seconds**, the
  development loop.
  - `slow` needs the installed game's bundle.
  - `archive` runs over every capture the archive holds, so its cost grows with
    the archive rather than with the code.
  - **Neither means "I did not want to wait."** A marker that means that is
    worthless within a month.
- **Speed comes from how often a check runs and how much data it reads, never
  from what it asserts.** Reading the same bytes forty-four times is waste and
  goes; a check that stops testing the thing is not a speed-up.
- Tests read as statements about behaviour, not about implementation:
  `test_compiler_renames_are_not_reported_as_changes`, not `test_normalise`.
- A test that pins a subtle decision carries a comment saying what would go wrong
  without it. Example:

```python
def test_rows_are_matched_by_key_not_position() -> None:
    # The game inserts rows mid-array. Matching positionally would call every
    # later row changed, which buries the one that really is.
```

- Fixtures are small literal bundles or dicts in the test file, not files on disk,
  except where a real extracted version is genuinely the subject.
- Do not compute expected values with the same code under test.

## Tooling

- `ruff check .` clean; line length 90.
- `mypy` clean over `idleonwikibot` and `tests`, which since decision 102 is the
  whole tree. A new subpackage under `idleonwikibot/` is covered automatically;
  a new *top-level* directory of Python is not, and must be added to
  `pyproject.toml`'s `files` list or it silently escapes type checking.
- Run all three before declaring anything done:

```bash
.venv/Scripts/python.exe -m pytest -q && .venv/Scripts/python.exe -m ruff check . && .venv/Scripts/python.exe -m mypy
```

## Hand-maintained data

Anything a human works out by hand goes in `overrides/*.toml`, never in Python.
Each override file opens with a comment explaining what it is for, how to add an
entry, and — critically — what evidence a new entry needs. See
`overrides/names/asset_families.toml` for the standard to match.

## What not to do

- No regular expressions against JavaScript source. The bundle is parsed with
  tree-sitter. Regex over *text we generated ourselves* (markdown, rewritten
  formulas) is fine.
- No new dependencies without asking. The current set is deliberately small.
- No `except Exception: pass`. If a failure is genuinely tolerable, catch the
  specific type and record it.
- Do not widen a model's fields to make a row fit. Find out what the row means.
