# Task W1 — Publish the Royal Armory, Sushi Station and Pet Mart tables

**Model:** Opus · **Size:** M · **Touches:** `repos/misc/upgrades/armory_upgrade_repo.py`, `repos/world7/sushi*.py`, `core/wiki/data_pages.py`, `wiki/`, `Data:Companion notes`

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.** Every
wiki write in this task follows it: built on the live page, revision-guarded,
shown to the maintainer before it goes.

## What and why

Three hand-kept tables on the wiki have their data in the game, or partly in it.
Each moves onto the bot's arrangement: rows in `Module:X/data.json`, stored by a
`Data:` page, drawn by `Template:XTable`, with the wiki's own facts kept on the
wiki.

## 1. The Royal Armory, in the game's order

The Royal Armory section of [Royal Guardian](https://idleon.wiki/wiki/Royal_Guardian).

**Why the bot's order is wrong: measured on 1.22.** `ArmoryUpgradeRepo` lists
`ArmoryUpg` in table order (83 rows). The game draws the Armory through an order
list: every screen read is `CustomLists.ArmoryUpg[CustomLists.Research[43][slot]]`,
28 sites. `Research[43]` is already named `ArmoryUpgradeOrder` in
`overrides/names/section_indexes/Research.toml`, from the developer's note
`/43 - Royal Armory order of upgrades/`.

- It holds **69 of the 83** rows, all distinct. The 14 it leaves out: Kingdom
  Expansion 5–8; Plateau, Valley, Shimmerfin and World 8 Outpost PTS; Rat
  Breeding Protocol II; Guardian Loyalty; Smouldering Plateau, Spirited Valley,
  Shimmerfin Deep and World 8 Militia. The game does not show them.
- Column 6 is the total Armory level an upgrade unlocks at: `ArmoryUpgUNLOCKED`
  counts the rows whose `[6]` is at or below `ArmoryUpgTotal`.

Publish each row's position in the order list. A row the list leaves out is
still published, with no position, and the table does not draw it.

## 2. Sushi Station

The Sushi and Sushi Upgrades tables on
[Sushi Station](https://idleon.wiki/wiki/Sushi_Station). `SushiRepo` and
`SushiStationUpgradeRepo` already read `Sushi` and `SushiUPG`. Check the order
the game draws each in, as for the Armory, before trusting table order.

## 3. Pet Mart price on the Pets table

The maintainer's request: two columns on
[Data:Companion notes](https://idleon.wiki/wiki/Data:Companion_notes),
`crystalPrice` (Integer) and `inPetMart` (String or Boolean). The
[Pets](https://idleon.wiki/wiki/Pets) table shows the price where `inPetMart` is
true, and a dash otherwise.

**Find out first whether the game holds the price.** The bundle has
`TournyPetMart` assets, so the Pet Mart may be the Tournament's shop, with its
own table. If the game holds the price, the bot publishes it and the notes page
keeps only a manual override.

Adding columns changes `Template:CompanionNote`'s `#cargo_declare`: **Recreate
data** (the maintainer runs it), then null-edit `Data:Companion notes`.

## Open questions

1. **Pet Mart price:** published by the bot where the game holds it, with the
   notes columns only as an override? Or the columns as requested, filled by hand?
2. Whether the 14 rows outside the Armory order should appear anywhere, such as
   a collapsed "not yet in the game" table.

## Acceptance

- **Every number drawn through `{{Numdisplay}}` and every chance through
  `{{Chancedisplay}}`**, chosen per field as the guide's Numbers section says;
  an exact price written in full. A render shows no `<BAD NUMBER>` and no
  `1 in INF`.
- The Armory table on Royal Guardian lists the 69 upgrades in the game's order.
  A test pins the order to `Research[43]` on 1.22.
- Sushi and Sushi Upgrades are drawn from `data.json`, in the game's order.
- The Pets table shows a price or a dash for every pet.
- Every changed page is rendered and scanned for errors before the maintainer's
  go, and purged and re-checked after.
