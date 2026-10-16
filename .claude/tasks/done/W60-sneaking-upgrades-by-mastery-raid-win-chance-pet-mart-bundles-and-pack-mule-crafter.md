# Task W60 — Sneaking upgrades by mastery, raid win chance, Pet Mart bundles, and a Pack Mule Crafter guide

**Model:** Sonnet 5.5 · **Size:** M · **Touches:** `Module:Sneaking` and its subject, `Module:Tournament` (Raids), a Pet Mart bundles table on `Gem Shop`, `Tasks/Blunder Hills`, repositories and code facts where none hold the data

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.** **This task builds its own repositories and code facts**; a new fact is a shape (the guide). **Lean**: fewest calls, batched scripts, short reports.

## Source

GitHub issues on `BigCoight/IdleonWikiBot4.0`, read 2026-10-15:

1. **#6, marked Important**: Sneaking, `#Upgrades`: the redesign lost the unlock order and the prerequisites. Some upgrades unlock only at given Sneaking Mastery levels (The Rift). Order the upgrades by when they become available, in sections labelled by Mastery level (cards are fine). The issue's picture shows the old layout.
2. **#4 (still open item)**: Tournament/Raids: a calculator taking a total pet power and giving the chance of winning each raid difficulty, an average estimated from the game's tournament pet combat formulas. (The Tournament and Tournament/Raids pages exist, under the singular name.)
3. **#6 and #4 (the same item)**: the Pet Mart bundles, shown one at a time in the Pet Mart's leftmost panel: each bundle's cost and contents (gems, pet crystals, pet), as a Pet Mart section on `Gem Shop`.
4. **#6**: World 1 task `Pack Mule Crafter` (all 10 levels: craft 110 different items, no storage chest, leaving town or dropping items): from the game's recipes, the items to craft and the order, so all ten levels are met; a `Pack Mule Crafter Guide` section on `Tasks/Blunder Hills`. The guide is the wiki's text, labelled as worked out from the recipes, and a one-off article edit.

5. **#6, added 2026-10-15**: Pet Mart and Tournament pages give dates in Pacific time (the game's day), not UTC: Shop Day 238 is October 13, not October 14. Every date and time those subjects draw (shop days, season start and end, leaderboard days), and their column headings.

## How it runs

1. **Read-only, a stop**: each item's code lines (the mastery gates, the raid combat formula, the bundle list, the recipes and the task's counter), and the plan for each page.
2. **Repositories and facts**, with tests.
3. **Sandbox, change list, the maintainer's go per page**; Sneaking first.

## Acceptance

Each item from the game's code; the raid chance's formula shown under its calculator; issue boxes ticked on merge. **CHECK, DON'T RECALL.**
