# Task W15 — Formulas, calculators and new tables from #13

**Model:** Opus · **Effort:** `medium` · **Size:** L — six pieces, each a rule read from the code and drawn through GameTable or the at-level box.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean**: fewest calls, batched scripts, short reports.

## Source

GitHub [#13 Claude To-Do List (Part 8)](https://github.com/BigCoight/IdleonWikiBot4.0/issues/13). Tick each box when it is live, with a comment on what was done.

## The work

1. **Monument of Bravery sword damage** ([[The Caverns/Shallow Caverns#Monument Of Bravery]]):
   - the formula for the sword's minimum and maximum damage;
   - a calculator that takes the stats it reads;
   - inputs for the runtime minimum and maximum, which depend on the rethrows left and on the one-hit KOs counted in the last sword's bonus.
2. **Coral Kid upgrade 4** ("Divinity Skill Lv boosts Minor Link Bonuses a bit more!"): its formula and a calculator with two inputs, the Divinity level and the upgrade's level.
3. **Polytheism** (Elemental Sorcerer talents): the formula for the Divinity points it gives, and a calculator.
4. **Tempest weapons and rings** ([[Wind Walker#Tempest Enemy Drops]]): a table of every Tempest weapon and ring with:
   - the range of its Misc bonus and its weapon power, minimum to maximum, as it drops;
   - the same range with the most upgrade stones applied.
5. **Menagerie missions** ([[Luminous Menagerie#Missions]]): beside the Gaming bits amount, show the same amount in parentheses in the game's bits display.
6. **Observation colours** ([[Research#List of Observations]]): a new subsection with the colour of each observation level, as a card layout. Each card shows its colour as a square and a background fill. Go up to the level where the colour stops changing.

And one question to answer, with no page change unless the code shows the page is wrong:

7. **Maroon Four** ([[Gaming#Imports]]): its text says more damage, but it is listed under King Tokens bonuses.
   - Does its text match what the code does?
   - Does it raise the King Token rate?
   - What does Magenta do in the code, since its text is about Rat Tokens per hour?

   Report the answer. If the text and the effect differ, fix it as the game-text-vs-effect rule says, and report it to issue #2.

Every formula is the bot's, published in the data and drawn with `T.formulaField` or the at-level box. Every colour and range is read from the code. Nothing is typed.

## Acceptance

- Every value is drawn from the game, with its notes page empty.
- It is sandboxed at 375 px and on desktop, with a red/green change list and the readers listed.
- It gets the maintainer's go before each write.
- Each box on #13 is ticked when it is live. **CHECK, DON'T RECALL.**
