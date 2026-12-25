# Task L7: trace the bugs of issue #2, Part 8, in the game's code

**Model:** Opus · **Effort:** `medium` · **Size:** L. Twenty separate traces, each from what a player sees to the code behind it.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean:** fewest calls, batched scripts, short reports.

## Source

GitHub issue #2, "Part 8", every open box (`gh issue view 2 --repo BigCoight/IdleonWikiBot4.0`; read them there, the wording matters). Twenty stood open on 2026-12-24. The format is that of [`issue-2-part-7.md`](../context/state/issue-2-part-7.md).

## Start from what is known

Check these against the newest archived build, then reuse them instead of tracing again:

- **Doublethink Memory, Grey Hardhat, Royal Marble, the Sailing and other skill EXP multipliers:** `.claude/context/state/text-against-code-full-run.md`, `-pilot.md` and `-retest.md`.
- **Sailing EXP and the four skill EXP multipliers:** a full draft, `.claude/context/state/issue-2-sailing-exp.md`.
- **Farmer Joe:** Part 6's write-up, `.claude/context/state/issue-2-part-6.md`.
- `try-rule` runs one rule on a trial account; `bonus-sweep` runs a bonus at each of its levels.

## The work

One trace for each box, grouped so that one reading serves several:

1. **Skill EXP:** the four multipliers and the skills each leaves out; every skill whose Skill Info total differs from what is applied, as a table; the Sailing fix.
2. **Upgrades whose levels do nothing:** Doublethink Memory (the fix must leave out the Red Heart Elixir), Grey Hardhat (a redesign where every level counts), Poppy's Bonus Catching.
3. **Royal Guardian:** teleporting while an option is on; Hide Icons and the kill count and Militia; Royal Marble shown for the current world; Farmer Joe using the filled bar without a cloud save.
4. **Copper Ore checks:** the Menagerie's rounding; The Button and the Menagerie reading only the first printer slot.
5. **Limits and first-load totals:** Tower Defense's wave time, Slow Roast's growth and the Menagerie's 14,400 seconds; the Gallery multiplier before a map change.
6. **Slab, Breeding, Divinity:** lower tiers of Dungeon weapons; Breedability 9 against 10, the Tome and the Wind Walker's crit chance included; "QuadillionQuadillion".
7. **Rift Hivemind+ from a trade, Orion's Megafeathers, the leftover coin digit, and the hour lost to daylight saving time.** Some of these may be the server's: say which part the client's code settles.

An item the code cannot settle says so, with what was read and what would settle it. Never fill a gap with a guess.

## Acceptance

- One write-up for each box in `.claude/context/state/issue-2-part-8.md`: what the game says, what it does with the code, the cause, a fix, the build read. Each figure is worked out from the code.
- Where a text and its effect differ, the wiki's generated note covers it, or the write-up says why it cannot.
- The write-ups are shown to the maintainer in the session. **Nothing is posted to GitHub without their go there.** They name no task and no assistant.
- Nothing is written to the wiki.
