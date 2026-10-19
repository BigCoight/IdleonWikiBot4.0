# Build 1.23: the residue, as decided

Question round of 2026-10-19, with the survey it rested on. Measured on build 1.23 (`a2657944c1f9`, captured 2026-10-17) and 1.22 (`49a106e5ea60`), against the live wiki the same day.

## Already correct

- `Module:Menagerie/data.json` on `main` equals the live page by parsed value (0 differing rows): nothing to send.
- Arcade, Clamworks, Companion, Construction, Sailing Ships and Spelunking equal live. Breeding differs only in float notation.
- Legend Talent 41 and 42 pictures are on the wiki (56 x 56). Only the "(White 1)" / "(White 2)" labels are open, and the game holds no such text.

## Decisions

1. **Arcade values by rotation: history lives in the data.** Each bonus row of `Module:Arcade/data.json` carries its earlier versions, each with the last rotation that showed it. A small hand-kept override names the first rotation of each build. `{{ArcadeShop|ids=N|rotation=R}}` draws the version held at rotation R. Seeded with the 14 bonuses whose wording changed from `+{%` to `}x` between 1.22 and 1.23 (additive to multiplicative; numbers unchanged). The bonus and effect fields are published with the game's `{` and `}` filled, as other subjects' texts are. The six rows 75 to 80 (`who knows`) are placeholders and are not published.
   - *Assumed, to be confirmed:* the 1.23 wording starts at rotation 74 (began 16 October; the build was captured 17 October).
2. **Omega Arcade Ball chance.** The game's rule is `1 / (5000 * (1 + 6 * min(8, n)) * 3.5^n)` for n balls found; the mob drops a ball when a draw falls under `Drop Rarity * that chance`. The card keeps "1 in 5K" and says it is the base chance without the player's own Drop Rarity. A calculator takes balls found and the player's Drop Rarity and shows the combined chance (base x Drop Rarity). The page explains how Drop Rarity affects the chance.
3. **Levels per Read.** Rows extend to the nearest level at 1 quintillion pages. Pages past the stack cap (`HardCappy`, 2.05 billion) cannot be held in one inventory stack; they are reachable only through the Red Jellyfish, which keeps a running total of pages read per chapter (`Menagerie[4]`, with no cap in the code) and re-reads that total. The same `PageReadingLVgains` rule gives the levels, multiplied by the Red Jellyfish's multiplier. The rows past the cap are marked as Red Jellyfish totals.
4. **Red Jellyfish** is explained from the code: one day kept per daily reset while owned; the re-reading multiplier is `floor(max(1, days^0.74))`; using it re-reads each chapter's total `min(ceil(multiplier / 3 + random(0 to 3)), 7)` times; each re-read tries the chapter's bonuses from the last, each with chance `min(0.5, (position + 0.5) / 4)`, needing the chapter's page requirement (the first bonus needs none), and the first success gains `PageReadingLVgains(total) * multiplier` levels; days then reset to 0.
5. **Coral Reef sort, the Molten Edge sprite, PR #7 and the Sailing ship pictures** are done in this task. Uploads are planned and shown first, one go per file.
6. **Defaults (not overruled):** Breeding draws two tables (Arena Bonuses and Crucible Bonuses, the latter gated by Crucible rounds 5, 10, 15, 20, 25, 35, 50, 60, 70, 85, 100, 125, 150, 175, 200, 250 and the Menagerie unlock "Unlock the Crucible Mode in the Breeding Arena"); Construction shows a second chance column for the Menagerie unlock "Boost the Max Tiny Cog Tier to T11" (T10 1 in 1,024, T11 1 in 1,024; the unlock's own text says about 1 in 2000, which the code does not give: developer list); Spelunking chapter 7 is named "Burning Crusade" and published; `Module:AtomCollider/data.json` links `[[Luminous Menagerie]]`; `DESC2` keeps CompanionDB's value when equal to `DESC` and `Module:Companion` appends " (no change in bonus)" to an unchanged upgraded effect; Big Sig Fig lists every max-level source on its card; `Sailing.LootMulti` is named so the loot list shows the captains' bonus as a separate multiplier; the Clamworks gets a Scurgeworks section.

## Measured while building

- Arcade: 74 bonuses are published (the six `who knows` rows are left out); the 14 reworded ones keep their 1.22 wording through rotation 73. The rotation boundary is `overrides/wiki/arcade_rotations.toml`.
- Levels per Read: 103 levels to 947 quadrillion pages (the nearest level under one quintillion; floats are exact to 2^53, about 9e15, so the larger figures are shown to three significant figures only).
- Spelunking chapter 7: the repository read it all along; the override flagged it as padding. A chapter is padding now only while its bonuses are all `Filler`.
- Scurgeworks: nine upgrades at one Scurge point a level, opening at Scurge level 0, 5, 10, 25, 50, 100, 250, 500 and 1000; the Scurge EXP the next level takes is `(50 + 15 L) * 1.08^L`.
- Coral Reef: the Molten Edge fish is sprite 673's Fishie1, 10 frames of 100 ms; ship tiers 7 and 8 are sprite 359's CaptBoat frames 7 and 8, whose content box is 45 x 37 (tiers 1 to 6 on the wiki are 76 x 68, twice the 38 x 34 box of tier 6).

## Settled by the code

- **Captains' LOOT bonus.** 1.22: loot value = base x (1 + (sigil + captain + artifact + 25 * min(30, n) + arcade + vault) / 100) x ... 1.23: `BoatValue = base * (1 + captain / 100) * DaveyJones * LootMulti`, with `LootMulti` the former bracket without the captain, now also times Companion 56 and the Menagerie boost 9.
- **No Meal Left Behind.** The code is the same in 1.22 and 1.23: the daily +1 stops at `CookingMealMaxLVlol`. No literal 150 exists; the cap is a sum.
- **What's Under The Log 75%.** No `BogLogGuess` or equivalent in the 1.23 bundle; not found.
- **Royal Armory cost types.** The game names no resource (`RGres<N>.png`, ten to a world). The four changed upgrades use resources 11, 14, 32 and 36 on the live data; the Wool Ball's index is not in the game's text. Developer list.

## Read from the game's code, not written

The prose and numbers this task publishes about the game are read by facts or run from the game's own rules, each fact refusing when the code changes its shape: the Clamworks `$` fills of both pages (`clamworks_fills`, `clam_value_rules`, run and fitted by `ClamworksFillRepo`, the discount and decay constants taken as the roundest that still fit every level), the Scurge kill (`scurge_kill`), the Red Jellyfish's days, totals and re-read loop (`red_jelly_reread`), the Omega ball drop (`omega_ball_drop`) and the chapter names (checked against the page items). Prose the code does not pin was dropped: the Crucible Mode's description, what the extra Tiny Cog tier does to the chances, and the word "active" before the Scurgeworks' kills.

Still written by hand, each named for a decision: the rotation boundary of the Arcade (`arcade_rotations.toml`), the Multikill formula of MULTI-SCALPING and the Clamworks cost formulas in `subjects/clamworks.py`, the side jellyfish's colours, banner words and panel texts in `repos/world7/menagerie_jelly_repo.py` (pictures and screen literals), the GIF canvas and ship box, and the stat names. The 80 hand-listed bonus names on the Skillingbonus pages are the wiki's own lists; see `stacking-chip-names.md`.

## Open items settled after the first report

- **"White 1" and "White 2" Legend Talents** are `Minehead My Beloved` and `Two Time Jelly Operation` (talents 41 and 42): the game sets both names when the Menagerie unlock "Adds 2 new White Legend Talents to Whallamus" is owned (`UnlockOwned` 14). The wiki carries both, with their pictures, from the 1.23 rollout; "White 1" and "White 2" are the issue's words, not the game's.
- **Notes page names, the Mutation card's level-0 chip and the mechanic rows' notes page** were done on the wiki before this task (`Data:Companion Notes`, `Data:Gem Shop Notes`, `Data:Talent Notes`, `Data:Tome Notes`, `Data:Skilling Mechanics Notes`; `first_effect` on the Mutation card); the open-items record had carried them over unchecked.
- **Stacking chips (open).** `AnvilProduceStats.ProductionSpeed` is `ProdSpdBonus * (1 + SkillStats(TownProdSpeedPCT) / 100)`, but the stat named Anvil Production Speed is `ProdSpdBonus`, which does not read it. A Bubble's brewing multiplies the player's `CauldronStats.ResearchSpeed` (grants: Busy Brewin', Alch Go Brrr Stamp, Make or Break, Brewstachio, Potion Package, Mafioso; includes Sigil Speed, WIS and Town Skill Production) by `SpecificSpdBonuses` in the brewing code, and only `SpecificSpdBonuses` is the stat named Bubble Cauldron Speed. Neither named stat reads the town-skill term, so Broken Time draws no chip on either list.
