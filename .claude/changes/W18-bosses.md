---
task: W18
bump: minor
format: true
renderer: false
---
- A code fact, `BOSS_RULES` (`core/extract/boss_rules.py`, model
  `models/enemy/boss_rules.py`, `BossRulesRepo`, registered in `facts_pass`):
  each boss fight's health rule (the row's; Kattlekruk's ×100 / ×2,500 /
  ×1,000,000; the Emperor's 135e12 × 1.52^showdowns won), map, the
  `BossDetails` row its attacks index, and how many difficulties the door
  offers; the Emperor's hit (a tenth of max HP, at most 9,999,999, healing him
  2%); Kattlekruk's minion heal (Biggole Mole, 15 s, 1.5 / 2 / 2%); the map
  where a hit ends the Troll's round; each kill handler's lists, rolls (3) and
  splices (crystal; merit-gated key and gem); the four world-boss spawn
  schedules.
- `MonsterDropRepo` gives each fought boss monster what its kill rolls:
  `Boss6A` holds `MonsterDrops.Boss6`; `Boss6`, `Boss6B` and `Boss6C`, which no
  fight rolls, are left out. The six crystals come from the kill handlers (the
  two in `drop_inserts.toml` are removed); the merit-gated key and gem are rows
  at merit level 1; the unreachable second gem roll is not.
- `Module:Enemy/data.json` (`subjects/enemy.py`): a boss monster's health,
  defence and EXP are the fight's; no attack, coins, Weakness or Master Classes
  drops; the Emperor's defence and EXP left out; `Boss6B`/`Boss6C` have no row
  (396 rows become 394); a kill's once-only items are gated `per_kill`.
- `Module:Bosses/data.json` (`subjects/boss.py`, new, in `data_pages.BUILDERS`):
  six bosses by difficulty (fight stats, the game's accuracy rule, keys and key
  item, attack damage by position with the defence for no damage, the hit
  rule, card and its chance, area and world of the fight's map, rolls per
  kill), four world-boss schedules, 96 showdowns with health and reward. No
  attack names: the game ships none.
- Wiki presentation (local copies under `wiki/`): `Module:Bosses`,
  `Template:BossInfobox`, `BossDropTable`, `BossSpawnTable`,
  `EmperorShowdowns`; `Module:Enemy` takes `id=` and `rolls=` and draws a
  `per_kill` gate; `Data:Boss Notes` (editor-maintained) holds the wiki's
  attack names.
- `BossDetails`' docstring names `wolfA` Amarok. Three questions added to
  `overrides/tables/written_questions.toml`.

`format` is true: `BossRulesRepo` is a new export and `Module:Bosses/data.json`
a new data page. `MonsterDropRepo`'s export keeps its fields (compared on 1.22,
old code against new) and loses three entries. `renderer` is false: no rendered
logic text moved.

Suite, in the worktree `wt-W18`, with 1.22's sections copied into its
`generated/` and the facts re-extracted after merging `main`: `4486 passed, 129
skipped, 1 failed`; THE REAL CORPUS WAS NOT CHECKED (1.00 to 1.21 not held
here). The failure, `test_a_new_page_is_named_in_title_case`
(`Template:CompanionTable/price`), fails on `main` too (run there,
2026-10-01). `ruff check idleonwikibot tests` passes; `mypy` reports 80 errors
in 7 files, none in a file this branch changes.

**After merging**: run `extract --facts-only` on 1.22 in `main`; until then
`boss_rules` is not in `_customblocks`, the boss tests on 1.22 fail and
`Module:Bosses/data.json` builds empty. Regenerate
`reports/questions-for-the-developer.md` there (the worktree holds no exported
logic for 1.22).

Written to the wiki, each with the maintainer's go:
- Part 2 (revisions 99127–99145): `Module:Bosses/data.json`, `Module:Bosses`,
  the four boss templates; `Module:Enemy/data.json` republished from 1.22
  (the 18 boss rows alone); `Module:Enemy` and `Template:EnemyDropTable` edited
  on the live text; `Data:Enemies` and `Data:Enemy Drops` null-edited
  (`EnemyData` wolfA 60,000 health; 47 `per_kill` rows); ten sandbox pages
  under `User:BigCoight/sandbox/Boss/`.
- The attack names as notes: `Module:Bosses/data.json` (names out),
  `Module:Bosses`, `Template:BossInfobox`, `Data:Boss Notes` (21 notes, from
  the pages' typed `AttackList`; Efaunt's "Kick" and the Emperor's "NULL" not
  carried).
- Part 3: `Module:ItemSource/data.json` from 1.22 (95 source rows out, 43 in,
  all boss sources; `ItemSourceData` 5,846 rows), `Data:ItemSource 1`–`4`
  null-edited; the ten articles (Amarok, Efaunt, Chizoar, Massive Troll,
  Kattlekruk, Emperor, Dilapidated Slush, Mutated Mush, Domeo Magmus, Demented
  Spiritlord) on the boss templates, every note kept, Chizoar's note between
  its drop rows carried under the table. 41 pages purged; every article renders
  with no error, no bad number and no leaked braces.

Left for the maintainer: `Template:Boss`, `Template:Boss/row`, `Module:Boss`
and `Module:Emperor_Bonuses_Table` are no longer used by any article;
`Bestiary/Table`'s boss section is empty, and its rebuild is a task the
maintainer confirmed for the architect to file.
