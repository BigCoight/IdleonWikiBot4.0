# Indexes I could not identify

A repository reads each of these entries, but nothing in the game names it,
so I cannot check the index is the right one. Copying it on faith is exactly
how wrong-but-plausible data reaches the wiki.

If you know what any of these hold, add it to `overrides/names/section_indexes/`
and the port becomes verifiable:

```toml
[[entry]]
section = "HolesInfo"
index = 54
name = "JarBonuses"
evidence = "wiki"
```

**55 to identify.**

The last column is the only thing a real cloud save can offer here, and
it is weaker than it looks. It says a player's save holds a row of the
same size, in a container whose name shares a word with this section --
which is a candidate for *what indexes the row* and never a name for it.
Empty for 52 of these, because a size match with no name test is twenty candidates apiece and says nothing at all.

| Section | Index | Why | References in bundle | A save row of the same size |
| --- | ---: | --- | ---: | --- |
| `CosmoUpgrades` | 0 | no reference anywhere in the bundle | 0 | -- |
| `EmperorBon` | 0 | read, but by nothing that carries a name | 2 | -- |
| `EmperorBon` | 1 | read by `EmperorBon`, which reads several slots here | 3 | -- |
| `EmperorBon` | 2 | read by `EmperorBon`, which reads several slots here | 6 | -- |
| `HolesInfo` | 28 | read, but by nothing that carries a name | 3 | -- |
| `HolesInfo` | 30 | read, but by nothing that carries a name | 3 | 8 entries; `save.Holes[1]`, `save.Holes[12]`, `save.Holes[18]`, `save.Holes[23]` |
| `HolesInfo` | 31 | read, but by nothing that carries a name | 1 | -- |
| `HolesInfo` | 32 | read, but by nothing that carries a name | 7 | -- |
| `HolesInfo` | 45 | read, but by nothing that carries a name | 1 | -- |
| `HolesInfo` | 54 | read, but by nothing that carries a name | 2 | -- |
| `HolesInfo` | 60 | read, but by nothing that carries a name | 1 | -- |
| `HolesInfo` | 62 | read by `Justice_EnemyName`, which reads several slots here | 30 | -- |
| `HolesInfo` | 63 | read by `Justice_EnemyName`, which reads several slots here | 1 | -- |
| `HolesInfo` | 68 | read, but by nothing that carries a name | 2 | 20 entries; `save.Holes[19]`, `save.Holes[20]`, `save.Holes[31][0]`, `save.Holes[31][1]`, and 8 more |
| `HolesInfo` | 69 | read, but by nothing that carries a name | 1 | -- |
| `NinjaInfo` | 33 | read, but by nothing that carries a name | 3 | -- |
| `NinjaInfo` | 37 | read, but by nothing that carries a name | 3 | 20 entries; `save.Ninja[102]` |
| `NinjaInfo` | 39 | read, but by nothing that carries a name | 10 | -- |
| `PlayerCapacities` | 0 | read, but by nothing that carries a name | 2 | -- |
| `PlayerCapacities` | 1 | read, but by nothing that carries a name | 5 | -- |
| `Research` | 15 | read, but by nothing that carries a name | 1 | -- |
| `Research` | 16 | read, but by nothing that carries a name | 1 | -- |
| `Research` | 19 | read, but by nothing that carries a name | 2 | -- |
| `Research` | 33 | read by `KnowledgeBonusTOT`, which reads several slots here | 4 | -- |
| `Research` | 34 | read by `KnowledgeBonusTOT`, which reads several slots here | 2 | -- |
| `Research` | 36 | read, but by nothing that carries a name | 1 | -- |
| `Research` | 46 | read, but by nothing that carries a name | 1 | -- |
| `RiftStuff` | 0 | read, but by nothing that carries a name | 1 | -- |
| `RiftStuff` | 1 | read, but by nothing that carries a name | 9 | -- |
| `Spelunky` | 6 | read, but by nothing that carries a name | 2 | -- |
| `Spelunky` | 7 | read, but by nothing that carries a name | 3 | -- |
| `Spelunky` | 14 | read, but by nothing that carries a name | 1 | -- |
| `Spelunky` | 16 | read, but by nothing that carries a name | 1 | -- |
| `Spelunky` | 20 | read by `LoreEpiBon`, which reads several slots here | 2 | -- |
| `Spelunky` | 21 | read by `LoreEpiBon`, which reads several slots here | 3 | -- |
| `Spelunky` | 23 | read, but by nothing that carries a name | 2 | -- |
| `Spelunky` | 27 | read, but by nothing that carries a name | 1 | -- |
| `Spelunky` | 35 | read, but by nothing that carries a name | 1 | -- |
| `Spelunky` | 36 | read, but by nothing that carries a name | 3 | -- |
| `Spelunky` | 38 | read, but by nothing that carries a name | 1 | -- |
| `Spelunky` | 39 | read, but by nothing that carries a name | 2 | -- |
| `Spelunky` | 40 | read, but by nothing that carries a name | 2 | -- |
| `SummonEnemies` | 0 | read by `WinBonus`, which reads several slots here | 12 | -- |
| `SummonEnemies` | 1 | read, but by nothing that carries a name | 2 | -- |
| `SummonEnemies` | 2 | read, but by nothing that carries a name | 2 | -- |
| `SummonEnemies` | 3 | read, but by nothing that carries a name | 1 | -- |
| `SummonEnemies` | 4 | read, but by nothing that carries a name | 1 | -- |
| `SummonEnemies` | 5 | read by `WinBonus`, which reads several slots here | 2 | -- |
| `SummonEnemies` | 6 | read, but by nothing that carries a name | 4 | -- |
| `SummonEnemies` | 7 | read by `WinBonus`, which reads several slots here | 3 | -- |
| `TournyStuff` | 13 | read, but by nothing that carries a name | 6 | -- |
| `TournyStuff` | 17 | read, but by nothing that carries a name | 5 | -- |
| `TournyStuff` | 41 | read, but by nothing that carries a name | 1 | -- |
| `TournyStuff` | 42 | read, but by nothing that carries a name | 1 | -- |
| `WeeklySHOP` | 0 | read, but by nothing that carries a name | 13 | -- |
