# Talents as GameTable cards

Decisions on drawing the class pages' talents as `Module:GameTable` cards. The
maintainer answered on 2026-10-05.

Measured on the live wiki, 2026-10-05: `Template:TalentTable` on 25 pages
(23 class pages, Special Talents, one sandbox), 403 talents drawn on the 24
articles, only `from=11` used among `from`/`to`/`bare`/`iconsonly`, and at least
136 links into a talent's heading (`[[Squire#Super Samples]]`) on 28 pages.
`Module:Talent/data.json` and `Module:TalentTab/data.json` are built from 1.20d.

## 1. A board of five across on a wide screen, a reflowing grid on a phone

A tab's talents are drawn in the game's order, five to a row on a wide screen,
so a 15-talent tab reads as the game's 5 × 3 tab. On a narrow screen the cards
take the usual grid (`repeat(auto-fill, minmax(280px, 1fr))`), as many to a row
as fit.

**Why:** the maintainer chose the board's shape on desktop and a variable count
on a phone. `p.cards` gives tiles and a key on a phone, which the maintainer did
not want. `T.draw`'s `across` already draws exactly this for three across
(`gt-across-3`). Talents take it at five, which is a change to `Module:GameTable`
and its styles, asked of the wiki agent first.

**How to apply:** `T.draw` with `across = 5`. The icon grid stays above the
cards, as `Template:TalentTable` draws it today.

## 2. Values from the talent data's own scalings until W32 merges

`Module:Talent` turns each talent's `form1`/`x1`/`x2` (the text's `{`) and
`form2`/`y1`/`y2` (its `}`) into a `Module:PerLevel` curve, as
`shared.scaling_curve` does in the bot. After W32 merges, the talent subject
publishes the repository's `bonusCurve` and `secondCurve`, and the module
reads them; the two are checked equal at three levels before the switch.

**Why:** no data publish is needed now. A republish moves the talent data from
1.20d to 1.22, which is its own decision.

## 3. A call holding a mark `Module:PerLevel` cannot fill keeps today's blocks

The game's `add` with an x2 and `reduce` have no notation on the live
`Module:PerLevel` (13 marks: Health Booster, Mana Booster, Brute, Elusive and
Smart Efficiency, Health, Hema and Mana Overdrive, Sneaky Skilling, Bubble
Breakthrough, Ubercharged Health, Roll Da Dice, Bored To Death). The pages they
sit on (Beginner, Warrior, Archer, Mage, Wind Walker, Shaman, Special Talents)
are held until W32's kinds are live on the wiki and in the gadget.

**Why:** the maintainer chose to hold the pages, not carry the old formula.

**How to apply:** with the template switched once (decision 4), the hold is a
rule in the module: a call whose talents hold an unfillable mark draws today's
`Template:Talent` blocks. When `Module:PerLevel` gains the kinds, the module maps
them and those calls turn into cards with no further page edit.

## 4. Articles untouched; one template switch

`Module:Talent` gains the drawing function (one go), then `Template:TalentTable`
becomes one `#invoke` with the same parameters (a second go), switching all 24
articles in one write. `Template:Talent` and `Template:TalentTable/row` stay as
they are.

## 5. Max Level a chip; Source and Note at the foot

A numeric Max Level caps the card's level box.

## 6. Active talents' timings in today's wording

Mana Cost, Action Time and Cooldown as chips; the cooldown in hours, minutes and
seconds as today, each number through `{{Numdisplay}}`.

## 7. Built in this task, not filed

The maintainer asked for these in this task:

- **Enhancements**: the enhancement text the game ships for 11 talents is drawn
  on their cards.
- **Max levels from the game**: a talent's maximum level read from the game, so
  the Max values on `Data:Talent notes` leave the notes page.
- **Every tab drawn**: Infinilyte, Spiritual Monk and Special Talent 5 have tabs
  and no `TalentTable` call.

## 8. Max levels from every talent book

A talent has no maximum level of its own in the game: a talent book sets it,
written `3` + the talent's id + the level (`3617150` is Studious Quester at
150). The maintainer chose a repository of every talent book (2026-10-05): the
talent, the level or its range, and the source (quest rewards, drop tables,
books the game's code grants, the Liquid Shop's and the Flurbo Shop's random
books). A card shows the highest level a book gives and the game's sources; the
Special Talents' Max and Source leave `Data:Talent notes`. The three class
talents raised by other talents (Fist of Rage, Quickness Boots, Book of the
Wise) and the Talent Library's player-dependent caps stay notes.

## 9. The special tabs turn into cards together

The four Special Talent tabs share one page. A special tab is held while any
special tab holds a mark `Module:PerLevel` cannot fill, so the page never mixes
cards and blocks.

## 10. A note is a line under the text

Note is a labelled line under the description, drawn only on a card that has
one; Source stays at the foot. (Measured: at the foot, 13 of Barbarian's 15
cards read "Note —".) This supersedes the Note half of decision 5.

## 11. A narrow five-across card wraps its head

Measured on the sandbox: a card a fifth of the page wide holds its picture,
name and level box on one line only at 1920 px (261 px cards). At 1600 px 29 of
58 boxes ran past their card, and at 1440 px and below nearly all of them did,
with the page scrolling sideways at 1280, 1024 and 900 px. With the head
allowed to wrap, the box sits under the name: 0 past their card from 1920 px to
900 px, five to a row kept. At 375 px the cards are one to a row, 361 px wide.

## 12. Pictures named by the data; the empty tabs left; one switch

- **A talent's picture is named by the talent data** (the maintainer,
  2026-10-05): the wiki's own file where one holds the game's picture, found
  by SHA-1, else the game's picture uploaded in the wiki's naming with its own
  go. Today `Teleki'net'ic Logs.png` is missing (the wiki holds
  `Teleki'Net'Ic_Logs.png`) and `Agi Again.png` has no file.
- **Infinilyte, Spiritual Monk and Special Talent 5 are left** until the game
  names their talents; 1.22 fills only "C" and "Special53".
- **The live switch waits for the talent books**: `Module:Talent`,
  `Module:GameTable`, `Template:GameTable/styles.css` and then
  `Template:TalentTable` are published once the cards carry the game's max
  levels and sources, in one switch.

## 13. The talent-book repository

The maintainer signed off (2026-10-05):

- **One repository, every source**: `TalentBookRepo` under `repos/talent/`,
  built from the quest, drop, shop and code-grant repositories. The grant
  extractor records a `TalentBook1` grant's packed code (a literal, or the
  talent's id and the level's bounds) instead of refusing it, and the facts
  are regenerated on 1.22 after that change.
- **The game's sources on the card, the notes adding**: a Special Talent's
  Source line lists what the game says ("Quest: Let the Tails Hit the Floor
  (Royal Worm)", a drop with its chance, a shop with its price and level range);
  a note's Source follows only for what the game does not hold.
- **Max Level is the highest level a book gives**; a random range is written on
  its source line, and the level box caps at the highest.

## 14. The notes keep their Max and Source until Special Talents turns to cards

All 29 talents the game gives a book for are Special Talents, on the held
page, whose blocks still read `Data:Talent notes`. The cleanup of the 29 Max
and 16 Source values the game now supplies is drafted when that page turns to
cards and sent with its own go (the maintainer, 2026-10-05). Measured: the
game's highest book level equals the noted Max for 28 of the 29; Toilet Paper
Postage is noted 0 and its book gives 1.

## 15. The held pages turned to cards once the calculator computed the new kinds

With `Module:PerLevel` writing `addRising` and a falling `add`, and the
calculator gadget computing them (MediaWiki:Gadget-GameCalculator.js 102655),
the game's `add` with an x2 maps to `addRising` and `reduce` to `add` with a
negative step, and every class page draws cards (`Module:Talent` 102812, the
maintainer's go, 2026-10-06). Measured on Warrior: 60 of 60 values agree with
the old blocks at levels 1, 50 and 250. The icon grid draws each talent's
picture from the data, so Bowman, Hunter and Wizard no longer link a missing
file. A form Module:PerLevel cannot write still draws `Template:Talent` blocks.

## 16. The notes cleaned; the sandboxes deleted

`Data:Talent notes` 102813 (the maintainer's go, 2026-10-06): 28 Max values
and 16 Source values the game supplies removed, 12 calls left empty removed
whole; 121 TalentNotes rows, 18 with a Max. Kept: every note text, the Sources
that add what the game does not say (the minibosses that drop a book, the
Journeyman unlock, the Mining level, the Dream Cloud, the typed phrase, the
Island Expedition shops, Blunder Hills' mobs and ores), and Toilet Paper
Postage whole, whose cap a bubble raises past its book's level 1. The four
`User:BigCoight/sandbox/Talent Cards` pages are deleted; the module and
stylesheet sandbox copies sit outside the bot's sandbox and are the
maintainer's to delete.
