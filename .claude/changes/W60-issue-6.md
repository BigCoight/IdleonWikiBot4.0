---
task: W60-issue-6
bump: minor
format: true
renderer: false
---
- **Sneaking upgrades are drawn by when they open.** The page's Upgrades section is cards under headings: Open from the Start (a chain from Way of Stealth, each card naming the upgrade it needs), Sneak Mastery Rank 1, 3 and 5 (the four upgrades a rank gives a prerequisite to), and Pillar Coral Levels 1 to 12. Read from the game's code: `sneaking_upgrade_gates` (the prerequisites a Sneak Mastery rank rewrites) and `sneaking_upgrade_open` (the upgrade open from the start and the level a prerequisite needs). `SneakingUpgradeRepo` rows gain `position` (the game's row, counting its unfinished row 9), `needs` and `mastery_rank`.
- **Corrected: the Jade cost of twelve Sneaking upgrades.** The cost step of the rows from Strange Symbols to Jadevalanche was taken from the repository's position instead of the game's row, so each was published too low: 10,000 times for Strange Symbols (1e13, game 1e17) and 100 times for the other eleven (Cheaper Stealth 1e18, game 1e20).
- **Pet Mart bundles** (`bundles` table, Pet Mart subject): the 14 evolving bundles in the server's offer order (`GemEvoOrder`), each with its pet, gems, Pet Crystals and price. `GemShopEvolvingBundle` fields are named: `companion`, `gems`, `pet_crystals` (were `shop_item`, `lower_number`, `upper_number`). The four bundles the server's order omits are not listed.
- **Pack Mule Crafter:** the fact `pack_mule_resets` reads the four handlers that set the task's count to 0 (opening the Storage Chest, Quick Craft, the Anvil's production hold, picking up an item that is not a card). The Pack Mule Crafter Guide on the tasks page is written once from the anvil recipes and these resets.
- Measured: 1.22 gives 28 upgrade cards in 5 groups and 14 bundle cards; the rendered Sneaking, Gem Shop, Tasks/Blunder Hills, Pet Mart, Farming and Coral Reef pages show 0 errors, 0 bad numbers and 0 leaked markup. The exported rows differ from the previous build's in the three keys added to the upgrade, the three bundle fields renamed and the three new facts.
- Tests ran in a worktree whose 1.22 sections were copied from the main checkout; the 1.20d tests skipped (build not on this disk). `test_declared_subjects.py` fails 3 cases (PetMart `mean_gap` and `longest_gap`, two Tournament) the same way on `main`.
- Not done: the raid win chance. The client holds no combat rule (the server decides each match); it waits for the rule.
