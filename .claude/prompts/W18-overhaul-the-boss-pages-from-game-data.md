# Dispatch prompt — Task W18

| | |
| --- | --- |
| **Task** | W18 — Overhaul the boss pages from game data |
| **Brief** | [`.claude/tasks/W18-overhaul-the-boss-pages-from-game-data.md`](../tasks/W18-overhaul-the-boss-pages-from-game-data.md) |
| **Model** | **Opus** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **M** |
| **Status** | **Ready.** Part 1 (read-only inventory and design) is the first stop, with the brief's five questions. |

**Why this model.** Opus: the boss numbers must be traced through the game's fight code (Amarok's page and `BossDetails` disagree), then carried onto editor-owned articles with every wiki-only fact kept, in W15's shape.

**Why this effort.** `high`: a migration in three parts with code tracing before any design, the kind Anthropic's guidance keeps on Opus.

**Where it runs.** The worker branches from `main` (W15 is merged: `Module:Enemy` and its templates are there), reads the guide, the brief and `context/decisions/enemies.md`, and finds the wiki scripts in `.claude/scratch/`.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0. The main checkout is
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 (branch `main`).

TASK: W18 — Overhaul the boss pages from game data
BRIEF: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\tasks\W18-overhaul-the-boss-pages-from-game-data.md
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
         git switch -c task-W18-bosses main
   If you have no worktree of your own:
         git -C C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 worktree add -b task-W18-bosses ../wt-W18 main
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
   - **Part 1 is read-only and a stop**: every boss article and what it
     carries; each typed number against the game's value at the fight, traced
     to the code that sets it (function, branch, offset); the drops against
     `MonsterDropRepo`; the wiki-only facts; and the design, shown with the
     brief's questions before any code. Start from W15's
     `.claude/context/decisions/enemies.md` and `Module:Enemy`.
   - **Part 2 on the sandbox**: the data and templates beside the live pages,
     row for row.
   - **Part 3 with the maintainer's go**: every note and wiki-only row carried
     word for word, with `.claude/scratch/npc_migrate.py`'s guards. Nothing
     is published from the unreleased bosses' filler rows.
   - **Repositories**: whether this task may extend `BossDetailRepo` and add
     code facts is the brief's question 5; until answered, gaps go to the
     Master Architect.
   - A behaviour the guide does not cover: state it in the report as a rule,
     and the architect adds it to the guide on `main`.

7. VERIFY. All pass and you paste the output:
         python -m pytest -q
         python -m ruff check idleonwikibot tests
         python -m mypy
   - **A test or declaration your change breaks is yours to update.**
   - While iterating: `pytest tests/test_<what you touched>.py -n0`.

8. FINISH. Only if step 7 passed.
   - **`git branch --show-current` must say `task-W18-bosses`.**
   - Write `.claude/changes/W18-bosses.md` in the same commit:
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
