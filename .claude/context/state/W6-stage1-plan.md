# W6 stage 1: batches 3 to 11

Built on `task-W6-tables-from-data` at the commit this file is in, from build
1.22. Decision 312: one go for every batch's stage 1; the maintainer reviews
the sandboxes; each batch's article swaps (stage 2) follow with their own go.

## What the go sends

`.claude/scratch/stage1_all.py OUT --go`. 111 new pages, each created with
`createonly` (a title that exists is refused). No existing page is edited:
Module:Notes and Module:TableNotes are live as built. Articles are not
touched.

| Pages | Count |
| --- | ---: |
| Shared: Module:GameTable, Template:TableNote | 2 |
| Batch 3 (the task board): Module:Tasks/data.json, Module:Tasks, Template:TasksNote, Data:Tasks Notes, sandbox | 5 |
| Batches 4 to 11: per subject Module:X/data.json, Module:X, Data:X Notes, User:BigCoight/sandbox/W6 X | 26 x 4 = 104 |

After the go, each page is read back and compared with what was sent, and
each sandbox is rendered and scanned for errors, `<BAD NUMBER>`, `1 in INF`
and the include-size limit.

A sandbox shows each table as its article types it today (left) beside the
call that replaces it (right), with the same surroundings. The left side's
store calls are left out, so no sandbox stores Cargo rows.

## Subjects

| Batch | Subject | Articles | Tables | Notes |
| --- | --- | --- | ---: | ---: |
| 3 | Tasks | the seven world task pages and Tasks | 7 pages | 92 |
| 4 | Bubba | Bubba the Chonky Seal's Arctic Market of Meats | 3 | 10 |
| 4 | Poppy | Poppy the Kangaroo Mouse's Fish Pond | 2 | 2 |
| 4 | Orion | Orion the Great Horned Owl's Feather Enterprise | 1 | 6 |
| 4 | Minehead | Mr Minehead's Depth Charge | 1 | 30 |
| 4 | Coral Reef | Coral Reef, Coral Kid, Dancing Coral | 3 | 16 |
| 4 | Legend Talents | Legend Talents | 1 | 40 |
| 4 | Zenith Market | Zenith Market | 1 | 6 |
| 4 | Clamworks | The Clamworks | 1 | 1 |
| 4 | Research | Research | 3 | 59 |
| 5 | Farming | Farming | 3 | 8 |
| 5 | Sneaking | Sneaking, Farming (Scientist Blobulyte) | 11 | 75 |
| 5 | Summoning | Summoning | 16 | 6 |
| 6 | Cooking | Cooking | 1 | 9 |
| 6 | Laboratory | Laboratory | 1 | 3 |
| 6 | Breeding | Breeding | 4 | 68 |
| 7 | Bonus Ballot | Bonus Ballot | 1 | 34 |
| 7 | Multi Meritocracy | Multi Meritocracy | 1 | 22 |
| 7 | Equinox | Equinox | 3 | 64 |
| 7 | Weekly Battles | Weekly Battles | 4 | 25 |
| 7 | Guilds | Guild Bonuses | 1 | 1 |
| 7 | Upgrade Vault | Upgrade Vault | 1 | 85 |
| 8 | Grimoire | Death Bringer | 1 | 52 |
| 8 | Tesseract | Arcane Cultist | 1 | 59 |
| 9 | Dungeon Items | RNG Items (Grey, Green, Blue, Purple, Orange) | 5 | 48 |
| 10 | Star Signs | Star Signs | 3 | 81 |
| 11 | Worship | Worship | 1 | 0 |

Every check passes (no refusal). The checks report 662 cells where the game's
text replaces the wiki's; the ones below are for the maintainer's eye.

## Where the game and the wiki differ

- **Sneaking**: Emerald and Firefrost drop only with a Wind Walker on the
  account (`hasClassTypeN` 29); the wiki lists them with no condition. Floor
  12's door at mastery rank I is 7.2e30 (the game rescales in place; the wiki
  had 1.8e22), and floor 1's EXP scales with rank. Quick Ref Access costs 300
  Jade (the wiki had 1080), Science Chalk 5.15e43 (5.15e42). Gold charms show
  their Sneak Mastery rank.
- **Summoning**: the wiki's Timely Essence, Health and Damage are the game's
  Infinite ones; Cyan gains Guardio and Endless Summoning; five costs differ
  (Re-Draw's base is 2000, the wiki's 200).
- **Breeding**: the Special gene is now Shiny, with new text; the Nebulon
  Mantle's fight group is named "BRuh" in the game and has no row on the wiki.
- **Guild Bonuses**: the game names Bestone as Skilley Skillet's prerequisite
  and Anotha One as Wait A Minute's; the wiki has them the other way round.
  Bonus GP for small guilds keeps the wiki's calculator (`special1`).
- **Upgrade Vault**: most unlock requirements differ (Wicked Smart 42, the wiki
  36); the rows' highlights are kept.
- **Equinox**: the wiki's 14th upgrade ("Hmm...") is the game's Nonstop Studies.
- **Star Signs**: the wiki's 13 "Unknown" Seraph rows (the game's
  placeholders) are dropped; Chronus 9a's Sanic Ring store stays on the
  article, after the module call.
- **Worship**: Ruck Sack and Fibers of Absence reach level 50 (range 30 - 177,
  the wiki 117); Antifun Spirit 700 - 1330 (the wiki 1130).
- **Cooking, Farming, Dungeon items**: wording and figures only (Medal Seed has
  100 crops, the wiki 50).

## Pictures

New rows draw pictures the wiki does not have. They are needed before the
stage 2 swaps, not for the sandboxes:

- Dream Upgrade 13.png, Dream Upgrade 14.png
- GrimoireUpg52.png, GrimoireUpg53.png, GrimoireUpg54.png
- ArcaneUpg59.png, ArcaneUpg60.png, ArcaneUpg61.png, ArcaneUpg62.png
- Emporium Depth Charge Disposal.png, Emporium Optimal Optometry.png
- Shiny Genetics.png
- Summoning Upgrade C 12.png, Summoning Upgrade C 13.png, Summoning Upgrade Y 11.png

Missing on the live wiki already (drawn the same): Bubba Bonus 1, 2, 4, 5, 6,
7.png; Boomy Mine, Eggroll, Jellofish, Kelpfish, Pirate Underling, Pufferfish,
Trench Fish Idle.gif.

## Tables left typed

Decisions 315 (batch 4), 327 (batch 5), 329 (batch 6), 337 (batch 7), 339
(batch 8), 340 (batch 9), 341 (batch 10), 342 (batch 11) and 343 (Alchemy).

## After the merge

- Main's build 1.22 needs `python -m idleonwikibot extract --facts-only
  --version 1.22` for the four new code facts (`sneaking_mastery_loot`,
  `sneaking_mastery_scaling`, `jade_emporium_prices`, `summoning_stones`).
- Export keys renamed (`format: true`): `NinjaSymbol.x2` to
  `chance_multiplier`, `PetGene.x2` to `cooldown`, `DreamUpgrade.x1`/`x2` to
  `base_max_level`/`bonus_per_level`, besides batch 3's task and merit shop
  fields.
- The generated reports `named-columns.md` and `questions-internal.md` are
  regenerated by their tools.
