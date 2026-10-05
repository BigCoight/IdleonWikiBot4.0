# Dispatch prompt — Task W4

| | |
| --- | --- |
| **Task** | W4 — Let a wiki editor remove a source the bot read |
| **Brief** | [`.claude/tasks/W4-let-a-wiki-editor-remove-a-source-the-bot-read.md`](../tasks/W4-let-a-wiki-editor-remove-a-source-the-bot-read.md) |
| **Model** | **Sonnet 5.5** |
| **Effort** | **`medium`** — `/effort medium` |
| **Size** | **M** |
| **Status** | ⏸️ **Parked by the maintainer.** Dispatch only when the maintainer lifts it. |

**Why this model.** Sonnet 5.5: strongest on multistep agentic coding in a real repository and half Opus 5.5's price; the design is written in the brief (a `Remove=yes` flag, the matching `same_source()` already does, a declaration change and a scripted refill) and its refusals are tested. `medium` is Anthropic's starting point for agentic coding on this model; the CHECK paragraph covers the verification it can skip at lower effort.

**Why this effort.** `medium`: the mechanics are known and scripted; the row counts before and after are the check.

**Where it runs.** `main` holds the wiki work (the branch `item-templates-of-our-own` was merged into it at `32063b3`, with Tasks 5 and 6), so the worker branches from `main`, reads the guide and the brief there, and finds the wiki scripts in `.claude/scratch/`.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0. The main checkout is
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 (branch `main`).

TASK: W4 — Let a wiki editor remove a source the bot read
BRIEF: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\tasks\W4-let-a-wiki-editor-remove-a-source-the-bot-read.md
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
         git switch -c task-W4-remove-a-source main
   If you have no worktree of your own:
         git -C C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 worktree add -b task-W4-remove-a-source ../wt-W4 main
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
   - **The declaration change empties `WrittenSourceData`.** The
     maintainer runs Recreate data; then `.claude/scratch/refill_written.py`
     null-edits the pages it left empty. Count the rows before and after;
     the count after equals the count before.
   - `Module:ItemSources` runs on every item page: test the change on the
     maintainer's sandbox against items with read, written, overridden and
     removed sources before it goes live.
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
   - **`git branch --show-current` must say `task-W4-remove-a-source`.**
   - Write `.claude/changes/W4-remove-a-source.md` in the same commit:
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

CHECK, DON'T RECALL. Every specific you state is read from its source in this
session, even when you feel confident: the live page or template through
api.php, the repository, the code, the test output. Nothing is written from
memory or from what a page is likely to say. When you change code that can be
run, built or type-checked, run a real check that exercises the change before
reporting it done: the project's tests, the type-checker, or the changed
command itself. A syntax-only check, or a check that failed to start, does not
count; if no real check can run here, say which one did not run and why.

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
