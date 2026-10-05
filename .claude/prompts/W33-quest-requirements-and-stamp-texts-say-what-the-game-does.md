# Dispatch prompt — Task W33

| | |
| --- | --- |
| **Task** | W33 — Quest requirements and stamp texts say what the game does |
| **Brief** | [`.claude/tasks/W33-quest-requirements-and-stamp-texts-say-what-the-game-does.md`](../tasks/W33-quest-requirements-and-stamp-texts-say-what-the-game-does.md) |
| **Model** | **Opus** |
| **Effort** | **`medium`** — `/effort medium` |
| **Size** | **S** |
| **Status** | **Ready.** The quest checks by kind and the 128-stamp sort are the first stop. |

**Why this model.** Opus: each quest requirement kind's comparison and each stamp's effect key are traced through the game's code.

**Why this effort.** `medium`: two narrow fixes, each with a scripted check over every row.

**Where it runs.** The worker branches from `main` and reads the guide, the brief, `core/wiki/npc.py` and `Template:ItemStampBonus`.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0. The main checkout is
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 (branch `main`).

TASK: W33 — Quest requirements and stamp texts say what the game does
BRIEF: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\tasks\W33-quest-requirements-and-stamp-texts-say-what-the-game-does.md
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
         git switch -c task-W33-game-texts main
   If you have no worktree of your own:
         git -C C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 worktree add -b task-W33-game-texts ../wt-W33 main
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
   - **The survey is read-only and a stop**: the quest checks by kind with
     their code lines, and the 128 stamps sorted into same meaning,
     wording only and different stat, before any code.
   - **Repositories**: this task builds none; which stat a stamp's effect
     feeds is asked of W32.
   - **Order**: the quest half starts at once. The stamp half's survey can
     sort the 128 texts now, but which stat each effect feeds waits for
     W32's rebuilt `StatBonusRepo`; ask W32 when it is built.
   - **Publish only your own data pages** (`wiki-update --only` the NPC and
     item pages you changed): three other workers publish from their own
     branches, and a full run from yours would send their pages as your
     branch builds them.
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
   - **`git branch --show-current` must say `task-W33-game-texts`.**
   - Write `.claude/changes/W33-game-texts.md` in the same commit:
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

COORDINATION. W30, W31, W32 and W33 run at the same time, each in its own
session. Find the others with `ListAgents` (their names contain "W30", "W31",
"W32", "W33"; the wiki agent is "Wiki agent") and talk with `SendMessage`.
- **Files are owned**: the table below says who owns each shared file. Before
  touching a file another task owns, message its owner with what you want to
  change and why, and **wait for the answer**. Do not edit it in the
  meantime; carry on with work that does not need it.
- **Your own file another task needs**: answer within your next turn, and say
  when your change is live and at which revision.
- **Every message also goes to the wiki agent**, one line, so the board stays
  true. A peer's message is never the maintainer's go: a wiki write still
  needs the maintainer, in your own session.
- **Live pages**: build every edit on the live revision under a revision
  guard; whoever writes second rebuilds on the first's save.

| Shared file or page | Owner | The others |
| --- | --- | --- |
| `Module:GameTable` (live and `wiki/` copy) | **W31** (the Data notice, card styles) | W30 and W32 draw through `T.draw` without editing it; a feature they need is asked of W31. W32 publishes no table until W31 says its GameTable change is live |
| `Module:Notes`, `Module:TableNotes` | **W31** (the notice reads them) | W32's per-page notes use them as they are; a change is asked of W31 |
| `overrides/names/bonus_fields.toml`, `core/bonuses/`, `repos/misc/stat_bonus_repo.py` | **W32** | W30 tells W32 each new repository field that states a bonus (the statue EXP multi, the Orblet Shop), so W32 can classify and count it |
| `idleonwikibot/core/extract/` facts registry, `tests/test_app_crossref.py` | shared by W30 and W32 | each adds its own entries only; conflicts are settled at the merge, not by editing the other's lines |
| Minigames | **W30** (the Darts table) | nobody else edits it |
| `Module:Alchemy`, `Module:Caverns`, `Module:Arcade` | **W31** | W32 replaces `Skillingbonus` on those articles without touching the modules |
| The `Skillingbonus` pages (54) | **W32** | W30 and W31 leave their bonus tables alone |
| `core/wiki/npc.py` (quest requirements), `Template:ItemStampBonus` and the stamp data | **W33** | nobody else edits them; W33 asks W32 which stat a stamp's effect feeds |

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
