# Task 23: Label a game table into a repository by clicking

**Model:** Opus · **Effort:** `medium` · **Size:** L · **Depends on:** Task 21 ·
**Touches:** `core/app/` (a labelling screen), `core/tools/` (the `new-repo`
writer), `overrides/names/` (written by the screen), `tests/`

Part 3 of the maintainability series (21–25), scoped by the maintainer on
2026-10-06.

## What and why

`new-repo <Name> --section <Section>` drafts a model, a repository and a test,
with one `column(n)` per cell and each cell's value beside it. After that,
everything is by hand in files: naming the columns, picking types, keys and
links, and entering the side lists (`renamed.toml`, `bonus_fields.toml`; 24
fields are unclassified today). Task 8 named 56 columns by reading handler code
by hand.

The maintainer asked for repositories made by clicking and labelling (2026-10-06).
A section is already structured data, so this needs no code positions, which
makes it the cheaper of the two screens.

## What to build

A **labelling screen** in the app, opened from `/data` or from Task 22's "Not
yet read: tables":

1. **The section as a grid.** Below each column: its distinct values and their
   counts.
2. **Click a header to name the column and pick its type.**
   - Types are **suggested with their evidence** ("all 412 values are 0 or 1")
     and never chosen silently. The how-to doc's warning stands: a guessed type
     once recorded a crafting level of −1 for 82 items.
   - A column nothing settles is marked `asked=True` and goes to the developer
     question list.
3. **"Who reads this column?"** beside each header: Task 11's handler export
   links to the code that reads it.
4. **Links found automatically.** "94% of values are item ids" lets you mark it
   as an item reference, checked against `ItemRepo` at export. Do the same for
   monsters, maps and other repositories' keys.
5. **Rows:**
   - choose the key column;
   - mark a row never shown, with its reason. This is Task 15's rule made visible:
     the reason is recorded as data, never as a hand list of indices.
6. **Preview** the exported JSON and TypeScript, and the wiki JSON if a subject
   reads it.
7. **Save** writes, through Task 21's declarations:
   - the model, the repository and a test;
   - the `renamed.toml` entry for any rename;
   - the field's `bonus_fields.toml` classification, from a dropdown per column;
   - a change note.

   **Editing an existing repository** opens it in the same screen, already
   labelled. The screen keeps whatever is hand-written in the repository's
   `build()`; it says so, and changes only what it generated.

## Questions for the round

- Does the screen write Python (the declaration) or a data file the builder
  reads? Show both for one repository.
- How is an existing hand-written repository opened safely? Show one with a
  custom `build()`.

## Acceptance

- One new 1.22 section labelled end to end in the screen, producing a repository
  whose files pass the touched tests, `ruff` and `mypy`.
- One existing repository reopened, a column renamed, and `renamed.toml` written,
  with the export changing only by the rename.
- Type suggestions show evidence and are never applied without a click.
- The touched tests, `ruff`, and `mypy --strict` on what you touch.
