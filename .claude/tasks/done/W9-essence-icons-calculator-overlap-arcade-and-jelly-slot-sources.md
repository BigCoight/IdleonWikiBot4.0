# Task W9 — Essence icons, calculators clear of card chips, Arcade max columns and homepage icon, Jelly Operation slot sources

**Model:** Opus · **Effort:** `medium` · **Size:** M — five items: one GameTable layout fix that reaches every card view, two tables, a homepage picture made from game assets, and an icon rule.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean**: fewest calls, batched scripts, short reports. This task may build repositories and code facts.

## Source

GitHub [#13 Claude To-Do List (Part 8)](https://github.com/BigCoight/IdleonWikiBot4.0/issues/13) (the maintainer, 2026-11-07). Each item below is one box there. Tick it when its change is live, and comment on what was done.

## The work

1. **Essence icons:** an essence shows its essence icon, not the stone icon. The stone icon stays only on the upgrade table headings of [[Summoning]]. Fix it in the rule that picks the picture, so it holds on every page that shows an essence.
2. **Calculators clear of card chips:**
   - In the card view of the Singularity table on [[Coral Kid]], the calculator's input box covers the level chip.
   - Fix it in `Module:GameTable` and its stylesheet, so that no calculator overlaps any other card element on any page.
   - Check it with the card view on and off, at 375 px and on desktop, in light and dark mode.
3. **Arcade max columns:** the Bonus Rotation table on [[Arcade]] gains these columns:
   - base max, without and with the Spirit Reindeer;
   - max with Cosmic, without and with the Spirit Reindeer;
   - Omega without the Spirit Reindeer.

   They sit beside today's max column, which is Omega with the Spirit Reindeer. Each figure comes from the game's rule, not typed.
4. **Homepage Arcade:** on the Main Page's World 2 tab, add the Arcade as a feature. Make its icon from the game's own assets, in the style of the World 7 tab's feature icons. Upload it under the wiki's naming with `wiki-files`, with a go.
5. **Jelly Operation slot sources:** on the [[Jelly Operator]] page, a table of the sources for every Jelly Operation unlock slot, read from the code. L1 proposes names for Jelly's save slots; use those if L1 has merged, and ask the maintainer if not.

## Acceptance

- Each change is drawn from the game, through GameTable.
- Each is sandboxed with a red/green change list and gets the maintainer's go before each write.
- Each box on #13 is ticked when live. **CHECK, DON'T RECALL.**
