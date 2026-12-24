# Task W32: Plushie pictures, the statue calculator's Enchant Chance, and where each Lens comes from

**Model:** Opus · **Effort:** `medium` · **Size:** M. Two are small table changes; the reasoning is in finding every source of each Lens and its largest amount from the code.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean:** fewest calls, batched scripts, short reports.

## Source

GitHub [#14](https://github.com/BigCoight/IdleonWikiBot4.0/issues/14), three of the five boxes added 2026-12-24. The other two are the master's: the Sneaking heading and the Data Digging answer.

## The work

1. **Plushies** (Daily_Gifts#Plushies): one name cell for all of a plushie's rows, its picture above the name.
   - The span is the number of levels the plushie has in the data, never a typed 3: the box asks that a fourth level widen it by itself.
   - Look on the wiki for each picture first (by SHA-1); list any that are missing. An upload needs its own go.
   - Today: `p.plushies` in `Module:DailyGifts`, `DailyGiftPlushieRepo`, `DailyGiftPlushieLevelRepo`.
2. **Royal Statues** (Royal_Guardian#Royal_Statues): the level typed into the calculator also changes the Enchant Chance shown. Find in the code what the chance depends on, and draw its formula from the rule. Say so if the Restore Chance moves with the level too. Today: `layout.statues` in `Module:RoyalGuardian`.
3. **Lenses** (Research#Observations, the Lenses table): in each row's Effect cell, a table collapsed by default with every source of that Lens, the most each source gives, and the total a player can reach.
   - The look and the sums follow the Talent Book Library's maximum level sources table; use what draws that one.
   - The sources and amounts come from the game's rules, on a repository, with no typed number. A source a player cannot reach yet is named and left out of the total.

## Rules

- Build from the live page and the live module. Read `docs/library.md` before writing a helper.
- Hidden caps are changing `Module:Bonuses`, the item box and 17 system modules on another branch. None of them are needed here; do not edit them.
- Nothing is written to the wiki without a go: sandbox at 375 px and desktop, change list, then the ask.

## Done when

- The touched tests, `ruff` and `mypy` pass. The statue calculator is checked against the rule at several levels, and each Lens total against its rule.
- The work is on its own branch, READY for the master.
