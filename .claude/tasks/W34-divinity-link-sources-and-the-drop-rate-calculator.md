# Task W34: Where divinity links come from, and a drop rate calculator on Coins

**Model:** Opus · **Effort:** `medium` · **Size:** M. The calculator is small; the link sources have to be found in the game's code, one by one.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean:** fewest calls, batched scripts, short reports.

## Source

GitHub [#14](https://github.com/BigCoight/IdleonWikiBot4.0/issues/14), two boxes of 2026-12-26.

1. **Divinity:** a section showing the other sources of the divinities' link bonuses, above all the account-wide ones, besides Doot. The issue names Pocket Divinity (The Caverns), Coral Kid, a Research grid square for Arctis, and the Snehebatu link in the Gem Shop, "etc.".
2. **Coins#Money_Bonuses:** is there a limit to the Money DropRate Breakpoints table? If not, a calculator that takes any drop rate.

## What is known

- **No limit on the count.** `DropOdds(kills, chance)`: with `chance × Drop_Rarity × kills` above 2 it returns that number rounded, with no maximum. At or below 2 it rolls 0, 1 or 2. Read in 1.27a's bundle. Check that nothing after it caps what a coin drop gives, and that `Drop_Rarity` has no maximum of its own, before the page says there is no limit.
- The table is `{{#invoke:Mechanics|drops}}`, from `DropCountFacts`, built in `subjects/account/character_slots/mechanics.py`. `Module:GameTable` has a calculator (`T.calculator`): use it, not a new one.
- The article has two sentences under the table (+200% per +2.00 drop rate, and the +0.01 hint). Check both against the rule.
- Divinity's article already has prose on King Doot, Coral Kid (Ballthezar), and Arctis with Pocket Divinity, near "The Divines". The section should gather these, not repeat them.

## The work

1. Find every place in the code that asks whether a character is linked to a divinity, or gives a divinity's major or minor link bonus without a link. List each source with what it gives, which divinity, whether it covers one character or the account, and how it is unlocked. Do not stop at the four the issue names.
2. Publish them as a table drawn from game data (a fact or repository, a subject, `Module:GameTable`); prose stays in the article. New facts and repositories are allowed for this task.
3. Add the drop rate calculator beside the breakpoints table.

## Rules

- Build from the live pages and modules. Tables start expanded.
- Main's `generated/` is read by other sessions: no extract on main.
- Nothing is written to the wiki without a go: sandbox at 375 px and desktop, change list, then the ask, in your own session. A new module needs its own go. W26 and W30 may be sending: one send at a time.

## Done when

- The touched tests, `ruff` and `mypy` pass, both pages render without errors, and the work is on its own branch, READY for the master.
