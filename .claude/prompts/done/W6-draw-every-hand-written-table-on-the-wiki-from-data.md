# Dispatch prompt — Task W6, part 2: the conversion

| | |
| --- | --- |
| **Task** | W6 — Draw every hand-written table on the wiki from data. **Part 2: the data layer and the article swaps.** |
| **Brief** | [`.claude/tasks/W6-draw-every-hand-written-table-on-the-wiki-from-data.md`](../tasks/W6-draw-every-hand-written-table-on-the-wiki-from-data.md) |
| **Model** | **Opus** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **L** |
| **Status** | **Waits for W7** (the Sailing map), by the maintainer's order. Then ready: part 1's inventory is on `main`. The worker's first stop is the question round: a proposed order in subject families, and the brief's questions, before anything is built. |

**Why this model.** Opus: the task touches more articles than any other, each owned by editors, and every batch pairs a data finding with a migration that must carry editor-written facts word for word.

**Why this effort.** `high`: a data layer for 45 new repositories plus Sailing's and The Caverns' remaining tables, each matched column for column to the article table it replaces, and a migration per batch with the checks of `.claude/scratch/npc_migrate.py`.

**Where it runs.** `main` holds the wiki work (the branch `item-templates-of-our-own` was merged into it at `32063b3`, with Tasks 5 and 6), so the worker branches from `main`, reads the guide and the brief there, and finds the wiki scripts in `.claude/scratch/`.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0. The main checkout is
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 (branch `main`).

TASK: W6 — Draw every hand-written table on the wiki from data
BRIEF: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\tasks\W6-draw-every-hand-written-table-on-the-wiki-from-data.md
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
         git switch -c task-W6-tables-from-data main
   If you have no worktree of your own:
         git -C C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 worktree add -b task-W6-tables-from-data ../wt-W6 main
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
   - **A module reading `data.json` is the default.** `Module:X` reads
     `Module:X/data.json` with `mw.loadJsonData` and draws the table from
     one `#invoke`. **Cargo only where another page queries the rows**;
     name that reader in the batch's report. A JSON page is capped at
     2,097,152 bytes, and `#` on `mw.loadJsonData`'s proxy is 0.
   - **The 45 new repositories from Tasks 5 and 6 are part 2's** (the brief's
     section on them): the data layer for each (its data page, module and
     table template, shown on the sandbox row for row against the live
     table) before its article is swapped. The 8 event repositories are
     W3 part 2's.
   - **Start from part 1's inventory**, on `main`:
     `.claude/context/state/wiki-tables.md` and `wiki-tables.json`. Rerun
     `.claude/scratch/w6_inventory.py` for a fresh count before the first
     batch, and before each later one.
   - **The question round is the first stop**: a proposed order in subject
     families with the reason for each in numbers, and the brief's questions
     (grouping, order, where editor-kept data lives, the row templates),
     each shown on real tables. Nothing is built before the answers.
   - **Each batch is its own go**, and its own commit. A batch converts one
     subject family; it never touches the event pages (W3). Sailing's 9
     typed tables and The Caverns' 5 are in scope (the brief's section on
     them), although part 1's inventory marks them done in W2.
   - **An article edit is a migration**: every editor-written fact carried
     word for word, store calls counted before and after, the page re-read
     at write time, as `.claude/scratch/npc_migrate.py` does.
   - **A row template that stores a Cargo row is already data.** Find its
     readers before retiring or changing it.
   - A behaviour the guide does not cover: state it in the report as a rule,
     and the architect adds it to the guide on `main`.

7. VERIFY. All pass and you paste the output:
         python -m pytest -q
         python -m ruff check idleonwikibot tests
         python -m mypy
   - **A test or declaration your change breaks is yours to update.**
   - While iterating: `pytest tests/test_<what you touched>.py -n0`.

8. FINISH. Only if step 7 passed.
   - **`git branch --show-current` must say `task-W6-tables-from-data`.**
   - Write `.claude/changes/W6-tables-from-data.md` in the same commit:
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
