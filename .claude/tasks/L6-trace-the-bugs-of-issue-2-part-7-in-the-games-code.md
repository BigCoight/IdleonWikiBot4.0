# Task L6: trace the bugs of issue #2, Part 7, in the game's code

**Model:** Opus · **Effort:** `medium` · **Size:** M. Six separate traces, each from what a player sees to the code behind it.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean:** fewest calls, batched scripts, short reports.

## Source

GitHub issue #2, "Part 7", six open boxes added 2026-12-22 (`gh issue view 2 --repo BigCoight/IdleonWikiBot4.0`). The format is that of Part 6's write-ups: [`issue-2-part-6.md`](../context/state/issue-2-part-6.md).

## The work

Read the newest archived build's code.

1. **Jars, Break All:** when the button is drawn and when it answers a click, against the Engineer's `Break All Button` upgrade; the condition that is missing.
2. **Unreachable platforms:** every map with a platform that is invisible, off the screen, or has no usable link, with its coordinates. Part 6's Baby Boa write-up says map 19 is the only map whose platform has no usable link. The box names Froggy Fields and Sleepy Skyline too: check both, say whether the test used there was too narrow, and correct that write-up if it was. Say for each map whether Killroy or anything else puts monsters there.
3. **Refinery storage:** 8 slots, 9 salts. Where the ninth salt goes when every slot holds another one: lost, held back, or the cycle stops.
4. **Pet Yard:** the test that decides which pets may be placed; why Trasher and Eggshell pets are refused; the smallest change that lets them in; any other genetics whose bonus needs the Yard and is refused.
5. **Miniature Soul Apparatus, All Quick:** the cards awarded by a single click and by All Quick, for the same charge; the change that makes them equal.
6. **Parchment Doubleprint (Royal Armory):** the chance as the text states it and as the code applies it, where the roll is, and whether two parchments are given.

An item the code cannot settle says so, with what was read and what would settle it. Never fill a gap with a guess.

## Acceptance

- One write-up per item in `.claude/context/state/issue-2-part-7.md`: what the game says, what it does with the code, the cause, a fix, the build read. Each figure is worked out from the code.
- Where a text and its effect differ, the wiki's generated note covers it, or the write-up says why it cannot. Item 6 is told to L4.
- The write-ups are shown to the maintainer in the session. **Nothing is posted to GitHub without their go there.** They name no task and no assistant.
- Nothing is written to the wiki.
