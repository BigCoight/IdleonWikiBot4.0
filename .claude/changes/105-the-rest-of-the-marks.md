---
task: 105
bump: minor
format: true
renderer: false
---
- `readouts.toml` gained a reading that covers a whole column, checked against every row it claims, beside the per-row readings it already had. That is the shape the game's own code has, and it is what lets one sentence say what `SummonUPG` does instead of twenty-six copies of it.
- **39 sections read, 86 readings, 681 marks settled.** Six say their arithmetic, four are the page's to write, three are not marks at all, and 73 are recorded as unsayable with the reason. Every `covers` count is counted by the repository, and all 39 sections build clean on 1.21 **and on 1.20d**.
- A reading now carries one of four verdicts. `presentation` and `not_a_mark` are new and both had to exist: without them a talent's second table and `DungeonTraitRepo`'s ``~`` meaning *and* would have printed `?`, which is a wrong answer that looks like a careful one.
- `core/bonuses/text.py` no longer keeps its own list of marks; `MARKERS` is derived from `marks.VOCABULARY`. It had fallen one character out of step -- ``#``, which the game writes 52 times in the fields that state an effect.
- `_says` splits a third shape: a clause whose only marks are ones no page can ever carry. Five spelunking descriptions stop carrying a readout of the reader's own save, and a description that is nothing else is still kept whole.
- The spelunking chapter table publishes its curve, so `Module:Spelunking` can write the marks instead of deleting them. The cell read *"x Total Spelunking POW"* -- a finished sentence with its number missing.

**Upgrade 22 is answered, and it is not a hole in the export.** Nine shop upgrades are read by no rule, not one: 22, 34, 36, 37, 39, 40, 48, 58 and 62. They share a shape -- every one fires at a moment in play (taking the rope exit, defeating the lore boss, a *2x Statue Drop* occurring) rather than standing as a bonus something computes. All 59 standing bonuses are read. `ShopUpgBonus` appears in no extracted section and only in the 1,499 deciphered rules, so event code is simply outside what the decipherer covers. Nothing to fix, and no task to raise.

**How `format` was measured.** The same capture exported either side. Of 802 files, **796 are byte-identical**; the six that move are `ReadoutRepo`'s own JSON and TypeScript, which changed shape, plus a new `markVerdictEnum.ts`. Separately, all nine wiki data pages either side: **eight are byte-identical** and `Spelunking-data.json` moves exactly as intended -- five upgrade rows whose readout clause went to `totalBonus`, and twenty chapter rows that gained `form`, `x1` and `x2`.

**How `renderer` was measured.** Nothing under `core/logic/`, `core/extract/` or the deciphering path is touched, and the export diff above is confined to one repository.

**What is not covered, and why.** Four sections are stored the other way up -- the section is a list of purposes and each purpose is a whole table, so `NinjaInfo[38]` is a table of sentences and there is no column to address. `overrides/names/section_indexes/` is where a purpose gets a name and it is half written: 17 of `NinjaInfo`'s 42 and 20 of `Research`'s 44, and **not one of the indices holding these marks is among them**. `NinjaInfo` (43 marks), `Research` (55), `Spelunky` and `EmperorBon` are named in the override file as blocked on that, with their indices listed.

**Two marks are recorded as unsayable because nothing says which column they are**, which is the honest verdict and not a gap in the reading: `GuildBonuses`'s ``]`` -- the guild size a bonus stops at, where the row holds both 200 and 50 and either reads as a guild -- and `CoralReef`'s ``}``, a second value on a row of ten unnamed numbers.
