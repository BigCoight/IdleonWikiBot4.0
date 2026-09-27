# Dispatch prompt — Task W1

| | |
| --- | --- |
| **Task** | W1 — Publish the Royal Armory, Sushi Station and Pet Mart tables |
| **Brief** | [`.claude/tasks/W1-publish-the-royal-armory-sushi-station-and-pet-mart-tables.md`](../tasks/W1-publish-the-royal-armory-sushi-station-and-pet-mart-tables.md) |
| **Model** | **Opus** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **M** |
| **Status** | **Ready.** The brief's two questions are asked in the worker's question round. |

**Why this model.** Opus: three subjects, each needing a data finding in the game's code and a wiki edit that other editors' work sits beside. A wrong order or a wrong source of truth is published to readers.

**Why this effort.** `high`: two findings are open (the order Sushi Station draws in, and whether the game holds the Pet Mart price), and every wiki write needs a live-built diff and a render check. The code itself is small: two repositories exist, and the Armory's order list is already named.

**Where it runs.** Wiki work lives on the branch `item-templates-of-our-own`, which is ahead of `main` in `wiki/` and `.claude/scratch/`. The worker branches from it, not from `main`. The board, the guide and the brief are on `main`, so the worker reads them in the main checkout by absolute path.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0. The main checkout is
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 (branch `main`).

TASK: W1 — Publish the Royal Armory, Sushi Station and Pet Mart tables
BRIEF: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\tasks\W1-publish-the-royal-armory-sushi-station-and-pet-mart-tables.md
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
         git switch -c task-W1-armory-sushi-pet-mart item-templates-of-our-own
   If you have no worktree of your own:
         git -C C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 worktree add -b task-W1-armory-sushi-pet-mart ../wt-W1 item-templates-of-our-own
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
   - A behaviour the guide does not cover: state it in the report as a rule,
     and the architect adds it to the guide on `main`.

7. VERIFY. All pass and you paste the output:
         python -m pytest -q
         python -m ruff check idleonwikibot tests
         python -m mypy
   - **A test or declaration your change breaks is yours to update.**
   - While iterating: `pytest tests/test_<what you touched>.py -n0`.

8. FINISH. Only if step 7 passed.
   - **`git branch --show-current` must say `task-W1-armory-sushi-pet-mart`.**
   - Write `.claude/changes/W1-armory-sushi-pet-mart.md` in the same commit:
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

TURNS. Wanted stops: step 2's question round, each wiki write's go, and a
blocker only the maintainer can clear, named. A message with no tool call ends
your work, so do not end a turn on a summary that announces the next step. Put
status in the same message as your next tool call.

REPORT, and everything else you write: **formal, not narrative.** What was done,
what was not done, what was measured. No first person, no account of how a
finding was arrived at. Titles never narrate.
```
