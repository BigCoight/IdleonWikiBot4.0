# Dispatch prompt — Task W19

| | |
| --- | --- |
| **Task** | W19 — Make the wiki look good on a phone, and everywhere |
| **Brief** | [`.claude/tasks/W19-make-the-wiki-look-good-on-a-phone-and-everywhere.md`](../tasks/W19-make-the-wiki-look-good-on-a-phone-and-everywhere.md) |
| **Model** | **Opus** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **L** |
| **Status** | **Ready.** The survey at 375px and desktop is the first stop. |

**Why this model.** Opus: a survey of every page with a table or card layout at two widths, a cards-or-table judgement per layout, and a change to `Module:GameTable` that every bot table depends on.

**Why this effort.** `high`: the live module reaches every bot table at once; each change is rendered before and after on a page from every module that uses it.

**Where it runs.** The worker branches from `main` (W13's boards are merged), reads the guide, the brief and W13's decisions 501–502, and uses the built-in browser pane at the `mobile` and `desktop` presets.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0. The main checkout is
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 (branch `main`).

TASK: W19 — Make the wiki look good on a phone, and everywhere
BRIEF: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\tasks\W19-make-the-wiki-look-good-on-a-phone-and-everywhere.md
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
         git switch -c task-W19-look main
   If you have no worktree of your own:
         git -C C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 worktree add -b task-W19-look ../wt-W19 main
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
   - **The survey is read-only and a stop**: every page with a table or a
     card-like layout, rendered at 375px and desktop in the browser pane
     (`resize_window` presets `mobile`, then `desktop`), grouped by cause,
     with the form each should take (cards or table) shown on real pages and
     the brief's questions, before any change.
   - **`MediaWiki:Mobile.css` is not the bot's to edit**: the site-wide rule
     is written, tested on the sandbox through a TemplateStyles copy, and
     handed to the maintainer.
   - **`Module:GameTable` is live on every bot table**: changes are additive,
     rendered on a page from each module before and after, and published
     with the maintainer's go. W16 is running; merge `main` first.
   - **Several renderings to choose from**: at least three styles for each
     kind of layout (a numbers table, a board or card grid, an upgrade list),
     each drawn from real data on its own sandbox page, screenshotted at
     375px and desktop, shown side by side with its cost. The maintainer
     picks by looking.
   - **Every bot table moves onto `Module:GameTable`** (the maintainer,
     2026-10-03): the 16 modules that bypass it and the hand-built tables in
     the partly migrated ones, each rendered before and after on every page
     that uses it, row for row.
   - **The new look is opt-in first**: off by default; a Beta gadget for
     logged-in editors and a "Try the new look" switch for every reader
     (remembered in the browser, and `?newlook=1`). The `MediaWiki:` gadget
     pages are written, tested on the sandbox and handed to the maintainer.
   - **Repositories**: this task builds none.
   - A behaviour the guide does not cover: state it in the report as a rule,
     and the architect adds it to the guide on `main`.

7. VERIFY. All pass and you paste the output:
         python -m pytest -q
         python -m ruff check idleonwikibot tests
         python -m mypy
   - **A test or declaration your change breaks is yours to update.**
   - While iterating: `pytest tests/test_<what you touched>.py -n0`.

8. FINISH. Only if step 7 passed.
   - **`git branch --show-current` must say `task-W19-look`.**
   - Write `.claude/changes/W19-look.md` in the same commit:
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
