# Dispatch prompt - Task A61

| | |
| --- | --- |
| **Task** | 61 - The resource table, read properly |
| **Brief** | [`.claude/tasks/A61-the-resource-table-read-properly.md`](../../tasks/done/A61-the-resource-table-read-properly.md) |
| **Model** | **Opus** |
| **Effort** | **M** (S under an hour, M a session, L more than one session) |
| **Status** | **Blocked on Task A60 merging.** Everything it reads the format with is on that branch. |

**Why this model.** The reading is easy and the consequences are not. This
changes names that are already in 51 archived captures, and the failure mode is
the one this project has been caught by before: **a real monster's name on
another monster's picture**, which nothing fails on and only the pictures show.
`extract/resources.py:_animations` carries the account of the last time, written
by somebody who had just been caught -- 58 of 219 named sheets wrong, the Gold
Champion Troll shipped as an Armadillo. A worker who reads that docstring and
then re-cuts 130 animations without looking at them has repeated it.

**Why M.** The layout is already read and already tested; this is one reader
replacing another, plus an export diff and a look at the sheets. It is the
downstream accounting that takes the session, not the parse.

**Why now.** Task A60 measured the disagreement and deliberately did not act on
it -- the maintainer's call, made before the numbers existed and confirmed
after. Two readers of one file is a state to leave on purpose or not at all, and
leaving it means the next person to touch either has to learn why.

**The traps worth naming at dispatch.**

1. **The ordinal and the id agree today wherever both can be computed.** That is
   why nothing has visibly gone wrong, and it is not evidence that the ordinal is
   right. They part company only where a sheet file exists with no animation
   behind it -- 5 on sprite 2, 1 on sprite 673. Check what those six files are
   before deciding what to do about them.
2. **A changed name needs a reason, one at a time.** 140 names change. "The
   declaration says so" is the reason for all of them and is still not a licence
   to ship 140 unread: the older reader is right 551 times, so the new one
   agreeing with it is the check, and each of the 140 is a place they disagree.
3. **`format` will be true.** Measure it anyway, and put the before-and-after
   key diff in the change fragment. An old capture keeps the old names, and a
   changelog spanning the boundary will read our correction as the game's.
4. **`aligned` exists to stop a shifted list.** If it goes, say what now stops
   one. "The ids cannot shift" is an answer -- write it down as one.
5. Look at the pictures. Not all 855; the ones whose position moved.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 61 - The resource table, read properly
BRIEF: .claude/tasks/A61-the-resource-table-read-properly.md

One reader replaces another, and the work is the accounting downstream.

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - .claude/context/decisions/foundations.md -- decisions 22 and 24.
   - .claude/context/decisions/archive.md -- the section on what else is
     decoded out of a capture, which is why there are two readers and what
     was measured about them.
   - core/extract/mbs_types.py and core/extract/mbs.py -- the declared layout.
   - core/extract/mbs_resources.py -- the reader that already uses it.
   - core/extract/resources.py -- the one being replaced, AND the docstring on
     `_animations`, which is the account of the failure this repeats if it is
     done carelessly.
   - repos/misc/asset_repo.py:_sheet_animations -- the ordinal.
   - core/store/sprites.py -- what is cut off the names.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. **Every number in the brief is Task A60's. Re-take them.**
   - 551 of 691 names agree, 63 of 63 sprites differ, 675 animations against
     855, 534 positions vouched for, ids equal file numbers on 61 of 63.
   - **Find the six sheet files that have no animation behind them** and say
     what they are. They are the only place the ordinal and the id disagree.
   - Decompress from the archive, never from a live install, and never into
     the repository.

3. ASK BEFORE WRITING CODE.
   - One reader or two, and if one, which module keeps the name.
   - What replaces `aligned`, or why nothing needs to.
   - Bring the six orphan files and say what you would do with them.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/archive.md`, with the reasoning.
   - What the data cannot settle -> `reports/questions-for-the-developer.md`.

5. TAKE A WORKTREE (decision 190):
         git worktree add -b task-61-<short-slug> ../wt-61 HEAD
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.

6. EXECUTE, to the standards you read in step 1.
   - **Every changed name is accounted for**: which record, what it was, what
     it is, and why the new one is right.
   - **Look at the sheets whose position moved.** A name on the wrong picture
     is the failure this task exists around, and it is invisible to the tests.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - The export diffed before and after, **by key**, with every difference
     named.
   - The 130 animations that get their position back, counted, and a sample
     of the pictures looked at rather than assumed.
   - Which `overrides/sprites/sprite_sheets.toml` entries are now redundant.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only.

9. FINISH: write `.claude/changes/A61-<slug>.md`, then commit and stop.
   - Declare `bump:` yourself. **`format:`** will be true; measure it anyway.
     **`renderer:`** is measured, not judged.
   - **Never edit `RELEASES.md`.**
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push.** **Never merge a red branch.**

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. **List every name that changed and could
not be explained** -- if there are none, say so; that list is the deliverable.
```
