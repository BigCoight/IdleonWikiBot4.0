---
task: menagerie-lumi-bonuses
bump: minor
format: true
renderer: false
---
- New bonus list **Lumi Gains**: the Luminous Menagerie's hourly Lumi rate (`MenagerieStuff.LumiGainRate`) is a stat, listing 13 named sources on 1.23 (Coral Kid, the Lumi Gainz Zuperbit, the Arcade bonus, Menagerie Maxxing, Menagerie Boost 2, two Research Grid squares, the Clamworks, the Chlorine atom, LUMILICIOUS, the Dancing Coral, the Spiked Drink vial and the Magni Pufferfin card). The Gem Shop bundles, Pink Jelly, the Menagerie's construction bonus and the Breeding Crucible bonuses read save values no repository names, and are not listed.
- The Menagerie's boosts are bonuses: `MenagerieStuff("BoostQTY", t)` reads `MenagerieBoostRepo`, each drawn as "Menagerie Boost N" on the Luminous Menagerie page with its icon and per-level curve. On 1.23 they join Class EXP, Cooking Speed, Drop Rate, Research EXP, Spelunking POW and Summoning Essence among the named stats.
- Format: stat formulas gain the `MenagerieStuff` block; `StatBonusRepo` gains the Lumi Gains row and the boosts' grants. Tests ran in a worktree holding only 1.23's sections: tests naming 1.22 skipped there. `test_app_server.py::test_the_rules_api_returns_what_the_view_built` and `test_export.py`'s 1.23 registry case (`StatueFlairRepo` empty) fail the same way on `main`.
