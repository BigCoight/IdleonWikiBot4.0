---
task: 09
bump: minor
format: false
---
- Four more repositories ported from 3.0, taking coverage to **93 of 160 (58%)** from 89 (56%). The export is now 96 repositories, 428 files, 32,536 keyed rows, 24 problems -- the same 24, so the four added none. `DungeonPassiveRepo`, `IslandInfoRepo`, `StarSignRepo`, `TomeRepo`.
- These four read two sections side by side, and in each case the second is a different table describing the same things from another angle. The join is what the port is about: star signs are joined on the index `SSignInfoUI` writes in its own first column rather than on row order; islands and their artifact counts by position; tome lines to the interface order held in `NinjaInfo[32]`.
- **A crash 3.0 would have taken is now a reported problem.** `StarSignsRepo` looked its interface rows up with `next(filter(...))`, which raises `StopIteration` and ends the build; a sign with no interface row now keeps its bonuses and says the placement is unknown.
- **`IslandInfo`'s first column is not read at all.** All 17 rows carry the same literal `Sahara`, so it identifies nothing and repeating it on every row would look like data. Two of the 17 rows also read `4.6.3` and `9.11` in a column 3.0 typed as a number and called `cloudsUnlocked` -- its own numeric type swallowed both as -1. The value is kept as text and the column is on the developer question list.
- A tome line whose scaling number names no shape this knows is refused rather than published under a shape it may not have; the shape decides how the score is computed.
- Bonus lines stay lists. 3.0 joined a star sign's three bonuses into one space-separated string that cannot be split again, and wrapped each dungeon passive in a model holding a single field.
- **The unnamed-column sweep learned to handle a repository that reads several sections.** It refused outright before, on the grounds that "column 6" does not say column 6 of what -- correctly, but that left the first such repository unable to ask its question at all. A repository now names the section its rows come from with `columns_from`, and naming one it does not read is refused.

`format` measured as decision 96 asks: four files new, **zero files present in both changed shape**.

Two evidenced renames recorded in `overrides/port_map.toml`: `DungPassivesRepo` to `DungeonPassiveRepo` and `StarSignsRepo` to `StarSignRepo`, both singular to match their models, as `CardRepo`/`Card` and `MonsterRepo`/`Monster` already are.
