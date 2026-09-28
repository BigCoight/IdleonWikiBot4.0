---
task: W1
bump: minor
format: true
renderer: false
---
- The Royal Armory is published in the game's shelf order (`Research[43]`,
  69 of 83 upgrades). A shelf's resource and unlock threshold are read at the
  shelf's own row, where the game reads them; the 14 upgrades on no shelf are
  published without one.
- The Sushi Station's 64 sushi and 46 upgrades are published: upgrades in
  `Research[32]`'s order, with the Research level from the game's `UpgLvREQ`.
  The five sushi past the end of `Research[33]` take knowledge type 0, as the
  game computes.
- Both carry the first price and cost to max from the game's price rules,
  before discounts read from a save, as exact strings.
- New wiki pipeline: `Module:RoyalArmory` and `Module:SushiStation` with
  their data pages, filling `RoyalArmory`, `Sushi` and `SushiUpgrades`; drawn
  by `{{RoyalArmoryTable}}`, `{{SushiTable}}` and `{{SushiUpgradeTable}}` on
  Royal Guardian and Sushi Station. Every amount is drawn as `{{Numdisplay}}`
  draws it.
- `CompanionNotes` gains `inPetMart` and `petMartPrice`, kept by hand: the
  game holds no Pet Mart price. The Pets table shows the price in Pet
  Crystals, or a dash.

`format` measured on 1.22: `ArmoryUpgradeRepo` exported with the base commit
(0302998) and with this branch; the new export adds `shelf`, `shelfCostType`
and `shelfRequires`. `SushiRepo` keeps its keys and changes values on five
rows; `SushiStationUpgradeRepo` is identical. `renderer`: no file the
decipherer imports changed.

Suite run in the `wt-W1` worktree with `generated/sections/` 1.20a, 1.20d,
1.21 and 1.22 copied in: 3545 passed, 7 skipped, 2 failed. No "real corpus not
checked" line. The two failures are `test_npc_placement`, which `main`
7f0d3f1 assigns to Task 3; nothing here touches NPC placement. ruff and mypy
report nothing in the files this task changed; the branch's other 1 ruff and
112 mypy findings are outside them.
