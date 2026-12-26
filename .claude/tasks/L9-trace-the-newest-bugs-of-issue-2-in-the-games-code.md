# Task L9: trace the newest bugs of issue #2 in the game's code

**Model:** Opus · **Effort:** `medium` · **Size:** M. Nine separate traces, each from what a player sees to the code behind it.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean:** fewest calls, batched scripts, short reports.

## Source

GitHub issue #2, the open boxes added on 2026-12-26 (`gh issue view 2 --repo BigCoight/IdleonWikiBot4.0`; read them there, the wording matters). The format is that of [`issue-2-part-9.md`](../context/state/issue-2-part-9.md).

## The work

One trace for each, against the newest archived build:

1. **Tower Defense:** whether Frozone Malone only targets enemies on its left, and the fix if so.
2. **Coral Kid's singularity mode:** the first upgrade stays locked and says it needs 500 total divinity levels.
3. **Daily gift prompt:** clicking it during an event minigame closes the minigame's screen.
4. **Fountain, Luck fo' REAL:** the "1 in N" odds shown against the real base odds.
5. **Fountain, Rupie Monie:** the total bonus missing from its text, against Mythril Transience and Sharp Surrogate.
6. **2 HR Time Candy:** extra candy from holding the craft button (120 give 62), and more after quick clicks (67). Say whether other recipes do the same.
7. **Event pet roll:** "Waiting for server" for ever when the pet storage is full; an error message instead.
8. **Spelunking's shadow strikes** missing some objects with some tool types: an older open box.
9. **Coral Kid's volcano, not a box yet:** choosing Omniphau appears to give Goharut's minor link bonus, and choosing Goharut does not. Found while listing the divinities' link sources; confirm it from the code by yourself before writing it up.

Leave these open boxes alone, they need evidence from players: QuadillionQuadillion, the daylight-saving hour, Wurm Highway, the Spelunking floor with no hole, the rift freeze.

An item the code cannot settle says so, with what was read and what would settle it. Never fill a gap with a guess.

## Acceptance

- One write-up for each in `.claude/context/state/issue-2-part-11.md`: what the player sees, what the code does, the cause, a fix, the build read. Each figure is worked out from the code.
- The write-ups are shown to the maintainer in the session. **Nothing is posted to GitHub without their go there.** They name no task and no assistant.
- Nothing is written to the wiki.
