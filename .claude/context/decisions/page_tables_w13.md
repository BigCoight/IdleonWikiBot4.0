# More page tables drawn from game data (W13)

Read for task W13. Numbers are global across this directory. Measured on the
live wiki and build 1.22, 2026-09-30.

---

## Measured

**479. What the live tables hold against 1.22.**
- Research's Grid: the game holds 60 named squares (`ResGridSquares`, 240
  rows, the rest `Name`) in columns F to O and grid rows 1 to 9; square `n`
  sits in column `n % 20` and row `n // 20`. The live table draws columns G to
  O only and lacks 7 squares: Equinox Nightmares, Revival of the Undead
  Battalion, Better Button, Insta Skips, Cellular Warfare, Daily Operating
  Procedure, Jelly Operator Linguistics. The live row label is `12 - row`.
- Crops: 330 (`SeedInfo` crop ids 0 to 329). **The game holds no crop name**:
  `Gold_Blueberry`, `Dragon_Fruit`, `Red_Pear` and the rest occur nowhere in the
  1.22 bundle or its sections. The names are the wiki's.
- Crop evolution base: the game pushes `SeedInfo[0][5]` (0.3) once per seed
  type as the base chance, so `SeedInfo[n][5]` for `n > 0` is not read.
  `Module:CropCalcs`' flat 0.3 agrees; `Module:Farming/data.json`'s per-seed
  `evolve` does not.
- Stickers: the depot appends event-shop items 37 (Rift Guy Sticker) and 49
  (Doggie Sticker) after the seven farmed stickers, drawn with
  `FarmStickerSrift` and `FarmStickerSdog`; they add nothing to Total
  Stickers. The wiki holds none of the `FarmStickerS<n>` sprites.
- Item text: 22 `Module:Item/data.json` values across 8 bonus texts join a
  number to a word with no space (`250Base Damage`): `_misc` passes the game's
  leading `_` through `string.capwords`, which drops the space it stands for.
- Dungeon ranks: the bundle ships `Dung_Rank0` to `Dung_Rank90`; the wiki
  holds `Dung_Rank1` to `61`. The nameplate caps the icon at 75 and
  `RANDOlist[24]` lists 0 to 60; no rank-threshold table was found.
- Superbits: 71 rows, pages of 24 in a 6-wide grid, row-major. The last three
  (`Not Happening`, `No Way`, `No How`, 2e150) are placeholders. Several live
  costs are stale (Even Moar Bubbles 8e50 live, 4e45 in 1.22).
- Palette: 37 colours; the live page is stale (Mossy Green "Nothing yet..."
  where 1.22 has `+{% all Cell DMG in Jelly Operator`).
- Ribbons: `RibbonBonus(r) = 1 + (floor(5r + floor(r/2)(4 + 6.5 floor(r/5)))
  + floor(r/4) E/4 + floor(r/10) Q + floor(r/20) J) / 100`, E the Emperor
  set's bonus (20), Q equinox dream 73 done (1), J Jelly Operator bonus 60 (5).

## The maintainer's answers, 2026-09-30

**480. Order.** Part C and the Item fix, then the Royal Armory, Farming
(stickers, crops), the Research Grid, Breeding, Cooking (ribbons, recipes),
Gaming, Dungeons.

**481. The Item fix is made where the text is joined**, in
`models/item/definition.py`'s `_misc`, so the export and the wiki both carry
the space. The export's `misc1`/`misc2` values change for 22 items; its keys
do not.

**482. The Armory's explanations are the bot's**: one `explain` field per row
in `Module:RoyalArmory/data.json`, from the game's strings and formulas.
A `{` is filled `+{1 per level}`; a `<small>` line is added where a `$` needs a
formula. Shelf 28's unit list is two string literals in the code and is
published as a code fact. Save-dependent "Total Bonus" lines are dropped.

**483. Every generated table writes a per-level fill as `{N per level}`**, the
Module:GameTable convention, including where the live page wrote
`'''(25/Lvl)'''` (Research's Grid). *The maintainer: "always use this
convention".*

**484. Crop names come from `Data:Farming Notes`.** The table stands on the
crop's image and a label from the game (`Basic 1` ... `Medal 100`); the
wiki's 330 names are carried word for word from the live calls into
`TableNote` lines.

**485. Sticker pictures**: the nine `FarmStickerS` sprites (seven farmed,
`Srift`, `Sdog`) uploaded under the sticker's name after a SHA-1 check. Rift
Guy and Doggie sit at the bottom, marked as not counted.

**486. The Ribbons table adds four columns**: with the Emperor set, with the
equinox dream, with both, and with all three (the Jelly Operator bonus too).
"Bonus compared to rank before" and "Rank 1 ribbons required" are the base's.

**487. Unlocking Recipes is computed**: the game's recipe rule
(`PossibleRecipes2`), unlock chance and fire requirement are ported, every
combination of up to four spices is searched, and the result is paired
against the live 71 rows before publishing.

**488. Dungeon ranks 1 to 90** from a code fact (the rank icons the build
ships); `Dung_Rank62` to `90` uploaded after a SHA-1 check.

**489. Superbits**: costs from the game through `{{Bitsdisplay}}`, names in
Title Case for presentation (the data page keeps the game's spelling), the
three placeholders left out.

**490. The Palette's board position gets a repository** if the game holds it;
bonuses are drawn from the formula (`level x value`, or
`value x L / (L + 25)` where column 5 is 1).

**491. The Breeding Upgrade Tab's per-level formulas come from the code**
(`PetUpgBONUS`), the Gilded Shells multiplier included; the editors' copy of
it is dropped.

## Rulings during the build, 2026-10-01

**492. An empty Research Grid square is a dash**, not *Filler*.

**493. The Ribbons table's eight columns share its width evenly**, centred,
with a fixed table layout.

**494. A module and its data page may go live ahead of the article.** A new
function no article calls changes nothing a reader sees, so the module and
`data.json` are saved first and the maintainer's sandbox draws the real
`{{#invoke:...}}`; the article follows with its own go. The data guard still
refuses any change to the keys existing tables read.

## Measured while building

**495. What the game says and the wiki said differently.**
- Farming's seeds: every seed's base evolution chance is 0.3 (`SeedInfo[0][5]`
  pushed once per seed); the published per-seed 0.12, 0.04 ... were wrong.
- `Module:GameTable`'s chance wrote 15 decimals, so a chance under 1e-15 drew
  `1 in INF` (203 late crops); it now writes every significant digit.
- Ribbons reach rank 25 (`RibbonsMaxLV`), not 20.
- The recipe rule is the game's: 198 of the 201 combinations on the old table
  reproduce its fire and chance exactly; the other 3 differ where that table's
  calculator left out the two rarest positions of a six-meal roll. Best combos
  differ by tie-breaks and because the old table predates meals 67 to 73.
- Breeding upgrade 0 gives 1% Breeding EXP per level (the old table said 2%).
- The Palette's level-up chance shrinks by the table's scale less 0.05.
- The Research Grid had 53 of 60 squares and no column F.
- Perfect Purification's formula gives 3.01x at level 1 where its text says
  the standard is 2x (asked of the developer).

**496. Pictures.** Upgrade icons, the Rift Guy sticker and the meal icons are
the wiki's own files (by SHA-1, or W6's meal notes). Dungeon ranks 72 to 79
ship as rank 71's picture byte for byte; the wiki holds it once and the module
draws `Dung_Rank71` for them.

## Part D: the Palette and Superbits as cards (the maintainer, 2026-10-01)

**497. The per-level notation stays `{N per level}`** on the cards too; the
brief's "no raw `{`" is overruled.

**498. The cards keep each board's shape on a wide screen** (6 Superbits to a
row; the Palette's alternating rows of 7 and 8, offset by half a card) and
fall to two to a row on a narrow one, in the game's order, each card labelled
with its row and place. Shown on the sandbox before any article changes.

**499. The cards' CSS is `Template:GameTable/cards.css`** (`sanitized-css`),
loaded by `Module:GameTable`'s card helper through TemplateStyles. Renamed `Template:GameTable/styles.css`, the wiki's name
for a TemplateStyles sheet (`Template:Reflist/styles.css`), which
`tests/test_wiki_titles.py` allows in lower case.

**500. Phone-width checks are the maintainer's**: the browser pane is not
used; the maintainer screenshots the sandbox at phone width.

**501. The board keeps its shape on a phone too** (supersedes 498's two to a
row): a square's position is what matters most. On a narrow screen each card
is a numbered tile linking to its line in a key below the board; the key is
hidden on a wide screen. Rejected: reflowing two to a row (loses the
position), sideways scrolling (a third of the board at a time), hover text (a
phone has none). The tiles show numbers: the wiki has no picture per Superbit.

**502. Boards are the standard.** Any table laid out as a game's board is drawn
with `Module:GameTable`'s `p.cards`, written into
`.claude/standards/wiki_editing.md` on this branch with the maintainer's go.
The Gaming article's `p.superbits` and `p.palette` draw boards; the article's
calls are unchanged. Research's Grid is a board still drawn as a table; its
conversion is a separate task.
