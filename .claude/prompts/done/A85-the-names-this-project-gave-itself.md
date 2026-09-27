# Dispatch prompt - Task A85

| | |
| --- | --- |
| **Task** | 85 - The names this project gave itself, and the stamp's nine |
| **Brief** | [`.claude/tasks/A85-the-names-this-project-gave-itself.md`](../../tasks/done/A85-the-names-this-project-gave-itself.md) |
| **Model** | **Opus** |
| **Effort** | **M** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. Task A83's residue. |

**Why this model.** Every one of the five is a judgement about evidence, and the
comfortable answer is wrong in both directions: keeping a name because it reads
well, and stripping one that a table actually supports. The sweep in step 2 is
the same judgement over an unknown number of fields.

**Why M.** Five names with evidence to find, then a sweep, then a way of
recording which is which.

**Why now.** 79 renamed a card's `x1`/`x2` on the strength of `{{InfoCard}}`
publishing them. Five stamp fields carry names of the same confidence with none
of the same backing, and a reader cannot tell them apart.

**The traps worth naming at dispatch.**

1. **Decision 22 cuts both ways here.** A minified or invented name is worse
   than an admitted gap -- so a name with no evidence goes back to `i7`, which
   is what the wiki writes anyway. But stripping a name a table *does* support
   loses real knowledge. Find the evidence before deciding either way.
2. **`i11` -> `upgrade_text` is almost certainly fine.** It holds text. Do not
   strip names to be tidy; the task is about what is *known*, not about how many
   survive.
3. **The file already says nobody knows.** `core/wiki/item.py` says four of the
   nine are unworked-out, in its own words, while the model names five. That
   contradiction is the finding, not a detail.
4. **Do not invent a second curve.** 83 explicitly declined to call
   `starting_cost` plus the two exponents one, because no function name sits
   among the nine. That decision stands.
5. **A name the project chose is not a question for the developer.** 83 found
   `CardSets` has a column *this project* called `scaling`; asking the game's
   developer about it would be asking them to explain our own word.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 85 - The names this project gave itself, and the stamp's nine
BRIEF: .claude/tasks/A85-the-names-this-project-gave-itself.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - models/item/specific/stamp_item.py -- the nine, and what it says about them.
   - core/wiki/item.py -- the comment saying nobody has worked out what four of
     them mean, while five carry names.
   - core/tools/reports/unnamed_columns.py -- it already names `StampData` and
     `PostOfficeUpgrade` together. That is your step-2 starting list, not
     something to rebuild.
   - models/card/card.py -- 79's worked example of a rename that had backing.
   - reports/questions-for-the-developer.md -- where a column nothing settles
     goes.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. Every claim in the brief is task A83's; re-take it.
   - The five names, and for each the three routes the brief lists: the game's
     own code reading that column, the wiki's calculator doing arithmetic on it,
     or a value that can only mean one thing across all 128 stamps.
   - **Read one stamp's thirteen values end to end** against its wiki page
     before theorising about any of them. Through `api.php`, never a browser --
     walking that wiki has taken this application down twice.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides this and expects a question round first.
   - **The five, one at a time: the evidence, or none.** Say for each whether it
     stays, and on what.
   - **How the answer is recorded beside the field**, so the next reader can
     tell a measured name from an inherited one. That is the durable half.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/foundations.md`, with reasoning.
   - Columns nothing settles -> `reports/questions-for-the-developer.md`, named
     with their section, and **only where the name is the game's**.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-85-<short-slug> ../wt-85 HEAD
         cd ../wt-85
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.
   - **A worktree checks out almost no `generated/`.** Verify against the main
     checkout's data and say how.

6. EXECUTE, to the standards you read in step 1.
   - **A name comes from the game or the wiki, never from what sounds right.**
   - **An admitted gap beats an invented name** -- and beats a kept one nothing
     backs.
   - **Do not strip a name that has backing.** This is not a tidying pass.
   - **No second curve.** 83 settled that.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **The five, each with its evidence or its absence**, and what happened.
   - **The sweep's result** -- how many other fields carry a name nothing backs,
     and what you did about them.
   - **How a measured name is now told from an inherited one**, shown on a field.
   - **`format` measured** -- a renamed field changes the export.
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A85-<slug>.md`, then commit and stop.
   - `bump: minor`. **`format:` measured** -- a rename moves the export, so say
     so from the comparison. **`renderer: false`.**
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push, and never upload.**
   - **Residue goes in `.claude/tasks/<slug>.md` with no number**, and you say so
     in your report. The architect numbers it at merge.

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. **Say which names you could not back and
kept anyway, if any** -- that list is the honest half.
```
