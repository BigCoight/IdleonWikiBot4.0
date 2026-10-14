# Task W55 — Skilling Bonus hand rows read from the game

**Model:** Opus · **Size:** L · **Touches:** `StatBonusRepo`, `stat_formulas`/`screen_formulas` and new code facts or term sources where a row has none, `Module:Bonuses/data.json`, the bonus lists' notes pages (Skilling Bonus, 3D Printer, Coins, Crystal Monster)

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its notes rules ("notes are not a data source"). **This task builds its own repositories and code facts** (the maintainer, 2026-10-14). **Lean**: fewest calls, batched scripts, short reports. A new fact is a shape first (`/capture`).

## Source

W54 (notes sweep, merged 2026-10-14) left one set it could not draw: `Data:Skilling Bonus Notes` holds **151 hand-written bonus rows** (name, system, text) for bonus sources no bonus list reads from the code. W54's survey (`.claude/scratch/W54/survey.md`, "Skilling Bonus") counted 164 before its own work.

Everything a bonus list shows as not read from the game, live on 2026-10-14:

- **Hand rows**, drawn under "Not yet read from the game": `Data:Skilling Bonus Notes` 163 `system=` calls (151 rows by W54's count), `Data:3D Printer Notes` 2, `Data:Coins Notes` 1, `Data:Crystal Monster Notes` 1.
- **Stacking not read**: 584 bonus–stat pairs in `Module:Bonuses/data.json` with `stacks` `?`, the "Not read from the formula yet" chip and a list head's "not read yet" count.

## What it builds

1. **Each hand row traced**: the stat it adds to, the code line that adds it, the source's save read; grouped by system.
2. **Each traceable row drawn**: a term source or formula in `StatBonusRepo` (W52 added merit shop, Richelin Kitchen, Clamworks, Fractal Island sources the same way), published in `Module:Bonuses/data.json`, the hand row deleted. A row renaming a bonus waits for the articles naming it (the guide).
3. **Rows that stay**: only where the code holds no such bonus (then the row is wrong and goes) or the source is unreadable; each with its reason.
4. **Every `?` stack read**: each pair's place in its stat's formula (added, own factor, multiplier, cap, floor, power, switch), as W40 tagged the rest; a `?` stays only where the stat has no formula in the code, with its reason.
5. **The check**: `notes_audit.py` fails on a bonus list hand row whose bonus the repository now reads.

## How it runs

1. **Read-only, a stop**: the hand rows grouped by system, and the `?` pairs grouped by stat, each with its code line or "not found", counts, and the plan.
2. **Repository and facts**, system by system, with tests.
3. **Publish** with the maintainer's go: `Module:Bonuses/data.json`, then the notes page; every Skillingbonus list showing the same or more rows.

## Acceptance

- No bonus list hand row stands for a bonus the code holds; wrong rows removed.
- No `?` stack where the stat's formula is in the code.
- Before and after counts; each kept row's reason.
- **CHECK, DON'T RECALL**: every count re-read from its source.
