# Dispatch prompt - Task A80

| | |
| --- | --- |
| **Task** | 80 - The sources repo says w7b9 |
| **Brief** | [`.claude/tasks/A80-the-sources-repo-says-w7b9.md`](../../tasks/done/A80-the-sources-repo-says-w7b9.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. **Disjoint from 79**, which must not hide what this fixes. |

**Why this model.** Almost none of this is a fix. 5,749 nameless sources split
into two piles and the split is the whole finding; 963 repeated pairs are partly
real and partly double-counted, and deleting the wrong half loses drop rates
nobody would notice were gone. Six named routes each need their own answer.

**Why L.** 6,775 sources across nine origins, and a naming question per origin.

**Why now.** These rows reach a public page. The maintainer has just read one.

**The traps worth naming at dispatch.**

1. **An admitted gap beats an invented name.** Decision 22. If a route cannot
   name its source, it says so and is counted; it does not guess from a
   plausible-looking table.
2. **A count is not a cause.** Decision 24, which has produced a wrong answer in
   this project twice. Two sources sharing `(kind, reference)` may be one fact
   read twice or two real rates -- classify before deleting.
3. **`origin` must survive on every source.** It is the field that makes a wrong
   source traceable to the route that wrote it. Task A79 may stop *printing* it;
   nothing stops recording it.
4. **This one changes the export**, unlike 79. Measure the format impact.
5. **`custom_sources.toml` is 305 rows somebody wrote by hand.** They are not
   yours to overwrite from a derivation without saying so.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 80 - The sources repo says w7b9
BRIEF: .claude/tasks/A80-the-sources-repo-says-w7b9.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - models/item/source.py -- every field's docstring says what it is for.
   - repos/item/source_repo.py -- the routes that build them.
   - models/enums/asset_kind.py -- `NamedBy`, this project's worked example of
     recording how a name was arrived at rather than only the name.
   - overrides/tables/custom_sources.toml -- the 305 written by hand.
   - reports/repo-overlap.md -- Task A68's sweep of which repository carries
     which field. It is an input, not something to redo.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. Every number in the brief is the architect's; re-take them.
   - Empty `name`, empty `page`, per origin -- the per-origin split is the
     finding, not the total.
   - The identical duplicates, and what produced each group.
   - The `scripts.` references: how many distinct handlers, and whether any of
     them is nameable at all.
   - **Read one item's full source list beside what the wiki says about that
     item**, before theorising about classes of fault. Through `api.php`, never
     a browser -- walking that wiki has taken this application down twice.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides this and expects a question round first.
   - **The nameless split**: which groups you can resolve, by what route, and
     which you propose to leave admitted. This is the half that needs agreeing.
   - **What a `Code` source should say** when the handler is all there is.
   - **Whether `page` belongs on every source** or on the few that are one link.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/foundations.md`, with reasoning.
   - Measurements -> `.claude/context/state/`.
   - Another worker live? Report decisions, do not number them.
   - `../wt-70` is someone else's tree. Leave it alone.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-80-<short-slug> ../wt-80 HEAD
         cd ../wt-80
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.
   - **A worktree checks out almost no `generated/`.** Verify against the main
     checkout's data and say how.

6. EXECUTE, to the standards you read in step 1.
   - **Resolve what a table settles; admit the rest.** Never guess a name.
   - **Classify before deleting.** A repeated pair may be two real rates.
   - **Every source keeps its `origin`.**
   - **The hand-written 305 are not overwritten silently.**
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **The nameless count before and after, split by origin**, with what each
     remaining group is waiting on.
   - **The duplicates gone, and what produced them.**
   - **The repeated pairs classified**, with the count in each class.
   - **`scripts.` references: the count now, and the reason for any that stay.**
   - A test per route that `origin` is still recorded.
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A80-<slug>.md`, then commit and stop.
   - `bump: minor`. **`format:` measured** -- the exported sources change shape
     or content, so measure it rather than assuming. **`renderer: false`.**
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push, and never upload.**

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. **Say what you could not name and why** --
that list is the honest half of this and it is worth more than the count you
fixed.
```
