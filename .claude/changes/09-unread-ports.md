---
task: 09
bump: minor
format: false
---
- **Eleven tables nothing had read are now read**, taking coverage of the *game* from **133 of 310 tables to 150**. The export is 144 repositories, 627 files, 40,511 keyed rows, 32 problems.
- `ArmoryUpgradeRepo` (83 upgrades) needed no new model at all: `ArmoryUpg` is the same ten columns as the Grimoire, Tesseract and Vault, tooltip marker and all.
- `VialRepo` closes a gap *inside* an area only just ported. `BubbleRepo` has the vials' text; the three tables saying what each is brewed from, how often that works, and what each level costs had never been read. The fourteen level thresholds are read once rather than copied onto all 86 vials.
- `GameClassRepo` joins four class tables -- family bonus, account bonus, promotions and names -- none of which anything read. They line up from `ClassNames`' second entry, checked by reading rows rather than by trusting lengths.
- `SkillRepo` gives the game's own skill list, and **`ExpType` is now checked against it instead of trusted**. That enum was copied out of 3.0 by hand; it agrees exactly, once two things are said out loud -- the enum is offset by one because the game's skill 0 is Mining and `ExpType` reserves 0 for the class level, and `Choppin` is the game's word in its skill panels where `Chopping` is its word in the list. **The game ships twenty skills and the enum names ten**, now a recorded gap rather than a latent surprise.
- Also: `OccurrenceRepo` (43 named secrets and their riddles), `WorshipRepo` (8 totems and the maps they stand on), `GuildTaskRepo`, `ExoticMarketRepo`, `OrbletMarketRepo`, `MineheadUpgradeRepo`, `TowerTraitRepo`.
- **36 more unnamed columns reach the developer** -- 133 in 39 tables to 169 in 47. Every column in the eleven that could not be proved keeps a neutral name and is asked about with its table, its number and six sampled values.
- Three names joined the placeholder list, each measured: `NAME MAGNI` fills 19 of the Exotic Market's 80 slots, `Name` fills 37 of the 80 occurrences, and the skills' four spare slots are named `21` to `24`.
- The registry test runs against both captures and skips the tables a capture has not got. `ArmoryUpg` and `OrbletMarket` are World 7 and 1.19 predates them; the export already skipped such a repository and the test now agrees with it.
