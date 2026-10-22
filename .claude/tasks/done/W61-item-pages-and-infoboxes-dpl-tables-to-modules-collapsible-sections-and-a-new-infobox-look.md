# Task W61 — How pages and tables look: GameTable calculator, item pages, infoboxes, tabber, DPL tables

**Model:** Sonnet 5.5 · **Size:** L · **Touches:** `Template:Producible/*`, `Template:ProductionSlot`, the DPL templates, `Template:Usedin/*`, `Template:ItemSources`, `Template:ItemRecipe` and the item totals, `Template:ItemInfobox*` and their styles, the tabber styling, `Module:GameTable` (section box reuse)

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.** **Lean**: fewest calls, batched scripts, short reports.

## What the maintainer asked (2026-10-16)

1. **Old DPL tables become modules.** For example Smithing's "Production Items": `{{Producible/head}}` plus `#dpl` over `Category:Producible` and `{{ProductionSlot}}/row`. DPL is also in `Template:InfoItem`, `Template:Boss`, `Template:InfoEnemy` and `Template:ItemInfoboxLayout` (four user sandboxes too, left alone). Each becomes a subject table drawn from bot data (a repository first; data gaps go to the Master Architect), or is removed where nothing calls it.
2. **`Template:Usedin/datarow` and the `Usedin` family's data rows go**: `Module:ItemUsedIn` replaced them. Every caller listed first; removed only with no reader left.
3. **Item pages' sections fold like the rest of the wiki**: Sources, Recipe and Totals in the section box every GameTable now uses (full-width head, ▾/▸). Recipe and Totals sit in a tabber today, which cannot fold: restyle the tabber, or replace it, so a section both folds and holds tabs.
4. **A sitewide option to turn tabs off** (the maintainer, 2026-10-16): a reader's setting, or one switch for the whole wiki, that draws every tabber's tabs as plain sections one under another. Ask which in the round.
5. **A proposed new infobox look** in line with the section boxes and cards: drafted on the sandbox at 375 px and desktop, shown beside today's before any change.

## How it runs

1. **Read-only, a stop**: every DPL use and its callers; every `Usedin` caller; the tabber options (restyle against replace) on a real item page; the infobox draft. Then the question round.
2. **Build**, piece by piece, with tests where Python changes.
3. **Sandbox, change list, the maintainer's go per piece** (these reach every item page).

## Acceptance

No DPL left outside user sandboxes; no `Usedin` data row with no reader left; item page sections fold with their tabs kept; the infobox look agreed and live; no error at 375 px or desktop. **CHECK, DON'T RECALL.**

---

## Merged in: W65 — A table calculator in GameTable: a box that drives its own cells


### Source

Found in W63 and confirmed by the maintainer (2026-10-17): a table's "enter N" box cannot drive the table's own cells. The Menagerie's rank box worked only through a hand-drawn page field (not published: the maintainer wants no one-off), and the Justice monument's case box in `Module:Caverns` is the same pattern. `T.atLevel` (8 users: Bosses, Caverns, Classes, Cooking, Gaming, JellyOperator, Killroy, PostOffice) sits in its own `gtc-container`, so it cannot change table cells; its lines are blank until typed; it is drawn above the table's frame.

### What it builds

1. **`page=true`** on `AtLevel` / `T.atLevel`: the box is a page field (no `gtc-container`), read by name from the table's cells. The default is unchanged for the 8 pages.
2. **`inside=true`**: the box is drawn inside the table's section box, under its head (in the folding content), with an optional intro sentence and hint, as the Justice panel has.
3. **Formula text until a number is typed**: each output shows its formula (`data-calculator-note`), then its value. The formula printer (the calculator language to the wiki's `floor()`/`min()` style) moves from `subjects/menagerie.py` (`notation`) to `core/wiki/cost_formula.py`; `AtLevel` outputs publish a note beside each formula.
4. **A column kind `formula`** (Python `col.formula`, Lua `KINDS.formula`): a calculator field whose formula is a template over the row's fields plus `{box}`; before a number is typed the cell shows the row's value through Numdisplay.
5. **Docs**: `Module:GameTable/doc`, `Help:Bot Data/Modules`, `docs/adding-a-wiki-table.md`, the editing guide.
6. **The Menagerie uses it**: the rank table declares `at_level=AtLevel(..., page=True, inside=True)` and `col.formula("Shells to Reach", ...)`; Justice (`Module:Caverns`) moves to it where it fits.

7. **A note on a card lands under the card's text**: a `note=` on a table with no Notes column goes under the row's first cell, which on a card is its picture (found on the Menagerie's boosts, which now carry a Notes column to avoid it). On cards it goes under the title or text instead, so no table needs a Notes column only for this.

8. **`KINDS.coins` writes `%.15g`**, not its default `%.17g` (1e35 becomes 9.9999999999999997e+34 and splits into 99s).

### How it runs

1. **A short round**: the option names and the formula-text look, on the Menagerie's real rows.
2. **Build and test**: the 8 current `atLevel` pages rendered before and after, unchanged.
3. **Sandbox, change list, the maintainer's go**: `Module:GameTable`, then the Menagerie data page and module.

### Acceptance

The 8 existing pages render unchanged; on the Menagerie, typing rank 12 makes the rows for ranks 12, 13 and 45 read 0, 5 and 294 (checked in a browser); no error at 375 px or desktop. **CHECK, DON'T RECALL.**

---

## Also from issue #6 (read 2026-10-19, later)

- Spelunking, Tunnels: each tunnel's text above its table gets padding inside the box; the table stays flush.
- The Alchemy page loads more slowly than others: measure where the time goes (parse time, module calls, include size) and make it faster.
