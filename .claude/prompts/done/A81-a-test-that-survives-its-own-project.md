# Dispatch prompt - Task A81

| | |
| --- | --- |
| **Task** | 81 - A test that survives its own project |
| **Brief** | [`.claude/tasks/A81-a-test-that-survives-its-own-project.md`](../../tasks/done/A81-a-test-that-survives-its-own-project.md) |
| **Model** | **Opus** |
| **Effort** | **M** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. **This unblocks `main`**, which is red on exactly the case it fixes. |

**Why this model.** The easy version of this task is the wrong one. Making the
test stop failing takes ten minutes and throws away a guard that caught a field
holding an empty string in all 27 rows for as long as nobody looked. The work is
separating "this project renamed something" from "a field quietly changed
meaning" -- and only the first may stop being a failure.

**Why M.** One test, one loader, one detector that already does most of the job,
and a 185-entry file to decide the fate of.

**Why now.** `main` has been red for two sessions and 58 commits are held behind
it. The red is Task A70's renames, which is precisely the case this fixes -- so
the fix and the unblocking are the same work.

**The traps worth naming at dispatch.**

1. **Do not make the guard weaker.** The acceptance is not a green suite. It is a
   green suite *that still goes red* when a field keeps its name and changes what
   it holds. Show that second half working or the task has not been done.
2. **The fork is a moving target and is older than us.** Its newest file is dated
   2026-08-27 and it is built from a different build of the game. A value that
   differs may be one we changed or one the game changed. Do not assume ours is
   wrong, and do not assume theirs is.
3. **Do not fix Task A70's data.** `CompanionRepo` and `GemShopRepo` are your
   worked examples, not your scope. If the test still needs a reason written for
   one of them afterwards, say so and leave it.
4. **`costIncrement` is 0 in 68 of our 109 GemShop rows.** Answer whether that is
   correct; do not fix it here. The point is that the test currently buries it.
5. **A count is not a cause.** `section` differing in 125 of 125 rows is one
   misalignment, not 125 findings. Decision 24.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 81 - A test that survives its own project
BRIEF: .claude/tasks/A81-a-test-that-survives-its-own-project.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - core/tools/port/ts_values.py:1-40 -- the three questions it asks of every
     field, in order, and the two documented ways of getting value-matching
     wrong. Both are load-bearing.
   - core/tools/port/declared_differences.py -- how an entry is loaded and what
     makes one refused.
   - tests/test_export_differences.py -- the guard, and why it skips rather
     than fails on a machine without the fork.
   - overrides/names/export_differences.toml, header first -- it argues for the
     current design, including why a stale reason is treated as a failure. You
     have to answer that argument, not ignore it.
   - reports/typescript-against-3.0.md -- the stamp naming which two trees were
     compared, and how old the fork's is.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. Every number in the brief is the architect's; re-take them.
   - The 185 entries, and how many are cross-references rather than facts.
   - **Run the failing test and read its full output before theorising.**
   - The nine commits that touched the file, and what each was doing. Six are
     one task; that pattern is the argument for this work.
   - GemShopRepo: the row counts on both sides and what the join does with the
     difference.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides this and expects a question round first.
   - **What replaces a name-keyed declaration**, shown on Task A70's three
     renames as a worked example rather than described.
   - **What happens to a stale entry**, with the file header's argument
     answered.
   - **Whether the 52 cross-references collapse**, and what is lost if they do.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/foundations.md`, with reasoning.
   - Another worker live? Report decisions, do not number them.
   - `../wt-70` is someone else's tree. Leave it alone.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-81-<short-slug> ../wt-81 HEAD
         cd ../wt-81
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.
   - **A worktree checks out almost no `generated/`**, and this test skips
     when its two trees are absent -- so a green worktree here proves nothing
     on its own. Run it against the main checkout's export and say how.

6. EXECUTE, to the standards you read in step 1.
   - **The guard must still catch a field that keeps its name and changes what
     it holds.** That is what it is for.
   - **Renaming a field must stop costing an edit to the file.**
   - **Misalignment is reported once**, with the row counts.
   - **Do not fix CompanionRepo or GemShopRepo data.** They are examples.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **`main` green without a prose reason written for Task A70's renames.**
   - **A fixture test that a rename with intact values does not go red.**
   - **A fixture test that a same-name value change still does go red.**
   - **GemShopRepo reported as misalignment**, with both row counts.
   - **The entry count before and after**, and what went.
   - **Your answer on `costIncrement`**, correct or a quiet read failure.
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A81-<slug>.md`, then commit and stop.
   - `bump: patch` unless you changed what the export emits, which you should
     not have. **`format: false`** -- this is a guard, not an artefact; say so
     from the comparison. **`renderer: false`.**
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push, and never upload.**

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. **Show the guard still failing on a real
value change** -- that half is the whole reason this is not a ten-minute task.
```
