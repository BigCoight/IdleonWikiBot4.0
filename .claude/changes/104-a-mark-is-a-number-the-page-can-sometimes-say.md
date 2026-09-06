---
task: 104
bump: minor
format: true
renderer: false
---
- The game's substitution marks have a vocabulary in one module, `core/bonuses/marks.py`: eight of them, what each stands for, and which can never be a page value. `{` and `@` stay for the presentation layer.
- `overrides/tables/readouts.toml` says what a mark on a particular row is worth, with the bundle expression quoted beside each entry. `ReadoutRepo` refuses one whose row has been renamed or whose sentence no longer has that mark, so a renumbered shop is caught rather than published against the wrong upgrade.
- The spelunking shop's Cargo table gains `Filled`: the game's sentence with the numbers a page can carry put in, **beside** the raw `Description` and not instead of it. Six shop rows the wiki drew as `xx more amber` and `xx more resources` are gone; six rows now say their arithmetic, and nine readouts are recorded as unsayable with the reason.
- A mark with no entry prints `?` rather than `x`. The game writes `x` after a multiplier itself, which is what produced the doubled letter.

**The placeholder, and why `?`.** Measured on 1.21: six shop rows rendered a doubled `x` -- 18, 21, 22, 40, 49 and 65. `x` beside the game's own `x` cannot be told from it. The maintainer chose one placeholder for every mark and every section over dropping the clause, which on rows 40 and 43 would have left no sentence.

**How `format` was measured.** The same capture exported with the old code and the new, into a scratch tree either side. Every one of the 797 existing files is byte-identical; five are added -- `list/Misc/ReadoutRepo.json`, `repo/Misc/ReadoutRepo.json`, `ts/data/ReadoutRepo.ts` and two model files. That is the whole of the change to the export: a new repository, and no field of an existing one moved. `Filled` is a wiki data page and not part of the export.

**How `renderer` was measured.** Nothing under `core/logic/`, `core/extract/` or the deciphering path is touched, and the export diff above is additive only. `generated/exported/*/logic/` is written by the `logic` command, which reads none of the modules this branch changes.

**Two rows where the survey note was wrong, and the maintainer ruled on both.**
`Deep Pockets` (21) is not `1 + 7 x {%`: the bundle reads
`1 + ShopUpgBonus(21, 0) * (GenINFO[70] + 1) / 150`, an unnamed live depth, so the
sentence's own *"on Depth 7"* example cannot be reproduced from it.
`Rope Subsidy` (22) has **no rule anywhere in the extracted logic** -- the only
basis for filling it was that two other `}` rows in the same section are
`1 + b/100`, and a section convention is not evidence for a row. Both are
recorded as unsayable.

**Three things the note's survey did not have.** There are **eight** marks, not six: `]` is real in `Owlz` (*"]x Faster"*) and `GuildBonuses` (*"] members or less"*), and `[` in `DungPlatforms`. `}` has **six** readings across 52 sections, not five -- the sixth is that in `TaskShopDesc` and `TaskDescriptions` it is **a name and not a number**, *"Unlocks recipe to craft Amarok }"*, which is what a generalised arithmetic rule would have written over. And the counts, re-taken over the sections the game ships in English: `{` 4,393, `}` 794, `$` 215, `#` 44, `^` 30, `~` 26.
