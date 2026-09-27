# Dispatch prompt — Task W6, part 1: the inventory

| | |
| --- | --- |
| **Task** | W6 — Draw every hand-written table on the wiki from data. **Part 1 only: the read-only inventory and its measurements.** |
| **Brief** | [`.claude/tasks/W6-draw-every-hand-written-table-on-the-wiki-from-data.md`](../tasks/W6-draw-every-hand-written-table-on-the-wiki-from-data.md) |
| **Model** | **Opus** |
| **Effort** | **`high`** — `/effort high` |
| **Size** | **M** |
| **Status** | **Ready.** Part 2, the conversion in batches, is dispatched separately once the maintainer has the inventory and has set the order. |

**Why this model.** Opus: every batch of part 2 is planned from this inventory, so a table put in the wrong kind or matched to the wrong repository becomes a wrong conversion later. The matching needs judgement: the wiki spells rows differently from the game, and a page listing many monsters is not every monster repository's table.

**Why this effort.** `high`: 543 typed tables and 4,686 row-template rows across 174 articles, each classified into one of four kinds, matched against the repositories, and counted against the game.

**Why read-only.** Nothing in part 1 needs a write, and the inventory is what the maintainer decides part 2 from. The worker writes no wiki page, logs in to nothing, and changes no code under `idleonwikibot/`.

Everything above is dispatch metadata and is not part of the prompt. Set the
effort, then paste the block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0. The main checkout is
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 (branch `main`).

TASK: W6, part 1 — the inventory of every hand-written table on the wiki
BRIEF: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\tasks\W6-draw-every-hand-written-table-on-the-wiki-from-data.md
GUIDE: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\standards\wiki_editing.md
PRIOR SWEEP: C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.claude\notes\wiki-tables-we-could-generate.md

THIS PART IS READ-ONLY.
- No wiki writes of any kind: no edit, no purge, no null edit, no move, and no
  log-in. Read through api.php only (`query`, `parse`, `cargoquery`,
  `cargotables`, `cargofields`); never a browser.
- Batch the reads (`Wiki.read_many`, 50 titles a call) and keep to one request
  at a time.
- No change under `idleonwikibot/` or `tests/`. Importing the repositories to
  count the game's rows is reading.

1. READ the guide whole, the brief, and the prior sweep, from the main checkout's
   paths above.
   - The brief's figures (4,014 articles, 174 with tables, 543 wikitables,
     6,380 rows, 4,686 row-template calls) were measured 2026-09-27.
     Re-measure; report any difference.
   - Read narrowly in the code: `grep -n` to locate, `sed -n` for the span.

2. BRANCH from `main`, in the worktree you were given:
         git switch -c task-W6-inventory main
   If you have no worktree of your own:
         git -C C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0 worktree add -b task-W6-inventory ../wt-W6-inventory main
   **Never link anything into or out of it. Never remove it. Never `--force`.**
   Write only inside it. Do not touch `wt-sources` or any other worktree.
   - The interpreter is the main checkout's:
     C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\.venv\Scripts\python.exe
   - A worktree has no `generated/`. Read 1.22 with the sections root
     C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0\generated\sections
     and leave the archive root at its default.

3. MEASURE with one script, `.claude/scratch/w6_inventory.py`, that a later
   batch can rerun to re-count. For every main-namespace article that holds a
   typed wikitable or rows typed as template calls:
   - every table on it: where it starts, its heading, its columns, its row
     count, and whether its rows are typed or template calls (and which
     template);
   - its **kind**, as the brief defines them:
       1  the game holds it     -> the repository that holds it
       2  the game does not     -> what the wiki keeps that the game lacks
       3  already a store       -> the store template and the table it fills
       4  not data              -> layout or prose
   - for kind 1: rows on the page, rows in the repository on 1.22, rows missing
     from the page, rows on the page the game does not have. **Match names
     leniently and check every claimed gap**: the wiki's spelling differs from
     the game's (`garlicless bread` against `Garlicles Bread`). The prior sweep's
     85% similarity check is the floor. A page listing many monsters is not
     every monster repository's table: the prior sweep names three such false
     matches.
   - for kind 3: the template's callers and the pages that query its table;
   - the article's size, its last editor and date, and whether it is already
     inside W2's or W3's scope (The Caverns, Sailing, the `Events/` pages).
   A table the script cannot classify is listed as unclassified with its
   reason; nothing is dropped.

4. WRITE the inventory:
   - `.claude/context/state/wiki-tables.md`: the counts, a table of articles
     ranked by rows, and per article its tables with kind, subject, repository,
     rows present and missing, and the last edit. Formal: measurements and
     rules, no account of how they were found.
   - `.claude/context/state/wiki-tables.json`: the same, one record per table,
     for part 2 to read.
   - **A proposed order for part 2**, in subject families, each with its
     reason in numbers: rows missing against the game, rows kept by hand, page
     size, readers. Say which families need a repository the bot does not
     have yet.
   - **The brief's three questions, each answered with a recommendation** and
     shown on real tables from the inventory, side by side. Never an invented
     example.

5. VERIFY.
   - Rerun the script and show that it gives the same counts.
   - Spot-check ten kind-1 tables by hand against the page and the repository,
     and list the ten with the result for each.
   - Nothing under `idleonwikibot/` or `tests/` changed: `git diff --stat main`
     shows only `.claude/`.

6. FINISH.
   - **`git branch --show-current` must say `task-W6-inventory`.**
   - One commit holding the script and the two inventory files. Subject names
     the task; body gives the headline counts. End with `Co-Authored-By:`
     naming your model.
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

TURNS. One stop is wanted: the report, with the proposed order and the three
questions, which is where part 1 ends. A blocker only the maintainer can clear
is the other stop, named. A message with no tool call ends your work, so do not
end a turn on a summary that announces the next step.

REPORT, and everything else you write: **formal, not narrative.** What was
measured, what was not, and the numbers. No first person, no account of how a
finding was arrived at. Titles never narrate.
```
