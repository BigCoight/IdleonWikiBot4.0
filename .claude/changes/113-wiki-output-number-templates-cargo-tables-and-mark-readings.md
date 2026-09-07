---
task: 113
bump: minor
format: false
renderer: false
---
- A number on a wiki changelog page goes through the wiki's own template for
  the field it belongs to. A monster's health writes `2 E33 => 3 E35` with the
  exact figure a hover away where it wrote `2x10^33 => 3x10^35`; a drop chance
  writes `1 in 10 M => 1 in 500 M` where it wrote `1x10^-7 => 2x10^-9`. Which
  template a field takes is written down per field and per page in
  `overrides/wiki/number_templates.toml`, with what the field holds and the
  range it takes as the evidence.
- **A price and a level are written out and not abbreviated.** The template
  keeps three significant figures and rounds up, so 261,725 and 261,410 both
  read `262 K` -- a field that changed, published as a line saying it did not.
  Fifty changed lines across every pair of captures do that, and every one is a
  sell price or a level cap.
- Four sections are stored the other way up -- a list of purposes, each purpose
  a whole table of sentences -- and their 151 marks are now read. A section
  says `transposed = true` and a reading covers a purpose where an upright one
  covers a column, counted and refused the same way. **No mark in one of these
  can be said from its own row**, because the row is the sentence, so all 151
  are settled `unsayable` with the reason per purpose.
- The developer question list has a place for a question nobody can derive, and
  a regeneration keeps it. Five are in it, four of which were sitting in task
  briefs: what `Qindicator6.png` means, which `PetStats` column `RANDOlist` 55
  fills, and the two columns a sentence needs and nothing names. **The report
  could not be regenerated at all**: a row path with no delimiter split on an
  empty string and raised, so the document had been stuck on 1.20d. It reads
  the newest build on disk now rather than a version number typed once.
- `SlabOrder`, `DetailedRecipes`, `VendorItems`, `PORewards`, `AreaData`,
  `DefenseList` and `Achievements` each have a written proposal with the
  measurement behind it, in `.claude/notes/the-one-page-cargo-tables.md`.
  Nothing was uploaded and no generator was written.

`format` and `renderer` are both false and both measured. Nothing here touches
a model, a section reading or the deciphered logic: the four changelog
renderers were rendered from the same three pairs of captures with this branch
and with `main`, and the terminal text, the markdown text and the `PatchPages`
structure every renderer reads are byte-identical on all three. Only the
wikitext moved, which is the whole of part 1. `core/app/` does not import
`core/wiki/changes.py`, so the app draws the same structure it drew before.

The page was not printing two 34-digit runs. `wiki/values.py:reading` already
falls back to `2x10^33` past 2**53, so what a changelog cell carried was this
project's own notation rather than the double's digits -- readable, and not a
number any template can parse, which is why the value is read back out of the
text and written positionally at the point of wrapping.

Both templates were re-measured through `action=expandtemplates` before
anything was built, because task 108 rewrote `Module:NumberFormater` from the
game's own display code and moved the ground under the older measurements.
**The trap task 107 was written to avoid is gone**: `{{Numdisplay}}` renders
`0.001` as `0.001` and `0.000000002` as `2 E-9`, where it used to render both
as `0`. What replaced it is that a negative exponent gives `<BAD NUMBER>` and
files the page under two maintenance categories with no message shown, so every
value is handed over written out in full whatever its magnitude.

`wiki.numbers.readable` is the template's own arithmetic in Python, and it was
checked against `{{Numdisplay}}` over 100 values from 1e3 to 1e24: the two group
values identically. It renders nothing -- only whether two values group together
carries meaning -- and it is what lets a test refuse a field whose two sides
could publish alike.

The `SlabOrder` finding in `.claude/notes/wiki-tables-we-could-generate.md` did
not survive re-measurement. It is not one insertion of two: walking the wiki's
own order the offset changes 30 times and takes 24 distinct values, and 109 of
1,833 paired rows agree rather than 112 of 1,846. Thirteen names are on the
table twice, five of them one block pasted twice. Twenty-four names looked
missing from our side and 23 of those are the wiki writing `&#039;` for an
apostrophe -- the survey's own second trap, walked into again.

`DefenseList` is answered and the answer is that we do not hold it. Two of its
three columns are `Module:DefenseCalc`'s output, not the game's numbers, and the
table regenerates itself from `Enemies.Attack` whenever the page renders.

Forty-eight tests added: 27 on the field list, 9 on the transposed sections, 9
on the written questions, and three that follow from a new module and a new
override stem. **A worktree collects 50 fewer than the main checkout in
`test_export.py` alone**, because `_archived_labels()` parametrises over what
`generated/sections/` holds -- missing data rather than a fallen count, and the
same 50 either side of this change. Compared per module against `main`, nothing
lost a test.
