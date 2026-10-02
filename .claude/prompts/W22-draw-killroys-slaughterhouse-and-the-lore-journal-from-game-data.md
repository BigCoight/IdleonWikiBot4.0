# Dispatch prompt — Task W22

| | |
| --- | --- |
| **Task** | W22 — Draw Killroy's Slaughterhouse and Spelunking's Lore Journal from game data |
| **Brief** | [`.claude/tasks/W22-draw-killroys-slaughterhouse-and-the-lore-journal-from-game-data.md`](../tasks/W22-draw-killroys-slaughterhouse-and-the-lore-journal-from-game-data.md) |
| **Model** | **Opus** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **L** |
| **Status** | **Ready.** Builds its own repositories (Task 14 merged in, 2026-10-02). Part 1, read-only, is the first stop. |

**Why this model.** Opus: the Skull Shop's readers traced through the game's code (two rows a game bug), a room-upgrades repository from code, then three tables onto an editor-owned page.

**Why this effort.** `high`: repositories and a page in one task, every value proved from the code before it is published.

**Where it runs.** The worker branches from `main`, reads the guide, the brief, Task 14's brief in `tasks/done/` and the bug write-up.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0. The main checkout is
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 (branch `main`).

TASK: W22 — Draw Killroy's Slaughterhouse and Spelunking's Lore Journal from game data
BRIEF: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\tasks\W22-draw-killroys-slaughterhouse-and-the-lore-journal-from-game-data.md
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
         git switch -c task-W22-killroy main
   If you have no worktree of your own:
         git -C C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 worktree add -b task-W22-killroy ../wt-W22 main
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
   - **Part 1 is read-only and a stop**: the unlock tiers, each bonus's
     readers, the six room upgrades and every page claim the code
     contradicts, written into `.claude/context/state/killroy.md` and shown
     with the brief's questions, before any code.
   - **This task builds the repositories it needs** (the maintainer merged
     Task 14 into it, 2026-10-02): the Skull Shop extended, a room upgrades
     repository, named by Task 8's rule, with docstrings on what each value
     means and how the game reads it.
   - **Rows 16 and 17 are a game bug**: the shop shows a multiplier and the
     game applies `1 + v/100`; the repository records both and the page
     states both.
   - **Pages with the maintainer's go**, sandbox first; every wiki-only fact
     carried word for word.
   - **Part 4, the Lore Journal (was W21)**: per chapter 1 to 6, each bonus,
     its unlock chance and the minimum pages per stack, traced to the code
     (function, branch, offset) and shown as a stop before the Spelunking
     table is written.
   - A behaviour the guide does not cover: state it in the report as a rule,
     and the architect adds it to the guide on `main`.

7. VERIFY. All pass and you paste the output:
         python -m pytest -q
         python -m ruff check idleonwikibot tests
         python -m mypy
   - **A test or declaration your change breaks is yours to update.**
   - While iterating: `pytest tests/test_<what you touched>.py -n0`.

8. FINISH. Only if step 7 passed.
   - **`git branch --show-current` must say `task-W22-killroy`.**
   - Write `.claude/changes/W22-killroy.md` in the same commit:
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
