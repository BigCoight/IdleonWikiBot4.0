# Task L8: trace the bugs of issue #2, Part 9, in the game's code

**Model:** Opus · **Effort:** `medium` · **Size:** M. Ten separate traces, each from what a player sees to the code behind it.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean:** fewest calls, batched scripts, short reports.

## Source

GitHub issue #2, "Part 9", every open box (`gh issue view 2 --repo BigCoight/IdleonWikiBot4.0`; read them there, the wording matters). Ten stood open on 2026-12-25. The format is that of [`issue-2-part-8.md`](../context/state/issue-2-part-8.md).

## The work

One trace for each box, against the newest archived build:

1. **Stuck or frozen play:** a Crystal Custard or Flying Worm on Wurm Highway that cannot be killed; a Spelunking floor with no way down in Auto mode; the freeze on killing the last rift mobs while standing on the portal; Promotheus's "Slovian Scare" sticking and looping when the class is picked early.
2. **Drawn wrong:** the 11th character untied in the Ninja Castle, on floor 9 with its HP bar on floor 11; the 3D Printer's pink text for the 6x falling back to orange.
3. **Buttons and links:** Resource Replenish at level 1,000 still showing its button; the unseen "Yesterday's Raid" button; Glimbo's missing pack link in the Green Candle.
4. **Pet tokens:** refuse Abacus Frog and refund the tokens already used, as was done for Glunko Supreme.

An item the code cannot settle says so, with what was read and what would settle it. Never fill a gap with a guess.

## Acceptance

- One write-up for each box in `.claude/context/state/issue-2-part-9.md`: what the player sees, what the code does, the cause, a fix, the build read. Each figure is worked out from the code.
- The write-ups are shown to the maintainer in the session. **Nothing is posted to GitHub without their go there.** They name no task and no assistant.
- Nothing is written to the wiki.
