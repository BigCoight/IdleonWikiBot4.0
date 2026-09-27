# Dispatch prompt - Task A48

| | |
| --- | --- |
| **Task** | 48 - Readable by a person |
| **Brief** | [`.claude/tasks/A48-readable-by-a-person.md`](../../tasks/done/A48-readable-by-a-person.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready, and it runs LAST and ALONE.** No worktree, nothing else in flight -- see below. |

**Why it runs last and alone.** It cleans up whatever the other tasks wrote, so
running it early means passing over code not yet written -- 50 and 51 add a
store, a review view, a classifier and a check, all of which this task exists to
judge. **And its verification cannot survive company:** the check is not the
suite, which moves with the code, but that **the export comes out byte-identical**
against a tree kept from before. Any other task merging mid-flight moves that
baseline and the one guarantee this task rests on stops meaning anything.

**Why this model.** Splitting a function is mechanical; **knowing which functions
should not be split is not.** This project has already refused one split with a
written reason -- decision 106 on `run_update`: *"extracting the middle would
hide the one thing the module exists to show, to move a number."* A worker
optimising the metric will split exactly those, and the report will show every
number improving while the code gets harder to read. The brief names the standing
exceptions; recognising the unrecorded ones is the task.

**Why this effort.** 133 functions over 40 lines, 30 files over 400, 59 functions
nested four or more deep, and every change has to be proved behaviour-preserving.

**Why now.** The trend reversed and nobody noticed: **2.6% of functions were over
40 lines and it was recorded as the best the codebase had been; it is 6.4%.**
`simplify.py` went 337 -> **1,048** past a cap this project wrote down, and
`store/sprites.py:write_report` at **177 lines** is the longest function ever
measured here.

**The three risks worth naming at dispatch.**

1. **A refactor lies through its tests**, because they move with the code. The
   check is that **the export comes out byte-identical**, not that the suite is
   green.
2. **Splitting for the metric.** A helper called once, ten lines above its only
   caller, with no name of its own, has made things worse.
3. **Length is the wrong target for the worst offender.** `_route` is nested
   **12 deep** and is 32 lines -- it passes every length rule this project has.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 48 - Readable by a person
BRIEF: .claude/tasks/A48-readable-by-a-person.md

1. READ, then the source files your brief names.
   - .claude/standards/coding_style.md -- the rules, and the line count that
     shows they have not been checked against the codebase in a long time.
   - .claude/standards/architecture_patterns.md
   - .claude/context/decisions/foundations.md -- decisions 105 and 106, the
     exceptions and the reasoning that protects them. **106 is the argument
     against this task done badly; read it before you split anything.**
   - .claude/context/state/structural.md -- the trend table and the caps this
     drifted past.
   - That list is complete. `decisions_log.md` and `current_state.md` are indexes.
   - Measure before you believe anything.
   - Read narrowly: `grep -n` to locate, `sed -n` for the span. Whole files only
     when you will rewrite them.

2. MEASURE FIRST, and keep the baseline.
   - Re-measure: functions over 40 lines, files over 400, the longest ten, the
     deepest ten, parameter counts. The brief's table is from 4.45.2.
   - **Export the newest capture and keep the tree.** It is the only way to prove
     at the end that nothing moved. The suite is not that proof -- the tests move
     with the code.
   - **Read the ten longest before deciding anything about them.** For each, say
     whether it is hard to read or merely long. A list is not a problem.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides architecture and expects a question round first.
   - **Show every option; do not describe it.** Take **the three worst functions
     in this tree** and show each one split, in full, beside what it is now. A
     description of a refactoring style cannot be judged; a diff can.
   - Bring the list of functions you propose to **leave long, with the reason for
     each**. That list is as much the deliverable as the splits.
   - **Say which you would choose and why**, then let it be overruled.
   - Never default past a decision that is theirs.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/foundations.md`, with the reasoning.
     A function deliberately left long gets its reason **in the code beside it**,
     the way decision 106 sits on `run_update`.
   - Another worker live? Report decisions, do not number them.

5. WAIT FOR AN EMPTY TREE. **No worktree for this task** -- it must be the only
   thing in flight, so that the byte-identical export check means something.
   - Clear only when both print nothing, and **check again before step 7**:
         git status --porcelain
         git branch --list 'task-*' --no-merged main
   - Busy means **queued, not blocked**. Say what you wait for, then re-check:
         while [ -n "$(git status --porcelain)$(git branch --list 'task-*' --no-merged main)" ]; do sleep 60; done
   - Branch (safe to re-run). Never `git switch main` holding uncommitted work:
         git switch -c task-48-<short-slug> 2>/dev/null || git switch task-48-<short-slug>

6. EXECUTE, to the standards you read in step 1.
   - **The rule that governs this task: behaviour does not move.** Not a
     signature's meaning, not what anything raises, not what anything logs. A
     `Raises:` block that stops being true is a silent behaviour change.
   - **Depth before length.** 59 functions nest four or more deep and `_route` is
     twelve. Prefer an early return, a guard clause or a named predicate over
     another level of indentation. **A twelve-deep function cannot be held in a
     reader's head whatever its length.**
   - **A block with a comment saying what it does is usually a function wanting a
     name** -- and then the comment is the name and can go.
   - **Do not invent a layer.** A helper called once, ten lines above its only
     caller, with no name of its own, has made the file longer and the reader's
     job harder.
   - **Ten parameters is a shape, not a signature.** Two functions take ten. Ask
     what the group is.
   - **If the length is the clearest form, leave it and write down why.** That is
     a result. Decision 106 is the precedent and the wording to match.
   - **Do not touch the standing exceptions** -- `run_update`, `rewrite.py`,
     `evaluate.py`, `cli/archive.py`, `cli/diff.py` -- without arguing the
     recorded reason away first. **`simplify.py` and `store/sprites.py` are not
     on that list; they are drift.**
   - **Bring `standards/coding_style.md` up to date**, including its own line
     count. It describes a codebase a quarter this size.
   - **A commit per module**, reviewable on its own.
   - **Files in the tree that are not yours: leave them exactly alone.**

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **The export is byte-identical.** Export the newest capture again and diff
     against the tree you kept in step 2. **Paste the result.** Anything else
     means behaviour moved.
   - **The test count has not fallen.**
   - Re-measure and paste the brief's table, before and after.
   - **Every function still over 40 lines has a stated reason next to it.** List
     them.
   - Say which public names moved and how many call sites each.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row, any new questions.
   - The measurements go to `.claude/context/state/structural.md`, replacing the
     trend row they supersede rather than appending beside it.

9. FINISH: write `.claude/changes/A48-<slug>.md`, then commit, merge and release.
   - `bump: patch` -- a refactor whose exported output is byte-identical.
     **`format: false`**, and the byte-identical check proves it.
   - **Never edit `RELEASES.md`.** You declare a level; the architect's
     merge assigns the number.
   - Merge, then release. If `main` moved while you ran, **something else was in
     flight and your byte-identical check is void** -- say so and re-run it.
         git switch main && git merge --no-ff task-48-<short-slug>
         python -m idleonwikibot release
   - **Never push.** The architect pushes. **Never merge a red branch.**

Report what you left long and why, in the same detail as what you split. A file a
stranger can read top to bottom is the deliverable, not a smaller number.
```
