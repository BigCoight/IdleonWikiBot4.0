# Task W65 — A table calculator in GameTable: a box that drives its own cells

**Model:** Sonnet 5.5 · **Size:** M · **Touches:** `Module:GameTable` (`T.atLevel`, a new column kind), the Python column builders (`col.formula`) and `AtLevel`, `core/wiki/cost_formula.py`, `subjects/menagerie.py`, the docs

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.** **Lean**: fewest calls, batched scripts, short reports.

## Source

Found in W63 and confirmed by the maintainer (2026-10-17): a table's "enter N" box cannot drive the table's own cells. The Menagerie's rank box worked only through a hand-drawn page field (not published: the maintainer wants no one-off), and the Justice monument's case box in `Module:Caverns` is the same pattern. `T.atLevel` (8 users: Bosses, Caverns, Classes, Cooking, Gaming, JellyOperator, Killroy, PostOffice) sits in its own `gtc-container`, so it cannot change table cells; its lines are blank until typed; it is drawn above the table's frame.

## What it builds

1. **`page=true`** on `AtLevel` / `T.atLevel`: the box is a page field (no `gtc-container`), read by name from the table's cells. The default is unchanged for the 8 pages.
2. **`inside=true`**: the box is drawn inside the table's section box, under its head (in the folding content), with an optional intro sentence and hint, as the Justice panel has.
3. **Formula text until a number is typed**: each output shows its formula (`data-calculator-note`), then its value. The formula printer (the calculator language to the wiki's `floor()`/`min()` style) moves from `subjects/menagerie.py` (`notation`) to `core/wiki/cost_formula.py`; `AtLevel` outputs publish a note beside each formula.
4. **A column kind `formula`** (Python `col.formula`, Lua `KINDS.formula`): a calculator field whose formula is a template over the row's fields plus `{box}`; before a number is typed the cell shows the row's value through Numdisplay.
5. **Docs**: `Module:GameTable/doc`, `Help:Bot Data/Modules`, `docs/adding-a-wiki-table.md`, the editing guide.
6. **The Menagerie uses it**: the rank table declares `at_level=AtLevel(..., page=True, inside=True)` and `col.formula("Shells to Reach", ...)`; Justice (`Module:Caverns`) moves to it where it fits.

7. **A note on a card lands under the card's text**: a `note=` on a table with no Notes column goes under the row's first cell, which on a card is its picture (found on the Menagerie's boosts, which now carry a Notes column to avoid it). On cards it goes under the title or text instead, so no table needs a Notes column only for this.

8. **`KINDS.coins` writes `%.15g`**, not its default `%.17g` (1e35 becomes 9.9999999999999997e+34 and splits into 99s).

## How it runs

1. **A short round**: the option names and the formula-text look, on the Menagerie's real rows.
2. **Build and test**: the 8 current `atLevel` pages rendered before and after, unchanged.
3. **Sandbox, change list, the maintainer's go**: `Module:GameTable`, then the Menagerie data page and module.

## Acceptance

The 8 existing pages render unchanged; on the Menagerie, typing rank 12 makes the rows for ranks 12, 13 and 45 read 0, 5 and 294 (checked in a browser); no error at 375 px or desktop. **CHECK, DON'T RECALL.**
