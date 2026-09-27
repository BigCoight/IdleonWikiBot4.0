# Wiki tables

Every table in the wiki's main namespace, for W6: its kind, its subject, the
repository that holds it, and its rows against the game. The measured sections
below the marker are written by `.claude/scratch/w6_inventory.py`; a rerun
rewrites them and keeps this part. `--refresh` reads the wiki again; without it
the script re-counts from its cached reads in `generated/cache/w6_inventory/`.
One record per table is in [`wiki-tables.json`](wiki-tables.json).

## Proposed order for part 2

A family goes first when the bot holds every repository its tables need and
the rows kept by hand are many; readers break ties. Missing rows do not order
the work: no family in scope misses more than 9 game rows, and a conversion
closes a family's gaps wherever it falls. Page size is W2's measure.

| # | Family | Kind-1 rows, repository held | Kind-1 rows, repository needed | Absent | Size (bytes) | Linked from | Reason |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | Classes and class systems | 314 | 112 | 5 | 95,741 | 511 | The most-linked family. Wind Walker, Arcane Cultist and Death Bringer are one shape (an upgrade tree: name, bonus, cost), from `CompassUpgradeRepo`, `TesseractUpgradeRepo`, `GrimoireUpgradeRepo` and `TitanRepo`: a first batch that sets the module pattern on three pages. Wind Walker holds 11 Compass rows in a comment (`Abomination Slayer XXXVI`–`XLVI`). |
| 2 | Tasks and merit shops | 775 | 0 | 2 | 86,422 | 90 | The largest held set with nothing to build: `TaskDescriptionRepo`, `TaskShopDescRepo`, `TaskUnlocksRepo`. Seven pages share `Tasks/row` (599 calls), `Meritshop/row` (48) and `Taskunlocks/row` (104), so it is also the first answer to question 3. |
| 3 | World 4 skills | 402 | 153 | 9 | 155,128 | 231 | Cooking, Breeding, Laboratory, The Rift: ten repositories held; the largest family by size; 9 absent (two meals the page names by older names, three rift monsters, two pet upgrades, one rift bonus, one territory). |
| 4 | World 7 systems | 708 | 197 | 1 | 130,762 | 164 | The newest world, changed by every patch. The Button's 500 rows come from `ButtonTaskRepo`'s 57 tasks and their cycles. |
| 5 | World 6 skills | 326 | 514 | 6 | 149,271 | 132 | Farming, Sneaking, Summoning. The held tables first; crops (330 rows) and summoning battles (107) wait for their repositories. |
| 6 | Account upgrades and minigame shops | 390 | 258 | 0 | 132,761 | 247 | Upgrade Vault, Equinox, Weekly Battles, Killroy, Guilds, Arcade. |
| 7 | Alchemy | 226 | 87 | 1 | 97,413 | 412 | `BubbleRepo` (bubbles and the Liquid Shop) and `SigilRepo`. The four cauldron pages draw `{{Bubble}}` calculator cards: the batch keeps the calculator. |
| 8 | Dungeons | 201 | 117 | 4 | 52,342 | 225 | Seven dungeon repositories held; of the four absent, three are Flurbo shop keychains the page names by tier. |
| 9 | Star signs | 155 | 6 | 0 | 18,712 | 48 | One page of 147 rows, `StarSignRepo` and `ConstellationRepo`. |
| 10 | Maps and mechanics | 120 | 561 | 0 | 112,406 | 465 | Portal Requirements (113 rows, `MapPortalsRepo`) first. Worlds' 481 rows need an area-features repository, and each of its 133 tables stores one `AreaData` row whose hand-placed map coordinates `Module:Area` (334 pages) and `Module:AreaMapDisplay` (338) read: kind 2 inside a kind-3 store. |
| 11 | The rest with a repository held | 672 | 887 | 2 | | | World 3 skills 138, Boss and NPC dialogue 122 (`NpcRepo`, `QuestNameRepo`, both already published), Gem Shop 144 (`GemShopRepo`, already published), Item pages 65 (`DetDropsRepo`, with the sources-and-drops job), Items/cards/obols 50, Post Office 48, Colosseum 48, World 5 skills 37, World 1–2 skills 20. |

Outside this order: Events (W3: 657 kind-1 rows, 60 kind-2), The Caverns and
Sailing (W2: 296 held, 453 needed, 18 absent), stat sources across systems
(188 kind-2 rows, after question 2 is settled), and kinds 3 and 4.

### Families that need a repository the bot does not have

Kind-1 rows with no repository, 4,049 in 407 tables, under 76 needs. The
largest:

| Need | Rows | Tables | Articles |
| --- | ---: | ---: | ---: |
| Events (W3) | 655 | 44 | 11 |
| Area features: stations and NPCs per area (Worlds) | 481 | 133 | 1 |
| The Caverns (W2) | 437 | 28 | 5 |
| Tables derived from a game formula (costs and levels by step) | 333 | 22 | 15 |
| Crops (Farming) | 330 | 7 | 1 |
| Skill mastery bonuses (The Rift), one table on each skill page | 171 | 24 | 21 |
| Colosseum waves | 141 | 6 | 6 |
| Post Office orders | 118 | 6 | 1 |
| Summoning battles | 107 | 8 | 1 |
| Boss dialogue | 88 | 12 | 4 |
| Skilling resource nodes | 55 | 5 | 4 |
| Card pack odds, anvil points | 52 each | 5, 2 | 1 each |

One repository for skill mastery serves 21 pages; the formula-derived tables
need the formula, not a repository, and are drawn by computing it.

## The three questions

### 1. Order: by rows held by hand with the repository ready, readers breaking ties

The first five families by each measure, from the inventory:

| Rank | By rows absent against the game | By page size | By readers (articles linking) | By kind-1 rows held by hand, repository ready |
| ---: | --- | --- | --- | --- |
| 1 | The Caverns, 13 (W2) | World 4 skills, 155,128 | World 1–2 skills, 1,003 | Tasks and merit shops, 775 |
| 2 | World 4 skills, 9 | World 6 skills, 149,271 | Items, cards and obols, 659 | World 7 systems, 708 |
| 3 | World 6 skills, 6 | Events, 137,026 (W3) | Classes and class systems, 511 | World 4 skills, 402 |
| 4 | Classes, 5; Sailing, 5 (W2) | Account upgrades, 132,761 | Maps and mechanics, 465 | Account upgrades, 390 |
| 5 | Dungeons, 4 | World 7 systems, 130,762 | World 3 skills, 418 | World 6 skills, 326 |

- **Absent rows** no longer separate the families: the prior sweep's leader,
  Spelunking (31 absent on 1.21), now draws its tables from `Module:Spelunking`
  and Cargo and keeps two typed tables, of 6 and 7 rows. By this measure W2's pages come first, and they are out of
  scope.
- **Page size** ranks the pages W2's include limit concerns, not the work W6
  finishes.
- **Readers** put World 1–2 skills first on 20 held rows: Smithing's 514 links
  convert little.
- **Rows held with the repository ready** measure what a batch can convert
  without building anything. The proposed order follows it, with Classes
  first: it is the most read of the families with ready repositories and three
  pages of one shape, which fixes the module pattern before the larger
  families.

### 2. Kind-2 data: a note on the entity's page, otherwise a `Data:` page of row-template calls

Kind 2 is 66 tables, 485 rows, on 30 articles. The largest are Gem
Shop/Limited Specials (81 rows in 12 tables, last edited 2026-09-24), Drop Rate
(74), Gem Shop (55), Coins (43) and Gold Pocketwatch/Applications (41).

- **A row about an entity that has an article** stays on that article as a note
  template storing a Cargo row, the pattern already live: `NPCNote` on 73 NPC
  pages, `QuestNote` on 48, `ItemWrittenSourceStore` on 808 item pages.
- **A list with no entity page** (dated offers, dig locations, compilations of
  a stat's sources) is a `Data:X` wikitext page of row-template calls, one call
  per row, shown by transclusion. Cargo only where another page queries the
  rows.

The same real row in each form: Gem Shop/Limited Specials, table "September 18,
2026 – Current", row 1.

| Form | The row |
| --- | --- |
| As typed today | `\|[[File:Insta Operation.png\|50px]]\|\|Insta Operation\|\|FREEBIE! Instantly gives you +1 operation attempt at the Jelly Operator minigame! Free surgery, what could go wrong?\|\|5\|\|'''Base:''' 1<br/>'''Total:''' 5` |
| JSON page | `{"image": "Insta Operation.png", "name": "Insta Operation", "description": "FREEBIE! Instantly gives you +1 operation attempt at the Jelly Operator minigame! Free surgery, what could go wrong?", "max": 5, "base": 1, "total": 5},` |
| Lua data module | `{image = "Insta Operation.png", name = "Insta Operation", description = "FREEBIE! Instantly gives you +1 operation attempt at the Jelly Operator minigame! Free surgery, what could go wrong?", max = 5, base = 1, total = 5},` |
| `Data:` page of calls | `{{LimitedSpecial/row\|image=Insta Operation\|name=Insta Operation\|description=FREEBIE! Instantly gives you +1 operation attempt at the Jelly Operator minigame! Free surgery, what could go wrong?\|max=5\|base=1\|total=5}}` |

- JSON and Lua quote and escape every string and separate rows with commas; a
  stray quote or a missing comma makes the whole page unreadable to the module.
  The wiki refuses to save a module with a Lua syntax error, so a slip in Lua is
  caught but the editor must fix Lua to save.
- A call is the form editors type today on 41 articles (`Sources/datarow`, 875
  calls) and 174 enemy pages (`DropTable`, 713 calls). A mistyped argument
  breaks one row, not the page, and the row keeps its wiki markup (`'''Base:'''`,
  links, `{{ItemDisplay}}`) without escaping.
- Kind-2 lists are small: the largest is 81 rows, well inside the include limit
  that makes one call per row a problem for W2's pages.

### 3. Row templates with many callers: one `#invoke` for game rows; calls kept for the wiki's own rows and for stores others read

| Template | Calls | Articles | Transcluded in | Kind of its rows | Stores | Read by | The game's rows |
| --- | ---: | ---: | ---: | --- | --- | --- | --- |
| `Tasks/row` | 599 | 7 | 7 | 1 | nothing | — | `TaskDescriptionRepo`, 120 |
| `FarmingCrops/row` | 330 | 1 | 1 | 1 | nothing | — | none yet (crops) |
| `Compass/row` | 160 | 1 | 1 | 1 | nothing | — | `CompassUpgradeRepo`, 172 |
| `Achievements/row` | 268 | 6 | 7 | 3 | `Achievements`, 268 rows | nothing | `AchievementRepo`, 268 |
| `Sources/datarow` | 875 | 41 | 63 | 3 (633), 1 (234), 2 (8) | `ExtraSourceData`, 1,211 rows | `Module:SourcesQuery`, on 82 pages | the sources job |
| `DropTable` | 713 | 174 | 179 | 3 | `NormalDropTables`, 1,392 rows | 53 pages and modules | the sources job |

- **Kind-1 row templates are called only by the articles that hold their
  rows** (`Tasks/row` 7 of 7, `Compass/row` 1 of 1, `FarmingCrops/row` 1 of 1).
  One `#invoke` per table replaces the run of calls and leaves nothing
  depending on the template.
- **Feeding the calls from data** would have the bot rewrite article wikitext
  on every run, which the guide allows only as a one-off edit, and keeps one
  template expansion per row against the include limit.
- **Editor columns survive as kind 2.** `Tasks/row`'s fifth argument is an
  editor's note (`{{Tasks/row|1|Defeat a total of 2K monsters. ...|5|1|Kill
  2,000 Monsters}}`): the batch carries it word for word as a note beside the
  module's rows.
- **Stores stay until their readers move.** `Sources/datarow` and `DropTable`
  fill tables `Module:SourcesQuery` reads on 82 pages; they are the
  sources-and-drops job. `Achievements/row` stores 268 rows that nothing
  queries and `AchievementRepo` holds all 268: it converts like kind 1.

<!-- generated:start -->
Measured 2026-09-27 on the live wiki through `api.php`, against build 1.22, by `.claude/scratch/w6_inventory.py`. Every main-namespace article that is not a redirect was read.

## Counts

| Measure | Count | Brief (2026-09-27) |
| --- | ---: | ---: |
| Main-namespace articles, not redirects | 4,023 (all read) | 4,014 |
| Articles holding any table (patch notes included) | 1,311 | |
| … of which only patch notes | 847 | |
| Articles holding a table of kind 1, 2 or 3 | 456 | |
| Articles holding a table of kind 1 or 2 | 176 | 174 |
| … outside W2 and W3 | 155 | |
| Tables, patch notes excluded | 1,299 | |
| Typed wikitables (`{\|` with class `wikitable`) and their typed rows | 459 / 5,418 | 543 / 6,380 |
| Rows typed as row-template calls | 6,813 | 4,686 |
| Patch-note tables and rows (kind 4, counted apart) | 6,261 / 138,059 | |
| Unclassified tables | 0 | |

Differences from the brief follow from the definitions here: a table is any `{|` table, a table opened by a head template, a run of row-template calls, or a table inside a template argument; patch-note tables are counted apart; a row-template call with no arguments draws content kept in the template and is not a typed row; rows of per-entity stores (infoboxes, `NPCNote`, `QuestNote`, `ItemWrittenSourceStore`) are not table rows.

## Kinds

| Kind | Tables | Rows | Typed rows | Row-template rows |
| --- | ---: | ---: | ---: | ---: |
| 1 the game holds it | 742 | 8,634 | 5,227 | 3,407 |
| 2 the game does not | 66 | 485 | 465 | 20 |
| 3 already data | 403 | 3,437 | 51 | 3,386 |
| 4 not data | 88 | 187 | 187 | 0 |

Kind 1 splits into **335 tables, 4,585 rows** whose repository the bot has, and **407 tables, 4,049 rows** that need one first.

Rules of classification, in order: patch notes and `Changelog/` pages are kind 4; a table whose every row is drawn by a query, module or DPL is kind 3; a judgement naming the table (heading, columns or position) decides it; a table with no data rows is kind 4; rows that call a Cargo store template are kind 3; rows that call a judged row template take that template's kind; a table without the `wikitable` class is layout unless a repository names three of its rows; a column naming the rows of a repository makes it kind 1; a judgement for every other table on the page decides the rest. Judgements are `OVERRIDES`, `TEMPLATE_RULES`, `GLOBAL_RULES` and `PREFIX_RULES` in the script.

Kind-1 rows are paired with the repository's rows by name where a column carries the names (a spelling within 0.85 similarity counts, unless the phrase is another row's exact name), and by the words of the row otherwise (60% of the game row's words in one table row). Gaps are claimed only for groups of the repository whose rows the tables hold at least half of, and each claimed gap is checked against the whole text of every article holding the repository.

## Families

Rows kept by hand per family, kinds 1 and 2; *absent* is game rows missing from the pages that hold the repository.

| Family | Articles | Kind 1, repository held | Kind 1, needs one | Kind 2 | Kind 3 | Absent | Size (bytes) | Linked from | Scope |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| World 7 systems | 14 | 708 | 197 | 23 | 0 | 1 | 130,762 | 164 |  |
| World 6 skills | 4 | 326 | 514 | 0 | 0 | 6 | 149,271 | 132 |  |
| Tasks and merit shops | 9 | 775 | 0 | 0 | 0 | 2 | 86,422 | 90 |  |
| Events (W3) | 12 | 0 | 657 | 60 | 405 | 0 | 137,026 | 295 | W3 |
| Maps and mechanics | 11 | 120 | 561 | 7 | 47 | 0 | 112,406 | 465 |  |
| Account upgrades and minigame shops | 12 | 390 | 258 | 17 | 49 | 0 | 132,761 | 247 |  |
| The Caverns (W2) | 8 | 198 | 437 | 0 | 0 | 13 | 118,636 | 42 | W2 |
| World 4 skills | 4 | 402 | 153 | 2 | 0 | 9 | 155,128 | 231 |  |
| Classes and class systems | 8 | 314 | 112 | 0 | 9 | 5 | 95,741 | 511 |  |
| Gem Shop | 2 | 144 | 52 | 136 | 0 | 0 | 64,040 | 239 |  |
| World 3 skills | 16 | 138 | 152 | 37 | 36 | 1 | 81,102 | 418 |  |
| Dungeons | 14 | 201 | 117 | 0 | 18 | 4 | 52,342 | 225 |  |
| Alchemy | 6 | 226 | 87 | 1 | 114 | 1 | 97,413 | 412 |  |
| Stat sources across systems | 6 | 0 | 47 | 188 | 2 | 0 | 41,984 | 185 |  |
| World 5 skills | 2 | 37 | 160 | 10 | 3 | 0 | 65,106 | 90 |  |
| Boss and NPC dialogue | 10 | 122 | 75 | 0 | 69 | 0 | 79,405 | 192 |  |
| Colosseum | 7 | 48 | 141 | 0 | 169 | 0 | 36,339 | 54 |  |
| Post Office | 2 | 48 | 126 | 0 | 88 | 0 | 22,234 | 154 |  |
| World 1-2 skills | 6 | 20 | 142 | 4 | 55 | 0 | 41,202 | 1,003 |  |
| Star signs | 2 | 155 | 6 | 0 | 0 | 0 | 18,712 | 48 |  |
| Sailing (W2) | 1 | 98 | 16 | 0 | 0 | 5 | 28,787 | 48 | W2 |
| Items, cards and obols | 13 | 50 | 39 | 0 | 244 | 1 | 71,469 | 659 | W1 |
| Item pages: enemies that drop them | 21 | 65 | 0 | 0 | 0 | 0 | 8,458 | 184 |  |
| Drop tables on enemy pages | 254 | 0 | 0 | 0 | 1,416 | 0 | 162,015 | 0 |  |
| Store rows on single pages | 13 | 0 | 0 | 0 | 445 | 0 | 107,860 | 0 |  |
| Achievements | 6 | 0 | 0 | 0 | 268 | 0 | 51,363 | 0 |  |
| Other pages | 1 | 0 | 0 | 0 | 0 | 0 | 54 | 0 |  |
| Changelog (patch notes) | 847 | 0 | 0 | 0 | 0 | 0 | 5,719,885 | 0 |  |

## Articles ranked by rows

Every article holding a table of kind 1 or 2, by rows of kinds 1 to 3.

| Rows | Tables | K1 | K2 | K3 | K4 | Article | Family | Size | Last edited | Editor | Linked from | Scope |
| ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | ---: | --- | --- | ---: | --- |
| 500 | 5 | 500 | 0 | 0 | 0 | The Button | World 7 systems | 50,793 | 2026-07-05 | Rpgmakeracevx | 4 |  |
| 481 | 133 | 481 | 0 | 0 | 0 | Worlds | Maps and mechanics | 43,223 | 2026-09-18 | Acecow | 367 |  |
| 444 | 16 | 444 | 0 | 0 | 0 | Farming | World 6 skills | 45,260 | 2026-07-04 | Eleven | 39 |  |
| 265 | 15 | 265 | 0 | 0 | 0 | Breeding | World 4 skills | 49,888 | 2026-09-13 | BigCoight | 52 |  |
| 263 | 12 | 132 | 20 | 111 | 0 | Events/Giftmas | Events (W3) | 31,828 | 2026-02-27 | Crimsonfox | 69 | W3 |
| 251 | 14 | 196 | 55 | 0 | 2 | Gem Shop | Gem Shop | 43,700 | 2026-09-24 | Eleven | 238 |  |
| 238 | 18 | 150 | 0 | 88 | 0 | Post Office | Post Office | 16,660 | 2025-05-16 | Candy | 153 |  |
| 218 | 7 | 112 | 18 | 88 | 0 | Events/Anniversary | Events (W3) | 23,774 | 2026-04-21 | Crimsonfox | 59 | W3 |
| 213 | 14 | 161 | 0 | 52 | 5 | Events/Summer Break | Events (W3) | 22,395 | 2025-07-19 | Yairzzz | 58 | W3 |
| 208 | 20 | 208 | 0 | 0 | 0 | Summoning | World 6 skills | 38,380 | 2026-09-05 | M8theone | 38 |  |
| 195 | 7 | 195 | 0 | 0 | 0 | Wind Walker | Classes and class systems | 29,538 | 2026-09-12 | M8theone | 144 |  |
| 191 | 19 | 160 | 1 | 30 | 0 | Alchemy | Alchemy | 41,375 | 2026-09-08 | Ye Basteurd | 140 |  |
| 184 | 13 | 184 | 0 | 0 | 0 | Sneaking | World 6 skills | 62,552 | 2026-03-01 | Acecow | 54 |  |
| 168 | 13 | 168 | 0 | 0 | 0 | The Caverns/Shallow Caverns | The Caverns (W2) | 21,521 | 2026-09-27 | BigCoight | 5 | W2 |
| 158 | 9 | 158 | 0 | 0 | 0 | The Caverns/Glowshroom Tunnels | The Caverns (W2) | 40,671 | 2026-09-27 | BigCoight | 7 | W2 |
| 155 | 10 | 6 | 0 | 149 | 0 | Vendors | Items, cards and obols | 17,475 | 2026-09-18 | Acecow | 31 |  |
| 147 | 4 | 147 | 0 | 0 | 0 | Star Signs | Star signs | 15,369 | 2025-11-22 | WhallamusDream | 41 |  |
| 134 | 9 | 70 | 11 | 53 | 0 | Events/Valenslimes Day | Events (W3) | 18,827 | 2026-03-26 | Crimsonfox | 5 | W3 |
| 128 | 6 | 128 | 0 | 0 | 0 | Tasks/Unlocks | Tasks and merit shops | 6,652 | 2024-07-01 | Garthebarbarian | 16 |  |
| 123 | 6 | 122 | 1 | 0 | 0 | Cooking | World 4 skills | 64,341 | 2026-09-02 | M8theone | 46 |  |
| 122 | 16 | 119 | 0 | 3 | 3 | Gaming | World 5 skills | 41,201 | 2026-08-06 | Rpgmakeracevx | 48 |  |
| 115 | 10 | 115 | 0 | 0 | 0 | Tasks/Blunder Hills | Tasks and merit shops | 17,482 | 2025-11-25 | NineOfStars | 10 |  |
| 114 | 9 | 114 | 0 | 0 | 0 | Sailing | Sailing (W2) | 28,787 | 2026-09-27 | BigCoight | 48 | W2 |
| 113 | 9 | 113 | 0 | 0 | 0 | Portal Requirements | Maps and mechanics | 17,213 | 2026-06-22 | WhallamusDream | 3 |  |
| 109 | 2 | 109 | 0 | 0 | 0 | Arcane Cultist | Classes and class systems | 16,228 | 2026-09-03 | BigCoight | 143 |  |
| 106 | 10 | 106 | 0 | 0 | 0 | Tasks/Yum Yum Desert | Tasks and merit shops | 13,775 | 2025-11-26 | Eleven | 22 |  |
| 106 | 7 | 106 | 0 | 0 | 0 | The Caverns/Underground Overgrowth | The Caverns (W2) | 19,000 | 2026-09-27 | BigCoight | 8 | W2 |
| 104 | 10 | 104 | 0 | 0 | 0 | Tasks/Frostbite Tundra | Tasks and merit shops | 10,807 | 2025-02-26 | Kiokurashi | 20 |  |
| 102 | 10 | 77 | 0 | 25 | 0 | Arcade | Account upgrades and minigame shops | 12,927 | 2026-09-24 | Eleven | 71 |  |
| 101 | 4 | 101 | 0 | 0 | 0 | Equinox | Account upgrades and minigame shops | 16,152 | 2026-09-27 | BigCoight | 17 |  |
| 100 | 13 | 88 | 6 | 6 | 0 | Construction | World 3 skills | 23,818 | 2026-09-27 | BigCoight | 84 |  |
| 98 | 18 | 26 | 0 | 72 | 10 | Obols | Items, cards and obols | 20,656 | 2026-09-13 | Eleven | 97 |  |
| 98 | 3 | 98 | 0 | 0 | 3 | Upgrade Vault | Account upgrades and minigame shops | 33,976 | 2026-09-08 | DUmbardacil | 12 |  |
| 97 | 2 | 13 | 0 | 84 | 0 | Alchemy/Vials | Alchemy | 17,125 | 2025-12-02 | Ye Basteurd | 115 |  |
| 97 | 10 | 97 | 0 | 0 | 6 | Dungeons | Dungeons | 14,424 | 2025-03-10 | Ye Basteurd | 104 |  |
| 94 | 1 | 94 | 0 | 0 | 0 | The Caverns/Kaipu | The Caverns (W2) | 18,203 | 2026-09-27 | BigCoight | 7 | W2 |
| 94 | 4 | 94 | 0 | 0 | 0 | The Rift | World 4 skills | 19,739 | 2026-09-25 | Eleven | 42 |  |
| 89 | 10 | 89 | 0 | 0 | 0 | Tasks/Hyperion Nebula | Tasks and merit shops | 8,983 | 2025-02-12 | Kiokurashi | 7 |  |
| 88 | 8 | 78 | 10 | 0 | 2 | Divinity | World 5 skills | 23,905 | 2026-09-26 | Acecow | 42 |  |
| 88 | 10 | 88 | 0 | 0 | 0 | Tasks/Smolderin' Plateau | Tasks and merit shops | 8,520 | 2025-02-12 | Kiokurashi | 8 |  |
| 86 | 6 | 59 | 0 | 27 | 1 | Colosseum/Whimsical | Colosseum | 6,273 | 2025-08-28 | Drakedragon | 7 |  |
| 86 | 27 | 86 | 0 | 0 | 0 | Quests/dialogue | Boss and NPC dialogue | 51,760 | 2020-11-18 | imported>Bluejello | 0 |  |
| 86 | 6 | 86 | 0 | 0 | 0 | Research | World 7 systems | 23,410 | 2026-09-18 | Pijng | 30 |  |
| 86 | 9 | 86 | 0 | 0 | 0 | Tasks/Spirited Valley | Tasks and merit shops | 8,352 | 2025-05-31 | Yairzzz | 5 |  |
| 82 | 10 | 59 | 1 | 22 | 8 | Smithing | World 1-2 skills | 15,057 | 2026-07-28 | Acecow | 514 |  |
| 82 | 10 | 70 | 4 | 8 | 0 | Worship | World 3 skills | 15,442 | 2026-09-22 | Swix | 62 |  |
| 81 | 12 | 0 | 81 | 0 | 0 | Gem Shop/Limited Specials | Gem Shop | 20,340 | 2026-09-24 | Eleven | 1 |  |
| 77 | 5 | 58 | 0 | 19 | 0 | Guilds | Account upgrades and minigame shops | 9,645 | 2025-04-08 | Kiokurashi | 9 |  |
| 77 | 5 | 72 | 0 | 5 | 0 | Killroy's Slaughterhouse | Account upgrades and minigame shops | 17,460 | 2026-08-26 | M8theone | 32 |  |
| 76 | 12 | 0 | 74 | 2 | 0 | Drop Rate | Stat sources across systems | 14,046 | 2026-09-27 | BigCoight | 3 |  |
| 75 | 5 | 74 | 1 | 0 | 0 | Laboratory | World 4 skills | 21,160 | 2026-03-23 | Acecow | 91 |  |
| 74 | 8 | 74 | 0 | 0 | 0 | Weekly Battles | Account upgrades and minigame shops | 10,669 | 2026-04-10 | Hanakocz | 16 |  |
| 73 | 7 | 67 | 0 | 6 | 0 | Dungeons/Crypt of Snakenhotep | Dungeons | 13,312 | 2025-02-24 | Matheod | 22 |  |
| 69 | 2 | 34 | 0 | 35 | 0 | Events/Spring Splendor | Events (W3) | 7,894 | 2025-02-12 | Kiokurashi | 18 | W3 |
| 65 | 9 | 39 | 0 | 26 | 0 | Massive Troll | Boss and NPC dialogue | 7,216 | 2025-11-23 | Eleven | 55 |  |
| 62 | 6 | 34 | 0 | 28 | 1 | Colosseum/Molten | Colosseum | 4,886 | 2025-11-26 | Eleven | 7 |  |
| 62 | 2 | 62 | 0 | 0 | 0 | Mr Minehead's Depth Charge | World 7 systems | 9,959 | 2026-09-02 | M8theone | 3 |  |
| 60 | 3 | 60 | 0 | 0 | 0 | The Caverns/Sentinel Passages | The Caverns (W2) | 11,872 | 2026-09-27 | BigCoight | 1 | W2 |
| 60 | 5 | 48 | 1 | 11 | 0 | Trapping | World 3 skills | 12,133 | 2026-09-13 | BigCoight | 77 |  |
| 59 | 9 | 59 | 0 | 0 | 0 | Tasks/Shimmerfin Deep | Tasks and merit shops | 5,753 | 2026-09-07 | Eleven | 2 |  |
| 55 | 6 | 24 | 0 | 31 | 1 | Colosseum/Sandstone | Colosseum | 4,775 | 2025-08-28 | Drakedragon | 10 |  |
| 55 | 2 | 27 | 0 | 28 | 0 | Events/Falloween | Events (W3) | 6,480 | 2025-02-12 | Kiokurashi | 31 | W3 |
| 53 | 4 | 53 | 0 | 0 | 0 | Bubba the Chonky Seal's Arctic Market of Meats | World 7 systems | 7,108 | 2025-12-03 | Ye Basteurd | 1 |  |
| 53 | 6 | 24 | 0 | 29 | 1 | Colosseum/Dewdrop | Colosseum | 4,649 | 2025-08-28 | Drakedragon | 9 |  |
| 52 | 2 | 9 | 43 | 0 | 0 | Coins | Stat sources across systems | 9,003 | 2026-03-24 | Acecow | 153 |  |
| 52 | 6 | 24 | 0 | 28 | 1 | Colosseum/Chillsnap | Colosseum | 4,786 | 2025-08-28 | Drakedragon | 12 |  |
| 52 | 1 | 52 | 0 | 0 | 0 | Death Bringer | Classes and class systems | 10,234 | 2026-09-27 | BigCoight | 141 |  |
| 50 | 6 | 24 | 0 | 26 | 1 | Colosseum/Astro | Colosseum | 4,409 | 2025-08-28 | Drakedragon | 9 |  |
| 48 | 8 | 35 | 0 | 13 | 4 | Events/Easter | Events (W3) | 5,644 | 2025-02-12 | Kiokurashi | 17 | W3 |
| 48 | 4 | 16 | 0 | 32 | 0 | Kattlekruk | Boss and NPC dialogue | 4,540 | 2025-06-08 | SplatPixel9 | 44 |  |
| 46 | 3 | 18 | 0 | 28 | 0 | Random Events | Maps and mechanics | 5,360 | 2026-03-22 | Hanakocz | 49 |  |
| 45 | 1 | 45 | 0 | 0 | 0 | Events/Shop | Events (W3) | 8,448 | 2026-08-19 | Dancy29 | 6 | W3 |
| 44 | 5 | 30 | 14 | 0 | 0 | Coral Reef | World 7 systems | 5,340 | 2026-09-25 | Eleven | 13 |  |
| 44 | 4 | 44 | 0 | 0 | 0 | Island Expeditions | Account upgrades and minigame shops | 8,793 | 2026-04-28 | Eleven | 43 |  |
| 43 | 5 | 31 | 12 | 0 | 0 | Giant Monsters | Stat sources across systems | 5,612 | 2026-09-27 | BigCoight | 12 |  |
| 41 | 1 | 0 | 41 | 0 | 0 | Gold Pocketwatch/Applications | Stat sources across systems | 5,003 | 2026-03-30 | Acecow | 0 |  |
| 40 | 1 | 40 | 0 | 0 | 0 | Legend Talents | World 7 systems | 6,897 | 2026-09-27 | BigCoight | 13 |  |
| 39 | 4 | 39 | 0 | 0 | 0 | Poppy the Kangaroo Mouse's Fish Pond | World 7 systems | 5,440 | 2025-02-12 | Kiokurashi | 8 |  |
| 37 | 2 | 23 | 14 | 0 | 0 | The Tome | Account upgrades and minigame shops | 7,430 | 2026-09-04 | BigCoight | 10 |  |
| 36 | 4 | 36 | 0 | 0 | 0 | Emperor | Boss and NPC dialogue | 3,059 | 2026-01-26 | Acecow | 44 |  |
| 36 | 5 | 20 | 0 | 16 | 0 | Fishing | World 1-2 skills | 10,389 | 2025-11-29 | Eleven | 93 |  |
| 35 | 2 | 35 | 0 | 0 | 9 | Alchemy/High-IQ Cauldron | Alchemy | 9,510 | 2025-12-27 | Rpgmakeracevx | 34 |  |
| 35 | 2 | 35 | 0 | 0 | 8 | Alchemy/Kazam Cauldron | Alchemy | 10,087 | 2026-03-31 | Acecow | 50 |  |
| 35 | 2 | 35 | 0 | 0 | 9 | Alchemy/Power Cauldron | Alchemy | 9,671 | 2025-12-27 | Rpgmakeracevx | 34 |  |
| 35 | 2 | 35 | 0 | 0 | 9 | Alchemy/Quicc Cauldron | Alchemy | 9,645 | 2025-12-27 | Rpgmakeracevx | 39 |  |
| 34 | 1 | 34 | 0 | 0 | 0 | Bonus Ballot | Account upgrades and minigame shops | 4,699 | 2026-03-24 | Acecow | 15 |  |
| 33 | 4 | 33 | 0 | 0 | 0 | Dungeons/Glacial Basement | Dungeons | 5,037 | 2023-02-27 | Wekhter | 10 |  |
| 33 | 6 | 33 | 0 | 0 | 0 | Dungeons/Grandfrog's Gazebo | Dungeons | 6,244 | 2025-02-12 | Kiokurashi | 19 |  |
| 32 | 5 | 30 | 1 | 1 | 0 | Choppin | World 1-2 skills | 4,661 | 2026-09-27 | BigCoight | 146 |  |
| 32 | 3 | 21 | 11 | 0 | 0 | Events/Goldrush | Events (W3) | 4,317 | 2026-03-29 | Crimsonfox | 1 | W3 |
| 32 | 4 | 32 | 0 | 0 | 0 | Keychains | Dungeons | 1,607 | 2026-09-13 | BigCoight | 50 |  |
| 29 | 10 | 29 | 0 | 0 | 23 | Classes | Classes and class systems | 27,336 | 2026-09-03 | Eleven | 29 |  |
| 28 | 2 | 17 | 0 | 11 | 0 | King Doot | Boss and NPC dialogue | 4,047 | 2025-02-12 | Kiokurashi | 45 |  |
| 27 | 5 | 13 | 0 | 14 | 0 | Forging | World 1-2 skills | 3,442 | 2026-01-03 | Badgehunter | 30 |  |
| 27 | 1 | 27 | 0 | 0 | 0 | Multi Meritocracy | Account upgrades and minigame shops | 4,273 | 2026-03-24 | Acecow | 5 |  |
| 27 | 3 | 18 | 9 | 0 | 0 | The Clamworks | World 7 systems | 4,166 | 2026-03-31 | Crimsonfox | 8 |  |
| 25 | 2 | 22 | 3 | 0 | 0 | Glimbo's Swap Meet | Account upgrades and minigame shops | 3,982 | 2026-04-05 | Eleven | 1 |  |
| 25 | 3 | 25 | 0 | 0 | 0 | Orion the Great Horned Owl's Feather Enterprise | World 7 systems | 3,832 | 2024-10-11 | Rpgmakeracevx | 8 |  |
| 24 | 10 | 0 | 23 | 1 | 0 | 3D Printer | World 3 skills | 6,760 | 2025-12-30 | Acecow | 8 |  |
| 24 | 3 | 10 | 0 | 14 | 5 | Events/iOS Release | Events (W3) | 3,126 | 2025-02-12 | Kiokurashi | 15 | W3 |
| 24 | 2 | 24 | 0 | 0 | 0 | Post Office/calculator | Post Office | 5,574 | 2025-03-06 | Rpgmakeracevx | 1 |  |
| 23 | 4 | 21 | 1 | 1 | 0 | Catching | World 1-2 skills | 3,727 | 2026-09-27 | BigCoight | 118 |  |
| 23 | 1 | 23 | 0 | 0 | 0 | Game Mechanics | Maps and mechanics | 12,107 | 2025-12-24 | Acecow | 4 |  |
| 23 | 1 | 23 | 0 | 0 | 0 | Game Mechanics AFK | Maps and mechanics | 4,925 | 2025-04-26 | Acecow | 1 |  |
| 21 | 4 | 19 | 1 | 1 | 0 | Mining | World 1-2 skills | 3,926 | 2026-09-27 | BigCoight | 102 |  |
| 20 | 2 | 10 | 0 | 10 | 0 | Salt Lick | World 3 skills | 2,961 | 2025-03-12 | Rpgmakeracevx | 27 |  |
| 19 | 2 | 16 | 3 | 0 | 0 | Atom Collider | World 3 skills | 7,332 | 2026-09-24 | Acecow | 16 |  |
| 19 | 2 | 10 | 0 | 9 | 0 | Events/Idle Skilling Crossover | Events (W3) | 3,301 | 2025-02-12 | Kiokurashi | 16 | W3 |
| 19 | 1 | 19 | 0 | 0 | 0 | RNG Items (Grey) | Dungeons | 3,650 | 2025-03-10 | Kiokurashi | 0 |  |
| 18 | 1 | 18 | 0 | 0 | 0 | Codex | Classes and class systems | 6,138 | 2026-03-25 | Crimsonfox | 5 |  |
| 18 | 1 | 18 | 0 | 0 | 0 | Guild Bonuses | Account upgrades and minigame shops | 2,755 | 2025-03-04 | Kiokurashi | 16 |  |
| 18 | 2 | 9 | 0 | 9 | 0 | Journeyman | Classes and class systems | 3,520 | 2026-09-03 | BigCoight | 25 |  |
| 18 | 1 | 18 | 0 | 0 | 0 | Set Bonuses | Items, cards and obols | 4,171 | 2025-05-31 | Yairzzz | 0 |  |
| 18 | 3 | 18 | 0 | 0 | 0 | The Caverns/Cosmo | The Caverns (W2) | 2,643 | 2026-09-27 | BigCoight | 5 | W2 |
| 17 | 5 | 15 | 0 | 2 | 0 | Minigames | Maps and mechanics | 2,283 | 2026-07-15 | M8theone | 4 |  |
| 17 | 5 | 17 | 0 | 0 | 0 | The Gallery | World 7 systems | 2,442 | 2026-01-21 | NineOfStars | 9 |  |
| 16 | 1 | 16 | 0 | 0 | 0 | The Caverns/Minau | The Caverns (W2) | 2,320 | 2026-09-27 | BigCoight | 4 | W2 |
| 15 | 1 | 15 | 0 | 0 | 0 | The Caverns/Bolaia | The Caverns (W2) | 2,406 | 2026-09-27 | BigCoight | 5 | W2 |
| 14 | 2 | 14 | 0 | 0 | 0 | Automation Arm | World 3 skills | 2,177 | 2025-05-13 | Acecow | 10 |  |
| 14 | 4 | 14 | 0 | 0 | 0 | Character Creation | Star signs | 3,343 | 2026-05-30 | Eleven | 7 |  |
| 14 | 2 | 7 | 7 | 0 | 0 | Talent Book Library | Stat sources across systems | 5,006 | 2026-03-22 | Eleven | 7 |  |
| 13 | 13 | 13 | 0 | 0 | 0 | Cards | Items, cards and obols | 5,543 | 2026-09-13 | BigCoight | 494 |  |
| 13 | 3 | 13 | 0 | 0 | 0 | Pets | Items, cards and obols | 3,481 | 2026-09-25 | Eleven | 31 | W1 |
| 13 | 2 | 13 | 0 | 0 | 0 | Spelunking | World 7 systems | 6,945 | 2026-09-06 | BigCoight | 57 |  |
| 13 | 2 | 0 | 7 | 6 | 0 | Twitch Prizes | Maps and mechanics | 1,677 | 2025-02-12 | Kiokurashi | 9 |  |
| 11 | 2 | 0 | 11 | 0 | 0 | Crystal Monster | Stat sources across systems | 3,314 | 2025-12-13 | WhallamusDream | 10 |  |
| 11 | 1 | 11 | 0 | 0 | 0 | RNG Items (Green) | Dungeons | 2,309 | 2025-03-10 | Kiokurashi | 0 |  |
| 10 | 1 | 10 | 0 | 0 | 0 | Elemental Sorcerer | Classes and class systems | 1,297 | 2026-09-03 | BigCoight | 14 |  |
| 10 | 4 | 8 | 0 | 2 | 0 | Secrets | Maps and mechanics | 16,152 | 2026-09-02 | Zoromarimo | 28 |  |
| 10 | 1 | 10 | 0 | 0 | 0 | Wiener Links | Item pages: enemies that drop them | 748 | 2025-07-07 | Rpgmakeracevx | 15 |  |
| 10 | 1 | 10 | 0 | 0 | 0 | Zenith Market | World 7 systems | 989 | 2026-03-01 | Crimsonfox | 3 |  |
| 9 | 1 | 9 | 0 | 0 | 0 | Crash Box | Item pages: enemies that drop them | 682 | 2025-07-07 | Rpgmakeracevx | 13 |  |
| 9 | 1 | 9 | 0 | 0 | 0 | Massless Unit for Physics Questions | Item pages: enemies that drop them | 610 | 2025-07-07 | Rpgmakeracevx | 14 |  |
| 8 | 2 | 5 | 0 | 3 | 0 | Forlorn Grandfrogger | Dungeons | 602 | 2025-02-12 | Kiokurashi | 5 |  |
| 8 | 1 | 8 | 0 | 0 | 0 | Its a Girl Celebration | Item pages: enemies that drop them | 740 | 2025-11-21 | Rpgmakeracevx | 9 |  |
| 7 | 1 | 7 | 0 | 0 | 0 | RNG Items (Blue) | Dungeons | 1,739 | 2025-03-10 | Kiokurashi | 0 |  |
| 7 | 2 | 4 | 0 | 3 | 0 | Rotting Grandfrogger | Dungeons | 552 | 2025-02-12 | Kiokurashi | 5 |  |
| 6 | 1 | 6 | 0 | 0 | 0 | Containment of the Zrgyios | World 3 skills | 1,937 | 2026-03-06 | Rpgmakeracevx | 15 |  |
| 6 | 1 | 6 | 0 | 0 | 0 | Coral Kid | World 7 systems | 1,623 | 2026-09-27 | BigCoight | 5 |  |
| 6 | 1 | 6 | 0 | 0 | 0 | Dancing Coral | World 7 systems | 1,818 | 2026-09-27 | BigCoight | 2 |  |
| 6 | 1 | 6 | 0 | 0 | 0 | Forbidden Traps | World 3 skills | 1,758 | 2026-03-06 | Rpgmakeracevx | 13 |  |
| 6 | 2 | 3 | 0 | 3 | 0 | Grandfrogger | Dungeons | 492 | 2025-02-12 | Kiokurashi | 5 |  |
| 6 | 1 | 6 | 0 | 0 | 0 | Prehistoric Traps | World 3 skills | 2,101 | 2026-03-06 | Rpgmakeracevx | 10 |  |
| 6 | 1 | 6 | 0 | 0 | 0 | Valve Patented Circle Thingies | Item pages: enemies that drop them | 526 | 2025-07-07 | Rpgmakeracevx | 12 |  |
| 6 | 1 | 6 | 0 | 0 | 0 | World Crystals | Items, cards and obols | 602 | 2026-03-19 | Crimsonfox | 1 |  |
| 5 | 1 | 5 | 0 | 0 | 0 | Silkskin Traps | World 3 skills | 660 | 2025-07-07 | Rpgmakeracevx | 9 |  |
| 5 | 1 | 5 | 0 | 0 | 0 | Wooden Traps | World 3 skills | 700 | 2025-07-07 | Rpgmakeracevx | 19 |  |
| 4 | 1 | 4 | 0 | 0 | 0 | Cardboard Traps | World 3 skills | 424 | 2025-07-07 | Rpgmakeracevx | 9 |  |
| 4 | 2 | 4 | 0 | 0 | 0 | Farming/Market | World 6 skills | 3,079 | 2025-05-11 | Butt Toast | 1 |  |
| 4 | 1 | 4 | 0 | 0 | 0 | Masterius | Classes and class systems | 1,450 | 2026-09-27 | BigCoight | 10 |  |
| 4 | 1 | 4 | 0 | 0 | 0 | Meaty Traps | World 3 skills | 1,156 | 2026-03-06 | Rpgmakeracevx | 17 |  |
| 4 | 1 | 4 | 0 | 0 | 0 | Natural Traps | World 3 skills | 762 | 2025-11-21 | Rpgmakeracevx | 20 |  |
| 4 | 1 | 4 | 0 | 0 | 0 | RNG Items (Purple) | Dungeons | 1,177 | 2025-03-10 | Kiokurashi | 0 |  |
| 4 | 1 | 4 | 0 | 0 | 0 | Steel Traps | World 3 skills | 981 | 2026-03-06 | Rpgmakeracevx | 22 |  |
| 4 | 1 | 4 | 0 | 0 | 0 | Storage | Items, cards and obols | 2,443 | 2026-09-20 | BigCoight | 5 |  |
| 4 | 1 | 4 | 0 | 0 | 0 | Valentslime Card | Item pages: enemies that drop them | 318 | 2025-07-07 | Rpgmakeracevx | 6 |  |
| 4 | 2 | 1 | 0 | 3 | 0 | Vengeful Grandfrogger | Dungeons | 444 | 2025-02-12 | Kiokurashi | 5 |  |
| 3 | 1 | 3 | 0 | 0 | 0 | Dualhook Prongs | Item pages: enemies that drop them | 457 | 2025-07-07 | Rpgmakeracevx | 9 |  |
| 3 | 1 | 3 | 0 | 0 | 0 | Experience pearls | Items, cards and obols | 562 | 2025-11-05 | Acecow | 0 |  |
| 3 | 1 | 3 | 0 | 0 | 0 | Platinum Twine | Item pages: enemies that drop them | 501 | 2025-07-07 | Rpgmakeracevx | 10 |  |
| 2 | 1 | 2 | 0 | 0 | 0 | Architect Toucan | Boss and NPC dialogue | 462 | 2025-02-12 | Kiokurashi | 4 |  |
| 2 | 1 | 2 | 0 | 0 | 0 | RNG Items (Orange) | Dungeons | 753 | 2025-03-10 | Kiokurashi | 0 |  |
| 1 | 1 | 1 | 0 | 0 | 0 | Basic Bobber | Item pages: enemies that drop them | 313 | 2025-07-07 | Rpgmakeracevx | 8 |  |
| 1 | 1 | 1 | 0 | 0 | 0 | Birthday Candle | Item pages: enemies that drop them | 159 | 2025-07-07 | Rpgmakeracevx | 4 |  |
| 1 | 1 | 1 | 0 | 0 | 0 | Dog Bone | Item pages: enemies that drop them | 334 | 2024-05-27 | BigCoight | 8 |  |
| 1 | 1 | 1 | 0 | 0 | 0 | Eldritch Froggore | Item pages: enemies that drop them | 185 | 2022-09-08 | Nano | 3 |  |
| 1 | 2 | 1 | 0 | 0 | 5 | Gem Envelope | Item pages: enemies that drop them | 700 | 2025-11-02 | Yairzzz | 19 |  |
| 1 | 1 | 1 | 0 | 0 | 0 | Gem to W7 Card | Item pages: enemies that drop them | 242 | 2026-03-06 | Rpgmakeracevx | 2 |  |
| 1 | 1 | 1 | 0 | 0 | 0 | Gold Twine | Item pages: enemies that drop them | 315 | 2025-07-07 | Rpgmakeracevx | 17 |  |
| 1 | 1 | 1 | 0 | 0 | 0 | Its Alright Celebration | Item pages: enemies that drop them | 304 | 2025-07-07 | Rpgmakeracevx | 6 |  |
| 1 | 1 | 1 | 0 | 0 | 0 | Its a Boy Celebration | Item pages: enemies that drop them | 274 | 2025-07-07 | Rpgmakeracevx | 6 |  |
| 1 | 1 | 1 | 0 | 0 | 0 | Magma Geode Card | Item pages: enemies that drop them | 237 | 2026-07-05 | Rpgmakeracevx | 7 |  |
| 1 | 1 | 1 | 0 | 0 | 0 | Mobile Phone | Boss and NPC dialogue | 354 | 2024-08-17 | Jasaj | 0 |  |
| 1 | 1 | 1 | 0 | 0 | 0 | Pet Egg | Item pages: enemies that drop them | 267 | 2025-07-07 | Rpgmakeracevx | 7 |  |
| 1 | 1 | 1 | 0 | 0 | 0 | Spirit Diamond Card | Item pages: enemies that drop them | 243 | 2025-07-07 | Rpgmakeracevx | 2 |  |
| 1 | 1 | 1 | 0 | 0 | 0 | Zeus Gon Fishin | Item pages: enemies that drop them | 303 | 2025-07-07 | Rpgmakeracevx | 7 |  |

## Repositories held by hand

| Repository | Game rows | On tables | Coverage | Paired by | Absent | Only in a comment | Unpaired (words) | Spelt otherwise | Articles |
| --- | ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: | --- |
| `CompassUpgradeRepo` | 172 | 159 | 92% | names | 2 | 11 | 0 | 0 | Wind Walker (159) |
| `BubbleRepo` | 229 | 141 | 62% | names | 1 | 0 | 0 | 1 | Alchemy/High-IQ Cauldron (33), Alchemy/Kazam Cauldron (33), Alchemy/Power Cauldron (33), Alchemy/Quicc Cauldron (33) |
| `HoleBuildingRepo` | 106 | 94 | 89% | names | 12 | 0 | 0 | 0 | The Caverns/Kaipu (94) |
| `UpgradeVaultRepo` | 90 | 90 | 100% | names | 0 | 0 | 0 | 0 | Upgrade Vault (90), Glimbo's Swap Meet (22) |
| `StarSignRepo` | 81 | 81 | 100% | names | 0 | 0 | 0 | 0 | Star Signs (81), Character Creation (4) |
| `QuestNameRepo` | 348 | 78 | 22% | words | not claimed |  |  | 0 | Quests/dialogue (78) |
| `DreamChallengeRepo` | 77 | 77 | 100% | words | 0 | 0 | 0 | 0 | Equinox (77) |
| `SummonUpgradeRepo` | 81 | 76 | 94% | names | 4 | 0 | 0 | 0 | Summoning (76) |
| `NinjaItemRepo` | 86 | 75 | 87% | names | 0 | 0 | 0 | 0 | Sneaking (75) |
| `TaskDescriptionRepo` | 120 | 72 | 60% | names | 2 | 0 | 0 | 2 | Tasks/Blunder Hills (28), Tasks/Yum Yum Desert (20), Tasks/Frostbite Tundra (17), Tasks/Hyperion Nebula (5) |
| `MealRepo` | 74 | 71 | 96% | names | 2 | 0 | 0 | 0 | Cooking (71) |
| `ItemRepo` | 2323 | 64 | 3% | names | not claimed |  |  | 0 | Storage (43), Forging (7), World Crystals (7), Character Creation (4) |
| `ExoticMarketRepo` | 60 | 60 | 100% | names | 0 | 0 | 0 | 0 | Farming (60) |
| `FountainUpgradeRepo` | 60 | 60 | 100% | names | 0 | 0 | 0 | 0 | The Caverns/Sentinel Passages (60) |
| `TesseractUpgradeRepo` | 60 | 58 | 97% | names | 2 | 0 | 0 | 0 | Arcane Cultist (58) |
| `ButtonTaskRepo` | 57 | 57 | 100% | words | 0 | 0 | 0 | 0 | The Button (57) |
| `RiftMonsterRepo` | 60 | 57 | 95% | names | 3 | 0 | 0 | 0 | The Rift (57) |
| `GrimoireUpgradeRepo` | 53 | 52 | 98% | names | 1 | 0 | 0 | 0 | Death Bringer (52) |
| `ConstellationRepo` | 49 | 46 | 94% | words | 0 | 0 | 3 | 0 | Star Signs (46) |
| `JadeUpgradeRepo` | 47 | 45 | 96% | names | 2 | 0 | 0 | 0 | Sneaking (45), Farming (9) |
| `DungeonItemRepo` | 48 | 43 | 90% | names | 0 | 0 | 0 | 0 | RNG Items (Grey) (19), RNG Items (Green) (11), RNG Items (Blue) (7), RNG Items (Purple) (4) |
| `OccurrenceRepo` | 43 | 43 | 100% | names | 0 | 0 | 0 | 0 | Research (43) |
| `LegendTalentRepo` | 40 | 40 | 100% | names | 0 | 0 | 0 | 0 | Legend Talents (40) |
| `ArtifactRepo` | 41 | 37 | 90% | names | 4 | 0 | 0 | 0 | Sailing (37) |
| `TaskShopDescRepo` | 49 | 36 | 74% | words | 0 | 0 | 9 | 0 | Tasks/Blunder Hills (14), Tasks/Yum Yum Desert (13), Tasks/Smolderin' Plateau (11), Tasks/Frostbite Tundra (10) |
| `PetGeneRepo` | 34 | 33 | 97% | names | 0 | 0 | 0 | 0 | Breeding (33) |
| `MineheadUpgradeRepo` | 30 | 30 | 100% | names | 0 | 0 | 0 | 0 | Mr Minehead's Depth Charge (30) |
| `BubbaUpgradeRepo` | 28 | 28 | 100% | names | 0 | 0 | 0 | 0 | Bubba the Chonky Seal's Arctic Market of Meats (28) |
| `NinjaUpgradeRepo` | 28 | 28 | 100% | names | 0 | 0 | 0 | 0 | Sneaking (28) |
| `TerritoryFightRepo` | 27 | 26 | 96% | names | 1 | 0 | 0 | 0 | Breeding (26) |
| `TitanRepo` | 35 | 26 | 74% | words | 0 | 0 | 0 | 2 | Wind Walker (26) |
| `WeeklyTaskRepo` | 25 | 25 | 100% | words | 0 | 0 | 0 | 0 | Weekly Battles (25) |
| `JewelRepo` | 24 | 24 | 100% | names | 0 | 0 | 0 | 0 | Laboratory (24) |
| `PostOfficeUpgradesRepo` | 24 | 24 | 100% | names | 0 | 0 | 0 | 0 | Post Office (24), Post Office/calculator (24) |
| `SigilRepo` | 24 | 24 | 100% | names | 0 | 0 | 0 | 0 | Alchemy (24) |
| `ChipRepo` | 22 | 22 | 100% | names | 0 | 0 | 0 | 0 | Laboratory (22) |
| `WeeklyActionRepo` | 22 | 22 | 100% | words | 0 | 0 | 0 | 0 | Weekly Battles (22) |
| `WeeklyShopRepo` | 21 | 21 | 100% | names | 0 | 0 | 0 | 0 | Weekly Battles (21) |
| `GuildTaskRepo` | 20 | 19 | 95% | names | 0 | 0 | 0 | 1 | Guilds (19) |
| `PoppyUpgradeRepo` | 20 | 19 | 95% | names | 0 | 0 | 0 | 0 | Poppy the Kangaroo Mouse's Fish Pond (19) |
| `PrayerRepo` | 19 | 19 | 100% | names | 0 | 0 | 0 | 0 | Worship (19) |
| `EquipmentSetRepo` | 19 | 18 | 95% | names | 1 | 0 | 0 | 0 | Set Bonuses (18) |
| `GuildBonusRepo` | 18 | 18 | 100% | names | 0 | 0 | 0 | 0 | Guild Bonuses (18) |
| `LabBonusRepo` | 18 | 18 | 100% | names | 0 | 0 | 0 | 0 | Laboratory (18) |
| `SkullShopRepo` | 20 | 18 | 90% | words | 0 | 0 | 2 | 0 | Killroy's Slaughterhouse (18) |
| `CosmoUpgradeRepo` | 18 | 17 | 94% | names | 1 | 0 | 0 | 0 | The Caverns/Cosmo (17) |
| `ArenaBonusRepo` | 16 | 16 | 100% | words | 0 | 0 | 0 | 0 | Breeding (16) |
| `AtomColliderRepo` | 16 | 16 | 100% | names | 0 | 0 | 0 | 0 | Atom Collider (16) |
| `IslandInfoRepo` | 17 | 16 | 94% | names | 1 | 0 | 0 | 0 | Sailing (16) |
| `DreamUpgradeRepo` | 14 | 13 | 93% | names | 0 | 0 | 0 | 0 | Equinox (13) |
| `DungeonEnemyRepo` | 48 | 13 | 27% | words | not claimed |  |  | 0 | Dungeons/Crypt of Snakenhotep (6), Dungeons/Grandfrog's Gazebo (5), Dungeons/Glacial Basement (2) |
| `LampWishRepo` | 12 | 12 | 100% | names | 0 | 0 | 0 | 0 | The Caverns/Glowshroom Tunnels (12) |
| `RiftBonusRepo` | 13 | 12 | 92% | names | 1 | 0 | 0 | 0 | The Rift (12) |
| `CardSetRepo` | 13 | 11 | 85% | words | 0 | 0 | 0 | 0 | Cards (11) |
| `GamingSuperbitsRepo` | 67 | 11 | 16% | names | 0 | 0 | 0 | 0 | Gaming (11) |
| `PetUpgradeRepo` | 13 | 11 | 85% | names | 2 | 0 | 0 | 0 | Breeding (11) |
| `DungeonEnhancementRepo` | 14 | 10 | 71% | words | 0 | 0 | 1 | 0 | Dungeons (10) |
| `FlurboShopRepo` | 15 | 10 | 67% | names | 4 | 0 | 0 | 0 | Dungeons (10) |
| `GodInfoRepo` | 10 | 10 | 100% | names | 0 | 0 | 0 | 0 | Divinity (10) |
| `HarpNotesRepo` | 10 | 10 | 100% | names | 0 | 0 | 0 | 0 | The Caverns/Glowshroom Tunnels (10) |
| `ResearchGridBonusRepo` | 60 | 10 | 17% | names | not claimed |  |  | 0 | Research (10) |
| `ZenithMarketRepo` | 11 | 10 | 91% | names | 1 | 0 | 0 | 0 | Zenith Market (10) |
| `BuildingRepo` | 27 | 9 | 33% | names | not claimed |  |  | 0 | Worship (9) |
| `DungeonTraitRepo` | 9 | 9 | 100% | words | 0 | 0 | 0 | 0 | Dungeons (9) |
| `OrionUpgradeRepo` | 9 | 9 | 100% | names | 0 | 0 | 0 | 0 | Orion the Great Horned Owl's Feather Enterprise (9) |
| `DivinityStyleRepo` | 8 | 8 | 100% | names | 0 | 0 | 0 | 0 | Divinity (8) |
| `BigFishBonusRepo` | 7 | 7 | 100% | names | 0 | 0 | 0 | 0 | Secrets (7) |
| `SeedInfoRepo` | 7 | 7 | 100% | names | 0 | 0 | 0 | 0 | Farming (7) |
| `TrapBoxRepo` | 7 | 7 | 100% | words | 0 | 0 | 0 | 0 | Trapping (7) |
| `AchievementRepo` | 268 | 6 | 2% | names | not claimed |  |  | 0 | Vendors (6) |
| `CaptainBonusRepo` | 5 | 5 | 100% | words | 0 | 0 | 0 | 0 | Sailing (5) |
| `GamingPaletteRepo` | 37 | 5 | 14% | names | not claimed |  |  | 0 | Gaming (5) |
| `MarketInfoRepo` | 16 | 5 | 31% | names | not claimed |  |  | 0 | Farming (5), Farming/Market (5) |
| `SaltLickRepo` | 6 | 5 | 83% | names | 1 | 0 | 0 | 0 | Salt Lick (5) |
| `BellActionRepo` | 4 | 4 | 100% | names | 0 | 0 | 0 | 0 | The Caverns/Shallow Caverns (4) |
| `CoralReefUpgradeRepo` | 6 | 4 | 67% | words | 0 | 0 | 2 | 0 | Coral Reef (4) |
| `KeychainBonusRepo` | 25 | 3 | 12% | names | not claimed |  |  | 0 | Dungeons (3) |
| `DetDropsRepo` | 826 | 2 | 0% | words | not claimed |  |  | 0 | Its a Girl Celebration (1), Valentslime Card (1) |
| `GameClassRepo` | 29 | 1 | 3% | words | not claimed |  |  | 0 | Classes (1) |

### Absent from the page, per repository

Game rows named nowhere in the text of the articles holding the repository, each with the closest phrase and its similarity. A similarity near 0.85 is usually an older name the page still carries.

- `ArtifactRepo` (4, by names): Fang of the Gods (closest *and 1 of them world*, 0.686); Nomenclature (closest *enclave*, 0.632); Me First Dollar (closest *the first one*, 0.643); Enigma Fragment (closest *garage*, 0.571)
- `BubbleRepo` (1, by names): ROYAL RICHES (closest *of all kitchen*, 0.615)
- `CompassUpgradeRepo` (2, by names): Stop Drop and Roll (closest *stone drop all*, 0.75); Grumblo's Guarantee (closest *be granted*, 0.571)
- `CosmoUpgradeRepo` (1, by names): Confused Bonus (closest *of bonuses*, 0.667)
- `EquipmentSetRepo` (1, by names): PREHISTORIC SET (closest *emperor geta*, 0.519)
- `FlurboShopRepo` (4, by names): Mini Keychain (closest *animal keychain*, 0.786); Average Keychain (closest *animal keychain*, 0.71); Deluxe Keychain (closest *1 keychain*, 0.72); The Emperor King's Black Opal (closest *the emperors opal this*, 0.68)
- `GrimoireUpgradeRepo` (1, by names): Ripped Page (closest *wiki page*, 0.6)
- `HoleBuildingRepo` (12, by names): Trench ~ Coin Synergy (closest *rupie synergy*, 0.625); Size DOES Matter (closest *it doesnt*, 0.56); Monument Mogmaxing (closest *monument afk gain*, 0.743); Triple Decker Extender (closest *string plucked*, 0.5); Trench Trickledown (closest *trickledown*, 0.759); 2nd Billion Dollar Grant (closest *schematic90 billion dollar grant*, 0.75); Glunko Conglomeration (closest *your collection*, 0.556); More Goo (closest *more for*, 0.75); Justin Opal (closest *schematic0 opal*, 0.615); Even More Goo (closest *give more*, 0.636); Anotha One (closest *another*, 0.706); Increasingly More Goo (closest *increasing the*, 0.686)
- `IslandInfoRepo` (1, by names): Island 16 (closest *end 16*, 0.667)
- `JadeUpgradeRepo` (2, by names): Depth Charge Disposal (closest *the charming symbols*, 0.585); Optimal Optometry (closest *final outcome to*, 0.606)
- `MealRepo` (2, by names): Turkey of Thank (closest *turkey a la thank*, 0.812); Burned Mello (closest *burned marshmallow*, 0.733)
- `PetUpgradeRepo` (2, by names): Gene Splicing } Helps unlock next Mob type (closest *the chance to unlock the next mob is*, 0.579); Breedability Mobs (closest *breedability spd*, 0.848)
- `RiftBonusRepo` (1, by names): Rift Guy (closest *rift by*, 0.8)
- `RiftMonsterRepo` (3, by names): Ceramic Spirit (closest *spirit*, 0.6); Skydoggie Spirit (closest *idle fire spirit*, 0.625); Samurai Guardian (closest *star cards*, 0.538)
- `SaltLickRepo` (1, by names): Nullo Salt (closest *construction salt*, 0.593)
- `SummonUpgradeRepo` (4, by names): Infinite Essence (closest *white essence*, 0.759); Infinite Health (closest *utilize health*, 0.69); Infinite Damage (closest *main damage*, 0.692); Sharpened Spikes (closest *the spikes*, 0.692)
- `TaskDescriptionRepo` (2, by names): Here Friend! (closest *the friends*, 0.818); Nuh uh (closest *numbah 1*, 0.571)
- `TerritoryFightRepo` (1, by names): BRuh (closest *buncha*, 0.6)
- `TesseractUpgradeRepo` (2, by names): Universe Talent (closest *your talent*, 0.692); Boundless Energy (closest *backup energy*, 0.621)
- `ZenithMarketRepo` (1, by names): KINGDOMERCIAL (closest *in doodle*, 0.455)

### Present only inside a comment

- `CompassUpgradeRepo` (11): Abomination Slayer XXXVI; Abomination Slayer XXXVII; Abomination Slayer XXXVIII; Abomination Slayer XXXIX; Abomination Slayer XL; Abomination Slayer XLI; Abomination Slayer XLII; Abomination Slayer XLIII; Abomination Slayer XLIV; Abomination Slayer XLV; Abomination Slayer XLVI

### Unpaired by words (not confirmed as absent)

- `ConstellationRepo` (3): C2; C4; C6
- `CoralReefUpgradeRepo` (2): Orange...; Blue...
- `DungeonEnhancementRepo` (1): % CRIT DMG
- `SkullShopRepo` (2): Permanently boosts Jade Gain! Current bonus is {x Timecandy1; Permanently boosts something... Current bonus is {x Timecand
- `TaskShopDescRepo` (9): Unlocks recipe to craft Amarok }. Descline2 2 Shoes Pants To; Unlocks recipe to craft Efaunt }. Descline2 2 Shoes Pants To; +{% arcade ball gain rate, so you can get them balls launchi; Boosts Max Lv. to { for 'Telekinetic Storage' Talent. Easy i; Unlocks recipe to craft Chizoar }. Descline2 2 Shoes Pants T; Unlocks recipe to craft Kattle }. Descline2 2 Shoes Pants To; +{ Talent Pts for the 5th tab, which is the Master Class's t; Unlocks recipe to craft Emperor }. Descline2 2 Shoes Pants T; Unlocks recipe to craft Nautilus }. Descline2 2 Shoes Pants 

### Spelt otherwise on the page

- `BubbleRepo`: ENDGAME EFF III → *endgame eff ili* (0.933)
- `GuildTaskRepo`: Play Party Dungeon → *yes play party dungeons* (0.878)
- `TaskDescriptionRepo`: Poof, Cogone! → *poof cogon* (0.952); Mob Bullet Bursting → *bullet bursting* (0.882)
- `TitanRepo`: Dunecastle Duo → *dunecastle dou* (0.929); Ouroboros the Consumer → *ourboros the consumer* (0.977)

## Tables per article

Kind 1 and 2 articles, every table. *Paired* is game rows found on the table; *not in game* is table rows whose subject names no row of the repository.

### The Button

50,793 bytes; last edited 2026-07-05 by Rpgmakeracevx; linked from 4 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 | Press #1 &ndash; #100 | 1 | button presses | `ButtonTaskRepo` | 100 | 100 / 0 | 57 | 44 |
| 1 | 210 | Press #101 &ndash; #200 | 1 | button presses | `ButtonTaskRepo` | 100 | 100 / 0 | 57 | 44 |
| 2 | 416 | Press #201 &ndash; #300 | 1 | button presses | `ButtonTaskRepo` | 100 | 100 / 0 | 57 | 44 |
| 3 | 622 | Press #301 &ndash; #400 | 1 | button presses | `ButtonTaskRepo` | 100 | 100 / 0 | 57 | 44 |
| 4 | 828 | Press #401 &ndash; #500 | 1 | button presses | `ButtonTaskRepo` | 100 | 100 / 0 | 57 | 44 |

### Worlds

43,223 bytes; last edited 2026-09-18 by Acecow; linked from 367 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 15 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 12 | 0 / AreaSection 1, Worldtable/row 11 |  |  |
| 1 | 30 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 2 | 0 / AreaSection 1, Worldtable/row 1 |  |  |
| 2 | 33 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 4 | 0 / AreaSection 1, Worldtable/row 3 |  |  |
| 3 | 38 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 7 | 0 / AreaSection 1, Worldtable/row 6 |  |  |
| 4 | 46 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 4 | 0 / AreaSection 1, Worldtable/row 3 |  |  |
| 5 | 51 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 4 | 0 / AreaSection 1, Worldtable/row 3 |  |  |
| 6 | 56 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 7 | 60 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 2 | 0 / AreaSection 1, Worldtable/row 1 |  |  |
| 8 | 63 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 5 | 0 / AreaSection 1, Worldtable/row 4 |  |  |
| 9 | 69 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 10 | 73 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 4 | 0 / AreaSection 1, Worldtable/row 3 |  |  |
| 11 | 78 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 2 | 0 / AreaSection 1, Worldtable/row 1 |  |  |
| 12 | 81 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 13 | 85 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 5 | 0 / AreaSection 1, Worldtable/row 4 |  |  |
| 14 | 91 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 2 | 0 / AreaSection 1, Worldtable/row 1 |  |  |
| 15 | 94 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 4 | 0 / AreaSection 1, Worldtable/row 3 |  |  |
| 16 | 99 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 17 | 103 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 5 | 0 / AreaSection 1, Worldtable/row 4 |  |  |
| 18 | 109 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 19 | 113 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 20 | 117 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 4 | 0 / AreaSection 1, Worldtable/row 3 |  |  |
| 21 | 122 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 5 | 0 / AreaSection 1, Worldtable/row 4 |  |  |
| 22 | 128 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 23 | 132 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 24 | 136 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 4 | 0 / AreaSection 1, Worldtable/row 3 |  |  |
| 25 | 141 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 2 | 0 / AreaSection 1, Worldtable/row 1 |  |  |
| 26 | 144 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 27 | 148 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 4 | 0 / AreaSection 1, Worldtable/row 3 |  |  |
| 28 | 153 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 29 | 157 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 30 | 166 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 14 | 0 / AreaSection 1, Worldtable/row 13 |  |  |
| 31 | 181 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 5 | 0 / AreaSection 1, Worldtable/row 4 |  |  |
| 32 | 187 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 6 | 0 / AreaSection 1, Worldtable/row 5 |  |  |
| 33 | 194 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 6 | 0 / AreaSection 1, Worldtable/row 5 |  |  |
| 34 | 201 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 35 | 205 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 6 | 0 / AreaSection 1, Worldtable/row 5 |  |  |
| 36 | 212 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 37 | 216 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 4 | 0 / AreaSection 1, Worldtable/row 3 |  |  |
| 38 | 221 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 4 | 0 / AreaSection 1, Worldtable/row 3 |  |  |
| 39 | 226 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 2 | 0 / AreaSection 1, Worldtable/row 1 |  |  |
| 40 | 229 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 41 | 233 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 42 | 237 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 43 | 241 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 44 | 245 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 45 | 249 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 5 | 0 / AreaSection 1, Worldtable/row 4 |  |  |
| 46 | 255 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 47 | 259 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 4 | 0 / AreaSection 1, Worldtable/row 3 |  |  |
| 48 | 264 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 49 | 273 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 2 | 0 / AreaSection 1, Worldtable/row 1 |  |  |
| 50 | 276 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 17 | 0 / AreaSection 1, Worldtable/row 16 |  |  |
| 51 | 294 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 4 | 0 / AreaSection 1, Worldtable/row 3 |  |  |
| 52 | 299 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 53 | 303 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 4 | 0 / AreaSection 1, Worldtable/row 3 |  |  |
| 54 | 308 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 4 | 0 / AreaSection 1, Worldtable/row 3 |  |  |
| 55 | 313 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 56 | 317 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 4 | 0 / AreaSection 1, Worldtable/row 3 |  |  |
| 57 | 322 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 58 | 326 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 59 | 330 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 60 | 334 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 61 | 338 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 62 | 342 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 4 | 0 / AreaSection 1, Worldtable/row 3 |  |  |
| 63 | 347 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 64 | 351 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 2 | 0 / AreaSection 1, Worldtable/row 1 |  |  |
| 65 | 354 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 66 | 358 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 2 | 0 / AreaSection 1, Worldtable/row 1 |  |  |
| 67 | 361 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 2 | 0 / AreaSection 1, Worldtable/row 1 |  |  |
| 68 | 369 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 11 | 0 / AreaSection 1, Worldtable/row 10 |  |  |
| 69 | 382 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 70 | 386 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 71 | 390 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 72 | 394 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 4 | 0 / AreaSection 1, Worldtable/row 3 |  |  |
| 73 | 399 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 74 | 403 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 75 | 407 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 4 | 0 / AreaSection 1, Worldtable/row 3 |  |  |
| 76 | 412 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 4 | 0 / AreaSection 1, Worldtable/row 3 |  |  |
| 77 | 417 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 78 | 421 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 79 | 425 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 80 | 429 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 81 | 433 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 2 | 0 / AreaSection 1, Worldtable/row 1 |  |  |
| 82 | 436 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 2 | 0 / AreaSection 1, Worldtable/row 1 |  |  |
| 83 | 439 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 2 | 0 / AreaSection 1, Worldtable/row 1 |  |  |
| 84 | 447 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 10 | 0 / AreaSection 1, Worldtable/row 9 |  |  |
| 85 | 458 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 86 | 462 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 87 | 466 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 4 | 0 / AreaSection 1, Worldtable/row 3 |  |  |
| 88 | 471 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 4 | 0 / AreaSection 1, Worldtable/row 3 |  |  |
| 89 | 476 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 90 | 480 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 91 | 484 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 92 | 488 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 93 | 492 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 94 | 496 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 95 | 500 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 2 | 0 / AreaSection 1, Worldtable/row 1 |  |  |
| 96 | 503 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 97 | 507 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 2 | 0 / AreaSection 1, Worldtable/row 1 |  |  |
| 98 | 510 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 2 | 0 / AreaSection 1, Worldtable/row 1 |  |  |
| 99 | 513 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 2 | 0 / AreaSection 1, Worldtable/row 1 |  |  |
| 100 | 521 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 9 | 0 / AreaSection 1, Worldtable/row 8 |  |  |
| 101 | 531 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 2 | 0 / AreaSection 1, Worldtable/row 1 |  |  |
| 102 | 534 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 4 | 0 / AreaSection 1, Worldtable/row 3 |  |  |
| 103 | 539 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 104 | 543 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 4 | 0 / AreaSection 1, Worldtable/row 3 |  |  |
| 105 | 549 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 106 | 553 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 1 | 0 / AreaSection 1 |  |  |
| 107 | 556 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 2 | 0 / Worldtable/row 2 |  |  |
| 108 | 559 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 109 | 563 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 4 | 0 / AreaSection 1, Worldtable/row 3 |  |  |
| 110 | 568 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 111 | 572 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 1 | 0 / AreaSection 1 |  |  |
| 112 | 575 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 2 | 0 / Worldtable/row 2 |  |  |
| 113 | 578 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 114 | 582 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 1 | 0 / AreaSection 1 |  |  |
| 115 | 585 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 1 | 0 / Worldtable/row 1 |  |  |
| 116 | 587 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 2 | 0 / AreaSection 1, Worldtable/row 1 |  |  |
| 117 | 590 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 2 | 0 / AreaSection 1, Worldtable/row 1 |  |  |
| 118 | 593 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 2 | 0 / AreaSection 1, Worldtable/row 1 |  |  |
| 119 | 600 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 10 | 0 / AreaSection 1, Worldtable/row 9 |  |  |
| 120 | 612 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 121 | 616 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 4 | 0 / AreaSection 1, Worldtable/row 3 |  |  |
| 122 | 621 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 123 | 625 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 4 | 0 / AreaSection 1, Worldtable/row 3 |  |  |
| 124 | 630 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 4 | 0 / AreaSection 1, Worldtable/row 3 |  |  |
| 125 | 635 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 126 | 639 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 1 | 0 / AreaSection 1 |  |  |
| 127 | 642 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 4 | 0 / Worldtable/row 4 |  |  |
| 128 | 647 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 129 | 652 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 130 | 656 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 3 | 0 / AreaSection 1, Worldtable/row 2 |  |  |
| 131 | 660 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 2 | 0 / AreaSection 1, Worldtable/row 1 |  |  |
| 132 | 663 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 4 | 0 / AreaSection 1, Worldtable/row 3 |  |  |

### Farming

45,260 bytes; last edited 2026-07-04 by Eleven; linked from 39 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 40 | List of Seeds | 1 | seeds | `SeedInfoRepo` | 7 | 7 / 0 | 7 | 0 |
| 1 | 62 | List of Crops | 1 | crops | crops | 21 | 0 / FarmingCrops/row 21 |  |  |
| 2 | 87 | List of Crops | 1 | crops | crops | 25 | 0 / FarmingCrops/row 25 |  |  |
| 3 | 116 | List of Crops | 1 | crops | crops | 15 | 0 / FarmingCrops/row 15 |  |  |
| 4 | 135 | List of Crops | 1 | crops | crops | 23 | 0 / FarmingCrops/row 23 |  |  |
| 5 | 162 | List of Crops | 1 | crops | crops | 23 | 0 / FarmingCrops/row 23 |  |  |
| 6 | 189 | List of Crops | 1 | crops | crops | 123 | 0 / FarmingCrops/row 123 |  |  |
| 7 | 316 | List of Crops | 1 | crops | crops | 100 | 0 / FarmingCrops/row 100 |  |  |
| 8 | 424 | Land Rank Database | 1 | land ranks | land ranks | 20 | 20 / 0 |  |  |
| 9 | 478 | Scientist Blobulyte | 1 | Scientist Blobulyte | `JadeUpgradeRepo` | 9 | 9 / 0 | 9 | 0 |
| 10 | 506 | Day Market | 1 | Day Market | `MarketInfoRepo` | 2 | 2 / 0 | 2 | 0 |
| 11 | 521 | Night Market | 1 | Night Market | `MarketInfoRepo` | 2 | 2 / 0 | 3 | 0 |
| 12 | 574 | Exotic Market | 1 | Exotic Market | `ExoticMarketRepo` | 60 | 0 / ExoticTableRow 60 | 60 | 0 |
| 13 | 643 | Sticker Depot | 1 | stickers | stickers | 7 | 7 / 0 |  |  |
| 14 | 664 | Farming Bonuses | 4 | Farming Bonuses |  | 0 | 0 / 0 |  |  |
| 15 | 668 | Skill Mastery | 1 | skill mastery bonuses | skill mastery bonuses (The Rift) | 7 | 7 / 0 |  |  |

### Breeding

49,888 bytes; last edited 2026-09-13 by BigCoight; linked from 52 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 19 | Unlockable Mobs | 1 | Unlockable Mobs | `PetGeneRepo` | 17 | 17 / 0 | 14 | 0 |
| 1 | 58 | Unlockable Mobs | 1 | Unlockable Mobs | `PetGeneRepo` | 17 | 17 / 0 | 16 | 0 |
| 2 | 97 | Unlockable Mobs | 1 | Unlockable Mobs | `PetGeneRepo` | 18 | 18 / 0 | 15 | 0 |
| 3 | 138 | Unlockable Mobs | 1 | Unlockable Mobs | `PetGeneRepo` | 16 | 16 / 0 | 10 | 0 |
| 4 | 177 | Genetics | 1 | Genetics | `PetGeneRepo` | 34 | 34 / 0 | 33 | 1 |
| 5 | 252 | Egg Rarity | 1 | egg rarities | egg rarities | 11 | 11 / 0 |  |  |
| 6 | 287 | Breedability | 1 | breedability thresholds | breedability | 10 | 10 / 0 |  |  |
| 7 | 320 | Shiny Mobs | 1 | shiny levels | the game's formula (a derived table) | 4 | 4 / 0 |  |  |
| 8 | 344 | Territory Battles | 1 | Territory Battles | `TerritoryFightRepo` | 26 | 26 / 0 | 26 | 0 |
| 9 | 403 | Territories & Spices | 1 | territories and spices | `TerritoryFightRepo` | 26 | 26 / 0 |  |  |
| 10 | 463 | Pet Arena | 1 | pet arena waves | pet arena waves | 50 | 50 / 0 |  |  |
| 11 | 581 | Arena Bonuses | 1 | arena bonuses | `ArenaBonusRepo` | 16 | 16 / 0 | 16 | 4 |
| 12 | 620 | Upgrade Tab | 1 | Upgrade Tab | `PetUpgradeRepo` | 13 | 13 / 0 | 11 | 2 |
| 13 | 655 | Breeding Bonuses | 4 | Breeding Bonuses |  | 0 | 0 / 0 |  |  |
| 14 | 659 | Skill Mastery | 1 | skill mastery bonuses | skill mastery bonuses (The Rift) | 7 | 7 / 0 |  |  |

### Events/Giftmas

31,828 bytes; last edited 2026-02-27 by Crimsonfox; linked from 69 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 14 | Ticket Prizes | 1 | event data | events (W3) | 7 | 7 / 0 |  |  |
| 1 | 34 | Giftmas Shop | 1 | event data | events (W3) | 14 | 14 / 0 |  |  |
| 2 | 69 |  | 1 | event data | events (W3) | 23 | 23 / 0 |  |  |
| 3 | 122 | Dig Locations | 2 | dig locations by date |  | 20 | 20 / 0 |  |  |
| 4 | 180 | Dig Locations | 1 | event data | events (W3) | 6 | 6 / 0 |  |  |
| 5 | 198 | Dig Locations | 1 | event data | events (W3) | 4 | 4 / 0 |  |  |
| 6 | 213 | Dig Locations | 1 | event data | events (W3) | 33 | 33 / 0 |  |  |
| 7 | 295 | Dig Locations | 1 | event data | events (W3) | 17 | 17 / 0 |  |  |
| 8 | 352 | Dig Locations | 1 | event data | events (W3) | 6 | 6 / 0 |  |  |
| 9 | 381 | Dig Locations | 1 | event data | events (W3) | 10 | 10 / 0 |  |  |
| 10 | 437 | Dig Locations | 1 | event data | events (W3) | 12 | 12 / 0 |  |  |
| 11 | 475 | Dig Locations | 3 | Dig Locations | store: ExtraSourceData | 111 | 0 / Sources/datarow 111 |  |  |

### Gem Shop

43,700 bytes; last edited 2026-09-24 by Eleven; linked from 238 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 8 | Gem Packs | 2 | real-money packs and prices |  | 5 | 5 / 0 |  |  |
| 1 | 24 | Special Packs | 2 | real-money packs and prices |  | 3 | 3 / 0 |  |  |
| 2 | 46 | Rotating Packs | 2 | real-money packs and prices |  | 36 | 36 / 0 |  |  |
| 3 | 284 | Seasonal/Limited Time Packs | 2 | real-money packs and prices |  | 11 | 11 / 0 |  |  |
| 4 | 389 | Card Packs | 1 | card pack odds | card pack odds | 9 | 9 / 0 |  |  |
| 5 | 414 | Card Packs | 1 | card pack odds | card pack odds | 19 | 19 / 0 |  |  |
| 6 | 457 | Card Packs | 1 | card pack odds | card pack odds | 3 | 3 / 0 |  |  |
| 7 | 467 | Card Packs | 1 | card pack odds | card pack odds | 12 | 12 / 0 |  |  |
| 8 | 496 | Card Packs | 1 | card pack odds | card pack odds | 9 | 9 / 0 |  |  |
| 9 | 533 | Quality Obol Stack | 4 | layout |  | 1 | 1 / 0 |  |  |
| 10 | 537 | Quality Obol Stack | 1 | gem shop items | `GemShopRepo` | 137 | 1 / Sources/datarow 136 |  |  |
| 11 | 564 | Quality Obol Stack | 1 | gem shop items | `GemShopRepo` | 6 | 0 / Gemshop/row 6 |  |  |
| 12 | 574 | Quality Obol Stack | 1 | gem shop items | `GemShopRepo` | 1 | 0 / Gemshop/row 1 |  |  |
| 13 | 579 | Quality Obol Stack | 4 | note |  | 1 | 1 / 0 |  |  |

### Post Office

16,660 bytes; last edited 2025-05-16 by Candy; linked from 153 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 17 | Orders | 1 | streak bonuses | post office streaks | 2 | 2 / 0 |  |  |
| 1 | 42 | Orders | 1 | streak bonuses | post office streaks | 2 | 2 / 0 |  |  |
| 2 | 67 | Orders | 1 | streak bonuses | post office streaks | 2 | 2 / 0 |  |  |
| 3 | 92 | Orders | 1 | streak bonuses | post office streaks | 2 | 2 / 0 |  |  |
| 4 | 145 | Upgrade Tab 1 | 1 | Upgrade Tab 1 | `PostOfficeUpgradesRepo` | 12 | 0 / Boxes/row 12 | 12 | 0 |
| 5 | 162 | Upgrade Tab 2 | 1 | Upgrade Tab 2 | `PostOfficeUpgradesRepo` | 12 | 0 / Boxes/row 12 | 12 | 0 |
| 6 | 186 | Companies & Rewards | 1 | post office orders | post office orders | 23 | 0 / Orders/rowO 23 |  |  |
| 7 | 211 | Companies & Rewards | 3 | Companies & Rewards | store: PORewards | 12 | 0 / Orders/rowR 12 |  |  |
| 8 | 228 | Companies & Rewards | 1 | post office orders | post office orders | 31 | 0 / Orders/rowO 31 |  |  |
| 9 | 261 | Companies & Rewards | 3 | Companies & Rewards | store: PORewards | 15 | 0 / Orders/rowR 15 |  |  |
| 10 | 281 | Companies & Rewards | 1 | post office orders | post office orders | 26 | 0 / Orders/rowO 26 |  |  |
| 11 | 309 | Companies & Rewards | 3 | Companies & Rewards | store: PORewards | 14 | 0 / Orders/rowR 14 |  |  |
| 12 | 328 | Companies & Rewards | 1 | post office orders | post office orders | 8 | 0 / Orders/rowO 8 |  |  |
| 13 | 338 | Companies & Rewards | 3 | Companies & Rewards | store: PORewards | 17 | 0 / Orders/rowR 17 |  |  |
| 14 | 360 | Companies & Rewards | 1 | post office orders | post office orders | 14 | 0 / Orders/rowO 14 |  |  |
| 15 | 376 | Companies & Rewards | 3 | Companies & Rewards | store: PORewards | 21 | 0 / Orders/rowR 21 |  |  |
| 16 | 402 | Companies & Rewards | 1 | post office orders | post office orders | 16 | 0 / Orders/rowO 16 |  |  |
| 17 | 420 | Companies & Rewards | 3 | Companies & Rewards | store: PORewards | 9 | 0 / Orders/rowR 9 |  |  |

### Events/Anniversary

23,774 bytes; last edited 2026-04-21 by Crimsonfox; linked from 59 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 11 | 5th Year Ticket Prizes | 1 | event data | events (W3) | 7 | 7 / 0 |  |  |
| 1 | 31 |  | 1 | event data | events (W3) | 14 | 14 / 0 |  |  |
| 2 | 67 | Dig Locations | 2 | dig locations by date |  | 18 | 18 / 0 |  |  |
| 3 | 128 | Dig Locations | 1 | event data | events (W3) | 7 | 7 / 0 |  |  |
| 4 | 150 | Dig Locations | 1 | event data | events (W3) | 42 | 42 / 0 |  |  |
| 5 | 246 | Dig Locations | 1 | event data | events (W3) | 42 | 42 / 0 |  |  |
| 6 | 333 | Dig Locations | 3 | Dig Locations | store: ExtraSourceData | 88 | 0 / Sources/datarow 88 |  |  |

### Events/Summer Break

22,395 bytes; last edited 2025-07-19 by Yairzzz; linked from 58 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 9 |  | 1 | event data | events (W3) | 4 | 4 / 0 |  |  |
| 1 | 23 |  | 1 | event data | events (W3) | 4 | 4 / 0 |  |  |
| 2 | 39 |  | 1 | event data | events (W3) | 35 | 35 / 0 |  |  |
| 3 | 123 |  | 1 | event data | events (W3) | 19 | 19 / 0 |  |  |
| 4 | 181 |  | 1 | event data | events (W3) | 4 | 4 / 0 |  |  |
| 5 | 196 |  | 1 | event data | events (W3) | 30 | 30 / 0 |  |  |
| 6 | 278 |  | 1 | event data | events (W3) | 19 | 19 / 0 |  |  |
| 7 | 337 |  | 1 | event data | events (W3) | 29 | 29 / 0 |  |  |
| 8 | 399 |  | 1 | event data | events (W3) | 3 | 3 / 0 |  |  |
| 9 | 422 |  | 1 | event data | events (W3) | 10 | 10 / 0 |  |  |
| 10 | 455 |  | 4 |  |  | 2 | 2 / 0 |  |  |
| 11 | 465 |  | 4 |  |  | 3 | 3 / 0 |  |  |
| 12 | 478 |  | 1 | event data | events (W3) | 4 | 4 / 0 |  |  |
| 13 | 492 |  | 3 |  | store: ExtraSourceData | 52 | 0 / Sources/datarow 52 |  |  |

### Summoning

38,380 bytes; last edited 2026-09-05 by M8theone; linked from 38 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 30 | Stone Battles | 1 | summoning stone battles | summoning battles | 9 | 0 / SummoningBattle/Row 9 |  |  |
| 1 | 43 | Stone Battles | 1 | summoning stone battles | summoning battles | 15 | 0 / SummoningBattle/Row 15 |  |  |
| 2 | 62 | Stone Battles | 1 | summoning stone battles | summoning battles | 11 | 0 / SummoningBattle/Row 11 |  |  |
| 3 | 77 | Stone Battles | 1 | summoning stone battles | summoning battles | 14 | 0 / SummoningBattle/Row 14 |  |  |
| 4 | 95 | Stone Battles | 1 | summoning stone battles | summoning battles | 13 | 0 / SummoningBattle/Row 13 |  |  |
| 5 | 112 | Stone Battles | 1 | summoning stone battles | summoning battles | 13 | 0 / SummoningBattle/Row 13 |  |  |
| 6 | 129 | Stone Battles | 1 | summoning stone battles | summoning battles | 14 | 0 / SummoningBattle/Row 14 |  |  |
| 7 | 147 | Stone Battles | 1 | summoning stone battles | summoning battles | 18 | 0 / SummoningBattle/Row 18 |  |  |
| 8 | 181 | Summoning Stones Bosses | 1 | Summoning Stones Bosses | `SummonUpgradeRepo` | 7 | 7 / 0 | 6 | 1 |
| 9 | 200 | Upgrades | 1 | Upgrades | `SummonUpgradeRepo` | 10 | 10 / 0 | 10 | 0 |
| 10 | 225 | Upgrades | 1 | Upgrades | `SummonUpgradeRepo` | 9 | 9 / 0 | 9 | 0 |
| 11 | 248 | Upgrades | 1 | Upgrades | `SummonUpgradeRepo` | 10 | 10 / 0 | 10 | 0 |
| 12 | 273 | Upgrades | 1 | Upgrades | `SummonUpgradeRepo` | 10 | 10 / 0 | 10 | 0 |
| 13 | 298 | Upgrades | 1 | Upgrades | `SummonUpgradeRepo` | 9 | 9 / 0 | 10 | 0 |
| 14 | 321 | Upgrades | 1 | Upgrades | `SummonUpgradeRepo` | 9 | 9 / 0 | 9 | 0 |
| 15 | 344 | Upgrades | 1 | Upgrades | `SummonUpgradeRepo` | 11 | 11 / 0 | 8 | 3 |
| 16 | 372 | Upgrades | 1 | Upgrades | `SummonUpgradeRepo` | 11 | 11 / 0 | 11 | 0 |
| 17 | 400 | Familiars | 1 | Familiars | `SummonUpgradeRepo` | 8 | 8 / 0 | 7 | 0 |
| 18 | 469 | Summoning Bonuses | 4 | Summoning Bonuses |  | 0 | 0 / 0 |  |  |
| 19 | 473 | Skill Mastery | 1 | skill mastery bonuses | skill mastery bonuses (The Rift) | 7 | 7 / 0 |  |  |

### Wind Walker

29,538 bytes; last edited 2026-09-12 by M8theone; linked from 144 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 31 | Abominations | 1 | abominations | `TitanRepo` | 35 | 35 / 0 | 26 | 9 |
| 1 | 106 | Compass Upgrades | 1 | Compass Upgrades | `CompassUpgradeRepo` | 2 | 0 / Compass/row 2 | 2 | 0 |
| 2 | 114 | Compass Upgrades | 1 | Compass Upgrades | `CompassUpgradeRepo` | 25 | 0 / Compass/row 25 | 25 | 0 |
| 3 | 145 | Compass Upgrades | 1 | Compass Upgrades | `CompassUpgradeRepo` | 32 | 0 / Compass/row 32 | 32 | 0 |
| 4 | 183 | Compass Upgrades | 1 | Compass Upgrades | `CompassUpgradeRepo` | 27 | 0 / Compass/row 27 | 27 | 0 |
| 5 | 216 | Compass Upgrades | 1 | Compass Upgrades | `CompassUpgradeRepo` | 39 | 0 / Compass/row 39 | 39 | 0 |
| 6 | 261 | Compass Upgrades | 1 | Compass Upgrades | `CompassUpgradeRepo` | 35 | 0 / Compass/row 35 | 35 | 0 |

### Alchemy

41,375 bytes; last edited 2026-09-08 by Ye Basteurd; linked from 140 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 38 | Brewing | 1 | cauldron brewing values | cauldron brewing | 4 | 4 / 0 |  |  |
| 1 | 98 | Liquids | 3 | Liquids | store: ExtraSourceData | 1 | 0 / Sources/datarow 1 |  |  |
| 2 | 100 | Liquids | 3 | Liquids | store: ExtraSourceData | 1 | 0 / Sources/datarow 1 |  |  |
| 3 | 102 | Liquids | 3 | Liquids | store: ExtraSourceData | 1 | 0 / Sources/datarow 1 |  |  |
| 4 | 104 | Liquids | 3 | Liquids | store: ExtraSourceData | 1 | 0 / Sources/datarow 1 |  |  |
| 5 | 114 | Liquid Shop | 1 | Liquid Shop stock | `BubbleRepo` | 9 | 9 / 0 | 9 | 0 |
| 6 | 171 | Liquid Shop | 1 | Liquid Shop stock | `BubbleRepo` | 9 | 9 / 0 | 5 | 0 |
| 7 | 227 | Liquid Shop | 1 | Liquid Shop stock | `BubbleRepo` | 44 | 0 / Sources/datarow 44 |  |  |
| 8 | 275 | Distilled Water/Dense Water Costs | 1 | Liquid Shop costs | the game's formula (a derived table) | 16 | 16 / 0 |  |  |
| 9 | 350 | Bargain Tag Costs | 1 | Liquid Shop costs | the game's formula (a derived table) | 14 | 14 / 0 |  |  |
| 10 | 404 | Purchased Obol Costs | 1 | Liquid Shop costs | the game's formula (a derived table) | 4 | 4 / 0 |  |  |
| 11 | 433 | Purchased Obol Costs | 1 | Liquid Shop costs | the game's formula (a derived table) | 4 | 4 / 0 |  |  |
| 12 | 462 | Purchased Obol Costs | 1 | Liquid Shop costs | the game's formula (a derived table) | 4 | 4 / 0 |  |  |
| 13 | 644 | Weak UPG Stone Chance Table | 1 | upgrade stone success chances | upgrade stones | 5 | 5 / 0 |  |  |
| 14 | 716 | Sigils | 1 | Sigils | `SigilRepo` | 24 | 24 / 0 | 24 | 0 |
| 15 | 772 | Level up Gift Rewards | 1 | level-up gift rewards | Alchemy level-up gifts | 16 | 16 / 0 |  |  |
| 16 | 808 | Level up Gift Rewards | 3 | Level up Gift Rewards | store: ExtraSourceData | 26 | 0 / Sources/datarow 26 |  |  |
| 17 | 836 | Alchemy Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |
| 18 | 841 | Skill Mastery | 1 | skill mastery bonuses | skill mastery bonuses (The Rift) | 7 | 7 / 0 |  |  |

### Sneaking

62,552 bytes; last edited 2026-03-01 by Acecow; linked from 54 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 35 | Untying | 1 | untying | sneaking untie floors | 9 | 9 / 0 |  |  |
| 1 | 60 | Floors | 1 | sneaking floors | sneaking floors | 12 | 12 / 0 |  |  |
| 2 | 201 | Upgrades | 1 | Upgrades | `NinjaUpgradeRepo` | 28 | 28 / 0 | 28 | 0 |
| 3 | 274 | Jade Emporium | 1 | Jade Emporium | `JadeUpgradeRepo` | 45 | 45 / 0 | 45 | 0 |
| 4 | 374 | Helmets | 1 | Helmets | `NinjaItemRepo` | 15 | 15 / 0 | 15 | 0 |
| 5 | 414 | Weapons | 1 | Weapons | `NinjaItemRepo` | 12 | 12 / 0 | 12 | 0 |
| 6 | 454 | Charms | 1 | Charms | `NinjaItemRepo` | 25 | 25 / 0 | 25 | 0 |
| 7 | 515 | Gems | 1 | Gems | `NinjaItemRepo` | 8 | 8 / 0 | 8 | 0 |
| 8 | 550 | Pristine Charms | 1 | Pristine Charms | `NinjaItemRepo` | 12 | 12 / 0 | 12 | 0 |
| 9 | 587 | Symbols | 1 | Symbols | `NinjaItemRepo` | 3 | 3 / 0 | 3 | 0 |
| 10 | 622 | Sneak Mastery | 1 | skill mastery bonuses | skill mastery bonuses (The Rift) | 8 | 8 / 0 |  |  |
| 11 | 644 | Sneaking Bonuses | 4 | Sneaking Bonuses |  | 0 | 0 / 0 |  |  |
| 12 | 648 | Skill Mastery | 1 | skill mastery bonuses | skill mastery bonuses (The Rift) | 7 | 7 / 0 |  |  |

### The Caverns/Shallow Caverns

21,521 bytes; last edited 2026-09-27 by BigCoight; linked from 5 articles; in W2's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 19 | Shallow Caverns | 1 | cavern data | caverns (W2) | 10 | 10 / 0 |  |  |
| 1 | 43 | Shallow Caverns | 1 | cavern data | caverns (W2) | 9 | 9 / 0 |  |  |
| 2 | 90 | Shallow Caverns | 1 | cavern data | caverns (W2) | 8 | 8 / 0 |  |  |
| 3 | 110 | Shallow Caverns | 1 | cavern data | caverns (W2) | 25 | 25 / 0 |  |  |
| 4 | 179 | Shallow Caverns | 1 | cavern data | caverns (W2) | 8 | 8 / 0 |  |  |
| 5 | 207 | Shallow Caverns | 1 | cavern data | caverns (W2) | 11 | 11 / 0 |  |  |
| 6 | 234 | Shallow Caverns | 1 | cavern data | caverns (W2) | 25 | 25 / 0 |  |  |
| 7 | 289 | Shallow Caverns | 1 | cavern data | caverns (W2) | 10 | 10 / 0 |  |  |
| 8 | 312 | Shallow Caverns | 1 | cavern data | caverns (W2) | 17 | 17 / 0 |  |  |
| 9 | 349 | Shallow Caverns | 1 | cavern data | caverns (W2) | 25 | 25 / 0 |  |  |
| 10 | 414 | Shallow Caverns | 1 | Shallow Caverns | `BellActionRepo` | 4 | 4 / 0 | 4 | 0 |
| 11 | 426 | Shallow Caverns | 1 | cavern data | caverns (W2) | 6 | 6 / 0 |  |  |
| 12 | 442 | Shallow Caverns | 1 | cavern data | caverns (W2) | 10 | 10 / 0 |  |  |

### The Caverns/Glowshroom Tunnels

40,671 bytes; last edited 2026-09-27 by BigCoight; linked from 7 articles; in W2's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 11 | Glowshroom Tunnels | 1 | cavern data | caverns (W2) | 7 | 7 / 0 |  |  |
| 1 | 29 | Glowshroom Tunnels | 1 | Glowshroom Tunnels | `HarpNotesRepo` | 10 | 10 / 0 | 10 | 0 |
| 2 | 64 | Glowshroom Tunnels | 1 | Glowshroom Tunnels | `LampWishRepo` | 12 | 12 / 0 | 12 | 0 |
| 3 | 113 | Glowshroom Tunnels | 1 | cavern data | caverns (W2) | 21 | 21 / 0 |  |  |
| 4 | 168 | Glowshroom Tunnels | 1 | cavern data | caverns (W2) | 8 | 8 / 0 |  |  |
| 5 | 189 | Glowshroom Tunnels | 1 | cavern data | caverns (W2) | 2 | 2 / 0 |  |  |
| 6 | 213 | Glowshroom Tunnels | 1 | cavern data | caverns (W2) | 85 | 85 / 0 |  |  |
| 7 | 387 | Glowshroom Tunnels | 1 | cavern data | caverns (W2) | 2 | 2 / 0 |  |  |
| 8 | 401 | Glowshroom Tunnels | 1 | cavern data | caverns (W2) | 11 | 11 / 0 |  |  |

### Vendors

17,475 bytes; last edited 2026-09-18 by Acecow; linked from 31 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 5 | Blunder Hills | 3 | Blunder Hills | store: VendorItems | 26 | 0 / Vendoritem 26 |  |  |
| 1 | 35 | Encroaching Forest Villas | 3 | Encroaching Forest Villas | store: VendorItems | 14 | 0 / Vendoritem 14 |  |  |
| 2 | 55 | Yum Yum Grotto | 3 | Yum Yum Grotto | store: VendorItems | 21 | 0 / Vendoritem 21 |  |  |
| 3 | 81 | Faraway Piers | 3 | Faraway Piers | store: VendorItems | 13 | 0 / Vendoritem 13 |  |  |
| 4 | 100 | Frostbite Towndra | 3 | Frostbite Towndra | store: VendorItems | 23 | 0 / Vendoritem 23 |  |  |
| 5 | 130 | Outer World Town | 3 | Outer World Town | store: VendorItems | 17 | 0 / Vendoritem 17 |  |  |
| 6 | 153 | Magma Rivertown | 3 | Magma Rivertown | store: VendorItems | 9 | 0 / Vendoritem 9 |  |  |
| 7 | 168 | Spirit Village | 3 | Spirit Village | store: VendorItems | 13 | 0 / Vendoritem 13 |  |  |
| 8 | 187 | Shimmerfin Grove | 3 | Shimmerfin Grove | store: VendorItems | 13 | 0 / Vendoritem 13 |  |  |
| 9 | 208 | Ez Access | 1 | Ez Access | `AchievementRepo` | 6 | 6 / 0 | 6 | 0 |

### Star Signs

15,369 bytes; last edited 2025-11-22 by WhallamusDream; linked from 41 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 8 |  | 1 |  | `StarSignRepo` | 35 | 1 / Starsigns/row 34 | 34 | 1 |
| 1 | 48 |  | 1 |  | `StarSignRepo` | 31 | 1 / Starsigns/row 30 | 33 | 1 |
| 2 | 84 |  | 1 |  | `StarSignRepo` | 31 | 1 / Starsigns/row 30 | 17 | 14 |
| 3 | 121 | Constellations | 1 | constellations | `ConstellationRepo` | 50 | 1 / Constellations/row 49 | 46 | 21 |

### Events/Valenslimes Day

18,827 bytes; last edited 2026-03-26 by Crimsonfox; linked from 5 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 15 | Bittersweet Bites Prizes | 1 | event data | events (W3) | 7 | 7 / 0 |  |  |
| 1 | 34 |  | 1 | event data | events (W3) | 14 | 14 / 0 |  |  |
| 2 | 70 | Dig Locations | 2 | dig locations by date |  | 11 | 11 / 0 |  |  |
| 3 | 108 | Dig Locations | 1 | event data | events (W3) | 7 | 7 / 0 |  |  |
| 4 | 128 | Dig Locations | 1 | event data | events (W3) | 4 | 4 / 0 |  |  |
| 5 | 143 | Dig Locations | 1 | event data | events (W3) | 25 | 25 / 0 |  |  |
| 6 | 218 | Dig Locations | 1 | event quests | event quests | 2 | 0 / Quest/row 2 |  |  |
| 7 | 224 | Dig Locations | 1 | event data | events (W3) | 11 | 11 / 0 |  |  |
| 8 | 248 | Dig Locations | 3 | Dig Locations | store: ExtraSourceData | 53 | 0 / Sources/datarow 53 |  |  |

### Tasks/Unlocks

6,652 bytes; last edited 2024-07-01 by Garthebarbarian; linked from 16 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 5 | Unlockables | 1 | task unlocks | `TaskUnlocksRepo` | 16 | 0 / Taskunlocks/row 16 |  |  |
| 1 | 25 | Unlockables | 1 | task unlocks | `TaskUnlocksRepo` | 28 | 0 / Taskunlocks/row 28 |  |  |
| 2 | 57 | Unlockables | 1 | task unlocks | `TaskUnlocksRepo` | 28 | 0 / Taskunlocks/row 28 |  |  |
| 3 | 89 | Unlockables | 1 | task unlocks | `TaskUnlocksRepo` | 32 | 0 / Taskunlocks/row 32 |  |  |
| 4 | 137 | Unlocks Required for Tabs | 1 | task unlock requirements | `TaskUnlocksRepo` | 7 | 7 / 0 |  |  |
| 5 | 160 | Task Trophies Required for Unlocks | 1 | task unlock requirements | `TaskUnlocksRepo` | 17 | 17 / 0 |  |  |

### Cooking

64,341 bytes; last edited 2026-09-02 by M8theone; linked from 46 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 109 | Table Upgrades | 1 | kitchen table upgrades | kitchen upgrades | 10 | 10 / 0 |  |  |
| 1 | 135 | Meals | 1 | Meals | `MealRepo` | 74 | 74 / 0 | 71 | 3 |
| 2 | 305 | Leveling Meals | 1 | meal levelling costs | the game's formula (a derived table) | 11 | 11 / 0 |  |  |
| 3 | 475 | Using Ribbons | 1 | ribbon ranks | ribbons | 20 | 20 / 0 |  |  |
| 4 | 521 | Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |
| 5 | 525 | Skill Mastery | 1 | skill mastery bonuses | skill mastery bonuses (The Rift) | 7 | 7 / 0 |  |  |

### Gaming

41,201 bytes; last edited 2026-08-06 by Rpgmakeracevx; linked from 48 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 38 | Mutation | 1 | gaming plants | gaming plants | 10 | 10 / 0 |  |  |
| 1 | 69 | Imports | 1 | gaming imports | gaming imports | 9 | 9 / 0 |  |  |
| 2 | 85 | Imports | 1 | import ranks | the game's formula (a derived table) | 6 | 6 / 0 |  |  |
| 3 | 148 | Imports | 1 | guess chances | the game's formula (a derived table) | 11 | 11 / 0 |  |  |
| 4 | 177 | Imports | 4 | prose |  | 3 | 3 / 0 |  |  |
| 5 | 201 | Imports | 1 | snail log | gaming snail | 51 | 51 / 0 |  |  |
| 6 | 322 | Superbits | 1 | Superbits | `GamingSuperbitsRepo` | 4 | 4 / 0 | 4 | 0 |
| 7 | 336 | Superbits | 3 | Superbits | store: ExtraSourceData | 1 | 0 / Sources/datarow 1 |  |  |
| 8 | 340 | Superbits | 1 | Superbits | `GamingSuperbitsRepo` | 4 | 4 / 0 | 4 | 0 |
| 9 | 353 | Superbits | 3 | Superbits | store: ExtraSourceData | 1 | 0 / Sources/datarow 1 |  |  |
| 10 | 357 | Superbits | 1 | Superbits | `GamingSuperbitsRepo` | 4 | 4 / 0 | 4 | 0 |
| 11 | 370 | Superbits | 3 | Superbits | store: ExtraSourceData | 1 | 0 / Sources/datarow 1 |  |  |
| 12 | 379 | Palette | 1 | palette messages | palette messages | 8 | 8 / 0 |  |  |
| 13 | 399 | Palette | 1 | Palette | `GamingPaletteRepo` | 5 | 5 / 0 | 5 | 0 |
| 14 | 459 | Gaming Bonuses | 4 | Gaming Bonuses |  | 0 | 0 / 0 |  |  |
| 15 | 463 | Skill Mastery | 1 | skill mastery bonuses | skill mastery bonuses (The Rift) | 7 | 7 / 0 |  |  |

### Tasks/Blunder Hills

17,482 bytes; last edited 2025-11-25 by NineOfStars; linked from 10 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 12 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 1 | 25 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 2 | 38 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 3 | 51 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 4 | 64 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 5 | 77 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 6 | 90 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 7 | 103 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 | 1 | 9 |
| 8 | 116 |  | 1 | tasks | `TaskDescriptionRepo` | 28 | 0 / Tasks/row 28 | 27 | 1 |
| 9 | 147 |  | 1 | merit shop | `TaskShopDescRepo` | 7 | 0 / Meritshop/row 7 | 14 | 1 |

### Sailing

28,787 bytes; last edited 2026-09-27 by BigCoight; linked from 48 articles; in W2's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 13 | Slot Unlock Costs | 1 | slot unlock costs | the game's formula (a derived table) | 2 | 2 / 0 |  |  |
| 1 | 25 | Captains | 1 | captains | `CaptainBonusRepo` | 2 | 2 / 0 |  |  |
| 2 | 36 | Captains | 1 | captains | `CaptainBonusRepo` | 6 | 6 / 0 | 5 | 1 |
| 3 | 62 | Ships | 1 | ship tiers | ship tiers | 1 | 1 / 0 |  |  |
| 4 | 79 | Chests | 1 | chests | sailing chests | 6 | 6 / 0 |  |  |
| 5 | 123 | Sailing | 1 | sailing islands | `IslandInfoRepo` | 16 | 0 / Sailing/Islandrow 16 | 16 | 0 |
| 6 | 156 | Artifacts | 1 | Artifacts | `ArtifactRepo` | 74 | 74 / 0 | 37 | 37 |
| 7 | 544 | Sailing Bonuses | 4 | Sailing Bonuses |  | 0 | 0 / 0 |  |  |
| 8 | 548 | Skill Mastery | 1 | skill mastery bonuses | skill mastery bonuses (The Rift) | 7 | 7 / 0 |  |  |

### Portal Requirements

17,213 bytes; last edited 2026-06-22 by WhallamusDream; linked from 3 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 8 |  | 1 | portal requirements | `MapPortalsRepo` | 17 | 0 / PortalRequirementsTable/row 17 |  |  |
| 1 | 118 |  | 1 | portal requirements | `MapPortalsRepo` | 6 | 0 / PortalRequirementsTable/row 6 |  |  |
| 2 | 161 |  | 1 | portal requirements | `MapPortalsRepo` | 11 | 0 / PortalRequirementsTable/row 11 |  |  |
| 3 | 241 |  | 1 | portal requirements | `MapPortalsRepo` | 3 | 0 / PortalRequirementsTable/row 3 |  |  |
| 4 | 266 |  | 1 | portal requirements | `MapPortalsRepo` | 14 | 0 / PortalRequirementsTable/row 14 |  |  |
| 5 | 368 |  | 1 | portal requirements | `MapPortalsRepo` | 14 | 0 / PortalRequirementsTable/row 14 |  |  |
| 6 | 472 |  | 1 | portal requirements | `MapPortalsRepo` | 13 | 0 / PortalRequirementsTable/row 13 |  |  |
| 7 | 569 |  | 1 | portal requirements | `MapPortalsRepo` | 14 | 0 / PortalRequirementsTable/row 14 |  |  |
| 8 | 673 |  | 1 | portal requirements | `MapPortalsRepo` | 21 | 0 / PortalRequirementsTable/row 21 |  |  |

### Arcane Cultist

16,228 bytes; last edited 2026-09-03 by BigCoight; linked from 143 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 23 | Leveling Up Arcane Crystal's Bonus | 1 | arcane crystal bonus by kills | the game's formula (a derived table) | 50 | 50 / 0 |  |  |
| 1 | 141 | The Tesseract | 1 | The Tesseract | `TesseractUpgradeRepo` | 59 | 59 / 0 | 58 | 0 |

### Tasks/Yum Yum Desert

13,775 bytes; last edited 2025-11-26 by Eleven; linked from 22 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 12 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 1 | 25 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 | 1 | 9 |
| 2 | 38 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 3 | 51 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 | 1 | 9 |
| 4 | 64 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 5 | 77 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 6 | 90 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 7 | 103 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 | 1 | 9 |
| 8 | 116 |  | 1 | tasks | `TaskDescriptionRepo` | 18 | 0 / Tasks/row 18 | 17 | 1 |
| 9 | 137 |  | 1 | merit shop | `TaskShopDescRepo` | 8 | 0 / Meritshop/row 8 | 13 | 2 |

### The Caverns/Underground Overgrowth

19,000 bytes; last edited 2026-09-27 by BigCoight; linked from 8 articles; in W2's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 15 | Underground Overgrowth | 1 | cavern data | caverns (W2) | 12 | 12 / 0 |  |  |
| 1 | 44 | Underground Overgrowth | 1 | cavern data | caverns (W2) | 10 | 10 / 0 |  |  |
| 2 | 70 | Underground Overgrowth | 1 | cavern data | caverns (W2) | 40 | 40 / 0 |  |  |
| 3 | 317 | Underground Overgrowth | 1 | cavern data | caverns (W2) | 8 | 8 / 0 |  |  |
| 4 | 343 | Underground Overgrowth | 1 | cavern data | caverns (W2) | 11 | 11 / 0 |  |  |
| 5 | 385 | Underground Overgrowth | 1 | cavern data | caverns (W2) | 6 | 6 / 0 |  |  |
| 6 | 401 | Underground Overgrowth | 1 | cavern data | caverns (W2) | 19 | 19 / 0 |  |  |

### Tasks/Frostbite Tundra

10,807 bytes; last edited 2025-02-26 by Kiokurashi; linked from 20 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 3 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 1 | 16 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 2 | 29 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 3 | 42 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 4 | 55 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 5 | 68 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 6 | 81 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 7 | 94 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 8 | 107 |  | 1 | tasks | `TaskDescriptionRepo` | 17 | 0 / Tasks/row 17 | 17 | 0 |
| 9 | 128 |  | 1 | merit shop | `TaskShopDescRepo` | 7 | 0 / Meritshop/row 7 | 10 | 2 |

### Arcade

12,927 bytes; last edited 2026-09-24 by Eleven; linked from 71 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 12 | Bucket Rewards by Color | 1 | arcade bucket rewards | `ArcadeRewardRepo` | 3 | 3 / 0 |  |  |
| 1 | 23 | Bucket Rewards by Color | 1 | arcade bucket rewards | `ArcadeRewardRepo` | 6 | 6 / 0 |  |  |
| 2 | 40 | Bucket Rewards by Color | 1 | arcade bucket rewards | `ArcadeRewardRepo` | 8 | 8 / 0 |  |  |
| 3 | 61 | Bucket Rewards by Color | 1 | arcade bucket rewards | `ArcadeRewardRepo` | 11 | 11 / 0 |  |  |
| 4 | 88 | Bucket Rewards by Color | 1 | arcade bucket rewards | `ArcadeRewardRepo` | 13 | 13 / 0 |  |  |
| 5 | 119 | Bucket Rewards by Color | 1 | arcade bucket rewards | `ArcadeRewardRepo` | 9 | 9 / 0 |  |  |
| 6 | 144 | Bucket Rewards by Color | 1 | arcade bucket rewards | `ArcadeRewardRepo` | 3 | 3 / 0 |  |  |
| 7 | 158 | Rare Reward Odds* | 1 | arcade bucket rewards | `ArcadeRewardRepo` | 18 | 18 / 0 |  |  |
| 8 | 272 | Bonus Cost | 1 | arcade bonus costs | the game's formula (a derived table) | 6 | 6 / 0 |  |  |
| 9 | 292 | Bonus Rotation | 3 | Bonus Rotation | store: ExtraSourceData | 25 | 0 / Sources/datarow 25 |  |  |

### Equinox

16,152 bytes; last edited 2026-09-27 by BigCoight; linked from 17 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 11 | Dream Upgrades | 1 | Dream Upgrades | `DreamUpgradeRepo` | 14 | 14 / 0 | 13 | 0 |
| 1 | 45 | Dream Clouds | 1 | dream challenges | `DreamChallengeRepo` | 36 | 36 / 0 | 37 | 1 |
| 2 | 123 | Equinox Nightmares | 1 | dream challenges | `DreamChallengeRepo` | 41 | 41 / 0 | 42 | 3 |
| 3 | 211 | Equinox Bar | 1 | equinox bar requirements | equinox bar | 10 | 10 / 0 |  |  |

### Construction

23,818 bytes; last edited 2026-09-27 by BigCoight; linked from 84 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 45 | Refinery | 3 | Refinery | store: ExtraSourceData | 6 | 0 / Refinery/row 6 |  |  |
| 1 | 57 | Powering up | 1 | refinery power ranks | the game's formula (a derived table) | 20 | 20 / 0 |  |  |
| 2 | 133 | Basic Cogs | 1 | cogs | cogs | 11 | 11 / 0 |  |  |
| 3 | 213 | Jewel Cogs | 1 | cogs | cogs | 6 | 6 / 0 |  |  |
| 4 | 240 | Boost Cogs | 1 | cogs | cogs | 9 | 9 / 0 |  |  |
| 5 | 313 | Boost Cogs | 1 | cogs | cogs | 5 | 5 / 0 |  |  |
| 6 | 347 | Zen Cogs | 1 | cogs | cogs | 3 | 3 / 0 |  |  |
| 7 | 375 | Flags | 1 | flag requirements | flags | 8 | 8 / 0 |  |  |
| 8 | 395 | Flags | 1 | flag requirements | flags | 12 | 12 / 0 |  |  |
| 9 | 526 | Trimmed Construction Slots | 2 | construction slot sources from every system |  | 5 | 5 / 0 |  |  |
| 10 | 542 | Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |
| 11 | 546 | Skill Mastery | 1 | skill mastery bonuses | skill mastery bonuses (The Rift) | 7 | 7 / 0 |  |  |
| 12 | 568 | Construct Mastery | 1 | skill mastery bonuses | skill mastery bonuses (The Rift) | 7 | 7 / 0 |  |  |

### Obols

20,656 bytes; last edited 2026-09-13 by Eleven; linked from 97 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 22 | Equipping Obols | 1 | obol rules | obol rules | 5 | 5 / 0 |  |  |
| 1 | 26 | Equipping Obols | 4 | Equipping Obols |  | 1 | 1 / 0 |  |  |
| 2 | 32 | Equipping Obols | 4 | Equipping Obols |  | 1 | 1 / 0 |  |  |
| 3 | 38 | Equipping Obols | 4 | Equipping Obols |  | 1 | 1 / 0 |  |  |
| 4 | 44 | Equipping Obols | 4 | Equipping Obols |  | 1 | 1 / 0 |  |  |
| 5 | 50 | Equipping Obols | 4 | Equipping Obols |  | 1 | 1 / 0 |  |  |
| 6 | 56 | Equipping Obols | 1 | obol rules | obol rules | 5 | 5 / 0 |  |  |
| 7 | 60 | Equipping Obols | 4 | Equipping Obols |  | 1 | 1 / 0 |  |  |
| 8 | 66 | Equipping Obols | 4 | Equipping Obols |  | 1 | 1 / 0 |  |  |
| 9 | 72 | Equipping Obols | 4 | Equipping Obols |  | 1 | 1 / 0 |  |  |
| 10 | 78 | Equipping Obols | 4 | Equipping Obols |  | 1 | 1 / 0 |  |  |
| 11 | 84 | Equipping Obols | 4 | Equipping Obols |  | 1 | 1 / 0 |  |  |
| 12 | 96 | Obol Rerolling | 1 | obol rules | obol rules | 7 | 7 / 0 |  |  |
| 13 | 157 | Obol Combining | 1 | obol rules | obol rules | 4 | 4 / 0 |  |  |
| 14 | 172 | Obol Fragmenting | 1 | obol rules | obol rules | 5 | 5 / 0 |  |  |
| 15 | 248 | Boss & Unique Obols | 4 | Boss & Unique Obols |  | 0 | 0 / 0 |  |  |
| 16 | 272 | Hyper Obols | 4 | Hyper Obols |  | 0 | 0 / 0 |  |  |
| 17 | 298 | Obols by Shape | 3 | Obols by Shape | store: ExtraSourceData | 72 | 0 / Sources/datarow 72 |  |  |

### Upgrade Vault

33,976 bytes; last edited 2026-09-08 by DUmbardacil; linked from 12 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 |  | 4 | colour legend |  | 3 | 3 / 0 |  |  |
| 1 | 13 | Upgrade Vault Bonuses | 1 | Upgrade Vault Bonuses | `UpgradeVaultRepo` | 90 | 90 / 0 | 90 | 0 |
| 2 | 379 | Increasing Bonus | 1 | bonus by level | the game's formula (a derived table) | 8 | 8 / 0 |  |  |

### Alchemy/Vials

17,125 bytes; last edited 2025-12-02 by Ye Basteurd; linked from 115 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 11 | Vials | 3 | Vials | store: UsedinExtraData | 84 | 0 / Alchemy/vialsrow 84 |  |  |
| 1 | 101 | Vial Upgrades | 1 | vial level costs | vial levels | 13 | 13 / 0 |  |  |

### Dungeons

14,424 bytes; last edited 2025-03-10 by Ye Basteurd; linked from 104 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 20 | Party Chance Multiplier | 1 | party drop-rate multiplier | the game's formula (a derived table) | 10 | 10 / 0 |  |  |
| 1 | 68 | Traits | 1 | dungeon traits | `DungeonTraitRepo` | 28 | 28 / 0 | 9 | 19 |
| 2 | 147 | Passive Stats | 1 | dungeon passive stats | `DungeonPassiveRepo` | 8 | 8 / 0 |  |  |
| 3 | 171 | Keychains | 1 | Keychains | `KeychainBonusRepo` | 4 | 4 / 0 | 3 | 1 |
| 4 | 190 | Star Talents | 1 | dungeon shop | `FlurboShopRepo` | 5 | 5 / 0 | 1 | 4 |
| 5 | 205 | Pendants & Rings | 1 | dungeon shop | `FlurboShopRepo` | 10 | 10 / 0 | 9 | 1 |
| 6 | 229 | Pendants & Rings | 1 | dungeon shop | `FlurboShopRepo` | 10 | 0 / Sources/datarow 10 | 9 | 1 |
| 7 | 240 | Non-Dungeon Stats | 1 | dungeon passive stats | `DungeonPassiveRepo` | 8 | 8 / 0 |  |  |
| 8 | 264 | Equipment Enhancers | 1 | equipment enhancers | `DungeonEnhancementRepo` | 14 | 14 / 0 | 10 | 6 |
| 9 | 303 | Icons | 4 | dungeon rank icons |  | 6 | 6 / 0 |  |  |

### The Caverns/Kaipu

18,203 bytes; last edited 2026-09-27 by BigCoight; linked from 7 articles; in W2's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 5 | Schematics | 1 | Schematics | `HoleBuildingRepo` | 94 | 94 / 0 | 94 | 0 |

### The Rift

19,739 bytes; last edited 2026-09-25 by Eleven; linked from 42 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 12 | Rift Challenges | 1 | rift challenges | `RiftMonsterRepo` | 66 | 66 / 0 | 57 | 0 |
| 1 | 174 | Rift Bonuses | 1 | rift bonuses | `RiftBonusRepo` | 12 | 12 / 0 | 12 | 0 |
| 2 | 199 | Rift Bonuses | 1 | sneak mastery | skill mastery bonuses (The Rift) | 8 | 8 / 0 |  |  |
| 3 | 227 | Skill Mastery | 1 | skill mastery bonuses | skill mastery bonuses (The Rift) | 8 | 8 / 0 |  |  |

### Tasks/Hyperion Nebula

8,983 bytes; last edited 2025-02-12 by Kiokurashi; linked from 7 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 12 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 1 | 24 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 2 | 36 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 3 | 48 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 4 | 60 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 | 1 | 9 |
| 5 | 72 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 | 1 | 9 |
| 6 | 84 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 7 | 96 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 | 1 | 9 |
| 8 | 108 |  | 1 | tasks | `TaskDescriptionRepo` | 2 | 0 / Tasks/row 2 | 2 | 0 |
| 9 | 112 |  | 1 | merit shop | `TaskShopDescRepo` | 7 | 0 / Meritshop/row 7 | 2 | 5 |

### Divinity

23,905 bytes; last edited 2026-09-26 by Acecow; linked from 42 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 20 | The Process | 4 | divine summoning images |  | 2 | 2 / 0 |  |  |
| 1 | 30 | Sacrifice Costs | 1 | sacrifice costs | the game's formula (a derived table) | 51 | 51 / 0 |  |  |
| 2 | 150 | Styles | 1 | Styles | `DivinityStyleRepo` | 8 | 8 / 0 | 8 | 0 |
| 3 | 180 | The Divines | 1 | divines | `GodInfoRepo` | 11 | 1 / Divines/row 10 | 10 | 1 |
| 4 | 205 | The Divines | 1 | divines | `GodInfoRepo` | 1 | 0 / Sources/datarow 1 |  |  |
| 5 | 214 | Kattlekruk Bonus Bubble Info | 2 | Kattlekruk bubble sources |  | 10 | 10 / 0 |  |  |
| 6 | 239 | Divinity Bonuses | 4 | Divinity Bonuses |  | 0 | 0 / 0 |  |  |
| 7 | 242 | Skill Mastery | 1 | skill mastery bonuses | skill mastery bonuses (The Rift) | 7 | 7 / 0 |  |  |

### Tasks/Smolderin' Plateau

8,520 bytes; last edited 2025-02-12 by Kiokurashi; linked from 8 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 12 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 1 | 24 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 2 | 36 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 3 | 48 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 4 | 60 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 5 | 72 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 6 | 84 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 7 | 96 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 | 1 | 9 |
| 8 | 108 |  | 1 | tasks | `TaskDescriptionRepo` | 1 | 0 / Tasks/row 1 |  |  |
| 9 | 111 |  | 1 | merit shop | `TaskShopDescRepo` | 7 | 0 / Meritshop/row 7 | 11 | 1 |

### Colosseum/Whimsical

6,273 bytes; last edited 2025-08-28 by Drakedragon; linked from 7 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 |  | 4 | colosseum banner |  | 1 | 1 / 0 |  |  |
| 1 | 11 | Waves | 1 | colosseum waves | colosseum waves | 51 | 0 / Colosseumwave/row 50, Colosseumwave/row2 1 |  |  |
| 2 | 67 | Point Thresholds | 1 | point thresholds | `ColosseumRepo` | 8 | 8 / 0 |  |  |
| 3 | 88 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 9 | 0 / DropTable/coin 1, DropTable 8 |  |  |
| 4 | 103 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 9 | 0 / DropTable/coin 1, DropTable 7, DropTable/append 1 |  |  |
| 5 | 119 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 9 | 0 / DropTable/coin 1, DropTable 7, DropTable/append 1 |  |  |

### Quests/dialogue

51,760 bytes; last edited 2020-11-18 by imported>Bluejello; linked from 0 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 12 | Scripticus | 1 | quest dialogue | `QuestNameRepo` | 11 | 11 / 0 | 9 | 2 |
| 1 | 110 | Glumlee | 1 | quest dialogue | `QuestNameRepo` | 4 | 4 / 0 | 4 | 0 |
| 2 | 166 | Woodsman | 1 | quest dialogue | `QuestNameRepo` | 3 | 3 / 0 | 3 | 0 |
| 3 | 200 | Picnic Stowaway | 1 | quest dialogue | `QuestNameRepo` | 8 | 8 / 0 | 8 | 0 |
| 4 | 275 | Typhoon | 1 | quest dialogue | `QuestNameRepo` | 1 | 1 / 0 | 1 | 0 |
| 5 | 294 | Mr Pigibank | 1 | quest dialogue | `QuestNameRepo` | 1 | 1 / 0 | 2 | 0 |
| 6 | 329 | Town Marble | 1 | quest dialogue | `QuestNameRepo` | 1 | 1 / 0 | 1 | 0 |
| 7 | 347 | Hamish | 1 | quest dialogue | `QuestNameRepo` | 3 | 3 / 0 | 3 | 0 |
| 8 | 380 | Promotheus | 1 | quest dialogue | `QuestNameRepo` | 4 | 4 / 0 | 5 | 0 |
| 9 | 436 | Krunk | 1 | quest dialogue | `QuestNameRepo` | 4 | 4 / 0 | 3 | 1 |
| 10 | 474 | Mutton | 1 | quest dialogue | `QuestNameRepo` | 4 | 4 / 0 | 4 | 0 |
| 11 | 513 | Builder Bird | 1 | quest dialogue | `QuestNameRepo` | 1 | 1 / 0 | 1 | 0 |
| 12 | 528 | Stiltzcho | 1 | quest dialogue | `QuestNameRepo` | 3 | 3 / 0 | 3 | 0 |
| 13 | 575 | Funguy | 1 | quest dialogue | `QuestNameRepo` | 5 | 5 / 0 | 4 | 1 |
| 14 | 618 | Tiki Chief | 1 | quest dialogue | `QuestNameRepo` | 4 | 4 / 0 | 3 | 1 |
| 15 | 662 | Sprout | 1 | quest dialogue | `QuestNameRepo` | 2 | 2 / 0 | 2 | 0 |
| 16 | 678 | Dog Bone | 1 | quest dialogue | `QuestNameRepo` | 1 | 1 / 0 | 1 | 0 |
| 17 | 708 | Cowbo Jones | 1 | quest dialogue | `QuestNameRepo` | 9 | 9 / 0 | 8 | 1 |
| 18 | 782 | Obol Altar | 1 | quest dialogue | `QuestNameRepo` | 1 | 1 / 0 | 1 | 0 |
| 19 | 799 | Postboy Pablob | 1 | quest dialogue | `QuestNameRepo` | 1 | 1 / 0 | 1 | 0 |
| 20 | 826 | Speccius | 1 | quest dialogue | `QuestNameRepo` | 2 | 2 / 0 | 2 | 0 |
| 21 | 854 | Bandit Bob | 1 | quest dialogue | `QuestNameRepo` | 2 | 2 / 0 | 2 | 1 |
| 22 | 894 | Goldric | 1 | quest dialogue | `QuestNameRepo` | 1 | 1 / 0 | 1 | 0 |
| 23 | 906 | Whattso | 1 | quest dialogue | `QuestNameRepo` | 2 | 2 / 0 | 2 | 0 |
| 24 | 925 | TP Pete | 1 | quest dialogue | `QuestNameRepo` | 4 | 4 / 0 | 2 | 2 |
| 25 | 962 | Fishpaste97 | 1 | quest dialogue | `QuestNameRepo` | 1 | 1 / 0 | 1 | 0 |
| 26 | 982 | Scubidew | 1 | quest dialogue | `QuestNameRepo` | 3 | 3 / 0 | 1 | 2 |

### Research

23,410 bytes; last edited 2026-09-18 by Pijng; linked from 30 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 17 | Observations | 1 | Observations | `ResearchGridBonusRepo` | 3 | 3 / 0 | 2 | 1 |
| 1 | 31 | List of Observations | 1 | List of Observations | `OccurrenceRepo` | 43 | 43 / 0 | 43 | 0 |
| 2 | 126 | The Grid | 1 | The Grid | `ResearchGridBonusRepo` | 9 | 9 / 0 | 8 | 1 |
| 3 | 232 | Posty Notes | 1 | posty notes | posty notes | 14 | 14 / 0 |  |  |
| 4 | 268 | Shapes | 1 | research shapes | research shapes | 10 | 10 / 0 |  |  |
| 5 | 294 | Skill Mastery | 1 | skill mastery bonuses | skill mastery bonuses (The Rift) | 7 | 7 / 0 |  |  |

### Tasks/Spirited Valley

8,352 bytes; last edited 2025-05-31 by Yairzzz; linked from 5 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 11 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 1 | 23 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 2 | 35 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 3 | 47 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 4 | 59 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 5 | 71 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 6 | 83 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 7 | 95 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 | 1 | 9 |
| 8 | 107 |  | 1 | merit shop | `TaskShopDescRepo` | 6 | 0 / Meritshop/row 6 | 9 | 2 |

### Smithing

15,057 bytes; last edited 2026-07-28 by Acecow; linked from 514 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 17 | Crafting | 4 | navigation |  | 7 | 7 / 0 |  |  |
| 1 | 51 | Crafting | 4 | navigation |  | 0 | 0 / 0 |  |  |
| 2 | 80 | Anvil Production | 3 | Anvil Production |  | 1 | 1 / 0 |  |  |
| 3 | 91 | Anvil Production | 3 | Anvil Production | store: ExtraSourceData | 11 | 0 / Sources/datarow 11 |  |  |
| 4 | 116 | Anvil Points | 1 | anvil points | anvil points | 26 | 26 / 0 |  |  |
| 5 | 173 | Anvil Points | 1 | anvil points | anvil points | 26 | 0 / Usedin/datarow 26 |  |  |
| 6 | 202 | The Forge | 3 | The Forge | store: UsedinExtraData | 10 | 0 / Usedin/datarow 10 |  |  |
| 7 | 213 | Smithing Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |
| 8 | 217 | Skill Mastery | 1 | skill mastery bonuses | skill mastery bonuses (The Rift) | 7 | 7 / 0 |  |  |
| 9 | 236 | Skill Mastery | 4 | navigation |  | 1 | 1 / 0 |  |  |

### Worship

15,442 bytes; last edited 2026-09-22 by Swix; linked from 62 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 26 | Totems | 1 | worship totems | `WorshipRepo` | 8 | 0 / Shrine/row 8 |  |  |
| 1 | 36 | Totems | 3 | Totems | store: ExtraSourceData | 8 | 0 / Sources/datarow 8 |  |  |
| 2 | 48 | Towers | 1 | Towers | `BuildingRepo` | 9 | 0 / Tower/row 9 | 9 | 0 |
| 3 | 65 | Enemy Rank | 1 | worship enemies | worship enemy traits | 17 | 17 / 0 |  |  |
| 4 | 105 | Enemy Size | 1 | worship enemies | worship enemy traits | 4 | 4 / 0 |  |  |
| 5 | 133 | Enemy Color | 1 | worship enemies | worship enemy traits | 6 | 6 / 0 |  |  |
| 6 | 157 | Class Usefulness | 2 | class advice |  | 3 | 3 / 0 |  |  |
| 7 | 192 | Prayers | 1 | Prayers | `PrayerRepo` | 19 | 19 / 0 | 19 | 0 |
| 8 | 239 | Worship Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |
| 9 | 243 | Skill Mastery | 1 | skill mastery bonuses | skill mastery bonuses (The Rift) | 7 | 7 / 0 |  |  |

### Gem Shop/Limited Specials

20,340 bytes; last edited 2026-09-24 by Eleven; linked from 1 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 5 | September 18, 2026 &ndash; Current | 2 | limited specials by date |  | 8 | 8 / 0 |  |  |
| 1 | 28 | August 25, 2026 &ndash; September 18, 2026 | 2 | limited specials by date |  | 7 | 7 / 0 |  |  |
| 2 | 49 | June 21, 2026 &ndash; August 25, 2026 | 2 | limited specials by date |  | 7 | 7 / 0 |  |  |
| 3 | 70 | June 15, 2026 &ndash; June 21, 2026 | 2 | limited specials by date |  | 8 | 8 / 0 |  |  |
| 4 | 93 | April 24, 2026 &ndash; June 15, 2026 | 2 | limited specials by date |  | 4 | 4 / 0 |  |  |
| 5 | 108 | March 29, 2026 &ndash; April 24, 2026 | 2 | limited specials by date |  | 6 | 6 / 0 |  |  |
| 6 | 127 | March 17, 2026 &ndash; March 29, 2026 | 2 | limited specials by date |  | 4 | 4 / 0 |  |  |
| 7 | 142 | February 26, 2026 &ndash; March 17, 2026 | 2 | limited specials by date |  | 8 | 8 / 0 |  |  |
| 8 | 165 | February 20, 2026 &ndash; February 26, 2026 | 2 | limited specials by date |  | 8 | 8 / 0 |  |  |
| 9 | 188 | November 29, 2025 &ndash; February 20, 2026 | 2 | limited specials by date |  | 8 | 8 / 0 |  |  |
| 10 | 211 | November 23, 2025 &ndash; November 29, 2025 | 2 | limited specials by date |  | 8 | 8 / 0 |  |  |
| 11 | 234 | November 6, 2025 &ndash; November 23, 2025 | 2 | limited specials by date |  | 5 | 5 / 0 |  |  |

### Guilds

9,645 bytes; last edited 2025-04-08 by Kiokurashi; linked from 9 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 10 | Guild Bonuses | 3 | Guild Bonuses | store: ExtraSourceData | 19 | 0 / Guildbonuses/row 18, Sources/datarow 1 |  |  |
| 1 | 33 | Daily Guild Tasks | 1 | Daily Guild Tasks | `GuildTaskRepo` | 13 | 0 / Guildtasks/row 13 | 13 | 0 |
| 2 | 50 | Weekly Guild Tasks | 1 | Weekly Guild Tasks | `GuildTaskRepo` | 7 | 0 / Guildtasks/row 7 | 7 | 0 |
| 3 | 62 | Guild Giftboxes | 1 | guild giftboxes | guild giftboxes | 20 | 20 / 0 |  |  |
| 4 | 104 | Guild Giftboxes | 1 | guild giftboxes | guild giftboxes | 18 | 0 / Sources/datarow 18 |  |  |

### Killroy's Slaughterhouse

17,460 bytes; last edited 2026-08-26 by M8theone; linked from 32 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 13 |  | 3 |  | store: ExtraSourceData | 5 | 0 / Sources/datarow 5 |  |  |
| 1 | 22 | Skull Shop | 1 | skull shop | `SkullShopRepo` | 4 | 4 / 0 | 18 | 0 |
| 2 | 58 | Room Upgrades | 1 | room upgrades | Killroy room upgrades | 6 | 6 / 0 |  |  |
| 3 | 94 | Killroy Prime | 1 | Killroy Prime | the game's formula (a derived table) | 51 | 51 / 0 |  |  |
| 4 | 203 | Killroy Prime | 1 | Killroy Prime | the game's formula (a derived table) | 11 | 0 / Sources/datarow 11 |  |  |

### Drop Rate

14,046 bytes; last edited 2026-09-27 by BigCoight; linked from 3 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 38 | Alchemy | 2 | drop-rate sources from every system |  | 2 | 2 / 0 |  |  |
| 1 | 46 | Cards | 3 | Cards |  | 1 | 1 / 0 |  |  |
| 2 | 58 | Cards | 2 | drop-rate sources from every system |  | 2 | 0 / Cardset 2 |  |  |
| 3 | 63 | Obols | 2 | drop-rate sources from every system |  | 0 | 0 / 0 |  |  |
| 4 | 76 | Obols | 2 | drop-rate sources from every system |  | 0 | 0 / 0 |  |  |
| 5 | 89 | Obols | 2 | drop-rate sources from every system |  | 0 | 0 / 0 |  |  |
| 6 | 102 | Obols | 2 | drop-rate sources from every system |  | 3 | 3 / 0 |  |  |
| 7 | 112 | Talents | 2 | drop-rate sources from every system |  | 8 | 8 / 0 |  |  |
| 8 | 136 | Trophies | 3 | Trophies |  | 1 | 1 / 0 |  |  |
| 9 | 150 | Laboratory | 2 | drop-rate sources from every system |  | 6 | 6 / 0 |  |  |
| 10 | 166 | Equipment | 2 | drop-rate sources from every system |  | 25 | 25 / 0 |  |  |
| 11 | 231 | Misc | 2 | drop-rate sources from every system |  | 28 | 28 / 0 |  |  |

### Laboratory

21,160 bytes; last edited 2026-03-23 by Acecow; linked from 91 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 27 | Nodes | 1 | Nodes | `LabBonusRepo` | 19 | 19 / 0 | 18 | 1 |
| 1 | 71 | Jewels | 1 | Jewels | `JewelRepo` | 26 | 5 / LabTableRow 21 | 24 | 0 |
| 2 | 113 | Nanochips | 1 | Nanochips | `ChipRepo` | 22 | 0 / LabTableRow 22 | 22 | 0 |
| 3 | 145 | Lab Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |
| 4 | 149 | Skill Mastery | 1 | skill mastery bonuses | skill mastery bonuses (The Rift) | 7 | 7 / 0 |  |  |

### Weekly Battles

10,669 bytes; last edited 2026-04-10 by Hanakocz; linked from 16 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 58 | Weekly Bosses | 1 | weekly bosses | `WeeklyBossRepo` | 1 | 1 / 0 |  |  |
| 1 | 64 | Tasks | 1 | weekly tasks | `WeeklyTaskRepo` | 25 | 25 / 0 | 25 | 0 |
| 2 | 124 | Actions | 1 | weekly actions | `WeeklyActionRepo` | 9 | 9 / 0 | 11 | 0 |
| 3 | 147 | Actions | 1 | weekly actions | `WeeklyActionRepo` | 8 | 8 / 0 | 9 | 0 |
| 4 | 168 | Actions | 1 | weekly actions | `WeeklyActionRepo` | 5 | 5 / 0 | 5 | 0 |
| 5 | 187 | Shop Rewards | 1 | weekly shop | `WeeklyShopRepo` | 13 | 0 / UI/row 13 | 12 | 1 |
| 6 | 202 | Shop Rewards | 1 | weekly shop | `WeeklyShopRepo` | 9 | 9 / 0 | 9 | 0 |
| 7 | 226 | Shop Rewards | 1 | weekly shop | `WeeklyShopRepo` | 4 | 0 / Sources/datarow 4 | 4 | 0 |

### Dungeons/Crypt of Snakenhotep

13,312 bytes; last edited 2025-02-24 by Matheod; linked from 22 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 19 | Set 1 Rooms | 1 | dungeon rooms | dungeon rooms | 22 | 22 / 0 |  |  |
| 1 | 69 | Set 2 Rooms | 1 | dungeon rooms | dungeon rooms | 10 | 10 / 0 |  |  |
| 2 | 95 | Set 3 Rooms | 1 | dungeon rooms | dungeon rooms | 8 | 8 / 0 |  |  |
| 3 | 119 | Enemies | 1 | dungeon enemies | `DungeonEnemyRepo` | 15 | 0 / DungeonEnemy 15 | 6 | 9 |
| 4 | 138 | Bosses | 1 | dungeon enemies | `DungeonEnemyRepo` | 3 | 0 / DungeonEnemy 3 |  |  |
| 5 | 145 | Bosses | 1 | boss dialogue | boss dialogue | 9 | 9 / 0 |  |  |
| 6 | 172 | Dungeon NPC | 3 | Dungeon NPC | store: ExtraSourceData | 6 | 0 / Sources/datarow 6 |  |  |

### Events/Spring Splendor

7,894 bytes; last edited 2025-02-12 by Kiokurashi; linked from 18 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 10 |  | 1 | event data | events (W3) | 34 | 34 / 0 |  |  |
| 1 | 82 |  | 3 |  | store: ExtraSourceData | 35 | 0 / Sources/datarow 35 |  |  |

### Massive Troll

7,216 bytes; last edited 2025-11-23 by Eleven; linked from 55 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 35 | Tactics | 1 | boss dialogue | boss dialogue | 10 | 10 / 0 |  |  |
| 1 | 58 | Tactics | 1 | boss dialogue | boss dialogue | 11 | 11 / 0 |  |  |
| 2 | 84 | Tactics | 1 | boss dialogue | boss dialogue | 9 | 9 / 0 |  |  |
| 3 | 105 | Tactics | 1 | boss dialogue | boss dialogue | 3 | 3 / 0 |  |  |
| 4 | 114 | Tactics | 1 | boss dialogue | boss dialogue | 2 | 2 / 0 |  |  |
| 5 | 121 | Tactics | 1 | boss dialogue | boss dialogue | 4 | 4 / 0 |  |  |
| 6 | 138 | Drops | 3 | Drops | store: NormalDropTables | 8 | 1 / DropTable/coin 1, DropTable/card 1, DropTable 2, DropTable/append 3 |  |  |
| 7 | 149 | Drops | 3 | Drops | store: NormalDropTables | 8 | 1 / DropTable/coin 1, DropTable/card 1, DropTable 2, DropTable/append 3 |  |  |
| 8 | 160 | Drops | 3 | Drops | store: ExtraSourceData, NormalDropTables | 10 | 0 / DropTable/coin 1, DropTable/card 1, DropTable 4, DropTable/append 3, Sources/datarow 1 |  |  |

### Colosseum/Molten

4,886 bytes; last edited 2025-11-26 by Eleven; linked from 7 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 |  | 4 | colosseum banner |  | 1 | 1 / 0 |  |  |
| 1 | 11 | Waves | 1 | colosseum waves | colosseum waves | 26 | 0 / Colosseumwave/row 25, Colosseumwave/row2 1 |  |  |
| 2 | 42 | Point Thresholds | 1 | point thresholds | `ColosseumRepo` | 8 | 8 / 0 |  |  |
| 3 | 63 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 9 | 0 / DropTable/coin 1, DropTable 7, DropTable/append 1 |  |  |
| 4 | 78 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 10 | 0 / DropTable/coin 1, DropTable 8, DropTable/append 1 |  |  |
| 5 | 95 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 9 | 0 / DropTable/coin 1, DropTable 7, DropTable/append 1 |  |  |

### Mr Minehead's Depth Charge

9,959 bytes; last edited 2026-09-02 by M8theone; linked from 3 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 9 | Opponents & Bonuses | 1 | Minehead opponents | Minehead opponents | 32 | 0 / Minehead/row 32 |  |  |
| 1 | 48 | Upgrades | 1 | Upgrades | `MineheadUpgradeRepo` | 30 | 30 / 0 | 30 | 0 |

### The Caverns/Sentinel Passages

11,872 bytes; last edited 2026-09-27 by BigCoight; linked from 1 articles; in W2's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 14 | Sentinel Passages | 1 | Sentinel Passages | `FountainUpgradeRepo` | 20 | 20 / 0 | 20 | 0 |
| 1 | 58 | Sentinel Passages | 1 | Sentinel Passages | `FountainUpgradeRepo` | 20 | 20 / 0 | 20 | 0 |
| 2 | 102 | Sentinel Passages | 1 | Sentinel Passages | `FountainUpgradeRepo` | 20 | 20 / 0 | 20 | 0 |

### Trapping

12,133 bytes; last edited 2026-09-13 by BigCoight; linked from 77 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 55 | Pen Pals Minigame | 1 | pen pals minigame | minigames | 9 | 9 / 0 |  |  |
| 1 | 93 | Critters | 3 | Critters | store: ExtraSourceData | 11 | 0 / Critters/row 11 |  |  |
| 2 | 112 | Trap Box Efficiency | 1 | trap boxes | `TrapBoxRepo` | 32 | 0 / Traps/row 32 | 7 | 25 |
| 3 | 149 | Trapping Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |
| 4 | 153 | Skill Mastery | 1 | skill mastery bonuses | skill mastery bonuses (The Rift) | 7 | 7 / 0 |  |  |

### Tasks/Shimmerfin Deep

5,753 bytes; last edited 2026-09-07 by Eleven; linked from 2 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 11 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 1 | 23 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 2 | 35 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 3 | 47 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 4 | 59 |  | 1 | tasks | `TaskDescriptionRepo` | 1 | 0 / Tasks/row 1 |  |  |
| 5 | 62 |  | 1 | tasks | `TaskDescriptionRepo` | 1 | 0 / Tasks/row 1 |  |  |
| 6 | 65 |  | 1 | tasks | `TaskDescriptionRepo` | 1 | 0 / Tasks/row 1 |  |  |
| 7 | 68 |  | 1 | tasks | `TaskDescriptionRepo` | 10 | 0 / Tasks/row 10 |  |  |
| 8 | 80 |  | 1 | merit shop | `TaskShopDescRepo` | 6 | 0 / Meritshop/row 6 | 10 | 1 |

### Colosseum/Sandstone

4,775 bytes; last edited 2025-08-28 by Drakedragon; linked from 10 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 |  | 4 | colosseum banner |  | 1 | 1 / 0 |  |  |
| 1 | 11 | Waves | 1 | colosseum waves | colosseum waves | 16 | 0 / Colosseumwave/row 16 |  |  |
| 2 | 32 | Point Thresholds | 1 | point thresholds | `ColosseumRepo` | 8 | 8 / 0 |  |  |
| 3 | 53 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 10 | 0 / DropTable/coin 1, DropTable 9 |  |  |
| 4 | 69 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 12 | 0 / DropTable/coin 1, DropTable 11 |  |  |
| 5 | 88 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 9 | 0 / DropTable/coin 1, DropTable 8 |  |  |

### Events/Falloween

6,480 bytes; last edited 2025-02-12 by Kiokurashi; linked from 31 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 11 |  | 1 | event data | events (W3) | 27 | 27 / 0 |  |  |
| 1 | 78 |  | 3 |  | store: ExtraSourceData | 28 | 0 / Sources/datarow 28 |  |  |

### Bubba the Chonky Seal's Arctic Market of Meats

7,108 bytes; last edited 2025-12-03 by Ye Basteurd; linked from 1 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 9 | Upgrades | 1 | Upgrades | `BubbaUpgradeRepo` | 28 | 28 / 0 | 28 | 0 |
| 1 | 70 | Gifts | 1 | Bubba gifts | Bubba gifts | 6 | 6 / 0 |  |  |
| 2 | 88 | Bonuses from Bubba | 1 | Bubba bonuses | Bubba bonuses | 7 | 7 / 0 |  |  |
| 3 | 109 | Megaflesh | 1 | megaflesh | `BubbaUpgradeRepo` | 12 | 12 / 0 |  |  |

### Colosseum/Dewdrop

4,649 bytes; last edited 2025-08-28 by Drakedragon; linked from 9 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 |  | 4 | colosseum banner |  | 1 | 1 / 0 |  |  |
| 1 | 10 | Waves | 1 | colosseum waves | colosseum waves | 16 | 0 / Colosseumwave/row 16 |  |  |
| 2 | 31 | Point Thresholds | 1 | point thresholds | `ColosseumRepo` | 8 | 8 / 0 |  |  |
| 3 | 52 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 8 | 0 / DropTable/coin 1, DropTable 7 |  |  |
| 4 | 66 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 11 | 0 / DropTable/coin 1, DropTable 10 |  |  |
| 5 | 83 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 10 | 0 / DropTable/coin 1, DropTable 9 |  |  |

### Coins

9,003 bytes; last edited 2026-03-24 by Acecow; linked from 153 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 54 | Money Bonuses | 2 | money bonuses from every system |  | 43 | 43 / 0 |  |  |
| 1 | 147 | Money Bonuses | 1 | drop-rate multiplier | the game's formula (a derived table) | 9 | 9 / 0 |  |  |

### Colosseum/Chillsnap

4,786 bytes; last edited 2025-08-28 by Drakedragon; linked from 12 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 |  | 4 | colosseum banner |  | 1 | 1 / 0 |  |  |
| 1 | 12 | Waves | 1 | colosseum waves | colosseum waves | 16 | 0 / Colosseumwave/row 16 |  |  |
| 2 | 33 | Point Thresholds | 1 | point thresholds | `ColosseumRepo` | 8 | 8 / 0 |  |  |
| 3 | 54 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 10 | 0 / DropTable/coin 1, DropTable 9 |  |  |
| 4 | 70 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 9 | 0 / DropTable/coin 1, DropTable 8 |  |  |
| 5 | 86 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 9 | 0 / DropTable/coin 1, DropTable 8 |  |  |

### Death Bringer

10,234 bytes; last edited 2026-09-27 by BigCoight; linked from 141 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 38 | The Grimoire | 1 | The Grimoire | `GrimoireUpgradeRepo` | 52 | 52 / 0 | 52 | 0 |

### Colosseum/Astro

4,409 bytes; last edited 2025-08-28 by Drakedragon; linked from 9 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 |  | 4 | colosseum banner |  | 1 | 1 / 0 |  |  |
| 1 | 11 | Waves | 1 | colosseum waves | colosseum waves | 16 | 0 / Colosseumwave/row 16 |  |  |
| 2 | 32 | Point Thresholds | 1 | point thresholds | `ColosseumRepo` | 8 | 8 / 0 |  |  |
| 3 | 53 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 9 | 0 / DropTable/coin 1, DropTable 8 |  |  |
| 4 | 68 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 10 | 0 / DropTable/coin 1, DropTable 9 |  |  |
| 5 | 85 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 7 | 0 / DropTable/coin 1, DropTable 6 |  |  |

### Events/Easter

5,644 bytes; last edited 2025-02-12 by Kiokurashi; linked from 17 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 17 |  | 1 | event data | events (W3) | 12 | 12 / 0 |  |  |
| 1 | 46 |  | 1 | event data | events (W3) | 6 | 6 / 0 |  |  |
| 2 | 61 |  | 4 |  |  | 2 | 2 / 0 |  |  |
| 3 | 73 |  | 1 | event data | events (W3) | 1 | 1 / 0 |  |  |
| 4 | 95 |  | 1 | event data | events (W3) | 11 | 11 / 0 |  |  |
| 5 | 120 |  | 1 | event data | events (W3) | 5 | 5 / 0 |  |  |
| 6 | 138 |  | 4 |  |  | 2 | 2 / 0 |  |  |
| 7 | 144 |  | 3 |  | store: ExtraSourceData | 13 | 0 / Sources/datarow 13 |  |  |

### Kattlekruk

4,540 bytes; last edited 2025-06-08 by SplatPixel9; linked from 44 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 38 | Drops | 3 | Drops | store: NormalDropTables | 10 | 1 / DropTable/coin 1, DropTable 4, DropTable/card 1, DropTable/append 3 |  |  |
| 1 | 51 | Drops | 3 | Drops | store: NormalDropTables | 11 | 1 / DropTable/coin 1, DropTable 5, DropTable/card 1, DropTable/append 3 |  |  |
| 2 | 65 | Drops | 3 | Drops | store: ExtraSourceData, NormalDropTables | 11 | 0 / DropTable/coin 1, DropTable 7, DropTable/card 1, DropTable/append 1, Sources/datarow 1 |  |  |
| 3 | 78 | Drops | 1 | NPC dialogue | `NpcRepo` | 16 | 0 / Dialogue/row 16 |  |  |

### Random Events

5,360 bytes; last edited 2026-03-22 by Hanakocz; linked from 49 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 12 | Possible Events | 1 | random events | random events | 5 | 5 / 0 |  |  |
| 1 | 38 | Additional Rewards | 1 | random events | random events | 13 | 13 / 0 |  |  |
| 2 | 74 | Additional Rewards | 3 | Additional Rewards | store: ExtraSourceData | 28 | 0 / Sources/datarow 28 |  |  |

### Events/Shop

8,448 bytes; last edited 2026-08-19 by Dancy29; linked from 6 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 3 |  | 1 | event data | events (W3) | 45 | 45 / 0 |  |  |

### Coral Reef

5,340 bytes; last edited 2026-09-25 by Eleven; linked from 13 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 6 | Fish | 1 | reef fish | coral reef fish | 4 | 4 / 0 |  |  |
| 1 | 20 | Corals | 1 | corals | `CoralReefUpgradeRepo` | 4 | 4 / 0 | 4 | 0 |
| 2 | 28 | Corals | 1 | reef level unlocks | coral reef levels | 12 | 12 / 0 |  |  |
| 3 | 60 | Corals | 1 | reef level unlocks | coral reef levels | 10 | 10 / 0 |  |  |
| 4 | 91 | Bonuses | 2 | coral bonuses from every system |  | 14 | 14 / 0 |  |  |

### Island Expeditions

8,793 bytes; last edited 2026-04-28 by Eleven; linked from 43 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 7 |  | 1 | island expeditions | island expeditions | 6 | 6 / 0 |  |  |
| 1 | 47 | Islands Unlock Cost Based On How Many Islands Been | 1 | island expeditions | island expeditions | 6 | 6 / 0 |  |  |
| 2 | 64 | Possible Shimmer Island Challenges | 1 | island expeditions | island expeditions | 22 | 22 / 0 |  |  |
| 3 | 117 |  | 1 | island expeditions | island expeditions | 10 | 0 / Sources/datarow 10 |  |  |

### Giant Monsters

5,612 bytes; last edited 2026-09-27 by BigCoight; linked from 12 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 19 |  | 2 | giant-monster modifiers from every system |  | 1 | 1 / 0 |  |  |
| 1 | 33 | Giant Spawn Chances | 1 | giant spawn chances | the game's formula (a derived table) | 16 | 16 / 0 |  |  |
| 2 | 71 | Giant Spawn Chances | 1 | giant spawn chances | the game's formula (a derived table) | 15 | 15 / 0 |  |  |
| 3 | 109 | Giant Monster Modifiers | 2 | giant-monster modifiers from every system |  | 3 | 3 / 0 |  |  |
| 4 | 134 | Giant Monster Quests | 2 | giant-monster modifiers from every system |  | 8 | 0 / Sources/datarow 8 |  |  |

### Gold Pocketwatch/Applications

5,003 bytes; last edited 2026-03-30 by Acecow; linked from 0 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 2 |  | 2 | what the pocketwatch resets |  | 41 | 41 / 0 |  |  |

### Legend Talents

6,897 bytes; last edited 2026-09-27 by BigCoight; linked from 13 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 | Legend Talents | 1 | Legend Talents | `LegendTalentRepo` | 40 | 40 / 0 | 40 | 0 |

### Poppy the Kangaroo Mouse's Fish Pond

5,440 bytes; last edited 2025-02-12 by Kiokurashi; linked from 8 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 13 | Upgrades | 1 | Upgrades | `PoppyUpgradeRepo` | 12 | 12 / 0 | 12 | 0 |
| 1 | 42 | Tar Fish Upgrades | 1 | Tar Fish Upgrades | `PoppyUpgradeRepo` | 8 | 8 / 0 | 8 | 0 |
| 2 | 64 | Bonuses from Poppy | 1 | Poppy bonuses | Poppy bonuses | 7 | 7 / 0 |  |  |
| 3 | 85 | Megafish | 1 | megafish | megafish | 12 | 12 / 0 |  |  |

### The Tome

7,430 bytes; last edited 2026-09-04 by BigCoight; linked from 10 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 11 | Tome Bonuses | 1 | tome bonuses | tome bonuses | 23 | 23 / 0 |  |  |
| 1 | 165 | Current Leaderboard % Thresholds | 2 | leaderboard thresholds by date |  | 14 | 14 / 0 |  |  |

### Emperor

3,059 bytes; last edited 2026-01-26 by Acecow; linked from 44 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 29 | Drops | 1 | boss dialogue | boss dialogue | 10 | 0 / DropTable/coin 1, DropTable 5, DropTable/card 1, DropTable/append 3 |  |  |
| 1 | 42 | Drops | 1 | boss dialogue | boss dialogue | 5 | 5 / 0 |  |  |
| 2 | 55 | Drops | 1 | boss dialogue | boss dialogue | 2 | 2 / 0 |  |  |
| 3 | 62 | Drops | 1 | boss dialogue | boss dialogue | 19 | 19 / 0 |  |  |

### Fishing

10,389 bytes; last edited 2025-11-29 by Eleven; linked from 93 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 35 | Efficiency | 1 | fish | `FishPoolRepo` | 13 | 13 / 0 |  |  |
| 1 | 68 | Drops | 3 | Drops | store: NormalDropTables | 14 | 0 / DropTable/card 13, Skillingbonus 1 |  |  |
| 2 | 86 | Drops | 3 | Drops |  | 1 | 1 / 0 |  |  |
| 3 | 101 | Drops | 3 | Drops |  | 1 | 1 / 0 |  |  |
| 4 | 134 | Drops | 1 | skill mastery bonuses | skill mastery bonuses (The Rift) | 7 | 7 / 0 |  |  |

### Alchemy/High-IQ Cauldron

9,510 bytes; last edited 2025-12-27 by Rpgmakeracevx; linked from 34 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 3 |  | 4 | cost calculator |  | 9 | 9 / 0 |  |  |
| 1 | 37 | Bubble Calcs | 1 | Bubble Calcs | `BubbleRepo` | 35 | 0 / Bubble 35 | 33 | 2 |

### Alchemy/Kazam Cauldron

10,087 bytes; last edited 2026-03-31 by Acecow; linked from 50 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 3 |  | 4 | cost calculator |  | 8 | 8 / 0 |  |  |
| 1 | 34 | Bubble Calcs | 1 | Bubble Calcs | `BubbleRepo` | 35 | 0 / Bubble 35 | 33 | 2 |

### Alchemy/Power Cauldron

9,671 bytes; last edited 2025-12-27 by Rpgmakeracevx; linked from 34 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 3 |  | 4 | cost calculator |  | 9 | 9 / 0 |  |  |
| 1 | 37 | Bubble Calcs | 1 | Bubble Calcs | `BubbleRepo` | 35 | 0 / Bubble 35 | 33 | 2 |

### Alchemy/Quicc Cauldron

9,645 bytes; last edited 2025-12-27 by Rpgmakeracevx; linked from 39 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 3 |  | 4 | cost calculator |  | 9 | 9 / 0 |  |  |
| 1 | 37 | Bubble Calcs | 1 | Bubble Calcs | `BubbleRepo` | 35 | 0 / Bubble 35 | 33 | 2 |

### Bonus Ballot

4,699 bytes; last edited 2026-03-24 by Acecow; linked from 15 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 15 | Bonuses | 1 | ballot bonuses | ballot bonuses | 34 | 34 / 0 |  |  |

### Dungeons/Glacial Basement

5,037 bytes; last edited 2023-02-27 by Wekhter; linked from 10 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 15 | Jobs | 1 | dungeon jobs | dungeon jobs | 18 | 18 / 0 |  |  |
| 1 | 55 | Jobs | 1 | dungeon jobs | dungeon jobs | 6 | 6 / 0 |  |  |
| 2 | 73 | Enemies | 1 | dungeon enemies | `DungeonEnemyRepo` | 6 | 0 / DungeonEnemy 6 | 2 | 4 |
| 3 | 82 | Bosses | 1 | dungeon enemies | `DungeonEnemyRepo` | 3 | 0 / DungeonEnemy 3 |  |  |

### Dungeons/Grandfrog's Gazebo

6,244 bytes; last edited 2025-02-12 by Kiokurashi; linked from 19 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 17 | Summoning Info | 1 | gazebo summoning | dungeon summoning | 8 | 8 / 0 |  |  |
| 1 | 38 | Summoning Info | 1 | gazebo summoning | dungeon summoning | 4 | 4 / 0 |  |  |
| 2 | 64 | Summoning Info | 1 | gazebo summoning | dungeon summoning | 5 | 5 / 0 |  |  |
| 3 | 81 | Enemies | 1 | dungeon enemies | `DungeonEnemyRepo` | 8 | 0 / DungeonEnemy 8 | 5 | 3 |
| 4 | 93 | Bosses | 1 | dungeon enemies | `DungeonEnemyRepo` | 4 | 0 / DungeonEnemy 4 |  |  |
| 5 | 99 | Bosses | 1 | boss dialogue | boss dialogue | 4 | 4 / 0 |  |  |

### Choppin

4,661 bytes; last edited 2026-09-27 by BigCoight; linked from 146 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 20 | Trees | 1 | trees | skilling resource nodes | 6 | 6 / 0 |  |  |
| 1 | 35 | Trees | 1 | trees | skilling resource nodes | 17 | 0 / Skilling/row 17 |  |  |
| 2 | 56 | Tools | 3 | Tools |  | 1 | 1 / 0 |  |  |
| 3 | 70 | Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |
| 4 | 92 | Skill Mastery | 1 | skill mastery bonuses | skill mastery bonuses (The Rift) | 7 | 7 / 0 |  |  |

### Events/Goldrush

4,317 bytes; last edited 2026-03-29 by Crimsonfox; linked from 1 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 15 | Pots o' Gold Prizes | 1 | event data | events (W3) | 7 | 7 / 0 |  |  |
| 1 | 34 |  | 1 | event data | events (W3) | 14 | 14 / 0 |  |  |
| 2 | 70 | Dig Locations | 2 | dig locations by date |  | 11 | 11 / 0 |  |  |

### Keychains

1,607 bytes; last edited 2026-09-13 by BigCoight; linked from 50 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 3 | Base Keychain Stats | 1 | keychains | `KeychainBonusRepo` | 3 | 3 / 0 |  |  |
| 1 | 18 | Misc 2 Rolling | 1 | keychains | `KeychainBonusRepo` | 10 | 10 / 0 |  |  |
| 2 | 45 | Misc 2 Rolling | 1 | keychains | `KeychainBonusRepo` | 9 | 9 / 0 |  |  |
| 3 | 70 | Misc 2 Rolling | 1 | keychains | `KeychainBonusRepo` | 10 | 10 / 0 |  |  |

### Classes

27,336 bytes; last edited 2026-09-03 by Eleven; linked from 29 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 11 | Family Bonuses | 1 | family bonuses | family bonuses | 21 | 21 / 0 |  |  |
| 1 | 65 | Beginner | 4 | class descriptions laid out by stage |  | 1 | 1 / 0 |  |  |
| 2 | 82 | Warrior | 4 | class descriptions laid out by stage |  | 1 | 1 / 0 |  |  |
| 3 | 97 | Warrior > Barbarian family tree | 4 | class descriptions laid out by stage |  | 3 | 3 / 0 |  |  |
| 4 | 125 | Warrior > Squire Family tree | 4 | class descriptions laid out by stage |  | 3 | 3 / 0 |  |  |
| 5 | 153 | Archer | 4 | class descriptions laid out by stage |  | 6 | 6 / 0 |  |  |
| 6 | 205 | Mage | 4 | class descriptions laid out by stage |  | 6 | 6 / 0 |  |  |
| 7 | 259 | Secret Class | 4 | class descriptions laid out by stage |  | 3 | 3 / 0 |  |  |
| 8 | 301 | Class Paths | 1 | class paths | `GameClassRepo` | 7 | 7 / 0 | 1 | 6 |
| 9 | 329 | Datamined Classes (Spoilers!) | 1 | class paths | `GameClassRepo` | 1 | 1 / 0 |  |  |

### King Doot

4,047 bytes; last edited 2025-02-12 by Kiokurashi; linked from 45 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 42 |  | 3 |  | store: NormalDropTables | 11 | 0 / DropTable/coin 1, DropTable/card 1, DropTable 7, DropTable/recipe 1, DropTable/append 1 |  |  |
| 1 | 56 |  | 1 | NPC dialogue | `NpcRepo` | 17 | 0 / Dialogue/row 17 |  |  |

### Forging

3,442 bytes; last edited 2026-01-03 by Badgehunter; linked from 30 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 8 |  | 1 | forge upgrades | forge upgrades | 6 | 6 / 0 |  |  |
| 1 | 28 | Forge Times | 3 | Forge Times | store: ExtraSourceData | 12 | 0 / Skilling/smithingrow 12 |  |  |
| 2 | 46 | Forge Cards | 3 | Forge Cards | store: ExtraSourceData | 2 | 0 / Sources/datarow 2 |  |  |
| 3 | 51 | Oil | 1 | oils | `ItemRepo` | 7 | 7 / 0 | 7 | 0 |
| 4 | 69 | Forge Bonuses | 4 | Forge Bonuses |  | 0 | 0 / 0 |  |  |

### Multi Meritocracy

4,273 bytes; last edited 2026-03-24 by Acecow; linked from 5 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 17 | Bonuses | 1 | meritocracy bonuses | meritocracy bonuses | 27 | 27 / 0 |  |  |

### The Clamworks

4,166 bytes; last edited 2026-03-31 by Crimsonfox; linked from 8 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 23 | Active play effects | 2 | active-play effects |  | 9 | 9 / 0 |  |  |
| 1 | 78 | Upgrades | 1 | clamworks upgrades | clamworks | 9 | 9 / 0 |  |  |
| 2 | 112 | Bonuses from the Clamworks | 1 | clamworks upgrades | clamworks | 9 | 9 / 0 |  |  |

### Glimbo's Swap Meet

3,982 bytes; last edited 2026-04-05 by Eleven; linked from 1 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 5 |  | 1 |  | `UpgradeVaultRepo` | 22 | 22 / 0 | 22 | 0 |
| 1 | 77 | Glimbo Bonuses | 2 | Glimbo bonus sources |  | 3 | 3 / 0 |  |  |

### Orion the Great Horned Owl's Feather Enterprise

3,832 bytes; last edited 2024-10-11 by Rpgmakeracevx; linked from 8 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 7 | Upgrades | 1 | Upgrades | `OrionUpgradeRepo` | 9 | 9 / 0 | 9 | 0 |
| 1 | 32 | Bonuses of Orion | 1 | Orion bonuses | Orion bonuses | 6 | 6 / 0 |  |  |
| 2 | 51 | Megafeathers | 1 | megafeathers | megafeathers | 10 | 10 / 0 |  |  |

### 3D Printer

6,760 bytes; last edited 2025-12-30 by Acecow; linked from 8 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 11 | Sampling | 2 | printer sample-rate multipliers from every system |  | 3 | 3 / 0 |  |  |
| 1 | 22 | Bonuses | 2 | printer sample-rate multipliers from every system |  | 14 | 14 / 0 |  |  |
| 2 | 53 | Bonuses | 2 | printer sample-rate multipliers from every system |  | 6 | 6 / 0 |  |  |
| 3 | 73 | Bonuses | 2 | printer sample-rate multipliers from every system |  | 0 | 0 / 0 |  |  |
| 4 | 73 | Bonuses | 2 | printer sample-rate multipliers from every system |  | 0 | 0 / 0 |  |  |
| 5 | 81 | Bonuses | 2 | printer sample-rate multipliers from every system |  | 0 | 0 / 0 |  |  |
| 6 | 89 | Bonuses | 2 | printer sample-rate multipliers from every system |  | 0 | 0 / 0 |  |  |
| 7 | 97 | Bonuses | 2 | printer sample-rate multipliers from every system |  | 0 | 0 / 0 |  |  |
| 8 | 106 | Fishing Accessories | 3 | Fishing Accessories |  | 1 | 1 / 0 |  |  |
| 9 | 128 | Bonuses | 2 | printer sample-rate multipliers from every system |  | 0 | 0 / 0 |  |  |

### Events/iOS Release

3,126 bytes; last edited 2025-02-12 by Kiokurashi; linked from 15 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 8 |  | 1 | event data | events (W3) | 10 | 10 / 0 |  |  |
| 1 | 33 |  | 4 |  |  | 5 | 5 / 0 |  |  |
| 2 | 46 |  | 3 |  | store: ExtraSourceData | 14 | 0 / Sources/datarow 14 |  |  |

### Post Office/calculator

5,574 bytes; last edited 2025-03-06 by Rpgmakeracevx; linked from 1 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 | Upgrade Tab 1 - Bob's Boxes | 1 | Upgrade Tab 1 - Bob's Boxes | `PostOfficeUpgradesRepo` | 12 | 0 / Boxdata 12 | 12 | 0 |
| 1 | 139 | Upgrade Tab 2 - Charlie's Crates | 1 | Upgrade Tab 2 - Charlie's Crates | `PostOfficeUpgradesRepo` | 12 | 0 / Boxdata 12 | 12 | 0 |

### Catching

3,727 bytes; last edited 2026-09-27 by BigCoight; linked from 118 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 15 | Bugs | 1 | catching nodes | skilling resource nodes | 14 | 0 / Skilling/row 14 |  |  |
| 1 | 33 | Catching Nets | 3 | Catching Nets |  | 1 | 1 / 0 |  |  |
| 2 | 47 | Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |
| 3 | 68 | Skill Mastery | 1 | skill mastery bonuses | skill mastery bonuses (The Rift) | 7 | 7 / 0 |  |  |

### Game Mechanics

12,107 bytes; last edited 2025-12-24 by Acecow; linked from 4 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 137 | Kill Caps | 1 | AFK kill caps | kill caps | 23 | 0 / Killcap/row 23 |  |  |

### Game Mechanics AFK

4,925 bytes; last edited 2025-04-26 by Acecow; linked from 1 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 81 | Kill Caps | 1 | AFK kill caps | kill caps | 23 | 0 / Killcap/row 23 |  |  |

### Mining

3,926 bytes; last edited 2026-09-27 by BigCoight; linked from 102 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 22 | Ores | 1 | skilling resource nodes | skilling resource nodes | 12 | 0 / Skilling/row 12 |  |  |
| 1 | 38 | Pickaxes | 3 | Pickaxes |  | 1 | 1 / 0 |  |  |
| 2 | 52 | Mining Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |
| 3 | 71 | Skill Mastery | 1 | skill mastery bonuses | skill mastery bonuses (The Rift) | 7 | 7 / 0 |  |  |

### Salt Lick

2,961 bytes; last edited 2025-03-12 by Rpgmakeracevx; linked from 27 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 2 |  | 1 |  | `SaltLickRepo` | 10 | 10 / 0 | 5 | 5 |
| 1 | 27 |  | 3 |  | store: UsedinExtraData | 10 | 0 / Usedin/datarow 10 |  |  |

### Atom Collider

7,332 bytes; last edited 2026-09-24 by Acecow; linked from 16 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 14 |  | 1 |  | `AtomColliderRepo` | 16 | 16 / 0 | 16 | 0 |
| 1 | 21 | Helium Works With | 2 | talents the Helium atom works with |  | 3 | 3 / 0 |  |  |

### Events/Idle Skilling Crossover

3,301 bytes; last edited 2025-02-12 by Kiokurashi; linked from 16 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 12 |  | 1 | event data | events (W3) | 10 | 10 / 0 |  |  |
| 1 | 38 |  | 3 |  | store: ExtraSourceData | 9 | 0 / Sources/datarow 9 |  |  |

### RNG Items (Grey)

3,650 bytes; last edited 2025-03-10 by Kiokurashi; linked from 0 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 2 |  | 1 |  | `DungeonItemRepo` | 19 | 0 / RNGItem 19 | 19 | 0 |

### Codex

6,138 bytes; last edited 2026-03-25 by Crimsonfox; linked from 5 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 44 | Family | 1 | family bonuses | family bonuses | 18 | 18 / 0 |  |  |

### Guild Bonuses

2,755 bytes; last edited 2025-03-04 by Kiokurashi; linked from 16 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 2 |  | 1 |  | `GuildBonusRepo` | 18 | 0 / Guildbonus 18 | 18 | 0 |

### Journeyman

3,520 bytes; last edited 2026-09-03 by BigCoight; linked from 25 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 28 | It's Your Birthday Droptable | 1 | birthday drop table | gift drop tables | 9 | 9 / 0 |  |  |
| 1 | 56 | It's Your Birthday Droptable | 3 | It's Your Birthday Droptable | store: ExtraSourceData | 9 | 0 / Sources/datarow 9 |  |  |

### Set Bonuses

4,171 bytes; last edited 2025-05-31 by Yairzzz; linked from 0 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 5 | The Sets | 1 | The Sets | `EquipmentSetRepo` | 18 | 18 / 0 | 18 | 0 |

### The Caverns/Cosmo

2,643 bytes; last edited 2026-09-27 by BigCoight; linked from 5 articles; in W2's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 13 | Hole Majik | 1 | Hole Majik | `CosmoUpgradeRepo` | 5 | 5 / 0 | 5 | 0 |
| 1 | 30 | Village Majik | 1 | Village Majik | `CosmoUpgradeRepo` | 6 | 6 / 0 | 6 | 0 |
| 2 | 47 | Idleon Majik | 1 | Idleon Majik | `CosmoUpgradeRepo` | 7 | 7 / 0 | 6 | 1 |

### Minigames

2,283 bytes; last edited 2026-07-15 by M8theone; linked from 4 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 9 | Bonuses | 1 | minigame rules and bonuses | minigames | 4 | 4 / 0 |  |  |
| 1 | 38 | Bonuses | 1 | minigame rules and bonuses | minigames | 4 | 4 / 0 |  |  |
| 2 | 65 | Gameplay | 1 | minigame rules and bonuses | minigames | 4 | 4 / 0 |  |  |
| 3 | 87 | Gameplay | 1 | minigame rules and bonuses | minigames | 3 | 3 / 0 |  |  |
| 4 | 106 | Gameplay | 3 | Gameplay | store: ExtraSourceData | 2 | 0 / Sources/datarow 2 |  |  |

### The Gallery

2,442 bytes; last edited 2026-01-21 by NineOfStars; linked from 9 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 |  | 4 |  |  | 0 | 0 / 0 |  |  |
| 1 | 10 | Trophies | 1 | gallery trophies and nametags | gallery | 5 | 5 / 0 |  |  |
| 2 | 36 | Trophies | 1 | gallery trophies and nametags | gallery | 3 | 3 / 0 |  |  |
| 3 | 54 | Trophies | 1 | gallery trophies and nametags | gallery | 3 | 3 / 0 |  |  |
| 4 | 75 | Nametags | 1 | gallery trophies and nametags | gallery | 6 | 6 / 0 |  |  |

### The Caverns/Minau

2,320 bytes; last edited 2026-09-27 by BigCoight; linked from 4 articles; in W2's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 8 | Measurements | 1 | cavern data | caverns (W2) | 16 | 16 / 0 |  |  |

### The Caverns/Bolaia

2,406 bytes; last edited 2026-09-27 by BigCoight; linked from 5 articles; in W2's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 11 | Bolaia, Student of Cavern Lore | 1 | cavern data | caverns (W2) | 15 | 15 / 0 |  |  |

### Automation Arm

2,177 bytes; last edited 2025-05-13 by Acecow; linked from 10 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 3 |  | 1 | automation arm upgrades | automation arm | 5 | 5 / 0 |  |  |
| 1 | 21 | Miniature Soul Apparatus (MSA) | 1 | Miniature Soul Apparatus bonuses | MSA bonuses | 9 | 9 / 0 |  |  |

### Character Creation

3,343 bytes; last edited 2026-05-30 by Eleven; linked from 7 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 5 | Star Sign | 1 | Star Sign | `StarSignRepo` | 4 | 4 / 0 | 4 | 0 |
| 1 | 43 | Starting Hats | 1 | starting hats | `ItemRepo` | 4 | 4 / 0 | 4 | 0 |
| 2 | 64 | Character Slot Unlocks | 1 | character slot unlocks | character slot unlocks | 3 | 3 / 0 |  |  |
| 3 | 75 | Character Slot Unlocks | 1 | character slot unlocks | character slot unlocks | 3 | 3 / 0 |  |  |

### Talent Book Library

5,006 bytes; last edited 2026-03-22 by Eleven; linked from 7 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 34 | VIP Bookshelf | 1 | VIP bookshelf | VIP library | 7 | 7 / 0 |  |  |
| 1 | 60 | VIP Bookshelf | 2 | VIP membership sources from every system |  | 7 | 7 / 0 |  |  |

### Cards

5,543 bytes; last edited 2026-09-13 by BigCoight; linked from 494 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 31 |  | 1 | card set bonuses | `CardSetRepo` | 1 | 0 / Cardset 1 |  |  |
| 1 | 37 |  | 1 | card set bonuses | `CardSetRepo` | 1 | 0 / Cardset 1 | 1 | 0 |
| 2 | 43 |  | 1 | card set bonuses | `CardSetRepo` | 1 | 0 / Cardset 1 | 1 | 0 |
| 3 | 49 |  | 1 | card set bonuses | `CardSetRepo` | 1 | 0 / Cardset 1 | 1 | 0 |
| 4 | 55 |  | 1 | card set bonuses | `CardSetRepo` | 1 | 0 / Cardset 1 | 1 | 0 |
| 5 | 61 |  | 1 | card set bonuses | `CardSetRepo` | 1 | 0 / Cardset 1 | 1 | 0 |
| 6 | 66 |  | 1 | card set bonuses | `CardSetRepo` | 1 | 0 / Cardset 1 | 1 | 0 |
| 7 | 72 |  | 1 | card set bonuses | `CardSetRepo` | 1 | 0 / Cardset 1 | 1 | 0 |
| 8 | 78 |  | 1 | card set bonuses | `CardSetRepo` | 1 | 0 / Cardset 1 | 1 | 0 |
| 9 | 84 |  | 1 | card set bonuses | `CardSetRepo` | 1 | 0 / Cardset 1 | 1 | 0 |
| 10 | 90 |  | 1 | card set bonuses | `CardSetRepo` | 1 | 0 / Cardset 1 | 1 | 0 |
| 11 | 96 |  | 1 | card set bonuses | `CardSetRepo` | 1 | 0 / Cardset 1 | 1 | 0 |
| 12 | 102 |  | 1 | card set bonuses | `CardSetRepo` | 1 | 0 / Cardset 1 |  |  |

### Pets

3,481 bytes; last edited 2026-09-25 by Eleven; linked from 31 articles; in W1's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 32 | Food Tiers | 1 | pet food tiers | pet food | 5 | 5 / 0 |  |  |
| 1 | 50 | Food Tiers | 1 | pet food tiers | pet food | 4 | 4 / 0 |  |  |
| 2 | 65 | Food Tiers | 1 | pet food tiers | pet food | 4 | 4 / 0 |  |  |

### Spelunking

6,945 bytes; last edited 2026-09-06 by BigCoight; linked from 57 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 35 | Cave Nodes | 1 | skilling resource nodes | skilling resource nodes | 6 | 0 / Skilling/row 6 |  |  |
| 1 | 122 | Skill Mastery | 1 | skill mastery bonuses | skill mastery bonuses (The Rift) | 7 | 7 / 0 |  |  |

### Twitch Prizes

1,677 bytes; last edited 2025-02-12 by Kiokurashi; linked from 9 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 |  | 2 | Twitch prizes |  | 7 | 7 / 0 |  |  |
| 1 | 26 |  | 3 |  | store: ExtraSourceData | 6 | 0 / Sources/datarow 6 |  |  |

### Crystal Monster

3,314 bytes; last edited 2025-12-13 by WhallamusDream; linked from 10 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 13 |  | 2 | crystal monster sources from every system |  | 7 | 7 / 0 |  |  |
| 1 | 31 |  | 2 | crystal monster sources from every system |  | 4 | 4 / 0 |  |  |

### RNG Items (Green)

2,309 bytes; last edited 2025-03-10 by Kiokurashi; linked from 0 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 2 |  | 1 |  | `DungeonItemRepo` | 11 | 0 / RNGItem 11 | 11 | 0 |

### Elemental Sorcerer

1,297 bytes; last edited 2026-09-03 by BigCoight; linked from 14 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 16 | Breakpoints | 1 | talent points by level | the game's formula (a derived table) | 10 | 10 / 0 |  |  |

### Secrets

16,152 bytes; last edited 2026-09-02 by Zoromarimo; linked from 28 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 77 | Chapter 3: Rocklyte | 3 | Chapter 3: Rocklyte | store: ExtraSourceData | 1 | 0 / Sources/datarow 1 |  |  |
| 1 | 150 | Yum-Yum Desert Secrets | 3 | Yum-Yum Desert Secrets | store: UsedinExtraData | 1 | 0 / Usedin/datarow 1 |  |  |
| 2 | 203 | Shimmerfin Deep Secrets | 1 | Shimmerfin Deep Secrets | `BigFishBonusRepo` | 7 | 7 / 0 | 7 | 0 |
| 3 | 236 | Misc Secrets | 1 | chat commands | chat commands | 1 | 1 / 0 |  |  |

### Wiener Links

748 bytes; last edited 2025-07-07 by Rpgmakeracevx; linked from 15 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 11 |  | 1 | enemies that drop the item | `DetDropsRepo` | 10 | 0 / Detdrops 10 |  |  |

### Zenith Market

989 bytes; last edited 2026-03-01 by Crimsonfox; linked from 3 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 2 |  | 1 |  | `ZenithMarketRepo` | 10 | 10 / 0 | 10 | 0 |

### Crash Box

682 bytes; last edited 2025-07-07 by Rpgmakeracevx; linked from 13 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 10 |  | 1 | enemies that drop the item | `DetDropsRepo` | 9 | 0 / Detdrops 9 |  |  |

### Massless Unit for Physics Questions

610 bytes; last edited 2025-07-07 by Rpgmakeracevx; linked from 14 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 9 |  | 1 | enemies that drop the item | `DetDropsRepo` | 9 | 0 / Detdrops 9 |  |  |

### Forlorn Grandfrogger

602 bytes; last edited 2025-02-12 by Kiokurashi; linked from 5 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 10 |  | 3 |  | store: NormalDropTables | 3 | 0 / DropTable 3 |  |  |
| 1 | 14 | Items needed to summon | 1 | boss summoning costs | dungeon summoning | 5 | 5 / 0 |  |  |

### Its a Girl Celebration

740 bytes; last edited 2025-11-21 by Rpgmakeracevx; linked from 9 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 9 |  | 1 | enemies that drop the item | `DetDropsRepo` | 8 | 0 / Detdrops 8 | 1 | 7 |

### RNG Items (Blue)

1,739 bytes; last edited 2025-03-10 by Kiokurashi; linked from 0 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 2 |  | 1 |  | `DungeonItemRepo` | 7 | 0 / RNGItem 7 | 7 | 0 |

### Rotting Grandfrogger

552 bytes; last edited 2025-02-12 by Kiokurashi; linked from 5 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 10 |  | 3 |  | store: NormalDropTables | 3 | 0 / DropTable 3 |  |  |
| 1 | 14 | Items needed to summon | 1 | boss summoning costs | dungeon summoning | 4 | 4 / 0 |  |  |

### Containment of the Zrgyios

1,937 bytes; last edited 2026-03-06 by Rpgmakeracevx; linked from 15 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 16 | Trap Data | 1 | trap boxes | `TrapBoxRepo` | 6 | 0 / Traps/row 6 |  |  |

### Coral Kid

1,623 bytes; last edited 2026-09-27 by BigCoight; linked from 5 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 10 |  | 1 | Coral Kid upgrades | Coral Kid upgrades | 6 | 6 / 0 |  |  |

### Dancing Coral

1,818 bytes; last edited 2026-09-27 by BigCoight; linked from 2 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 19 | Upgrades | 1 | Dancing Coral upgrades | Dancing Coral upgrades | 6 | 6 / 0 |  |  |

### Forbidden Traps

1,758 bytes; last edited 2026-03-06 by Rpgmakeracevx; linked from 13 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 15 | Trap Data | 1 | trap boxes | `TrapBoxRepo` | 6 | 0 / Traps/row 6 |  |  |

### Grandfrogger

492 bytes; last edited 2025-02-12 by Kiokurashi; linked from 5 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 10 |  | 3 |  | store: NormalDropTables | 3 | 0 / DropTable 3 |  |  |
| 1 | 14 | Items needed to summon | 1 | boss summoning costs | dungeon summoning | 3 | 3 / 0 |  |  |

### Prehistoric Traps

2,101 bytes; last edited 2026-03-06 by Rpgmakeracevx; linked from 10 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 16 | Trap Data | 1 | trap boxes | `TrapBoxRepo` | 6 | 0 / Traps/row 6 |  |  |

### Valve Patented Circle Thingies

526 bytes; last edited 2025-07-07 by Rpgmakeracevx; linked from 12 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 11 |  | 1 | enemies that drop the item | `DetDropsRepo` | 6 | 0 / Detdrops 6 |  |  |

### World Crystals

602 bytes; last edited 2026-03-19 by Crimsonfox; linked from 1 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 1 |  | 1 | world crystals | `ItemRepo` | 6 | 6 / 0 | 7 | 0 |

### Silkskin Traps

660 bytes; last edited 2025-07-07 by Rpgmakeracevx; linked from 9 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 14 | Trap Data | 1 | trap boxes | `TrapBoxRepo` | 5 | 0 / Traps/row 5 |  |  |

### Wooden Traps

700 bytes; last edited 2025-07-07 by Rpgmakeracevx; linked from 19 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 14 | Trap Data | 1 | trap boxes | `TrapBoxRepo` | 5 | 0 / Traps/row 5 |  |  |

### Cardboard Traps

424 bytes; last edited 2025-07-07 by Rpgmakeracevx; linked from 9 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 13 | Trap Data | 1 | trap boxes | `TrapBoxRepo` | 4 | 0 / Traps/row 4 |  |  |

### Farming/Market

3,079 bytes; last edited 2025-05-11 by Butt Toast; linked from 1 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 3 | Day Market | 1 | Day Market | `MarketInfoRepo` | 2 | 2 / 0 | 2 | 0 |
| 1 | 91 | Day Market | 1 | Day Market | `MarketInfoRepo` | 2 | 2 / 0 | 3 | 0 |

### Masterius

1,450 bytes; last edited 2026-09-27 by BigCoight; linked from 10 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 8 | All Tasks | 1 | Masterius tasks | Masterius tasks | 4 | 4 / 0 |  |  |

### Meaty Traps

1,156 bytes; last edited 2026-03-06 by Rpgmakeracevx; linked from 17 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 14 | Trap Data | 1 | trap boxes | `TrapBoxRepo` | 4 | 0 / Traps/row 4 |  |  |

### Natural Traps

762 bytes; last edited 2025-11-21 by Rpgmakeracevx; linked from 20 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 14 | Trap Data | 1 | trap boxes | `TrapBoxRepo` | 4 | 0 / Traps/row 4 |  |  |

### RNG Items (Purple)

1,177 bytes; last edited 2025-03-10 by Kiokurashi; linked from 0 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 2 |  | 1 |  | `DungeonItemRepo` | 4 | 0 / RNGItem 4 | 4 | 0 |

### Steel Traps

981 bytes; last edited 2026-03-06 by Rpgmakeracevx; linked from 22 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 14 | Trap Data | 1 | trap boxes | `TrapBoxRepo` | 4 | 0 / Traps/row 4 |  |  |

### Storage

2,443 bytes; last edited 2026-09-20 by BigCoight; linked from 5 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 24 | Storage Chests | 1 | storage chests | `ItemRepo` | 4 | 4 / 0 | 43 | 3 |

### Valentslime Card

318 bytes; last edited 2025-07-07 by Rpgmakeracevx; linked from 6 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 12 |  | 1 | enemies that drop the item | `DetDropsRepo` | 4 | 0 / Detdrops 4 | 1 | 3 |

### Vengeful Grandfrogger

444 bytes; last edited 2025-02-12 by Kiokurashi; linked from 5 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 10 |  | 3 |  | store: NormalDropTables | 3 | 0 / DropTable 3 |  |  |
| 1 | 14 | Items needed to summon | 1 | boss summoning costs | dungeon summoning | 1 | 1 / 0 |  |  |

### Dualhook Prongs

457 bytes; last edited 2025-07-07 by Rpgmakeracevx; linked from 9 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 11 |  | 1 | enemies that drop the item | `DetDropsRepo` | 3 | 0 / Detdrops 3 |  |  |

### Experience pearls

562 bytes; last edited 2025-11-05 by Acecow; linked from 0 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 |  | 1 | pearls | `ItemRepo` | 3 | 3 / 0 | 3 | 0 |

### Platinum Twine

501 bytes; last edited 2025-07-07 by Rpgmakeracevx; linked from 10 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 12 |  | 1 | enemies that drop the item | `DetDropsRepo` | 3 | 0 / Detdrops 3 |  |  |

### Architect Toucan

462 bytes; last edited 2025-02-12 by Kiokurashi; linked from 4 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 9 |  | 1 | NPC dialogue | `NpcRepo` | 2 | 0 / Dialogue/row 2 |  |  |

### RNG Items (Orange)

753 bytes; last edited 2025-03-10 by Kiokurashi; linked from 0 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 2 |  | 1 |  | `DungeonItemRepo` | 2 | 0 / RNGItem 2 | 2 | 0 |

### Basic Bobber

313 bytes; last edited 2025-07-07 by Rpgmakeracevx; linked from 8 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 12 |  | 1 | enemies that drop the item | `DetDropsRepo` | 1 | 0 / Detdrops 1 |  |  |

### Birthday Candle

159 bytes; last edited 2025-07-07 by Rpgmakeracevx; linked from 4 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 7 |  | 1 | enemies that drop the item | `DetDropsRepo` | 1 | 0 / Detdrops 1 |  |  |

### Dog Bone

334 bytes; last edited 2024-05-27 by BigCoight; linked from 8 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 7 |  | 1 | enemies that drop the item | `DetDropsRepo` | 1 | 0 / Detdrops 1 |  |  |

### Eldritch Froggore

185 bytes; last edited 2022-09-08 by Nano; linked from 3 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 6 |  | 1 | enemies that drop the item | `DetDropsRepo` | 1 | 0 / Detdrops 1 |  |  |

### Gem Envelope

700 bytes; last edited 2025-11-02 by Yairzzz; linked from 19 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 8 |  | 4 |  |  | 5 | 5 / 0 |  |  |
| 1 | 20 |  | 1 | enemies that drop the item | `DetDropsRepo` | 1 | 0 / Detdrops 1 |  |  |

### Gem to W7 Card

242 bytes; last edited 2026-03-06 by Rpgmakeracevx; linked from 2 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 12 |  | 1 | enemies that drop the item | `DetDropsRepo` | 1 | 0 / Detdrops 1 |  |  |

### Gold Twine

315 bytes; last edited 2025-07-07 by Rpgmakeracevx; linked from 17 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 12 |  | 1 | enemies that drop the item | `DetDropsRepo` | 1 | 0 / Detdrops 1 |  |  |

### Its Alright Celebration

304 bytes; last edited 2025-07-07 by Rpgmakeracevx; linked from 6 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 10 |  | 1 | enemies that drop the item | `DetDropsRepo` | 1 | 0 / Detdrops 1 |  |  |

### Its a Boy Celebration

274 bytes; last edited 2025-07-07 by Rpgmakeracevx; linked from 6 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 9 |  | 1 | enemies that drop the item | `DetDropsRepo` | 1 | 0 / Detdrops 1 |  |  |

### Magma Geode Card

237 bytes; last edited 2026-07-05 by Rpgmakeracevx; linked from 7 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 12 |  | 1 | enemies that drop the item | `DetDropsRepo` | 1 | 0 / Detdrops 1 |  |  |

### Mobile Phone

354 bytes; last edited 2024-08-17 by Jasaj; linked from 0 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 12 |  | 1 | NPC dialogue | `NpcRepo` | 1 | 0 / Dialogue/row 1 |  |  |

### Pet Egg

267 bytes; last edited 2025-07-07 by Rpgmakeracevx; linked from 7 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 7 |  | 1 | enemies that drop the item | `DetDropsRepo` | 1 | 0 / Detdrops 1 |  |  |

### Spirit Diamond Card

243 bytes; last edited 2025-07-07 by Rpgmakeracevx; linked from 2 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 12 |  | 1 | enemies that drop the item | `DetDropsRepo` | 1 | 0 / Detdrops 1 |  |  |

### Zeus Gon Fishin

303 bytes; last edited 2025-07-07 by Rpgmakeracevx; linked from 7 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 10 |  | 1 | enemies that drop the item | `DetDropsRepo` | 1 | 0 / Detdrops 1 |  |  |

## Kind 3: rows that are already data

Every Cargo table that a row template on an article fills, whatever the table's kind (a kind-1 table can also store a row per call).

| Cargo table | Rows stored | Pages storing | Row templates | Articles here | Queried by |
| --- | ---: | ---: | --- | ---: | --- |
| `NormalDropTables` | 1392 | 219 | DropTable, DropTable/append, DropTable/card, DropTable/coin, DropTable/recipe, DropTable/talent, Sources/datarow | 224 | DropTable1, DropTable10, DropTable11, DropTable12, DropTable13, DropTable14 … |
| `RareDropTables` | 490 | 45 | RareDropTable, RareDropTable/append, RareDropTable/recipe, RareDropTable/talent | 45 | Module:SourcesQuery (82 pages), SuperDropTable1, SuperDropTable2, SuperDropTable3, SuperDropTable4, SuperDropTable5 … |
| `ExtraSourceData` | 1211 | 63 | Critters/row, DropTable, DropTable/append, DropTable/card, DropTable/coin, Refinery/row, Skilling/smithingrow, Sources/datarow | 43 | Module:SourcesQuery (82 pages) |
| `AnvilCraft` | 412 | 7 | ForgeSlot | 7 | Data:RecipeDetails, Dilapidated Slush, Module:RecipeDetails/data (2 pages), Module:SourcesQuery (82 pages), Module:Usedin (75 pages), Quest Items … |
| `Achievements` | 268 | 6 | Achievements/row | 6 | none |
| `UsedinExtraData` | 581 | 38 | Alchemy/vialsrow, Prayer, Usedin/datarow | 5 | Module:ItemUsedIn (2475 pages), Module:Usedin (75 pages), Template:TypeUsedIn (9 pages), User:Hascat/sandbox/Template:TwoTypeUsedIn |
| `PORewards` | 88 | 1 | Orders/rowR | 1 | Module:SourcesQuery (82 pages) |
| `VendorItems` | 149 | 1 | Vendoritem | 1 | Module:SourcesQuery (82 pages), Template:Fishingaccessory (30 pages), Template:InfoItem (43 pages), Template:InfoStamp (2 pages), Template:ItemInfoboxLayout, User:Kiokurashi/sandbox/archive |
| `AreaData` | 135 | 1 | AreaSection, Worldtable/row | 1 | Module:Area (334 pages), Module:AreaMapDisplay (338 pages) |

Tables whose rows are drawn by a query, module or DPL: 41, on Bestiary/Table (9), Quest Items (8), Tools (7), Weapons (5), Drop Rate (2), Fishing (2), Tokens (2), 3D Printer (1), Catching (1), Choppin (1), Mining (1), Smithing (1), Stamps (1).

## Kind 4

- layout table (no wikitable class): 37 tables
- judged: heading, columns or position: 26 tables
- judged: every other table on the page: 13 tables
- no data rows: 12 tables
- patch notes: 6,261 tables on 847 articles

## Not measured

- Values beside the names: a kind-1 table is paired with its repository by the row's subject, not cell by cell. A row present on the page may still carry a wrong number.
- Tables in namespaces other than the main one, including data kept in `Template:` pages that an article transcludes (`Template:Skillingbonus/…`).
- Page views: *linked from* counts main-namespace articles linking to the page, the only readership figure the API gives here.
- The last edit is the article's; the API gives no per-table history.
<!-- generated:end -->
