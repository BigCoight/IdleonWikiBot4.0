# Dispatch prompt — Task W13

| | |
| --- | --- |
| **Task** | W13 — Draw the Royal Guardian, Research, Farming, Cooking, Breeding, Dungeons and Gaming tables from game data, and fix the Item text spacing |
| **Brief** | [`.claude/tasks/W13-draw-more-page-tables-from-game-data.md`](../tasks/W13-draw-more-page-tables-from-game-data.md) |
| **Model** | **Opus** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **L** |
| **Status** | **Ready** (Part C added 2026-09-30). The brief's four questions (order, Research's notes, where the ribbon bonuses come from, missing repositories) are asked in the worker's question round. |

**Why this model.** Opus: six articles whose design must be kept while the data moves to modules, several formulas to find in code (the ribbon multipliers with emperor set and equinox, 90 dungeon ranks), and a data-page fix across every joined string.

**Why this effort.** `high`: nine tables on six pages, each matched column for column to the live design, some needing data no repository holds yet, plus the Item spacing rule with a test over every joined string.

**Where it runs.** `main` holds the wiki work (the branch `item-templates-of-our-own` was merged into it at `32063b3`, with Tasks 5 and 6), so the worker branches from `main`, reads the guide and the brief there, and finds the wiki scripts in `.claude/scratch/`.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0. The main checkout is
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 (branch `main`).

TASK: W13 — Draw the Royal Guardian, Research, Farming, Cooking, Breeding, Dungeons and Gaming tables from game data, and fix the Item text spacing
BRIEF: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\tasks\W13-draw-more-page-tables-from-game-data.md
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
         git switch -c task-W13-page-tables main
   If you have no worktree of your own:
         git -C C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 worktree add -b task-W13-page-tables ../wt-W13 main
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
   - **Keep each table's live design**: columns, tabs, images, colours, shown on
     the sandbox beside the live table before the article is touched.
   - **This task builds the repositories and code facts it needs** (the
     maintainer's allowance, 2026-09-29), named in the report and the change
     fragment, each with a docstring on what its values mean and what the
     game does with them. Names follow Task 8's rule: the system and the thing.
     **Crops (`CropRepo`) and Cooking's ribbons are this task's alone**:
     Task 10, which builds the repositories for the wiki's other hand-written
     tables, leaves both to W13 so they are built once.
   - **Each table stands with its notes page emptied**: game facts drawn from
     data, notes only for what the game does not hold.
   - **The Item fix**: a part beginning `_` begins with a space when strings
     are joined; a test over every joined string in `Module:Item/data.json`;
     republished with the maintainer's go.
   - **Part C, a card's infobox**: `Module:ItemBox` leaves out the Sell
     Price row for a card and for nothing else; `Frog Card` shows none,
     `Copper Ore` still shows its price. Built on the live module.
   - **Cooking's Unlocking Recipes is an HTML `<table>`**, not `{|` markup:
     read it as such when pairing its 71 rows.
   - **Part B, the Royal Armory (was W8)**:
     - **The maintainer's figures are expectations, not values.** Shelf 2
     `+1 Talent PTS per level`, shelf 3 `+4% per level`, shelf 5
     `+1 PTS per level`: check each against the code and report any that
     differ. A formula that is not linear is stated as it is.
     - **Every shelf with `{` or `$`** gets an explanation or a stated
     reason for none, not only the seven the brief names.
     - Shelf 28's table is collapsed by default.
     - **The "Bonus Per Lv" column is removed**, its values folded into each
     row's description, as other tables were today. It is dropped only when
     every row is carried; name any row that cannot be.
   - A behaviour the guide does not cover: state it in the report as a rule,
     and the architect adds it to the guide on `main`.

7. VERIFY. All pass and you paste the output:
         python -m pytest -q
         python -m ruff check idleonwikibot tests
         python -m mypy
   - **A test or declaration your change breaks is yours to update.**
   - While iterating: `pytest tests/test_<what you touched>.py -n0`.

8. FINISH. Only if step 7 passed.
   - **`git branch --show-current` must say `task-W13-page-tables`.**
   - Write `.claude/changes/W13-page-tables.md` in the same commit:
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
