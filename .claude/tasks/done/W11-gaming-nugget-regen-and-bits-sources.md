# Task W11 — Gaming: a Nugget Regen sources table and the missing Bits sources

**Model:** Sonnet 5.5 · **Effort:** `medium` · **Size:** M — find each multiplier in the code, give it a bonus row, and add one new stat table.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean**: fewest calls, batched scripts, short reports.

## Source

GitHub [#13 Claude To-Do List (Part 8)](https://github.com/BigCoight/IdleonWikiBot4.0/issues/13), the Gaming Nugget Regen box and the Gaming Bits box. Tick each one when it is live, with a comment on what was done.

## The work

1. **Gaming Bits sources.** Add the sources missing from the Gaming Bits table under [[Gaming#Gaming Bonuses]]:
   - Nugget multiplier
   - Immortal Snail multiplier
   - Rat King crown multiplier
   - Log Book multiplier
   - Palette multiplier (on gives 100x compared to off)
   - Log Game highest round multiplier
   - POiNG high score multiplier

   Read each one from the code that builds the bits gain. Give each a row through `overrides/wiki/bonus_systems.toml` and the repository or code fact that holds it, never typed. A multiplier the code computes from a save value is shown as its rule, with `{N per level}` where it scales.
2. **Gaming Nugget Regen.** Add a new sources table for Nugget Regen in Gaming Bonuses, built the same way as the other stat tables (the Bonuses data and `Module:Bonuses`). Every source comes from the code that computes the regen.

## Acceptance

- Every new row is drawn from the game, with its notes page empty.
- It is sandboxed at 375 px and on desktop, with a red/green change list.
- Before the send, list every reader the change reaches.
- It gets the maintainer's go before each write.
- Both boxes on #13 are ticked when they are live. **CHECK, DON'T RECALL.**
