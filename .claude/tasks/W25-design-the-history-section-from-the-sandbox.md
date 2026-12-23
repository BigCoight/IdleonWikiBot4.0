# Task W25: design the History section, from the sandbox as it stands

**Model:** Opus · **Effort:** `high` · **Size:** L. A design with several open forks, on data that is already compared and stored.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean:** fewest calls, batched scripts, short reports.

## The goal

The maintainer wants History on the wiki's pages running again. This task first **designs** how History is handled, taking the current sandbox as the baseline and improving on it. No code is built wide and nothing is published before the maintainer signs the design off.

## The baseline

- **Sandbox pages:** `User:BigCoight/sandbox/Changelog History/<name>` (items, enemies, NPCs, systems; the `(table)` form is the look the maintainer chose), drawn by `Module:History/sandbox` and `Module:Changelog/sandbox`. Last sent 2026-11-14, on 1.25.
- **The spec:** `.claude/context/decisions/history-design.md` and `history_section.md`; the later rulings are in `changelog_history_fixes.md` on branch `task-W121`.
- **The code:** branch `task-W121`, worktree `../wt-W121`, and its handoff `.claude/handoff/W121.md` (read from "Next, in order" on). **Read it, never write to it.** Measured 2026-12-22: 221 commits not on main, and main 671 ahead of it; it clashes with main's rule and curve reading.
- **On main:** the changelog as published for 1.27a, and the stored comparisons `generated/history/changes/<old>__<new>.json`.
- **Requests:** issues #10 and #12 (`gh issue view`), comments included.

## What the design must answer

1. **What a reader wants** from History on an item, an enemy, an NPC and a system page, and what the sandbox shows them today. Judge the rendered pages, not the code.
2. **Size.** Long histories: the maintainer chose subpages per year for those too big for one page; Anvil's rows go on its tab articles. Check that against today's numbers, and settle items with very many sources (Trusty Nails: 116 rows, over the Lua time limit).
3. **What is left out.** Asked and never answered: the Gem Shop's rotating Limited Specials (658 of 1,002 rows); a class's talents on its class page.
4. **Upkeep.** What an update must do: a new build should add its own changes in minutes, without comparing every build again (the last full comparison took about 3 to 4 hours), and survive a model or a repository being renamed.
5. **The data's shape on the wiki:** which pages, how large, what each article loads, how many pages one update rewrites.
6. **How it lands.** What to keep from `task-W121`, what to redo on main's present machinery, in which order, and what can go live first.

## How

- Look first, then bring the maintainer **one question round**: each fork on real rows from a rendered page, with the option you would choose and why.
- Then two or three sample pages showing the proposal beside the present sandbox. Render locally or with `action=parse`. A sandbox save needs the maintainer's go in the session; read a sandbox page's last revision before saving over it.
- Known limits: the include cap (2,097,152 bytes), Lua's time and memory, and gadget folds, which do not run in a hidden browser pane.

## Acceptance

- `.claude/context/decisions/history-design.md` rewritten as the one current design, superseded rules removed, signed off by the maintainer.
- The build split into tasks in that file, each with its files, order and size. The master files them.
- Every size and time in it measured.
