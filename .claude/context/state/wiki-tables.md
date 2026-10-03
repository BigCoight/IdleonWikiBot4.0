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
Measured 2026-10-03 on the live wiki through `api.php`, against build 1.22, by `.claude/scratch/w6_inventory.py`. Every main-namespace article that is not a redirect was read.

## Counts

| Measure | Count | Brief (2026-09-27) |
| --- | ---: | ---: |
| Main-namespace articles, not redirects | 4,053 (all read) | 4,014 |
| Articles holding any table (patch notes included) | 1,019 | |
| … of which only patch notes | 847 | |
| Articles holding a table of kind 1, 2 or 3 | 161 | |
| Articles holding a table of kind 1 or 2 | 98 | 174 |
| … outside W2 and W3 | 76 | |
| Done in W2 (The Caverns and its subpages, Sailing): articles / tables / rows | 3 / 6 / 14 | |
| … of which kind 1 or 2, still typed: tables / rows | 5 / 14 | |
| Tables, patch notes excluded | 529 | |
| Typed wikitables (`{\|` with class `wikitable`) and their typed rows | 113 / 675 | 543 / 6,380 |
| Rows typed as row-template calls | 1,936 | 4,686 |
| Patch-note tables and rows (kind 4, counted apart) | 6,261 / 138,059 | |
| Unclassified tables | 4 | |

Differences from the brief follow from the definitions here: a table is any `{|` table, a table opened by a head template, a run of row-template calls, or a table inside a template argument; patch-note tables are counted apart; a row-template call with no arguments draws content kept in the template and is not a typed row; rows of per-entity stores (infoboxes, `NPCNote`, `QuestNote`, `ItemWrittenSourceStore`) are not table rows.

## Kinds

| Kind | Tables | Rows | Typed rows | Row-template rows |
| --- | ---: | ---: | ---: | ---: |
| 1 the game holds it | 262 | 1,000 | 549 | 451 |
| 2 the game does not | 60 | 417 | 397 | 20 |
| 3 already data | 141 | 1,499 | 35 | 1,464 |
| 4 not data | 62 | 127 | 126 | 1 |

Kind 1 splits into **106 tables, 759 rows** whose repository the bot has, and **156 tables, 241 rows** that need one first.

Rules of classification, in order: patch notes and `Changelog/` pages are kind 4; a table whose every row is drawn by a query, module or DPL is kind 3; a judgement naming the table (heading, columns or position) decides it; a table with no data rows is kind 4; rows that call a Cargo store template are kind 3; rows that call a judged row template take that template's kind; a table without the `wikitable` class is layout unless a repository names three of its rows; a column naming the rows of a repository makes it kind 1; a judgement for every other table on the page decides the rest. Judgements are `OVERRIDES`, `TEMPLATE_RULES`, `GLOBAL_RULES` and `PREFIX_RULES` in the script.

Kind-1 rows are paired with the repository's rows by name where a column carries the names (a spelling within 0.85 similarity counts, unless the phrase is another row's exact name), and by the words of the row otherwise (60% of the game row's words in one table row). Gaps are claimed only for groups of the repository whose rows the tables hold at least half of, and each claimed gap is checked against the whole text of every article holding the repository.

## Families

Rows kept by hand per family, kinds 1 and 2; *absent* is game rows missing from the pages that hold the repository.

| Family | Articles | Kind 1, repository held | Kind 1, needs one | Kind 2 | Kind 3 | Absent | Size (bytes) | Linked from | Scope |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Maps and mechanics | 10 | 39 | 176 | 0 | 47 | 0 | 90,267 | 463 |  |
| Gem Shop | 1 | 145 | 0 | 55 | 0 | 0 | 39,230 | 237 |  |
| Stat sources across systems | 6 | 0 | 0 | 188 | 2 | 0 | 37,483 | 183 |  |
| Events (W3) | 25 | 93 | 3 | 83 | 405 | 0 | 84,157 | 283 | W3 |
| World 3 skills | 14 | 68 | 19 | 34 | 20 | 0 | 51,708 | 366 |  |
| World 6 skills | 3 | 75 | 0 | 0 | 0 | 0 | 30,930 | 75 |  |
| Boss and NPC dialogue | 5 | 59 | 0 | 0 | 0 | 0 | 17,436 | 66 |  |
| Dungeons | 9 | 59 | 0 | 0 | 18 | 0 | 19,679 | 200 |  |
| Account upgrades and minigame shops | 8 | 20 | 18 | 17 | 60 | 0 | 30,605 | 75 |  |
| Alchemy | 5 | 44 | 0 | 1 | 30 | 0 | 25,674 | 134 |  |
| Items, cards and obols | 11 | 45 | 0 | 0 | 236 | 0 | 51,553 | 553 | W1 |
| World 1-2 skills | 6 | 38 | 0 | 4 | 43 | 0 | 30,117 | 943 |  |
| World 5 skills | 2 | 24 | 2 | 10 | 0 | 0 | 21,613 | 86 |  |
| World 7 systems | 3 | 6 | 0 | 23 | 0 | 0 | 8,356 | 27 |  |
| Classes and class systems | 2 | 17 | 0 | 0 | 9 | 0 | 29,695 | 53 |  |
| World 4 skills | 3 | 0 | 11 | 2 | 0 | 0 | 30,279 | 93 |  |
| The Caverns (done in W2) | 2 | 0 | 12 | 0 | 0 | 0 | 19,938 | 12 | done in W2 |
| Item pages: enemies that drop them | 8 | 11 | 0 | 0 | 0 | 0 | 1,985 | 32 |  |
| Star signs | 2 | 8 | 0 | 0 | 3 | 0 | 6,747 | 7 |  |
| Store rows on single pages | 8 | 6 | 0 | 0 | 40 | 0 | 10,730 | 27 |  |
| Sailing (done in W2) | 1 | 2 | 0 | 0 | 0 | 0 | 7,424 | 48 | done in W2 |
| Drop tables on enemy pages | 23 | 0 | 0 | 0 | 149 | 0 | 10,868 | 0 |  |
| Achievements | 6 | 0 | 0 | 0 | 268 | 0 | 51,363 | 0 |  |
| Colosseum | 7 | 0 | 0 | 0 | 169 | 0 | 24,596 | 0 |  |
| Other pages | 1 | 0 | 0 | 0 | 0 | 0 | 54 | 0 |  |
| Tasks and merit shops | 1 | 0 | 0 | 0 | 0 | 0 | 6,304 | 0 |  |
| Changelog (patch notes) | 847 | 0 | 0 | 0 | 0 | 0 | 5,719,885 | 0 | excluded by the maintainer |

## Articles ranked by rows

Every article holding a table of kind 1 or 2, by rows of kinds 1 to 3.

| Rows | Tables | K1 | K2 | K3 | K4 | Article | Family | Size | Last edited | Editor | Linked from | Scope |
| ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | ---: | --- | --- | ---: | --- |
| 200 | 9 | 145 | 55 | 0 | 1 | Gem Shop | Gem Shop | 39,230 | 2026-10-03 | BigCoight | 237 |  |
| 155 | 10 | 6 | 0 | 149 | 0 | Vendors | Items, cards and obols | 17,475 | 2026-09-18 | Acecow | 20 |  |
| 129 | 140 | 129 | 0 | 0 | 0 | Worlds | Maps and mechanics | 40,044 | 2026-09-29 | BigCoight | 367 |  |
| 76 | 12 | 0 | 74 | 2 | 0 | Drop Rate | Stat sources across systems | 12,228 | 2026-10-03 | BigCoight | 2 |  |
| 75 | 7 | 44 | 1 | 30 | 0 | Alchemy | Alchemy | 21,193 | 2026-09-29 | BigCoight | 134 |  |
| 69 | 2 | 34 | 0 | 35 | 0 | Events/Spring Splendor | Events (W3) | 7,894 | 2025-02-12 | Kiokurashi | 18 | W3 |
| 60 | 2 | 60 | 0 | 0 | 0 | Farming | World 6 skills | 16,575 | 2026-10-03 | BigCoight | 38 |  |
| 57 | 2 | 0 | 5 | 52 | 0 | Events/Summer Break | Events (W3) | 7,313 | 2026-09-29 | BigCoight | 57 | W3 |
| 49 | 8 | 26 | 1 | 22 | 7 | Smithing | World 1-2 skills | 13,021 | 2026-10-03 | BigCoight | 523 |  |
| 47 | 2 | 0 | 20 | 27 | 0 | Events/Giftmas/2025 | Events (W3) | 7,313 | 2026-09-29 | BigCoight | 2 | W3 |
| 43 | 1 | 0 | 43 | 0 | 0 | Coins | Stat sources across systems | 8,814 | 2026-10-03 | BigCoight | 152 |  |
| 41 | 1 | 0 | 41 | 0 | 0 | Gold Pocketwatch/Applications | Stat sources across systems | 5,003 | 2026-03-30 | Acecow | 0 |  |
| 41 | 2 | 13 | 0 | 28 | 0 | Random Events | Maps and mechanics | 4,227 | 2026-10-03 | BigCoight | 50 |  |
| 39 | 6 | 39 | 0 | 0 | 0 | Massive Troll | Boss and NPC dialogue | 5,292 | 2026-10-02 | BigCoight | 59 |  |
| 37 | 3 | 18 | 0 | 19 | 0 | Guilds | Account upgrades and minigame shops | 6,054 | 2026-10-02 | BigCoight | 9 |  |
| 30 | 2 | 0 | 2 | 28 | 0 | Events/Falloween | Events (W3) | 3,847 | 2026-09-29 | BigCoight | 31 | W3 |
| 27 | 2 | 10 | 0 | 17 | 0 | Events/Giftmas/2021 | Events (W3) | 3,235 | 2026-10-02 | BigCoight | 1 | W3 |
| 26 | 3 | 26 | 0 | 0 | 0 | Dungeons | Dungeons | 5,918 | 2026-10-03 | BigCoight | 102 |  |
| 25 | 2 | 12 | 0 | 13 | 0 | Events/Giftmas/2020 | Events (W3) | 3,718 | 2026-09-29 | BigCoight | 1 | W3 |
| 24 | 10 | 0 | 23 | 1 | 0 | 3D Printer | World 3 skills | 6,352 | 2026-10-03 | BigCoight | 8 |  |
| 23 | 1 | 23 | 0 | 0 | 0 | Game Mechanics | Maps and mechanics | 12,107 | 2025-12-24 | Acecow | 4 |  |
| 23 | 1 | 23 | 0 | 0 | 0 | Game Mechanics AFK | Maps and mechanics | 4,925 | 2025-04-26 | Acecow | 1 |  |
| 22 | 5 | 12 | 10 | 0 | 2 | Divinity | World 5 skills | 11,525 | 2026-10-03 | BigCoight | 40 |  |
| 21 | 3 | 9 | 1 | 11 | 0 | Trapping | World 3 skills | 10,149 | 2026-10-02 | BigCoight | 76 |  |
| 20 | 4 | 14 | 6 | 0 | 0 | Construction | World 3 skills | 16,597 | 2026-10-03 | BigCoight | 63 |  |
| 20 | 4 | 20 | 0 | 0 | 0 | Dungeons/Grandfrog's Gazebo | Dungeons | 4,812 | 2026-10-03 | BigCoight | 18 |  |
| 19 | 2 | 10 | 0 | 9 | 0 | Events/Idle Skilling Crossover | Events (W3) | 3,301 | 2025-02-12 | Kiokurashi | 16 | W3 |
| 18 | 1 | 0 | 18 | 0 | 0 | Events/Anniversary/2026 | Events (W3) | 1,851 | 2026-09-29 | BigCoight | 2 | W3 |
| 18 | 2 | 9 | 0 | 9 | 0 | Journeyman | Classes and class systems | 3,520 | 2026-09-03 | BigCoight | 25 |  |
| 18 | 4 | 6 | 4 | 8 | 0 | Worship | World 3 skills | 5,954 | 2026-10-02 | BigCoight | 62 |  |
| 17 | 4 | 17 | 0 | 0 | 2 | Events/Easter/2021 | Events (W3) | 1,959 | 2026-09-29 | BigCoight | 1 | W3 |
| 17 | 5 | 15 | 0 | 2 | 0 | Minigames | Maps and mechanics | 2,283 | 2026-07-15 | M8theone | 5 |  |
| 16 | 2 | 0 | 4 | 12 | 0 | Events/Valenslimes Day | Events (W3) | 2,271 | 2026-09-29 | BigCoight | 4 | W3 |
| 16 | 2 | 16 | 0 | 0 | 0 | Island Expeditions | Account upgrades and minigame shops | 6,034 | 2026-10-03 | BigCoight | 43 |  |
| 15 | 2 | 0 | 2 | 13 | 0 | Events/Easter | Events (W3) | 1,788 | 2026-09-29 | BigCoight | 17 | W3 |
| 15 | 3 | 15 | 0 | 0 | 0 | Summoning | World 6 skills | 6,360 | 2026-09-29 | BigCoight | 37 |  |
| 14 | 2 | 14 | 0 | 0 | 0 | Automation Arm | World 3 skills | 2,177 | 2025-05-13 | Acecow | 11 |  |
| 14 | 1 | 0 | 14 | 0 | 0 | Coral Reef | World 7 systems | 2,493 | 2026-10-03 | BigCoight | 12 |  |
| 14 | 6 | 14 | 0 | 0 | 1 | Gaming | World 5 skills | 10,088 | 2026-10-03 | BigCoight | 46 |  |
| 14 | 1 | 0 | 14 | 0 | 0 | The Tome | Account upgrades and minigame shops | 4,133 | 2026-10-03 | BigCoight | 7 |  |
| 13 | 13 | 13 | 0 | 0 | 0 | Cards | Items, cards and obols | 5,543 | 2026-09-13 | BigCoight | 498 |  |
| 13 | 2 | 13 | 0 | 0 | 0 | Events/Valenslimes Day/2021 | Events (W3) | 1,578 | 2026-09-29 | BigCoight | 1 | W3 |
| 13 | 3 | 13 | 0 | 0 | 0 | Pets | Items, cards and obols | 3,475 | 2026-10-03 | BigCoight | 29 | W1 |
| 13 | 2 | 7 | 0 | 6 | 0 | Twitch Prizes | Maps and mechanics | 1,677 | 2025-02-12 | Kiokurashi | 8 |  |
| 12 | 2 | 11 | 1 | 0 | 0 | Cooking | World 4 skills | 19,180 | 2026-10-03 | BigCoight | 44 |  |
| 12 | 3 | 0 | 12 | 0 | 0 | Giant Monsters | Stat sources across systems | 3,774 | 2026-10-03 | BigCoight | 12 |  |
| 12 | 2 | 6 | 0 | 6 | 0 | Gold Food Coupon | Store rows on single pages | 1,740 | 2026-09-12 | BigCoight | 27 |  |
| 11 | 2 | 0 | 11 | 0 | 0 | Crystal Monster | Stat sources across systems | 3,314 | 2025-12-13 | WhallamusDream | 10 |  |
| 11 | 1 | 0 | 11 | 0 | 0 | Events/Goldrush/2026 | Events (W3) | 1,771 | 2026-09-29 | BigCoight | 2 | W3 |
| 11 | 1 | 0 | 11 | 0 | 0 | Events/Valenslimes Day/2026 | Events (W3) | 2,671 | 2026-09-29 | BigCoight | 2 | W3 |
| 9 | 1 | 0 | 9 | 0 | 0 | The Clamworks | World 7 systems | 3,524 | 2026-10-03 | BigCoight | 7 |  |
| 8 | 2 | 8 | 0 | 0 | 0 | Character Creation | Star signs | 2,820 | 2026-10-03 | BigCoight | 7 |  |
| 8 | 3 | 6 | 1 | 1 | 0 | Choppin | World 1-2 skills | 2,853 | 2026-10-03 | BigCoight | 159 |  |
| 8 | 9 | 8 | 0 | 0 | 23 | Classes | Classes and class systems | 26,175 | 2026-10-03 | BigCoight | 28 |  |
| 8 | 2 | 2 | 0 | 6 | 0 | Dungeons/Crypt of Snakenhotep | Dungeons | 4,293 | 2026-10-03 | BigCoight | 21 |  |
| 8 | 2 | 8 | 0 | 0 | 0 | Dungeons/Glacial Basement | Dungeons | 2,594 | 2026-10-03 | BigCoight | 9 |  |
| 8 | 3 | 6 | 0 | 2 | 0 | Forging | World 1-2 skills | 3,109 | 2026-10-03 | BigCoight | 31 |  |
| 8 | 2 | 8 | 0 | 0 | 0 | The Caverns/Underground Overgrowth | The Caverns (done in W2) | 11,824 | 2026-09-29 | BigCoight | 7 | done in W2 |
| 7 | 6 | 7 | 0 | 0 | 8 | Bosses | Boss and NPC dialogue | 3,544 | 2026-02-06 | Acecow | 7 |  |
| 7 | 1 | 0 | 7 | 0 | 0 | Talent Book Library | Stat sources across systems | 4,350 | 2026-10-03 | BigCoight | 7 |  |
| 6 | 4 | 6 | 0 | 0 | 4 | Bosses/en | Boss and NPC dialogue | 1,957 | 2023-03-03 | FuzzyBot | 0 |  |
| 6 | 4 | 6 | 0 | 0 | 4 | Bosses/fr | Boss and NPC dialogue | 2,466 | 2023-03-03 | Wekhter | 0 |  |
| 6 | 1 | 6 | 0 | 0 | 0 | Containment of the Zrgyios | World 3 skills | 1,937 | 2026-03-06 | Rpgmakeracevx | 16 |  |
| 6 | 1 | 6 | 0 | 0 | 0 | Forbidden Traps | World 3 skills | 1,758 | 2026-03-06 | Rpgmakeracevx | 14 |  |
| 6 | 1 | 6 | 0 | 0 | 0 | Prehistoric Traps | World 3 skills | 2,101 | 2026-03-06 | Rpgmakeracevx | 11 |  |
| 6 | 3 | 6 | 0 | 0 | 0 | The Gallery | World 7 systems | 2,339 | 2026-10-03 | BigCoight | 8 |  |
| 6 | 1 | 6 | 0 | 0 | 0 | World Crystals | Items, cards and obols | 602 | 2026-03-19 | Crimsonfox | 1 |  |
| 5 | 1 | 5 | 0 | 0 | 0 | Silkskin Traps | World 3 skills | 660 | 2025-07-07 | Rpgmakeracevx | 12 |  |
| 5 | 1 | 5 | 0 | 0 | 0 | Wooden Traps | World 3 skills | 700 | 2025-07-07 | Rpgmakeracevx | 20 |  |
| 4 | 1 | 4 | 0 | 0 | 0 | Cardboard Traps | World 3 skills | 424 | 2025-07-07 | Rpgmakeracevx | 11 |  |
| 4 | 1 | 0 | 4 | 0 | 0 | Events/Giftmas | Events (W3) | 774 | 2026-09-29 | BigCoight | 69 | W3 |
| 4 | 1 | 4 | 0 | 0 | 0 | Game Mechanics Stats | Maps and mechanics | 1,434 | 2023-02-09 | TerraSleet | 1 |  |
| 4 | 1 | 4 | 0 | 0 | 0 | Meaty Traps | World 3 skills | 1,156 | 2026-03-06 | Rpgmakeracevx | 18 |  |
| 4 | 1 | 4 | 0 | 0 | 0 | Natural Traps | World 3 skills | 762 | 2025-11-21 | Rpgmakeracevx | 21 |  |
| 4 | 1 | 4 | 0 | 0 | 0 | Steel Traps | World 3 skills | 981 | 2026-03-06 | Rpgmakeracevx | 23 |  |
| 4 | 1 | 4 | 0 | 0 | 0 | Storage | Items, cards and obols | 2,443 | 2026-09-20 | BigCoight | 5 |  |
| 4 | 2 | 4 | 0 | 0 | 0 | The Caverns/Glowshroom Tunnels | The Caverns (done in W2) | 8,114 | 2026-09-29 | BigCoight | 5 | done in W2 |
| 4 | 1 | 4 | 0 | 0 | 0 | Valentslime Card | Item pages: enemies that drop them | 318 | 2025-07-07 | Rpgmakeracevx | 4 |  |
| 4 | 1 | 4 | 0 | 0 | 0 | Weekly Battles | Account upgrades and minigame shops | 2,064 | 2026-10-03 | BigCoight | 15 |  |
| 3 | 1 | 0 | 3 | 0 | 0 | Events/Anniversary | Events (W3) | 638 | 2026-09-29 | BigCoight | 58 | W3 |
| 3 | 1 | 3 | 0 | 0 | 0 | Experience pearls | Items, cards and obols | 562 | 2025-11-05 | Acecow | 0 |  |
| 3 | 1 | 0 | 3 | 0 | 0 | Glimbo's Swap Meet | Account upgrades and minigame shops | 737 | 2026-10-02 | BigCoight | 1 |  |
| 3 | 1 | 3 | 0 | 0 | 0 | Keychains | Dungeons | 766 | 2026-10-03 | BigCoight | 50 |  |
| 3 | 3 | 1 | 0 | 2 | 0 | Secrets | Maps and mechanics | 15,538 | 2026-10-03 | BigCoight | 27 |  |
| 2 | 2 | 0 | 1 | 1 | 0 | Catching | World 1-2 skills | 2,212 | 2026-10-03 | BigCoight | 126 |  |
| 2 | 1 | 0 | 2 | 0 | 0 | Events/Cropfall | Events (W3) | 795 | 2026-09-29 | BigCoight | 1 | W3 |
| 2 | 2 | 0 | 1 | 1 | 0 | Mining | World 1-2 skills | 2,514 | 2026-10-03 | BigCoight | 104 |  |
| 2 | 2 | 2 | 0 | 0 | 0 | Sailing | Sailing (done in W2) | 7,424 | 2026-10-03 | BigCoight | 48 | done in W2 |
| 1 | 1 | 1 | 0 | 0 | 0 | Birthday Candle | Item pages: enemies that drop them | 159 | 2025-07-07 | Rpgmakeracevx | 4 |  |
| 1 | 1 | 1 | 0 | 0 | 0 | Dog Bone | Item pages: enemies that drop them | 334 | 2024-05-27 | BigCoight | 4 |  |
| 1 | 1 | 1 | 0 | 0 | 0 | Eldritch Froggore | Item pages: enemies that drop them | 185 | 2022-09-08 | Nano | 2 |  |
| 1 | 1 | 0 | 1 | 0 | 0 | Events/Goldrush | Events (W3) | 435 | 2026-09-29 | BigCoight | 0 | W3 |
| 1 | 1 | 1 | 0 | 0 | 0 | Gem to W7 Card | Item pages: enemies that drop them | 242 | 2026-03-06 | Rpgmakeracevx | 2 |  |
| 1 | 1 | 0 | 1 | 0 | 0 | Laboratory | World 4 skills | 3,992 | 2026-10-03 | BigCoight | 49 |  |
| 1 | 1 | 1 | 0 | 0 | 0 | Magma Geode Card | Item pages: enemies that drop them | 237 | 2026-07-05 | Rpgmakeracevx | 7 |  |
| 1 | 1 | 1 | 0 | 0 | 0 | Pet Egg | Item pages: enemies that drop them | 267 | 2025-07-07 | Rpgmakeracevx | 7 |  |
| 1 | 1 | 1 | 0 | 0 | 0 | Quests/dialogue | Boss and NPC dialogue | 4,177 | 2026-10-03 | BigCoight | 0 |  |
| 1 | 1 | 1 | 0 | 0 | 0 | Spirit Diamond Card | Item pages: enemies that drop them | 243 | 2025-07-07 | Rpgmakeracevx | 2 |  |

## Repositories held by hand

| Repository | Game rows | On tables | Coverage | Paired by | Absent | Only in a comment | Unpaired (words) | Spelt otherwise | Articles |
| --- | ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: | --- |
| `ItemSourceRepo` | 1967 | 65 | 3% | names | not claimed |  |  | 0 | Events/Spring Splendor (34), Events/Giftmas/2020 (12), Random Events (12), Events/Idle Skilling Crossover (10) |
| `ExoticMarketUpgradeRepo` | 60 | 60 | 100% | names | 0 | 0 | 0 | 0 | Farming (60) |
| `SlabItemOrderRepo` | 1917 | 39 | 2% | names | not claimed |  |  | 0 | Events/Easter/2021 (11), Journeyman (10), Events/Valenslimes Day/2021 (9), Events/Giftmas/2021 (8) |
| `DialogueLineRepo` | 345 | 30 | 9% | words | 0 | 0 | 11 | 0 | Massive Troll (30) |
| `SummoningUpgradeRepo` | 81 | 13 | 16% | names | not claimed |  |  | 0 | Summoning (13) |
| `CardSetRepo` | 13 | 11 | 85% | words | 0 | 0 | 0 | 0 | Cards (11) |
| `GamingImportRepo` | 9 | 9 | 100% | names | 0 | 0 | 0 | 0 | Gaming (9) |
| `MonsterDropRepo` | 342 | 9 | 3% | names | not claimed |  |  | 0 | Bosses (8), Bosses/en (7), Bosses/fr (7), Events/Easter/2021 (5) |
| `MinigameUpgradeRepo` | 8 | 8 | 100% | words | 0 | 0 | 0 | 0 | Minigames (8) |
| `AchievementRepo` | 268 | 6 | 2% | names | not claimed |  |  | 0 | Vendors (6) |
| `IslandExpeditionRepo` | 6 | 6 | 100% | words | 0 | 0 | 0 | 0 | Island Expeditions (6) |
| `ItemRepo` | 2323 | 4 | 0% | words | not claimed |  |  | 0 | Character Creation (4) |
| `StarSignRepo` | 81 | 4 | 5% | names | not claimed |  |  | 0 | Character Creation (4) |
| `StatBonusRepo` | 33 | 3 | 9% | names | not claimed |  |  | 0 | Game Mechanics Stats (3) |
| `EventShopUpgradeRepo` | 56 | 2 | 4% | names | not claimed |  |  | 0 | Storage (2) |
| `DetDropsRepo` | 844 | 1 | 0% | words | not claimed |  |  | 0 | Valentslime Card (1) |
| `GameClassRepo` | 28 | 1 | 4% | words | not claimed |  |  | 0 | Classes (1) |
| `QuestNameRepo` | 348 | 1 | 0% | words | not claimed |  |  | 0 | Quests/dialogue (1) |

### Absent from the page, per repository

Game rows named nowhere in the text of the articles holding the repository, each with the closest phrase and its similarity. A similarity near 0.85 is usually an older name the page still carries.


### Present only inside a comment


### Unpaired by words (not confirmed as absent)

- `DialogueLineRepo` (11): Massive_Troll troll_boss_openers Oh hi again cutie... how yo; Massive_Troll troll_boss_openers Heyyyyy... so uhm, yea... a; Massive_Troll troll_boss_openers Aha! I knew you wouldn't fo; Massive_Troll troll_dying Aaaaarrrggghhh.... aauuguauauauaua; Massive_Troll troll_dying Awww ya got me ^ hahaha \; Massive_Troll SceneEvents_94._customEvent_HitShieldMob Hehe ; Massive_Troll SceneEvents_94._customEvent_Minigame_over Oof ; Massive_Troll SceneEvents_94._customEvent_Minigame_over I sa; Massive_Troll SceneEvents_94._customEvent_Minigame_over NOPE; Massive_Troll SceneEvents_94.init Look bud, you know what? I; Massive_Troll SceneEvents_94.init You're too adorable to att

### Spelt otherwise on the page


## Tables per article

Kind 1 and 2 articles, every table. *Paired* is game rows found on the table; *not in game* is table rows whose subject names no row of the repository.

### Gem Shop

39,230 bytes; last edited 2026-10-03 by BigCoight; linked from 237 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 8 | Gem Packs | 2 | real-money packs and prices |  | 5 | 5 / 0 |  |  |
| 1 | 24 | Special Packs | 2 | real-money packs and prices |  | 3 | 3 / 0 |  |  |
| 2 | 46 | Rotating Packs | 2 | real-money packs and prices |  | 36 | 36 / 0 |  |  |
| 3 | 284 | Seasonal/Limited Time Packs | 2 | real-money packs and prices |  | 11 | 11 / 0 |  |  |
| 4 | 415 | Quality Obol Stack | 1 | gem shop items | `GemShopRepo` | 1 | 1 / 0 |  |  |
| 5 | 419 | Quality Obol Stack | 1 | gem shop items | `GemShopRepo` | 137 | 1 / Sources/datarow 136 |  |  |
| 6 | 446 | Quality Obol Stack | 1 | gem shop items | `GemShopRepo` | 6 | 0 / Gemshop/row 6 |  |  |
| 7 | 456 | Quality Obol Stack | 1 | gem shop items | `GemShopRepo` | 1 | 0 / Gemshop/row 1 |  |  |
| 8 | 461 | Quality Obol Stack | 4 | note |  | 1 | 1 / 0 |  |  |

### Vendors

17,475 bytes; last edited 2026-09-18 by Acecow; linked from 20 articles.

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

40,044 bytes; last edited 2026-09-29 by BigCoight; linked from 367 articles.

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

### Drop Rate

12,228 bytes; last edited 2026-10-03 by BigCoight; linked from 2 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 38 | Alchemy | 2 | drop-rate sources from every system |  | 2 | 2 / 0 |  |  |
| 1 | 46 | Cards | 3 | Cards |  | 1 | 1 / 0 |  |  |
| 2 | 50 | Cards | 2 | drop-rate sources from every system |  | 2 | 0 / Cardset 2 |  |  |
| 3 | 55 | Obols | 2 | drop-rate sources from every system |  | 0 | 0 / 0 |  |  |
| 4 | 57 | Obols | 2 | drop-rate sources from every system |  | 0 | 0 / 0 |  |  |
| 5 | 59 | Obols | 2 | drop-rate sources from every system |  | 0 | 0 / 0 |  |  |
| 6 | 61 | Obols | 2 | drop-rate sources from every system |  | 3 | 3 / 0 |  |  |
| 7 | 71 | Talents | 2 | drop-rate sources from every system |  | 8 | 8 / 0 |  |  |
| 8 | 95 | Trophies | 3 | Trophies |  | 1 | 1 / 0 |  |  |
| 9 | 100 | Laboratory | 2 | drop-rate sources from every system |  | 6 | 6 / 0 |  |  |
| 10 | 116 | Equipment | 2 | drop-rate sources from every system |  | 25 | 25 / 0 |  |  |
| 11 | 181 | Misc | 2 | drop-rate sources from every system |  | 28 | 28 / 0 |  |  |

### Alchemy

21,193 bytes; last edited 2026-09-29 by BigCoight; linked from 134 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 71 | Liquids | 3 | Liquids | store: ExtraSourceData | 1 | 0 / Sources/datarow 1 |  |  |
| 1 | 73 | Liquids | 3 | Liquids | store: ExtraSourceData | 1 | 0 / Sources/datarow 1 |  |  |
| 2 | 75 | Liquids | 3 | Liquids | store: ExtraSourceData | 1 | 0 / Sources/datarow 1 |  |  |
| 3 | 77 | Liquids | 3 | Liquids | store: ExtraSourceData | 1 | 0 / Sources/datarow 1 |  |  |
| 4 | 90 | Liquid Shop | 1 | Liquid Shop stock | `BubbleRepo` | 44 | 0 / Sources/datarow 44 |  |  |
| 5 | 224 | Level up Gift Rewards | 3 | Level up Gift Rewards | store: ExtraSourceData | 26 | 0 / Sources/datarow 26 |  |  |
| 6 | 252 | Alchemy Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |

### Events/Spring Splendor

7,894 bytes; last edited 2025-02-12 by Kiokurashi; linked from 18 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 10 |  | 1 |  | `ItemSourceRepo` | 34 | 34 / 0 | 34 | 3 |
| 1 | 82 |  | 3 |  | store: ExtraSourceData | 35 | 0 / Sources/datarow 35 |  |  |

### Farming

16,575 bytes; last edited 2026-10-03 by BigCoight; linked from 38 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 113 | Exotic Market | 1 | Exotic Market | `ExoticMarketUpgradeRepo` | 60 | 0 / ExoticTableRow 60 | 60 | 0 |
| 1 | 187 | Farming Bonuses | 4 | Farming Bonuses |  | 0 | 0 / 0 |  |  |

### Events/Summer Break

7,313 bytes; last edited 2026-09-29 by BigCoight; linked from 57 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 | Editions | 2 | dig locations by date |  | 5 | 5 / 0 |  |  |
| 1 | 18 | Editions | 3 | Editions | store: ExtraSourceData | 52 | 0 / Sources/datarow 52 |  |  |

### Smithing

13,021 bytes; last edited 2026-10-03 by BigCoight; linked from 523 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 18 | Crafting | 4 | navigation |  | 7 | 7 / 0 |  |  |
| 1 | 52 | Crafting | 4 | navigation |  | 0 | 0 / 0 |  |  |
| 2 | 73 | Anvil Production | 3 | Anvil Production |  | 1 | 1 / 0 |  |  |
| 3 | 84 | Anvil Production | 3 | Anvil Production | store: ExtraSourceData | 11 | 0 / Sources/datarow 11 |  |  |
| 4 | 111 | Anvil Points | 1 | anvil points | `AnvilPointCostRepo` | 26 | 0 / Usedin/datarow 26 |  |  |
| 5 | 140 | The Forge | 3 | The Forge | store: UsedinExtraData | 10 | 0 / Usedin/datarow 10 |  |  |
| 6 | 151 | Smithing Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |
| 7 | 157 | Skill Mastery | None | Skill Mastery |  | 1 | 1 / 0 |  |  |

### Events/Giftmas/2025

7,313 bytes; last edited 2026-09-29 by BigCoight; linked from 2 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 26 | Dig Locations | 2 | dig locations by date |  | 20 | 20 / 0 |  |  |
| 1 | 73 | Dig Locations | 3 | Dig Locations | store: ExtraSourceData | 27 | 0 / Sources/datarow 27 |  |  |

### Coins

8,814 bytes; last edited 2026-10-03 by BigCoight; linked from 152 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 54 | Money Bonuses | 2 | money bonuses from every system |  | 43 | 43 / 0 |  |  |

### Gold Pocketwatch/Applications

5,003 bytes; last edited 2026-03-30 by Acecow; linked from 0 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 2 |  | 2 | what the pocketwatch resets |  | 41 | 41 / 0 |  |  |

### Random Events

4,227 bytes; last edited 2026-10-03 by BigCoight; linked from 50 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 16 | Additional Rewards | 1 | Additional Rewards | `ItemSourceRepo` | 13 | 13 / 0 | 12 | 2 |
| 1 | 52 | Additional Rewards | 3 | Additional Rewards | store: ExtraSourceData | 28 | 0 / Sources/datarow 28 |  |  |

### Massive Troll

5,292 bytes; last edited 2026-10-02 by BigCoight; linked from 59 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 16 | Tactics | 1 | boss dialogue | `DialogueLineRepo` | 10 | 10 / 0 | 6 | 4 |
| 1 | 39 | Tactics | 1 | boss dialogue | `DialogueLineRepo` | 11 | 11 / 0 | 11 | 0 |
| 2 | 65 | Tactics | 1 | boss dialogue | `DialogueLineRepo` | 9 | 9 / 0 | 7 | 2 |
| 3 | 86 | Tactics | 1 | boss dialogue | `DialogueLineRepo` | 3 | 3 / 0 | 3 | 0 |
| 4 | 95 | Tactics | 1 | boss dialogue | `DialogueLineRepo` | 2 | 2 / 0 | 2 | 0 |
| 5 | 102 | Tactics | 1 | boss dialogue | `DialogueLineRepo` | 4 | 4 / 0 | 1 | 3 |

### Guilds

6,054 bytes; last edited 2026-10-02 by BigCoight; linked from 9 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 11 | Guild Bonuses | 3 | Guild Bonuses | store: ExtraSourceData | 19 | 0 / Guildbonuses/row 18, Sources/datarow 1 |  |  |
| 1 | 42 | Guild Giftboxes | 1 | guild giftboxes | guild giftboxes | 18 | 0 / Sources/datarow 18 |  |  |
| 2 | 63 | Guild Ranks & Icons | None | Guild Ranks & Icons |  | 6 | 6 / 0 |  |  |

### Events/Falloween

3,847 bytes; last edited 2026-09-29 by BigCoight; linked from 31 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 | Editions | 2 | dig locations by date |  | 2 | 2 / 0 |  |  |
| 1 | 12 | Editions | 3 | Editions | store: ExtraSourceData | 28 | 0 / Sources/datarow 28 |  |  |

### Events/Giftmas/2021

3,235 bytes; last edited 2026-10-02 by BigCoight; linked from 1 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 14 |  | 1 |  | `SlabItemOrderRepo` | 10 | 10 / 0 | 8 | 0 |
| 1 | 47 |  | 3 |  | store: ExtraSourceData | 17 | 0 / Sources/datarow 17 |  |  |

### Dungeons

5,918 bytes; last edited 2026-10-03 by BigCoight; linked from 102 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 49 | Passive Stats | 1 | dungeon passive stats | `DungeonPassiveRepo` | 8 | 8 / 0 |  |  |
| 1 | 84 | Pendants & Rings | 1 | dungeon shop | `FlurboShopRepo` | 10 | 0 / Sources/datarow 10 |  |  |
| 2 | 95 | Non-Dungeon Stats | 1 | dungeon passive stats | `DungeonPassiveRepo` | 8 | 8 / 0 |  |  |

### Events/Giftmas/2020

3,718 bytes; last edited 2026-09-29 by BigCoight; linked from 1 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 24 |  | 1 |  | `ItemSourceRepo` | 12 | 12 / 0 | 12 | 0 |
| 1 | 62 |  | 3 |  | store: ExtraSourceData | 13 | 0 / Sources/datarow 13 |  |  |

### 3D Printer

6,352 bytes; last edited 2026-10-03 by BigCoight; linked from 8 articles.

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
| 9 | 119 | Bonuses | 2 | printer sample-rate multipliers from every system |  | 0 | 0 / 0 |  |  |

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

### Divinity

11,525 bytes; last edited 2026-10-03 by BigCoight; linked from 40 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 21 | The Process | 4 | divine summoning images |  | 2 | 2 / 0 |  |  |
| 1 | 55 | The Divines | 1 | divines | `GodInfoRepo` | 11 | 1 / Divines/row 10 |  |  |
| 2 | 80 | The Divines | 1 | divines | `GodInfoRepo` | 1 | 0 / Sources/datarow 1 |  |  |
| 3 | 89 | Kattlekruk Bonus Bubble Info | 2 | Kattlekruk bubble sources |  | 10 | 10 / 0 |  |  |
| 4 | 114 | Divinity Bonuses | 4 | Divinity Bonuses |  | 0 | 0 / 0 |  |  |

### Trapping

10,149 bytes; last edited 2026-10-02 by BigCoight; linked from 76 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 56 | Pen Pals Minigame | 1 | pen pals minigame | `MinigameUpgradeRepo` | 9 | 9 / 0 |  |  |
| 1 | 94 | Critters | 3 | Critters | store: ExtraSourceData | 11 | 0 / Critters/row 11 |  |  |
| 2 | 115 | Trapping Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |

### Construction

16,597 bytes; last edited 2026-10-03 by BigCoight; linked from 63 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 85 | Basic Cogs | 1 | cogs | cogs | 11 | 11 / 0 |  |  |
| 1 | 190 | Zen Cogs | 1 | cogs | cogs | 3 | 3 / 0 |  |  |
| 2 | 323 | Trimmed Construction Slots | 2 | construction slot sources from every system |  | 5 | 5 / 0 |  |  |
| 3 | 339 | Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |

### Dungeons/Grandfrog's Gazebo

4,812 bytes; last edited 2026-10-03 by BigCoight; linked from 18 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 14 | Summoning Info | 1 | gazebo summoning | `FrogCauldronStageRepo` | 8 | 8 / 0 |  |  |
| 1 | 35 | Summoning Info | 1 | gazebo summoning | `FrogCauldronStageRepo` | 4 | 4 / 0 |  |  |
| 2 | 61 | Summoning Info | 1 | gazebo summoning | `FrogCauldronStageRepo` | 5 | 5 / 0 |  |  |
| 3 | 84 | Bosses | 1 | dungeon enemies | `DungeonEnemyRepo` | 3 | 0 / DungeonEnemy 3 |  |  |

### Events/Idle Skilling Crossover

3,301 bytes; last edited 2025-02-12 by Kiokurashi; linked from 16 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 12 |  | 1 |  | `ItemSourceRepo` | 10 | 10 / 0 | 10 | 1 |
| 1 | 38 |  | 3 |  | store: ExtraSourceData | 9 | 0 / Sources/datarow 9 |  |  |

### Events/Anniversary/2026

1,851 bytes; last edited 2026-09-29 by BigCoight; linked from 2 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 24 | Dig Locations | 2 | dig locations by date |  | 18 | 18 / 0 |  |  |

### Journeyman

3,520 bytes; last edited 2026-09-03 by BigCoight; linked from 25 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 28 | It's Your Birthday Droptable | 1 | It's Your Birthday Droptable | `SlabItemOrderRepo` | 9 | 9 / 0 | 10 | 0 |
| 1 | 56 | It's Your Birthday Droptable | 3 | It's Your Birthday Droptable | store: ExtraSourceData | 9 | 0 / Sources/datarow 9 |  |  |

### Worship

5,954 bytes; last edited 2026-10-02 by BigCoight; linked from 62 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 28 | Totems | 3 | Totems | store: ExtraSourceData | 8 | 0 / Sources/datarow 8 |  |  |
| 1 | 53 | Enemy Color | 1 | worship enemies | `WorshipWaveRepo` | 6 | 6 / 0 |  |  |
| 2 | 77 | Class Usefulness | 2 | class advice |  | 3 | 3 / 0 |  |  |
| 3 | 118 | Worship Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |

### Events/Easter/2021

1,959 bytes; last edited 2026-09-29 by BigCoight; linked from 1 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 7 |  | 1 | event data | events (W3) | 1 | 1 / 0 |  |  |
| 1 | 29 |  | 1 |  | `SlabItemOrderRepo` | 11 | 11 / 0 | 11 | 1 |
| 2 | 54 |  | 1 |  | `MonsterDropRepo` | 5 | 5 / 0 | 5 | 0 |
| 3 | 72 |  | 4 |  |  | 2 | 2 / 0 |  |  |

### Minigames

2,283 bytes; last edited 2026-07-15 by M8theone; linked from 5 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 9 | Bonuses | 1 | minigame rules and bonuses | `MinigameUpgradeRepo` | 4 | 4 / 0 | 4 | 0 |
| 1 | 38 | Bonuses | 1 | minigame rules and bonuses | `MinigameUpgradeRepo` | 4 | 4 / 0 | 5 | 0 |
| 2 | 65 | Gameplay | 1 | minigame rules and bonuses | `MinigameUpgradeRepo` | 4 | 4 / 0 |  |  |
| 3 | 87 | Gameplay | 1 | minigame rules and bonuses | `MinigameUpgradeRepo` | 3 | 3 / 0 |  |  |
| 4 | 106 | Gameplay | 3 | Gameplay | store: ExtraSourceData | 2 | 0 / Sources/datarow 2 |  |  |

### Events/Valenslimes Day

2,271 bytes; last edited 2026-09-29 by BigCoight; linked from 4 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 | Editions | 2 | dig locations by date |  | 4 | 4 / 0 |  |  |
| 1 | 16 | Editions | 3 | Editions | store: ExtraSourceData | 12 | 0 / Sources/datarow 12 |  |  |

### Island Expeditions

6,034 bytes; last edited 2026-10-03 by BigCoight; linked from 43 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 13 |  | 1 | island expeditions | `IslandExpeditionRepo` | 6 | 6 / 0 | 6 | 0 |
| 1 | 61 |  | 1 | island expeditions | `IslandExpeditionRepo` | 10 | 0 / Sources/datarow 10 |  |  |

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

2,177 bytes; last edited 2025-05-13 by Acecow; linked from 11 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 3 |  | 1 | automation arm upgrades | automation arm | 5 | 5 / 0 |  |  |
| 1 | 21 | Miniature Soul Apparatus (MSA) | 1 | Miniature Soul Apparatus bonuses | `MsaBonusRepo` | 9 | 9 / 0 |  |  |

### Coral Reef

2,493 bytes; last edited 2026-10-03 by BigCoight; linked from 12 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 19 | Bonuses | 2 | coral bonuses from every system |  | 14 | 14 / 0 |  |  |

### Gaming

10,088 bytes; last edited 2026-10-03 by BigCoight; linked from 46 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 46 | Imports | 1 | Imports | `GamingImportRepo` | 9 | 9 / 0 | 9 | 0 |
| 1 | 72 | Imports | 1 | gaming imports | `GamingImportRepo` | 3 | 3 / 0 |  |  |
| 2 | 114 | Superbits | 1 | import ranks | the game's formula (a derived table) | 1 | 0 / Sources/datarow 1 |  |  |
| 3 | 119 | Superbits | 1 | guess chances | the game's formula (a derived table) | 1 | 0 / Sources/datarow 1 |  |  |
| 4 | 124 | Superbits | 4 | prose |  | 1 | 0 / Sources/datarow 1 |  |  |
| 5 | 143 | Gaming Bonuses | 1 | snail log | `GamingSnailRankRepo` | 0 | 0 / 0 |  |  |

### The Tome

4,133 bytes; last edited 2026-10-03 by BigCoight; linked from 7 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 76 | Current Leaderboard % Thresholds | 2 | leaderboard thresholds by date |  | 14 | 14 / 0 |  |  |

### Cards

5,543 bytes; last edited 2026-09-13 by BigCoight; linked from 498 articles.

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

3,475 bytes; last edited 2026-10-03 by BigCoight; linked from 29 articles; in W1's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 35 | Food Tiers | 1 | pet food tiers | `CompanionFoodRepo` | 5 | 5 / 0 |  |  |
| 1 | 53 | Food Tiers | 1 | pet food tiers | `CompanionFoodRepo` | 4 | 4 / 0 |  |  |
| 2 | 68 | Food Tiers | 1 | pet food tiers | `CompanionFoodRepo` | 4 | 4 / 0 |  |  |

### Twitch Prizes

1,677 bytes; last edited 2025-02-12 by Kiokurashi; linked from 8 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 |  | 1 |  | `ItemSourceRepo` | 7 | 7 / 0 | 5 | 0 |
| 1 | 26 |  | 3 |  | store: ExtraSourceData | 6 | 0 / Sources/datarow 6 |  |  |

### Cooking

19,180 bytes; last edited 2026-10-03 by BigCoight; linked from 44 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 47 | Leveling Meals | 1 | meal levelling costs | the game's formula (a derived table) | 11 | 11 / 0 |  |  |
| 1 | 220 | Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |

### Giant Monsters

3,774 bytes; last edited 2026-10-03 by BigCoight; linked from 12 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 19 |  | 2 | giant-monster modifiers from every system |  | 1 | 1 / 0 |  |  |
| 1 | 37 | Giant Monster Modifiers | 2 | giant-monster modifiers from every system |  | 3 | 3 / 0 |  |  |
| 2 | 62 | Giant Monster Quests | 2 | giant-monster modifiers from every system |  | 8 | 0 / Sources/datarow 8 |  |  |

### Gold Food Coupon

1,740 bytes; last edited 2026-09-12 by BigCoight; linked from 27 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 3 |  | 1 |  | `SlabItemOrderRepo` | 6 | 6 / 0 | 8 | 0 |
| 1 | 27 |  | 3 |  | store: ExtraSourceData | 6 | 0 / Sources/datarow 6 |  |  |

### Crystal Monster

3,314 bytes; last edited 2025-12-13 by WhallamusDream; linked from 10 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 13 |  | 2 | crystal monster sources from every system |  | 7 | 7 / 0 |  |  |
| 1 | 31 |  | 2 | crystal monster sources from every system |  | 4 | 4 / 0 |  |  |

### Events/Goldrush/2026

1,771 bytes; last edited 2026-09-29 by BigCoight; linked from 2 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 27 | Dig Locations | 2 | dig locations by date |  | 11 | 11 / 0 |  |  |

### Events/Valenslimes Day/2026

2,671 bytes; last edited 2026-09-29 by BigCoight; linked from 2 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 26 | Dig Locations | 2 | dig locations by date |  | 11 | 11 / 0 |  |  |

### The Clamworks

3,524 bytes; last edited 2026-10-03 by BigCoight; linked from 7 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 29 | Active play effects | 2 | active-play effects |  | 9 | 9 / 0 |  |  |

### Character Creation

2,820 bytes; last edited 2026-10-03 by BigCoight; linked from 7 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 5 | Star Sign | 1 | Star Sign | `StarSignRepo` | 4 | 4 / 0 | 4 | 0 |
| 1 | 43 | Starting Hats | 1 | starting hats | `ItemRepo` | 4 | 4 / 0 | 4 | 0 |

### Choppin

2,853 bytes; last edited 2026-10-03 by BigCoight; linked from 159 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 21 | Trees | 1 | trees | `MonsterRepo` | 6 | 6 / 0 |  |  |
| 1 | 39 | Tools | 3 | Tools |  | 1 | 1 / 0 |  |  |
| 2 | 44 | Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |

### Classes

26,175 bytes; last edited 2026-10-03 by BigCoight; linked from 28 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 25 | Beginner | 4 | class descriptions laid out by stage |  | 1 | 1 / 0 |  |  |
| 1 | 42 | Warrior | 4 | class descriptions laid out by stage |  | 1 | 1 / 0 |  |  |
| 2 | 57 | Warrior > Barbarian family tree | 4 | class descriptions laid out by stage |  | 3 | 3 / 0 |  |  |
| 3 | 85 | Warrior > Squire Family tree | 4 | class descriptions laid out by stage |  | 3 | 3 / 0 |  |  |
| 4 | 113 | Archer | 4 | class descriptions laid out by stage |  | 6 | 6 / 0 |  |  |
| 5 | 165 | Mage | 4 | class descriptions laid out by stage |  | 6 | 6 / 0 |  |  |
| 6 | 219 | Secret Class | 4 | class descriptions laid out by stage |  | 3 | 3 / 0 |  |  |
| 7 | 261 | Class Paths | 1 | class paths | `GameClassRepo` | 7 | 7 / 0 |  |  |
| 8 | 289 | Datamined Classes (Spoilers!) | 1 | class paths | `GameClassRepo` | 1 | 1 / 0 | 1 | 0 |

### Dungeons/Crypt of Snakenhotep

4,293 bytes; last edited 2026-10-03 by BigCoight; linked from 21 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 33 | Bosses | 1 | dungeon enemies | `DungeonEnemyRepo` | 2 | 0 / DungeonEnemy 2 |  |  |
| 1 | 44 | Dungeon NPC | 3 | Dungeon NPC | store: ExtraSourceData | 6 | 0 / Sources/datarow 6 |  |  |

### Dungeons/Glacial Basement

2,594 bytes; last edited 2026-10-03 by BigCoight; linked from 9 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 13 | Jobs | 1 | dungeon jobs | `DungeonJobRepo` | 6 | 6 / 0 |  |  |
| 1 | 36 | Bosses | 1 | dungeon enemies | `DungeonEnemyRepo` | 2 | 0 / DungeonEnemy 2 |  |  |

### Forging

3,109 bytes; last edited 2026-10-03 by BigCoight; linked from 31 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 8 |  | 1 | forge upgrades | `ForgeUpgradeRepo` | 6 | 6 / 0 |  |  |
| 1 | 35 | Forge Cards | 3 | Forge Cards | store: ExtraSourceData | 2 | 0 / Sources/datarow 2 |  |  |
| 2 | 42 | Forge Bonuses | 4 | Forge Bonuses |  | 0 | 0 / 0 |  |  |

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

### Talent Book Library

4,350 bytes; last edited 2026-10-03 by BigCoight; linked from 7 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 36 | VIP Bookshelf | 2 | VIP membership sources from every system |  | 7 | 7 / 0 |  |  |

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

1,937 bytes; last edited 2026-03-06 by Rpgmakeracevx; linked from 16 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 16 | Trap Data | 1 | trap boxes | `TrapBoxRepo` | 6 | 0 / Traps/row 6 |  |  |

### Forbidden Traps

1,758 bytes; last edited 2026-03-06 by Rpgmakeracevx; linked from 14 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 15 | Trap Data | 1 | trap boxes | `TrapBoxRepo` | 6 | 0 / Traps/row 6 |  |  |

### Prehistoric Traps

2,101 bytes; last edited 2026-03-06 by Rpgmakeracevx; linked from 11 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 16 | Trap Data | 1 | trap boxes | `TrapBoxRepo` | 6 | 0 / Traps/row 6 |  |  |

### The Gallery

2,339 bytes; last edited 2026-10-03 by BigCoight; linked from 8 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 9 |  | 4 |  |  | 0 | 0 / 0 |  |  |
| 1 | 16 | Trophies | 1 | gallery trophies and nametags | `GallerySlotGradeRepo` | 3 | 3 / 0 |  |  |
| 2 | 34 | Trophies | 1 | gallery trophies and nametags | `GallerySlotGradeRepo` | 3 | 3 / 0 |  |  |

### World Crystals

602 bytes; last edited 2026-03-19 by Crimsonfox; linked from 1 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 1 |  | 1 |  | `ItemSourceRepo` | 6 | 6 / 0 | 7 | 0 |

### Silkskin Traps

660 bytes; last edited 2025-07-07 by Rpgmakeracevx; linked from 12 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 14 | Trap Data | 1 | trap boxes | `TrapBoxRepo` | 5 | 0 / Traps/row 5 |  |  |

### Wooden Traps

700 bytes; last edited 2025-07-07 by Rpgmakeracevx; linked from 20 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 14 | Trap Data | 1 | trap boxes | `TrapBoxRepo` | 5 | 0 / Traps/row 5 |  |  |

### Cardboard Traps

424 bytes; last edited 2025-07-07 by Rpgmakeracevx; linked from 11 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 13 | Trap Data | 1 | trap boxes | `TrapBoxRepo` | 4 | 0 / Traps/row 4 |  |  |

### Events/Giftmas

774 bytes; last edited 2026-09-29 by BigCoight; linked from 69 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 | Editions | 2 | dig locations by date |  | 4 | 4 / 0 |  |  |

### Game Mechanics Stats

1,434 bytes; last edited 2023-02-09 by TerraSleet; linked from 1 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 | Main Stats | 1 | Main Stats | `StatBonusRepo` | 4 | 4 / 0 | 3 | 0 |

### Meaty Traps

1,156 bytes; last edited 2026-03-06 by Rpgmakeracevx; linked from 18 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 14 | Trap Data | 1 | trap boxes | `TrapBoxRepo` | 4 | 0 / Traps/row 4 |  |  |

### Natural Traps

762 bytes; last edited 2025-11-21 by Rpgmakeracevx; linked from 21 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 14 | Trap Data | 1 | trap boxes | `TrapBoxRepo` | 4 | 0 / Traps/row 4 |  |  |

### Steel Traps

981 bytes; last edited 2026-03-06 by Rpgmakeracevx; linked from 23 articles.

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

318 bytes; last edited 2025-07-07 by Rpgmakeracevx; linked from 4 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 12 |  | 1 | enemies that drop the item | `DetDropsRepo` | 4 | 0 / Detdrops 4 | 1 | 3 |

### Weekly Battles

2,064 bytes; last edited 2026-10-03 by BigCoight; linked from 15 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 40 | Shop Rewards | 1 | weekly shop | `WeeklyShopRepo` | 4 | 0 / Sources/datarow 4 |  |  |

### Events/Anniversary

638 bytes; last edited 2026-09-29 by BigCoight; linked from 58 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 | Editions | 2 | dig locations by date |  | 3 | 3 / 0 |  |  |

### Experience pearls

562 bytes; last edited 2025-11-05 by Acecow; linked from 0 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 |  | 1 |  | `SlabItemOrderRepo` | 3 | 3 / 0 | 3 | 0 |

### Glimbo's Swap Meet

737 bytes; last edited 2026-10-02 by BigCoight; linked from 1 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 10 | Glimbo Bonuses | 2 | Glimbo bonus sources |  | 3 | 3 / 0 |  |  |

### Keychains

766 bytes; last edited 2026-10-03 by BigCoight; linked from 50 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 3 | Base Keychain Stats | 1 | keychains | `KeychainBonusRepo` | 3 | 3 / 0 |  |  |

### Secrets

15,538 bytes; last edited 2026-10-03 by BigCoight; linked from 27 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 78 | Chapter 3: Rocklyte | 3 | Chapter 3: Rocklyte | store: ExtraSourceData | 1 | 0 / Sources/datarow 1 |  |  |
| 1 | 151 | Yum-Yum Desert Secrets | 3 | Yum-Yum Desert Secrets | store: UsedinExtraData | 1 | 0 / Usedin/datarow 1 |  |  |
| 2 | 219 | Misc Secrets | 1 | chat commands | chat commands | 1 | 1 / 0 |  |  |

### Catching

2,212 bytes; last edited 2026-10-03 by BigCoight; linked from 126 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 19 | Catching Nets | 3 | Catching Nets |  | 1 | 1 / 0 |  |  |
| 1 | 24 | Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |

### Events/Cropfall

795 bytes; last edited 2026-09-29 by BigCoight; linked from 1 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 7 | Editions | 2 | dig locations by date |  | 2 | 2 / 0 |  |  |

### Mining

2,514 bytes; last edited 2026-10-03 by BigCoight; linked from 104 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 26 | Pickaxes | 3 | Pickaxes |  | 1 | 1 / 0 |  |  |
| 1 | 31 | Mining Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |

### Sailing

7,424 bytes; last edited 2026-10-03 by BigCoight; linked from 48 articles; in done in W2's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 20 | Captains | 1 | captains | `CaptainBonusRepo` | 2 | 2 / 0 |  |  |
| 1 | 100 | Sailing Bonuses | 4 | Sailing Bonuses |  | 0 | 0 / 0 |  |  |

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

185 bytes; last edited 2022-09-08 by Nano; linked from 2 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 6 |  | 1 | enemies that drop the item | `DetDropsRepo` | 1 | 0 / Detdrops 1 |  |  |

### Events/Goldrush

435 bytes; last edited 2026-09-29 by BigCoight; linked from 0 articles; in W3's scope.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 4 | Editions | 2 | dig locations by date |  | 1 | 1 / 0 |  |  |

### Gem to W7 Card

242 bytes; last edited 2026-03-06 by Rpgmakeracevx; linked from 2 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 12 |  | 1 | enemies that drop the item | `DetDropsRepo` | 1 | 0 / Detdrops 1 |  |  |

### Laboratory

3,992 bytes; last edited 2026-10-03 by BigCoight; linked from 49 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 42 | Lab Bonuses | 2 | a skill's bonuses from every system, kept in Templ |  | 1 | 0 / Skillingbonus 1 |  |  |

### Magma Geode Card

237 bytes; last edited 2026-07-05 by Rpgmakeracevx; linked from 7 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 12 |  | 1 | enemies that drop the item | `DetDropsRepo` | 1 | 0 / Detdrops 1 |  |  |

### Pet Egg

267 bytes; last edited 2025-07-07 by Rpgmakeracevx; linked from 7 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 7 |  | 1 | enemies that drop the item | `DetDropsRepo` | 1 | 0 / Detdrops 1 |  |  |

### Quests/dialogue

4,177 bytes; last edited 2026-10-03 by BigCoight; linked from 0 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 96 | Dog Bone | 1 | quest dialogue | `QuestNameRepo` | 1 | 1 / 0 | 1 | 0 |

### Spirit Diamond Card

243 bytes; last edited 2025-07-07 by Rpgmakeracevx; linked from 2 articles.

| # | Line | Heading | Kind | Subject | Repository or need | Rows | Typed / calls | Paired | Not in game |
| ---: | ---: | --- | --- | --- | --- | ---: | --- | ---: | ---: |
| 0 | 12 |  | 1 | enemies that drop the item | `DetDropsRepo` | 1 | 0 / Detdrops 1 |  |  |

## Kind 3: rows that are already data

Every Cargo table that a row template on an article fills, whatever the table's kind (a kind-1 table can also store a row per call).

| Cargo table | Rows stored | Pages storing | Row templates | Articles here | Queried by |
| --- | ---: | ---: | --- | ---: | --- |
| `ExtraSourceData` | 1248 | 66 | Critters/row, Sources/datarow | 45 | Module:SourcesQuery (69 pages) |
| `NormalDropTables` | 1427 | 226 | DropTable, DropTable/append, DropTable/card, DropTable/coin | 34 | Module:SourcesQuery (69 pages), Template:DropTable/display (1 pages), User:Kumouri/sandbox |
| `Achievements` | 268 | 6 | Achievements/row | 6 | none |
| `UsedinExtraData` | 137 | 30 | Prayer, Usedin/datarow | 3 | Module:ItemUsedIn (2287 pages), Module:Usedin (62 pages), Template:TypeUsedIn (9 pages), Template:Usedin/print (1 pages), User:Hascat/sandbox/Template:TwoTypeUsedIn |
| `VendorItems` | 149 | 1 | Vendoritem | 1 | Module:SourcesQuery (69 pages), Template:Fishingaccessory (18 pages), Template:InfoItem (42 pages), Template:InfoStamp (2 pages), Template:ItemInfoboxLayout, User:Kiokurashi/sandbox/archive |
| `EnemyNotes` | 1 | 1 | EnemyNote | 1 | Module:Area (357 pages), Module:Enemy (279 pages) |

Tables whose rows are drawn by a query, module or DPL: 33, on Bestiary/Table (9), Tools (7), Weapons (5), Drop Rate (2), Fishing (2), Tokens (2), 3D Printer (1), Catching (1), Choppin (1), Mining (1), Smithing (1), Stamps (1).

## Kind 4

- judged: heading, columns or position: 23 tables
- layout table (no wikitable class): 22 tables
- no data rows: 11 tables
- judged: every other table on the page: 6 tables
- patch notes: 6,261 tables on 847 articles

## Not measured

- Values beside the names: a kind-1 table is paired with its repository by the row's subject, not cell by cell. A row present on the page may still carry a wrong number.
- Tables in namespaces other than the main one, including data kept in `Template:` pages that an article transcludes (`Template:Skillingbonus/…`).
- Page views: *linked from* counts main-namespace articles linking to the page, the only readership figure the API gives here.
- The last edit is the article's; the API gives no per-table history.
<!-- generated:end -->
