---
task: W15
bump: minor
format: true
renderer: false
---
- Two code facts, read from the game's code: `ENEMY_RULES`
  (`core/extract/enemy_rules.py`: the damage rule, crystal multipliers, the
  player-scaled monsters' HP and EXP, the Mob Cosplay Craze ninja hats, and the
  code drops, Dootophone and Bandit Bob's card grant) and `CLASS_DROPS`
  (`core/extract/class_drops.py`: the Master Classes' bones, dust and tachyons,
  their chance curve, quantities and exclusions). Models under
  `models/enemy/`, repositories `EnemyRulesRepo` and `ClassDropsRepo`, both
  registered in `facts_pass`.
- `MonsterDropRepo` adds the ninja hats to every monster's drops, second from
  the end, with the condition "Mob Cosplay Craze, and the hat found in the
  Ninja Castle".
- `ItemSource` gains `condition` (a quest a drop waits on); the item sources
  export carries it, and `Module:ItemSources` shows it (Cargo column `WaitsOn`).
- `Module:Enemy/data.json` (`subjects/enemy.py`, in `data_pages.BUILDERS`): 396
  monsters, 148 with articles, 49 shared tables. A row carries the game's
  stats, the accuracy and defence the game uses, places, card order, drops,
  Master Classes drops and crystal multipliers. The wiki's own answers for
  where an unplaced monster is, and the page titles the game does not give,
  are in `overrides/tables/enemy_pages.toml`.
- `Module:NPC/data.json` rows carry `cardGrant` (Bandit Bob's 10 cards).
- `docs/publishing-to-the-wiki.md` lists `Module:Enemy/data.json` and the
  editors' table `EnemyNotes`.

`format` is true: the item sources export gained `condition`, and the enemy
data page is new. `renderer` is false: no rendered logic text moved.

Suite, in the worktree `wt-W15`: `4323 passed, 129 skipped, 3 failed`, with THE
REAL CORPUS WAS NOT CHECKED (1.00 to 1.21 not held here; 1.22 is). Two failures
are on `main` too, in files this branch does not touch:
`test_the_commands_page_is_what_the_parser_renders` and
`test_a_new_page_is_named_in_title_case` (`Template:CompanionTable/price`). The
third, `test_only_the_two_writing_routes_answer_a_post`, passed in the run
before and passes alone (`tests/test_app_server.py`, 18 passed); this branch
does not touch the app server. `ruff check idleonwikibot tests`
passes; `mypy` reports 80 errors in 7 files, the same as `main`.

Written to the wiki, with the maintainer's go:
- `Module:Enemy` (Cargo), `Module:Enemy/data.json`, `Data:Enemies`,
  `Data:Enemy Drops`, and the templates `EnemyInfobox`, `EnemyDropTable`,
  `EnemyNote`, `EnemyStore`, `EnemyDropStore` and `SharedDropTable`. The
  Cargo tables `EnemyData` (396 rows), `EnemyDrops` (3,191 rows) and
  `EnemyNotes` were created.
- 140 enemy articles moved off `{{InfoEnemy}}` (none refused, 17 notes kept as
  plain text), and `Verminous` created. The 49 shared-table pages were rebuilt
  on `{{SharedDropTable}}`.
- The readers of the old tables were repointed: `Module:Area` (347 pages
  purged), `Template:DropTable/append` and `Module:SourcesQuery`.
  `RareDropTables` and `Enemies` now hold no rows and are read by nothing.
  `NormalDropTables` is still filled by the enemy articles and by 89 pages
  outside this task.
- The NPC infobox shows Bandit Bob's card grant. `Data:Item 4` is open-ended,
  so `Cards#Bosses` finds all its cards (`ItemData` 2,464 rows). The item
  sources were republished from 1.22 (5,898 rows).
- 33 pictures uploaded and 2 file redirects created. 58 files are held back,
  embargoed under `w7b*`.

Not done: `MediaWiki:Pageimages-denylist` needs `editinterface`, which the bot
session does not have. Its text is in `.claude/notes/W15-pageimages-denylist.txt`
(252 Walking and Death animations). Until it exists, 18 of the 141 articles
record an animation other than Idle as their search picture.

Found, outside this task: the card Dropchance on `{{SkillNode}}` infoboxes
shows `1 in INF`.
