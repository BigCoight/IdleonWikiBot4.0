# Notes pass 2: every notes page, for what the game's files can supply

Date: 2026-09-29. All 36 Data: notes pages on the wiki, including those built
outside W6. The first pass (`W6-notes-audit.md`) covered values; this one looks
again at pictures, names and anything a game list or rule could supply.

## Done in this pass

| Page | What moved to the game | Notes before -> after |
|---|---|---|
| Coral Reef | Each fish's picture is the cage's `Fishie<i>` sprite; each coral's the reef's `Reef<Number2Letter[i+26]>1` picture (exported as Coral Reef Fish/Coral N, for upload) | 4 pictures -> 0; the coral names stay (`coralName`) |
| Tasks | Each merit shop purchase's picture is `TaskShopDesc[w][i][10]`: the item's own (10 exist on the wiki) or the game's picture of the id (37 exported as `Merit Shop <id>.png`, for upload) | 48 image= notes -> 0; two had Frostbite 6 and 7 swapped |

## Can come from the game, not yet done

| Page | Notes | Source in the game |
|---|---|---|
| Breeding | 26 spice icons | spice `k` is picture `CookingSpice<k>`; the spice and territory names stay the wiki's |
| Alchemy | 11 crop and spice icons | crop `id` is `FarmCrop<id>`, spice `k` `CookingSpice<k>` (for `{{Bubble}}`'s icon1) |
| Tome | about 90 displays | the entry's own words plus links: Data:Autolink terms |
| Skill Mastery | 9 displays | links: Data:Autolink |
| Caverns | 72 link= | links: Data:Autolink (to confirm per note) |
| Talent | 9 max, 43 source | to read: the talent level caps (a code rule) and where books come from (drop tables, the Library, the Dungeon shop) |
| Caverns | 28 approve, 5 reject | Justice outcomes the module does not draw: special cases in code (chests, per-day coins, returns), to read case by case |
| Caverns | 6 Gambit description/challenge | to check against HolesInfo |

## Stay the wiki's

- Companion (36 Pet Mart prices, 24 upgrade flags): the Pet Mart's stock and prices come from the server (`u.getShopData()`, `u.getLevelUpData()`), not the game's files.
- Coral names, Breeding territory and spice names, Star Signs numbering, Dungeon Items' worlds and achievements, Bonus Ballot types, Cooking's page names: the game has none of them.
- Editors' commentary (note=) on every page, footnotes and calculators.
- NPCNotes is a Cargo query page, not notes; Gem shop has one picture note; Spelunking and Sailing a few displays of the editors' own.
