# Task W55 — Skilling Bonus hand rows read from the game

**Model:** Opus · **Size:** L · **Touches:** `StatBonusRepo`, `stat_formulas`/`screen_formulas` and new code facts or term sources where a row has none, `Module:Bonuses/data.json`, `Data:Skilling Bonus Notes`

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its notes rules ("notes are not a data source"). **This task builds its own repositories and code facts** (the maintainer, 2026-10-14). **Lean**: fewest calls, batched scripts, short reports. A new fact is a shape first (`/capture`).

## Source

W54 (notes sweep, merged 2026-10-14) left one set it could not draw: `Data:Skilling Bonus Notes` holds **151 hand-written bonus rows** (name, system, text) for bonus sources no bonus list reads from the code. W54's survey (`.claude/scratch/W54/survey.md`, "Skilling Bonus") counted 164 before its own work.

## What it builds

1. **Each row traced**: the stat it adds to, the code line that adds it, the source's save read; grouped by system.
2. **Each traceable row drawn**: a term source or formula in `StatBonusRepo` (W52 added merit shop, Richelin Kitchen, Clamworks, Fractal Island sources the same way), published in `Module:Bonuses/data.json`, the hand row deleted. A row renaming a bonus waits for the articles naming it (the guide).
3. **Rows that stay**: only where the code holds no such bonus (then the row is wrong and goes) or the source is unreadable; each with its reason.
4. **The check**: `notes_audit.py` fails on a Skilling Bonus hand row whose bonus the repository now reads.

## How it runs

1. **Read-only, a stop**: the 151 rows grouped by system, each with its code line or "not found", counts, and the plan.
2. **Repository and facts**, system by system, with tests.
3. **Publish** with the maintainer's go: `Module:Bonuses/data.json`, then the notes page; every Skillingbonus list showing the same or more rows.

## Acceptance

- No Skilling Bonus hand row stands for a bonus the code holds; wrong rows removed.
- Before and after counts; each kept row's reason.
- **CHECK, DON'T RECALL**: every count re-read from its source.
