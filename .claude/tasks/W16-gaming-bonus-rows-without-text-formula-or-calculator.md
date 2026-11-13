# Task W16 — Gaming bonus rows without text, formula or calculator

**Model:** Opus · **Effort:** `medium` · **Size:** M — read each row's text and rule from the code, then fill it to the per-level standard.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean**: fewest calls, batched scripts, short reports.

## Source

The maintainer, 2026-11-14: the Gaming boxes on [#13](https://github.com/BigCoight/IdleonWikiBot4.0/issues/13) were ticked, but some of the bonus rows added for them still have no description, formula or calculator.

## The work

In `Module:Bonuses/data.json` (1.25), these rows on the Gaming page have no `text`:
- Biggest Gold Nugget, Log Book Species Discovered, Palette Screen On (they have a curve but no text);
- Bog Log (Highest Round), King Rat Crowns Found, POiNG High Score, Immortal Snail (Bits Multiplier), Mutation (Upgrade) (no text and no curve);
- the eleven MSA Bonus rows: Class EXP, Cooking Speed, Damage, Farming EXP, Gaming Bits, Jade Coins, Research EXP, Sailing Speed, Skill EXP, Spelunking POW, Summoning Essence.

Some rows that have text leave a placeholder unfilled:
- **Bits Per Achievement** reads `(}).` and `x{` with no value;
- **Sprout Value** reads `{` with no value or curve.

For every row:
1. Give it the game's own description where the game has one. Where it has none, the row's text is the bot's wording of what the rule does, labelled as the bot's.
2. Give it its formula: a curve, or a rules fact run against the build. Every row that grows with an input gets its `{N per level}` notation, its at-level lines and a calculator, to the standard of the rest of Gaming Bonuses.
3. Fill every placeholder from the game's value.

Then make the gap a check: a bonus row with no text, or with a placeholder no value fills, fails a test on the newest build, with a shrinking exception list. Use the existing bonus checks; don't write a new walker.

## Acceptance

- Every row above reads like its neighbours on Gaming Bonuses, drawn from the game, with its notes page empty.
- The new check passes on the newest build.
- Sandboxed at 375 px and on desktop, with a red/green change list and the readers listed.
- The maintainer's go before each write.
