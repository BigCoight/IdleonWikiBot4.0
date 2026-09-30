# Sneaking hats dropped by World 6 monsters

## Measured (2026-09-29, build 1.22)

When Jade Emporium bonus 4 is owned (`Ninja("EmporiumBonus", 4)`), the game
walks `e` from 0 to 14 and, for each `NjItem<e>` the account holds
(`Ninja[106]`), inserts `EquipmentHats<90 + e>` into the drop table of monster
`RANDOlist[98][e]` at odds `5e-7 * 0.68^e` (`4e-7` for `e = 14`). The code
pushes the entry onto `MonsterDrops` of that monster and splices it into
`SuperDropTable1` / `SuperDropTable2` for two of the kinds it handles.

`RANDOlist[98]` is fifteen World 6 monsters:
`w6a1, w6a1, w6a3, w6a4, w6a4, w6a5, w6b1, w6b2, w6b3, w6b4, w6c1, w6d3, w6d1,
w6d2, w6a2`. `ItemSourceRepo` has no source for `EquipmentHats90`,
`EquipmentHats95` or `EquipmentHats104`: the drop exists only in code, and only
under the emporium bonus, so no shipped table carries it.

## What to build

A code-added drop route for the fifteen hats: the monster, the odds, and the two
conditions (the emporium bonus; the matching sneaking item owned), reaching
`ItemSourceRepo` the way the other code-held drops do. Name `RANDOlist[98]` in
`overrides/tables/randolist.toml` when reading it.

## Touches

`repos/item/` (sources), `overrides/tables/randolist.toml`, the extraction of
code-held drops if it has to learn this loop.
