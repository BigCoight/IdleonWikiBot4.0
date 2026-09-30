# Parent repositories, joins and loose section entries

Read for any task that joins repositories, adds a parent over them, or gives a
ragged section's entry a home. Measured on build 1.22 and `main` `b6eb0d9`,
2026-09-29. Numbers are assigned at merge. The measurements behind every
verdict are in `context/state/parent-repositories.md`.

---

**A parent is added beside the repositories it joins; none is removed.**
*(The maintainer, twice.)*
- The parent declares the repositories it joins as dependencies and nests
  their models, so the parent and its children cannot disagree. Data the
  children do not read (a totem's path, its name) is read by the parent.
- Consequence: no repository disappears from the export, so nothing is recorded
  in `overrides/names/renamed.toml` and a changelog reads the parent as added,
  never a child as removed. The files of repositories that gained nothing stay
  byte-identical.
- Rejected, and the reason: removing the children and folding stored captures
  into the parent's shape through a `[merged]` record in `renamed.toml`. It
  keeps the export smaller, and costs every consumer of the children's files a
  migration they did not ask for.

**A table keyed by an entity becomes fields on that entity's rows.**
*(The maintainer.)*
- `AchSteam2Reg`, `AchBallzBonuses` and `AchieveOrderingz` are each per
  achievement, so `AchievementRepo` rows carry the Steam number, the arcade-ball
  bonus and the display position. A one-row metadata repository holding the
  three tables as shipped, the fork's shape, is the rejected alternative: a
  reader of one achievement would have to join them again.
- The repository already reading one of those tables (`SteamAchievementRepo`)
  stays, by the rule above.

**A system's constants and loose entries go in one metadata row: its
`<System>RulesRepo`.** *(The maintainer approved the list that said so.)*
- An existing one-row repository of the system's code facts gains the fields
  (`MineheadRulesRepo`, `TesseractRulesRepo`, and `BubbaFillsRepo`, Bubba's
  only one); a system with none gets a new one-row `<System>RulesRepo`. W6's
  names are kept, so nothing is renamed.

**A joined `RANDOlist` entry is read through `RandoListRepo` by its name, and
is optional.** `rando_list_repo.listed` returns nothing for a build without
`RANDOlist` and reports a build that has it without the entry. Declaring
`RandoListRepo` as a dependency instead makes every repository joining one
entry fail to build wherever `RANDOlist` is absent -- 35 tests' fixtures on
1.22's code -- for a field that is only one part of its row.

**Entries of one ragged list are one table only where the code reads them at
one index** (`repos/entries.py`). Measured corrections of the proposal, each
from reading the code: `RANDOlist[2]`, `[3]` are a save migration, not retired
recipes; `[66]`, `[67]` are a screen's skip list holding released classes, not
unreleased classes; `Research[26]`, `[29]` are Glimbo's, not the vault's.

**Interface layout is documented, not exported.** *(The maintainer.)*
- Positions, sprite frames, glyph strings, animation ids and screen headings
  are accounted for in the state file with their system and evidence, and a
  `RANDOlist` / `RandoListo2` entry also carries `system` and `interface = true`
  in its `overrides/tables/` file. Nothing is published that no page reads.
- Engine plumbing and test data (`RANDOlist[5]`, `[64]`) are accounted for the
  same way.

**The fork's pairing is evidence only where the game's code proves it.**
- Proven, and built: `Research[45..47]` (`JellyOperation("RoG_BonusQTY", t)`
  returns `Research[47][t]` and fills the `{` of `Research[46][t]`; `[45][t]`
  names obstruction `t`). This reverses the earlier refusal to pair `[46]` with
  `[47]`, which stood on matching width alone; the rule is the proof it lacked.
- Contradicted, and not followed: the fork's `BubbaCharismaBonusRepo`
  (`Spelunky[34..36]`; the charisma triple is `[35..37]`, `[34]` is
  `SmokeMeat_Multi`), `BubbaGiftRepo` (`[38..40]`; the gift bonus is `[41]`),
  `BubbaMegafleshRepo` (`[37]`, `[41]`; the megaflesh are `[42]` names and `[38]`
  descriptions), and `HoleJarRepo` / `HoleJarBonusRepo` (`HolesInfo[52]`, `[54]`
  are measurement entries on 1.22).

**Names.**
- The Worship parent is `WorshipTrialRepo`: one row per totem's tower-defence
  trial, nesting the totem, its waves and its path. `WorshipRepo` is taken
  (`renamed.toml` maps it to `WorshipTotemRepo`) and `WorshipTotemRepo` is the
  child. The code indexes all three tables by `WorshipStuff("TrialType")`.
- The Caverns monument parent is `MonumentRepo`, nesting `MonumentUnlockRepo`
  and `MonumentRewardRepo` rows per monument: a system whose noun is the thing
  keeps it.
