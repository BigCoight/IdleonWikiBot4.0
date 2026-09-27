# Dispatch prompt - Task A100

| | |
| --- | --- |
| **Task** | 100 - A run says what it actually has |
| **Brief** | [`.claude/tasks/A100-a-run-says-what-it-actually-has.md`](../../tasks/done/A100-a-run-says-what-it-actually-has.md) |
| **Model** | **Sonnet** |
| **Effort** | **S** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. **Absorbs tasks A87 and A95.** |

**Why this model.** Both fixes are known and small -- carry a value the writer
already computes, and check a directory's contents rather than its existence.
The one judgement is shared between them and is named in the brief.

**Why S.** Two files, two tests, and one decision answered once.

**Why now.** Both fired on 1.21 and both will fire on every patch from here.

**The traps worth naming at dispatch.**

1. **Nothing on disk was wrong in fault one.** 1.21's capture, export and all 24
   pages are correct. Do not re-run the capture or touch the writer -- the
   report is the bug.
2. **Do not remove the skip in fault two.** A checkout without a capture must
   still stop checking rather than turn red. That is task A77's rule and it is
   right; what is wrong is that "present" is decided by a directory existing.
3. **Do not paper over fault one with a `try`.** The root is known and computed
   two files away. Catching the exception keeps the guess and hides the next one.
4. **Both bugs survived because no test had the shape.** No test had pages in
   two categories; no test had a half-extracted build. The fixtures are as much
   the deliverable as the fixes.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 100 - A run says what it actually has
BRIEF: .claude/tasks/A100-a-run-says-what-it-actually-has.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - **.claude/tasks/done/A87-a-run-reports-the-tree-it-wrote.md** and
     **.claude/tasks/done/A95-a-half-extracted-build-reads-as-present.md**.
   - core/cli/update.py:120-141 -- the reporter and the line that guesses.
   - core/store/update.py:56 `UpdateResult`, :231 `_wiki_pages` -- which
     computes the root and throws it away.
   - core/wiki/trees.py -- `folder_of` and `Tree`, from task A78.
   - tests/conftest.py -- `look_up`, and the `NOT_EXTRACTED` wording task A91
     used so a skip names its build.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST.
   - **Reproduce both.** `generated/exported/1.21/wikitext/changes/` has the
     pages across 8 categories for the first; make a half-extracted sections
     directory for the second.
   - Why every existing test passed: how many categories each one's pages span,
     and whether any test has ever seen a partial build.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides this and expects a question round first.
   - **What a run says when it is partly done** -- answered once, for a command
     that wrote everything and failed to report, and for a build that is partly
     extracted. Does a reporting failure exit non-zero?
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWER.
   - Decision -> `.claude/context/decisions/foundations.md`, with the reasoning.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-100-<short-slug> ../wt-100 HEAD
         cd ../wt-100
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.
   - **Write only inside your own worktree.**
   - **A worktree checks out almost no `generated/`**, which is the second bug's
     own subject matter. Verify against the main checkout and say how.

6. EXECUTE, to the standards you read in step 1.
   - **The root comes from the writer.** `UpdateResult` carries it.
   - **No `try` around the guess** -- remove the guess.
   - **The skip stays a skip**, and now says which build and what was missing.
   - **Do not touch 1.21's capture or export.**
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **The 24 pages across 8 categories listed**, pasted.
   - **A half-extracted build skipping**, naming the build and what was missing.
   - **A test of each shape** -- pages in more than one category, and a partial
     build -- each failing before your change and passing after.
   - **The exit-code decision**, shown either way.
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A100-<slug>.md`, then commit and stop.
   - `bump: patch`. **`format: false`, `renderer: false`** -- this changes what
     a command prints and what a test does, nothing written.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push, and never upload.**
   - **Residue goes in `.claude/tasks/<slug>.md` with no number**, and you say so
     in your report. The architect numbers it at merge.

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know.
```
