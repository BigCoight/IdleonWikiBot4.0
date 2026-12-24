# Task W33: Arcade shop bonuses with Guppy

**Model:** Opus · **Effort:** `medium` · **Size:** S. The data is already built; what is left is bringing one commit onto main, checking it, and publishing the Arcade by itself.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean:** fewest calls, batched scripts, short reports.

## Source

GitHub [#14](https://github.com/BigCoight/IdleonWikiBot4.0/issues/14), its two Arcade boxes (2026-12-21). **They are new: they ask for the effect of Guppy, a pet added in 1.27.** They are not the older request of #13 (columns with and without Spirit Reindeer), which is live and ticked.

1. **Arcade#Bonus_Rotation:** two more columns beside Lv 102: with Guppy, and with Guppy **and** Spirit Reindeer.
2. **Arcade/Gold_Ball_Shop_Rotations:** Max Bonus includes Guppy (Lv 102 multiplies by 7, not 6).

## What exists

- Commit `db409723b` on `task-W115b` (worktree `../wt-W115b`): the companions the Arcade rule reads, the new values on the shop's rows, and tests cut from 1.26 and 1.27. It is that branch's only commit not on main, and it merges without a conflict. Read its handoff's newest "Resume here", `.claude/handoff/W115b.md` on that branch.
- The rule (`ArcadeBonus`): at level 102, `min(10, 6 + Guppy)`; Spirit Reindeer doubles it.
- The draft `Module:Arcade` named in the handoff was in a scratch folder. If it is gone, write the change again on the live module.

## The work

1. Bring that commit onto your own branch from main. Leave `task-W115b`, its worktree and its session alone.
2. Build on 1.27a and check the values against the rule: Lv 102 alone, with each pet, and with both.
3. Update the article's sentences that say what Max Bonus includes: on Arcade, "and the Spirit Reindeer pet's bonus" and "these stack for a total of 4x".
4. An upgraded pet passes a different value to the rule. Say what the upgraded Guppy and Spirit Reindeer give, and ask the maintainer whether "absolute maximum" should count an upgraded Guppy. The columns show the plain pets, as the box asks.
5. Publish **the Arcade only**: `Module:Arcade`, `Module:Arcade/data.json`, and the articles or templates that need a change. The Bonuses and other pages of the subject rebuild are not part of this.

## Rules

- Build from the live page and the live module. List every key another module reads from the Arcade's data before changing one.
- Nothing is written to the wiki without a go: sandbox at 375 px and desktop, change list, then the ask, in your own session.

## Done when

- The touched tests, `ruff` and `mypy` pass, both pages render without errors, and the work is on its own branch, READY for the master.
