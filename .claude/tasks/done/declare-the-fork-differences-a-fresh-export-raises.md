# Declare the fork differences a fresh export raises

## Measured (2026-09-29)

`tests/test_export_differences.py::test_our_export_differs_from_the_fork_only_where_it_is_declared`
compares `generated/exported/1.20d/ts` with the 3.0-side tree at
`../idleon-efficiency-main/data/domain`. On `main` it passes, but only against
the 1.20d export on disk, which is older than the code.

A fresh 1.20d export from `main`'s own code (`6866a48`'s tree before Task 8)
raises **31 complaints**: 25 differences no entry declares (among them
`ArcadeBonusRepo.func`/`x1`/`x2`, `GuildBonusRepo.func`/`x1`/`x2`,
`ButtonTaskRepo.baseRequirement`, the Measurement repository's `formula`,
`SushiRepo.knowledgeBonusBase`) and 6 entries nothing measures any more
(`PetStatRepo.x1`, `FeatherRepo.x3`, `UpgradeVaultRepo.x2`,
`CosmoUpgradeRepo.maxEnhance`, `HoleBuildingRepo.costCalcType`,
`ItemRepo.itemSet`). Task 8's branch raises the same 31 once repository names
are mapped; none is caused by the rename.

The test goes red on the next re-export of 1.20d.

## What to build

Re-export 1.20d, re-run `ts_changelog`, and settle each of the 31 in
`overrides/names/export_differences.toml`: a reason for each real difference,
and the stale entries removed.
