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
