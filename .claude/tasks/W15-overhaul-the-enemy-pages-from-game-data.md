# Task W15 — Overhaul the enemy pages from game data

**Model:** Opus · **Size:** L · **Touches:** `core/wiki/subjects/`, `wiki/`, enemy and boss articles, the enemy Cargo tables and their readers

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.** The
shape is the one the item and NPC pages took:
[`notes/item-implementation-plan.md`](../notes/item-implementation-plan.md), and
the NPC migration (`.claude/scratch/npc_migrate.py`, W1–W9's archive entries).

## What and why

The maintainer asked to overhaul the enemies the same way as the items and
NPCs. Every fact on an enemy page is typed by hand today, and the bot holds the
game's own answer for almost all of it.

## What there is, measured 2026-09-30 on 1.22 and the live wiki

**The wiki:**

| Piece | Where | Size |
| --- | --- | --- |
| `{{InfoEnemy}}` | 140 articles | stores `Enemies`, 132 rows: image, attack, accuracy, health, defence, speed, world, areas, EXP, respawn, `defence0` |
| `{{DropTable}}` rows and `/head`, `/coin`, `/card`, `/talent`, `/append` | 179 articles | rate and quantity typed per row; a shared table is a bare `{{DropTable/append\|DropTable1\|0.0038\|1}}` |
| `{{Boss}}` | 6 articles | its own layout |
| `{{Detdrops}}` | 21 articles | — |
| Cargo `NormalDropTables` | 1,392 rows | `DroppedItem`, `DropSource`, `DropRate`, `DropQuantity`, `Recipe`, `SpecialText` |
| Cargo `RareDropTables` | 490 rows | the shared tables' contents |
| Cargo `DefenseList` | 77 rows | read by `{{InfoEnemy}}` |

A typical page (`Frog`, 817 bytes) is one `{{InfoEnemy}}` with 13 typed
parameters and 11 typed drop rows, including quest-gated rows
(`special=([[Picnic_Stowaway#…]])`).

**The bot:**

| Repository | Rows | Holds |
| --- | ---: | --- |
| `EnemyRepo` | 413 | details, drops, map data, navigation, boss |
| `EnemyNavRepo` | 146 | the game's monster order: previous and next, crystal and its name, whether it has a card |
| `MonsterDropRepo` | 365 | each monster's drop list |
| `DropTableRepo` | 49 | the shared drop tables |
| `DropTableSourceRepo` | 44 | which monster reaches which table, with rolls |
| `BossDetailRepo` | 18 | the bosses |
| `MonsterMapRepo`, `MapSceneRepo` | 327 | the maps a monster stands on |

The item pages already draw every monster drop from these, through
`ItemSourceData` (the drop routes and rolls: "Amarok (via DropTable3, 2
rolls)"). The enemy page is the same data seen from the monster's side.

**Coverage:** 136 of the 146 monsters in the game's order have an
`{{InfoEnemy}}` page; about 20 do not. The other 267 of `EnemyRepo`'s 413 are
not in that order: crystals, dungeon and event monsters, resource nodes,
bosses, and entries the maintainer has doubted are real monsters.

3.0-style page writers exist in `core/wiki/enemy.py` and
`core/wiki/drop_tables.py`. Use their findings, and the new arrangement
replaces them.

## How it runs: three parts, one task

1. **Part 1, read-only: the inventory and the design.** Every enemy article and
   what it carries: the infobox fields; the drop rows, measured against
   `MonsterDropRepo` and the shared tables row for row; the wiki-only facts
   (notes, quest-gated rows, strategy text); the boss pages; and every reader of
   the four Cargo tables. Also which of the 413 get a page (question 1). **This
   is a stop**, shown with the questions.
2. **Part 2: the data layer and the templates, on the sandbox.**
   - `Module:Enemy/data.json` from its own subject module: stats, world and
     areas from the map data, crystal, card, navigation, image.
   - The enemy's drop list: its own drops, and each shared table it rolls, with
     the route and rolls as the item pages show them.
   - `{{EnemyInfobox}}`, an enemy drop table drawn from data, `{{EnemyNote}}`
     for what only the wiki knows, and the boss form.
   - Every chance through `{{Chancedisplay}}`, every amount through
     `{{Numdisplay}}`.
   - Shown on the sandbox beside the live pages, row for row.
3. **Part 3: the migration, in batches with the maintainer's go.** Each article
   swaps `{{InfoEnemy}}` and its `{{DropTable}}` rows for the new calls, and
   carries every note and wiki-only row word for word (`npc_migrate.py`'s
   guards). Pages are created for the monsters that have none (question 1).
   The old tables' readers are repointed before the old tables empty.

## Open questions

1. **Which enemies get a page**: the 146 in the game's order (about 20 to
   create)? And the rest: crystals, dungeon and event monsters, resource
   nodes: their own pages, a grouped page, or none?
2. **Bosses**: the maintainer said bosses are handled differently. Their own
   template and page layout (18 in `BossDetailRepo`, 6 `{{Boss}}` pages today),
   and are the weekly bosses in this task?
3. **Shared tables on an enemy page**: expanded inline with the route and rolls,
   as the item pages show them, or a link to the shared table's own page?
4. **The old tables** (`Enemies`, `NormalDropTables`, `RareDropTables`,
   `DefenseList`): retired once every reader is repointed, or kept?
5. **Missing repositories and code facts**: may this task build its own, as W6,
   W13, W14 and W3 may?

## Acceptance

- Part 1's inventory and design, with the questions answered, before any code.
- Every migrated page draws its infobox and drops from data. Its rows match
  `MonsterDropRepo` and the shared tables, and every wiki-only fact is carried
  word for word, counted before and after.
- No page renders an error, `<BAD NUMBER>` or `1 in INF`. The drop chances
  match the item pages' for the same monster and item.
- Every reader of an old table is repointed or listed, with its readers
  counted before and after.
