# Dispatch prompt - Task A82

| | |
| --- | --- |
| **Task** | 82 - Release writes its message to a file |
| **Brief** | [`.claude/tasks/A82-release-writes-its-message-to-a-file.md`](../../tasks/done/A82-release-writes-its-message-to-a-file.md) |
| **Model** | **Sonnet** |
| **Effort** | **S** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. |

**Why this model.** The fix is a known one-liner. The judgement in it is small
and named in the brief: what a release should leave behind when its commit
fails.

**Why S.** One file, one call, and a test that needs a long fixture.

**Why now.** It fired for the first time on 4.61.0 and left the release
half-applied. Notes are getting longer, not shorter.

**The traps worth naming at dispatch.**

1. **Do not mock `subprocess` to prove this.** The bug is that the real Windows
   process-creation call refuses the arguments. A test that patches the call
   away tests the patch.
2. **`RELEASES.md`'s content is not yours to change.** 4.61.0's entry is correct
   and was written before the failure. Only the way the commit is made changes.
3. **The half-applied state is the fault worth fixing**, more than the crash.
   Three files were written and none committed, and nothing said so.
4. **Decision 95 is untouched.** A worker declares a level; the number is
   assigned on `main`. This is about how the commit is made.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 82 - Release writes its message to a file
BRIEF: .claude/tasks/A82-release-writes-its-message-to-a-file.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - core/store/release.py -- the whole command. `:433-436` is the commit.
   - .claude/changes/README.md -- the fragment format.
   - RELEASES.md, the 4.61.0 entry -- what a long one looks like.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST.
   - **Reproduce it.** A fragment the size of 79's, through the real command,
     failing the way it failed. If you cannot reproduce it you cannot show you
     fixed it.
   - What the tree looks like after the failure: which files are written, which
     are staged, and what a second `release` run would then do.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides this and expects a question round first.
   - **What a release leaves behind when its commit fails** -- one recoverable
     step, or a failure that says what it wrote. Say which you would choose.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decision -> `.claude/context/decisions/foundations.md`, with the reasoning.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-82-<short-slug> ../wt-82 HEAD
         cd ../wt-82
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.

6. EXECUTE, to the standards you read in step 1.
   - **The message goes to a file or to stdin, never argv.**
   - **`RELEASES.md`'s content does not change.**
   - **Do not run `release` on `main`.** It is the architect's, after a merge.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **A 733-line fragment commits**, exercised through the real call.
   - **The commit's bytes are unchanged** against one made the old way with a
     short fragment -- subject, blank line, body.
   - **The failure path shown**, and what it leaves behind.
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A82-<slug>.md`, then commit and stop.
   - `bump: patch`. **`format: false`** -- this touches no model and no exported
     artefact. **`renderer: false`.**
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push, and never upload.**

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know.
```
