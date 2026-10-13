# Notes survey: Cargo note templates, wiki names, kept notes

Read-only, measured 2026-10-14 on the live wiki (api.php) and the 1.22 build.

## Counts

- `notes_audit.py --render`: 150 pages, 2,868 note values; 70 flagged, 70 kept, 0 failing.
- `render_diff.py`: 493 articles over 52 notes pages, 0 failed. `classify.py` per value:

| Class | Values | Meaning |
|---|---|---|
| cargo | 512 | a Cargo note template's value (not reached by the render diff: emptying a page leaves its stored rows) |
| adds | 978 | shows where the game draws nothing |
| replaces | 420 | replaces a game cell with other words |
| names | 286 | replaces a game placeholder (`Basic 1`, `Rank 7`, `Attack 1`) |
| presentation | 237 | pictures, placement, `hide`, raw rows |
| repeats | 111 | the game cell with near-same words (ratio 0.6 or more) |
| unseen | 324 | no rendered cell holds it (rows no article draws, links, pictures) |

Largest pages: Skilling Bonus 490 (164 added rows), Worlds 376, Farming 330, NPC and quest pages 183,
Cooking 161, Area 154, Star Signs 137, Companion 100, Dungeon 97, Tome 95, Talent 81, Tasks 52.

## Incorrect values

| Where | Shown | The game | Code |
|---|---|---|---|
| `Module:Talent/data.json`, Toilet Paper Postage | max level 1 | `max(1, Stamp Tramp bubble level + MealBonus("TPpete"))` | `SkillLevelsMAX[625] = Math.floor(Math.max(1, CauldronInfo[3][5] + MealBonus("TPpete")))` |
| `Module:Talent/data.json`, Tick Tock book; `Data:Alchemy Notes` shop1 5 | level 4-204 | `4·randomInt(1,26)` (4-104); with dream `d_8` done, 25% to 101-150, then 25% to 151-204 | the Liquid Shop's reward `"4"`, `"3621"+level` |
| `Data:Worship Notes` totem 1 (shown on Worship and Worlds) | Goblin Gorfest | Goblin Gorefest | `RANDOlist[10][0]` |
| `Data:Skilling Notes` Bug15; `Data:Worlds Notes` Plastic Basin | Litterbug Nest | Litter Nest | `BugNest15.Name` |
| `Data:Worlds Notes` Balloon Bay | Prehistium Ore (Mining) | Prehistrium | ore name |
| `Data:Worlds Notes` KattleKruk's Volcano | Kattlecruk | Kattlekruk | monster name |
| `Data:Worlds Notes` Doodle Reef | Seaweed Logs (Chopping), linking `[[Chopping]]` | Ancient Seaweed (Choppin) | tree name |
| `Data:Tome notes` | Highest Drop **Rarity** Multi | Highest Drop **Rate** Multi | `na.Tome` |
| `Data:Area Notes` names (5) | Chillsnap Colosseum, Amarok Arena, Castle Interior, Efaunts Tomb, The Ol Straightaway | Coldsnap Colosseum, End Of The Road, Emperor's Castle, Efaunt's Tomb, The Ol' Straightaway | `MapDispName` |
| `Data:Killroy Notes` rooms 107, 110, 111 | + Talent Drops, Dungeon Drops, Pearl Drops | Talent Point drops, Dungeon Credit drops, Pearl drops | room names |
| `Data:Tesseract Notes` Fractal Tesseract | a calculator from 1.00x | (1 + {0.01 per level})x, drawn | (left from the last sweep) |

## Cargo note templates (512 values)

| Template | Values | Game fact | Repeats | Wiki's own, kept |
|---|---|---|---|---|
| TalentNote | 81 | max 3 (Book of the Wise, Fist of Rage, Quickness Boots: `100 +` three boosters, held by `talent_cap_boosters`; the cap number is not computed); source 1 (Tick Tock, once the book is fixed) | max 1 (Toilet Paper Postage `-`, unused: data wins) | note 75: about 40 rules to trace (steps, durations, caps, skill lists), the rest strategy, links, warnings; source 1 (Tiptoe: how to unlock) |
| TomeNote | 95 | note 1 ("includes Star Talents", to trace) | display 3 with no link (Drop Rarity, Coral Reef Upgrades, Talent Max LV) | display 91: the game's text with the wiki's links (5 of them say "3D Printer") |
| TasksNote | 52 (page text, no Cargo table) | Merit Shop "4-40% To drop 1 Key" (merit row) | | 51 hints, places, controls |
| NPCNote | 73 | appearance conditions 2 (Woodsman Lv. 5 Choppin, Nebulyte level 100 Maestro); prices 2 (Mr Pigibank, Town Marble) | | introductions and places |
| QuestNote | 110 | Crystalswine 2, 3 (per-monster counts; their sums, 59 and 168, match the requirement); Hoggindaz 1 (refinery use); Yondergreen 4 (drop 1:120); Loominadi 2 (light blue is level 5); Gobo 4 (the 15 is minutes) | Pirate Porkchop 1-4, Shuvelle 5 (a picture of the requirement) | hints, places, videos |
| CompanionNote | 100 | | | Pet Mart price and stock 72 (server data, decision 264); `hasUpgrade` 26 (the game marks no release); note 1, colour 1 |
| GemShopNote | 1 | | | picture |

No check reads a Cargo value against the data: `notes_audit` tests only whole game strings, and the render
diff cannot empty a Cargo table.

## Wiki names, checked again for a game name

| Set | Notes | The game's name |
|---|---|---|
| Worship totems | 8 | 1-5 in `RANDOlist[10]` (Goblin Gorefest … Clash of Cans); 6-7 the list says `Tower_Defence_6/7`, the achievements name them (Citric Conflict, Breezy Battle); 8 none |
| Catching wikiName (Skilling) and Worlds catching features | 13 + 13 | every nest: `BugNest1`…`15` `.Name` (Fly Nest … Litter Nest) |
| Equinox Valley area (Skilling) | 3 | `MapDispName` |
| Dungeons enhancer types | 3 | the item names (Weapon, Armor, Jewelry Enhancer) |
| Farming crops | 330 | none (`Basic 1`, `Mushie 1`, `Glassy 1`); "Mushroom 1" notes reword the game's `Mushie 1` |
| Area labels | 140 | none |
| Boss attacks 21, Worship ranks 17, Coral Reef corals 4, Arcade buckets/rewards 17, Minigames 12, Cooking plates 160, Vial colours 13, Gaming plants 9, Breeding eggs 11, Star Sign numbers 81, Gallery 3, Construction 5 | | none (words found are unrelated item or text matches) |

## Rule remarks not yet read

Talents about 40, Sneaking emporium 7, Guild tasks 5 (`TaskProgress(...,"Guild",n)` in 37 handlers),
Laboratory 5, Caverns lamp wishes 5, bell 2, harp 3, studies 1, schematics 1, Card Pack 3, Equinox upgrades 12,
Killroy shop 1, Bubba 1. Each is a search in the bundle for its expression.

## Skilling Bonus

164 rows added by notes (490 values: name, system, text): bonus sources no bonus list reads from the code.

## Hidden rows and pictures

Worlds `hide` 17, Worlds `img` 130, Post Office `picture` 24 (file names such as `Fight Shipment`), 9
single pictures elsewhere. The guide: a row's picture comes from the subject's file mapping.
