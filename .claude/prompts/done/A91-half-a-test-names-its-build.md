# Dispatch prompt - Task A91

| | |
| --- | --- |
| **Task** | 91 - Half a test names its build |
| **Brief** | [`.claude/tasks/A91-half-a-test-names-its-build.md`](../../tasks/done/A91-half-a-test-names-its-build.md) |
| **Model** | **Sonnet** |
| **Effort** | **S** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready. `main` is red on this.** Take a worktree. |

**Why this model.** The failing assert is five minutes. The sweep for other
tests of the same shape is the part worth doing carefully, and it is grep and
judgement rather than design.

**Why S.** One test, two lines, and a look across the suite.

**Why now.** `main` is red and a release is waiting behind it.

**The traps worth naming at dispatch.**

1. **Nothing is wrong with the export.** `Wavey_Wayne` is 1.21's new NPC, with a
   sprite and dialogue, both extracted correctly. Do not go looking for a data
   fault.
2. **Do not fix it by loosening the assert.** `assert len(unmatched) <= 1` is
   there because `questDisp` is the one animation that is not an NPC. Raising it
   to 2 would make the test pass and stop it catching anything.
3. **Task A77 did not miss this by being careless.** It swept 170 tests that
   named *no* build. This one names a build in one of its two halves, which is
   the harder shape to find -- and the reason the sweep in step 2 is the real
   deliverable.
4. **A worktree checks out almost no `generated/`**, and this test reads
   `SECTIONS_ROOT` and a pak. It will skip rather than fail there. Verify
   against the main checkout and say how.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 91 - Half a test names its build
BRIEF: .claude/tasks/A91-half-a-test-names-its-build.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - tests/test_npcs.py -- all of it. :88 is the pinned half, :100 the following
     half, :96 the assertion, and the comment above it says what the test is
     protecting.
   - .claude/tasks/done/A77-a-test-names-its-build.md and its change note -- what
     the earlier sweep covered and how it decided a test names its build.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST.
   - **Reproduce the failure** against 1.21, and confirm 1.20d's sprite sheet
     does not carry `Wavey_Wayne` while 1.21's does.
   - **Sweep the suite** for any other test with one side pinned to a build name
     and another side following the newest capture. That is the deliverable.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides this and expects a question round first.
   - **Which build both halves should read** -- the newest capture, or a named
     one -- and what each costs on the next patch day.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWER.
   - Decision -> `.claude/context/decisions/foundations.md`, with the reasoning.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-91-<short-slug> ../wt-91 HEAD
         cd ../wt-91
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.
   - **Write only inside your own worktree.**

6. EXECUTE, to the standards you read in step 1.
   - **Both halves read the same build.**
   - **The assertion is not loosened.** `questDisp` stays the one exception.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **The test passing against 1.21**, run against the main checkout's data.
   - **The test still failing when it should** -- give it a name no dialogue
     table has, and show it go red.
   - **The sweep's result**: other tests of the same shape, or none.
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A91-<slug>.md`, then commit and stop.
   - `bump: patch`. **`format: false`, `renderer: false`** -- a test, nothing
     exported.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push, and never upload.**
   - **Residue goes in `.claude/tasks/<slug>.md` with no number**, and you say so
     in your report. The architect numbers it at merge.

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know.
```
