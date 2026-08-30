# Coding style

These are not aspirations. They are what the existing 14,800 lines already do, and
new code is expected to match so the codebase reads as one voice.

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
- One model per file, one repository per file. 92 model files and 82 repo files is
  the intended shape, not sprawl.
- Model fields are `snake_case`; the pydantic `alias_generator=to_camel` produces
  the camelCase the exports need. Do not hand-write aliases.
- A repository is `<Thing>Repo`; its model is `<Thing>`.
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

## Types

- `mypy --strict` must pass. It currently does, over 626 files.
- PEP 695 generics: `class Repository[T: Model]`.
- `StrEnum` for anything that reaches TypeScript; `IntEnum` where the game uses
  numbers.
- Prefer `X | None` over `Optional[X]`.
- Annotate every test function `-> None`.

## Tests

- `pytest`, 2,182 tests, all passing. A change that breaks a test is a change that
  needs the test updated **deliberately**, with the expectation change explained --
  not silenced.
- **Bare `pytest` runs every test across every core, in about a minute.** Nothing
  is deselected by default: the command a person forgets to type has to be the one
  that checks everything. Two markers subtract, and only when asked --
  `-m "not archive and not slow"` is the ~15-second development loop.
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
