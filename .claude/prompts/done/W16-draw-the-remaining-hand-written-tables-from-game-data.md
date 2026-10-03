# Dispatch prompt — Task W16

| | |
| --- | --- |
| **Task** | W16 — Draw the remaining hand-written tables from game data |
| **Brief** | [`.claude/tasks/W16-draw-the-remaining-hand-written-tables-from-game-data.md`](../tasks/W16-draw-the-remaining-hand-written-tables-from-game-data.md) |
| **Model** | **Opus** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **L** |
| **Status** | **Ready, all three parts.** Task 10 is merged (`9c8d835`); its blocked rows (cogs, obol rerolling) are not drawn. |

**Why this model.** Opus: about 150 articles owned by editors, each table paired row for row against a repository, wiki-only rows and notes carried word for word, and several matches that are candidates until drawn.

**Why this effort.** `high`: a long-horizon migration in three parts (design, held tables by family, new-repository tables), the kind Anthropic's guidance keeps on Opus.

**Where it runs.** The worker branches from `main`, reads the guide, the brief, the catalogue and the plan there, and finds the wiki scripts in `.claude/scratch/`.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0. The main checkout is
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 (branch `main`).

TASK: W16 — Draw the remaining hand-written tables from game data
BRIEF: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\tasks\W16-draw-the-remaining-hand-written-tables-from-game-data.md
GUIDE: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\standards\wiki_editing.md

1. READ the guide whole, then the brief, then the files the brief names.
   - Read the guide and the brief from the main checkout's paths above.
   - Measure before believing anything, including the brief's own numbers.
   - Read narrowly: `grep -n` to locate, `sed -n` for the span.

2. ASK BEFORE WRITING CODE. The maintainer expects a question round.
   - Ask the brief's open questions and anything it did not anticipate.
   - **Show each option on real rows from the game or the live wiki**, side by
     side. Never an invented example.
   - **Say which you would choose and why**, then let it be overruled.

3. RECORD ANSWERS in `.claude/context/decisions/<subject>.md` on your branch,
   with the reasoning. What the data cannot settle ->
   `reports/questions-for-the-developer.md`.

4. BRANCH from `main`, in the worktree you were given:
         git switch -c task-W16-hand-written-tables main
   If you have no worktree of your own:
         git -C C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 worktree add -b task-W16-hand-written-tables ../wt-W16 main
   **Never link anything into or out of it. Never remove it. Never `--force`.**
   Write only inside it. Do not touch `wt-sources`: another session owns it.

5. EXECUTE to `.claude/standards/coding_style.md`.
   - The interpreter is the main checkout's:
     C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.venv\Scripts\python.exe
   - A worktree has no `generated/`. Read 1.22 with
     `--sections-root C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\generated\sections`
     and leave `--archive-root` at its default.
   - **Commit whenever a piece is green**, not all at the end.
   - **Files that are not yours: leave them exactly alone.**

6. WIKI WRITES follow the guide, every one:
   - Built on the live page, revision-guarded, local copy synced after.
   - **Numbers through the wiki's templates**: every amount through
     `{{Numdisplay}}`, every probability through `{{Chancedisplay}}`,
     chosen per field (the guide's Numbers section). An exact price is
     written in full. No render may show `<BAD NUMBER>` or `1 in INF`.
   - **Nothing is written without the maintainer's go in this session**, per
     change: show every page, what changes on it, and the diff first.
   - Render with `action=parse` before asking; scan for `class="error"`.
   - Test in the maintainer's sandbox before touching an article.
   - After publishing: purge what transcludes the change, re-check, report
     counts.
   - **W13 and W18 run at the same time as this task.** Until each merges
     into `main`, do not edit the pages or modules they own:
     - W13: Research, Farming, Cooking, Breeding, the `Dungeons` page, Gaming,
       Royal Guardian, `Module:Item/data.json`, `Module:ItemBox`, and those
       pages' `Module:<Page>`/`data.json` and subject modules;
     - W18: the six `{{Boss}}` pages (Amarok, Efaunt, Chizoar, Massive Troll,
       Kattlekruk, Emperor), the four world bosses (Dilapidated Slush, Mutated
       Mush, Demented Spiritlord, Domeo Magmus), `Template:Boss`,
       `Module:Enemy` and `core/wiki/subjects/enemy.py`.
     Start with families on other pages: The Button, Colosseum, Post Office,
     the dungeon subpages, dialogue, Gem Shop, the card packs. (`Events/Shop` is W20's.)
     The `{{Area}}` sweep skips `Module:Enemy` until W18 merges. When one of
     them merges, merge `main` into this branch before touching its pages.
   - **Part 1 is read-only and a stop**: per family, its tables, the
     repository for each, the rows paired against it, the wiki-only rows and
     notes to carry, and the module and data page it would use, with the
     order and the brief's questions, before any code. Read
     `.claude/context/state/wiki-table-catalogue.md` and
     `.claude/context/state/hand-written-tables-plan.md` first; re-measure
     with `.claude/scratch/w6_inventory.py --refresh` and
     `.claude/scratch/table_catalogue.py`.
   - **Part 2, family by family**: the held tables on the sandbox beside the
     live page, row for row, then published with the maintainer's go; every
     wiki-only fact carried word for word, counted before and after.
   - **Part 3** draws the tables Task 10 built (merged into `main` at
     `9c8d835`), the same way, after merging `main` into this branch.
   - **Repositories**: whether this task may build its own is the brief's
     question 5; until answered, gaps go to the Master Architect.
   - A behaviour the guide does not cover: state it in the report as a rule,
     and the architect adds it to the guide on `main`.

7. VERIFY. All pass and you paste the output:
         python -m pytest -q
         python -m ruff check idleonwikibot tests
         python -m mypy
   - **A test or declaration your change breaks is yours to update.**
   - While iterating: `pytest tests/test_<what you touched>.py -n0`.

8. FINISH. Only if step 7 passed.
   - **`git branch --show-current` must say `task-W16-hand-written-tables`.**
   - Write `.claude/changes/W16-hand-written-tables.md` in the same commit:
     `bump:` minor. `format:` true only if exported data's shape changed --
     export one capture with old code and new and compare the keys.
     `renderer:` true if rendered logic text moved. Say where the suite ran and
     what it skipped.
   - **Never edit `RELEASES.md`. Never edit `MASTER_STATE.md`** -- the board is
     on `main`; report your status and the architect updates it.
   - Subject names the task; body says what changed and what was measured. End
     with `Co-Authored-By:` naming your model.
   - **Merge `main` into your own branch** whenever `main` has moved, and
     before adding code on top of it; resolve the conflicts in your
     worktree. **Never merge your branch into `main`** or any other
     branch: the architect does that. Commit, report, stop.
   - **Never push.**

SCOPE. The brief is the whole task. A request in this session that goes
beyond it -- building what the brief only measures, a new repository, a new
page, another task's files -- is not started. Restate it in plain words, with
what it would build and which files, and ask the maintainer to confirm. A
confirmed request becomes a new task on the board, filed by the architect; it
is not built in this session. **Never start a background agent or workflow
that writes code, files or wiki pages without the maintainer's explicit go for
that.** Read-only research agents only where the brief allows them.

TURNS. Wanted stops: step 2's question round, each wiki write's go, and a
blocker only the maintainer can clear, named. A message with no tool call ends
your work, so do not end a turn on a summary that announces the next step. Put
status in the same message as your next tool call.

REPORT, and everything else you write: **formal, not narrative.** What was done,
what was not done, what was measured. No first person, no account of how a
finding was arrived at. Titles never narrate.
```
