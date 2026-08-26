---
task: 09
bump: minor
format: false
---
- Six more repositories ported from 3.0, taking coverage to **81 of 160 (51%)** from 75 (47%). The export is now 84 repositories, 374 files, 31,922 keyed rows, 20 problems -- the same 20 as before, so the six added none.
- `CardBonusRepo`, `CardSetBonusRepo` and `EtcBonusRepo` read the game's three id-to-bonus tables. 3.0 had three repositories whose bodies were byte-identical apart from the section name, each running the same regular expression over section text; these share one base, because the extractor now hands the table over as a mapping. Verified by id against 3.0's export: 181 shared ids, **one difference** -- `IDforETCbonus` id 2 was renamed `% DROP CHANCE` to `% DROP RATE` by the game after 3.0's capture. 40 ids are new since.
- `SlabItemSortRepo` gives the Picture Book's ordering, 1,925 items, each carrying the display name the game ships.
- `ArenaBonusRepo` gives the Arena's 16 wave-rank bonuses.
- `DungeonTraitRepo` gives the nine dungeon trait sets. Their names, rank requirements and sizes were nine hand-written blocks of Python in 3.0 and are now `overrides/dungeon_traits.toml`; the sets are cut from consecutive counts and the total is checked against the section on every run, so a trait added to the game is reported instead of shifting every later set by one.
- Three 3.0 defects corrected rather than reproduced: descriptions are no longer `.title()`-cased, so `UNLOCKS 3RD MOB` keeps the game's capitals instead of being published as `Unlocks 3Rd Mob`; the slab's duplicate guard no longer tests an item's first character; and two wrapper models holding a single field each are gone, so a trait list is a list of strings rather than `[{"name": "+5 Max HP"}]`.

`format` measured as decision 96 asks: 1.20a exported with the old code and the new, key shapes compared across every `repo/` file. Six files are new and **zero files present in both changed shape**, so it stays false.

Two evidenced renames recorded in `overrides/port_map.toml`: `DungTraitRepo` to `DungeonTraitRepo`, spelling `Dungeon` out as `DungeonItemRepo`, `DungeonEnemyRepo` and `DungeonEnhancementRepo` already do; and `EctBonusRepo` to `EtcBonusRepo`, where the transposed spelling was 3.0's -- the game's own section is `IDforETCbonus`.
