# Task W21 — #13's newest items and the Caverns hold: Caverns on 1.26, monument calculators, Fountain, Prisma, Exalted, Snail Mail, card chances

**Model:** Opus · **Effort:** `medium` · **Size:** L. Ten items. Three are on Caverns and wait on one data move; the rest are sources tables and formulas read from the game.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean**: fewest calls, batched scripts, short reports. This task may build repositories and code facts.

## Source

GitHub [#13](https://github.com/BigCoight/IdleonWikiBot4.0/issues/13): lines 40–47, added after W18 was filed, and the two Caverns boxes (13, 30) held since W15 and W17. Tick each box when it is live, with a comment on what was done.

## The work

**Caverns first: lift the hold.** The live `Module:Caverns` could not read the newer data, so `Module:Caverns/data.json` was never moved past 1.24.
1. Find why the live module fails on the newest data: a key it reads that moved, or a module edit live has that main lacks. Build on the live module, fix it, and move `Module:Caverns/data.json` to the newest build. Before dropping any key, list every reader of it, live ones included.
2. **Bravery sword damage (box 13):** W15 built the calculator; it waits on `Module:Caverns/sandbox2`. Bring it to live, including the runtime inputs (rethrows remaining, one-hit KOs on the last sword).
3. **Monument chest levels (box 30):** W17 built and sandboxed it (`User:BigCoight/sandbox/Monument Chests`, `Module:Caverns/test`; facts `monument_chest_levels`, `monument_bonus_levels`). Its handoff, in git history as `.claude/handoff/W17.md`, has the steps. Publish it on Bravery, Justice and Wisdom.
4. **Fountain (boxes 42, 43):** on Sentinel Passages' Fountain section:
   - Add two Fountain Fill Rate sources tables, one for the Marble bar and one for the Rubber Ducky bar.
   - Add a Marble cost table: each upgrade's starting cost and cost multiplier. Upgrades that share both go in one row. Give each cost group a calculator.

**The rest:**

5. **Snail Mail (box 40):** add Snail Mail Gain as a stat on Gaming Bonuses, with every source: the daily reset increases, Spelunking and the rest.
6. **Slabby Research under POW Multi (box 41):** on Spelunking's Bonuses, find in the code why Slabby Research is a POW Multi source. If the game applies it there, the row's note says how (Research EXP to POW). If it doesn't, fix the bonus index.
7. **Prisma Bubbles (box 44):** add a section to Alchemy on how a Prisma Bubble works and how the Prisma multiplier applies to bubble effects, with a Prisma Multi sources table. The prose goes on the article; the formula and the table come from the rule.
8. **Exalted Stamps (box 45):** add an Exalted Stamp Multi sources table to Stamps.
9. **Cards with no drop chance (box 46):** on Cards, dungeon and critter cards show no drop chance. Read how each kind of card is gained. Show its real chance, or "100%" where it is certain, or a note naming the condition. None may be blank.
10. **Luminous Shell icon (box 47):** Liquid Shop 2's Luminous Shell row has no icon. Find the cause (a missing link, or a wiki file that isn't there) and fix the cause, not the one row.

Every value, formula and source comes from the game. Nothing is typed.

## Acceptance

- Every value is drawn from the game, with its notes page empty.
- Each page is sandboxed at 375 px and on desktop, with a red/green change list and the readers listed.
- The maintainer's go, typed in this session, before each write.
- Each box on #13 is ticked when it is live. **CHECK, DON'T RECALL.**

## Part 2: corrections to W19's pages (from a wiki editor, 2026-12-14)

11. **Resource Fund's entry point is wrong.** The article says the Resource Fund opens from the Post Office screen. It opens from Mr Pigibank's screen. Find the screen in the code that opens it, so the page states what the game does. Fix the Resource Fund article's text, and move the link section added to Post Office onto Mr Pigibank's page. Check the three new articles' other claims about where things open against the code.
12. **Daily Gifts reward odds once an item is owned.** In Daily Gifts' Rewards section, describe how the odds change once the player owns the hat, the pickaxe, or 5 copies of the nametag. The `RewardOdds` rule moves an owned item's share to another slot (`DG_OddsDL`); read where each share goes. Show the odds table for each case, or a column per case, drawn from the rule run with those items owned. Don't type it.
13. **Where a system lives comes from the player's screen, not the code's container.** W19 named locations after the code's internal arrays: Resource Fund "from the Post Office" and "World 2 (Yum-Yum Desert)", Ore Munch "fed from the Research screen". In the game, the Resource Fund opens from Mr Pigibank's screen. A wiki editor fixed both live articles by hand, so build on the live pages. Correct `overrides/layout/places.toml` for the Resource Fund and Ore Munch from the screen that opens them (the button or NPC in the code that opens the menu), and check Daily Gifts the same way. Add a check that a place is not inferred from a `Research`/`Stuff2`/save-array name.
14. **Rename Ore Munch to Ore Muncher.** Move the article [[Ore Munch]] to [[Ore Muncher]], leaving a redirect, and use "Ore Muncher" in the article, the module's headings and the Bonuses labels. The game's own word is "Ore Muncher". Move `Module:OreMunch` only if the wiki's naming calls for it; otherwise keep the module name. The move needs its own go.
15. **Ore Muncher calculator scope.** The Level input under Ore Muncher 7 changes the values in every other muncher's table and section. Each muncher's calculator must drive only its own table: give each input its own scope in `Module:OreMunch`, the way GameTable scopes calculators per table. Check every muncher at 375 px and on desktop.
