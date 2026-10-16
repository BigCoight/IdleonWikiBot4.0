---
task: build-1-23
bump: minor
format: true
renderer: false
---
- Build 1.23's changed code reads again. The Tiny Cog roll follows its loop limit (nine plus one with the Menagerie unlock; the top tier is T11), the Clamworks names follow the second page of upgrades (eighteen names), the Research grid keeps its four Legend Talent squares and reads the Menagerie rule that raises nine Legend Talents by 3, the Coral Kid reads twelve upgrades (cost at level 0, growth per level and bonus each) and nine dancing corals, and the endless arena reads its second health rule (Crucible Mode). `extract --facts-only` on 1.23 reads 236 of 237 records; the one it refuses, the Clamworks class EXP multiplier, is a rule the game removed.
- Three readers that built no rows now build them: statue flairs (a fourth tier with the Menagerie unlock), meal level costs (ten more levels), ship frames (an eighth, from level 600 with the Menagerie unlock; `needs_menagerie_unlock`). They bind the unlock as owned, as the cooking reader already does for the Jade Emporium.
- New optional fields, so builds before 1.23 load unchanged: `TinyCogRoll.climb_unlock`, `CoralRules.kid_cost_bases`, `ResearchGridFills.menagerie_legend_talents`, `PetArenaRules.rules.hard_health`, `BreedingInfiniteTerritory.hp_hard_by_cycle`, `SailingShipFrame.needs_menagerie_unlock`. `TinyCogRoll.tier_chances` takes `unlocked`.
- Measured on 1.23: 465 of 471 repositories read at least 80% of their 1.22 rows; the six that do not are the server-section repositories (no server snapshot for 1.23) and the removed class EXP rule. The 1.23 data pages Divinity, FriendBonuses, Gaming, Minehead, PetMart and Tournament cannot be built until a 1.23 server snapshot exists. Tests ran in a worktree: 1.22 and 1.23 sections were copied in from the main checkout; the four tests that need build 1.20d skipped.
