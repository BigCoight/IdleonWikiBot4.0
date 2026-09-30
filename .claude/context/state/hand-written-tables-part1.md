# W16 Part 1: the design and the order

Read-only. Measured 2026-09-30 on build 1.22 and the live wiki
(`w6_inventory.py --refresh`, then `table_catalogue.py`). Nothing is built
until the questions at the end are answered.

## What there is

The re-measure reproduces the committed catalogue exactly: **5,522** hand-written
rows in **605** tables on **174** articles; **3,625** rows have a repository
held. The brief's 5,115 / 584 / 161 are an earlier count.

By who may draw them now:

| Owner | Rows, repository held | Rows, no repository | Draws them |
| --- | ---: | ---: | --- |
| W16, pages free now | 2,697 | 730 | Part 2 (held), Part 3 (Task 10's) |
| W13's pages (Research, Farming, Cooking, Breeding, Dungeons, Gaming) | 288 | 601 | W13's tables by W13; the rest by W16 after W13 merges |
| W18's pages (six `{{Boss}}` pages, four world bosses) | 91 | 0 | W18 |
| Events (W3's pages) | 547 | 3 | question 2 |
| Caverns, Sailing (W2) | 2 | 21 | nobody: W2 decided them |

## The catalogue's repository column is a candidate, not a pairing

Of the 297 held tables, the inventory paired 109 by name and 58 by words;
**83 are unpaired and 47 have no pairing method**. Measured against the live
rows, several assignments are wrong:

| Table | Catalogue says | Measured |
| --- | --- | --- |
| Gem Shop #10 "Quality Obol Stack", 137 rows | `GemShopRepo` | 136 `{{Sources/datarow}}` store calls at the page's foot, not a visible table |
| Gem Shop #11, #12, 7 rows | `GemShopRepo` | "Retired Hats" and one retired good: shop items the current build no longer sells |
| Bosses, Bosses/en, Bosses/fr, 18 rows | `MonsterDropRepo` | prose descriptions of each boss: the wiki's own |
| Quests/dialogue #1, #3, #7, #14 | `StatBonusRepo`, `SlabItemOrderRepo`, `GamingSnailRankRepo` | NPC quest dialogue |
| King Doot, 17 rows | `NpcRepo` | a boss's `{{Dialogue/row}}` lines |
| Set Bonuses, Salt Lick, World Crystals, Gold Food Coupon and 8 more | `SlabItemOrderRepo` | the Slab is every item; it names the rows' items, not the table's repository |

**Rule for Part 2:** a family is paired by a script against its repository
before any code, and the counts are reported (paired, spelt otherwise, not in
the game, wiki-only). The six families below are paired already.

## The shape, for every family

W6's shape, unchanged:

- `core/wiki/subjects/<subject>.py` builds `Module:<Subject>/data.json` from
  repositories only; `data_pages.pages()` lists it.
- `Module:<Subject>` draws each table through `Module:GameTable`
  (`T.draw`, `T.amount`, `T.chance`, `T.text`, `T.area`), one `{{#invoke}}`
  per table.
- The wiki's own facts go on `Data:<Subject> Notes` as `{{TableNote}}` calls,
  word for word, counted before and after.
- **The live design is kept**: headings, columns, classes, and each table's
  collapsed state as the live page has it (The Button's tables 2 to 5 are
  `mw-collapsed` now; they stay so).
- Every amount through `{{Numdisplay}}`, every probability through
  `{{Chancedisplay}}`, chosen per field; an exact price in full.
- Every map name through `{{Area}}` (`T.area`).
- A Cargo store a replaced row template filled is kept where something reads
  it (named per family), by a store call from the module per row.

## Families, in the proposed order

### 1. The Button (500 rows, 5 tables, one page)

- **Repository:** `ButtonTaskRepo`. Press *n* is task
  `Research[39][(n-1) mod 100] mod 57`; the requirement is
  `ceil(scaling.at(n-1))`, as the game's `Button_Task` and `Button_REQ` do.
- **Paired: 490 of 500 exactly** (description and requirement). The other 10
  (presses 42, 82, 142, ...) differ only in the text: the game writes
  "the **4rd** type of Arcane Cultist Tachyon", the wiki "4th".
- **Gap: the Bonus column.** The game computes it in code
  (`_customBlock_Minehead("Button_Bonuses")`): press *n* adds
  `"2 3 2 2 4 5 4 25 5"[floor((n-1)/5) mod 9]` to one of nine bonuses, labelled
  on screen `}x Res. XP`, `}x Minehead`, `}x Sushi`, `}x Arti. Odds`,
  `}x Xtra`, `}x Spelunk`, `}x Cooking SPD`, `}x Crop Evo`, `+{% Class XP`.
  No repository holds the list (question 5).
- **Module:** `Module:Button`, `Module:Button/data.json`, `Data:Button Notes`.
  No Cargo; no row template.

### 2. Post Office (206 rows: Post Office 12 tables, Post Office/calculator 2)

- **Repositories:** `PostOfficeOrderRepo` (orders, rewards),
  `PostOfficeBoxUpgradeRepo` (upgrade tabs), `PostOfficeStreakRepo`
  (Task 10: the four streak tables, Part 3).
- **Paired: orders 118 of 118, rewards 88 of 88**, by name and order; base
  quantities 118 of 118 and 87 of 88 (the wiki's Peanut row is typed
  `Peanut||50`, shifting its cells).
- **Wiki-only:** each reward's two further cells (`13.6`, `0` on Armor
  Upgrade Stone I) are in no repository; the game's reward increment is `0`.
  Carried as notes, or question 4.
- **Cargo:** `{{Orders/rowR}}` stores `PORewards` and calls `{{ItemSource}}`.
  `PORewards` is read by `Module:SourcesQuery` (item infoboxes: `InfoItem`,
  `InfoCard`, `ItemInfoboxLayout`, `EnemyDropTable` and others). The drawn table
  keeps that store (question 3). `{{Orders/rowO}}` calls `{{Usedin/datarow}}`.
- **Module:** `Module:PostOffice`, `Data:Post Office Notes`.

### 3. Colosseum (189 rows, six pages)

- **Repository:** `ColosseumRepo`.
- **Paired, waves:** 15, 15, 15, 15, 25 and 50 waves against the wiki's
  16, 16, 16, 16, 26, 51 rows (each plus a Total row). The wiki merges a
  monster's groups within a wave (Molten wave 1: Suggma 8 + 14 = 22).
- **Gap, point thresholds (8 rows a page):** the chest thresholds are a code
  rule, not a list: bronze at `c6 * s^5` (s = 0, 1, 2), silver at
  `c7 * (s+1)^4` (s = 0, 1), gold at `c8 * (s+1)^2`. Molten's
  `800K, 3M, 7M` give the wiki's 0, 800K, 25.6M; 3M, 48M; 7M, 28M, 63M.
  The exponents are in no repository (question 5).
- **Row templates:** `Colosseumwave/row`, `row2`, `head`; no Cargo.
- **Module:** `Module:Colosseum`, one `{{#invoke:Colosseum|waves|Molten}}` per
  page.

### 4. NPC and boss dialogue on free pages (Quests/dialogue 86, King Doot 17, Architect Toucan 2, Mobile Phone 1)

- **Drawn by what exists:** `{{NPCDialogueTable|npc=...}}` reads the
  `NPCDialogue` Cargo table the bot fills. No new module.
- **Quests/dialogue** (last edited 2020-11-18) groups each NPC's lines by
  quest; `NPCDialogueTable` draws every line in the game's order. Paired in
  Part 2 line by line.
- **King Doot** is a boss: its lines are `DialogueLineRepo`'s, not `NpcRepo`'s.
  Paired in Part 2; a gap if `DialogueLineRepo` does not hold them.
- W18 owns Massive Troll, Emperor and Kattlekruk's dialogue tables.

### 5. Dungeon subpages (160 rows)

- Crypt of Snakenhotep (rooms 40, enemies 15, bosses 3, Snakenhotep's
  dialogue 9), Glacial Basement (jobs 18, Ice Dollar Store 6, enemies 6,
  bosses 3), Grandfrog's Gazebo (enemies 8, bosses 4, dialogue 4), Keychains
  (32), the Grandfrogger pages' summoning items (12).
- **Repositories:** `DungeonRoomRepo`, `DungeonJobRepo`, `DungeonEnemyRepo`,
  `DialogueLineRepo`, `SlabItemOrderRepo` for the
  summoning items (a candidate only). The Gazebo's summoning tables are Task
  10's (`FrogPartRepo` and others), Part 3.
- **Keychains (32 rows) has no repository.** The catalogue's
  `KeychainBonusRepo` is a name in `w6_inventory.py`'s hand judgements
  (line 1363); no such class exists. The page moves to the gaps (question 5).
- **Enemies** are `{{DungeonEnemy}}` portable infoboxes, one per monster, not
  a table: the module writes the same calls from `DungeonEnemyRepo`.
- **Module:** `Module:Dungeon`. The `Dungeons` page itself is W13's until it
  merges.

### 6. Card packs (Gem Shop's five odds tables 52, six pack pages 208)

- **Repository:** `CardPackRepo`, 920 outcomes over five packs
  (`CardPack1` 45 outcomes, 3 passes; `CardPack2` 140, 4; `CardPack3` 315, 4;
  `CardPack4` 300, 3; `CardPack5` 120, 4).
- **Not paired yet.** Summed per card, `CardPack1` matches none of the
  Newbie Card Pack's 33 rows: most outcomes are a random card of a set
  (`family`, `item_computed`), which the subject expands to cards through
  `CardSetRepo`; the direct outcomes (Amarok: wiki 0.0125, repository 0.039
  over three passes) differ by the pass rule. The wiki's rate is per card
  drawn; which pass it averages is settled in Part 2 before any code.
- **Wiki-only:** each pack page's Notes column.
- **Module:** `Module:CardPack`. The pack pages are item pages
  (`{{ItemInfobox}}`); only the table is replaced.

### 7. Events/Shop (45 rows)

- **Repository:** `EventShopHistoryRepo`: 56 upgrades, 8 editions.
- **Paired by name:** 39 of the wiki's upgrades are in the repository;
  `More Storage` is not; 17 of the repository's are not on the page.
- **The Source column does not pair.** The repository's editions are one per
  archived build whose lineup changed, keyed by the server's event key
  (`LovelyDovey`, `SummerFunner`); the wiki lists every event that sold the
  upgrade. Golden Tome: wiki "Summer Break (2024), Anniversary (2025),
  Valenslimes Day (2026)", price 25; repository `1.06 LovelyDovey 25`,
  `1.19 SummerFunner 35`. Question 6.
- **Module:** `Module:EventShop` (`Module:Events/data.json` is W3's per-event
  page).

### 8. The rest of the free pages, by rows (about 1,500 rows)

Each paired by script at its turn; the order is by rows:

| Family | Pages (held rows) |
| --- | --- |
| World 7 | Mr Minehead's Depth Charge opponents (32), Coral Reef (26), Bubba (12), The Clamworks (9) |
| Account upgrades | Arcade rewards (58), Weekly Battles (27), The Tome (23), Glimbo's Swap Meet (22), Guilds tasks (20), Killroy's Skull Shop (4) |
| World 3 | Trapping and the ten trap pages (76), Worship (38), Construction flags (20), Atom Collider (16), Salt Lick (10) |
| World 4 | The Rift (78), Laboratory (48) |
| Maps and mechanics | Portal Requirements, Random Events, Secrets, Twitch Prizes, Game Mechanics Stats (149) |
| Items, cards, obols | Cards (sets), Set Bonuses, Obols, Storage, Vendors, World Crystals, Experience pearls (55) |
| Other | Star Signs and Character Creation (64), Classes and Codex (56), Alchemy Liquid Shop (44), Divinity (20), Summoning and Farming/Market (19), Smithing, Forging, Fishing (78), Talent Book Library (7), Gold Food Coupon (6) |
| Item pages | 21 item pages' "enemies that drop it" tables (65), from `Module:ItemSource/data.json` |

Then the non-W13 tables on W13's pages, after W13 merges; then Part 3.

### Part 3: Task 10's repositories (about 1,160 rows)

As `hand-written-tables-plan.md` lists them, after `main` (Task 10 at
`9c8d835`) is merged into this branch. Blocked, not drawn: cog names and roll
odds, obol rerolling. Crops and Cooking's ribbons are W13's.

### The `{{Area}}` sweep

Every table drawn here writes map names through `T.area`. The sweep of the
published modules (W1, W2, W6, W11, W13, W14, W15) is measured at the start of
Part 2 and shown per module before any edit; `Module:Enemy` waits for W18, the
W13 modules for W13.

## Questions

1. **Order.** Proposed: by rows on free pages (The Button, Post Office,
   Colosseum, dialogue, dungeon subpages, card packs, Events/Shop, the rest).
2. **Events**: 48 event tables (547 held rows) in this task, or W3's
   follow-up?
3. **Row templates and Cargo stores** a drawn table no longer calls
   (`Colosseumwave/*`, `Orders/rowO`, `Orders/rowR`): kept, or listed for the
   maintainer to delete? A store with a reader (`PORewards`) is kept filled
   from the module.
4. **Values the game contradicts**: the game's value published, the change
   listed in the report?
5. **Repositories**: may this task build the gaps it finds (The Button's
   bonuses, the Colosseum thresholds), as W6, W13 and W15 may, or do they go
   to the Master Architect?
6. **Events/Shop's Source column**: the repository's editions, or the wiki's
   list of events carried as notes?
7. **The game's typos** (The Button's "4rd", 10 rows): the game's text, or the
   wiki's correction carried as a note?
