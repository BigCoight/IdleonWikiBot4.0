---
task: 09
bump: minor
format: false
---
- Seven more repositories ported from 3.0, taking coverage to **118 of 160 (74%)** from 111. `BubbleRepo`, `ColosseumRepo`, `CompassUpgradeRepo`, `EquipmentSetRepo`, `ItemSetRepo`, `LabBonusRepo`, `VendorRepo`.
- **Six `RANDOlist` entries named for the first time.** The five compass upgrade groups each name themselves by their contents -- `Elemental_Vision`, `Tempest_Damage`, `Tempest_Defence`, `Jade_Coinage`, `Abomination_Slayer_I` -- and together they partition 165 of the 173 upgrades with no overlap. The other 8 belong to no group and carry an empty one, where 3.0 wrote `Unknown`.
- **A colosseum enemy's quantity is column 1, not column 2.** Column 2 is the platform it stands on: its values run 0 to 4 where the quantities run 8 to 20. Caught by a wave reading `0x jarSand`.
- **The lab table is in two pieces and the second is found by shape.** `LabMainBonus` holds bonuses 0 to 13 and four more live in `NinjaInfo`, a ragged section of unrelated rows; they are the only four eight-column rows there, numbered 14 to 17. 3.0 reached them by adding three unrelated constants and subtracting one, with a comment saying the subtraction worked around its own reader.
- **A vial names what it is made from and never how many.** Bubble rows are 12, 16 or 17 columns; the wide ones pair ingredient slots 5-8 with quantity slots 11-14, and a vial's column 11 is its bonus key. 3.0 paired the two runs unconditionally, so a vial came out as `Copper` times `OrangeBrew`. An ingredient with no quantity carries -1, which is this project's existing word for a reference rather than an amount.
- **`ItemSetRepo` refuses articles.** It groups equipment by the first word of its display name, and `The` clears the four-item threshold easily -- 19 items begin with it. 3.0 published a `The` set, which is the invented label decision 22 exists to refuse.
- `VendorRepo` carries a shop's map index rather than resolving it, which is what made 3.0's shop repository depend on a map repository in order to print a label.
