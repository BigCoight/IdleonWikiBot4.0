# Wiki tables the bot could fill

Swept 2026-09-06 against the live wiki and a `1.21` build. Read-only throughout:
`action=cargotables`, `cargofields`, `cargoquery`, `list=search`, `prop=revisions`
and `prop=transcludedin`. Nothing was written.

## What is there

The wiki declares **32 Cargo tables**. Ten of them are already ours — `Companions`,
`CompanionNotes`, `Talents`, `TalentTabs`, `TalentNotes`, `GemShop`, `GemShopNotes`,
`Tome`, `TomeNotes` and the retired `GemshopData`. The other **22 are filled by
editors typing template calls**, and are what this note is about.

Three of ours are built and not yet pasted, so they do not appear on the wiki at
all: `QuestStore`, `NPCStore` and `DialogueStore`.

## The shape that matters

The 22 split into two kinds, and the kind decides both the staleness and the fix.

**A table stored from one page.** One editor types every row into a single page,
and nobody has opened it since. `SlabOrder` is 1,847 rows on `Template:SlabOrder`,
last edited **2023-01-20**. These are the stale ones, and they are the ones our
architecture replaces cleanly: a data page plus a store template, no article
touched.

**A table stored from one page per thing.** `Items` is 1,689 rows across 1,689
article infoboxes. These are *accurate* — measured below — because each row is
maintained by whoever cares about that article. Their gap is coverage, not
correctness, and closing it means adding infoboxes to articles, which is a
different and much larger job.

| Table | Rows | Stored from | Last edited | Read by |
|---|---|---|---|---|
| `SlabOrder` | 1,847 | 1 page | **2023-01-20** | 16 pages |
| `DefenseList` | 77 | 1 page | **2023-03-24** | `Template:InfoEnemy` |
| `DetailedRecipes` | 194 | 1 page | **2024-04-17** | `Module:RecipeDetails` |
| `PORewards` | 88 | 1 page | 2025-05-16 | `Module:SourcesQuery` |
| `VendorItems` | 149 | 1 page | 2025-12-06 | 5 pages |
| `AreaData` | 135 | 1 page | 2026-03-24 | `Module:AreaMapDisplay` |
| `AnvilCraft` | 412 | 7 pages | 2026-03-06 | 7 pages |
| `Achievements` | 268 | 6 pages | 2025-06-12 | — |
| `Items` | 1,689 | 1,689 pages | 2025-07-07 median | 45 pages |
| `Enemies` | 132 | 132 pages | 2025-11-21 median | `Data:DefenseValues` |
| `Cards` | 275 | 275 pages | 2025-07-07 median | 5 pages |
| `Stamps` | 128 | 128 pages | 2025-07-07 median | 4 pages |
| `NPCs` | 116 | 116 pages | 2025-08-28 median | 2 pages |
| `Quests` | 346 | 94 pages | 2025-08-28 median | 8 pages |
| `Fishing_Accessories` | 30 | 30 pages | 2025-07-07 median | 5 pages |

`ItemSources` (2,041), `ExtraSourceData` (1,230), `NormalDropTables` (1,376),
`RareDropTables` (490), `UsedinExtraData` (581) and `item_sources` (233) are the
sources-and-drops family. They are not measured here: they are one subject, they
are the biggest thing on the wiki, and the used-in table was already agreed as
its own job.

## The todo list, in the order I would do it

### 1. `SlabOrder` — 1,734 of 1,847 numbers are wrong

The Picture Book's ordering. The game ships it as a bare list of internal names
where **an entry's position is its whole content**, which is as mechanical as
data gets.

Measured: of the 1,846 rows that pair with an item we hold, **112 agree and
1,734 do not**. It is not 1,734 mistakes — it is **one insertion**. The wiki is
correct through position 112, and from `Redox Salts` at #113 onwards every row is
short by exactly two, because the game inserted two items and nobody renumbered
1,700 hand-typed lines. A further **84 items are missing** and one (`Pet Egg`) is
gone from the game.

Sixteen pages query it, so those numbers are on screen today.

- [ ] `SlabItemSortRepo` → `Data:SlabOrder` + `Module:SlabOrder`, the six-page shape
- [ ] `Template:SlabOrderTable` beside `Template:SlabOrder`, so nothing breaks
- [ ] Check the 84 additions against the 1.21 list before publishing

### 2. `DetailedRecipes` — 216 of 410 missing, and our numbers are already proven

One page, `Data:RecipeDetails`, untouched since **2024-04-17**. It holds 194 of
the 410 craftable items we hold a full breakdown for. Nothing on it is wrong —
it simply stops.

**The confidence here is unusually high.** The wiki's `Items.sellprice` for a
craftable is not the game's sell price at all: it is the summed value of the
item's materials. I checked our `DetailedRecipe.totals` against that column for
every craftable on both sides — **409 of 409 agree exactly**, to the coin. Our
breakdown already reproduces the wiki's own convention.

- [ ] `RecipeRepo.detailed_recipe` → `Data:DetailedRecipes`
- [ ] Keep `Module:RecipeDetails`'s output shape; it is what reads the table

### 3. `VendorItems` — 149 rows, and we hold exactly 149

One page, `Vendors`. Our `VendorRepo` holds **149 stock entries across 9 vendors**
and the table has **149 rows**. A structural match that exact is worth taking
while it lasts.

**Eleven cells hold an internal name rather than a real one** — `BoneJoePickle`
and friends are reaching readers. Our side has the id and can resolve it.

- [ ] Resolve `VendorStock.item` through `ItemRepo` and publish
- [ ] The 11 raw ids are the visible defect; lead with them

### 4. `Enemies` — 255 missing, 126 of them already have a page

The 132 rows that exist are **good**: Health agrees on 122 of 128, Attack 123,
Defence 123, EXP 122, Speed 125. Most of the rest are the wiki deliberately
writing `Variable` or `Special` where the game has a number, which is an
editorial choice, not an error. One real disagreement: `Ancientfish` EXP, wiki 1
against the game's 2.8e13.

The gap is coverage. Of the 255 enemies with no row, **126 already have an
article**, 21 are redirects, and 108 have no page at all.

- [ ] The 126 with pages are the actionable set — an infobox each
- [ ] The 108 without pages are article-writing, not a data job

### 5. `DefenseList` — 3.5 years old and on every enemy page

77 rows on `Data:DefenseValues`, last edited **2023-03-24**, read by
`Template:InfoEnemy` — so it is behind the defence figure on every enemy article.

**I have not confirmed we hold this.** It is `AttackVal`/`DefenseVal`/
`CrystalDefense`, which reads like a curve rather than a table, and task 83 has
just moved curves into `models/common/scaling.py`. Worth ten minutes before it
goes on a list as ready.

### 6. `AreaData` — 33 missing, but only half of it is ours

135 rows on `Worlds`, feeding `Module:AreaMapDisplay`. We hold 163 areas against
their 135; 33 are missing and 5 are ours-under-another-name (`Efaunts Tomb`,
`Chillsnap Colosseum` against our `Coldsnap Colosseum`).

**Do not automate this one whole.** `x`, `y`, `Size` and the two colour columns
are hand-placed so the world map draws correctly. Those are an editor's work and
generating them would wreck the map. Only `Area`, `World` and `ID` are ours.

## Near enough to leave alone

Measured and found current. Listed so nobody re-measures them.

- **`AnvilCraft`** — 410 rows on both sides, none missing, none extra. `EXPGiven`
  and `CraftNum` agree on all 410, `LevelReq` on 408. The two exceptions look
  like real drift: `Demented Emperor Opal` wiki 86 against the game's 76, and
  `Bramble of the Emperor` 90 against 80. Seven pages, well tended.
- **`Cards`** — `Bonus`, `TierAquirements` and `Category` agree on all 271 shared
  rows, `CardOrder` on 270. Two cards missing (`Crystal Cuttlefish`,
  `Verminous`), four on the wiki the game no longer has.
- **`Stamps`** — 128 both sides, 126 paired. Missing `Forge Stamp` and
  `Kruker Stamp`; carrying `Apple Stamp` and `Smartas Smithing Stamp`.
- **`Items`** — values are fine. Excluding craftables, `SellPrice` agrees on
  **1,132 of 1,134** and `Type` on 1,643 of 1,654. The 394 items with no row are
  mostly stamps, which live in `Stamps` and are not missing at all.
- **`Achievements`** — 263 paired, and **five have been renamed in the game**:
  `I LOVE These Pets` → `Mobs`, `I Like This Pet` → `Mob`, `Petless` → `Mobless`,
  `Big Frog Sad` → `Big Frog Big Sad`, `This is Summoning!` → `This, is,
  Summoning!`. A five-row fix, not a migration.

## Two traps this sweep walked into

Both are worth keeping, because the next sweep will meet them again.

**A derived column looks exactly like a stale one.** `Items.SellPrice` first
measured as 411 rows wrong, concentrated in equipment. It is not wrong: for a
craftable the wiki stores the summed material value, and it matches our own
totals on 409 of 409. Comparing a column means knowing what the column means.

**A normaliser can invent a disagreement.** Enemy `Health` first measured as 27
rows wrong because the wiki writes `2.5e+16` and the reader took `2.5`. Read
properly it is 6, and four of those are the wiki writing `Variable` on purpose.
