# Task W37 — Talents as GameTable cards

**Model:** Opus · **Size:** M · **Touches:** `Template:Talent`, `Template:TalentTable` and `/row`, `Module:Talent`, the talent subject (declared, after W34), the 25 class pages that draw talents

**Parked** by the maintainer, 2026-10-05: "When we have more usage, we should
convert the talents to our standard game table cards." Starts after W34
merges, so the talents are declared like every other table.

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its
"Boards", "Every bot table" and "Cards read well" sections.

## What there is, measured 2026-10-05

- **`Template:Talent`** (100482, on 27 pages) draws one talent as its own
  heading, picture, a level box, the description with `(Table 1)`/`(Table 2)`
  replaced by `GameCalculator` fields (`#invoke:String|replace`), then
  `Source` and `Max Lv.` lines from the notes. Shown by the maintainer on Cash
  Money: one talent per block, each a full-width section.
- **`Template:TalentTable`** (95071) and **`/row`** (101360) query the
  `Talents` Cargo table (680 rows) and the tab membership, one `{{Talent}}`
  per row; notes, caps and sources come from `Module:Talent`'s `note`
  (TalentNotes, stored text read through Lua so formulas survive the display).
- **`Module:LegendTalents`** (100521) already draws its talents as GameTable
  cards, with the Research Grid's extra max level: the model for the rest.
- **W32** gives each talent's bonus a `bonus_curve` (and a second curve where
  the text has a `}`) in the repository, which the cards read instead of the
  `form1`/`x1`/`x2` columns.

## What it builds

1. Every class page's talents drawn as GameTable cards (`p.cards` board), as
   Legend Talents are: the name and picture leading, the description with
   `{N per level}` from the repository's curves, a level box per card, max
   level, source and notes in the card foot.
2. The tab order and the icon grid kept (`Template:TalentTable`'s `iconsonly`,
   `bare` and `from`/`to` behaviour), at 375 px and desktop.
3. The talent subject declared through W34's framework, so the cards are a
   declared table, not a module of their own.

## How it runs

1. **Read-only, a stop**: the 25 pages' calls, the cards drafted for three
   classes on the sandbox beside today's blocks, at 375 px and desktop.
2. **Published with the maintainer's go**, page set by page set; every page
   checked for the same talents, values at three levels and notes.

## Acceptance

- Every class page draws its talents as cards, with the same talents, values
  and notes as before.
- No render error at 375 px or desktop.
- **CHECK, DON'T RECALL**: every count above re-read from its source.
