---
task: 93
bump: minor
format: true
renderer: true
---
- **The game's author's own notes are transcribed onto the models, and question 3
  falls from 171 columns across 47 tables to 103 across 33.** Sixty-eight
  columns answered: 66 from the document and 2 from what task 98 had already
  read but never named.
- **Question 10 falls from 68 rows to 11.** The author writes out `exponent`,
  `linear` and `step` as formulas, so `models/formula.py` knows them and
  `ButtonTasks` carries a `Scaling` like every other curve in the game. Two of
  the three turn out to be curves it already had: `linear` is `bigBase` and
  `step` is `intervalAdd`.
- **`TieredUpgrade` is one model over four tables and the author answers them
  differently**, so the three columns they disagree on move to a subclass per
  table -- `Cost TYPE` in `ArcaneUpg` and `ArmoryUpg`, `Filler` in
  `UpgradeVault`, and `GrimoireUpg` keeps positions because the document does
  not cover it.
- **Two names were the rule that reads them rather than what the row is.**
  `Research[32]` was `UpgCost` and is the order the sushi upgrades are listed
  in; `Research[43]` was `ArmoryUpgCost` and is the Royal Armory's. Both are
  corroborated by being permutations against tables of exactly the right size.
  `Spelunky[26]` is newly named, and `evidence = "developer"` is a fourth kind
  -- the only one that may correct a `rule`.
- **`Titans` columns 5 to 8 are unchanged and the reason is on the model.** The
  author says they were meant for elemental resistance and then that they do not
  remember, which is not an answer; all four are `1` on all 35 rows.
- **`named-columns.md` now counts the author's words apart from ours**: 543
  names on positional columns, 135 with evidence, 68 of them authored.

`format` measured by parsing every touched model at `HEAD` and now: **66
exported field names change**, from `Colosseum`'s twelve and `CoralReef`'s
twelve down to `ZenithMarket`'s one. Nothing is added or dropped except
`ButtonTask`, where three fields collapse into the `Scaling` they always were.

`renderer` measured by rendering 1.20d twice, once with the two section-index
files at `HEAD`: **4 of 1,497 rules differ**, all four the corrected orderings --
`CustomLists.Research[43 = ArmoryUpgCost]` becomes
`[43 = ArmoryUpgradeOrder]`. `Spelunky[26]` moves nothing, because no rule reads
it.

What the document does not answer, measured rather than assumed. It covers **66
of question 3's columns and not the 75 the brief counted**: `Titans` is 8 rather
than 12 because the *"I do not remember"* comment spans exactly columns 5 to 8,
`SpelunkRocks` is 1 rather than 5 because a merged task had already named four,
and `Owlz` is seven columns wide against six names, so column 6 is uncovered.
Question 3 itself was **171 across 47** and not the 173 the brief measured nor
the 175 the committed report claimed.

Two names taken against the values, on the maintainer's call, with the
measurement written on the field beside the name: `ButtonTasks` column 4 is
`Filler` and holds `0` on 35 rows and `1` on 22; `Occurrences` column 5 is
`unused` and holds seven distinct values.

`PlayerCapacities` column 0 is `ID` in the author's notes and `order` in ours,
and the values are not in position order, so the two are different claims. Not
changed here: it is not one of question 3's columns and the reading it would
overturn is somebody's deliberate one.
