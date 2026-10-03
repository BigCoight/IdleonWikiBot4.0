# W20 Part 1: what every capture holds of Limited Specials and the events

Read-only inventory for task W20, measured 2026-10-02 on all 220 captures:
`archive-old/` (167, labels `2021-04-02` to `O2.41`) and `archive/` (53, `1.00` to
`1.22`), in build order (`Archive.in_build_order`). Old-series values are read
from each capture's archived `data.json` (built 2026-10-01 by the current code);
new-series values from `generated/sections/<label>/`. The live pages were read
through `api.php` the same day: `Gem Shop/Limited Specials` revision 97601
(last editor Eleven), `Events/Shop` 93674 (Dancy29), `Events` 98815.

## 1. The two archives

- **No gap between the series.** The wiki's `Changelog/2025` runs `v2.41 -
  Summoning Bosses (July 6, 2025)` then `v1.00 - World 7 (November 6, 2025)`.
  `archive-old/versions.toml`'s comment "renumbered after 2.52" contradicts it;
  no capture states a version above 2.41.
- **The old series names no version on 64 captures**: they are labelled by
  date (`2021-04-02` … `2023-04-20`). From `O2.02` the bundle's own update
  title carries one (`SUMMONING_BOSSES_v2.41;NEW_UPDATE_PATCH_NOTES`).
- **A label's version and the game's title can disagree**: `O2.12b` is titled
  `Bonus_Voting_v2.12`; the wiki's changelog dates "Bonus Voting" as v2.13,
  July 27, 2024.
- **Builds no capture holds**: a version released and replaced between two
  captures is missing. Measured against the wiki's changelog from v1.60:
  1.84 (2023-06-17), 1.92 (2023-10-21), 2.13 and 2.14 (2024-07-27,
  2024-08-08) have no capture under their number. A Limited Specials lineup
  that lived only in such a build cannot be filled.

## 2. Limited Specials

**Where the game holds it.** `MTXinfo[1][5]`: the Usables tab's sixth panel,
eight slots. The panel's blurb
(`Limited_edition_special_offers!_These_will_change_every_few_weeks,…`) is
first in `2022-07-12`; the 41 captures before it have no Limited Specials. A
capture holds **only its current lineup**: the next lineup overwrites the
slots. A slot whose item is `Blank` is a leftover, not an offer
(`GemShopItem.sold`); the wiki lists none of them.

**Measured:** 220 captures, 49 distinct slot states, **44 lineups**:

- **32 in the old series**, from `2022-07-12` to `O2.41`. None is on the wiki:
  the page starts at November 6, 2025 (its first revision, 90690, is
  2025-11-30).
- **12 in the new series**, one to one with the page's 12 sections.

**Laid against the page.** 12 sections, 82 rows, 405 cells (name,
description, max purchases, base price, increment): **404 equal the
captures**. The one difference is the wiki's tooltip on Demon Horns ("This
item is actually Diamond Horns despite the in-game shop name display"),
a wiki-only fact. No contradiction.

**Changes inside a lineup** (the same offers, not a new lineup):

| From | To | Change |
| --- | --- | --- |
| `2023-02-11a` | `2023-02-14` | VALENSLIME BOXES added (590 gems, 20 max) |
| `O2.37` | `O2.37a` | `EquipmentRings37` renamed EMPEROR REENTRY → WORLD 6 KILLS RING |
| `1.00` | `1.00a` | HELPFUL POCKETWATCH added; the wiki's November 6, 2025 section lists all 5 |
| `1.06` | `1.06a` | `EquipmentNametag11` description replaced |

**Wiki-only facts on the page**: the 12 section dates, the 12 banner pictures
(`File:Gem Shop Limited Special <date>.png`), the Demon Horns tooltip, and the
pictures chosen per row (`Relic Chain.png` for Drop Rate Keychain,
`Buried Treasure Chest.png` for Storage Chest, `Diamond Horns.png` for Demon
Horns, `Deathbloom Flower Pendant.png` for Deathblossom Pendant).

**The 44 lineups.** Offer names are the shop's own. "Captures" counts the
builds in the run.

| # | Builds | Captures | Offers | Game's update title | Within-run change |
|---|---|---|---|---|---|
| 1 | 2022-07-12 – 2022-08-12 | 2 | 3: Random Wing Equip, Star Blobultye Keychain, Cosmic Candy |  |  |
| 2 | 2022-09-15 – 2022-12-27 | 7 | 3: Random Boss Obol, Dragonic Liquid Cauldron, Idle Skilling Keychain |  |  |
| 3 | 2023-01-10 – 2023-01-19 | 2 | 5: World 2 Killer Ring, World 3 Killer Ring, World 4 Killer Ring, Crescent Moon Exp Pendant, Cosmic Candy |  |  |
| 4 | 2023-01-30 – 2023-01-30 | 1 | 3: Random Hyper Obol, Random Cape Equip, 72 Hour Candy |  |  |
| 5 | 2023-02-11 – 2023-02-14 | 3 | 7: Random Hyper Obol, Cosmic Time Candy, Freebie Candy, Valenslime Boxes, Siege Captain Cap, Corgi Topper Hat, Paper Bag Hat |  | 2023-02-14 |
| 6 | 2023-02-23 – 2023-02-25 | 2 | 6: Ancient Artifact, Pair Of Pearls, Dragonic Liquid Cauldron, Valenslime Boxes, Random Boss Obol, World 4 Kill Ring |  |  |
| 7 | 2023-03-03 – 2023-03-27 | 5 | 6: Elemental Sorcerer Hat, Drop Rate Keychain, Galaxy Card Pack, Smolderin Card Pack, Cosmic Time Candy, Honk Ring |  |  |
| 8 | 2023-04-01 – 2023-04-20 | 4 | 7: Divinity Pearl, Holy Pearl, Random Hyper Obol, Bottled Wind, Dungeon Dice, World 4 Kill Ring, Purple Parasite |  |  |
| 9 | O1.81 – O1.85a | 14 | 8: Crescent Moon Pendant, Elite Class Swap, Large Exp Balloon, Cosmic Time Candy, 4 Star Cardifier, 5 Star Cardifier, Money Talks Chat Ring, Honk Chat Ring |  |  |
| 10 | O1.86 – O1.87a | 3 | 8: World 4 Kill Ring, Mob Respawn Keychain, 5 Star Cardifier, Hat Premiumifier, Random Hyper Obol, Cosmic Time Candy, Smolderin Card Pack, Siege Captain Cap |  |  |
| 11 | O1.88 – O1.89 | 4 | 8: Island Bottles, World 3 Kill Ring, Discount Balls, Elemental Sorcerer Hat, Crescent Moon Pendant, Bubble Chat Ring, Holy Pearl, 5 Star Cardifier |  |  |
| 12 | O1.90 – O1.91 | 4 | 8: Battle Trophies, The Classic, 5 Star Cardifier, Large Exp Balloon, Cosmic Time Candy, Random Hyper Obol, Random Cape Equip, Elite Class Swap |  |  |
| 13 | O1.91a – O1.91a | 1 | 8: Falloween Treats, Dragonic Cauldron, Arcade Ballz, 5 Star Cardifier, Borzoi Topper, Battle Trophies, Gold Pocketwatch, Silver Pocketwatch |  |  |
| 14 | O2.00 – O2.01a | 3 | 8: World 5 Kill Ring, World 4 Kill Ring, World 3 Kill Ring, World 2 Kill Ring, Random Hyper Obol, Crescent Moon Pendant, 5 Star Cardifier, Cosmic Time Candy |  |  |
| 15 | O2.02 – O2.03 | 2 | 8: Random Cape, Balling Nametag, Money Talks Chat Ring, Gold Pocketwatch, 72 Hour Candy Maybe, 5 Star Cardifier, Free Balls, Biggy Arcade Balls | Sneaking Expansion v2.02 |  |
| 16 | O2.04 – O2.07 | 10 | 8: Square Hyper Obol, Corgi Hat, 5 Star Cardifier, Elite Class Swap, World 5 Kill Ring, World 3 Kill Ring, Cosmic Time Candy, 4 Star Cardifier | The Tome v2.04 |  |
| 17 | O2.08 – O2.09a | 3 | 8: Deathblossom Pendant, Dragonic Cauldron, Random Cape, Cosmic Time Candy, World 4 Kill Ring, Random Hyper Obol, 5 Star Cardifier, Random Hyper Obol | Colosseum's End v2.08 |  |
| 18 | O2.1 – O2.1 | 1 | 8: 1 Hour Of Feathers, Megafeather Nametag, 5 Star Cardifier, Square Hyper Obol, World 3 Kill Ring, Cosmic Time Candy, Balling Nametag, Damage Nametag | Orion the Great Owl v2.1 |  |
| 19 | O2.1a – O2.12a | 4 | 8: 1 Hour Of Feathers, Megafeather Nametag, Elemental Sorcerer Hat, Gold Pocketwatch, Elite Class Swap, Random Hyper Obol, Cosmic Time Candy, 5 Star Cardifier | Poppy's Fisheroo v2.1 |  |
| 20 | O2.12b – O2.12b | 1 | 8: Golden Oyster, 75 Summer Coolers, 5 Star Cardifier, Cosmic Time Candy, Square Hyper Obol, Dungeon Card Pack, 2 Hours Of Feathers, 2 Hours Of Fish | Bonus Voting v2.12 |  |
| 21 | O2.20 – O2.20b | 3 | 7: Blinding Lantern, Random Hyper Obol, Elite Class Swap, Divinity Pearl, 72 Hour Candy Maybe, 5 Star Cardifier, Deathblossom Pendant | The Caverns Below v2.20 |  |
| 22 | O2.21 – O2.22b | 4 | 8: Equinox Pingy, Dragonic Cauldron, World 5 Kill Ring, 5 Star Cardifier, Baller Nametag, Free Chainz, Idle Keychains, Cosmic Time Candy | Endless Summoning v2.21 |  |
| 23 | O2.23 – O2.25 | 5 | 8: Elemental Sorcerer Hat, Crescent Moon Pendant, Honk Chat Ring, 2 Hour Lantern, Siege Captain Hat, Smolderin Card Pack, Drop Rate Keychain, Cosmic Time Candy | Justice Monument v2.23 |  |
| 24 | O2.26 – O2.28a | 11 | 8: Deathbringer Hood, Deathblossom Pendant, 5 Star Cardifier, World 5 Kill Ring, Low Tier Ribbon, High Tier Ribbon, Super Tier Ribbon, Square Hyper Obol | DEATH BRINGER v2.26 |  |
| 25 | O2.29 – O2.30 | 3 | 8: Emerald Bling Pendant, Giant Violet Cape, Giant Starflower Cape, 72 Hour Candy Maybe, Elite Class Swap, 5 Star Cardifier, Super Tier Ribbon, 5 Star Cardifier | UPGRADE VAULT II v2.29 |  |
| 26 | O2.31 – O2.32 | 3 | 8: 2 Hour Lantern, 2 Hour Lantern, 2 Hour Lantern, 2 Hour Lantern, 2 Hour Lantern, 2 Hour Lantern, 2 Hour Lantern, 2 Hour Lantern | NEW CAVERNS v2.31 |  |
| 27 | O2.34 – O2.34d | 5 | 8: Rupie Slug, Equinox Penguins, Deathblossom Pendant, Dragonic Cauldron, Random Hyper Obol, 5 Star Cardifier, Square Hyper Obol, Cosmic Time Candy | WISDOM MONUMENT v2.34 |  |
| 28 | O2.35 – O2.36c | 8 | 8: Windwalker Hood, Aethermoons, Exalted Stamps, World 5 Kill Ring, World 4 Kill Ring, Super Tier Ribbon, Cosmic Time Candy, Freebie | WINDWALKER CLASS v2.35 |  |
| 29 | O2.37 – O2.37a | 2 | 8: Lifetime Tickets, World 6 Kills Ring, Single Entry, 5 Star Cardifier, Biggy Arcade Balls, Free Balls, 72 Hour Candy Maybe, Elite Class Swap | W6 EMPEROR BOSS v2.37 | O2.37a |
| 30 | O2.38 – O2.38b | 3 | 8: Complete Class Redo, Rupie Slug, Cosmic Time Candy, Emerald Bling Pendant, Dragonic Cauldron, Insta Onyx Statue, Random Hyper Obol, Spirit Card Pack | SUMMER EVENT v2.38 |  |
| 31 | O2.40 – O2.40a | 2 | 8: Arcanist Crown, Arcane Rock, Super Tier Ribbon, Cosmic Time Candy, Elite Class Swap, 5 Star Cardifier, Square Hyper Obol, Random Hyper Obol | ARCANE CULTIST v2.40 |  |
| 32 | O2.41 – O2.41 | 1 | 8: Cosmic Balls, Emerald Bling Pendant, Deathbringer Hood, Windwalker Hood, 5 Star Cardifier, Money Talks Chat Ring, Dragonic Cauldron, Super Tier Ribbon | SUMMONING BOSSES v2.41 |  |
| 33 | 1.00 – 1.01a | 9 | 5: Stamina Battery, Stamina Battery, Megafeather Nametag, Balling Nametag, Helpful Pocketwatch | WORLD 7 v1.00 | 1.00a |
| 34 | 1.02 – 1.02 | 1 | 8: Blubbery Icecream, Cosmic Time Candy, 5 Star Cardifier, Insta Onyx Statue, Super Tier Ribbon, World 6 Kills Ring, Demon Horns, Square Hyper Obol | BUBBA THE SEAL v1.02 |  |
| 35 | 1.03 – 1.04c | 8 | 8: Pardoned Turkey Hat, Steam Cap, Apple Launch Hat, Siege Captain Hat, Elemental Sorcerer Hat, Deathbringer Hood, Windwalker Hood, Arcanist Crown | HAROLDS HAT RACK v1.03 |  |
| 36 | 1.05 – 1.05a | 2 | 8: Research Papers, 5 Star Cardifier, Random Hyper Obol, World 6 Kills Ring, Deathblossom Pendant, Cosmic Time Candy, Research Papers, Balling Nametag |  |  |
| 37 | 1.06 – 1.08 | 4 | 8: Research Papers, Giant Rose Cape, Giant Violet Cape, 3Rd Anni Nametag, Strawberry Hat, Dainty Brim Hat, Celebrate Mane Hat, Nightshade Nametag | Valenslimes Day v1.06 | 1.06a |
| 38 | 1.09 – 1.09a | 2 | 4: Edible Coins, Megafeather Nametag, Aethermoon Nametag, Spring Flowers Nametag | Goldrush Event v1.09 |  |
| 39 | 1.10 – 1.13 | 6 | 6: Sushi Station Fuel, Sushi Station Fuel, 5 Star Cardifier, 72 Hour Candy Maybe, Sushi Station Bucks, Sushi Station Bucks | Sushi Station v1.10 |  |
| 40 | 1.14 – 1.17b | 7 | 4: 2 Hour Lantern, 2 Hour Lantern, 2 Hour Lantern, 2 Hour Lantern | NEW CAVERNS v1.14 |  |
| 41 | 1.18 – 1.18c | 4 | 8: 6 Star Cardifier, 5 Star Cardifier, Balling Nametag, 2 Hour Lantern, Windwalker Hood, Legend Tier Ribbon, Super Tier Ribbon, Research Papers |  |  |
| 42 | 1.19 – 1.19b | 3 | 7: Storage Chest, Summer Shovel Nametag, Summer Cooler, Demon Horns, 6 Star Cardifier, Arcanist Crown, Deathblossom Pendant |  |  |
| 43 | 1.20 – 1.21 | 6 | 7: Legion Commander Hat, Cosmic Time Candy, World 6 Kills Ring, Legend Tier Ribbon, 5 Star Cardifier, 6 Star Cardifier, Exalted Stamps |  |  |
| 44 | 1.22 – 1.22 | 1 | 8: Insta Operation, Insta Operation, Emerald Bling Pendant, Arcanist Crown, 5 Star Cardifier, Drop Rate Keychain, Equinox Penguins, Square Hyper Obol |  |  |

## 3. The events

**What reads where.** The event repositories built from the archived
`data.json`:

| Kind | Read from | Not read before |
| --- | --- | --- |
| Running event, server key, end epoch (`RunningEventRepo`) | all 167 | (`2021-06-27` is the first key) |
| Shop lineup and prices (`EventShopLineupRepo`, `event_shop.json`) | `O2.12b` on | no shop before Summer Break 2024 |
| Minigame prizes (`EventMinigamePrizeRepo`) | `O2.24` on | 126 captures |
| Minigame odds as shown (`_GenINFO[242]` string) | `O2.34b` on | — |
| Box loot (`EventBoxRepo`) | `2023-02-11` on | 53 captures |
| Box drop item (`EventBoxDropRepo`) | 83 captures | 84 |

**The wheel's odds before `O2.34b` are in the code, as angle slices**, not as
the percentage string the reader takes: `O2.24` (Giftmas 2024)
`2.5>=this._DN1?1:40.3>=this._DN1?2:110>=…?3:197.8>=…?4:345>=…?5:349.1>=…?0:360>=…?1`.
A tier's chance is its share of 360°. Laid against the wiki:

| Edition | Tier 1 – 6 from the angles | The wiki |
| --- | --- | --- |
| Giftmas 2024 (`O2.24`) | 0.011389, 0.037222, 0.105, 0.193611, 0.243889, 0.408889 | 0.0114, 0.0372, 0.1050, 0.1936, 0.2439, 0.4089 |
| Valenslimes Day 2025 (`O2.28`) | 0.011083, 0.060861, 0.141944, 0.1375, 0.271667, 0.376944 | 0.0111, 0.0609, 0.1419, 0.1375, 0.2717, 0.3769 |

No reader takes them today.

**Old-series editions, by the server key the event status tests.** End is the
code's epoch (UTC).

| Edition (the wiki's name) | Key, end | Captures | Shop | Minigame | Boxes read |
| --- | --- | --- | --- | --- | --- |
| Summer Break 2021 | `Summer`, 2021-07-19 | `2021-06-27` – `2021-11-29` (13) | — | — | — |
| Giftmas 2021 | `Winter`, 2022-01-01 | `2021-12-12` – `2022-04-13a` (13) | — | — | `Xmas2021` (`Quest64`) only from `2023-02-11` |
| Easter 2022 | `Easter`, 2022-05-01 | `2022-04-21` – `2022-07-12` (9) | — | — | eggs (`Quest42`–`44`) only from `2023-02-11` |
| iOS Release 2022 | `iOS`, 2022-09-22 | `2022-08-12` – `2023-02-11a` (13) | — | — | `iOSbox` (`Quest70`) from `2023-02-11` |
| Valenslimes Day 2023 | `love`, 2023-02-24 / 02-25 | `2023-02-14` – `O1.82a` (21) | — | — | `Quest39`, `Quest40` |
| Spring Splendor 2023 | `spring`, `springFR`, 2023-06-12 | `O1.82b` – `O1.88a` (10) | — | — | `Quest75` (changed at `O1.82c`) |
| Summer Break 2023 | `SummerOn`, 2023-08-28 | `O1.88b` – `O1.91` (6) | — | — | Cooler `Quest49` (1st form), Oyster `Quest50` |
| Falloween 2023 | `FallOn`, 2023-11-06 | `O1.91a` – `O2.05` (13) | — | — | Treat `Quest79` |
| Anniversary 2024 | `AnniOn`, 2024-04-22 | `O2.05a` – `O2.12a` (11) | — | — | `Quest85` (1st form) |
| Summer Break 2024 | `SumOn`, 2024-08-26 | `O2.12b` – `O2.23a` (10) | 4 | — | Cooler (2nd form), Golden Oyster `Quest88` (1st) |
| Giftmas 2024 | `WintoOn`, 2025-01-03 | `O2.24` – `O2.27a` (12) | 4 | wheel prizes; odds in angles | Present `Quest92`, Gold `Quest91`, Oyster (2nd) |
| Valenslimes Day 2025 | `ValOn`, 2025-02-24 / 02-25 | `O2.28` – `O2.34a` (10) | 4 | wheel prizes; odds in angles | Choco `Quest40` (3rd form) |
| Anniversary 2025 | `BabaBooeyOn`, 2025-04-22 | `O2.34b` – `O2.37a` (13) | 8 | live, odds read | `Quest85` (2nd form) |
| Summer Break 2025 | `SummerFRlessgo`, 2025-06-26 | `O2.38` – `O2.41` (6) | 8 | live, odds read | Cooler (3rd form), Oyster (3rd) |

- **Box tables change between editions**: the Summer Cooler has three forms
  (`O1.88b`, `O2.12b`, `O2.38`), the Choco Box three (`2023-02-14`, `O1.82b`,
  `O2.28`), the Anniversary Box two (`O2.05a`, `O2.34b`), the Golden Oyster
  three. So an older edition's box is not the one a later build holds.
- **Two first readings are suspect**: `Quest40` reads 180 rows at
  `2023-02-14` and 15 from `O1.82b`; `Quest70` 231 at `2023-02-11` and 33 from
  `O1.82b`. To be verified before anything is drawn from them.
- **Editions no capture ran**: Valenslimes Day 2021 (the archive starts
  2021-04-02), Easter 2021 (the `2021-04-08` capture tests no server key),
  Falloween 2021, Giftmas 2020. Their pages stay the wiki's.
- **Summer Break 2025** is drawn today from `1.00` (Buried Treasure only). The
  old series ran it: `O2.38` holds its shop, live minigame with odds, cooler
  and oyster.

## 4. The event shop across both series

12 editions: 5 in `archive-old` (`O2.12b`, `O2.24`, `O2.28`, `O2.34b`, `O2.38`;
their `event_shop.json` records are written) and 7 in `archive` (`1.00e`,
`1.04`, `1.06`, `1.09`, `1.13`, `1.19`, `1.20c`). `EventShopHistoryRepo` reads
`archive/` only, so it holds 7 of the 12.

Laid against `Events/Shop`'s Source column (44 rows read): **21 agree**. The
other 23 are editions the game shows and the wiki does not list, for example
Supreme Wiring: the wiki has Giftmas 2024 and Anniversary 2026; the captures
also have Cropfall 2025. One naming difference: the end epoch of Giftmas 2024
(`WintoOn`) is 2025-01-03, so an edition's year is not its end's year.

## 5. Order

The `Events/Shop` page waits for W16's merge (`event_shop.py`,
`Data:Event Shop Notes`, `Module:EventShop` on the wiki already).
