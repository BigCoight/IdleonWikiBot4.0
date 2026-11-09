# Task W8 — Page fixes from the to-do issues, the slow Alchemy page, unread bonuses and the cavern respawn bug

**Model:** Opus · **Effort:** `medium` · **Size:** L — about fifteen independent fixes, each small, most read from the code. Done one page at a time, each with its own go.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean**: fewest calls, batched scripts, short reports. This task may build repositories and code facts.

## Source

The maintainer's GitHub lists. Each item below is one box there. Tick it when its change is live, and comment on what was done:

- [#9 To-Do Part 7](https://github.com/BigCoight/IdleonWikiBot4.0/issues/9)
- [#6 To-Do Part 5](https://github.com/BigCoight/IdleonWikiBot4.0/issues/6)
- [#2 Bugs for Lava](https://github.com/BigCoight/IdleonWikiBot4.0/issues/2)

## The work

### From #9

1. **Royal Armory pictures:** on [[Royal Guardian#Royal Armory Bonuses]], Royal Marble shows `Royal_Armory_Upgrade_42.png`; the right picture is `Royal_Armory_Upgrade_6.png`. Check every upgrade's picture in the bonus module and fix each one wrong, by the rule that picks it, never one row at a time.
2. **Raids:** on [[Tournament/Raids]], the "(Name) Loot Changes" table is titled by the difficulty, not the raid: `Nightmare Raid Loot Changes`, not `The Watery Grave Loot Changes`.
3. **Transmute calculator** on [[Coral Kid]]:
   - Check that the Time Elapsed part's diminishing returns follow the game's formula. Past some number of hours, the increase is much smaller.
   - Show each field's worked value beside the calculator: the Singularity Spirals for the Divinity points typed, and the active-kills and time-elapsed multipliers.
4. **Silver Jellyfish** ([[Luminous Menagerie#Silver Jellyfish]]): list the MISC obol stats that qualify for its bonus multiplier, read from the code. Leave out the unreleased "Reach" stat.
5. **Equinox:** a bonus section on [[Equinox]] listing every source of Equinox Fill Rate, through the bonus lists.
6. **Tiny Cogs:** redo the chance table on [[Construction#Tiny Cogs]] from 1.24 or later. The Menagerie-unlock bug is fixed from that build. Redo the explanation below the table (the paragraph starting "Start bonus") as the article's text.
7. **Talent Book Library:** move "Minimum level can be boosted by:" and "Maximum level can be boosted by:" on [[Talent Book Library]] into the standard level-bonus tables other pages use.
8. **Item tables' grouping:** item tables put an item in the limited group by its first source only. An item with a normal source and a limited one belongs in the main group. Fix the rule; tidy the grouping as a whole if it needs it.
9. **Fountain:** on [[The Caverns/Sentinel Passages#Fountain]], the Water Upgrades tables show the Cost Scaling value without its "Cost Scaling" label.
10. **Atom Collider:** on [[Atom Collider]], each upgrade shows its level 1 atom cost when nothing is typed in the calculator, not a blank.
11. **Land Rank:** on [[Farming#Land Rank Database]], the fifth column's Legend Talent max is +60, not +30, because a research upgrade raises the talent's own max level. Read both from the game.
12. **Unticked items on #6:** check each, and do or finish it. They are items 13–15 below.

### From #6

13. **Pet Mart free gems:** the daily Pet Mart free blue gems, recorded by the server scrape. This was W122, absorbed into D1, which has merged. Check whether it is done (`.claude/review/pet-mart-gems.md`). Tick it if it is; finish it if not.
14. **Alchemy load time:** [[Alchemy]] loads more slowly than other pages. Measure where the time goes (the parser profile in the page's limit report, and Lua time per invoke), then fix the cause.
15. **Unread bonuses:** continue the bonuses Template:Skillingbonus prints as "Not yet read from the game", giving each its proper category and stacking.

### From #2

16. **Cavern respawn bug:**
    - Find why Cavern 15's (Ancient Golems) respawn-rate upgrade does not apply, and why Cavern 18's applies to Cavern 15 instead.
    - Read the code and write it up on #2 in the format that issue's earlier write-ups use.
    - Separately, tick the TV Outpost mushrooms box. It was investigated and reported on 2 Nov.

## Acceptance

- Each page fix is drawn from the game.
- Each change is sandboxed at 375 px and on desktop, with a red/green change list, and gets the maintainer's go before each write.
- Each box is ticked when live or reported. **CHECK, DON'T RECALL.**
