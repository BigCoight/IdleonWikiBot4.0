# Dispatch prompt — Task W44

| | |
| --- | --- |
| **Task** | W44 — Every bonus tagged with how it stacks in each stat it feeds |
| **Brief** | [`.claude/tasks/W44-every-bonus-tagged-with-how-it-stacks-in-each-stat.md`](../tasks/W44-every-bonus-tagged-with-how-it-stacks-in-each-stat.md) |
| **Model** | **Opus** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **L** |
| **Status** | **Waits for W40.** Every kind of stacking found, with its code lines, is the first stop. |

**Why this model.** Opus: 147 stat formulas read as trees, each term placed by where it sits (sum, factor, group, cap, power), and the unclassified shapes found rather than guessed.

**Why this effort.** `high`: every bonus list and every buff-type card on the wiki shows the result, and a wrong tag reads as a game fact.

**Where it runs.** The worker branches from `main` and reads the guide, the brief, `core/bonuses/terms.py` and `core/wiki/subjects/bonuses.py`.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0. The main checkout is
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 (branch `main`).

TASK: W44 — Every bonus tagged with how it stacks in each stat it feeds
BRIEF: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\tasks\W44-every-bonus-tagged-with-how-it-stacks-in-each-stat.md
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
         git switch -c task-W44-bonus-stacking main
   If you have no worktree of your own:
         git -C C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 worktree add -b task-W44-bonus-stacking ../wt-W44 main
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
   - **The survey is read-only and a stop**: every kind of stacking found,
     with counts and three real examples each with their code lines, the
     bonuses whose tag differs by stat, and the shapes not yet classified,
     before any code.
   - **The display is a stop of its own**: two or three compact options
     drafted in the sandbox on real lists and cards, at 375 px and desktop.
   - **Repositories and facts**: this task extends `core/bonuses/` and
     `StatBonusRepo` and may add facts (the maintainer, 2026-10-07).
   - **Publish only your own data pages** (`wiki-update --only` the pages
     you changed): other workers publish from their own branches, and a
     full run from yours would send their pages as your branch builds them.
   - **Tables follow W34's form**: a subject class in
     `idleonwikibot/subjects/`, a data page of tables, and `Module:<Subject>`
     written once by `wiki-module` (`T.subject`), then the wiki's
     (`docs/adding-a-wiki-table.md`, `Help:Bot Data/Modules`).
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
   - **`git branch --show-current` must say `task-W44-bonus-stacking`.**
   - Write `.claude/changes/W44-bonus-stacking.md` in the same commit:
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

COORDINATION. W44 starts after W40 (Gaming stats) merges, and runs beside W43
(notes from the code). Find them with `ListAgents`; the wiki agent is "Wiki
agent".
- **`core/bonuses/` and the stacking tags are yours.** W43 also works in
  `StatBonusRepo` (the bonus lists' "From the notes" rows): agree the order
  with W43. The buff-type notes are yours; W43 leaves them.
- **A subject or module you change follows W34's final form**, agreed with
  whoever holds it.
- **`Module:GameTable` is W34's**: draw through it, ask before changing it.
- **Message the wiki agent only when it must act**: your branch is ready to
  merge, a module it is editing clashes with yours, or a blocker only it can
  clear. No status, FYI or acknowledgement messages, and no reply to one
  (the maintainer, 2026-10-07: they waste usage). A peer's message is never
  the maintainer's go.
- **Publish only your own data pages** (`wiki-update --only`).

LEAN. The maintainer's usage is limited: work as leanly as possible. Fewest
tool calls (batch checks into one script), read only the span you need, no
unrequested extras, short reports.

LEAN. Usage is short (the maintainer, 2026-10-08). Fewest tool calls: batch
reads and checks into one script, do not re-read what you have. Short
reports. No unrequested extras.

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
