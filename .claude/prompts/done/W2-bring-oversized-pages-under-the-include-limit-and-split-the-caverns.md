# Dispatch prompt — Task W2

| | |
| --- | --- |
| **Task** | W2 — Bring Sailing and Changelog 0.1.20 under the include limit, and split The Caverns |
| **Brief** | [`.claude/tasks/W2-bring-oversized-pages-under-the-include-limit-and-split-the-caverns.md`](../tasks/W2-bring-oversized-pages-under-the-include-limit-and-split-the-caverns.md) |
| **Model** | **Opus** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **M** |
| **Status** | **Ready.** The brief's two questions (the Caverns layout, and splitting or rendering Changelog 0.1.20) are asked in the worker's question round. |

**Why this model.** Opus: three articles other editors own are restructured, and a split that drops text or breaks an incoming link is a loss on a public page.

**Why this effort.** `high`: the include limit needs a rendering design (one module call over data in place of hundreds of template calls), The Caverns needs a migration that carries every section word for word and keeps every incoming link, and the nine store modules need a live-built comment edit each.

**Where it runs.** Wiki work lives on the branch `item-templates-of-our-own`, which is ahead of `main` in `wiki/` and in the wiki scripts, kept in `scratch/` on that branch (`main` keeps its own in `.claude/scratch/`). The worker branches from it, not from `main`. The board, the guide and the brief are on `main`, so the worker reads them in the main checkout by absolute path.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0. The main checkout is
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 (branch `main`).

TASK: W2 — Bring Sailing and Changelog 0.1.20 under the include limit, and split The Caverns
BRIEF: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\tasks\W2-bring-oversized-pages-under-the-include-limit-and-split-the-caverns.md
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
         git switch -c task-W2-include-limit-caverns item-templates-of-our-own
   If you have no worktree of your own:
         git -C C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 worktree add -b task-W2-include-limit-caverns ../wt-W2 item-templates-of-our-own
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
   - **An article split is a migration**: carry every section word for
     word, count the store calls and the incoming links before and after,
     and re-read each page at write time, as `scratch/npc_migrate.py`
     does. A section moved to a subpage leaves the anchor links to it
     resolving, by a redirect or by the hub keeping the heading.
   - **Measure the include size** from `action=parse`'s limit report
     before and after, on the page as it stands and on the draft.
   - A behaviour the guide does not cover: state it in the report as a rule,
     and the architect adds it to the guide on `main`.

7. VERIFY. All pass and you paste the output:
         python -m pytest -q
         python -m ruff check idleonwikibot tests
         python -m mypy
   - **A test or declaration your change breaks is yours to update.**
   - While iterating: `pytest tests/test_<what you touched>.py -n0`.

8. FINISH. Only if step 7 passed.
   - **`git branch --show-current` must say `task-W2-include-limit-caverns`.**
   - Write `.claude/changes/W2-include-limit-caverns.md` in the same commit:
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
