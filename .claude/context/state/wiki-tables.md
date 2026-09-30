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

Outside this order: Events (W3: 657 kind-1 rows, 60 kind-2); stat sources
across systems (188 kind-2 rows, after question 2 is settled); kinds 3 and 4;
and **The Caverns and Sailing, done in W2**. On 2026-09-27 their pages held 47
tables and 749 rows; W2 draws 33 of those tables (536 rows) from game data
through `Module:Caverns` and `Module:SailingShips`. 14 tables and 213 rows stay
typed: 5 Caverns tables the game does not hold, and 9 Sailing tables other than
the ship tables (Artifacts 74 rows, islands 16, captains 8, chests 6 and five
smaller). They are kept in the inventory, marked *done in W2*. `Changelog/0.1.20/Items`
is excluded by the maintainer's decision and marked so; its tables are patch
notes (kind 4).

### Families that need a repository the bot does not have

Kind-1 rows with no repository, 3,696 in 382 tables, under 76 needs. The
largest (W2's pages excluded):

| Need | Rows | Tables | Articles |
| --- | ---: | ---: | ---: |
| Events (W3) | 655 | 44 | 11 |
| Area features: stations and NPCs per area (Worlds) | 481 | 133 | 1 |
| Tables derived from a game formula (costs and levels by step) | 322 | 21 | 15 |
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
| 1 | World 4 skills, 9 | World 4 skills, 155,128 | World 1–2 skills, 1,003 | Tasks and merit shops, 775 |
| 2 | World 6 skills, 6 | World 6 skills, 149,271 | Items, cards and obols, 659 | World 7 systems, 708 |
| 3 | Classes and class systems, 5 | Events, 137,026 (W3) | Classes and class systems, 511 | World 4 skills, 402 |
| 4 | Dungeons, 4 | Account upgrades, 132,761 | Maps and mechanics, 465 | Account upgrades, 390 |
| 5 | Tasks and merit shops, 2 | World 7 systems, 130,762 | World 3 skills, 418 | World 6 skills, 326 |

- **Absent rows** no longer separate the families: the prior sweep's leader,
  Spelunking (31 absent on 1.21), now draws its tables from `Module:Spelunking`
  and Cargo and keeps two typed tables, of 6 and 7 rows.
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
Measured 2026-09-30 on the live wiki through `api.php`, against build 1.22, by `.claude/scratch/w6_inventory.py`. Every main-namespace article that is not a redirect was read.

## Counts

| Measure | Count | Brief (2026-09-27) |
| --- | ---: | ---: |
| Main-namespace articles, not redirects | 4,049 (all read) | 4,014 |
| Articles holding any table (patch notes included) | 1,131 | |
| … of which only patch notes | 847 | |
| Articles holding a table of kind 1, 2 or 3 | 270 | |
| Articles holding a table of kind 1 or 2 | 170 | 174 |
| … outside W2 and W3 | 136 | |
| Done in W2 (The Caverns and its subpages, Sailing): articles / tables / rows | 3 / 9 / 23 | |
| … of which kind 1 or 2, still typed: tables / rows | 8 / 23 | |
| Tables, patch notes excluded | 913 | |
| Typed wikitables (`{\|` with class `wikitable`) and their typed rows | 328 / 3,476 | 543 / 6,380 |
| Rows typed as row-template calls | 3,876 | 4,686 |
| Patch-note tables and rows (kind 4, counted apart) | 6,261 / 138,059 | |
| Unclassified tables | 8 | |

Differences from the brief follow from the definitions here: a table is any `{|` table, a table opened by a head template, a run of row-template calls, or a table inside a template argument; patch-note tables are counted apart; a row-template call with no arguments draws content kept in the template and is not a typed row; rows of per-entity stores (infoboxes, `NPCNote`, `QuestNote`, `ItemWrittenSourceStore`) are not table rows.

## Kinds

| Kind | Tables | Rows | Typed rows | Row-template rows |
| --- | ---: | ---: | ---: | ---: |
| 1 the game holds it | 524 | 4,980 | 3,349 | 1,631 |
| 2 the game does not | 73 | 501 | 481 | 20 |
| 3 already data | 229 | 2,278 | 53 | 2,225 |
| 4 not data | 79 | 157 | 157 | 0 |

Kind 1 splits into **297 tables, 3,625 rows** whose repository the bot has, and **227 tables, 1,355 rows** that need one first.

Rules of classification, in order: patch notes and `Changelog/` pages are kind 4; a table whose every row is drawn by a query, module or DPL is kind 3; a judgement naming the table (heading, columns or position) decides it; a table with no data rows is kind 4; rows that call a Cargo store template are kind 3; rows that call a judged row template take that template's kind; a table without the `wikitable` class is layout unless a repository names three of its rows; a column naming the rows of a repository makes it kind 1; a judgement for every other table on the page decides the rest. Judgements are `OVERRIDES`, `TEMPLATE_RULES`, `GLOBAL_RULES` and `PREFIX_RULES` in the script.

Kind-1 rows are paired with the repository's rows by name where a column carries the names (a spelling within 0.85 similarity counts, unless the phrase is another row's exact name), and by the words of the row otherwise (60% of the game row's words in one table row). Gaps are claimed only for groups of the repository whose rows the tables hold at least half of, and each claimed gap is checked against the whole text of every article holding the repository.

## Families

Rows kept by hand per family, kinds 1 and 2; *absent* is game rows missing from the pages that hold the repository.

| Family | Articles | Kind 1, repository held | Kind 1, needs one | Kind 2 | Kind 3 | Absent | Size (bytes) | Linked from | Scope |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| World 7 systems | 8 | 591 | 23 | 23 | 0 | 0 | 90,196 | 118 |  |
| Events (W3) | 32 | 547 | 3 | 83 | 405 | 12 | 130,622 | 321 | W3 |
| World 6 skills | 4 | 83 | 330 | 0 | 0 | 0 | 57,294 | 76 |  |
| World 4 skills | 4 | 207 | 187 | 2 | 0 | 5 | 115,744 | 228 |  |
| Maps and mechanics | 11 | 149 | 191 | 0 | 47 | 0 | 109,227 | 465 |  |
| Account upgrades and minigame shops | 9 | 167 | 155 | 17 | 60 | 0 | 67,852 | 202 |  |
| Gem Shop | 2 | 196 | 0 | 136 | 0 | 0 | 64,040 | 239 |  |
| Dungeons | 9 | 247 | 34 | 0 | 18 | 0 | 42,714 | 221 |  |
| World 3 skills | 16 | 166 | 77 | 37 | 36 | 0 | 75,917 | 412 |  |
| Other pages | 12 | 260 | 20 | 0 | 0 | 0 | 43,973 | 280 |  |
| Stat sources across systems | 6 | 7 | 40 | 188 | 2 | 0 | 41,984 | 184 |  |
| Boss and NPC dialogue | 10 | 216 | 0 | 0 | 58 | 0 | 78,733 | 200 |  |
| World 5 skills | 2 | 64 | 119 | 10 | 3 | 0 | 64,612 | 87 |  |
| Colosseum | 7 | 189 | 0 | 0 | 169 | 0 | 36,339 | 70 |  |
| Post Office | 2 | 166 | 8 | 0 | 88 | 0 | 22,234 | 153 |  |
| World 1-2 skills | 6 | 78 | 49 | 4 | 55 | 0 | 39,902 | 1,028 |  |
| Classes and class systems | 6 | 56 | 64 | 0 | 9 | 3 | 44,918 | 221 |  |
| Items, cards and obols | 13 | 55 | 34 | 0 | 244 | 0 | 71,368 | 662 | W1 |
| Item pages: enemies that drop them | 21 | 65 | 0 | 0 | 0 | 0 | 8,458 | 182 |  |
| Star signs | 2 | 64 | 0 | 0 | 3 | 0 | 13,203 | 47 |  |
| Alchemy | 5 | 44 | 0 | 1 | 30 | 0 | 25,674 | 139 |  |
| The Caverns (done in W2) | 2 | 0 | 12 | 0 | 0 | 0 | 19,938 | 12 | done in W2 |
| Sailing (done in W2) | 1 | 2 | 9 | 0 | 0 | 0 | 9,275 | 49 | done in W2 |
| Store rows on single pages | 15 | 6 | 0 | 0 | 452 | 0 | 109,701 | 27 |  |
| Drop tables on enemy pages | 72 | 0 | 0 | 0 | 331 | 0 | 42,775 | 0 |  |
| Achievements | 6 | 0 | 0 | 0 | 268 | 0 | 51,363 | 0 |  |
| Tasks and merit shops | 1 | 0 | 0 | 0 | 0 | 0 | 6,098 | 0 |  |
| Changelog (patch notes) | 847 | 0 | 0 | 0 | 0 | 0 | 5,719,885 | 0 | excluded by the maintainer |

## Articles ranked by rows

Every article holding a table of kind 1 or 2, by rows of kinds 1 to 3.

| Rows | Tables | K1 | K2 | K3 | K4 | Article | Family | Size | Last edited | Editor | Linked from | Scope |
| ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | ---: | --- | --- | ---: | --- |
| 500 | 5 | 500 | 0 | 0 | 0 | The Button | World 7 systems | 50,793 | 2026-07-05 | Rpgmakeracevx | 3 |  |
| 394 | 11 | 394 | 0 | 0 | 0 | Farming | World 6 skills | 39,860 | 2026-09-29 | BigCoight | 38 |  |
| 251 | 14 | 196 | 55 | 0 | 2 | Gem Shop | Gem Shop | 43,700 | 2026-09-24 | Eleven | 238 |  |
| 238 | 18 | 150 | 0 | 88 | 0 | Post Office | Post Office | 16,660 | 2025-05-16 | Candy | 152 |  |
| 156 | 10 | 156 | 0 | 0 | 0 | Breeding | World 4 skills | 33,526 | 2026-09-29 | BigCoight | 52 |  |
| 155 | 10 | 6 | 0 | 149 | 0 | Vendors | Items, cards and obols | 17,475 | 2026-09-18 | Acecow | 31 |  |
| 129 | 140 | 129 | 0 | 0 | 0 | Worlds | Maps and mechanics | 40,044 | 2026-09-29 | BigCoight | 368 |  |
| 115 | 15 | 112 | 0 | 3 | 3 | Gaming | World 5 skills | 40,954 | 2026-09-28 | BigCoight | 47 |  |
| 114 | 5 | 60 | 0 | 54 | 0 | Events/Giftmas/2024 | Events (W3) | 13,277 | 2026-09-29 | BigCoight | 1 | W3 |
| 113 | 5 | 112 | 1 | 0 | 0 | Cooking | World 4 skills | 53,994 | 2026-09-29 | BigCoight | 44 |  |
| 113 | 9 | 113 | 0 | 0 | 0 | Portal Requirements | Maps and mechanics | 17,213 | 2026-06-22 | WhallamusDream | 3 |  |
| 103 | 10 | 103 | 0 | 0 | 0 | Dungeons | Dungeons | 14,424 | 2025-03-10 | Ye Basteurd | 103 |  |
| 102 | 10 | 77 | 0 | 25 | 0 | Arcade | Account upgrades and minigame shops | 12,927 | 2026-09-24 | Eleven | 78 |  |
| 98 | 18 | 26 | 0 | 72 | 10 | Obols | Items, cards and obols | 20,656 | 2026-09-13 | Eleven | 97 |  |
| 93 | 3 | 49 | 0 | 44 | 0 | Events/Anniversary/2025 | Events (W3) | 10,592 | 2026-09-29 | BigCoight | 1 | W3 |
| 86 | 6 | 59 | 0 | 27 | 1 | Colosseum/Whimsical | Colosseum | 6,273 | 2025-08-28 | Drakedragon | 8 |  |
| 86 | 11 | 74 | 6 | 6 | 0 | Construction | World 3 skills | 23,218 | 2026-09-28 | BigCoight | 82 |  |
| 86 | 2 | 42 | 0 | 44 | 0 | Events/Anniversary/2024 | Events (W3) | 9,042 | 2026-09-29 | BigCoight | 1 | W3 |
| 86 | 27 | 86 | 0 | 0 | 0 | Quests/dialogue | Boss and NPC dialogue | 51,760 | 2020-11-18 | imported>Bluejello | 0 |  |
| 81 | 7 | 71 | 10 | 0 | 2 | Divinity | World 5 skills | 23,658 | 2026-09-28 | BigCoight | 40 |  |
| 81 | 12 | 0 | 81 | 0 | 0 | Gem Shop/Limited Specials | Gem Shop | 20,340 | 2026-09-24 | Eleven | 1 |  |
| 78 | 2 | 78 | 0 | 0 | 0 | The Rift | World 4 skills | 12,431 | 2026-09-28 | BigCoight | 41 |  |
| 77 | 6 | 58 | 0 | 19 | 0 | Guilds | Account upgrades and minigame shops | 9,645 | 2025-04-08 | Kiokurashi | 9 |  |
| 77 | 5 | 61 | 0 | 16 | 0 | Killroy's Slaughterhouse | Account upgrades and minigame shops | 17,460 | 2026-08-26 | M8theone | 31 |  |
| 76 | 12 | 0 | 74 | 2 | 0 | Drop Rate | Stat sources across systems | 14,046 | 2026-09-27 | BigCoight | 2 |  |
| 75 | 7 | 44 | 1 | 30 | 0 | Alchemy | Alchemy | 21,193 | 2026-09-29 | BigCoight | 139 |  |
| 75 | 9 | 52 | 1 | 22 | 7 | Smithing | World 1-2 skills | 14,811 | 2026-09-28 | BigCoight | 514 |  |
| 73 | 7 | 67 | 0 | 6 | 0 | Dungeons/Crypt of Snakenhotep | Dungeons | 13,312 | 2025-02-24 | Matheod | 21 |  |
| 69 | 2 | 34 | 0 | 35 | 0 | Events/Spring Splendor | Events (W3) | 7,894 | 2025-02-12 | Kiokurashi | 18 | W3 |
| 65 | 4 | 36 | 0 | 29 | 0 | Events/Valenslimes Day/2025 | Events (W3) | 8,527 | 2026-09-29 | BigCoight | 2 | W3 |
| 65 | 9 | 39 | 0 | 26 | 0 | Massive Troll | Boss and NPC dialogue | 7,216 | 2025-11-23 | Eleven | 55 |  |
| 62 | 6 | 34 | 0 | 28 | 1 | Colosseum/Molten | Colosseum | 4,886 | 2025-11-26 | Eleven | 10 |  |
| 62 | 2 | 62 | 0 | 0 | 0 | Eternal Card Pack | Other pages | 8,449 | 2026-09-12 | BigCoight | 53 |  |
| 62 | 4 | 62 | 0 | 0 | 0 | Events/Summer Break/2025 | Events (W3) | 6,057 | 2026-09-29 | BigCoight | 1 | W3 |
| 57 | 2 | 0 | 5 | 52 | 0 | Events/Summer Break | Events (W3) | 7,313 | 2026-09-29 | BigCoight | 58 | W3 |
| 56 | 8 | 44 | 4 | 8 | 0 | Worship | World 3 skills | 11,122 | 2026-09-29 | Eleven | 61 |  |
| 55 | 6 | 24 | 0 | 31 | 1 | Colosseum/Sandstone | Colosseum | 4,775 | 2025-08-28 | Drakedragon | 13 |  |
| 53 | 6 | 24 | 0 | 29 | 1 | Colosseum/Dewdrop | Colosseum | 4,649 | 2025-08-28 | Drakedragon | 12 |  |
| 53 | 3 | 53 | 0 | 0 | 0 | Events/Summer Break/2024 | Events (W3) | 5,480 | 2026-09-29 | BigCoight | 1 | W3 |
| 53 | 4 | 50 | 0 | 3 | 0 | Star Signs | Star signs | 9,860 | 2026-09-29 | BigCoight | 40 |  |
| 53 | 4 | 41 | 1 | 11 | 0 | Trapping | World 3 skills | 11,868 | 2026-09-28 | BigCoight | 76 |  |
| 52 | 2 | 9 | 43 | 0 | 0 | Coins | Stat sources across systems | 9,003 | 2026-03-24 | Acecow | 153 |  |
| 52 | 6 | 24 | 0 | 28 | 1 | Colosseum/Chillsnap | Colosseum | 4,786 | 2025-08-28 | Drakedragon | 15 |  |
| 50 | 1 | 50 | 0 | 0 | 0 | Arcane Cultist | Classes and class systems | 5,177 | 2026-09-29 | BigCoight | 138 |  |
| 50 | 6 | 24 | 0 | 26 | 1 | Colosseum/Astro | Colosseum | 4,409 | 2025-08-28 | Drakedragon | 12 |  |
| 49 | 3 | 48 | 1 | 0 | 0 | Laboratory | World 4 skills | 15,793 | 2026-09-29 | BigCoight | 91 |  |
| 48 | 2 | 48 | 0 | 0 | 0 | Galaxy Card Pack | Other pages | 6,355 | 2026-09-12 | BigCoight | 47 |  |
| 48 | 4 | 16 | 0 | 32 | 0 | Kattlekruk | Boss and NPC dialogue | 4,540 | 2025-06-08 | SplatPixel9 | 45 |  |
| 47 | 2 | 0 | 20 | 27 | 0 | Events/Giftmas/2025 | Events (W3) | 7,313 | 2026-09-29 | BigCoight | 1 | W3 |
| 46 | 3 | 18 | 0 | 28 | 0 | Random Events | Maps and mechanics | 5,360 | 2026-03-22 | Hanakocz | 48 |  |
| 45 | 1 | 45 | 0 | 0 | 0 | Events/Shop | Events (W3) | 8,448 | 2026-08-19 | Dancy29 | 12 | W3 |
| 44 | 4 | 44 | 0 | 0 | 0 | Island Expeditions | Account upgrades and minigame shops | 8,793 | 2026-04-28 | Eleven | 43 |  |
| 43 | 5 | 31 | 12 | 0 | 0 | Giant Monsters | Stat sources across systems | 5,612 | 2026-09-27 | BigCoight | 12 |  |
| 43 | 2 | 43 | 0 | 0 | 0 | Smolderin Card Pack | Other pages | 5,345 | 2026-09-12 | BigCoight | 43 |  |
| 41 | 1 | 0 | 41 | 0 | 0 | Gold Pocketwatch/Applications | Stat sources across systems | 5,003 | 2026-03-30 | Acecow | 0 |  |
| 40 | 4 | 26 | 14 | 0 | 0 | Coral Reef | World 7 systems | 4,976 | 2026-09-29 | BigCoight | 12 |  |
| 38 | 1 | 38 | 0 | 0 | 0 | Ancient Card Pack | Other pages | 5,800 | 2026-09-12 | BigCoight | 41 |  |
| 37 | 2 | 23 | 14 | 0 | 0 | The Tome | Account upgrades and minigame shops | 7,430 | 2026-09-04 | BigCoight | 9 |  |
| 36 | 2 | 36 | 0 | 0 | 0 | Dungeon Card Pack | Other pages | 5,044 | 2026-09-12 | BigCoight | 30 |  |
| 36 | 4 | 36 | 0 | 0 | 0 | Emperor | Boss and NPC dialogue | 3,059 | 2026-01-26 | Acecow | 44 |  |
| 33 | 4 | 33 | 0 | 0 | 0 | Dungeons/Glacial Basement | Dungeons | 5,037 | 2023-02-27 | Wekhter | 9 |  |
| 33 | 6 | 33 | 0 | 0 | 0 | Dungeons/Grandfrog's Gazebo | Dungeons | 6,244 | 2025-02-12 | Kiokurashi | 18 |  |
| 33 | 3 | 16 | 0 | 17 | 0 | Events/Giftmas/2021 | Events (W3) | 3,751 | 2026-09-29 | BigCoight | 1 | W3 |
| 33 | 1 | 33 | 0 | 0 | 0 | Newbie Card Pack | Other pages | 4,980 | 2026-09-12 | BigCoight | 38 |  |
| 32 | 2 | 32 | 0 | 0 | 0 | Events/Summer Break/2023 | Events (W3) | 2,628 | 2026-09-29 | BigCoight | 1 | W3 |
| 32 | 4 | 32 | 0 | 0 | 0 | Keychains | Dungeons | 1,607 | 2026-09-13 | BigCoight | 50 |  |
| 32 | 1 | 32 | 0 | 0 | 0 | Mr Minehead's Depth Charge | World 7 systems | 5,571 | 2026-09-29 | BigCoight | 3 |  |
| 30 | 2 | 0 | 2 | 28 | 0 | Events/Falloween | Events (W3) | 3,847 | 2026-09-29 | BigCoight | 31 | W3 |
| 29 | 10 | 29 | 0 | 0 | 23 | Classes | Classes and class systems | 27,336 | 2026-09-03 | Eleven | 28 |  |
| 29 | 4 | 13 | 0 | 16 | 0 | Fishing | World 1-2 skills | 10,126 | 2026-09-28 | BigCoight | 95 |  |
| 27 | 1 | 27 | 0 | 0 | 0 | Events/Falloween/2023 | Events (W3) | 2,566 | 2026-09-29 | BigCoight | 1 | W3 |
| 27 | 5 | 13 | 0 | 14 | 0 | Forging | World 1-2 skills | 3,442 | 2026-01-03 | Badgehunter | 30 |  |
| 27 | 4 | 27 | 0 | 0 | 0 | Weekly Battles | Account upgrades and minigame shops | 5,054 | 2026-09-29 | BigCoight | 15 |  |
| 25 | 4 | 23 | 1 | 1 | 0 | Choppin | World 1-2 skills | 4,396 | 2026-09-28 | BigCoight | 159 |  |
| 25 | 2 | 12 | 0 | 13 | 0 | Events/Giftmas/2020 | Events (W3) | 3,718 | 2026-09-29 | BigCoight | 1 | W3 |
| 25 | 2 | 22 | 3 | 0 | 0 | Glimbo's Swap Meet | Account upgrades and minigame shops | 3,982 | 2026-04-05 | Eleven | 1 |  |
| 24 | 10 | 0 | 23 | 1 | 0 | 3D Printer | World 3 skills | 6,760 | 2025-12-30 | Acecow | 7 |  |
| 24 | 3 | 10 | 0 | 14 | 5 | Events/iOS Release | Events (W3) | 3,126 | 2025-02-12 | Kiokurashi | 15 | W3 |
| 24 | 2 | 24 | 0 | 0 | 0 | Post Office/calculator | Post Office | 5,574 | 2025-03-06 | Rpgmakeracevx | 1 |  |
| 23 | 1 | 23 | 0 | 0 | 0 | Game Mechanics | Maps and mechanics | 12,107 | 2025-12-24 | Acecow | 4 |  |
| 23 | 1 | 23 | 0 | 0 | 0 | Game Mechanics AFK | Maps and mechanics | 4,925 | 2025-04-26 | Acecow | 1 |  |
| 20 | 1 | 20 | 0 | 0 | 0 | Guild Giftbox | Other pages | 2,983 | 2026-09-12 | BigCoight | 28 |  |
| 20 | 2 | 10 | 0 | 10 | 0 | Salt Lick | World 3 skills | 2,961 | 2025-03-12 | Rpgmakeracevx | 27 |  |
| 19 | 2 | 16 | 3 | 0 | 0 | Atom Collider | World 3 skills | 7,332 | 2026-09-24 | Acecow | 15 |  |
| 19 | 2 | 10 | 0 | 9 | 0 | Events/Idle Skilling Crossover | Events (W3) | 3,301 | 2025-02-12 | Kiokurashi | 16 | W3 |
| 18 | 1 | 18 | 0 | 0 | 0 | Codex | Classes and class systems | 6,138 | 2026-03-25 | Crimsonfox | 5 |  |
| 18 | 1 | 0 | 18 | 0 | 0 | Events/Anniversary/2026 | Events (W3) | 1,851 | 2026-09-29 | BigCoight | 1 | W3 |
| 18 | 3 | 18 | 0 | 0 | 2 | Events/Easter/2022 | Events (W3) | 2,249 | 2026-09-29 | BigCoight | 1 | W3 |
| 18 | 2 | 9 | 0 | 9 | 0 | Journeyman | Classes and class systems | 3,520 | 2026-09-03 | BigCoight | 25 |  |
| 18 | 1 | 18 | 0 | 0 | 0 | Set Bonuses | Items, cards and obols | 4,171 | 2025-05-31 | Yairzzz | 0 |  |
| 18 | 2 | 9 | 9 | 0 | 0 | The Clamworks | World 7 systems | 3,897 | 2026-09-29 | BigCoight | 7 |  |
| 17 | 4 | 17 | 0 | 0 | 2 | Events/Easter/2021 | Events (W3) | 1,959 | 2026-09-29 | BigCoight | 1 | W3 |
| 17 | 1 | 17 | 0 | 0 | 0 | King Doot | Boss and NPC dialogue | 3,375 | 2026-09-30 | BigCoight | 45 |  |
| 17 | 5 | 15 | 0 | 2 | 0 | Minigames | Maps and mechanics | 2,283 | 2026-07-15 | M8theone | 4 |  |
| 17 | 5 | 17 | 0 | 0 | 0 | The Gallery | World 7 systems | 2,442 | 2026-01-21 | NineOfStars | 8 |  |
| 16 | 3 | 14 | 1 | 1 | 0 | Catching | World 1-2 skills | 3,462 | 2026-09-28 | BigCoight | 126 |  |
| 16 | 2 | 0 | 4 | 12 | 0 | Events/Valenslimes Day | Events (W3) | 2,271 | 2026-09-29 | BigCoight | 5 | W3 |
| 15 | 2 | 0 | 2 | 13 | 0 | Events/Easter | Events (W3) | 1,788 | 2026-09-29 | BigCoight | 17 | W3 |
| 15 | 3 | 15 | 0 | 0 | 0 | Summoning | World 6 skills | 6,360 | 2026-09-29 | BigCoight | 37 |  |
| 14 | 2 | 14 | 0 | 0 | 0 | Automation Arm | World 3 skills | 2,177 | 2025-05-13 | Acecow | 10 |  |
| 14 | 4 | 14 | 0 | 0 | 0 | Character Creation | Star signs | 3,343 | 2026-05-30 | Eleven | 7 |  |
| 14 | 4 | 14 | 0 | 0 | 5 | Events/Summer Break/2021 | Events (W3) | 1,830 | 2026-09-29 | BigCoight | 1 | W3 |
| 14 | 3 | 12 | 1 | 1 | 0 | Mining | World 1-2 skills | 3,665 | 2026-09-28 | BigCoight | 104 |  |
| 14 | 2 | 7 | 7 | 0 | 0 | Talent Book Library | Stat sources across systems | 5,006 | 2026-03-22 | Eleven | 7 |  |
| 13 | 13 | 13 | 0 | 0 | 0 | Cards | Items, cards and obols | 5,543 | 2026-09-13 | BigCoight | 497 |  |
| 13 | 2 | 13 | 0 | 0 | 0 | Events/Valenslimes Day/2021 | Events (W3) | 1,578 | 2026-09-29 | BigCoight | 1 | W3 |
| 13 | 3 | 13 | 0 | 0 | 0 | Pets | Items, cards and obols | 3,380 | 2026-09-28 | Eleven | 31 | W1 |
| 13 | 2 | 7 | 0 | 6 | 0 | Twitch Prizes | Maps and mechanics | 1,677 | 2025-02-12 | Kiokurashi | 9 |  |
| 12 | 1 | 12 | 0 | 0 | 0 | Bubba the Chonky Seal's Arctic Market of Meats | World 7 systems | 2,239 | 2026-09-29 | BigCoight | 0 |  |
| 12 | 2 | 6 | 0 | 6 | 0 | Gold Food Coupon | Store rows on single pages | 1,740 | 2026-09-12 | BigCoight | 27 |  |
| 12 | 2 | 12 | 0 | 0 | 0 | Research | World 7 systems | 13,613 | 2026-09-29 | Eleven | 31 |  |
| 11 | 2 | 0 | 11 | 0 | 0 | Crystal Monster | Stat sources across systems | 3,314 | 2025-12-13 | WhallamusDream | 10 |  |
| 11 | 1 | 0 | 11 | 0 | 0 | Events/Goldrush/2026 | Events (W3) | 1,771 | 2026-09-29 | BigCoight | 1 | W3 |
| 11 | 1 | 0 | 11 | 0 | 0 | Events/Valenslimes Day/2026 | Events (W3) | 2,671 | 2026-09-29 | BigCoight | 1 | W3 |
| 11 | 5 | 11 | 0 | 0 | 0 | Sailing | Sailing (done in W2) | 9,275 | 2026-09-28 | BigCoight | 49 | done in W2 |
| 10 | 1 | 10 | 0 | 0 | 0 | Elemental Sorcerer | Classes and class systems | 1,297 | 2026-09-03 | BigCoight | 14 |  |
| 10 | 1 | 10 | 0 | 0 | 0 | Equinox | Account upgrades and minigame shops | 1,802 | 2026-09-29 | BigCoight | 16 |  |
| 10 | 4 | 8 | 0 | 2 | 0 | Secrets | Maps and mechanics | 16,152 | 2026-09-02 | Zoromarimo | 27 |  |
| 10 | 1 | 10 | 0 | 0 | 0 | Wiener Links | Item pages: enemies that drop them | 748 | 2025-07-07 | Rpgmakeracevx | 15 |  |
| 9 | 1 | 9 | 0 | 0 | 0 | Crash Box | Item pages: enemies that drop them | 682 | 2025-07-07 | Rpgmakeracevx | 13 |  |
| 9 | 1 | 9 | 0 | 0 | 0 | Massless Unit for Physics Questions | Item pages: enemies that drop them | 610 | 2025-07-07 | Rpgmakeracevx | 14 |  |
| 8 | 2 | 5 | 0 | 3 | 0 | Forlorn Grandfrogger | Dungeons | 602 | 2025-02-12 | Kiokurashi | 5 |  |
| 8 | 1 | 8 | 0 | 0 | 0 | Its a Girl Celebration | Item pages: enemies that drop them | 740 | 2025-11-21 | Rpgmakeracevx | 9 |  |
| 8 | 2 | 8 | 0 | 0 | 0 | The Caverns/Underground Overgrowth | The Caverns (done in W2) | 11,824 | 2026-09-29 | BigCoight | 7 | done in W2 |
| 7 | 6 | 7 | 0 | 0 | 8 | Bosses | Boss and NPC dialogue | 3,544 | 2026-02-06 | Acecow | 7 |  |
| 7 | 2 | 4 | 0 | 3 | 0 | Rotting Grandfrogger | Dungeons | 552 | 2025-02-12 | Kiokurashi | 5 |  |
| 6 | 4 | 6 | 0 | 0 | 4 | Bosses/en | Boss and NPC dialogue | 1,957 | 2023-03-03 | FuzzyBot | 0 |  |
| 6 | 4 | 6 | 0 | 0 | 4 | Bosses/fr | Boss and NPC dialogue | 2,466 | 2023-03-03 | Wekhter | 0 |  |
| 6 | 1 | 6 | 0 | 0 | 0 | Containment of the Zrgyios | World 3 skills | 1,937 | 2026-03-06 | Rpgmakeracevx | 15 |  |
| 6 | 1 | 6 | 0 | 0 | 0 | Forbidden Traps | World 3 skills | 1,758 | 2026-03-06 | Rpgmakeracevx | 13 |  |
| 6 | 2 | 3 | 0 | 3 | 0 | Grandfrogger | Dungeons | 492 | 2025-02-12 | Kiokurashi | 5 |  |
| 6 | 1 | 6 | 0 | 0 | 0 | Prehistoric Traps | World 3 skills | 2,101 | 2026-03-06 | Rpgmakeracevx | 10 |  |
| 6 | 1 | 6 | 0 | 0 | 0 | Spelunking | World 7 systems | 6,665 | 2026-09-28 | BigCoight | 54 |  |
| 6 | 1 | 6 | 0 | 0 | 0 | Valve Patented Circle Thingies | Item pages: enemies that drop them | 526 | 2025-07-07 | Rpgmakeracevx | 12 |  |
| 6 | 1 | 6 | 0 | 0 | 0 | World Crystals | Items, cards and obols | 602 | 2026-03-19 | Crimsonfox | 1 |  |
| 5 | 1 | 5 | 0 | 0 | 0 | Silkskin Traps | World 3 skills | 660 | 2025-07-07 | Rpgmakeracevx | 9 |  |
| 5 | 1 | 5 | 0 | 0 | 0 | Wooden Traps | World 3 skills | 700 | 2025-07-07 | Rpgmakeracevx | 19 |  |
| 4 | 1 | 4 | 0 | 0 | 0 | Cardboard Traps | World 3 skills | 424 | 2025-07-07 | Rpgmakeracevx | 9 |  |
| 4 | 1 | 0 | 4 | 0 | 0 | Events/Giftmas | Events (W3) | 774 | 2026-09-29 | BigCoight | 69 | W3 |
| 4 | 2 | 4 | 0 | 0 | 0 | Farming/Market | World 6 skills | 3,079 | 2025-05-11 | Butt Toast | 1 |  |
| 4 | 1 | 4 | 0 | 0 | 0 | Game Mechanics Stats | Maps and mechanics | 1,434 | 2023-02-09 | TerraSleet | 1 |  |
| 4 | 1 | 4 | 0 | 0 | 0 | Masterius | Classes and class systems | 1,450 | 2026-09-27 | BigCoight | 11 |  |
| 4 | 1 | 4 | 0 | 0 | 0 | Meaty Traps | World 3 skills | 1,156 | 2026-03-06 | Rpgmakeracevx | 17 |  |
| 4 | 1 | 4 | 0 | 0 | 0 | Natural Traps | World 3 skills | 762 | 2025-11-21 | Rpgmakeracevx | 20 |  |
| 4 | 1 | 4 | 0 | 0 | 0 | Steel Traps | World 3 skills | 981 | 2026-03-06 | Rpgmakeracevx | 22 |  |
| 4 | 1 | 4 | 0 | 0 | 0 | Storage | Items, cards and obols | 2,443 | 2026-09-20 | BigCoight | 5 |  |
| 4 | 2 | 4 | 0 | 0 | 0 | The Caverns/Glowshroom Tunnels | The Caverns (done in W2) | 8,114 | 2026-09-29 | BigCoight | 5 | done in W2 |
| 4 | 1 | 4 | 0 | 0 | 0 | Valentslime Card | Item pages: enemies that drop them | 318 | 2025-07-07 | Rpgmakeracevx | 5 |  |
| 4 | 2 | 1 | 0 | 3 | 0 | Vengeful Grandfrogger | Dungeons | 444 | 2025-02-12 | Kiokurashi | 5 |  |
| 3 | 1 | 3 | 0 | 0 | 0 | Dualhook Prongs | Item pages: enemies that drop them | 457 | 2025-07-07 | Rpgmakeracevx | 9 |  |
| 3 | 1 | 0 | 3 | 0 | 0 | Events/Anniversary | Events (W3) | 638 | 2026-09-29 | BigCoight | 59 | W3 |
| 3 | 1 | 3 | 0 | 0 | 0 | Experience pearls | Items, cards and obols | 562 | 2025-11-05 | Acecow | 0 |  |
| 3 | 1 | 3 | 0 | 0 | 0 | Platinum Twine | Item pages: enemies that drop them | 501 | 2025-07-07 | Rpgmakeracevx | 10 |  |
| 2 | 1 | 2 | 0 | 0 | 0 | Architect Toucan | Boss and NPC dialogue | 462 | 2025-02-12 | Kiokurashi | 4 |  |
| 2 | 1 | 0 | 2 | 0 | 0 | Events/Cropfall | Events (W3) | 795 | 2026-09-29 | BigCoight | 1 | W3 |
| 1 | 1 | 1 | 0 | 0 | 0 | Basic Bobber | Item pages: enemies that drop them | 313 | 2025-07-07 | Rpgmakeracevx | 8 |  |
| 1 | 1 | 1 | 0 | 0 | 0 | Birthday Candle | Item pages: enemies that drop them | 159 | 2025-07-07 | Rpgmakeracevx | 4 |  |
| 1 | 1 | 1 | 0 | 0 | 0 | Dog Bone | Item pages: enemies that drop them | 334 | 2024-05-27 | BigCoight | 4 |  |
| 1 | 1 | 1 | 0 | 0 | 0 | Eldritch Froggore | Item pages: enemies that drop them | 185 | 2022-09-08 | Nano | 3 |  |
| 1 | 1 | 0 | 1 | 0 | 0 | Events/Goldrush | Events (W3) | 435 | 2026-09-29 | BigCoight | 1 | W3 |
| 1 | 2 | 1 | 0 | 0 | 5 | Gem Envelope | Item pages: enemies that drop them | 700 | 2025-11-02 | Yairzzz | 22 |  |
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
| `SlabItemOrderRepo` | 1917 | 218 | 11% | names | not claimed |  |  | 0 | Set Bonuses (75), Events/Falloween/2023 (27), Events/Valenslimes Day/2025 (27), Glimbo's Swap Meet (23) |
| `ItemSourceRepo` | 1964 | 105 | 5% | names | not claimed |  |  | 0 | Events/Anniversary/2025 (41), Events/Anniversary/2024 (39), Events/Summer Break/2025 (36), Events/Giftmas/2024 (35) |
| `BreedingPetStatRepo` | 68 | 65 | 96% | names | 2 | 0 | 1 | 0 | Breeding (65) |
| `ExoticMarketUpgradeRepo` | 60 | 60 | 100% | names | 0 | 0 | 0 | 0 | Farming (60) |
| `ButtonTaskRepo` | 57 | 57 | 100% | words | 0 | 0 | 0 | 0 | The Button (57) |
| `QuestNameRepo` | 348 | 55 | 16% | words | not claimed |  |  | 0 | Quests/dialogue (55) |
| `DialogueLineRepo` | 326 | 50 | 15% | words | 0 | 0 | 11 | 0 | Massive Troll (30), Dungeons/Crypt of Snakenhotep (9), Emperor (7), Dungeons/Grandfrog's Gazebo (4) |
| `EventShopUpgradeRepo` | 56 | 44 | 79% | names | 12 | 0 | 0 | 0 | Events/Shop (44), Events/Summer Break/2025 (8), Events/Giftmas/2024 (4), Events/Summer Break/2024 (4) |
| `DungeonRoomRepo` | 42 | 39 | 93% | words | 0 | 0 | 3 | 0 | Dungeons/Crypt of Snakenhotep (39) |
| `MineheadOpponentRepo` | 31 | 31 | 100% | names | 0 | 0 | 0 | 0 | Mr Minehead's Depth Charge (31) |
| `RiftMonsterRepo` | 60 | 28 | 47% | words | not claimed |  |  | 0 | The Rift (28) |
| `LabJewelRepo` | 24 | 24 | 100% | names | 0 | 0 | 0 | 0 | Laboratory (24) |
| `PostOfficeBoxUpgradeRepo` | 24 | 24 | 100% | names | 0 | 0 | 0 | 0 | Post Office (24), Post Office/calculator (24) |
| `LabChipRepo` | 22 | 22 | 100% | names | 0 | 0 | 0 | 0 | Laboratory (22) |
| `GuildTaskRepo` | 20 | 19 | 95% | names | 0 | 0 | 0 | 1 | Guilds (19) |
| `DungeonJobRepo` | 18 | 18 | 100% | words | 0 | 0 | 0 | 0 | Dungeons/Glacial Basement (18) |
| `GameClassRepo` | 28 | 18 | 64% | words | 3 | 0 | 0 | 0 | Classes (18), Codex (14) |
| `AtomColliderRepo` | 16 | 16 | 100% | names | 0 | 0 | 0 | 0 | Atom Collider (16) |
| `MonsterDropRepo` | 345 | 14 | 4% | names | not claimed |  |  | 0 | Bosses (8), Bosses/en (7), Bosses/fr (7), Events/Easter/2022 (6) |
| `DungeonEnemyRepo` | 48 | 13 | 27% | words | not claimed |  |  | 0 | Dungeons/Crypt of Snakenhotep (6), Dungeons/Grandfrog's Gazebo (5), Dungeons/Glacial Basement (2) |
| `SummoningUpgradeRepo` | 81 | 13 | 16% | names | not claimed |  |  | 0 | Summoning (13) |
| `RiftBonusRepo` | 13 | 12 | 92% | names | 1 | 0 | 0 | 0 | The Rift (12) |
| `BreedingUpgradeRepo` | 13 | 11 | 85% | names | 2 | 0 | 0 | 0 | Breeding (11) |
| `CardSetRepo` | 13 | 11 | 85% | words | 0 | 0 | 0 | 0 | Cards (11) |
| `GamingSuperbitRepo` | 67 | 11 | 16% | names | 0 | 0 | 0 | 0 | Gaming (11) |
| `ItemRepo` | 2323 | 11 | 0% | words | not claimed |  |  | 0 | Forging (7), Character Creation (4) |
| `DungeonEnhancementRepo` | 14 | 10 | 71% | words | 0 | 0 | 1 | 0 | Dungeons (10) |
| `ClamworksUpgradeRepo` | 9 | 9 | 100% | words | 0 | 0 | 0 | 0 | The Clamworks (9) |
| `ConstructionBuildingRepo` | 27 | 9 | 33% | names | not claimed |  |  | 0 | Worship (9) |
| `DungeonTraitRepo` | 9 | 9 | 100% | words | 0 | 0 | 0 | 0 | Dungeons (9) |
| `GamingImportRepo` | 9 | 9 | 100% | names | 0 | 0 | 0 | 0 | Gaming (9) |
| `GamingMutationRepo` | 9 | 9 | 100% | words | 0 | 0 | 0 | 0 | Gaming (9) |
| `StatBonusRepo` | 33 | 9 | 27% | names | not claimed |  |  | 0 | Keychains (5), Quests/dialogue (4), Game Mechanics Stats (3) |
| `DivinityStyleRepo` | 8 | 8 | 100% | names | 0 | 0 | 0 | 0 | Divinity (8) |
| `GamingPaletteTipRepo` | 8 | 8 | 100% | words | 0 | 0 | 0 | 0 | Gaming (8) |
| `ResearchGridBonusRepo` | 60 | 8 | 13% | names | not claimed |  |  | 0 | Research (8) |
| `BigFishBonusRepo` | 7 | 7 | 100% | names | 0 | 0 | 0 | 0 | Secrets (7) |
| `TalentLibraryVipRepo` | 7 | 7 | 100% | words | 0 | 0 | 0 | 0 | Talent Book Library (7) |
| `AchievementRepo` | 268 | 6 | 2% | names | not claimed |  |  | 0 | Vendors (6) |
| `FarmingMarketUpgradeRepo` | 16 | 5 | 31% | names | not claimed |  |  | 0 | Farming (5), Farming/Market (5) |
| `GamingPaletteRepo` | 37 | 5 | 14% | names | not claimed |  |  | 0 | Gaming (5) |
| `StarSignRepo` | 81 | 4 | 5% | names | not claimed |  |  | 0 | Character Creation (4) |
| `EquipmentSetMemberRepo` | 19 | 3 | 16% | names | 0 | 0 | 0 | 0 | Obols (3) |
| `GamingSnailRankRepo` | 56 | 3 | 5% | names | not claimed |  |  | 0 | Quests/dialogue (3) |
| `ResearchMagnifierRepo` | 3 | 3 | 100% | names | 0 | 0 | 0 | 0 | Research (3) |
| `TomeEpilogueBonusRepo` | 10 | 3 | 30% | words | not claimed |  |  | 0 | Coral Reef (3) |
| `DetDropsRepo` | 840 | 2 | 0% | words | not claimed |  |  | 0 | Its a Girl Celebration (1), Valentslime Card (1) |

### Absent from the page, per repository

Game rows named nowhere in the text of the articles holding the repository, each with the closest phrase and its similarity. A similarity near 0.85 is usually an older name the page still carries.

- `BreedingPetStatRepo` (2, by names): Mr Pig (closest *tier piggo*, 0.625); Mechanical Mouse (closest *mecho mouse*, 0.741)
- `BreedingUpgradeRepo` (2, by names): Gene Splicing } Helps unlock next Mob type (closest *the chance to unlock the next mob is*, 0.579); Breedability Mobs (closest *breedability spd*, 0.848)
- `EventShopUpgradeRepo` (12, by names): Coolral (closest *cooler*, 0.769); Plain Showcase (closest *showcase*, 0.727); King of the Rack (closest *one of those black*, 0.706); Legend Scroll (closest *event small*, 0.583); Noble Sluggo (closest *more slot*, 0.571); Doggie Sticker (closest *guy sticker*, 0.72); 6 Star Cardifiers (closest *s time candies*, 0.581); Elegant Ribbons (closest *more ribbons*, 0.667); Fishmaxxing (closest *finding*, 0.556); Dough Roller (closest *through other*, 0.64); Bejeweled Ladle (closest *related village*, 0.533); Boat Discount (closest *account*, 0.6)
- `GameClassRepo` (3, by words): RAGE BASICS (closest *mage subclass*, 0.667); CALM BASICS (closest *class is*, 0.632); SAVVY BASICS (closest *savvy 38*, 0.6)
- `RiftBonusRepo` (1, by names): Rift Guy (closest *rift by*, 0.8)

### Present only inside a comment


### Unpaired by words (not confirmed as absent)

- `BreedingPetStatRepo` (1): TV
- `DialogueLineRepo` (11): Massive_Troll troll_boss_openers Oh hi again cutie... how yo; Massive_Troll troll_boss_openers Heyyyyy... so uhm, yea... a; Massive_Troll troll_boss_openers Aha! I knew you wouldn't fo; Massive_Troll troll_dying Aaaaarrrggghhh.... aauuguauauauaua; Massive_Troll troll_dying Awww ya got me ^ hahaha \; Massive_Troll SceneEvents_94._customEvent_HitShieldMob Hehe ; Massive_Troll SceneEvents_94._customEvent_Minigame_over Oof ; Massive_Troll SceneEvents_94._customEvent_Minigame_over I sa; Massive_Troll SceneEvents_94._customEvent_Minigame_over NOPE; Massive_Troll SceneEvents_94.init Look bud, you know what? I; Massive_Troll SceneEvents_94.init You're too adorable to att
- `DungeonEnhancementRepo` (1): % CRIT DMG
- `DungeonRoomRepo` (3): 360,839,279,244,342,298,854,955,298,10,1200,410, 1,2;0,3;0,3; 360,839,279,244,342,298,854,955,298,10,1190,410,14,277,202 1; 90,207,363,51,886,413 1;0; 0;0; 0;0; 101,960,650,768,1,0 Cru

### Spelt otherwise on the page

- `GuildTaskRepo`: Play Party Dungeon → *yes play party dungeons* (0.878)

## Tables per article

Kind 1 and 2 articles, every table. *Paired* is game rows found on the table; *not in game* is table rows whose subject names no row of the repository.

### The Button

50,793 bytes; last edited 2026-07-05 by Rpgmakeracevx; linked from 3 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 | Press #1 &ndash; #100 | 1 | button presses | `ButtonTaskRepo` | 100 | 100 / 0 | 57 | 44 |
| 1 | 210 | Press #101 &ndash; #200 | 1 | button presses | `ButtonTaskRepo` | 100 | 100 / 0 | 57 | 44 |
| 2 | 416 | Press #201 &ndash; #300 | 1 | button presses | `ButtonTaskRepo` | 100 | 100 / 0 | 57 | 44 |
| 3 | 622 | Press #301 &ndash; #400 | 1 | button presses | `ButtonTaskRepo` | 100 | 100 / 0 | 57 | 44 |
| 4 | 828 | Press #401 &ndash; #500 | 1 | button presses | `ButtonTaskRepo` | 100 | 100 / 0 | 57 | 44 |

### Farming

39,860 bytes; last edited 2026-09-29 by BigCoight; linked from 38 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 46 | List of Crops | 1 | crops | crops | 21 | 0 / FarmingCrops/row 21 |  |  |
| 1 | 71 | List of Crops | 1 | crops | crops | 25 | 0 / FarmingCrops/row 25 |  |  |
| 2 | 100 | List of Crops | 1 | crops | crops | 15 | 0 / FarmingCrops/row 15 |  |  |
| 3 | 119 | List of Crops | 1 | crops | crops | 23 | 0 / FarmingCrops/row 23 |  |  |
| 4 | 146 | List of Crops | 1 | crops | crops | 23 | 0 / FarmingCrops/row 23 |  |  |
| 5 | 173 | List of Crops | 1 | crops | crops | 123 | 0 / FarmingCrops/row 123 |  |  |
| 6 | 300 | List of Crops | 1 | crops | crops | 100 | 0 / FarmingCrops/row 100 |  |  |
| 7 | 428 | Day Market | 1 | Day Market | `FarmingMarketUpgradeRepo` | 2 | 2 / 0 | 2 | 0 |
| 8 | 443 | Night Market | 1 | Night Market | `FarmingMarketUpgradeRepo` | 2 | 2 / 0 | 3 | 0 |
| 9 | 496 | Exotic Market | 1 | Exotic Market | `ExoticMarketUpgradeRepo` | 60 | 0 / ExoticTableRow 60 | 60 | 0 |
| 10 | 570 | Farming Bonuses | 4 | Farming Bonuses |  | 0 | 0 / 0 |  |  |

### Gem Shop

43,700 bytes; last edited 2026-09-24 by Eleven; linked from 238 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 8 | Gem Packs | 2 | real-money packs and prices |  | 5 | 5 / 0 |  |  |
| 1 | 24 | Special Packs | 2 | real-money packs and prices |  | 3 | 3 / 0 |  |  |
| 2 | 46 | Rotating Packs | 2 | real-money packs and prices |  | 36 | 36 / 0 |  |  |
| 3 | 284 | Seasonal/Limited Time Packs | 2 | real-money packs and prices |  | 11 | 11 / 0 |  |  |
| 4 | 389 | Card Packs | 1 | card pack odds | `CardPackRepo` | 9 | 9 / 0 |  |  |
| 5 | 414 | Card Packs | 1 | card pack odds | `CardPackRepo` | 19 | 19 / 0 |  |  |
| 6 | 457 | Card Packs | 1 | card pack odds | `CardPackRepo` | 3 | 3 / 0 |  |  |
| 7 | 467 | Card Packs | 1 | card pack odds | `CardPackRepo` | 12 | 12 / 0 |  |  |
| 8 | 496 | Card Packs | 1 | card pack odds | `CardPackRepo` | 9 | 9 / 0 |  |  |
| 9 | 533 | Quality Obol Stack | 4 | layout |  | 1 | 1 / 0 |  |  |
| 10 | 537 | Quality Obol Stack | 1 | gem shop items | `GemShopRepo` | 137 | 1 / Sources/datarow 136 |  |  |
| 11 | 564 | Quality Obol Stack | 1 | gem shop items | `GemShopRepo` | 6 | 0 / Gemshop/row 6 |  |  |
| 12 | 574 | Quality Obol Stack | 1 | gem shop items | `GemShopRepo` | 1 | 0 / Gemshop/row 1 |  |  |
| 13 | 579 | Quality Obol Stack | 4 | note |  | 1 | 1 / 0 |  |  |

### Post Office

16,660 bytes; last edited 2025-05-16 by Candy; linked from 152 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 17 | Orders | 1 | streak bonuses | post office streaks | 2 | 2 / 0 |  |  |
| 1 | 42 | Orders | 1 | streak bonuses | post office streaks | 2 | 2 / 0 |  |  |
| 2 | 67 | Orders | 1 | streak bonuses | post office streaks | 2 | 2 / 0 |  |  |
| 3 | 92 | Orders | 1 | streak bonuses | post office streaks | 2 | 2 / 0 |  |  |
| 4 | 145 | Upgrade Tab 1 | 1 | Upgrade Tab 1 | `PostOfficeBoxUpgradeRepo` | 12 | 0 / Boxes/row 12 | 12 | 0 |
| 5 | 162 | Upgrade Tab 2 | 1 | Upgrade Tab 2 | `PostOfficeBoxUpgradeRepo` | 12 | 0 / Boxes/row 12 | 12 | 0 |
| 6 | 186 | Companies & Rewards | 1 | post office orders | `PostOfficeOrderRepo` | 23 | 0 / Orders/rowO 23 |  |  |
| 7 | 211 | Companies & Rewards | 3 | Companies & Rewards | store: PORewards | 12 | 0 / Orders/rowR 12 |  |  |
| 8 | 228 | Companies & Rewards | 1 | post office orders | `PostOfficeOrderRepo` | 31 | 0 / Orders/rowO 31 |  |  |
| 9 | 261 | Companies & Rewards | 3 | Companies & Rewards | store: PORewards | 15 | 0 / Orders/rowR 15 |  |  |
| 10 | 281 | Companies & Rewards | 1 | post office orders | `PostOfficeOrderRepo` | 26 | 0 / Orders/rowO 26 |  |  |
| 11 | 309 | Companies & Rewards | 3 | Companies & Rewards | store: PORewards | 14 | 0 / Orders/rowR 14 |  |  |
| 12 | 328 | Companies & Rewards | 1 | post office orders | `PostOfficeOrderRepo` | 8 | 0 / Orders/rowO 8 |  |  |
| 13 | 338 | Companies & Rewards | 3 | Companies & Rewards | store: PORewards | 17 | 0 / Orders/rowR 17 |  |  |
| 14 | 360 | Companies & Rewards | 1 | post office orders | `PostOfficeOrderRepo` | 14 | 0 / Orders/rowO 14 |  |  |
| 15 | 376 | Companies & Rewards | 3 | Companies & Rewards | store: PORewards | 21 | 0 / Orders/rowR 21 |  |  |
| 16 | 402 | Companies & Rewards | 1 | post office orders | `PostOfficeOrderRepo` | 16 | 0 / Orders/rowO 16 |  |  |
| 17 | 420 | Companies & Rewards | 3 | Companies & Rewards | store: PORewards | 9 | 0 / Orders/rowR 9 |  |  |

### Breeding

33,526 bytes; last edited 2026-09-29 by BigCoight; linked from 52 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 20 | Unlockable Mobs | 1 | Unlockable Mobs | `BreedingPetStatRepo` | 17 | 17 / 0 | 16 | 1 |
| 1 | 59 | Unlockable Mobs | 1 | Unlockable Mobs | `BreedingPetStatRepo` | 17 | 17 / 0 | 17 | 0 |
| 2 | 98 | Unlockable Mobs | 1 | Unlockable Mobs | `BreedingPetStatRepo` | 18 | 18 / 0 | 17 | 1 |
| 3 | 139 | Unlockable Mobs | 1 | Unlockable Mobs | `BreedingPetStatRepo` | 16 | 16 / 0 | 15 | 1 |
| 4 | 183 | Egg Rarity | 1 | egg rarities | egg rarities | 11 | 11 / 0 |  |  |
| 5 | 218 | Breedability | 1 | breedability thresholds | breedability | 10 | 10 / 0 |  |  |
| 6 | 251 | Shiny Mobs | 1 | shiny levels | the game's formula (a derived table) | 4 | 4 / 0 |  |  |
| 7 | 282 | Pet Arena | 1 | pet arena waves | pet arena waves | 50 | 50 / 0 |  |  |
| 8 | 405 | Upgrade Tab | 1 | Upgrade Tab | `BreedingUpgradeRepo` | 13 | 13 / 0 | 11 | 2 |
| 9 | 440 | Breeding Bonuses | 4 | Breeding Bonuses |  | 0 | 0 / 0 |  |  |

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

### Worlds

40,044 bytes; last edited 2026-09-29 by BigCoight; linked from 368 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 15 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 1 | 30 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 2 | 33 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 3 | 38 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 4 | 46 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 5 | 51 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 6 | 56 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 7 | 60 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 8 | 63 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 9 | 69 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 10 | 73 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 11 | 78 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 12 | 81 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 13 | 85 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 14 | 91 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 15 | 94 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 16 | 99 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 17 | 103 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 18 | 109 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 19 | 113 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 20 | 117 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 21 | 122 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 22 | 128 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 23 | 132 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 24 | 136 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 25 | 141 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 26 | 144 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 27 | 148 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 28 | 153 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 29 | 157 | World 1 - Blunder Hills | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 30 | 166 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 31 | 181 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 32 | 187 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 33 | 194 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 34 | 201 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 35 | 205 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 36 | 212 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 37 | 216 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 38 | 221 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 39 | 226 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 40 | 229 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 41 | 233 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 42 | 237 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 43 | 241 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 44 | 245 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 45 | 249 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 46 | 255 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 47 | 259 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 48 | 264 | World 2 - Yum-Yum Desert | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 49 | 273 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 50 | 276 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 51 | 294 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 52 | 299 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 53 | 303 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 54 | 308 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 55 | 313 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 56 | 317 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 57 | 322 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 58 | 326 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 59 | 330 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 60 | 334 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 61 | 338 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 62 | 342 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 63 | 347 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 64 | 351 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 65 | 354 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 66 | 358 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 67 | 361 | World 3 - Frostbite Tundra | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 68 | 369 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 69 | 382 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 70 | 386 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 71 | 390 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 72 | 394 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 73 | 399 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 74 | 403 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 75 | 407 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 76 | 412 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 77 | 417 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 78 | 421 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 79 | 425 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 80 | 429 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 81 | 433 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 82 | 436 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 83 | 439 | World 4 - Hyperion Nebula | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 84 | 447 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 85 | 458 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 86 | 462 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 87 | 466 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 88 | 471 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 89 | 476 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 90 | 480 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 91 | 484 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 92 | 488 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 93 | 492 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 94 | 496 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 95 | 500 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 96 | 503 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 97 | 507 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 98 | 510 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 99 | 513 | World 5 - Smolderin' Plateau | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 100 | 521 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 101 | 531 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 102 | 534 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 103 | 539 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 104 | 543 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 105 | 549 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 106 | 553 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 107 | 559 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 108 | 563 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 109 | 568 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 110 | 572 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 111 | 578 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 112 | 582 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 113 | 587 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 114 | 590 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 115 | 593 | World 6 - Spirited Valley | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 116 | 600 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 117 | 612 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 118 | 616 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 119 | 621 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 120 | 625 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 121 | 630 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 122 | 635 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 123 | 639 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 124 | 647 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 125 | 652 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 126 | 656 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 127 | 660 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 128 | 663 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 1 | 1 / 0 |  |  |
| 129 | 668 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 0 | 0 / 0 |  |  |
| 130 | 670 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 0 | 0 / 0 |  |  |
| 131 | 672 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 0 | 0 / 0 |  |  |
| 132 | 674 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 0 | 0 / 0 |  |  |
| 133 | 676 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 0 | 0 / 0 |  |  |
| 134 | 678 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 0 | 0 / 0 |  |  |
| 135 | 680 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 0 | 0 / 0 |  |  |
| 136 | 682 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 0 | 0 / 0 |  |  |
| 137 | 684 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 0 | 0 / 0 |  |  |
| 138 | 686 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 0 | 0 / 0 |  |  |
| 139 | 688 | World 7 - Shimmerfin Deep | 1 | area features | area features (stations and NPCs per area) | 0 | 0 / 0 |  |  |

### Gaming

40,954 bytes; last edited 2026-09-28 by BigCoight; linked from 47 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 39 | Mutation | 1 | gaming plants | `GamingMutationRepo` | 10 | 10 / 0 | 9 | 2 |
| 1 | 70 | Imports | 1 | gaming imports | `GamingImportRepo` | 9 | 9 / 0 | 9 | 0 |
| 2 | 86 | Imports | 1 | import ranks | the game's formula (a derived table) | 6 | 6 / 0 |  |  |
| 3 | 149 | Imports | 1 | guess chances | the game's formula (a derived table) | 11 | 11 / 0 |  |  |
| 4 | 178 | Imports | 4 | prose |  | 3 | 3 / 0 |  |  |
| 5 | 202 | Imports | 1 | snail log | gaming snail | 51 | 51 / 0 |  |  |
| 6 | 323 | Superbits | 1 | Superbits | `GamingSuperbitRepo` | 4 | 4 / 0 | 4 | 0 |
| 7 | 337 | Superbits | 3 | Superbits | store: ExtraSourceData | 1 | 0 / Sources/datarow 1 |  |  |
| 8 | 341 | Superbits | 1 | Superbits | `GamingSuperbitRepo` | 4 | 4 / 0 | 4 | 0 |
| 9 | 354 | Superbits | 3 | Superbits | store: ExtraSourceData | 1 | 0 / Sources/datarow 1 |  |  |
| 10 | 358 | Superbits | 1 | Superbits | `GamingSuperbitRepo` | 4 | 4 / 0 | 4 | 0 |
| 11 | 371 | Superbits | 3 | Superbits | store: ExtraSourceData | 1 | 0 / Sources/datarow 1 |  |  |
| 12 | 380 | Palette | 1 | palette messages | `GamingPaletteTipRepo` | 8 | 8 / 0 | 8 | 0 |
| 13 | 400 | Palette | 1 | Palette | `GamingPaletteRepo` | 5 | 5 / 0 | 5 | 0 |
| 14 | 460 | Gaming Bonuses | 4 | Gaming Bonuses |  | 0 | 0 / 0 |  |  |

### Events/Giftmas/2024

13,277 bytes; last edited 2026-09-29 by BigCoight; linked from 1 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 12 | Wheel Spin Prizes | 1 | Wheel Spin Prizes | `SlabItemOrderRepo` | 6 | 6 / 0 | 4 | 0 |
| 1 | 30 |  | 1 |  | `EventShopUpgradeRepo` | 4 | 4 / 0 | 4 | 0 |
| 2 | 45 |  | 1 |  | `ItemSourceRepo` | 33 | 33 / 0 | 35 | 1 |
| 3 | 127 |  | 1 |  | `SlabItemOrderRepo` | 17 | 17 / 0 | 17 | 0 |
| 4 | 174 |  | 3 |  | store: ExtraSourceData | 54 | 0 / Sources/datarow 54 |  |  |

### Cooking

53,994 bytes; last edited 2026-09-29 by BigCoight; linked from 44 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 25 | Unlocking Recipes | 1 | recipe unlocks by spice | recipe unlocks (W13) | 71 | 71 / 0 |  |  |
| 1 | 829 | Table Upgrades | 1 | kitchen table upgrades | kitchen upgrades | 10 | 10 / 0 |  |  |
| 2 | 869 | Leveling Meals | 1 | meal levelling costs | the game's formula (a derived table) | 11 | 11 / 0 |  |  |
| 3 | 1039 | Using Ribbons | 1 | ribbon ranks | ribbons | 20 | 20 / 0 |  |  |
| 4 | 1085 | Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |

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

### Dungeons

14,424 bytes; last edited 2025-03-10 by Ye Basteurd; linked from 103 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 20 | Party Chance Multiplier | 1 | party drop-rate multiplier | the game's formula (a derived table) | 10 | 10 / 0 |  |  |
| 1 | 68 | Traits | 1 | dungeon traits | `DungeonTraitRepo` | 28 | 28 / 0 | 9 | 19 |
| 2 | 147 | Passive Stats | 1 | dungeon passive stats | `DungeonPassiveRepo` | 8 | 8 / 0 |  |  |
| 3 | 171 | Keychains | 1 | Keychains | `SlabItemOrderRepo` | 4 | 4 / 0 | 3 | 1 |
| 4 | 190 | Star Talents | 1 | dungeon shop | `FlurboShopRepo` | 5 | 5 / 0 |  |  |
| 5 | 205 | Pendants & Rings | 1 | dungeon shop | `FlurboShopRepo` | 10 | 10 / 0 |  |  |
| 6 | 229 | Pendants & Rings | 1 | dungeon shop | `FlurboShopRepo` | 10 | 0 / Sources/datarow 10 |  |  |
| 7 | 240 | Non-Dungeon Stats | 1 | dungeon passive stats | `DungeonPassiveRepo` | 8 | 8 / 0 |  |  |
| 8 | 264 | Equipment Enhancers | 1 | equipment enhancers | `DungeonEnhancementRepo` | 14 | 14 / 0 | 10 | 6 |
| 9 | 303 | Icons | 1 | dungeon rank icons | dungeon ranks | 6 | 6 / 0 |  |  |

### Arcade

12,927 bytes; last edited 2026-09-24 by Eleven; linked from 78 articles.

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
| 14 | 172 | Obol Fragmenting | 1 | Obol Fragmenting | `EquipmentSetMemberRepo` | 5 | 5 / 0 | 3 | 2 |
| 15 | 248 | Boss & Unique Obols | 4 | Boss & Unique Obols |  | 0 | 0 / 0 |  |  |
| 16 | 272 | Hyper Obols | 4 | Hyper Obols |  | 0 | 0 / 0 |  |  |
| 17 | 298 | Obols by Shape | 3 | Obols by Shape | store: ExtraSourceData | 72 | 0 / Sources/datarow 72 |  |  |

### Events/Anniversary/2025

10,592 bytes; last edited 2026-09-29 by BigCoight; linked from 1 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 20 | Wheel Spin Prizes | 1 | Wheel Spin Prizes | `SlabItemOrderRepo` | 7 | 7 / 0 | 5 | 1 |
| 1 | 42 |  | 1 |  | `ItemSourceRepo` | 42 | 42 / 0 | 41 | 3 |
| 2 | 130 |  | 3 |  | store: ExtraSourceData | 44 | 0 / Sources/datarow 44 |  |  |

### Colosseum/Whimsical

6,273 bytes; last edited 2025-08-28 by Drakedragon; linked from 8 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 |  | 4 | colosseum banner |  | 1 | 1 / 0 |  |  |
| 1 | 11 | Waves | 1 | colosseum waves | `ColosseumRepo` | 51 | 0 / Colosseumwave/row 50, Colosseumwave/row2 1 |  |  |
| 2 | 67 | Point Thresholds | 1 | point thresholds | `ColosseumRepo` | 8 | 8 / 0 |  |  |
| 3 | 88 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 9 | 0 / DropTable/coin 1, DropTable 8 |  |  |
| 4 | 103 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 9 | 0 / DropTable/coin 1, DropTable 7, DropTable/append 1 |  |  |
| 5 | 119 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 9 | 0 / DropTable/coin 1, DropTable 7, DropTable/append 1 |  |  |

### Construction

23,218 bytes; last edited 2026-09-28 by BigCoight; linked from 82 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 46 | Refinery | 3 | Refinery | store: ExtraSourceData | 6 | 0 / Refinery/row 6 |  |  |
| 1 | 58 | Powering up | 1 | refinery power ranks | the game's formula (a derived table) | 20 | 20 / 0 |  |  |
| 2 | 134 | Basic Cogs | 1 | cogs | cogs | 11 | 11 / 0 |  |  |
| 3 | 214 | Jewel Cogs | 1 | cogs | cogs | 6 | 6 / 0 |  |  |
| 4 | 241 | Boost Cogs | 1 | cogs | cogs | 9 | 9 / 0 |  |  |
| 5 | 314 | Boost Cogs | 1 | cogs | cogs | 5 | 5 / 0 |  |  |
| 6 | 348 | Zen Cogs | 1 | cogs | cogs | 3 | 3 / 0 |  |  |
| 7 | 376 | Flags | 1 | flag requirements | `ConstructionFlagRequirementRepo` | 8 | 8 / 0 |  |  |
| 8 | 396 | Flags | 1 | flag requirements | `ConstructionFlagRequirementRepo` | 12 | 12 / 0 |  |  |
| 9 | 527 | Trimmed Construction Slots | 2 | construction slot sources from every system |  | 5 | 5 / 0 |  |  |
| 10 | 543 | Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |

### Events/Anniversary/2024

9,042 bytes; last edited 2026-09-29 by BigCoight; linked from 1 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 9 |  | 1 |  | `ItemSourceRepo` | 42 | 42 / 0 | 39 | 5 |
| 1 | 96 |  | 3 |  | store: ExtraSourceData | 44 | 0 / Sources/datarow 44 |  |  |

### Quests/dialogue

51,760 bytes; last edited 2020-11-18 by imported>Bluejello; linked from 0 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 12 | Scripticus | 1 | quest dialogue | `QuestNameRepo` | 11 | 11 / 0 | 9 | 2 |
| 1 | 110 | Glumlee | 1 | Glumlee | `StatBonusRepo` | 4 | 4 / 0 | 4 | 2 |
| 2 | 166 | Woodsman | 1 | quest dialogue | `QuestNameRepo` | 3 | 3 / 0 | 3 | 0 |
| 3 | 200 | Picnic Stowaway | 1 | Picnic Stowaway | `SlabItemOrderRepo` | 8 | 8 / 0 | 6 | 2 |
| 4 | 275 | Typhoon | 1 | quest dialogue | `QuestNameRepo` | 1 | 1 / 0 | 1 | 0 |
| 5 | 294 | Mr Pigibank | 1 | quest dialogue | `QuestNameRepo` | 1 | 1 / 0 | 2 | 0 |
| 6 | 329 | Town Marble | 1 | quest dialogue | `QuestNameRepo` | 1 | 1 / 0 | 1 | 0 |
| 7 | 347 | Hamish | 1 | Hamish | `SlabItemOrderRepo` | 3 | 3 / 0 | 4 | 1 |
| 8 | 380 | Promotheus | 1 | Promotheus | `MonsterDropRepo` | 4 | 4 / 0 | 3 | 1 |
| 9 | 436 | Krunk | 1 | quest dialogue | `QuestNameRepo` | 4 | 4 / 0 | 3 | 1 |
| 10 | 474 | Mutton | 1 | quest dialogue | `QuestNameRepo` | 4 | 4 / 0 | 4 | 0 |
| 11 | 513 | Builder Bird | 1 | quest dialogue | `QuestNameRepo` | 1 | 1 / 0 | 1 | 0 |
| 12 | 528 | Stiltzcho | 1 | quest dialogue | `QuestNameRepo` | 3 | 3 / 0 | 3 | 0 |
| 13 | 575 | Funguy | 1 | quest dialogue | `QuestNameRepo` | 5 | 5 / 0 | 4 | 1 |
| 14 | 618 | Tiki Chief | 1 | Tiki Chief | `GamingSnailRankRepo` | 4 | 4 / 0 | 3 | 2 |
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

### Divinity

23,658 bytes; last edited 2026-09-28 by BigCoight; linked from 40 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 21 | The Process | 4 | divine summoning images |  | 2 | 2 / 0 |  |  |
| 1 | 31 | Sacrifice Costs | 1 | sacrifice costs | the game's formula (a derived table) | 51 | 51 / 0 |  |  |
| 2 | 151 | Styles | 1 | Styles | `DivinityStyleRepo` | 8 | 8 / 0 | 8 | 0 |
| 3 | 181 | The Divines | 1 | divines | `GodInfoRepo` | 11 | 1 / Divines/row 10 |  |  |
| 4 | 206 | The Divines | 1 | divines | `GodInfoRepo` | 1 | 0 / Sources/datarow 1 |  |  |
| 5 | 215 | Kattlekruk Bonus Bubble Info | 2 | Kattlekruk bubble sources |  | 10 | 10 / 0 |  |  |
| 6 | 240 | Divinity Bonuses | 4 | Divinity Bonuses |  | 0 | 0 / 0 |  |  |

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

### The Rift

12,431 bytes; last edited 2026-09-28 by BigCoight; linked from 41 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 13 | Rift Challenges | 1 | rift challenges | `RiftMonsterRepo` | 66 | 66 / 0 | 28 | 38 |
| 1 | 175 | Rift Bonuses | 1 | rift bonuses | `RiftBonusRepo` | 12 | 12 / 0 | 12 | 0 |

### Guilds

9,645 bytes; last edited 2025-04-08 by Kiokurashi; linked from 9 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 10 | Guild Bonuses | 3 | Guild Bonuses | store: ExtraSourceData | 19 | 0 / Guildbonuses/row 18, Sources/datarow 1 |  |  |
| 1 | 33 | Daily Guild Tasks | 1 | Daily Guild Tasks | `GuildTaskRepo` | 13 | 0 / Guildtasks/row 13 | 13 | 0 |
| 2 | 50 | Weekly Guild Tasks | 1 | Weekly Guild Tasks | `GuildTaskRepo` | 7 | 0 / Guildtasks/row 7 | 7 | 0 |
| 3 | 62 | Guild Giftboxes | 1 | guild giftboxes | guild giftboxes | 20 | 20 / 0 |  |  |
| 4 | 104 | Guild Giftboxes | 1 | guild giftboxes | guild giftboxes | 18 | 0 / Sources/datarow 18 |  |  |
| 5 | 125 | Guild Ranks & Icons | None | Guild Ranks & Icons |  | 6 | 6 / 0 |  |  |

### Killroy's Slaughterhouse

17,460 bytes; last edited 2026-08-26 by M8theone; linked from 31 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 13 |  | 3 |  | store: ExtraSourceData | 5 | 0 / Sources/datarow 5 |  |  |
| 1 | 22 | Skull Shop | 1 | skull shop | `SkullShopRepo` | 4 | 4 / 0 |  |  |
| 2 | 58 | Room Upgrades | 1 | room upgrades | Killroy room upgrades | 6 | 6 / 0 |  |  |
| 3 | 94 | Killroy Prime | 1 | Killroy Prime | the game's formula (a derived table) | 51 | 51 / 0 |  |  |
| 4 | 203 | Killroy Prime | 3 | Killroy Prime | store: ExtraSourceData | 11 | 0 / Sources/datarow 11 |  |  |

### Drop Rate

14,046 bytes; last edited 2026-09-27 by BigCoight; linked from 2 articles.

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

### Alchemy

21,193 bytes; last edited 2026-09-29 by BigCoight; linked from 139 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 71 | Liquids | 3 | Liquids | store: ExtraSourceData | 1 | 0 / Sources/datarow 1 |  |  |
| 1 | 73 | Liquids | 3 | Liquids | store: ExtraSourceData | 1 | 0 / Sources/datarow 1 |  |  |
| 2 | 75 | Liquids | 3 | Liquids | store: ExtraSourceData | 1 | 0 / Sources/datarow 1 |  |  |
| 3 | 77 | Liquids | 3 | Liquids | store: ExtraSourceData | 1 | 0 / Sources/datarow 1 |  |  |
| 4 | 90 | Liquid Shop | 1 | Liquid Shop stock | `BubbleRepo` | 44 | 0 / Sources/datarow 44 |  |  |
| 5 | 224 | Level up Gift Rewards | 3 | Level up Gift Rewards | store: ExtraSourceData | 26 | 0 / Sources/datarow 26 |  |  |
| 6 | 252 | Alchemy Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |

### Smithing

14,811 bytes; last edited 2026-09-28 by BigCoight; linked from 514 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 18 | Crafting | 4 | navigation |  | 7 | 7 / 0 |  |  |
| 1 | 52 | Crafting | 4 | navigation |  | 0 | 0 / 0 |  |  |
| 2 | 81 | Anvil Production | 3 | Anvil Production |  | 1 | 1 / 0 |  |  |
| 3 | 92 | Anvil Production | 3 | Anvil Production | store: ExtraSourceData | 11 | 0 / Sources/datarow 11 |  |  |
| 4 | 117 | Anvil Points | 1 | anvil points | `AnvilPointCostRepo` | 26 | 26 / 0 |  |  |
| 5 | 174 | Anvil Points | 1 | anvil points | `AnvilPointCostRepo` | 26 | 0 / Usedin/datarow 26 |  |  |
| 6 | 203 | The Forge | 3 | The Forge | store: UsedinExtraData | 10 | 0 / Usedin/datarow 10 |  |  |
| 7 | 214 | Smithing Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |
| 8 | 220 | Skill Mastery | None | Skill Mastery |  | 1 | 1 / 0 |  |  |

### Dungeons/Crypt of Snakenhotep

13,312 bytes; last edited 2025-02-24 by Matheod; linked from 21 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 19 | Set 1 Rooms | 1 | dungeon rooms | `DungeonRoomRepo` | 22 | 22 / 0 | 28 | 1 |
| 1 | 69 | Set 2 Rooms | 1 | dungeon rooms | `DungeonRoomRepo` | 10 | 10 / 0 | 16 | 0 |
| 2 | 95 | Set 3 Rooms | 1 | dungeon rooms | `DungeonRoomRepo` | 8 | 8 / 0 | 13 | 0 |
| 3 | 119 | Enemies | 1 | dungeon enemies | `DungeonEnemyRepo` | 15 | 0 / DungeonEnemy 15 | 6 | 9 |
| 4 | 138 | Bosses | 1 | dungeon enemies | `DungeonEnemyRepo` | 3 | 0 / DungeonEnemy 3 |  |  |
| 5 | 145 | Bosses | 1 | boss dialogue | `DialogueLineRepo` | 9 | 9 / 0 | 9 | 0 |
| 6 | 172 | Dungeon NPC | 3 | Dungeon NPC | store: ExtraSourceData | 6 | 0 / Sources/datarow 6 |  |  |

### Events/Spring Splendor

7,894 bytes; last edited 2025-02-12 by Kiokurashi; linked from 18 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 10 |  | 1 |  | `ItemSourceRepo` | 34 | 34 / 0 | 34 | 3 |
| 1 | 82 |  | 3 |  | store: ExtraSourceData | 35 | 0 / Sources/datarow 35 |  |  |

### Events/Valenslimes Day/2025

8,527 bytes; last edited 2026-09-29 by BigCoight; linked from 2 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 11 | Wheel Spin Prizes | 1 | Wheel Spin Prizes | `SlabItemOrderRepo` | 7 | 7 / 0 | 5 | 1 |
| 1 | 31 |  | 1 |  | `EventShopUpgradeRepo` | 4 | 4 / 0 | 3 | 1 |
| 2 | 46 |  | 1 |  | `SlabItemOrderRepo` | 25 | 25 / 0 | 23 | 2 |
| 3 | 108 |  | 3 |  | store: ExtraSourceData | 29 | 0 / Sources/datarow 29 |  |  |

### Massive Troll

7,216 bytes; last edited 2025-11-23 by Eleven; linked from 55 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 35 | Tactics | 1 | boss dialogue | `DialogueLineRepo` | 10 | 10 / 0 | 6 | 4 |
| 1 | 58 | Tactics | 1 | boss dialogue | `DialogueLineRepo` | 11 | 11 / 0 | 11 | 0 |
| 2 | 84 | Tactics | 1 | boss dialogue | `DialogueLineRepo` | 9 | 9 / 0 | 7 | 2 |
| 3 | 105 | Tactics | 1 | boss dialogue | `DialogueLineRepo` | 3 | 3 / 0 | 3 | 0 |
| 4 | 114 | Tactics | 1 | boss dialogue | `DialogueLineRepo` | 2 | 2 / 0 | 2 | 0 |
| 5 | 121 | Tactics | 1 | boss dialogue | `DialogueLineRepo` | 4 | 4 / 0 | 1 | 3 |
| 6 | 138 | Drops | 3 | Drops | store: NormalDropTables | 8 | 1 / DropTable/coin 1, DropTable/card 1, DropTable 2, DropTable/append 3 |  |  |
| 7 | 149 | Drops | 3 | Drops | store: NormalDropTables | 8 | 1 / DropTable/coin 1, DropTable/card 1, DropTable 2, DropTable/append 3 |  |  |
| 8 | 160 | Drops | 3 | Drops | store: ExtraSourceData, NormalDropTables | 10 | 0 / DropTable/coin 1, DropTable/card 1, DropTable 4, DropTable/append 3, Sources/datarow 1 |  |  |

### Colosseum/Molten

4,886 bytes; last edited 2025-11-26 by Eleven; linked from 10 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 |  | 4 | colosseum banner |  | 1 | 1 / 0 |  |  |
| 1 | 11 | Waves | 1 | colosseum waves | `ColosseumRepo` | 26 | 0 / Colosseumwave/row 25, Colosseumwave/row2 1 |  |  |
| 2 | 42 | Point Thresholds | 1 | point thresholds | `ColosseumRepo` | 8 | 8 / 0 |  |  |
| 3 | 63 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 9 | 0 / DropTable/coin 1, DropTable 7, DropTable/append 1 |  |  |
| 4 | 78 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 10 | 0 / DropTable/coin 1, DropTable 8, DropTable/append 1 |  |  |
| 5 | 95 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 9 | 0 / DropTable/coin 1, DropTable 7, DropTable/append 1 |  |  |

### Eternal Card Pack

8,449 bytes; last edited 2026-09-12 by BigCoight; linked from 53 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 3 | First 3 cards | 1 | card pack odds | `CardPackRepo` | 49 | 49 / 0 |  |  |
| 1 | 208 | Last Card (Boss Roll) | 1 | card pack odds | `CardPackRepo` | 13 | 0 / Row 13 |  |  |

### Events/Summer Break/2025

6,057 bytes; last edited 2026-09-29 by BigCoight; linked from 1 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 9 |  | 1 |  | `EventShopUpgradeRepo` | 4 | 4 / 0 | 4 | 0 |
| 1 | 23 |  | 1 |  | `EventShopUpgradeRepo` | 4 | 4 / 0 | 4 | 0 |
| 2 | 42 |  | 1 |  | `ItemSourceRepo` | 35 | 35 / 0 | 36 | 2 |
| 3 | 126 |  | 1 |  | `SlabItemOrderRepo` | 19 | 19 / 0 | 17 | 0 |

### Events/Summer Break

7,313 bytes; last edited 2026-09-29 by BigCoight; linked from 58 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 | Editions | 2 | dig locations by date |  | 5 | 5 / 0 |  |  |
| 1 | 18 | Editions | 3 | Editions | store: ExtraSourceData | 52 | 0 / Sources/datarow 52 |  |  |

### Worship

11,122 bytes; last edited 2026-09-29 by Eleven; linked from 61 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 27 | Totems | 1 | worship totems | `WorshipRepo` | 8 | 0 / Shrine/row 8 |  |  |
| 1 | 37 | Totems | 3 | Totems | store: ExtraSourceData | 8 | 0 / Sources/datarow 8 |  |  |
| 2 | 49 | Towers | 1 | Towers | `ConstructionBuildingRepo` | 9 | 0 / Tower/row 9 | 9 | 0 |
| 3 | 66 | Enemy Rank | 1 | worship enemies | `WorshipWaveRepo` | 17 | 17 / 0 |  |  |
| 4 | 106 | Enemy Size | 1 | worship enemies | `WorshipWaveRepo` | 4 | 4 / 0 |  |  |
| 5 | 134 | Enemy Color | 1 | worship enemies | `WorshipWaveRepo` | 6 | 6 / 0 |  |  |
| 6 | 158 | Class Usefulness | 2 | class advice |  | 3 | 3 / 0 |  |  |
| 7 | 199 | Worship Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |

### Colosseum/Sandstone

4,775 bytes; last edited 2025-08-28 by Drakedragon; linked from 13 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 |  | 4 | colosseum banner |  | 1 | 1 / 0 |  |  |
| 1 | 11 | Waves | 1 | colosseum waves | `ColosseumRepo` | 16 | 0 / Colosseumwave/row 16 |  |  |
| 2 | 32 | Point Thresholds | 1 | point thresholds | `ColosseumRepo` | 8 | 8 / 0 |  |  |
| 3 | 53 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 10 | 0 / DropTable/coin 1, DropTable 9 |  |  |
| 4 | 69 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 12 | 0 / DropTable/coin 1, DropTable 11 |  |  |
| 5 | 88 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 9 | 0 / DropTable/coin 1, DropTable 8 |  |  |

### Colosseum/Dewdrop

4,649 bytes; last edited 2025-08-28 by Drakedragon; linked from 12 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 |  | 4 | colosseum banner |  | 1 | 1 / 0 |  |  |
| 1 | 10 | Waves | 1 | colosseum waves | `ColosseumRepo` | 16 | 0 / Colosseumwave/row 16 |  |  |
| 2 | 31 | Point Thresholds | 1 | point thresholds | `ColosseumRepo` | 8 | 8 / 0 |  |  |
| 3 | 52 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 8 | 0 / DropTable/coin 1, DropTable 7 |  |  |
| 4 | 66 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 11 | 0 / DropTable/coin 1, DropTable 10 |  |  |
| 5 | 83 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 10 | 0 / DropTable/coin 1, DropTable 9 |  |  |

### Events/Summer Break/2024

5,480 bytes; last edited 2026-09-29 by BigCoight; linked from 1 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 10 |  | 1 |  | `EventShopUpgradeRepo` | 4 | 4 / 0 | 4 | 0 |
| 1 | 25 |  | 1 |  | `ItemSourceRepo` | 30 | 30 / 0 | 33 | 0 |
| 2 | 107 |  | 1 |  | `SlabItemOrderRepo` | 19 | 19 / 0 | 17 | 0 |

### Star Signs

9,860 bytes; last edited 2026-09-29 by BigCoight; linked from 40 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 9 |  | 3 |  | store: ExtraSourceData | 3 | 2 / Sources/datarow 1 |  |  |
| 1 | 17 |  | None |  |  | 2 | 2 / 0 |  |  |
| 2 | 24 |  | None |  |  | 2 | 2 / 0 |  |  |
| 3 | 40 | Constellations | 1 | constellations | `ConstellationRepo` | 50 | 1 / Constellations/row 49 |  |  |

### Trapping

11,868 bytes; last edited 2026-09-28 by BigCoight; linked from 76 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 56 | Pen Pals Minigame | 1 | pen pals minigame | minigames | 9 | 9 / 0 |  |  |
| 1 | 94 | Critters | 3 | Critters | store: ExtraSourceData | 11 | 0 / Critters/row 11 |  |  |
| 2 | 113 | Trap Box Efficiency | 1 | trap boxes | `TrapBoxRepo` | 32 | 0 / Traps/row 32 |  |  |
| 3 | 150 | Trapping Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |

### Coins

9,003 bytes; last edited 2026-03-24 by Acecow; linked from 153 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 54 | Money Bonuses | 2 | money bonuses from every system |  | 43 | 43 / 0 |  |  |
| 1 | 147 | Money Bonuses | 1 | drop-rate multiplier | the game's formula (a derived table) | 9 | 9 / 0 |  |  |

### Colosseum/Chillsnap

4,786 bytes; last edited 2025-08-28 by Drakedragon; linked from 15 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 |  | 4 | colosseum banner |  | 1 | 1 / 0 |  |  |
| 1 | 12 | Waves | 1 | colosseum waves | `ColosseumRepo` | 16 | 0 / Colosseumwave/row 16 |  |  |
| 2 | 33 | Point Thresholds | 1 | point thresholds | `ColosseumRepo` | 8 | 8 / 0 |  |  |
| 3 | 54 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 10 | 0 / DropTable/coin 1, DropTable 9 |  |  |
| 4 | 70 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 9 | 0 / DropTable/coin 1, DropTable 8 |  |  |
| 5 | 86 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 9 | 0 / DropTable/coin 1, DropTable 8 |  |  |

### Arcane Cultist

5,177 bytes; last edited 2026-09-29 by BigCoight; linked from 138 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 24 | Leveling Up Arcane Crystal's Bonus | 1 | arcane crystal bonus by kills | the game's formula (a derived table) | 50 | 50 / 0 |  |  |

### Colosseum/Astro

4,409 bytes; last edited 2025-08-28 by Drakedragon; linked from 12 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 |  | 4 | colosseum banner |  | 1 | 1 / 0 |  |  |
| 1 | 11 | Waves | 1 | colosseum waves | `ColosseumRepo` | 16 | 0 / Colosseumwave/row 16 |  |  |
| 2 | 32 | Point Thresholds | 1 | point thresholds | `ColosseumRepo` | 8 | 8 / 0 |  |  |
| 3 | 53 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 9 | 0 / DropTable/coin 1, DropTable 8 |  |  |
| 4 | 68 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 10 | 0 / DropTable/coin 1, DropTable 9 |  |  |
| 5 | 85 | Bronze Chest | 3 | Bronze Chest | store: NormalDropTables | 7 | 0 / DropTable/coin 1, DropTable 6 |  |  |

### Laboratory

15,793 bytes; last edited 2026-09-29 by BigCoight; linked from 91 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 32 | Jewels | 1 | Jewels | `LabJewelRepo` | 26 | 5 / LabTableRow 21 | 24 | 0 |
| 1 | 74 | Nanochips | 1 | Nanochips | `LabChipRepo` | 22 | 0 / LabTableRow 22 | 22 | 0 |
| 2 | 106 | Lab Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |

### Galaxy Card Pack

6,355 bytes; last edited 2026-09-12 by BigCoight; linked from 47 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 3 | First 3 cards | 1 | card pack odds | `CardPackRepo` | 40 | 40 / 0 |  |  |
| 1 | 131 | Last Card (Boss Roll) | 1 | card pack odds | `CardPackRepo` | 8 | 0 / Row 8 |  |  |

### Kattlekruk

4,540 bytes; last edited 2025-06-08 by SplatPixel9; linked from 45 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 38 | Drops | 3 | Drops | store: NormalDropTables | 10 | 1 / DropTable/coin 1, DropTable 4, DropTable/card 1, DropTable/append 3 |  |  |
| 1 | 51 | Drops | 3 | Drops | store: NormalDropTables | 11 | 1 / DropTable/coin 1, DropTable 5, DropTable/card 1, DropTable/append 3 |  |  |
| 2 | 65 | Drops | 3 | Drops | store: ExtraSourceData, NormalDropTables | 11 | 0 / DropTable/coin 1, DropTable 7, DropTable/card 1, DropTable/append 1, Sources/datarow 1 |  |  |
| 3 | 78 | Drops | 1 | NPC dialogue | `NpcRepo` | 16 | 0 / Dialogue/row 16 |  |  |

### Events/Giftmas/2025

7,313 bytes; last edited 2026-09-29 by BigCoight; linked from 1 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 26 | Dig Locations | 2 | dig locations by date |  | 20 | 20 / 0 |  |  |
| 1 | 73 | Dig Locations | 3 | Dig Locations | store: ExtraSourceData | 27 | 0 / Sources/datarow 27 |  |  |

### Random Events

5,360 bytes; last edited 2026-03-22 by Hanakocz; linked from 48 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 12 | Possible Events | 1 | Possible Events | `SlabItemOrderRepo` | 5 | 5 / 0 | 8 | 0 |
| 1 | 38 | Additional Rewards | 1 | Additional Rewards | `ItemSourceRepo` | 13 | 13 / 0 | 12 | 2 |
| 2 | 74 | Additional Rewards | 3 | Additional Rewards | store: ExtraSourceData | 28 | 0 / Sources/datarow 28 |  |  |

### Events/Shop

8,448 bytes; last edited 2026-08-19 by Dancy29; linked from 12 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 3 |  | 1 |  | `EventShopUpgradeRepo` | 45 | 45 / 0 | 44 | 1 |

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

### Smolderin Card Pack

5,345 bytes; last edited 2026-09-12 by BigCoight; linked from 43 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 3 | First 3 cards | 1 | card pack odds | `CardPackRepo` | 32 | 32 / 0 |  |  |
| 1 | 107 | Last Card (Boss Roll) | 1 | card pack odds | `CardPackRepo` | 11 | 0 / Row 11 |  |  |

### Gold Pocketwatch/Applications

5,003 bytes; last edited 2026-03-30 by Acecow; linked from 0 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 2 |  | 2 | what the pocketwatch resets |  | 41 | 41 / 0 |  |  |

### Coral Reef

4,976 bytes; last edited 2026-09-29 by BigCoight; linked from 12 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 11 | Corals | 1 | reef level unlocks | `TomeEpilogueBonusRepo` | 4 | 4 / 0 |  |  |
| 1 | 19 | Corals | 1 | corals | `CoralReefUpgradeRepo` | 12 | 12 / 0 |  |  |
| 2 | 51 | Corals | 1 | reef level unlocks | `TomeEpilogueBonusRepo` | 10 | 10 / 0 | 3 | 7 |
| 3 | 82 | Bonuses | 2 | coral bonuses from every system |  | 14 | 14 / 0 |  |  |

### Ancient Card Pack

5,800 bytes; last edited 2026-09-12 by BigCoight; linked from 41 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 3 |  | 1 | card pack odds | `CardPackRepo` | 38 | 38 / 0 |  |  |

### The Tome

7,430 bytes; last edited 2026-09-04 by BigCoight; linked from 9 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 11 | Tome Bonuses | 1 | tome bonuses | `TomeBonusRepo` | 23 | 23 / 0 |  |  |
| 1 | 165 | Current Leaderboard % Thresholds | 2 | leaderboard thresholds by date |  | 14 | 14 / 0 |  |  |

### Dungeon Card Pack

5,044 bytes; last edited 2026-09-12 by BigCoight; linked from 30 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 3 | First 2 cards | 1 | card pack odds | `CardPackRepo` | 13 | 0 / Row 13 |  |  |
| 1 | 12 | Last Card (Special Roll) | 1 | card pack odds | `CardPackRepo` | 23 | 23 / 0 |  |  |

### Emperor

3,059 bytes; last edited 2026-01-26 by Acecow; linked from 44 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 29 | Drops | 1 | boss dialogue | `DialogueLineRepo` | 10 | 0 / DropTable/coin 1, DropTable 5, DropTable/card 1, DropTable/append 3 |  |  |
| 1 | 42 | Drops | 1 | boss dialogue | `DialogueLineRepo` | 5 | 5 / 0 |  |  |
| 2 | 55 | Drops | 1 | boss dialogue | `DialogueLineRepo` | 2 | 2 / 0 |  |  |
| 3 | 62 | Drops | 1 | boss dialogue | `DialogueLineRepo` | 19 | 19 / 0 | 7 | 12 |

### Dungeons/Glacial Basement

5,037 bytes; last edited 2023-02-27 by Wekhter; linked from 9 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 15 | Jobs | 1 | dungeon jobs | `DungeonJobRepo` | 18 | 18 / 0 | 18 | 2 |
| 1 | 55 | Jobs | 1 | dungeon jobs | `DungeonJobRepo` | 6 | 6 / 0 |  |  |
| 2 | 73 | Enemies | 1 | dungeon enemies | `DungeonEnemyRepo` | 6 | 0 / DungeonEnemy 6 | 2 | 4 |
| 3 | 82 | Bosses | 1 | dungeon enemies | `DungeonEnemyRepo` | 3 | 0 / DungeonEnemy 3 |  |  |

### Dungeons/Grandfrog's Gazebo

6,244 bytes; last edited 2025-02-12 by Kiokurashi; linked from 18 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 17 | Summoning Info | 1 | gazebo summoning | dungeon summoning | 8 | 8 / 0 |  |  |
| 1 | 38 | Summoning Info | 1 | gazebo summoning | dungeon summoning | 4 | 4 / 0 |  |  |
| 2 | 64 | Summoning Info | 1 | gazebo summoning | dungeon summoning | 5 | 5 / 0 |  |  |
| 3 | 81 | Enemies | 1 | dungeon enemies | `DungeonEnemyRepo` | 8 | 0 / DungeonEnemy 8 | 5 | 3 |
| 4 | 93 | Bosses | 1 | dungeon enemies | `DungeonEnemyRepo` | 4 | 0 / DungeonEnemy 4 |  |  |
| 5 | 99 | Bosses | 1 | boss dialogue | `DialogueLineRepo` | 4 | 4 / 0 | 4 | 0 |

### Events/Giftmas/2021

3,751 bytes; last edited 2026-09-29 by BigCoight; linked from 1 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 11 |  | 1 |  | `ItemSourceRepo` | 6 | 6 / 0 | 14 | 0 |
| 1 | 40 |  | 1 |  | `SlabItemOrderRepo` | 10 | 10 / 0 | 8 | 0 |
| 2 | 73 |  | 3 |  | store: ExtraSourceData | 17 | 0 / Sources/datarow 17 |  |  |

### Newbie Card Pack

4,980 bytes; last edited 2026-09-12 by BigCoight; linked from 38 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 3 |  | 1 | card pack odds | `CardPackRepo` | 33 | 33 / 0 |  |  |

### Events/Summer Break/2023

2,628 bytes; last edited 2026-09-29 by BigCoight; linked from 1 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 11 |  | 1 |  | `ItemSourceRepo` | 29 | 29 / 0 | 32 | 0 |
| 1 | 73 |  | 1 |  | `MonsterDropRepo` | 3 | 3 / 0 | 2 | 0 |

### Keychains

1,607 bytes; last edited 2026-09-13 by BigCoight; linked from 50 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 3 | Base Keychain Stats | 1 | keychains | `KeychainBonusRepo` | 3 | 3 / 0 |  |  |
| 1 | 18 | Misc 2 Rolling | 1 | Misc 2 Rolling | `StatBonusRepo` | 10 | 10 / 0 | 5 | 5 |
| 2 | 45 | Misc 2 Rolling | 1 | keychains | `KeychainBonusRepo` | 9 | 9 / 0 |  |  |
| 3 | 70 | Misc 2 Rolling | 1 | keychains | `KeychainBonusRepo` | 10 | 10 / 0 |  |  |

### Mr Minehead's Depth Charge

5,571 bytes; last edited 2026-09-29 by BigCoight; linked from 3 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 10 | Opponents & Bonuses | 1 | Minehead opponents | `MineheadOpponentRepo` | 32 | 0 / Minehead/row 32 | 31 | 0 |

### Events/Falloween

3,847 bytes; last edited 2026-09-29 by BigCoight; linked from 31 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 | Editions | 2 | dig locations by date |  | 2 | 2 / 0 |  |  |
| 1 | 12 | Editions | 3 | Editions | store: ExtraSourceData | 28 | 0 / Sources/datarow 28 |  |  |

### Classes

27,336 bytes; last edited 2026-09-03 by Eleven; linked from 28 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 11 | Family Bonuses | 1 | family bonuses | `GameClassRepo` | 21 | 21 / 0 | 17 | 4 |
| 1 | 65 | Beginner | 4 | class descriptions laid out by stage |  | 1 | 1 / 0 |  |  |
| 2 | 82 | Warrior | 4 | class descriptions laid out by stage |  | 1 | 1 / 0 |  |  |
| 3 | 97 | Warrior > Barbarian family tree | 4 | class descriptions laid out by stage |  | 3 | 3 / 0 |  |  |
| 4 | 125 | Warrior > Squire Family tree | 4 | class descriptions laid out by stage |  | 3 | 3 / 0 |  |  |
| 5 | 153 | Archer | 4 | class descriptions laid out by stage |  | 6 | 6 / 0 |  |  |
| 6 | 205 | Mage | 4 | class descriptions laid out by stage |  | 6 | 6 / 0 |  |  |
| 7 | 259 | Secret Class | 4 | class descriptions laid out by stage |  | 3 | 3 / 0 |  |  |
| 8 | 301 | Class Paths | 1 | class paths | `GameClassRepo` | 7 | 7 / 0 |  |  |
| 9 | 329 | Datamined Classes (Spoilers!) | 1 | class paths | `GameClassRepo` | 1 | 1 / 0 | 1 | 0 |

### Fishing

10,126 bytes; last edited 2026-09-28 by BigCoight; linked from 95 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 36 | Efficiency | 1 | fish | `FishPoolRepo` | 13 | 13 / 0 |  |  |
| 1 | 69 | Drops | 3 | Drops | store: NormalDropTables | 14 | 0 / DropTable/card 13, Skillingbonus 1 |  |  |
| 2 | 87 | Drops | 3 | Drops |  | 1 | 1 / 0 |  |  |
| 3 | 102 | Drops | 3 | Drops |  | 1 | 1 / 0 |  |  |

### Events/Falloween/2023

2,566 bytes; last edited 2026-09-29 by BigCoight; linked from 1 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 11 |  | 1 |  | `SlabItemOrderRepo` | 27 | 27 / 0 | 27 | 1 |

### Forging

3,442 bytes; last edited 2026-01-03 by Badgehunter; linked from 30 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 8 |  | 1 | forge upgrades | `ForgeUpgradeRepo` | 6 | 6 / 0 |  |  |
| 1 | 28 | Forge Times | 3 | Forge Times | store: ExtraSourceData | 12 | 0 / Skilling/smithingrow 12 |  |  |
| 2 | 46 | Forge Cards | 3 | Forge Cards | store: ExtraSourceData | 2 | 0 / Sources/datarow 2 |  |  |
| 3 | 51 | Oil | 1 | oils | `ItemRepo` | 7 | 7 / 0 | 7 | 0 |
| 4 | 69 | Forge Bonuses | 4 | Forge Bonuses |  | 0 | 0 / 0 |  |  |

### Weekly Battles

5,054 bytes; last edited 2026-09-29 by BigCoight; linked from 15 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 59 | Weekly Bosses | 1 | weekly bosses | `WeeklyBossRepo` | 1 | 1 / 0 |  |  |
| 1 | 82 | Shop Rewards | 1 | weekly shop | `WeeklyShopRepo` | 13 | 0 / UI/row 13 |  |  |
| 2 | 97 | Shop Rewards | 1 | weekly shop | `WeeklyShopRepo` | 9 | 9 / 0 |  |  |
| 3 | 121 | Shop Rewards | 1 | weekly shop | `WeeklyShopRepo` | 4 | 0 / Sources/datarow 4 |  |  |

### Choppin

4,396 bytes; last edited 2026-09-28 by BigCoight; linked from 159 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 21 | Trees | 1 | trees | skilling resource nodes | 6 | 6 / 0 |  |  |
| 1 | 36 | Trees | 1 | trees | skilling resource nodes | 17 | 0 / Skilling/row 17 |  |  |
| 2 | 57 | Tools | 3 | Tools |  | 1 | 1 / 0 |  |  |
| 3 | 71 | Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |

### Events/Giftmas/2020

3,718 bytes; last edited 2026-09-29 by BigCoight; linked from 1 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 24 |  | 1 |  | `ItemSourceRepo` | 12 | 12 / 0 | 12 | 0 |
| 1 | 62 |  | 3 |  | store: ExtraSourceData | 13 | 0 / Sources/datarow 13 |  |  |

### Glimbo's Swap Meet

3,982 bytes; last edited 2026-04-05 by Eleven; linked from 1 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 5 |  | 1 |  | `SlabItemOrderRepo` | 22 | 22 / 0 | 23 | 0 |
| 1 | 77 | Glimbo Bonuses | 2 | Glimbo bonus sources |  | 3 | 3 / 0 |  |  |

### 3D Printer

6,760 bytes; last edited 2025-12-30 by Acecow; linked from 7 articles.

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
| 0 | 8 |  | 1 |  | `SlabItemOrderRepo` | 10 | 10 / 0 | 10 | 0 |
| 1 | 33 |  | 4 |  |  | 5 | 5 / 0 |  |  |
| 2 | 46 |  | 3 |  | store: ExtraSourceData | 14 | 0 / Sources/datarow 14 |  |  |

### Post Office/calculator

5,574 bytes; last edited 2025-03-06 by Rpgmakeracevx; linked from 1 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 | Upgrade Tab 1 - Bob's Boxes | 1 | Upgrade Tab 1 - Bob's Boxes | `PostOfficeBoxUpgradeRepo` | 12 | 0 / Boxdata 12 | 12 | 0 |
| 1 | 139 | Upgrade Tab 2 - Charlie's Crates | 1 | Upgrade Tab 2 - Charlie's Crates | `PostOfficeBoxUpgradeRepo` | 12 | 0 / Boxdata 12 | 12 | 0 |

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

### Guild Giftbox

2,983 bytes; last edited 2026-09-12 by BigCoight; linked from 28 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 3 | Guild Giftboxes | 1 | guild giftbox rolls | guild giftboxes | 20 | 20 / 0 |  |  |

### Salt Lick

2,961 bytes; last edited 2025-03-12 by Rpgmakeracevx; linked from 27 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 2 |  | 1 |  | `SlabItemOrderRepo` | 10 | 10 / 0 | 10 | 0 |
| 1 | 27 |  | 3 |  | store: UsedinExtraData | 10 | 0 / Usedin/datarow 10 |  |  |

### Atom Collider

7,332 bytes; last edited 2026-09-24 by Acecow; linked from 15 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 14 |  | 1 |  | `AtomColliderRepo` | 16 | 16 / 0 | 16 | 0 |
| 1 | 21 | Helium Works With | 2 | talents the Helium atom works with |  | 3 | 3 / 0 |  |  |

### Events/Idle Skilling Crossover

3,301 bytes; last edited 2025-02-12 by Kiokurashi; linked from 16 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 12 |  | 1 |  | `ItemSourceRepo` | 10 | 10 / 0 | 10 | 1 |
| 1 | 38 |  | 3 |  | store: ExtraSourceData | 9 | 0 / Sources/datarow 9 |  |  |

### Codex

6,138 bytes; last edited 2026-03-25 by Crimsonfox; linked from 5 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 44 | Family | 1 | family bonuses | `GameClassRepo` | 18 | 18 / 0 | 14 | 4 |

### Events/Anniversary/2026

1,851 bytes; last edited 2026-09-29 by BigCoight; linked from 1 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 24 | Dig Locations | 2 | dig locations by date |  | 18 | 18 / 0 |  |  |

### Events/Easter/2022

2,249 bytes; last edited 2026-09-29 by BigCoight; linked from 1 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 17 |  | 1 |  | `SlabItemOrderRepo` | 12 | 12 / 0 | 12 | 1 |
| 1 | 46 |  | 1 |  | `MonsterDropRepo` | 6 | 6 / 0 | 6 | 0 |
| 2 | 61 |  | 4 |  |  | 2 | 2 / 0 |  |  |

### Journeyman

3,520 bytes; last edited 2026-09-03 by BigCoight; linked from 25 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 28 | It's Your Birthday Droptable | 1 | It's Your Birthday Droptable | `SlabItemOrderRepo` | 9 | 9 / 0 | 10 | 0 |
| 1 | 56 | It's Your Birthday Droptable | 3 | It's Your Birthday Droptable | store: ExtraSourceData | 9 | 0 / Sources/datarow 9 |  |  |

### Set Bonuses

4,171 bytes; last edited 2025-05-31 by Yairzzz; linked from 0 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 5 | The Sets | 1 | The Sets | `SlabItemOrderRepo` | 18 | 18 / 0 | 75 | 0 |

### The Clamworks

3,897 bytes; last edited 2026-09-29 by BigCoight; linked from 7 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 24 | Active play effects | 2 | active-play effects |  | 9 | 9 / 0 |  |  |
| 1 | 79 | Upgrades | 1 | clamworks upgrades | `ClamworksUpgradeRepo` | 9 | 9 / 0 | 9 | 1 |

### Events/Easter/2021

1,959 bytes; last edited 2026-09-29 by BigCoight; linked from 1 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 7 |  | 1 | event data | events (W3) | 1 | 1 / 0 |  |  |
| 1 | 29 |  | 1 |  | `SlabItemOrderRepo` | 11 | 11 / 0 | 11 | 1 |
| 2 | 54 |  | 1 |  | `MonsterDropRepo` | 5 | 5 / 0 | 5 | 0 |
| 3 | 72 |  | 4 |  |  | 2 | 2 / 0 |  |  |

### King Doot

3,375 bytes; last edited 2026-09-30 by BigCoight; linked from 45 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 29 |  | 1 | NPC dialogue | `NpcRepo` | 17 | 0 / Dialogue/row 17 |  |  |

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

2,442 bytes; last edited 2026-01-21 by NineOfStars; linked from 8 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 |  | 4 |  |  | 0 | 0 / 0 |  |  |
| 1 | 10 | Trophies | 1 | gallery trophies and nametags | gallery | 5 | 5 / 0 |  |  |
| 2 | 36 | Trophies | 1 | gallery trophies and nametags | gallery | 3 | 3 / 0 |  |  |
| 3 | 54 | Trophies | 1 | gallery trophies and nametags | gallery | 3 | 3 / 0 |  |  |
| 4 | 75 | Nametags | 1 | gallery trophies and nametags | gallery | 6 | 6 / 0 |  |  |

### Catching

3,462 bytes; last edited 2026-09-28 by BigCoight; linked from 126 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 16 | Bugs | 1 | catching nodes | skilling resource nodes | 14 | 0 / Skilling/row 14 |  |  |
| 1 | 34 | Catching Nets | 3 | Catching Nets |  | 1 | 1 / 0 |  |  |
| 2 | 48 | Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |

### Events/Valenslimes Day

2,271 bytes; last edited 2026-09-29 by BigCoight; linked from 5 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 | Editions | 2 | dig locations by date |  | 4 | 4 / 0 |  |  |
| 1 | 16 | Editions | 3 | Editions | store: ExtraSourceData | 12 | 0 / Sources/datarow 12 |  |  |

### Events/Easter

1,788 bytes; last edited 2026-09-29 by BigCoight; linked from 17 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 | Editions | 2 | dig locations by date |  | 2 | 2 / 0 |  |  |
| 1 | 12 | Editions | 3 | Editions | store: ExtraSourceData | 13 | 0 / Sources/datarow 13 |  |  |

### Summoning

6,360 bytes; last edited 2026-09-29 by BigCoight; linked from 37 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 59 | Summoning Stones Bosses | 1 | Summoning Stones Bosses | `SummoningUpgradeRepo` | 7 | 7 / 0 | 6 | 1 |
| 1 | 96 | Familiars | 1 | Familiars | `SummoningUpgradeRepo` | 8 | 8 / 0 | 7 | 0 |
| 2 | 165 | Summoning Bonuses | 4 | Summoning Bonuses |  | 0 | 0 / 0 |  |  |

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
| 2 | 64 | Character Slot Unlocks | 1 | character slot unlocks | `CharacterSlotRepo` | 3 | 3 / 0 |  |  |
| 3 | 75 | Character Slot Unlocks | 1 | character slot unlocks | `CharacterSlotRepo` | 3 | 3 / 0 |  |  |

### Events/Summer Break/2021

1,830 bytes; last edited 2026-09-29 by BigCoight; linked from 1 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 16 |  | 1 |  | `ItemSourceRepo` | 10 | 10 / 0 | 10 | 0 |
| 1 | 49 |  | 4 |  |  | 2 | 2 / 0 |  |  |
| 2 | 59 |  | 4 |  |  | 3 | 3 / 0 |  |  |
| 3 | 72 |  | 1 |  | `SlabItemOrderRepo` | 4 | 4 / 0 | 4 | 0 |

### Mining

3,665 bytes; last edited 2026-09-28 by BigCoight; linked from 104 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 23 | Ores | 1 | skilling resource nodes | skilling resource nodes | 12 | 0 / Skilling/row 12 |  |  |
| 1 | 39 | Pickaxes | 3 | Pickaxes |  | 1 | 1 / 0 |  |  |
| 2 | 53 | Mining Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |

### Talent Book Library

5,006 bytes; last edited 2026-03-22 by Eleven; linked from 7 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 34 | VIP Bookshelf | 1 | VIP bookshelf | `TalentLibraryVipRepo` | 7 | 7 / 0 | 7 | 0 |
| 1 | 60 | VIP Bookshelf | 2 | VIP membership sources from every system |  | 7 | 7 / 0 |  |  |

### Cards

5,543 bytes; last edited 2026-09-13 by BigCoight; linked from 497 articles.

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

### Events/Valenslimes Day/2021

1,578 bytes; last edited 2026-09-29 by BigCoight; linked from 1 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 6 |  | 1 | event quests | event quests | 2 | 0 / Quest/row 2 |  |  |
| 1 | 12 |  | 1 |  | `SlabItemOrderRepo` | 11 | 11 / 0 | 9 | 1 |

### Pets

3,380 bytes; last edited 2026-09-28 by Eleven; linked from 31 articles; in W1's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 32 | Food Tiers | 1 | pet food tiers | pet food | 5 | 5 / 0 |  |  |
| 1 | 50 | Food Tiers | 1 | pet food tiers | pet food | 4 | 4 / 0 |  |  |
| 2 | 65 | Food Tiers | 1 | pet food tiers | pet food | 4 | 4 / 0 |  |  |

### Twitch Prizes

1,677 bytes; last edited 2025-02-12 by Kiokurashi; linked from 9 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 |  | 1 |  | `ItemSourceRepo` | 7 | 7 / 0 | 5 | 0 |
| 1 | 26 |  | 3 |  | store: ExtraSourceData | 6 | 0 / Sources/datarow 6 |  |  |

### Bubba the Chonky Seal's Arctic Market of Meats

2,239 bytes; last edited 2026-09-29 by BigCoight; linked from 0 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 21 | Megaflesh | 1 | megaflesh | `BubbaUpgradeRepo` | 12 | 12 / 0 |  |  |

### Gold Food Coupon

1,740 bytes; last edited 2026-09-12 by BigCoight; linked from 27 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 3 |  | 1 |  | `SlabItemOrderRepo` | 6 | 6 / 0 | 8 | 0 |
| 1 | 27 |  | 3 |  | store: ExtraSourceData | 6 | 0 / Sources/datarow 6 |  |  |

### Research

13,613 bytes; last edited 2026-09-29 by Eleven; linked from 31 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 18 | Observations | 1 | Observations | `ResearchMagnifierRepo` | 3 | 3 / 0 | 3 | 0 |
| 1 | 39 | The Grid | 1 | The Grid | `ResearchGridBonusRepo` | 9 | 9 / 0 | 8 | 1 |

### Crystal Monster

3,314 bytes; last edited 2025-12-13 by WhallamusDream; linked from 10 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 13 |  | 2 | crystal monster sources from every system |  | 7 | 7 / 0 |  |  |
| 1 | 31 |  | 2 | crystal monster sources from every system |  | 4 | 4 / 0 |  |  |

### Events/Goldrush/2026

1,771 bytes; last edited 2026-09-29 by BigCoight; linked from 1 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 27 | Dig Locations | 2 | dig locations by date |  | 11 | 11 / 0 |  |  |

### Events/Valenslimes Day/2026

2,671 bytes; last edited 2026-09-29 by BigCoight; linked from 1 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 26 | Dig Locations | 2 | dig locations by date |  | 11 | 11 / 0 |  |  |

### Sailing

9,275 bytes; last edited 2026-09-28 by BigCoight; linked from 49 articles; in done in W2's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 14 | Slot Unlock Costs | 1 | slot unlock costs | the game's formula (a derived table) | 2 | 2 / 0 |  |  |
| 1 | 26 | Captains | 1 | captains | `CaptainBonusRepo` | 2 | 2 / 0 |  |  |
| 2 | 46 | Ships | 1 | ship tiers | ship tiers | 1 | 1 / 0 |  |  |
| 3 | 63 | Chests | 1 | chests | sailing chests | 6 | 6 / 0 |  |  |
| 4 | 125 | Sailing Bonuses | 4 | Sailing Bonuses |  | 0 | 0 / 0 |  |  |

### Elemental Sorcerer

1,297 bytes; last edited 2026-09-03 by BigCoight; linked from 14 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 16 | Breakpoints | 1 | talent points by level | the game's formula (a derived table) | 10 | 10 / 0 |  |  |

### Equinox

1,802 bytes; last edited 2026-09-29 by BigCoight; linked from 16 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 24 | Equinox Bar | 1 | equinox bar requirements | equinox bar | 10 | 10 / 0 |  |  |

### Secrets

16,152 bytes; last edited 2026-09-02 by Zoromarimo; linked from 27 articles.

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
| 1 | 14 | Items needed to summon | 1 | Items needed to summon | `SlabItemOrderRepo` | 5 | 5 / 0 | 6 | 0 |

### Its a Girl Celebration

740 bytes; last edited 2025-11-21 by Rpgmakeracevx; linked from 9 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 9 |  | 1 | enemies that drop the item | `DetDropsRepo` | 8 | 0 / Detdrops 8 | 1 | 7 |

### The Caverns/Underground Overgrowth

11,824 bytes; last edited 2026-09-29 by BigCoight; linked from 7 articles; in done in W2's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 24 | Underground Overgrowth | 1 | cavern data | caverns (W2) | 6 | 6 / 0 |  |  |
| 1 | 44 | Underground Overgrowth | 1 | cavern data | caverns (W2) | 2 | 2 / 0 |  |  |

### Bosses

3,544 bytes; last edited 2026-02-06 by Acecow; linked from 7 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 |  | 1 |  | `MonsterDropRepo` | 4 | 4 / 0 | 5 | 0 |
| 1 | 20 |  | 1 |  | `MonsterDropRepo` | 3 | 3 / 0 | 3 | 0 |
| 2 | 33 |  | 4 |  |  | 2 | 2 / 0 |  |  |
| 3 | 42 |  | 4 |  |  | 2 | 2 / 0 |  |  |
| 4 | 53 |  | 4 |  |  | 2 | 2 / 0 |  |  |
| 5 | 62 |  | 4 |  |  | 2 | 2 / 0 |  |  |

### Rotting Grandfrogger

552 bytes; last edited 2025-02-12 by Kiokurashi; linked from 5 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 10 |  | 3 |  | store: NormalDropTables | 3 | 0 / DropTable 3 |  |  |
| 1 | 14 | Items needed to summon | 1 | Items needed to summon | `SlabItemOrderRepo` | 4 | 4 / 0 | 4 | 0 |

### Bosses/en

1,957 bytes; last edited 2023-03-03 by FuzzyBot; linked from 0 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 2 |  | 1 |  | `MonsterDropRepo` | 3 | 3 / 0 | 4 | 0 |
| 1 | 14 |  | 1 |  | `MonsterDropRepo` | 3 | 3 / 0 | 3 | 0 |
| 2 | 26 |  | 4 |  |  | 2 | 2 / 0 |  |  |
| 3 | 34 |  | 4 |  |  | 2 | 2 / 0 |  |  |

### Bosses/fr

2,466 bytes; last edited 2023-03-03 by Wekhter; linked from 0 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 2 |  | 1 |  | `MonsterDropRepo` | 3 | 3 / 0 | 4 | 0 |
| 1 | 14 |  | 1 |  | `MonsterDropRepo` | 3 | 3 / 0 | 3 | 0 |
| 2 | 26 |  | 4 |  |  | 2 | 2 / 0 |  |  |
| 3 | 34 |  | 4 |  |  | 2 | 2 / 0 |  |  |

### Containment of the Zrgyios

1,937 bytes; last edited 2026-03-06 by Rpgmakeracevx; linked from 15 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 16 | Trap Data | 1 | trap boxes | `TrapBoxRepo` | 6 | 0 / Traps/row 6 |  |  |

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
| 1 | 14 | Items needed to summon | 1 | Items needed to summon | `SlabItemOrderRepo` | 3 | 3 / 0 | 3 | 0 |

### Prehistoric Traps

2,101 bytes; last edited 2026-03-06 by Rpgmakeracevx; linked from 10 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 16 | Trap Data | 1 | trap boxes | `TrapBoxRepo` | 6 | 0 / Traps/row 6 |  |  |

### Spelunking

6,665 bytes; last edited 2026-09-28 by BigCoight; linked from 54 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 36 | Cave Nodes | 1 | skilling resource nodes | skilling resource nodes | 6 | 0 / Skilling/row 6 |  |  |

### Valve Patented Circle Thingies

526 bytes; last edited 2025-07-07 by Rpgmakeracevx; linked from 12 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 11 |  | 1 | enemies that drop the item | `DetDropsRepo` | 6 | 0 / Detdrops 6 |  |  |

### World Crystals

602 bytes; last edited 2026-03-19 by Crimsonfox; linked from 1 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 1 |  | 1 |  | `SlabItemOrderRepo` | 6 | 6 / 0 | 6 | 0 |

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

### Events/Giftmas

774 bytes; last edited 2026-09-29 by BigCoight; linked from 69 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 | Editions | 2 | dig locations by date |  | 4 | 4 / 0 |  |  |

### Farming/Market

3,079 bytes; last edited 2025-05-11 by Butt Toast; linked from 1 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 3 | Day Market | 1 | Day Market | `FarmingMarketUpgradeRepo` | 2 | 2 / 0 | 2 | 0 |
| 1 | 91 | Day Market | 1 | Day Market | `FarmingMarketUpgradeRepo` | 2 | 2 / 0 | 3 | 0 |

### Game Mechanics Stats

1,434 bytes; last edited 2023-02-09 by TerraSleet; linked from 1 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 | Main Stats | 1 | Main Stats | `StatBonusRepo` | 4 | 4 / 0 | 3 | 0 |

### Masterius

1,450 bytes; last edited 2026-09-27 by BigCoight; linked from 11 articles.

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

### Steel Traps

981 bytes; last edited 2026-03-06 by Rpgmakeracevx; linked from 22 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 14 | Trap Data | 1 | trap boxes | `TrapBoxRepo` | 4 | 0 / Traps/row 4 |  |  |

### Storage

2,443 bytes; last edited 2026-09-20 by BigCoight; linked from 5 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 24 | Storage Chests | 1 | Storage Chests | `EventShopUpgradeRepo` | 4 | 4 / 0 | 2 | 2 |

### The Caverns/Glowshroom Tunnels

8,114 bytes; last edited 2026-09-29 by BigCoight; linked from 5 articles; in done in W2's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 58 | Glowshroom Tunnels | 1 | cavern data | caverns (W2) | 2 | 2 / 0 |  |  |
| 1 | 83 | Glowshroom Tunnels | 1 | cavern data | caverns (W2) | 2 | 2 / 0 |  |  |

### Valentslime Card

318 bytes; last edited 2025-07-07 by Rpgmakeracevx; linked from 5 articles.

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

### Events/Anniversary

638 bytes; last edited 2026-09-29 by BigCoight; linked from 59 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 | Editions | 2 | dig locations by date |  | 3 | 3 / 0 |  |  |

### Experience pearls

562 bytes; last edited 2025-11-05 by Acecow; linked from 0 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 |  | 1 |  | `SlabItemOrderRepo` | 3 | 3 / 0 | 3 | 0 |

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

### Events/Cropfall

795 bytes; last edited 2026-09-29 by BigCoight; linked from 1 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 7 | Editions | 2 | dig locations by date |  | 2 | 2 / 0 |  |  |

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

334 bytes; last edited 2024-05-27 by BigCoight; linked from 4 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 7 |  | 1 | enemies that drop the item | `DetDropsRepo` | 1 | 0 / Detdrops 1 |  |  |

### Eldritch Froggore

185 bytes; last edited 2022-09-08 by Nano; linked from 3 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 6 |  | 1 | enemies that drop the item | `DetDropsRepo` | 1 | 0 / Detdrops 1 |  |  |

### Events/Goldrush

435 bytes; last edited 2026-09-29 by BigCoight; linked from 1 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 | Editions | 2 | dig locations by date |  | 1 | 1 / 0 |  |  |

### Gem Envelope

700 bytes; last edited 2025-11-02 by Yairzzz; linked from 22 articles.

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
| `NormalDropTables` | 1381 | 223 | DropTable, DropTable/append, DropTable/card, DropTable/coin, DropTable/recipe, Sources/datarow | 86 | Module:SourcesQuery (82 pages), Template:DropTable/display (1 pages), User:Kumouri/sandbox |
| `ExtraSourceData` | 1211 | 69 | Critters/row, DropTable, DropTable/append, DropTable/card, DropTable/coin, Refinery/row, Skilling/smithingrow, Sources/datarow | 51 | Module:SourcesQuery (82 pages) |
| `AnvilCraft` | 412 | 7 | ForgeSlot | 7 | Data:RecipeDetails, Dilapidated Slush, Module:RecipeDetails/data (2 pages), Module:SourcesQuery (82 pages), Module:Usedin (75 pages), Quest Items … |
| `Achievements` | 268 | 6 | Achievements/row | 6 | none |
| `UsedinExtraData` | 335 | 33 | Prayer, Usedin/datarow | 4 | Module:ItemUsedIn (2273 pages), Module:Usedin (75 pages), Template:TypeUsedIn (9 pages), User:Hascat/sandbox/Template:TwoTypeUsedIn |
| `PORewards` | 88 | 1 | Orders/rowR | 1 | Module:SourcesQuery (82 pages) |
| `VendorItems` | 149 | 1 | Vendoritem | 1 | Module:SourcesQuery (82 pages), Template:Fishingaccessory (30 pages), Template:InfoItem (43 pages), Template:InfoStamp (2 pages), Template:ItemInfoboxLayout, User:Kiokurashi/sandbox/archive |
| `EnemyNotes` | 1 | 1 | EnemyNote | 1 | Module:Area (336 pages), Module:Enemy (263 pages) |

Tables whose rows are drawn by a query, module or DPL: 41, on Bestiary/Table (9), Quest Items (8), Tools (7), Weapons (5), Drop Rate (2), Fishing (2), Tokens (2), 3D Printer (1), Catching (1), Choppin (1), Mining (1), Smithing (1), Stamps (1).

## Kind 4

- layout table (no wikitable class): 37 tables
- judged: heading, columns or position: 24 tables
- no data rows: 12 tables
- judged: every other table on the page: 6 tables
- patch notes: 6,261 tables on 847 articles

## Not measured

- Values beside the names: a kind-1 table is paired with its repository by the row's subject, not cell by cell. A row present on the page may still carry a wrong number.
- Tables in namespaces other than the main one, including data kept in `Template:` pages that an article transcludes (`Template:Skillingbonus/…`).
- Page views: *linked from* counts main-namespace articles linking to the page, the only readership figure the API gives here.
- The last edit is the article's; the API gives no per-table history.
<!-- generated:end -->
