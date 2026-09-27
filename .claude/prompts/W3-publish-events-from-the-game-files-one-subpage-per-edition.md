# Dispatch prompt — Task W3

| | |
| --- | --- |
| **Task** | W3 — Publish events from the game files, one subpage per edition, and create Cropfall |
| **Brief** | [`.claude/tasks/W3-publish-events-from-the-game-files-one-subpage-per-edition.md`](../tasks/W3-publish-events-from-the-game-files-one-subpage-per-edition.md) |
| **Model** | **Opus** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **L** |
| **Status** | **Ready; research first.** The worker's first deliverable is a written finding of where each event's data lives in the game code, shown to the maintainer with the brief's three questions before any code. |

**Why this model.** Opus: the data is in `N.js` rather than in tables, so every value has to be traced to the code that computes it, and the pages restructure twelve articles editors own.

**Why this effort.** `high`: reading minigame odds and event drops out of compiled code, deciding which archived build holds each past edition, and a page migration that must keep every wiki-only fact (Daily Dig locations and the like).

**Where it runs.** Wiki work lives on the branch `item-templates-of-our-own`, which is ahead of `main` in `wiki/` and in the wiki scripts, kept in `scratch/` on that branch (`main` keeps its own in `.claude/scratch/`). The worker branches from it, not from `main`. The board, the guide and the brief are on `main`, so the worker reads them in the main checkout by absolute path.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0. The main checkout is
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 (branch `main`).

TASK: W3 — Publish events from the game files, one subpage per edition, and create Cropfall
BRIEF: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\tasks\W3-publish-events-from-the-game-files-one-subpage-per-edition.md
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
         git switch -c task-W3-events item-templates-of-our-own
   If you have no worktree of your own:
         git -C C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 worktree add -b task-W3-events ../wt-W3 item-templates-of-our-own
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
   - **The research finding is a stop.** Write where each event's shop,
     drops and minigame odds live, with the code site for each, to
     `.claude/context/state/events.md` on your branch, and show it with
     the questions before writing code. `harness/` runs a game function
     offline where reading it is not enough.
   - **A past edition is read from the build that shipped it**, from
     `archive/`, only once the maintainer agrees; never inferred from the
     current build.
   - **Wiki-only facts are carried word for word** into the edition
     subpages, by a migration with the checks in
     `scratch/npc_migrate.py`.
   - A behaviour the guide does not cover: state it in the report as a rule,
     and the architect adds it to the guide on `main`.

7. VERIFY. All pass and you paste the output:
         python -m pytest -q
         python -m ruff check idleonwikibot tests
         python -m mypy
   - **A test or declaration your change breaks is yours to update.**
   - While iterating: `pytest tests/test_<what you touched>.py -n0`.

8. FINISH. Only if step 7 passed.
   - **`git branch --show-current` must say `task-W3-events`.**
   - Write `.claude/changes/W3-events.md` in the same commit:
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
