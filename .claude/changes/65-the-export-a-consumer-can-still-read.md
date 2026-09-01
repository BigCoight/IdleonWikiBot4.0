---
task: 65
bump: minor
format: true
renderer: false
---
- The TypeScript export is compared against the 3.0 bot's **by value, not by
  name**: rows joined by the key each side declares them with, columns matched
  by what they hold. That finds the case a count of repositories cannot -- a
  field that keeps its name and changes its meaning, which no compiler and no
  test on either side catches.
- The report now **stamps which 3.0-side tree it read and when that tree was
  written**. There are three of them on disk, eighteen months apart, and a
  report generated against the stale one looks exactly like a right one.
- **`BuildingRepo.bonus` was an empty string in 27 of 27 rows** and is now the
  bonus text. The split marker was written with spaces and the column arrives
  with the game's underscores in it, so it never matched.
- **`SushiUPG` and `MineheadUPG` were read at the wrong columns.** Column 1 is
  the max level, not a base cost -- 33 of 45 sushi upgrades published a max
  level of 1 -- column 3 is the bonus per level, and column 4 a cost multiplier
  the export did not carry at all. Both tables' own rules say so.
- **`CompanionDB` rows are twelve columns wide and eight were read**, so every
  companion's second bonus and its two numbers went unpublished.
- **`NjEQ` is six models rather than one**, discriminated on the kind the game
  itself branches on. Column 3 is a hat's description and every other kind's
  bonus value, and the game's `ItemStat` rule names four columns the fork left
  unnamed.
- **`CritterRepo.baseShinyRate` publishes a fraction**, `0.05` rather than `5`.
  It is only ever used in arithmetic and a consumer multiplying by the game's
  own number was a hundred times out.
- **A float is written as an integer only below 2^53.** Above it the nearest
  float to a round number is not that number, so a cooking requirement of
  `2.5e43` was published as 44 digits, 27 of them binary noise.
- **Display text carries both forms.** The value is still the readable string;
  the text as the game shipped it is reachable beside it, and both cross into
  TypeScript as a `GameText` class that derives one from the other by the same
  rule we use. That settles 101 differences outright.
- Three `ColosseumInfo` columns take the fork's names, which their contents
  support. **The other twelve keep `xN`**: no rule in the deciphered logic reads
  that table at all, and they are asked about in
  `reports/questions-for-the-developer.md`.
- **Every difference from the fork is declared with a reason**, in
  `overrides/names/export_differences.toml` -- 94 fields that keep their name
  and differ, and 91 our rows carry under no name. `test_export_differences`
  fails on a difference nobody declared **and** on a declaration nothing
  measures.
- The unnamed-column sweep walks a repository's row subtypes, so a repository
  that builds one model per kind no longer takes its columns off the
  developer's list: **208 placeholder fields where there were 189**.

`format` was measured, not judged: the same capture exported from both trees.
**312 of the 336 keyed and ordered files are byte-identical and 24 differ; no
file's row count moved.** Keys move in six repositories -- `ColosseumRepo`,
`CompanionRepo`, `NinjaItemRepo`, `SushiStationUpgradeRepo`,
`MineheadUpgradeRepo` and the ninja subtypes -- and the other 18 differ only in
values. The TypeScript side gains 8 files and loses none: `gameText.ts`, the
six ninja models and their kind enum.

`renderer` was measured on the other artefact: `logic --all --markdown` over
1.20d from both trees, **60 files byte-identical**, `diff -rq` empty. The one
change that could have reached it -- how an integral float is written -- turned
out not to; the logic pipeline formats its own numbers.
