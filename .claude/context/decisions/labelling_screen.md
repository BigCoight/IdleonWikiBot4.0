# The labelling screen: a game table into a repository by clicking

The maintainer's answers of 2026-10-06, taken in the question round of the
labelling screen. Unnumbered: other workers are live.

## What Save writes

- **Python, as today**: the model with one `column()` per labelled column, each
  with its evidence as a `#:` comment, the repository and a test. Not a data
  file turned into a model at import.
  **Why:** `mypy --strict` types every field only on a declared class; the
  TypeScript export, the changelog's `Meta` and the wiki subjects read model
  classes; and one kind of repository serves new and existing tables alike.

## Opening an existing repository

- **The screen edits the field lines only.** It reads the model's fields with
  `ast` and rewrites the source span of each field it changed; everything else
  in the file is kept byte for byte.
- **A hand-written `build()` is shown read-only** and kept as written. The key
  control is live only where `build()` has the generated shape (46 of 424
  repositories on 2026-10-06).
- **A rename** rewrites the field, the repository's own uses of it, the field's
  `bonus_fields.toml` path, and writes `renamed.toml`. Other readers are listed
  in the preview and checked with `mypy` after the save, not rewritten.
  **Why:** a text rewrite of `.desc` in a module that also holds another
  model's `.desc` would be wrong; `mypy` finds every reader exactly.

## Rows never shown

- **Recorded as a condition on a field, with a reason**, declared on the
  repository and applied by the base class: a row whose field holds the value
  is left out, and the reason travels with the condition.
  **Why:** the maintainer's choice over waiting for the rows-the-game-reaches
  task; the reason is data, never a hand list of indices.

## Links to other repositories

- **`column(n, refers="<Repository>")`**: metadata like `asked=True`; the
  exported shape does not change. The export reports each value that is not a
  key of the named repository as a problem.
- **Suggested only from name-keyed repositories** (204 of 376 keyed ones on
  1.22). A small-integer column matches every number-keyed repository at 100%
  (`EvolvingBundles[0]` against `TalentRepo`), so those links are offered by hand
  with their share shown, never suggested.
- An item link also writes the repository's `item_routes.toml` entry, with the
  verdict from a dropdown: an item reference without one is refused.

## Decided without asking (overrule freely)

- **Save is refused while a column is undecided**: each is named, marked
  `asked=True`, or marked not exported.
- **"Who reads this column" is the handlers' `Section[column]` reads** from
  `exported/<label>/logic/_handlers.json`. Where the file is missing the screen
  names the command that writes it (`logic --markdown`, 7 min 22 s on 1.22) and
  does not start it.

# Table shapes and the redesign (2026-10-14)

The maintainer's answers of 2026-10-14, taken in the question round of the
modern-app task. Unnumbered: other workers are live.

## Nested rows

- **Each level's position is a typed field, and the key joins them.**
  `Hints[0][1]` saves as key `"0:1"`, `{world: 0, position: 1, title, text}`.
  **Why:** the wiki filters on a field, never on a parsed key; the joined key is
  the `f"{a}:{b}"` form 23 repositories already use.

## The Evidence box

- **Optional, and called a note.** A column's note is written beside the field
  as a `#:` comment only when filled; Save no longer refuses a column without
  one. Replaces the 2026-10-06 rule that every saved field carries one.
  The column analysis (value counts, type suggestion, links, readers) stays: it
  feeds the suggestion badge.

## Which sections are saved

- **No repository is committed by this task.** The maintainer labels `Hints`
  (the in-game hints; no section is named `HintDesc` on 1.22) in the
  screen. Tests save nested sections into a temporary checkout.

## Screen widths

- **The app is used on a PC only.** No phone layout; no page scrolls sideways
  at 1280 px. The 390 px acceptance is dropped.

## Decided without asking (overrule freely)

- **Presets offered:** flat rows (keyed by position or a column), n-level
  nesting (keyed per level, or flattened and keyed by a column), a dict keyed by
  id, one element of a section (optionally split on a separator: packed
  strings), a flat list cut into fixed-size groups, and parallel lists zipped.
  136 of the 187 table-backed repositories on 1.22 have one of these shapes.
  The rest (joined sections, repeated column groups, named constants, shared
  base classes, custom) stay hand-written: their `build()` reads more than the
  table.
- **A reopened repository's key control is live when its `build()` is exactly
  what the writer generates for some preset**: the levels are read from the
  loops, the build is regenerated, and the texts compared.
- **One stylesheet**, served by the app, replaces the per-template styles.
