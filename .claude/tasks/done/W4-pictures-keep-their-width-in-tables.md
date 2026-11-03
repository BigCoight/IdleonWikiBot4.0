# Task W4 — Pictures keep their width in tables; the Pets table on GameTable

**Model:** Opus · **Effort:** `medium` · **Size:** M — one stylesheet rule found and measured; the Companion table moved onto GameTable, sandboxed and sent with a go. **Starts after W3 merges** (same stylesheet).

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean**: fewest calls, batched scripts, short reports.

## Source

The maintainer, 2026-11-03, a phone screenshot of [[Pets]] "List of Pets": the pet column's picture is squeezed to a sliver. "Columns with images only have no minimum width."

## What was measured

- The skin sets `img { max-width: 100%; height: auto }` on every picture. Inside an auto-width table cell a percentage `max-width` lets the picture's minimum width count as 0, so on a narrow screen the table gives an image-only column almost nothing.
- The Pets table is `Template:CompanionTable` (rows from `Template:CompanionTable/row`), a hand-built `{| class='wikitable'`, not GameTable. `tests/test_wiki_tables_use_gametable.py` lists it among the pages still drawing their own tables.
- GameTable's table view marks image columns `td.gt-img` (`Module:GameTable` line 566) but sets no width for them, so the same squeeze reaches any GameTable table whose picture is not in a `.gt-pic` box. Check on a phone width (375 px) which bot tables show it before and after.

## The work

1. **`Template:GameTable/styles.css`**: a picture in a GameTable table cell keeps its own width (`max-width: none` on `td img`, or a `min-width` on `td.gt-img` from the picture's size; choose by measurement, card view unchanged). Built on the live stylesheet after W3's save; designed on the sandbox copy and saved once (`wiki_editing.md`, widely used pages).
2. **The Companion table drawn through `Module:GameTable`**: `Module:Companion` (or a subject module) draws each banner with `T.draw`; `Template:CompanionTable` becomes the call, the page's tabs and food-tier chance chips kept; its entry leaves `DRAWS_ITS_OWN`. Cross-read every key other pages read from the Companion data first.
3. Sandbox pass at phone and desktop widths, a red/green change list, then the maintainer's go.

## Acceptance

At 375 px no picture column on Pets, or on any bot GameTable page checked, is narrower than its picture; `Template_CompanionTable.wiki` off the exception list. **CHECK, DON'T RECALL.**
