# Dispatch prompt - Task A86

| | |
| --- | --- |
| **Task** | 86 - A name is evidence, or it is a position |
| **Brief** | [`.claude/tasks/A86-a-name-is-evidence-or-it-is-a-position.md`](../../tasks/done/A86-a-name-is-evidence-or-it-is-a-position.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. **Absorbs tasks A84 and A85.** |

**Why this model.** Every unit of this is a judgement about evidence, taken 2,898
times, and the failure is silent and permanent: a confident wrong name is
indistinguishable from a right one and gets published. The 0.2 tier is 1,888
invitations to make exactly that mistake.

**Why L.** A queue of 2,898, 187 columns to chase in the bundle, and 27
declarations to account for. Expect it to be phased and to come back for
confirmation more than once.

**Why now.** The machine has proposed for a long time and nobody has worked the
queue -- 196 confirmed against 2,898 proposed and **nothing rejected.** Nearly a
thousand sit at 0.7 confidence or better.

**The traps worth naming at dispatch.**

1. **"Rename all unnamed" is not achievable and the brief says so.** 2,048 are
   unreachable by every route, 187 columns have nothing naming them, and 1,888
   proposals are the weakest route firing. **Naming one of those is the failure
   this task exists to prevent.** Deliver the 996 that are strong and the
   columns the bundle settles; report the rest as still open.
2. **Nothing is promoted in bulk.** `naming --write-proposals` says in its own
   help that nothing is promoted to `confirmed` anywhere, ever. A report
   proposes and a person confirms -- bring batches with evidence.
3. **Decision 22 cuts both ways.** A name nothing backs goes, and a name a table
   *does* back must not be stripped for tidiness. `upgrade_text` holds text.
4. **A green suite proves nothing about `Meta.leaf`.** Its two tests assert the
   accessor reads the key; they passed through all 27 declarations while the key
   did nothing.
5. **Do not ask the developer about a name this project chose.** Task A83 found
   `CardSets` has a column *we* called `scaling`; asking about it would be asking
   the game's developer to explain our own word. Only a section name and a
   column number are theirs to be asked about.
6. **Never walk the wiki with a browser.** `api.php` only -- it has taken this
   application down twice.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 86 - A name is evidence, or it is a position
BRIEF: .claude/tasks/A86-a-name-is-evidence-or-it-is-a-position.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - core/tools/reports/unnamed_columns.py -- why the question is asked per
     column of a section rather than per field, and why `StampData` and
     `PostOfficeUpgrade` cannot be asked that way at all.
   - The `naming` command and its routes -- what each confidence means and what
     evidence each route carries.
   - reports/questions-for-the-developer.md, question 3 -- the 187 columns.
   - models/item/specific/stamp_item.py and core/wiki/item.py -- the five names
     and the comment saying nobody worked four of them out.
   - models/base.py -- `META_KEYS`, `is_leaf`; tests/test_model_base.py for what
     its two tests actually assert.
   - models/card/card.py -- the worked example of a rename that had backing.
   - .claude/notes/curves-across-the-models.md -- 83's Group C is your list.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. Every number in the brief is the architect's; re-take them.
   - `naming --report` and read it. The confirmed/proposed/unreachable split,
     and the confidence tiers.
   - The 27 `Meta.leaf` declarations and every reader of `is_leaf`.
   - **Take ten proposals at 0.9 and check each by hand before trusting the
     tier.** If the tier is not trustworthy the whole plan changes, and that is
     worth knowing on day one rather than after a thousand promotions.

3. ASK BEFORE WRITING.
   - The maintainer guides this and expects a question round first, and will
     expect more than one -- **bring batches, not a finished sweep.**
   - **What the 0.9 tier is actually worth**, from your ten.
   - **The first batch to confirm**, with the evidence on each.
   - **`Meta.leaf`: wire it up or take it out**, with what the history says it
     was for.
   - **The five stamp names**, each with its evidence or its absence.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/foundations.md`, with reasoning.
   - Columns nothing settles -> `reports/questions-for-the-developer.md`, named
     with their section, and **only where the name is the game's**.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-86-<short-slug> ../wt-86 HEAD
         cd ../wt-86
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.
   - **A worktree checks out almost no `generated/`.** Verify against the main
     checkout's data and say how.

6. EXECUTE, to the standards you read in step 1.
   - **A name comes from the game or the wiki, never from what sounds right.**
   - **Nothing promoted in bulk, and nothing promoted on confidence alone.**
   - **An admitted gap beats an invented name** -- and beats a kept one nothing
     backs. What stays unnamed stays `x1` and stays on the developer list.
   - **Do not strip a name that has backing.**
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **Confirmed and rejected, by route and confidence**, against today's 196
     and 0.
   - **The 187 columns: how many settled, how many still open**, and the route
     for each settled one.
   - **`Meta.leaf`: what it was for, and every declaration accounted for.**
   - **The five stamp names, each with its evidence or its absence.**
   - **How a measured name is told from an inherited one**, shown on a field.
   - **`format` measured** against a full export either side.
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A86-<slug>.md`, then commit and stop.
   - `bump: minor`. **`format:` measured** -- renames move the export.
     **`renderer:` measured** -- a renamed rule input changes rendered logic
     text, so check rather than assume.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push, and never upload.**
   - **Residue goes in `.claude/tasks/<slug>.md` with no number**, and you say so
     in your report. The architect numbers it at merge.

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. **Lead with what you could not name and
why.** The maintainer asked to name everything; the honest count of what has no
evidence is the most useful thing you can hand back.
```
