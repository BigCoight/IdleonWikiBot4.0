---
task: 09
bump: minor
format: false
---
- The enemy group is ported: ten repositories -- `DropTableRepo`,
  `EnemyTableRepo`, `SubTableRepo`, `BossDetailRepo`, `EnemyNavRepo`,
  `MapDataRepo`, `DungeonEnemyRepo`, `DetDropsRepo`, `MapNameRepo` and
  `MapPortalsRepo`. Coverage from 3.0 goes 65 of 160 to **75 of 160, 47%**, and
  `ItemRepo` is now **14 repositories away, from 19** -- measured through the
  whole dependency closure, which is 38 repositories including itself.
- Verified row by row against 3.0's own export: `DropTableRepo`, `SubTableRepo`,
  `DungeonEnemyRepo` and `MapPortalsRepo` are identical, and every difference in
  the other six is a 3.0 defect or a recorded decision.
- **The 26 drops the game splices in at run time are now carried**, in
  `overrides/drop_inserts.toml` with the engine's own code cited for each: 18
  obols, both boss crystals, and the two DNA gun recipes. Without them the
  exported drop tables disagree with the game by 26 rows.
- **19 boss attack damage values that 3.0 discarded are kept.** It keyed attacks
  by a hand-written name and padded the unknowns with the word `filler`, so the
  duplicates collided -- `Boss4A` published 2 of the 7 attacks the game ships.
  4.0 keeps all 122 values and names the 75 anybody has identified.
- Six monsters no longer link to a monster that does not exist. 3.0's enemy
  navigation asked for the card after the last one in a set and got the set's
  padding, so `Bandit_Bob`, `Boss6C` and four crystals had `next: "Blank"`.
- The full pipeline: **78 repositories, 29,944 rows, 29,304 keyed, 352 files, 20
  problems**, from 68 / 27,471 / 27,204 / 307 / 19. The one new problem is a
  genuine duplicate in the game's data -- `PlayerSelect` names two map slots.

`format` measured, not judged: 1.19 exported with the old code and the new,
key shapes compared across all 78 `repo/` files. Ten files are new; **zero
files present in both changed shape**, and none was removed. So the flag stays
false -- no existing repository gained a field or altered its keys.
