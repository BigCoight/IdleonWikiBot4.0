---
task: 1
bump: minor
format: true
renderer: true
---
- `JellyUpgradeRepo`: the Jelly Operation's 40 upgrades from `JellyUPG`, each
  with its place in the buying order from `Research[44]`. It shares the sushi
  station's model, because the Jelly rules make the same four claims about the
  six columns.
- `Research[44]` is `JellyUpgradeOrder`, `[47]` `RoG_BonusQTY`, `[50]`
  `SlotUnlocked`, each from the rule that reads it. 45, 46, 48, 49 and 51 are
  read by nothing and are one question on the developer list, now measured on
  1.22.
- `GemShopRepo` is keyed `<tab>/<section>/<slot>`. Shop names repeat --
  `INSTA OPERATION` twice on 1.22 -- and a name key dropped the later row from
  the keyed export and from `Data:Gem shop`. Every key changes; the fields do
  not.
- A readout's `covers` is a ceiling: an older capture with fewer rows carrying
  the mark is read, and publishes its own count. `ResGridSquares[5]` `}` covers
  21 rows on 1.22.
- 1.22 export: 58 -> 56 problems. 1.21: 56, the same lines.

`format` measured by exporting 1.22 and 1.21 with the old code and the new:
`repo/Misc/GemShopRepo.json` 110 keys -> 111, none in common, field set
unchanged; `JellyUpgradeRepo` files new; `ReadoutRepo` gains the `}` reading on
1.22 and its `source` text on both. `renderer` measured on
`JellyOperation.UpgCost`: `Research_entry` renders as `JellyUpgradeOrder_entry`
and the read as `Research[44 = JellyUpgradeOrder]`; `CanWeBuyUpg`,
`RoG_BonusQTY` and `SlotUnlocked` move the same way.

Suite: worktree `3434 passed, 93 skipped`, with THE REAL CORPUS WAS NOT CHECKED.
Against a scratchpad copy of the main checkout's `generated/` through a
`sitecustomize` that repoints `idleonwikibot.paths`: `3576 passed, 2 skipped`,
1 failed -- `test_paths`, which asserts `generated/` sits in the checkout and
fails only because the copy does not. `ruff` 67 and `mypy` 77 are the counts on
`main` before this branch; none is in a file it touches.
