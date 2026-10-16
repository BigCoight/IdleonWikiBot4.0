---
task: menagerie
bump: minor
format: true
renderer: false
---
- New: the Luminous Menagerie (build 1.23), read from the game. `MenagerieMissionRepo` (33 missions: text, base requirement, increase per claim, unit), `MenagerieUnlockRepo` (25 unlocks: text, hover text, Lumi cost, the rank each opens at, the Omega Ball odds), `MenagerieBoostRepo` (25 boosts: text, bonus per level, the rank each opens at, the cost of a level as a calculator formula) and `MenagerieRankRepo` (ranks 0 to 45: Shells to the next rank, Shells spent, unlocks and boosts open).
- New code facts: `menagerie_rules`, the game's `MenagerieStuff` rules stored and run (costs, rank gates, Shells a rank, the Lumi rate, the Omega Ball chance); `menagerie_cost_growth`, each boost's cost growth, read as a shape.
- New data page `Module:Menagerie/data.json` and module `Module:Menagerie`. The rank box shows each output on its own line, with its formula until a rank is typed. Lumi is drawn with its coin before every figure, as coins are. New glyph: font 650's Lumi coin, `Lumi Text Icon.png`.
- `wiki-data --only` builds every subject before narrowing to the named page, so a subject on a build where another subject fails cannot be sent with it. The Menagerie data page was created from the subject's own page text instead.
- Measured on 1.23 against the game's screen at rank 12: unlock costs 10, 27, 82, 259, 793; boost costs 31, 32, 37, 100, 253; rank 12 needs 5 Shells, with 9 unlocks and 9 boosts open. Format: four new repositories and two new facts; no existing key changed. Tests ran in a worktree holding only 1.23's sections: tests naming other builds skipped there.
