# Task W37 — Talents as GameTable cards

**Model:** Opus · **Size:** M · **Touches:** `Template:Talent`, `Template:TalentTable` and `/row`, `Module:Talent`, the talent subject (declared, after W34), the 25 class pages that draw talents

Asked for by the maintainer, 2026-10-05: "When we have more usage, we should
convert the talents to our standard game table cards", then "If it can run in
parallel give it to me now". **It runs now**: the cards are drawn in Lua as
`Module:LegendTalents` draws its own; W34 later declares them with every other
table.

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

**Repositories (the maintainer, 2026-10-05: "Yes")**: this task may build
`TalentBookRepo` and the talent-book fields of the grants code (`grants.py`,
`packed_codes.py`), which W35 also reads.

## What it builds

1. Every class page's talents drawn as GameTable cards (`p.cards` board), as
   Legend Talents are: the name and picture leading, the description with
   `{N per level}` from the repository's curves, a level box per card, max
   level, source and notes in the card foot.
2. The tab order and the icon grid kept (`Template:TalentTable`'s `iconsonly`,
   `bare` and `from`/`to` behaviour), at 375 px and desktop.
3. Values from the talent data's own curves (`form1`/`x1`/`x2`, `form2`/`y1`/`y2`)
   through `Module:PerLevel`, switched to W32's `bonus_curve` and
   `second_curve` once W32 merges, checked equal at three levels.

## How it runs

1. **Read-only, a stop**: the 25 pages' calls, the cards drafted for three
   classes on the sandbox beside today's blocks, at 375 px and desktop.
2. **Published with the maintainer's go**, page set by page set; every page
   checked for the same talents, values at three levels and notes.

## Coordination

Runs beside W32 (bonus lists, its part 3 draws per-level values on each
system's own page) and W35 (item sources). **The talent pages are W37's**:
`Template:Talent`, `Template:TalentTable` and `/row`, `Module:Talent` and the
class pages' talent sections. W32 leaves talents out of its part 3 and tells
W37 the names of the curve fields it adds. W34 converts the talents after W37
merges. Messages copy the wiki agent.

## Acceptance

- Every class page draws its talents as cards, with the same talents, values
  and notes as before.
- No render error at 375 px or desktop.
- **CHECK, DON'T RECALL**: every count above re-read from its source.
