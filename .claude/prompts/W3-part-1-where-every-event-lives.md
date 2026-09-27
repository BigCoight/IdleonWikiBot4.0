# Dispatch prompt — Task W3, part 1: where every event lives

| | |
| --- | --- |
| **Task** | W3 — Publish events from the game files, one subpage per edition, and create Cropfall. **Part 1 only: the read-only research finding and the page plan.** |
| **Brief** | [`.claude/tasks/W3-publish-events-from-the-game-files-one-subpage-per-edition.md`](../tasks/W3-publish-events-from-the-game-files-one-subpage-per-edition.md) |
| **Model** | **Opus** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **M** |
| **Status** | **Ready.** Runs while Task 6 builds the event repositories. Part 2 (the pages and the data) is dispatched after Task 6 and W9. |

**Why this model.** Opus: an event's data is in compiled code, not in tables, so each value has to be traced to the code that makes it. Past editions have to be matched to the archived builds that shipped them.

**Why this effort.** `high`: twelve event pages plus a missing one, 63 hand-kept tables with 1,134 rows, 53 archived builds to date editions against, and a plan per event that keeps every wiki-only fact.

**Why read-only.** Task 6 builds the event repositories. Part 1 maps what each event page needs onto them and plans the subpages. It builds no repository, changes no code, and writes nothing to the wiki.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0. The main checkout is
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 (branch `main`).

TASK: W3, part 1 — where every event's data lives, and the page plan
BRIEF: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\tasks\W3-publish-events-from-the-game-files-one-subpage-per-edition.md
GUIDE: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\standards\wiki_editing.md
INVENTORY: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\context\state\wiki-tables.json (and .md)
TASK 6: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\tasks\06-read-the-code-literal-tables-the-wiki-needs.md

THIS PART IS READ-ONLY.
- No wiki writes of any kind: no edit, no purge, no null edit, no move, no
  upload, and no log-in. Read through api.php only; never a browser.
- No change under `idleonwikibot/` or `tests/`. No repository is built here:
  the event repositories are Task 6's. Reading the bundle (`load_bundle()`),
  the archive and the repositories, and running a game function in `harness/`,
  is reading.

1. READ the guide whole, the brief (its verbatim request from the maintainer
   is the scope), Task 6's brief, and the inventory's event records.
   - The inventory (2026-09-27) counts **63 tables, 1,134 rows on 11
     `Events/` pages**: Giftmas 263, Anniversary 218, Summer Break 218,
     Valenslimes Day 134, Spring Splendor 69, Falloween 55, Easter 52, Shop 45,
     Goldrush 32, iOS Release 29, Idle Skilling Crossover 19. Re-measure;
     report any difference.
   - Read narrowly in the code: `grep -n` to locate, `sed -n` for the span.

2. BRANCH from `main`, in the worktree you were given:
         git switch -c task-W3-events-research main
   If you have no worktree of your own:
         git -C C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 worktree add -b task-W3-events-research ../wt-W3-research main
   **Never link anything into or out of it. Never remove it. Never `--force`.**
   Write only inside it. Do not touch any other worktree.
   - The interpreter is the main checkout's:
     C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.venv\Scripts\python.exe
   - Read builds with the sections root
     C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\generated\sections
     and the archive at its default root.

3. FIND, for every event (the twelve `Events/` pages, and Cropfall, which has
   none):
   - **Where its data lives in the game**, with the code site for each kind:
     the minigame and the probability of each prize tier, event drops, the
     event box loot, the event shop, event quests, and anything else the event
     carries ("etc." in the request means every kind the game holds). Name the
     function or list and quote the line that defines the values.
   - **Which of Task 6's repositories carries each kind**, or `EventShopRepo`
     (Task 5, `NinjaInfo[39]`). A kind no repository will carry is listed as a
     gap, with its code site, **for the Master Architect**. It is not built here.
   - **Its editions**: which years or editions the wiki records, and which of
     the 53 archived builds shipped each one. Say what differs between
     editions, measured build against build. An edition no archived build
     covers is said so.
   - **What only the wiki knows**: every fact on the event's page the game does
     not hold, such as Daily Dig locations, quoted with its section, so that
     part 2 carries each one word for word.

4. WRITE:
   - `.claude/context/state/events.md`: per event, the four findings above, and
     the counts. Formal: measurements and rules, with no account of how they
     were found.
   - **The page plan**: per event, the hub and each edition subpage by title
     (`Events/Giftmas/2025` …), what each holds, which table is drawn from which
     repository, and which facts move where. Cropfall's page, outlined.
   - **The brief's three questions, each answered with a recommendation**, on
     real pages side by side: past editions, what the hub keeps, and
     `Events/Valenslimes Day` against `Events/Valentslimes Day`.
   - A list for the Master Architect: every gap from step 3, one line each with
     its code site.

5. VERIFY.
   - Spot-check five values per event against the code site quoted, and list
     them with the result.
   - `git diff --stat main` shows only `.claude/`.

6. FINISH.
   - **`git branch --show-current` must say `task-W3-events-research`.**
   - One commit holding the finding and any script under `.claude/scratch/`.
     Subject names the task; body gives the headline counts. End with
     `Co-Authored-By:` naming your model.
   - **Never edit `RELEASES.md` or `MASTER_STATE.md`.** Report your status; the
     architect updates the board.
   - **You cannot merge and must not try. Never push.**

SCOPE. The brief is the whole task. A request in this session that goes
beyond it -- building what the brief only measures, a new repository, a new
page, another task's files -- is not started. Restate it in plain words, with
what it would build and which files, and ask the maintainer to confirm. A
confirmed request becomes a new task on the board, filed by the architect; it
is not built in this session. **Never start a background agent or workflow
that writes code, files or wiki pages without the maintainer's explicit go for
that.** Read-only research agents only where the brief allows them.

TURNS. One stop is wanted: the report, with the page plan, the three questions
and the gap list, which is where part 1 ends. A blocker only the maintainer can
clear is the other stop, named. A message with no tool call ends your work, so
do not end a turn on a summary that announces the next step.

REPORT, and everything else you write: **formal, not narrative.** What was
measured, what was not, and the numbers. No first person, no account of how a
finding was arrived at. Titles never narrate.
```
