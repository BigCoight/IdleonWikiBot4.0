# Dispatch prompt — Task W35

| | |
| --- | --- |
| **Task** | W35 — Item sources read from the game, and removable by editors |
| **Brief** | [`.claude/tasks/W35-item-sources-read-from-the-game-and-removable-by-editors.md`](../tasks/W35-item-sources-read-from-the-game-and-removable-by-editors.md) |
| **Model** | **Opus** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **L** |
| **Status** | **Ready.** The routes survey and the audit's three groups are the first stop. |

**Why this model.** Opus: a dozen new source routes traced through the game's code, and 1,473 hand-written rows matched against them.

**Why this effort.** `high`: the item pages' sources change across 809 pages, and a Cargo table is recreated and refilled.

**Where it runs.** The worker branches from `main` and reads the guide, the brief, `repos/item/Sources/`, `wiki/Module_ItemSources.lua` and `wiki/Template_ItemWrittenSourceStore.wiki`.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0. The main checkout is
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 (branch `main`).

TASK: W35 — Item sources read from the game, and removable by editors
BRIEF: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\tasks\W35-item-sources-read-from-the-game-and-removable-by-editors.md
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
         git switch -c task-W35-item-sources main
   If you have no worktree of your own:
         git -C C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 worktree add -b task-W35-item-sources ../wt-W35 main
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
   - **Nothing on the wiki names Claude, a task or a decision**: no
     "Claude", no `.claude/` path, no task or decision number, in page
     text, notes, module comments or edit summaries. A summary says what
     changed in the wiki's terms.
   - Render with `action=parse` before asking; scan for `class="error"`.
   - Test in the maintainer's sandbox before touching an article.
   - After publishing: purge what transcludes the change, re-check, report
     counts.
   - **CHECK, DON'T RECALL.** Read every specific from its source: the code,
     the live page, the data page. Run a real check before reporting anything
     done; a step without its check's output is not done.
   - **The survey is read-only and a stop**: each new route's source in the
     game and the written rows it covers, the 1,473 written rows in their
     three groups, and the `Remove` design on the sandbox, before any code.
   - **Repositories**: this task builds its own (the maintainer,
     2026-10-04), named by Task 8's rule, with docstrings. Read the
     repositories the brief names before adding one.
   - **Tables through `Module:GameTable`** (`T.draw`).
   - A behaviour the guide does not cover: state it in the report as a rule,
     and the architect adds it to the guide on `main`.

7. VERIFY. All pass and you paste the output:
         python -m pytest -q <the test files your change touches>
         python -m ruff check <the files you changed>
         python -m mypy <the files you changed>
   - **Never run the whole suite** (`pytest -q` with no files): the
     maintainer's rule. Run the test files for the modules and subjects you
     changed, and any test that imports them (`grep -rl <module> tests`).
   - **A test or declaration your change breaks is yours to update.**
   - While iterating: `pytest tests/test_<what you touched>.py -n0`.

8. FINISH. Only if step 7 passed.
   - **`git branch --show-current` must say `task-W35-item-sources`.**
   - Write `.claude/changes/W35-item-sources.md` in the same commit:
     `bump:` minor. `format:` true only if exported data's shape changed --
     export one capture with old code and new and compare the keys.
     `renderer:` true if rendered logic text moved. Say where the suite ran and
     what it skipped.
   - **Never edit `RELEASES.md`. Never edit `MASTER_STATE.md`** -- the board is
     on `main`; report your status and the architect updates it.
   - **The change fragment names no task, decision or Claude** in its
     text: it is read as release notes. It says what changed for a reader.
   - Subject names the task; body says what changed and what was measured. End
     with `Co-Authored-By:` naming your model.
   - **Merge `main` into your own branch** whenever `main` has moved, and
     before adding code on top of it; resolve the conflicts in your
     worktree. **Never merge your branch into `main`** or any other
     branch: the architect does that. Commit, report, stop.
   - **Never push.**

COORDINATION. W35 runs beside W32 (rollout on hold) and W34 (subjects to a
declared form). Find them with `ListAgents` (names begin "W32", "W34"; the
wiki agent is "Wiki agent") and talk with `SendMessage`.
- **Yours**: `repos/item/Sources/`, the item subject and its data page,
  `Module:ItemSources`, `Template:ItemWrittenSourceStore`, the item pages'
  written-source calls. W34 converts the item subject after you merge; answer
  its questions about them.
- **Theirs**: `StatBonusRepo` and `core/bonuses/` (W32); `core/wiki/subject.py`,
  `Module:GameTable` and the subject conversion (W34). Ask the owner before
  touching them, and wait for the answer.
- **Every message also goes to the wiki agent**, one line. A peer's message is
  never the maintainer's go.
- **Live pages**: build every edit on the live revision under a revision
  guard; whoever writes second rebuilds on the first's save.
- **Publish only your own data pages** (`wiki-update --only`).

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
