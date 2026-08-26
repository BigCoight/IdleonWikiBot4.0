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

The codebase's comments explain **why**, and specifically why *this* rather than the
obvious alternative. Match that. A comment that restates the code is noise; a
comment that records a rejected option is worth its lines.

Good examples already in the tree, quoted as the target register:

```python
#: A name the compiler invented. These are reshuffled on every build -- the same
#: temporary is `A` in one and `R` in the next -- so comparing them reports half
#: the rules as changed and hides the few that are.
```

```python
# `render()` is the model's wikitext, which for some models is every field laid
# out end to end. A model that carries a display name means it.
```

Rules:

- Module docstrings say what the module is for and what problem it solves, in prose.
  Several are three or four paragraphs. That is fine and wanted.
- `Raises:` sections are documented wherever a caller could reasonably be surprised.
- Use `#:` for attribute documentation on dataclass and model fields.
- Write `--` for an em dash. The codebase is consistent about this.
- British-ish plain English. No exclamation marks, no "simply", no "just".

## Types

- `mypy --strict` must pass. It currently does, over 207 files.
- PEP 695 generics: `class Repository[T: Model]`.
- `StrEnum` for anything that reaches TypeScript; `IntEnum` where the game uses
  numbers.
- Prefer `X | None` over `Optional[X]`.
- Annotate every test function `-> None`.

## Tests

- `pytest`, 321 tests, all passing. A change that breaks a test is a change that
  needs the test updated **deliberately**, with the expectation change explained --
  not silenced.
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
`overrides/asset_families.toml` for the standard to match.

## What not to do

- No regular expressions against JavaScript source. The bundle is parsed with
  tree-sitter. Regex over *text we generated ourselves* (markdown, rewritten
  formulas) is fine.
- No new dependencies without asking. The current set is deliberately small.
- No `except Exception: pass`. If a failure is genuinely tolerable, catch the
  specific type and record it.
- Do not widen a model's fields to make a row fit. Find out what the row means.
