---
task: 6
bump: minor
format: true
renderer: false
---
- **The 14 Caverns (`HolesInfo`) lists are repositories**: sediment, Den
  amplifiers, monument unlocks and rewards, Bravery foes and lines, harp strings,
  measurements, bell methods, Justice cases, jar types and collectibles, Bolaia
  studies, Gambit bonuses, and the Cove upgrades. Every raw read the wiki's
  Caverns pages make has a repository field: 14 page functions, 446 rows, equal
  on 1.22.
- **`HoleBuildingRepo.display_order` paired each building with another's
  place** (99 of 107 rows on 1.22). It is replaced by `position`; columns 1-4 are
  named `frame`, `costResource`, `flatCost` and `flatCostApplies`.
  `CosmoUpgradeRepo` gains `enhanceMaxLevel`.
- **Task 5's 41 repositories reviewed.** The Posty Notes' third value is an
  angle, not a coordinate (`angle`); the row methods on `RandoListRepo`,
  `RandoListo2Repo` and `VialRepo` are repositories of their own (forge
  upgrades, Pen Pals bonuses, Sneak Mastery, Bog Log guesses, vial levels).
- **Tables the game keeps as literals in its code** are read by the extract
  stage into `_customblocks` and published: anvil point costs (26 steps), Skill
  Mastery (133 lines) and Construct Mastery (7), dialogue lines (326), the
  cog boost areas' words, the Coral Reef level each Ninja upgrade needs (rows
  17-28), card pack outcomes (920) and event box outcomes (726).
- **Events, read per build**: the running event (server key, end epochs, the
  `Event_*` names, the jackpot pity start), the event shop's lineup, every
  minigame prize tier with its odds on the live minigame and both forms of
  ribbon prize, the event box monsters drop (gates, 1-in roll, daily cap, the
  50th box's play, the tokens beside it), the items whose use rolls (Gem
  Envelope, Skeleton Key and five others), the Idle Skilling Crossover tiers and
  the Daily Dig's reward kinds.
- **`extract --facts-only`** rereads only these code-held facts into a build's
  existing sections, taking the archived bundle by label: about 100 s a build
  instead of a full extraction. The event repositories are exported for 1.00,
  1.02, 1.04c, 1.07, 1.09a, 1.14a, 1.19b and 1.22.
- 32 new text fields are classified in `bonus_fields.toml`, and 8 questions
  from the events research are added to the developer's list.

`format` measured: 1.22 exported with the code before this task (`a60c129`) and
with this branch's, `--no-typescript`, keys compared. 66 files are new (33
repositories, list and keyed views) and none is removed. 11 existing files change
shape: `HoleBuildingRepo` loses `displayOrder`, `maxLevel`, `x1`-`x3` and gains
`position`, `frame`, `costResource`, `flatCost`, `flatCostApplies`;
`PostyNoteRepo` loses `x1` and gains `angle`; `CogBoostAreaRepo` gains
`areaWord`, `CosmoUpgradeRepo` `enhanceMaxLevel`, `NinjaUpgradeRepo`
`coralLevelRequired`; `RandoListo2Repo`'s keyed view renames entries 6, 7, 13 and
14. `BonusRepo` changes value, not shape: it now reads the newly classified
effect fields.
