# Dispatch prompt - Task A75

| | |
| --- | --- |
| **Task** | 75 - A stale capture says so |
| **Brief** | [`.claude/tasks/A75-a-stale-capture-says-so.md`](../../tasks/done/A75-a-stale-capture-says-so.md) |
| **Model** | **Opus** |
| **Effort** | **S** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready, and it blocks the push.** `main` is red until this lands. Take a worktree -- but read the blind-spot note first. |

**Why this model.** Small, and one wrong turn in it is expensive. The obvious fix
is a compatibility path that reads the old shape, and the brief refuses it: that
would make 46 captures permanently readable in a form nothing else understands,
and every future change to the section would have to keep them working. The right
fix is smaller and less satisfying -- say the capture is stale and name the
command -- and it needs someone who will not improve on it.

**Why S.** A refusal, a parametrisation, and the wording already exists in three
places.

**Why now.** `main` has 61 and 73 merged, 54 tests failing, and 7 commits that
cannot be pushed until it is green.

**The blind spot that made this task necessary.** 61's suite was green in its own
worktree -- 36 tests, 9 seconds -- and the same files on `main` are 64 tests in
32 seconds, because **a worktree checks out almost no `generated/sections/`**.
Every test that parametrises over captures had nothing to parametrise over.
**Verify this task on `main`'s data, not your worktree's**, or you will repeat
exactly the failure you are fixing. Say in your report how you did that.

**The traps worth naming at dispatch.**

1. **Do not write a compatibility reader.** The maintainer's policy is that a
   capture is brought current when it is needed. The answer to an old shape is
   *re-derive that one*, not *interpret it forever*.
2. **Do not bulk re-derive.** All 46 could be, and the maintainer has said not
   to. One at a time, on demand.
3. **A null is the bug, not the test.** `display_name=None` and `'k'` for
   `GrassMaps` are wrong answers dressed as missing ones. Making the test pass
   without fixing that leaves the nulls reaching the export.
4. **Do not weaken what a current capture asserts.** The parametrisation should
   skip a stale capture, not soften the assertion for every capture.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 75 - A stale capture says so
BRIEF: .claude/tasks/A75-a-stale-capture-says-so.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - .claude/context/decisions/archive.md -- what a capture is and why an
     archived artefact is never rewritten.
   - core/store/archive.py:147 and core/store/rederive.py:312 -- the wording of
     a refusal, which is settled and which you match rather than invent.
   - repos/misc/asset_repo.py -- the reader returning nulls today.
   - tests/test_export.py::TestRegistry -- the parametrisation.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST, AND DO IT ON MAIN'S DATA.
   - 51 captures, 5 at the current format, 46 older; 54 failing tests, 46 in
     test_export.py and 8 in test_asset_repo.py.
   - **Your worktree will not reproduce these failures.** It checks out almost
     no generated/sections/, so the capture-parametrised tests collect almost
     nothing. Run them against the main checkout's data before and after, and
     say how.
   - Establish whether `formatVersion` on the index entry is enough to tell a
     stale section from a current one, or whether the section itself has to say.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides this and expects a question round first.
   - Bring the refusal's exact wording for one capture, matched to the existing
     three, and say which command it names.
   - Bring how the parametrisation skips -- and what it still asserts for a
     current capture, unchanged.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decision -> `.claude/context/decisions/archive.md`, with the reasoning,
     including **why there is no compatibility reader**.
   - The worktree blind spot goes somewhere a future worker meets it. It has now
     misled two readings of the suite.
   - `../wt-70` is someone else's tree and is live. Leave it alone.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-75-<short-slug> ../wt-75 HEAD
         cd ../wt-75
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.

6. EXECUTE, to the standards you read in step 1.
   - **A stale section raises, naming the capture, the section and the command.**
     No null, no guess, no second reader.
   - **Nothing is bulk re-derived.**
   - A current capture asserts exactly what it did before.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **Green with the 46 stale captures present and untouched** -- and say
     whether you ran that in the worktree or against main's data. The worktree's
     answer alone does not count.
   - **The refusal, pasted**, for one stale capture.
   - **No reader returns a null where the shape is wrong.** How you checked.
   - **Re-derive one stale capture: it passes, the other 45 stay stale.** Paste
     before and after.
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A75-<slug>.md`, then commit and stop.
   - `bump: patch`. **`format: false`, `renderer: false`** -- this changes what
     happens when a section cannot be read, not what any section holds. Measure
     rather than assuming.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push.** **Never merge a red branch.**

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know -- including how you verified against main's
data rather than your worktree's.
```
