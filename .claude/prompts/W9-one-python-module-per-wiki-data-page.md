# Dispatch prompt — Task W9

| | |
| --- | --- |
| **Task** | W9 — One Python module per wiki data page, each reading from repositories |
| **Brief** | [`.claude/tasks/W9-one-python-module-per-wiki-data-page.md`](../tasks/W9-one-python-module-per-wiki-data-page.md) |
| **Model** | **Opus** |
| **Effort** | **`medium`** — `/effort medium` |
| **Size** | **M** |
| **Status** | **Waits for Task 6**, which builds the repositories the modules switch to; then **before W3, W6 part 2 and W8**. The brief's two questions are asked in the worker's question round. |

**Why this model.** Opus: a behaviour-preserving split of a 2,222-line file that every data task edits, with 19 pages that must come out byte for byte the same.

**Why this effort.** `medium`: the moves are mechanical and the check is fixed (19 of 19 pages byte-identical on 1.22 and 1.21); the judgement is where the shared helpers live and how the registry lists the subjects.

**Where it runs.** Wiki work lives on the branch `item-templates-of-our-own`, which is ahead of `main` in `wiki/` and in the wiki scripts, kept in `scratch/` on that branch (`main` keeps its own in `.claude/scratch/`). The worker branches from it, not from `main`. The board, the guide and the brief are on `main`, so the worker reads them in the main checkout by absolute path.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0. The main checkout is
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 (branch `main`).

TASK: W9 — One Python module per wiki data page, each reading from repositories
BRIEF: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\tasks\W9-one-python-module-per-wiki-data-page.md
GUIDE: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\standards\wiki_editing.md

1. READ the guide whole, then the brief, then the files the brief names.
   - Read the guide and the brief from the main checkout's paths above; the
     branch you work on does not carry them.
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

4. BRANCH from the wiki branch, in the worktree you were given:
         git switch -c task-W9-one-module-per-page item-templates-of-our-own
   If you have no worktree of your own:
         git -C C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 worktree add -b task-W9-one-module-per-page ../wt-W9 item-templates-of-our-own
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
   - **This task writes nothing to the wiki.** It is a move: every page
     it generates is compared as text before and after, on 1.22 and 1.21,
     and 19 of 19 are equal.
   - **Every game read through a repository**, never `version.section(...)`
     or a repository's `.section(...)`. Task 6's table at
     `.claude/context/state/wiki-reads-repositories.md` names each raw
     read's repository and field. Data no repository holds goes to the
     Master Architect first. A test proves no `core/wiki/` module reads a
     raw section.
   - A subject too large for one file under the 400-line cap becomes a
     package that still builds one page, as `subjects/caverns/` does.
   - A behaviour the guide does not cover: state it in the report as a rule,
     and the architect adds it to the guide on `main`.

7. VERIFY. All pass and you paste the output:
         python -m pytest -q
         python -m ruff check idleonwikibot tests
         python -m mypy
   - **A test or declaration your change breaks is yours to update.**
   - While iterating: `pytest tests/test_<what you touched>.py -n0`.

8. FINISH. Only if step 7 passed.
   - **`git branch --show-current` must say `task-W9-one-module-per-page`.**
   - Write `.claude/changes/W9-one-module-per-page.md` in the same commit:
     `bump:` minor. `format:` true only if exported data's shape changed --
     export one capture with old code and new and compare the keys.
     `renderer:` true if rendered logic text moved. Say where the suite ran and
     what it skipped.
   - **Never edit `RELEASES.md`. Never edit `MASTER_STATE.md`** -- the board is
     on `main`; report your status and the architect updates it.
   - Subject names the task; body says what changed and what was measured. End
     with `Co-Authored-By:` naming your model.
   - **You cannot merge and must not try.** Commit, report, stop.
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
