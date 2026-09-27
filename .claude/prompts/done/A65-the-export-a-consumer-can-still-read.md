# Dispatch prompt - Task A65

| | |
| --- | --- |
| **Task** | 65 - The export a consumer can still read |
| **Brief** | [`.claude/tasks/A65-the-export-a-consumer-can-still-read.md`](../../tasks/done/A65-the-export-a-consumer-can-still-read.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Absorbs Task A64.** Ready. Overlaps Task A64, which is unmerged and whose report is the wrong vintage; see below. |

**Why this model.** The failure mode is a value that is plausible and wrong. 78
fields keep their name and change meaning, and every one of them compiles, tests
green, and renders something. `BuildingRepo.bonus` is an empty string in 27 of
27 rows and nothing anywhere noticed. A worker who fixes the ones the brief
lists and does not go looking for the ones it does not has done the visible half.
This also touches the component model, whose docstring argues *against* the
change being asked for -- reading that argument, costing both sides and bringing
it back rather than picking one is the judgement the task turns on.

**Why L.** Four phases, and three of them are wide rather than deep: 78 fields
one at a time, 103 more re-sorted into renames and losses, 44 repositories built
or accounted for. The measurement and the text type are a session between them.
Nothing here is hard; there is a great deal of it, and the accounting is the
deliverable.

**Why now.** The consumer exists, reads 3.0's shape today, and the maintainer has
said plainly it is unfair to make them drop everything for our style. Every
release we ship widens the gap, and the archived captures make it harder to tell
our changes from the game's afterwards.

**The traps worth naming at dispatch.**

1. **The wrong 3.0.** `../IdleonWikiBot3.0` is April 2025 and 114 repositories;
   `../IdleonWikiBot3.0-master` is August 2026 and 159, which is the vintage the
   consumer actually vendors. Task A64's report used the older one and reports 202
   interfaces where the answer is 255. Measure against master or measure nothing.
2. **Pairing rows by position.** Repositories keyed by name -- `new
   ItemBase("Copper", ...)` -- need not be emitted in the same order on both
   sides. Zip them and every field of every row reads as changed. Joining by key
   moved the counts from 98 changed and 119 gone to 78 and 103; the 20 that
   vanished were never differences.
3. **A column of zeroes matches every other column of zeroes.** Value-matching
   proposed `x1 -> x3` and `bronzeNode -> x7` on columns with one or two distinct
   values. Decision 24. Reject them, count them, and say the count -- some real
   renames are in there, and they are why part of the "gone" list is wrong.
4. **The component question is not "seven models or one".** Ours already carries
   the information; what it lost is the *behaviour* -- 3.0's `MealComponent`
   looked the meal up in `MealRepo` and rendered its name, and ours renders
   `Meal 0`. Ask whether a `render` that resolves through the right repository
   satisfies the requirement, and what splitting would cost `leaf`, `match_on`
   and the changelog. Bring both options costed.
5. **Two of the "text" differences are a different source field**, not a
   formatting pass: `"Big Muscle"` against `"BIG MUSCLE"`, and `"Natural Talent
   製 (Tap for Info)"` against `"Natural Talent"`. Find where each is read from
   before folding them into the raw/formatted type, or the type will be built
   around a difference it does not explain.
6. **Fix the class, not the instance.** `baseShinyRate` is a fraction that became
   a percentage. It was found by eye. Go looking for the others.
7. **Task A64 is absorbed by this task and its work is yours to carry forward.**
   It is committed on `task-64-typescript-against-3-0` as `d4836dd` and is **not
   on main**: `core/tools/port/ts_changelog.py`, `tests/test_ts_changelog.py`, a
   `reports/README.md` row and the report. Six tests pass. Start from that
   branch. The tool is right and is pointed at the wrong tree -- and it does not
   stamp which checkout it read, which is why a wrong report read as a right one.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 65 - The export a consumer can still read
BRIEF: .claude/tasks/A65-the-export-a-consumer-can-still-read.md

Our only outside consumer reads 3.0's shape. Renames are fine and stay. The
78 fields that kept their name and changed meaning are not fine.

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - .claude/standards/architecture_patterns.md
   - .claude/context/decisions/foundations.md -- decisions 22, 24, 90.
   - .claude/context/decisions/port.md -- what the export is for.
   - ../idleon-efficiency-main -- the consumer. data/domain/ is the vendored
     3.0 export it reads; everything else is its own code.
   - ../IdleonWikiBot3.0-master/definitions/component/ -- the seven classes,
     ComponentFactory, and why each one renders itself.
   - ../IdleonWikiBot3.0-master/definitions/master/IdleonModel.py -- how 3.0
     generates TypeScript from pydantic.
   - idleonwikibot/models/common/component.py -- our collapse of it, AND the
     docstring arguing for it, which this task may be overturning.
   - idleonwikibot/core/tools/port/ -- where the tool goes.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. **Every number in the brief is a scoping pass's. Re-take
   them.**
   - Against ../IdleonWikiBot3.0-master, NOT ../IdleonWikiBot3.0. The older
     checkout is 17 months stale and every count from it is wrong.
   - Join rows by the key each is declared with, not by position.
   - Reject value-matches on columns with too few distinct values, and count
     what you rejected. That count is the edge of the measurement; report it.
   - 117 shared repos, 44 only theirs, 131 renames, 78 changed, 103 gone,
     46 interface names, 15 lost labels.

3. ASK BEFORE WRITING CODE.
   - The component model: resolve through repositories, or split into seven?
     Cost both, including what splitting does to leaf/match_on and the
     changelog. Say which you would choose and why, then let it be overruled.
   - Which of the 103 are renames and which are real losses.
   - What the raw/formatted text type is called and how it crosses to
     TypeScript.
   - Bring the two "different source field" strings and say what you found.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/port.md`, with the reasoning.
   - What the data cannot settle -> `reports/questions-for-the-developer.md`,
     each one named with its section. Nothing ships still called `x5`.

5. TAKE A WORKTREE (decision 190):
         git worktree add -b task-65-<short-slug> ../wt-65 HEAD
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.
   - Branch from Task A64's work rather than from `main`, since this absorbs it:
         git worktree add -b task-65-<short-slug> ../wt-65 task-64-typescript-against-3-0
     If you branch from HEAD instead, say so and cherry-pick `d4836dd`.
   - `../wt-63` is someone else's tree. Leave it alone. `../wt-64` is finished
     and its branch is yours; do not work inside that worktree either.

6. EXECUTE, to the standards you read in step 1.
   - **Every one of the 78 accounted for individually**: repository, field,
     what changed, and either the fix or a stated reason ours is right.
   - Nothing is written into `archive/`.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - The export diffed before and after, **by key**, every difference named.
   - A test that fails when a shared field diverges without a declared rename.
     Show it failing on a deliberate divergence, then passing.
   - BuildingRepo.bonus populated in 27 of 27; baseShinyRate a fraction.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only.

9. FINISH: write `.claude/changes/A65-<slug>.md`, then commit and stop.
   - Declare `bump:` yourself. **`format:`** will be true; measure it anyway.
     **`renderer:`** is measured, not judged.
   - **Never edit `RELEASES.md`.**
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push.** **Never merge a red branch.**

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. **List every value that changed and could
not be explained** -- if there are none, say so; that list is the deliverable.
```
