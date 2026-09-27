# Dispatch prompt - Task A104

| | |
| --- | --- |
| **Task** | 104 - A mark is a number the page can sometimes say |
| **Brief** | [`.claude/tasks/A104-a-mark-is-a-number-the-page-can-sometimes-say.md`](../../tasks/done/A104-a-mark-is-a-number-the-page-can-sometimes-say.md) |
| **Note** | [`.claude/notes/marks-in-a-description.md`](../../notes/marks-in-a-description.md) — the survey, read it first |
| **Model** | **Opus** |
| **Effort** | **M** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. Task A103's fragment. |

**Why this model.** The mechanism is small. What is not small is that `}` means
five different things in five sections and 967 uses sit behind it, so the
comfortable move -- read the rule off spelunking and apply it everywhere --
publishes a wrong number on hundreds of descriptions and looks completely
plausible doing it.

**Why M.** Six marks, one override file, one repository guard, and a question
that has to be answered before any of it.

**Why now.** The wiki is publishing `xx more amber` today.

**The traps worth naming at dispatch.**

1. **Never generalise a `}` reading.** It is a second per-level value in
   `TalentDescriptions`, the target in `StarQuests`, a running total in
   `SummonUPG`, a multiplier in `NinjaInfo` and `Research`. Only the last holds
   for spelunking. **967 uses are behind this.**
2. **The wiki's hand-written table is not a source.** It is wrong on three of
   the rows this task fills -- Nova Blast as `(1/Lvl)%` with the base 20
   dropped, the Toll Tunnel rate without its floor of 10, Duplicate Elixirs
   without its cap of 5. Ours will disagree with it and ours is right; say so
   rather than matching it.
3. **A mark a page cannot fill is written down as unsayable**, never left blank
   and never guessed. `TOT[44] *= GrandDiscoveries_Total` reads the save.
4. **Default to today's behaviour.** A section with no entry must render
   byte-identically to what it renders now. That is the check that keeps twenty
   untouched sections safe.
5. **Answer the maintainer's placeholder question first.** `x` beside the game's
   own `x` is what produced `xx`, and the answer changes what you build.
6. **Nothing is uploaded.**

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 104 - A mark is a number the page can sometimes say
BRIEF: .claude/tasks/A104-a-mark-is-a-number-the-page-can-sometimes-say.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - **.claude/notes/marks-in-a-description.md, in full.** The per-section
     readings of `}`, the `ShopUpgBonus` indices that multiply by the save, and
     the row-by-row list of what is sayable.
   - overrides/tables/spelunking_amber.toml -- the house style for quoting a
     bundle expression beside an entry.
   - core/wiki/data_pages.py -- how a Cargo field is published.
   - models/formula.py and core/logic/ -- where a named function's arithmetic
     is already read.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. Every count in the note is somebody else's; re-take them.
   - The six marks and their counts, inside sentences rather than raw JSON.
   - **Every section `}` appears in, and what it means in each.** This is the
     measurement the task turns on; do not sample it.
   - Which `ShopUpgBonus` indices multiply by the save.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides this and expects a question round first.
   - **The placeholder question, first**: `x` beside the game's own `x` reads
     `xx`. A different placeholder, or the clause dropped. Say which you would
     choose.
   - **The shape of `readouts.toml`**, shown as three real entries.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/foundations.md`, with reasoning.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-104-<short-slug> ../wt-104 HEAD
         cd ../wt-104
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.
   - **Write only inside your own worktree.**
   - **A worktree checks out almost no `generated/`.** Verify against the main
     checkout and say how.

6. EXECUTE, to the standards you read in step 1.
   - **One section's reading is that section's.** No rule crosses sections
     without its own evidence.
   - **Unsayable is recorded, not blank.**
   - **A section with no entry does not move.**
   - **Nothing is uploaded.**
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **The six marks, each with what it stands for and its no-save rendering.**
   - **The spelunking rows: sayable ones said with the bundle's arithmetic,
     unsayable ones recorded as such.** Both lists.
   - **`xx more amber` gone**, shown on the row.
   - **An untouched section's descriptions byte-identical** before and after.
   - **The refusal fires** when an index stops naming its row, shown.
   - **`format` measured** against a full export either side.
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A104-<slug>.md`, then commit and stop.
   - `bump: minor`. **`format:` measured** -- a second published field moves the
     export. **`renderer: false`.**
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push, and never upload.**
   - **Residue goes in `.claude/tasks/<slug>.md` with no number**, and you say so
     in your report. The architect numbers it at merge.

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. **List the marks you left unfillable and
why** -- that list is the honest half, and it is what tells the maintainer which
sentences the wiki will never complete.
```
