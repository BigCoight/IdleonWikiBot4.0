# New sections from the game: Exotic limit, doublers, Gambit and Singularity calculators, portal locks, golden food

The maintainer's answers to the question round, 2026-10-21.

1. **Exotic Market limit and Summoning doublers are max-level entries.** The
   sums `FarmingStuffs.ExoticPurchasesAllowed` (`round(4 + ...)`) and
   `Holes.Gambit_SummoningDoublersLeft` (`max(0, round(... - in use))`) are read
   by the max-level rules fact, so the base and each source's multiplier come
   from the code; each subject publishes a `max_levels` entry and
   `Module:Max Level` draws it: a bulleted list on Farming (`sources`), a
   table with its total on Summoning (`table`). No new module.
   Reason: the module already draws a base, sources and a most; a second
   drawing of the same shape would duplicate it.
2. **The Gambit calculator takes one page input, the total Gambit Points**
   (after the multiplier, as the game shows it). Each card shows its bonus at
   that total, or that it is locked below its threshold. The formulas
   (`GambitPtsREQ`, `GambitBonuses`) are read from the code by a fact, which
   also replaces the threshold formula typed in `gambit_rows`.
3. **Singularity Mode is a table of its own**, `singularity` on
   `Module:CoralReef/data.json`, numbered 1-6 as the Singularity screen's slots;
   `kid` keeps the six Divinity upgrades. Where the split falls is read from
   the code (`CoralKidUpgCost`'s branches), not typed.
4. **The Spiral calculator has four fields**: Divinity Points, Active Kills,
   Time Elapsed (hours) and the level of the upgrade raising the Transmute's
   base value. Without the fourth the result is wrong for every owner of that
   upgrade. Its formula (`CK_BaseValue`, `CK_KillMulti`, `CK_TimeMulti`,
   `CK_TotalValue`) is read from the code. Hand check: 1e15 PTS, 1e8 kills,
   200 h, level 0 gives 447 Spirals.
5. **A multi-character portal lock is a Characters column** on the portal
   tables, read from `CustomMaps.MapMulticharReq` through a new repository:
   how many characters must each clear the map's kills before its first exit
   opens. Each world page gets a `== Portal Requirements ==` section before
   `== Characters ==` drawing its world.
6. **An exit a multi-character lock guards is kept** even where the walk would
   drop it as the way back (Molten Edge's 7-character lock).
7. **The golden food bonus is a bonus-flow stat** (`GfoodBonusMULTI` inside
   `GoldFoodBonuses`), its sources in two groups, multiplying and adding, drawn
   on The Beanstalk with `{{#invoke:Bonuses|list|stat=...}}` like the other
   bonus lists. A source the code counts twice is listed twice, as applied.
8. **Every page this touches is built from 1.23**, Summoning, Caverns and
   Beanstalk included (on 1.22 live until now). Their other 1.23 changes are
   published with them, so each one's diff is shown table by table before its
   go.
