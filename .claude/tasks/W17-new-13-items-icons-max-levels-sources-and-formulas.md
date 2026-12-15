# Task W17 — #13's new items: icons, max levels, source tables, formulas and defaults

**Model:** Opus · **Effort:** `medium` · **Size:** L — eight items on seven pages, each read from the game and drawn through GameTable, the at-level box or the bonus tables.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean**: fewest calls, batched scripts, short reports.

## Source

GitHub [#13 Claude To-Do List (Part 8)](https://github.com/BigCoight/IdleonWikiBot4.0/issues/13), the boxes added after 2026-11-13. Tick each box when it is live, with a comment on what was done.

## The work

1. **Wind Walker icons:** on [[Wind Walker]], the Compass Upgrades Misc table is missing the icons of Stop Drop and Roll and Grumblo's Guarantee. Find each one's sprite in the game, link the wiki file if it exists (by SHA-1), or upload it in wiki naming with `wiki-files` and a go.
2. **Silver Jellyfish max levels:** on [[Luminous Menagerie#Silver Jellyfish]], list each upgrade's max level, if the code caps it. An upgrade with no cap gets none.
3. **Kitchen cost reduction:** on [[Cooking]], add the Kitchen cost reduction sources to the bonuses section, as a bonus stat with its rows from the game's cost rule.
4. **Gold Ball gain:** on [[Arcade#Gold Ball Shop]], add a table of the sources of Gold Ball gain, including the Slime and Hedgehog pets' effects. Read every term from the rule that grants Gold Balls.
5. **Bits per Achievement:** on Gaming Bonuses, make clear that Total Bits per Achievement is not part of the visible bit multiplier: it is a separate factor applied to the whole sprout value. Draw this from where the rule applies it (W13's `SproutValueTOTAL` against `SproutValueNonPlantMulti`). The sentence goes on the article, not in a module.
6. **Monument chest levels:** on each monument page (Bravery, Justice, Wisdom), add a section with the formula for the minimum and maximum level ranges of the reward chests: which factors move them, and a calculator over those factors. Watch the Caverns hold on the board: the live `Module:Caverns` cannot read the 1.25 data yet. If that still holds, build and sandbox the section and report the hold rather than sending.
7. **Tuttle Card:** its card is missing its source, Tuttles, as every other Critter card has. Find why the critter-to-card join misses it and fix the join, not the one row.
8. **Minehead first-level cost:** in the Upgrades table on [[Mr Minehead's Depth Charge]], show each upgrade's level 1 cost by default, without entering a level in the calculator.

Every value, formula and source comes from the game. Nothing is typed.

## Acceptance

- Every value is drawn from the game, with its notes page empty.
- It is sandboxed at 375 px and on desktop, with a red/green change list and the readers listed.
- It gets the maintainer's go before each write.
- Each box on #13 is ticked when it is live. **CHECK, DON'T RECALL.**
