# Sneaking upgrades by gate, Pet Mart bundles, Pack Mule Crafter guide (W60)

Question round of 2026-10-15; the maintainer's answers and the readings behind them.

1. **Sneaking upgrades are cards under headings, one heading per gate; a heading
   may hold a single card.** Gates read from the game: open from the start (a
   chain from Way of Stealth, each card naming the upgrade it needs), Sneak
   Mastery rank 1 (Gemstone Pilfer, Mastery Loot), rank 3 (Way of Bargain), rank 5
   (Centurion Lineage), and Pillar Coral levels 1 to 12 (Strange Symbols to
   Jadevalanche). The rank is the highest Sneak Mastery rank reached
   (`OptionsListAccount[232]`). *Why:* the screen opens row `r` when the level of
   `NinjaUpg[r][9]` is at least 1, and rewrites four of those columns by rank
   (`sneaking_upgrade_gates`, `sneaking_upgrade_open`).
2. **The cost formulas of the 12 rows from Strange Symbols on are corrected in
   the same change.** The repository leaves out the game's unfinished row 9, and
   the cost step `10^⌊2(r−15)⌋` was computed from the repository's position, not
   the game's row: Strange Symbols was published at 1e13 (game: 1e17), Cheaper
   Stealth at 1e18 (game: 1e20). The upgrade now carries its game row
   (`position`).
3. **The raid win chance is held.** The client receives each match already
   decided and replays `a-b`, `a+b` and `axb` events; the server's combat rule is
   in no readable file, and the readable server documents hold rosters and top
   three results only. The maintainer will supply an image of the rule.
4. **Pet Mart bundles:** lower number = gems, upper number = Pet Crystals, price
   = dollars + .99 (confirmed from the panel). A new `bundles` table on the Pet
   Mart subject, drawn on the Gem Shop. Only bundles the server's `GemEvoOrder`
   names are listed (14 of 18), in that order, with the order as a column; the
   maintainer asked for the predefined order to be shown. The names lose the
   game's trailing colon and are title-cased (the game draws capitals only).
5. **Pack Mule Crafter Guide: two lists**, "Fewest Materials" (recipes by the
   total quantity of raw materials after expanding intermediate crafts) and "Lowest
   Level First" (by the recipe's required Smithing level, ties by materials). Each
   stops when the count of distinct items crafted (a recipe and every recipe it
   takes as an ingredient) reaches 110, with the tier cuts 3, 8, 14, 24, 34, 45,
   55, 70, 90, 110 marked. The counter's resets are read from the code
   (`pack_mule_resets`); "leaving town" and "dropping" have no test in it.

Unresolved, on `reports/questions-for-the-developer.md`: what `AnvilProdCFShold`
and `ClickQuickCraft` are in the player's terms.
