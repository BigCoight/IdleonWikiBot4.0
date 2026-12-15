# W12 decisions

The maintainer's answers to the question round (2026-11-11).

- **Data design:** a rules fact `super_talents` (the ban test, the Royal Guardian test, the unlock, slot count, levels given, unlocked status) and a new declared repository kind `Tested` (`repos/_core/declared.py`): a yes-or-no rule run on each row of another repository on a fresh account. `SuperTalentBanRepo` and `SuperTalentLockRepo` declare it over `TalentRepo`; the unlock's Royal Armory upgrade is its own fact, `super_talent_unlock`.
- **Table rows:** every talent number the ban test refuses, blank filler numbers included. **Changed on review:** only real talents, in both tables. The game's code has no test for a real talent; the game's own marker is its blank description (`_` in `TalentDescriptions`), read as `TalentDetail.real`. Talent 233 is such a blank (its name and description are `_`; Royal Guardian's tab shows talent 203 in that slot), so it is left out rather than named.
- **Rules text:** the slot count, levels given and unlock are stated in the article's prose; only the two tables and the unlock's upgrade are generated.
