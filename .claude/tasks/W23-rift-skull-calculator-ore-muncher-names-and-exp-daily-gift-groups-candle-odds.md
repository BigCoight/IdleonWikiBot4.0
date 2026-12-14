# Task W23: issue #14's open items and the parallel export crash

**Model:** Opus · **Effort:** `medium` · **Size:** L.
- Five wiki items, each needing its formula read from the game: skull requirements, nametag odds, muncher EXP, gift grouping and muncher names.
- One tooling fix.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean:** fewest calls, batched scripts, short reports.

## Source

- GitHub issue #14, "Claude To-Do List (Part 9)", items 1 and 4–7. Items 2 and 3 belong to W21.
- The master session's 1.26 export run.

## Order

The Ore Muncher items (2 and 5) build on W21's Ore Muncher move and calculator fix. Merge main into this branch once W21 has merged, then build those two on the live page. The other items can start at once.

## The work

1. **The Rift: a Celestial Skulls section (#14 item 1).**
   - Add a calculator. Its input is the skull number; its output is that skull's five mission requirements.
   - Show the crystal skull drop odds on the requirement it belongs to, as `{{Chancedisplay}}`.
   - Link to this section from Celestial Skull's empty description in Rift Bonuses → List of Bonuses.
   - Read the requirement formulas from the game's code, as a rules fact. W8 already reads the skulls' four bonuses as named rows, so reuse those.
2. **Ore Muncher section names (#14 item 4).** Name each section from the game's `OM_NameA<n>.png` art, not "Ore Muncher <n>":
   - `OM_Name0` reads Sparkie, so Ore Muncher 1 becomes Sparkie Ore Muncher.
   - Ore Muncher 3 becomes Vampirium Ore Muncher.

   Look for the names as game text first. If they exist only as pictures, keep them in an override, with a check that the art count matches the muncher count on each build.
3. **Daily Gifts rewards grouped by gift type (#14 item 5).**
   - Each gift type, or set, is its own group.
   - 1.26 has only the Mining set (`SetsAvailable=1`), so the table must grow by itself when a build adds sets.
4. **Glimmerwick Candle: nametag odds per tome threshold (#14 item 6).** For each top-X% threshold, show the chance as `{{Chancedisplay}}` (for example, 1 in 50 for the top 1%). Read the threshold → chance mapping from the game.
5. **Ore Muncher EXP (#14 item 7).**
   - A table of the EXP needed for each level up to 30.
   - A calculator for any level.
   - The formula comes from the game, as a rules fact.
6. **The full export crashes when it runs in several processes.**
   - The command `export --version 1.26 --no-cache` fails with `BrokenProcessPool` at repository 1/598, even with `--workers 2`. Memory was not short.
   - `--only StatBonusRepo --workers 1` works.

   Find the cause. Likely suspects are a worker importing something that fails under spawn, or an object that won't pickle. Fix it, and add a test that runs a small export across two processes.

## Acceptance

- Each wiki item is drawn from the game, with tests on cuts.
- The drafts are sandboxed at 375 px and on desktop, with a Changes page.
- A full export runs across several workers.
- The maintainer's go, typed in this session, before each wiki write.
- When it merges, tick #14 boxes 1 and 4–7.
