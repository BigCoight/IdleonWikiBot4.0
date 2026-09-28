# Notes pass 2: every notes page, for what the game's files can supply

Date: 2026-09-29. All 36 Data: notes pages on the wiki, including those built
outside W6. The first pass (`W6-notes-audit.md`) covered values; this one looks
again at pictures, names and anything a game list or rule could supply.

## Done in this pass

| Page | What moved to the game | Notes before -> after |
|---|---|---|
| Coral Reef | Each fish's picture is the cage's `Fishie<i>` sprite; each coral's the reef's `Reef<Number2Letter[i+26]>1` picture (exported as Coral Reef Fish/Coral N, for upload) | 4 pictures -> 0; the coral names stay (`coralName`) |
| Tasks | Each merit shop purchase's picture is `TaskShopDesc[w][i][10]`: the item's own (10 exist on the wiki) or the game's picture of the id (37 exported as `Merit Shop <id>.png`, for upload) | 48 image= notes -> 0; two had Frostbite 6 and 7 swapped |

| Breeding | Territory i forages spice i (the game sets `CookingSpice<i>`); each spice is its picture (27 exported as `Cooking Spice N.png`, for upload), named after its territory, whose name the spices table reads from the Territory Fights notes | 52 -> 26 (the territory names) |
| Alchemy | A crop is its `FarmCrop<id>` picture (already on the wiki), a spice its territory (Breeding's notes), the game's "Not Yet" filler its item id; the item materials by name | 30 -> 5 (the editors' caps) |

## Can come from the game, not yet done

| Page | Notes | Source in the game |
|---|---|---|
| Alchemy | 5 caps ("Capped at 50%") | the bubble bonus rules in code |
| Tome | about 90 displays | the entry's own words plus links: Data:Autolink terms |
| Skill Mastery | 9 displays | links: Data:Autolink |
| Caverns | 72 link= | links: Data:Autolink (to confirm per note) |
| Talent | 9 max, 43 source | star books drop as `TalentBook1` with a coded quantity (first digit n, then n digits of the TalentOrder index, then the max level: 3618100 is TalentOrder[618], max 100) from MonsterDrops, DropTables and quest rewards; DungFlurboShop rows name their talent; the VIP Library is to locate. A new repository and the talent pages' Cargo reading it: offered as its own task |
| Caverns | 28 approve, 5 reject | the data holds each verdict's immediate effect; the deferred ones (coins per day for 10 days, returns on lost coins) are code branches keyed on the case, from JusticeAccept/JusticeReject (HolesInfo[62]): offered as its own task |
| Caverns | 6 Gambit description/challenge | to check against HolesInfo |

## Stay the wiki's

- Companion (36 Pet Mart prices, 24 upgrade flags): the Pet Mart's stock and prices come from the server (`u.getShopData()`, `u.getLevelUpData()`), not the game's files.
- Coral names, Breeding territory and spice names, Star Signs numbering, Dungeon Items' worlds and achievements, Bonus Ballot types, Cooking's page names: the game has none of them.
- Editors' commentary (note=) on every page, footnotes and calculators.
- NPCNotes is a Cargo query page, not notes; Gem shop has one picture note; Spelunking and Sailing a few displays of the editors' own.
