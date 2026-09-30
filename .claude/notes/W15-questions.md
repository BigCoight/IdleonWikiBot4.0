# W15 — Enemy pages: questions for the maintainer

Measured 2026-09-30 on 1.22 and the live wiki. Nothing has been written to the
wiki. Each question gives the evidence, the options, and a recommendation.

## Inventory in brief

| Kind | Pages | Matched to a 1.22 monster |
| --- | ---: | --- |
| `{{InfoEnemy}}` | 140 | 136; no monster for Ghost (Event), Purple Demon, Purple Mushroom (tutorial), Valentslime |
| `{{Boss}}` | 6 | 6 (difficulty A only; each page covers A, B and C) |
| `{{InfoDungeonEnemy}}` | 25 | 23 |
| `{{SkillNode}}` | 46 | 29 |
| Colosseum chests, obol stacks, Fishing | 9 | — |
| `DropTable1` … `SuperDropTable7` | 49 | 49 (fill `RareDropTables`) |

- **Game order (146):** 132 have a page. 14 do not: 12 boss difficulties,
  Verminous (`fm_rat`), and Bandit Bob, whose page is an NPC page
  (`{{NPCInfobox}}`). `EnemyRepo` holds 412 in 1.22.
- **Infobox stats** (attack, health, defence, speed, exp, respawn) match 1.22
  exactly on every regular monster. Every difference is on a crystal, an event
  monster, a miniboss, or a typo (Ancientfish `area=fillername`, `exp=1`).
- **Drop rows on the 136 monster pages:** 810 rows; 762 match exactly, 10
  differ, 23 wiki-only (15 World 6 premium hats at about 1e-7, Egg Capsules,
  Dootophone, a duplicated Slime Sludge), 15 game-only (8 zero-chance coin
  placeholders, 6 rows at 1e-9 or 2e-9).
- **Quest gates:** 22 pages carry `special=` rows; every gate matches the
  game's quest column.
- **Wiki-only text:** 17 `notes=` (7 are `{{CrystalNotes}}`); 5 pages hold more
  than 60 bytes outside the infobox and drop table.
- **Free titles:** `Module:Enemy`, `Module:Enemy/data.json`,
  `Template:EnemyInfobox`, `Template:EnemyNote`, `Template:EnemyDropTable`,
  `Template:BossInfobox`, `Data:Enemy Notes`.

### Readers of the old Cargo tables

| Table | Rows | Stored by | Read by (transclusions) |
| --- | ---: | --- | --- |
| `Enemies` | 132 | `{{InfoEnemy}}` | `Module:Area` (346 area pages) |
| `NormalDropTables` | 1,392 | `{{MainDrops}}` via `{{DropTable}}` (225 pages) | 49 DropTableN pages; `Module:SourcesQuery` via `InfoItem` 43, `Fishingaccessory` 30, `InfoCard` 4, `InfoStamp` 2, `SourceCargoStore` 4; the infobox's Weakness line and Master Classes table; `DropTable/display` 1 |
| `RareDropTables` | 490 | `{{RareDropTable}}` (45 DropTableN pages) | `{{DropTable/append}}` (179 pages); `Module:SourcesQuery` |
| `DefenseList` | 77 | `Data:DefenseValues` | `{{InfoEnemy}}` (Def for 0); `DefenseScaling` (1 page) |

## 1. Which enemies get a page

**Recommended:**

- Migrate the 140 `{{InfoEnemy}}` pages and the 6 boss pages.
- Create Verminous only on the maintainer's word.
- Bandit Bob stays an NPC page.
- The 4 pages with no 1.22 monster stay on `{{InfoEnemy}}`, untouched.
- Dungeon (25), skill-node (46) and colosseum pages are later tasks. They use
  other infoboxes, and their drops largely come from game code rather than
  tables: "Flurbo" is the game's "Dungeon Credits Flurbo Edition", and dungeon
  cards have no table row.
- Pets, champions, runes and event boxes get no pages.

## 2. Bosses

Evidence (`BossDetailRepo` against the `{{Boss}}` pages):

| Boss | Wiki | Game |
| --- | --- | --- |
| Amarok, difficulty A health | 30,000 | 60,000 |
| Efaunt, difficulty A health | 1,000,000 | 4,000,000 |
| Emperor, difficulty A health | 200,000,000,000,000 | 1,000,000,000 |
| Kattlekruk, A / B / C health | 1e11 / 2.5e12 / 1e15 | 1e9 / 1e9 / 1e9 |

- Bosses 1–3: difficulties B and C match.
- Bosses 4–6 in the game's section are filler: all read 1,000,000,000 HP, and
  their damage lists copy Efaunt's.
- Of the 145 drop rows on boss pages, 84 belong to difficulties B and C.

**Recommended:**

- One page per boss, as today.
- `{{BossInfobox}}` with the three difficulties side by side, and one drop
  table per difficulty.
- The 12 difficulty monsters get no pages; navigation links to
  `Amarok#Chaotic`.
- Weekly bosses stay out of this task: the `weekly_battles` subject covers
  them.
- Bosses 4–6 stats wait for a code fact (question 5). The section's
  1,000,000,000 is a sentinel and is not published.

## 3. Shared tables on an enemy page

| Option | Frog → DropTable1 → Copper Band |
| --- | --- |
| (a) inline, as today | separator row "x1: 1 in 263", then `Copper Band … 1 in 32.9 K` (0.0038 × 0.008) |
| (b) one linked row | `DropTable1 … 1 in 263`; contents on the DropTable1 page |

The item pages already publish the same route: `ItemSourceData` holds Frog →
White Headband at 0.000038 via DropTable1.

**Recommended: (a).** It is what readers see today, and its figures are the
same effective chances the item pages publish. The acceptance criterion
(enemy-page chances match the item pages') holds only under (a).

## 4. The old tables

Retiring any of them now means editing `Module:Area` (W11's module, 346
pages), `Module:SourcesQuery` (83 item pages still on old templates) and the
49 DropTableN pages.

**Recommended:**

- The new infobox and drop table go on storing `Enemies` and
  `NormalDropTables` in the same columns until those readers move, so nothing
  breaks mid-migration.
- `RareDropTables` and `DefenseList` are left alone.
- Retirement is its own task, after the old item templates are gone.

## 5. Building repositories and code facts

Gaps found:

- the crystal stat multipliers (the wiki uses ×2.5 attack, ×15 HP, ×30 EXP);
- the Weakness formula (`round(coin / 17) % 4`, from `Module:MobWeakness`);
- bosses 4–6 stats;
- the World 6 premium-hat drops (15 rows);
- the Dootophone and Egg Capsule rows;
- the world for the 30 monsters on no map (for minibosses, the card set's
  category gives it).

**Recommended:** yes, W15 builds them, as W6, W13, W14 and W3 may.

## 6. Area

The game lists every map whose AFK target is the monster; 18 monsters have
more than one.

| Monster | Wiki `area=` | Game (`MonsterMapRepo`) |
| --- | --- | --- |
| Frog | Froggy Fields | Froggy Fields, Dewdrop Colosseum, Grandfrog's Backyard, Grandfrog's Gazebo |
| Poop | Poopy Sewers | Poopy Sewers, The Office |

Options:

- (a) all maps;
- (b) the first map only;
- (c) the first map as "Area", the rest on a second line, "Also the AFK target
  on".

**Recommended: (c).** True to the game without implying that Frog lives in a
colosseum. `Module:Area` lists enemies by this field, so colosseum pages gain
entries under (a) or (c).

## 7. Values the wiki writes as `Variable`, `Special` or `n/a`

12 monsters: 7 crystals and 5 event monsters. The game's numbers are base
values its code scales.

| Monster | Wiki | Game base |
| --- | --- | --- |
| Crystal Carrot | attack Variable, HP Variable, respawn n/a | 0, 1, 35 |
| Shell Snake | attack Variable, HP Variable | 22, 170 |

**Recommended:** publish the game's base numbers, with a `scaled` flag from a
code fact that makes the infobox say "Variable" instead. Until question 5 is
settled, these 12 stay as they are.

## 8. Navigation

16 `nextenemy` and 18 `prevenemy` values differ from the game's card order.
The navigation bar is drawn from `Module:EnemyNav/data`, a list written by
hand in 2024.

**Recommended:** the game's card order, one walk per card category. The data
replaces `Module:EnemyNav/data`, and the navigation bar module keeps drawing.
Crystals and minibosses then sit where the game's card set puts them: Crystal
Carrot between Nutto and Wood Mushroom, not where the wiki has it today.

## Rule taken unless overruled

Data rows are keyed by internal id, with an explicit page title. Three
internals share "Trench Fish" (`w7b1`, `Fish14`, `MotherlodeFISH`), so the one
that owns the article is named in overrides.
