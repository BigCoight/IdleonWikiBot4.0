# Task W18 — Overhaul the boss pages from game data

**Model:** Opus · **Size:** M · **Touches:** `core/wiki/subjects/`, `wiki/`, the boss articles, `BossDetailRepo` and the boss code facts it needs

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.** The
shape is W15's: [`context/decisions/enemies.md`](../context/decisions/enemies.md),
`Module:Enemy/data.json` (`core/wiki/subjects/enemy.py`) and its templates
`{{EnemyInfobox}}`, `{{EnemyDropTable}}`, `{{EnemyNote}}`. W15 left the bosses
to this task ("Bosses are a separate task").

## What and why

The maintainer asked for a boss task, overhauling the boss pages as W15 did the
enemies. Every fact on a `{{Boss}}` page is typed by hand, and the bot holds the
game's own rows for most of it.

## What there is, measured 2026-09-30 on 1.22 and the live wiki

**The wiki:**

| Piece | Where | Size |
| --- | --- | --- |
| `{{Boss}}` | 6 articles: Amarok, Efaunt, Chizoar, Massive Troll, Kattlekruk, Emperor | 16 parameters: defence, health and EXP per difficulty, `AttackList` and three damage lists, `3rdName`, area, `nameOverride` |
| Typed drop rows | Amarok: 16 `{{DropTable}}` rows, with `/head`, `/coin`, `/card`, `/append`, and `{{Sources/datarow}}` | per page |
| Prose | Amarok: an introduction and a "Tactics" section | per page |
| `Category:Bosses` | Baba Yaga, Biggie Hours, Dr Defecaus, King Doot | already on `{{EnemyInfobox}}` (W15) |
| World bosses with a typed HTML table left | Dilapidated Slush (10 rows), Mutated Mush (8), Demented Spiritlord (6), Domeo Magmus (6) | on `{{EnemyInfobox}}` (W15); the extra table is still typed |

**The bot:**

| Repository | Rows | Holds |
| --- | ---: | --- |
| `BossDetailRepo` | 18 | six bosses times three difficulties (`wolfA`–`C`, `Boss2A`–`Boss6C`): health, defence, EXP, keys, attacks with name and damage |
| `WeeklyBossRepo`, `WeeklyBossActionRepo`, `WeeklyBossShopRepo` | 9, 22, 21 | the weekly battles (drawn on Weekly Battles by W6) |
| `DialogueLineRepo` | 326 | dialogue, some boss lines among them |
| `MonsterDropRepo`, `DropTableRepo` | 365, 49 | the drops W15 draws |

**The wiki against the game, to be traced:** Amarok's page gives 30,000 health
and damages `29, 50, 32, 35, 40, 100, 35` on Normal; `BossDetails` row `wolfA`
holds 60,000 and `50, 70, 50, 35, 100, 150, …`. Whether the game scales the row
when the fight starts, or the page is out of date, is part 1's to find.
**Bosses 4–6 are unreleased** (W15's decisions): their rows are filler (all
1,000,000,000 health, damage copied from Efaunt) and nothing is published from
them.

## How it runs

1. **Part 1, read-only: the inventory and the design.** Every boss article and
   what it carries; the game's value for every typed number, traced to the code
   that sets it at the fight; the drops against `MonsterDropRepo`; the
   wiki-only facts (introductions, tactics, notes). The design: the data rows,
   the infobox, the drop table. **This is a stop**, shown with the questions.
2. **Part 2 on the sandbox**: the data and templates beside the live pages, row
   for row. Every amount through `{{Numdisplay}}`, every chance through
   `{{Chancedisplay}}`.
3. **Part 3, the articles, with the maintainer's go**: every note and wiki-only
   row carried word for word, with `.claude/scratch/npc_migrate.py`'s guards.

## Open questions

1. **Which pages**: the six `{{Boss}}` pages only, or also the four world
   bosses' leftover typed tables and the `Category:Bosses` pages?
2. **The infobox**: a boss form of `{{EnemyInfobox}}` from `Module:Enemy`, or
   `{{Boss}}` kept and drawn from data, with its three difficulties?
3. **Values the game and the page disagree on** (Amarok's health and damage):
   the game's value at the fight, shown with how it is reached?
4. **Unreleased bosses 4–6**: their pages keep today's typed values, labelled
   as the wiki's, until the game fills the rows?
5. **Repositories and code facts**: may this task extend `BossDetailRepo` and
   add the code facts it needs, as W15 did?

## Acceptance

- Part 1's inventory and design, with the questions answered, before any code.
- Every migrated page draws its numbers and drops from data. Every wiki-only
  fact is carried word for word, counted before and after.
- No page renders an error, `<BAD NUMBER>` or `1 in INF`.
- Nothing is published from the unreleased bosses' filler rows.
