---
task: 33
bump: minor
format: false
---
- **Every rule this project shows now goes through one layout.** The 1,070 rule
  pages, the app's rule browser and the changelog block used three different
  renderers, and the pages had the worst of it: the longest line on a rule page
  was **3,552 characters** and the rule browser printed the formula raw. One
  read of the game to a line, with the width as a backstop. Rules with a line
  over 120 characters: **329 to 155**, median longest line 76 to 65.
- The compiler's associativity brackets are gone from a shown rule. `A + B + C`
  is written `A + (B + (C))`, so a 21-bonus sum arrived with 21 closing brackets
  stacked on its last line. The sum's own bracket stays -- `1 + (A + B)/100` is
  not `1 + A + B/100`.
- A bracket that opens on a line now closes on a line, and a call's arguments
  break at the comma. 55 lines across the archive had a bracket closing
  somewhere invisible.
- **Nothing the layout does changes what a rule says**, and that is measured:
  of 1.20b's 1,070 rules, 653 are a single expression and **all 653 parse to the
  same expression afterwards**. `ResearchStuff.ResearchEXPmulti` and
  `Minehead.CurrencyGain` were then read against the game's own bytecode token
  by token.
- **A data page says a repeated finding once.** `SlabItemSortRepo` reported
  1,514 changed rows and every one was `Order` rising by 1, 4, 5, 13 or 14 --
  fourteen insertions shifting every later item. `ItemRepo` was 1,509 of 1,518.
  Ten rows before a shift collapses, one line per constant, and the rows that
  changed for another reason are still listed. `ItemRepo` **820 lines to 127**,
  `SlabItemSortRepo` **818 to 82**.
- `AssetRepo` stops restating the assets comparison. 157 of its 171 changed rows
  were a picture's byte length, and all 157 are among the 175 that comparison
  reports as redrawn -- which finds 18 more, art repainted at the same size.
  Declared on the model, counted on the page, and the reader is told where they
  are reported.
- Three small ones on the logic side: `Talent(1, 237 = PIT O' PAGES)` no longer
  has a space in the apostrophe, `getbonus2(1, 238, -1)` no longer splits the
  minus from its number, and a bare `round` with its brackets cut off is no
  longer reported as a term.
- Change lines in the logic changelog carrying more than one term: **6 of 129 to
  4 of 144**.

`format` measured, not judged: regenerating 1.20b's logic and refreshing
`exported/latest/` changes **56 markdown pages and nothing else** --
`_rules.json`, `repo/`, `list/` and `ts/` are all byte-identical, which is the
boundary decision 52 draws.
