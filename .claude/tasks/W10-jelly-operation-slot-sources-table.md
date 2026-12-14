# Task W10 — Jelly Operation slot sources table, and the Jelly page's duplicate tables

**Model:** Sonnet 5.5 · **Effort:** `medium` · **Size:** S — one table, drawn from rules L1 names. **Parked until L1's Part 4 merges.**

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean**: fewest calls, batched scripts, short reports.

## Source

GitHub [#13 Claude To-Do List (Part 8)](https://github.com/BigCoight/IdleonWikiBot4.0/issues/13), box 5. Tick it when the table is live, with a comment on what was done.

## The work

On [[Jelly Operator]] (`Jelly#Jelly Operator`; `Jelly Operator` redirects there), add a table of the sources of every Jelly Operation unlock slot, read from the code.

- Use L1's names for Jelly's save slots: `save.Research[16..18]` and `[7][9..14]`.
- Draw it through GameTable from a repository the subject reads, never typed.

## Acceptance

- The table is drawn from the game, with its notes page empty.
- It is sandboxed at 375 px and on desktop, with a red/green change list.
- It gets the maintainer's go before each write.
- Box 5 on #13 is ticked when it is live. **CHECK, DON'T RECALL.**

## Part 2: the Jelly page's duplicate tables (the maintainer, 2026-12-14, from a wiki reader)

On [[Jelly]], the per-upgrade "Upgrade Tiers" tables (Another Unlock, Daily Transfusion, Cell Dialysis, Cell Mutilation, Viral Injection, Cell Metabolism and the rest) repeat what the chart of all upgrades above them already shows.

1. Remove every per-upgrade tier table that only repeats the chart.
2. **Feverizer:** its tier table goes too. In its place, the Feverizer row of the upgrades chart gets a collapsible table inside its description with two columns: LV and Fever Unlocked (each fever's name and effect, e.g. COLD, 1.01x DMG every second). It has no Effect, Cost of LV or Total Cost columns: the chart's calculator already gives those.
3. Before dropping a key from `Module:Jelly/data.json`, list every reader of the keys the tables used, live ones included.

The data comes from the game, through GameTable. The page is sandboxed at 375 px and on desktop, and each write gets its own go.
