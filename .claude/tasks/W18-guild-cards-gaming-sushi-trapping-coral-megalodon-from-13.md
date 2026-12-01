# Task W18 — #13's latest items: Guild Bonuses text, card drop formula, Gaming wording, chips labels, Tuttle on Trapping, Coral Kid transmute, Megalodon trophy

**Model:** Opus · **Effort:** `medium` · **Size:** L — seven items on seven pages; two are formulas read from the game, one is a bug hunt in a calculator.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean**: fewest calls, batched scripts, short reports.

## Source

GitHub [#13 Claude To-Do List (Part 8)](https://github.com/BigCoight/IdleonWikiBot4.0/issues/13), the boxes added after the Minehead first-cost item. Tick each box when it is live, with a comment on what was done.

## The work

1. **Guild Bonuses text:** on [[Guild Bonuses]], some descriptions are cut off at `...`. Find where the cut happens (the game's own text or the bot's reading) and show the whole description.
2. **Card drop formula:** on [[Cards]], add a section with the formula for card drop chance and for the number of cards gained from enemies and resources, active and AFK, and where the Card Stamp's bonus enters. Read every term from the game's rules; give it a calculator.
3. **Gaming Bonuses wording:** on [[Gaming#Gaming Bonuses]], every row labelled "Wiki's words, not the game's" gets its text from the game's own data and formulas where the game has any. Fill the `?` in Log Book Species Discovered's Stacks column from its rule. A row the game truly gives no text keeps the label, with the reason in the log.
4. **Chips labels on card layouts:** Sushi Station is fixed. Its upgrades columns now go into card slots, as `Module:RoyalArmory`'s do, because a cell holding the cost calculator counts as text and the card look hides text labels. Find every other GameTable card layout with an unlabelled value and fix it the same way. Then make it a check that a cost column in a card layout carries its label.
5. **Tuttle on Trapping:** on [[Trapping#Critters]], the Tuttle row has no card in Card Info. The critter-to-card join was just fixed so that Tuttle Card lists Tuttles. Check whether that fix reaches this table, and fix the table's own join if it doesn't.
6. **Coral Kid transmute calculator:** on [[Coral Kid]], the Transmute calculator broke after the log base change in `Module:CoralReef/data.json`. Find the cause (the formula as published, or what the calculator gadget can evaluate). Fix the formula's form or the gadget, whichever is wrong.
7. **Megalodon trophy:** on [[Fishing Minigame]], The Megalodon section must say exactly how the trophy is earned, read from the game's code: what happens when the third whale is missed, and whether another fish must be caught. The sentence goes on the article.

Every value, formula and rule comes from the game. Nothing is typed.

## Acceptance

- Every value is drawn from the game, with its notes page empty.
- Each item is sandboxed at 375 px and on desktop, with a red/green change list and the readers listed.
- The maintainer gives a go before each write.
- Each box on #13 is ticked when it is live. **CHECK, DON'T RECALL.**
