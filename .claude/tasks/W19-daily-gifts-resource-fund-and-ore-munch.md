# Task W19 — 1.26's new systems: Daily Gifts, the Resource Fund and Ore Munch

**Model:** Opus · **Effort:** `medium` · **Size:** L — three new systems with no repository yet. Each needs sections read into repositories, rules read as facts and a wiki page. One of them, Daily Gifts, needs a calendar that the wiki computes itself.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean**: fewest calls, batched scripts, short reports. This task may build repositories and code facts.

## Source

The maintainer, 2026-12-14: build 1.26 adds Daily Gifts, and its calendar changes every day. The update report lists six new sections that no repository reads: `GiftsSets`, `GiftsPlushies`, `GiftCodes`, `OreMunch`, `ResourceFund` and `ResourceFundInfo`. It also lists the code entries in `ActorEvents_786` (`_customEvent_DailyGifts`, `_event_DailyGifts`, `_event_3`) and the `DailyGifts` constants.

## The work

1. **Daily Gifts.** Read `_customBlock_DailyGifts` as a rules fact:
   - The day number is `Calendar_CurrentDay = floor((GlobalTime − 28800) / 86400)`.
   - The week starts on `Calendar_RootDay = 7·floor((day+4)/7) − 4`.
   - Each day's set comes from `DayRNG(day) = fract(43758.5453·sin(12.9898·day))`. `Calendar_GiftBoxType` uses `DayRNG(day)` and `Calendar_GiftSkillType` uses `DayRNG(day+1723)`, each scaled by `SetsAvailable`.
   - Also read `RewardOdds`, `RewardQTY`, `PlushieLvMax`, `PlushieLvREQ` and `BonusQtyBase` / `BonusQtyTOTAL`.

   Repositories for:
   - the gift sets: each set's plushies, gear, four bonus stats with their kinds (`pct`, `multi`, `base`) and the thresholds;
   - the plushies: name, skill, level bonuses, including Moonmoon's "2x Daily Bonus";
   - the gift codes. Whether a page shows the codes is the maintainer's call: ask.

   The page is a new **Daily Gifts** article with:
   - a calendar that shows today's gift and the next two weeks, computed by the module in Lua from the date with the game's own day and hash. No bot run and no data send happen per day;
   - the reward odds and quantities;
   - the plushie table with each level's bonus;
   - the four collection bonuses at level.

   The Lua day hash must give the game's result. Test it against the game's function over a range of days, including the floating-point edge of `sin`.
2. **Resource Fund.** Read `ResourceFund` (investments per resource: name, resource, tier, step, cost) and `ResourceFundInfo` (each skill's eight bonus lines) with the rule that applies them (`Stuff2("ResFund_BonTOT", …)`). Build a page or section with the investments, their costs and the bonuses, each with its formula. `ResourceFundInfo` holds "Filler" lines in the Choppin row: those are the game's filler and stay unpublished.
3. **Ore Munch.** Read `OreMunch` (food upgrades: name, base cost, cost growth, max, effect text) with `_customBlock_OreMunch("UpgBonus", …)`. Build the upgrades table with costs and bonuses at level.
4. **Bonuses.** Daily Gifts, the Resource Fund and Ore Munch each feed existing stats, such as Mining Efficiency, Mining EXP, Ore Carry Cap, Mining AFK, Equinox fill, Gaming bits and Sailing artifact find. Every stat they feed gains their rows on the Bonuses page.

Every value, formula and rule comes from the game. Nothing is typed.

## Acceptance

- `not-yet-read --version 1.26` lists none of the six sections.
- The Daily Gifts calendar matches the game on the days tested, checked against the in-game calendar the maintainer posted on 2026-12-14 (every day is the Mining set while `SetsAvailable` is 1).
- Everything is sandboxed at 375 px and on desktop, with a red/green change list and the readers listed.
- The maintainer's go before each write, including each new module.
