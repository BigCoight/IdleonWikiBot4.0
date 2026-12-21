# Task L3: trace the bugs of issue #2, Part 6, in the game's code

**Model:** Opus · **Effort:** `medium` · **Size:** L. 22 separate traces, each from the text a player reads to the code that applies it.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean:** fewest calls, batched scripts, short reports.

## Source

GitHub issue #2, "Part 6", every box still open (`gh issue view 2 --repo BigCoight/IdleonWikiBot4.0`). The earlier write-ups in that issue's comments are the format: what the game says, what it does (with the code line), the fix, where it is.

The Cape Vine item is already answered: in 1.27a `Gallery("InitializeCapeBonuses")` adds each cape's stat to `CapeVineBonTOT[stat]`, where 1.25 started from `PremHatBonTOT[stat]`. Find only which build (1.26 or 1.27) first has the fix.

## The work

Read the newest archived build's code. Group the traces by system, so one read serves several:

1. **World 7:** Amber Supply Swap (Spelunking shop); Cell Metabolism (every 10 or every 100 levels); `Spirit_Offering` never dropping where `Strange_Gold_Piece` does; the Spelunking floor with no hole to the next; Quickpay Fee and Sasaphrax Saffron's indexes; Fancy Facet and the exalted stamp multiplier.
2. **AFK and mining:** the Resource Fund's and Mashed Plush's Mining AFK Gains against the newer maps' reduction.
3. **Caverns:** the Fountain's Desire Multi square root on Green Water; which "All Cavern Resources" sources miss which resources, and Fountain Speed against Marble and Rubber Ducky; the fill bar when filling is faster than the tick, with a fix.
4. **Talents:** 1000 Hours Played for other characters; the Essence Transferal crash when every target is Lab level 1000 or more.
5. **World 6 and the Royal Guardian:** Purity Rank's bonuses the tooltip leaves out; the World 1 Royal Statue's damage multiplier; Farmer Joe locked on a maxed upgrade; Full Sneaking Auto Trash taking Pristine Charms and Symbols.
6. **Sailing:** Ender Pearl's Verisimilitude tier, then every other artifact whose tier text and applied value differ.
7. **Screens and quests:** what Codex or Quick Ref changes during a Killroy; the `Specializational` achievement since March 2026; The New Sheriff's three token recipes; Tower Defense waves ending above 0 HP; the floating platform on the Baby Boa map.

An item the code cannot settle says so, with what was read and what would settle it. Never fill a gap with a guess.

## Acceptance

- One write-up per item in `.claude/context/state/issue-2-part-6.md`: what the game says, what it does with the code, the cause, a fix, the build read. Each figure is worked out from the code, not recalled.
- Where a text and its effect differ, the wiki's generated note covers it, or the write-up says why it cannot.
- The write-ups are shown to the maintainer in the session. **Nothing is posted to GitHub without their go there.** They name no task and no assistant.
