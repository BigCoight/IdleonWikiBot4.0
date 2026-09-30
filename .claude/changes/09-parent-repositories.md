---
task: 9
bump: minor
format: true
renderer: true
---
- **Parents beside the repositories they join; nothing removed or renamed.**
  `WorshipTrialRepo` is each Worship totem's trial: the totem, its thirty waves,
  the path its enemies walk (`WorshipNODESnETC`, read by nothing before) and its
  name. `MonumentRepo` is each Caverns monument with its unlocks and rewards.
  `WorshipTotemRepo`, `WorshipWaveRepo`, `MonumentUnlockRepo` and
  `MonumentRewardRepo` keep their own files unchanged.
- **Tables keyed by an entity are fields on its rows.** Achievements carry
  `steamIndex`, `arcadeBallBonus` and `displayOrder`; dungeon items the
  `unlockAchievement`; Fountain upgrades `canMarbleize`; Orion's upgrades,
  the Coral Kid's and Bubba's carry the per-upgrade numbers of their code
  facts (`fillPerLevel`; `costGrowth`, `bonus`, `unlockLevel`; `discount`).
- **Ten new repositories for tables the game stores as entries of a ragged
  list**, each paired by the rule or drawing code that reads the entries at one
  index: `RoyalStatueRepo`, `ResearchMagnifierRepo`,
  `MineheadGlimboTradeRepo`, `BubbaCharismaRepo`, `BubbaMegafleshRepo`,
  `SpelunkingToolRepo`, `SummoningWinBonusRepo`, `SummoningEndlessRoundRepo`,
  `FarmingCropScientistRepo`, `ItemCouponRepo`.
- **Loose entries joined onto their system's rows**: keychain tier, a monster's
  boss health bar, a talent's library book and dungeon use, a building's
  requirement base and unbuilt text, a pet's breed-chance divisor, a gemstone's
  bonus text, World 4 task targets, the respawn merits' monsters, GemP19's obol
  pool, Glimbo's vault raise.
- **Eleven one-row metadata repositories** for systems' loose constants:
  `WorshipRulesRepo`, `ConstructionRulesRepo`, `RefineryRulesRepo`,
  `CookingRulesRepo`, `DungeonRulesRepo`, `RandomEventRulesRepo`,
  `CompassRulesRepo`, `HoleRulesRepo`, `JadeEmporiumRulesRepo`,
  `SlabRulesRepo`, `SpelunkingRulesRepo`; `MineheadRulesRepo`,
  `BubbaFillsRepo` and `TesseractRulesRepo` gain their systems' entries.
- **Every entry of the ten grab-bag sections has a verdict** (403 on 1.22):
  read, joined, interface layout, engine, or a question for the developer.
  Interface and engine entries of `RANDOlist` are marked in
  `overrides/tables/randolist.toml`; ten questions are added.
- `StatBonusRepo` gains 16 grants on seven bonuses from the new text fields; `RandoListRepo`
  names ten more entries. Rendered logic names `NinjaInfo[38]` (`VotingBonusz`)
  and `RiftStuff[2]` (`WormholeMob`).
- Repositories: 275 -> 298.

**How `format` was measured.** 1.22 exported with `main`'s code (`f45bc4cd`)
and this branch's (after merging it) into scratch trees, both from the main
checkout's sections: 1,191 files against 1,284; 1,108 identical; 93 only on the
branch (the 23 new repositories); none only on `main`; 83 changed, and every
changed repository file only gains keys or rows -- no value on `main` changes.
Problems on 1.22: 57 on each side, the same 57 lines.

**The merge of `main`.** W14 built `JellyObstructionRepo` over the same
`Research[45..47]`; W14's version is kept whole (its field names are the ones
Module:JellyOperator reads, and it proves everything this branch's did), so this
branch adds ten such repositories, not eleven.

**How `renderer` was measured** (before the merge of `main`). 1.22's logic rendered by both codes: 191 files
either side; `ActionBlock.md`, `Summoning2.md` and `_rules.json` differ, only
by the two index names above.

**Changelog continuity** (measured before the merge of `main`). Archived 1.21
against the new 1.22 export: 0 repositories only in 1.21, as on `main`.
