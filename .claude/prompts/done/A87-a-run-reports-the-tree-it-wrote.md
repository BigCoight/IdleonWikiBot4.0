# Dispatch prompt - Task A87

| | |
| --- | --- |
| **Task** | 87 - A run reports the tree it wrote |
| **Brief** | [`.claude/tasks/A87-a-run-reports-the-tree-it-wrote.md`](../../tasks/done/A87-a-run-reports-the-tree-it-wrote.md) |
| **Model** | **Sonnet** |
| **Effort** | **S** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. Found capturing 1.21. |

**Why this model.** The fix is to use a value the writer already computes. The
one judgement -- whether a reporting failure after a good capture should exit
non-zero -- is named in the brief and is a sentence.

**Why S.** One line wrong, one field to carry, one test that needs two
categories.

**Why now.** It fired on the first patch wide enough to reach two categories,
which is most of them. Every future capture hits it.

**The traps worth naming at dispatch.**

1. **Nothing on disk is wrong.** 1.21's capture, export and all 24 pages are
   correct. This is a reporting bug after the work succeeded -- do not
   "fix" the writer or re-run the capture.
2. **Do not paper over it with a `try`.** The root is known; the reporter should
   be given it. Catching the exception would keep the guess and hide the next
   one.
3. **The exit code said 0.** A traceback reached the terminal and the command
   claimed success. That is the half worth thinking about, and Task A82 has just
   made the same argument about `release`.
4. **`folder_of(..., Tree.CHANGES)` is task A78's**, and it is the answer. Do not
   rebuild the path by hand from `exported_root` and a label.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 87 - A run reports the tree it wrote
BRIEF: .claude/tasks/A87-a-run-reports-the-tree-it-wrote.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - core/cli/update.py:120-141 -- the reporter, and the line that guesses.
   - core/store/update.py:56 `UpdateResult`, and :231 `_wiki_pages`, which
     computes the root and does not keep it.
   - core/wiki/trees.py -- `folder_of` and `Tree`, from task A78.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST.
   - **Reproduce it.** `generated/exported/1.21/wikitext/changes/` holds the 24
     pages across 8 categories that broke it. If you cannot make it fail you
     cannot show you fixed it.
   - Why every existing test passed: how many categories each one's pages span.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides this and expects a question round first.
   - **Whether a reporting failure after a good capture exits non-zero.**
     Everything on disk was correct and the command returned 0 while printing a
     traceback. Say which you would choose.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWER.
   - Decision -> `.claude/context/decisions/foundations.md`, with the reasoning.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-87-<short-slug> ../wt-87 HEAD
         cd ../wt-87
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.
   - **A worktree checks out almost no `generated/`**, and this bug's fixture
     lives there. Verify against the main checkout and say how.

6. EXECUTE, to the standards you read in step 1.
   - **The root comes from the writer.** `UpdateResult` carries it.
   - **No `try` around the guess.** Remove the guess.
   - **Do not touch the capture or the export.** They are correct.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **The 24 pages across 8 categories listed**, pasted.
   - **A test whose pages span more than one category**, which fails before your
     change and passes after.
   - **The exit-code decision**, shown either way.
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A87-<slug>.md`, then commit and stop.
   - `bump: patch`. **`format: false`, `renderer: false`** -- this changes what
     a command prints, nothing it writes.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push, and never upload.**
   - **Residue goes in `.claude/tasks/<slug>.md` with no number**, and you say so
     in your report. The architect numbers it at merge.

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know.
```
