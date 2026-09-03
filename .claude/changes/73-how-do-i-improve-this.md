---
task: 73
bump: minor
format: true
renderer: false
---
- A bonus index: 33 bonuses named the way a player names them, and every row of
  every repository that grants one. New `BonusRepo`, exported as
  `repo/Misc/BonusRepo.json` and as TypeScript, with 1,793 rows placed.
- Every text field of every repository is now classified before anything reads
  it. `overrides/names/bonus_fields.toml` gives 155 (repository, field) pairs
  across 103 repositories a verdict, a shape and a reason; 107 of them state an
  effect and 16 state nothing of the kind. A field carrying text with no entry
  is refused and the report exits non-zero.
- The game's word and the player's word are reconciled without either being
  lost. A meal's `+{% Mob Fighting Damage` is stored exactly as the game wrote
  it and reached under *Pet Damage*, which appears nowhere in the export at all.
- `reports/bonuses.md`: the index, the wiki's own tabs checked in both
  directions, the proposals that do not bind, and the 4,787 statements no bonus
  reaches.
- The vocabulary the game hands over is five vocabularies, not one. `bonusKey`
  is on three repositories rather than two, and `StampBonusIndexRepo.bonus` and
  `DungeonItemRepo.bonus` are two more of the same kind: 472 distinct keys of
  which **11 appear in more than one**.

The `format` flag is measured. The same capture exported with the old code and
the new differs by exactly four files, all of them new: `repo/Misc/BonusRepo.json`,
`ts/data/BonusRepo.ts`, `ts/model/bonusModel.ts`, `ts/model/bonusGrantModel.ts`
and `ts/enum/bonusRouteEnum.ts`. Every other repository's JSON is byte-identical,
so no existing key changed shape -- but a new artefact is still a change of
shape, and a consumer reading the manifest sees a file that was not there.

The `renderer` flag is measured on the other artefact and is false. The only
change to anything the logic pipeline touches is one entry added to
`core/naming/verdicts.py`'s `NOT_INDEPENDENT`, which is a declaration about
which routes may corroborate each other and reaches no rendered text. No rewrite
rule, layout or annotation was touched.
