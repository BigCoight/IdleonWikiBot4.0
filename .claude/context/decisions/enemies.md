# Enemy pages from game data

Read for task W15. Measured on the live wiki and build 1.22, 2026-09-30. The
question round is `notes/W15-questions.md`; the inventory scripts are
`scratch/enemy_fetch.py` and `scratch/enemy_inventory.py`.

---

## Which enemies get a page

**Migrated:** the 140 `{{InfoEnemy}}` pages. The boss pages are a separate
task (see "Bosses").
Dungeon (`{{InfoDungeonEnemy}}`, 25), skill-node (`{{SkillNode}}`, 46) and
colosseum pages are later tasks. Pets, champions, runes and event boxes get no
pages.

**Created:** Verminous (`fm_rat`). The game files it with the bosses (card
`Z27`, category `Bosses`) and it drops a card, so it is an enemy page.

**Bandit Bob stays an NPC page.** His monster (`Bandit_Bob`, card `B14`, in the
Yum Yum Desert card set) has no card row in `MonsterDrops`. The game hands the
card over from its dialogue code: `DropSomething("CardsB14", 10, …)` when
`NPCdialogue.Bandit_Bob` becomes 2. It is a fixed grant of 10 cards, not a
chance. The maintainer wants the NPC infobox to show it (see "Beyond the
brief").

**Bosses 4–6 (Massive Troll, Kattlekruk, Emperor) are unreleased.** The game's
`BossDetails` rows for them are filler: all three read 1,000,000,000 HP, and
their damage lists copy Efaunt's. Whatever the boss task decides, nothing is
published from those rows.

**The four `{{InfoEnemy}}` pages with no match by name all have a monster:**

| Article | Monster | Why it did not match |
| --- | --- | --- |
| Ghost (Event) | `ghost` (Giftmas 2020) | The article title carries "(Event)"; `Ghost` is another page |
| Valentslime | `slimeR` | The game spells it `Valenslime` |
| Purple Mushroom | `mushPtutorial` | Tutorial monster; the game gives it no display name |
| Purple Demon | `demonPtutorial` | Tutorial monster; the game gives it no display name |

## Page titles

Data rows are keyed by internal id and carry an explicit page title, which is
the article's existing title. MediaWiki titles are case-sensitive after the
first letter: the enemy article is `Trench Fish`, and the item article is
`Trench fish`. Three internals are named "Trench Fish" (`w7b1`, `Fish14`,
`MotherlodeFISH`); the article belongs to `w7b1`. Titles that differ from the
game's name are recorded in overrides: `Ghost (Event)`, `Valentslime`,
`Purple Mushroom`, `Purple Demon`.

## Area

**Option (c).** The first map the game lists is the monster's area. Any other
map whose AFK target is the monster goes on a second line, "Also the AFK target
on". Frog: Froggy Fields; also Dewdrop Colosseum, Grandfrog's Backyard,
Grandfrog's Gazebo. The game's list replaces typed values:
Ancientfish's `area=fillername` becomes Ancient Fissure.

## Navigation

The game's card order, one walk per card category. The data replaces
`Module:EnemyNav/data`; the navigation bar module keeps drawing.

## World 6 premium hats

**The bot builds them.** Code: when Emporium bonus 4 is owned, for each `e` in
0–14 whose Sneaking item `NjItem<e>` is in `Ninja[106]`, `EquipmentHats<90+e>`
is spliced into `MonsterDrops[RANDOlist[98][e]]` second from the end: chance
`5e-7 × 0.68^e` (`e` = 14: `4e-7`), quantity 1. `RANDOlist[98]` names the 15
monsters: `w6a1` twice, `w6a3`, `w6a4` twice, `w6a5`, `w6b1`, `w6b2`, `w6b3`,
`w6b4`, `w6c1`, `w6d3`, `w6d1`, `w6d2`, `w6a2`. All 15 hat rows typed on the
wiki match this rule.

The rows are carried with their condition, so the enemy pages and the hats'
item pages both show them.

## Bosses

**Bosses are a separate task.** W15 does not touch the six `{{Boss}}` pages
(Amarok, Efaunt, Chizoar, Massive Troll, Kattlekruk, Emperor), their 12
difficulty monsters, or `BossDetailRepo`. Verminous is not one of them: it is
an ordinary enemy page.

## Shared tables

**Inline, as today.** The shared table is expanded under a separator row that
gives its chance and rolls. Each row shows its effective chance (table chance
times row chance), the figure the item pages publish.

## The old tables

**The new templates go on filling `Enemies` and `NormalDropTables`**, in the
same columns, until every reader has moved: `Module:Area` (346 pages),
`Module:SourcesQuery` (83 item pages), the 49 DropTableN pages, and the
infobox's own Weakness and Master Classes lines. `RareDropTables` and
`DefenseList` are left alone. Retiring them is a later task.

## Repositories and code facts

**W15 builds what it needs**, as W6, W13, W14 and W3 may: the crystal stat
multipliers, the Weakness formula, the world for monsters on no map, the
Dootophone and Egg Capsule rows, the World 6 hats, and Bandit Bob's card grant.

## Values the game scales

**The game's base number, with a `scaled` flag from a code fact.** The infobox
shows "Variable" where the flag is set. Applies to the 7 crystals and the event
monsters whose stats the game scales in code.

## Folded into W15

Both were requests beyond the brief, and the maintainer folded both into W15:

- Bandit Bob's NPC infobox shows his card grant (10 cards, fixed), through the
  NPC templates and `Module:NPC/data.json`.
- The World 6 hats show on their item pages. This republishes
  `Module:ItemSource/data.json` from 1.22, which moves every item source to
  1.22. That republish is a wiki write of its own and is shown before it is
  sent.

## Part 2 answers

**Rows only the wiki has are removed** where the game's current list does not
hold them: Floofie's Egg Capsule and Goldegg Capsule, Shell Snake's Gem, Egg
Capsule and Goldegg Capsule (old event rows), and Crystal Glunko's coin row,
which the game gives a chance of 0 and which renders `1 in INF` today.

**Crystal Glunko is drawn like Ancient Golem.** It is an ordinary Caverns
monster (`caveD`), in the same card set, and like Ancient Golem and Gloomie
Mushroom the AFK target of no map. Its article gains Ancient Golem's area, The
Hole, as the wiki's answer (`area=` on the infobox).

**Near-zero chances are shown.** Rift Tear at 1e-9 and Aegean Coral at 2e-9 are
what the game says, and the item pages already show them. Near zero is not
zero.

**Accuracy is the game's figure**: defence halved, and times 1.5, unrounded.

**Item sources gain a condition column.** ItemSourceData carries what gates a
source for every source the game gives: a quest gate (resolved to the NPC and
quest), a code condition (Dootophone, the Ninja Castle hats). The
hand-written sources in WrittenSourceData already carry theirs as
`SpecialText`; Module:ItemSources draws both the same way. Needs Recreate data
on ItemSourceData, which the maintainer runs.

## Cargo tables of their own

**New tables, filled centrally, and the enemy page reads them.** The
maintainer chose, over the JSON-only draw:

- `EnemyData`, one row per fighting monster, stored by `Data:Enemies`
  (`{{#invoke:Enemy|store}}` calling `{{EnemyStore}}` per row).
- `EnemyDrops`, one row per drop of each monster and of each shared table,
  stored by `Data:Enemy Drops` (`{{#invoke:Enemy|storeDrops}}` calling
  `{{EnemyDropStore}}` per row). A shared table's rows are stored once, under
  the table; the page multiplies them through.
- `{{EnemyInfobox}}` and `{{EnemyDropTable}}` query them (`mw.ext.cargo.query`
  in `Module:Enemy`), as `{{NPCInfobox}}` queries `NPCData`. The JSON is what
  the Data pages store from.
- A new build refreshes the rows by re-saving the two Data pages, which
  `wiki-data` does after writing `Module:Enemy/data.json`.
- Numbers are stored as the text the bot writes, never as Cargo floats:
  `1e+19` read back from a Float column is not a number `Numdisplay` takes.

The old tables are still filled from each article (`Enemies` by the infobox,
`NormalDropTables` by the drop table), as agreed: `Module:Area` links each
enemy by the `_pageName` of the page that stored it, which only an article can
give.

## Follow-up answers

1. **The Master Classes rows are the game's rules, published by the bot**: the
   Death Bringer bones, the Wind Walker dust, bow, ring, medallion and stones,
   and the Arcane Cultist tachyons, each only where the game gives that class's
   drops, as `EnemyDrops` rows with a class. The wiki's `Module:BoneType`,
   `Module:TempestForm` and `Module:TachyonType` are no longer used on enemy
   pages.
2. **Verminous gets no location**: the game places it on no map.
3. **Missing pictures are uploaded in W15**: Verminous's sprites and card, and
   the sprites and cards the articles lack. Each file is found by SHA-1 first
   and uploaded only with a go.
4. **`Module:Area` reads `EnemyData`**, so articles stop storing `Enemies`.
5. **Notes are plain wikitext on the page**, as on item pages: the old
   `notes=` text goes under `{{EnemyInfobox}}` word for word. No
   `{{EnemyNote}}` and no `EnemyNotes` table; `Template:EnemyNote`, already
   created, is listed for the maintainer to delete.

## Where the game places nothing

**The wiki's answer is published centrally and can be overridden on the page.**
For the monsters the game places on no map, `enemy_pages.toml` records the
wiki's area, world and own words for where they appear (from the articles'
`{{InfoEnemy}}`), and `EnemyData` carries them marked `placedBy: wiki`, so
`Module:Area` lists them. An editor overrides any of the three on the
monster's article with `{{EnemyNote|area=|world=|where=}}`, which stores into
`EnemyNotes`; the infobox and `Module:Area` take the note's value first. A
game value is not overridden. Prose stays plain wikitext on the page.

`Module:Area` lists a monster under its main area only, so the area pages keep
today's lists. Area and page names are matched on key columns with the
apostrophes removed.
