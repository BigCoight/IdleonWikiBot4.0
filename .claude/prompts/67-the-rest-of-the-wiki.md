# Dispatch prompt - Task 67

| | |
| --- | --- |
| **Task** | 67 - The rest of the wiki |
| **Brief** | [`.claude/tasks/67-the-rest-of-the-wiki.md`](../tasks/67-the-rest-of-the-wiki.md) |
| **Model** | **Opus** |
| **Effort** | **M** (S under an hour, M a session, L more than one session) |
| **Status** | **Blocked on 66.** Everything here builds on `core/wiki/`, which is on `task-66-wiki-pages` and not merged. |

**Why this model.** Two of the six pieces are judgement rather than typing.
Sorting 129 pages into "3.0 should not have written it", "we name it
differently" and "the game removed it" is the same work that turned 227 card
pages from a vintage difference into a bug of ours, and a worker that guesses
produces a number nobody can use. The other is threading `VALUE_LIMIT` through
shared display code without changing what the app prints.

**Why M and not L.** The hard half is done: the serialiser, the comparison
instrument, the prose lift and the uploader all exist and are tested. This is a
missing column, a missing comparison, and a list nobody has sorted.

**Why now.** The changelog shipped with **no number behind it at all**, which is
the one acceptance the wiki work has not met. Until `wiki-diff` reads
`_changes/`, phase 2 of task 66 is a form that matches by eye.

**The traps worth naming at dispatch.**

1. **An elision must never reach a page.** The changelog's values are cut to 70
   characters *for reading*, and that cut currently lands in wikitext. Fix that
   before counting anything, or the count is of pages that should not be
   published.
2. **`VALUE_LIMIT` is shared display code.** Threading it through
   `changelog.build` must leave the app's changelog byte-identical. Measure
   that; do not assert it.
3. **The 129 are not automatically vintage.** The card pages looked exactly like
   this and were ours. Sort them; do not classify them by where they came from.
4. **A repository gaining a field is a `format` bump**, and the flag is measured
   -- export the same capture either side and compare the keys.
5. **Never upload.** A dry run against the live wiki is asked for and is a read.
   The maintainer decides when anything is written.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 67 - The rest of the wiki
BRIEF: .claude/tasks/67-the-rest-of-the-wiki.md

This continues Task 66. Its work is on `task-66-wiki-pages`; if that has not
merged, start from it rather than from main, and say which you did.

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - .claude/context/state/wiki.md -- every measurement Task 66 took, including
     how 3.0's export was dated. Do not re-derive what is in there; do re-take
     any number you are about to act on.
   - .claude/context/decisions/foundations.md -- the wiki decisions at the end
     carry no numbers yet. Read them; they are the rules you are working under.
   - core/wiki/ -- the serialiser, and core/wiki/compare.py the instrument.
   - core/diff/changelog.py -- VALUE_LIMIT and what builds a PatchPages.
   - ../IdleonWikiBot3.0-master/exported/wikitext/_changes/ -- 72 files, and
     the thing nothing has been compared against.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST.
   - Confirm the counts before acting on any of them: 72 changelog files in 8
     categories, 60 items and 69 monsters that 3.0 has and we do not, 414 we
     write that it has not.
   - **Do the changelog first.** It is the acceptance gap and it will tell you
     what the other pieces are worth.

3. ASK BEFORE WRITING CODE, once per piece that changes shared code or a model.
   - Threading VALUE_LIMIT through `changelog.build`: bring the diff, and the
     measurement that the app's own changelog is unchanged.
   - A column added to `VendorStock` or `Talent`: bring what the game's row
     actually holds, and what the exported keys become.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/foundations.md`.
   - Measurements -> `.claude/context/state/wiki.md`, **replacing** the numbers
     you re-take rather than appending beside them.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190):
         git worktree add -b task-67-<short-slug> ../wt-67 <base>
         cd ../wt-67
   - `<base>` is `task-66-wiki-pages` if it has not merged, `main` if it has.
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.
   - Other `../wt-*` directories are other people's. Leave them.
   - **`generated/sections/` is empty in a fresh worktree** and the suite needs
     1.20d and 1.20a extracted, plus `logic --markdown` for 1.20a. Task 66 lost
     an hour to this; extract them first.

6. EXECUTE, to the standards you read in step 1.
   - **No elision reaches a page.** Fix the value cut before counting.
   - **Sort the 129 rather than classifying them.** Each one gets a reason.
   - **Do not invent template parameters.** MediaWiki drops what it does not
     know, silently, and that reads as success.
   - **A commit per piece**, reviewable on its own.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **Of 3.0's 72 changelog files: how many identical, and every class of
     difference named with which side is right.**
   - **All 11 repositories emit**, file counts beside 3.0's.
   - **The 129 sorted**, with a count per reason.
   - **The 1,610 counted against our own archive**, not read.
   - **One dry run against the live wiki, pasted**, and what
     `Template:Patchnote` says about its column order.
   - The app's own changelog is byte-identical -- measured, not asserted.
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/67-<slug>.md`, then commit and stop.
   - `bump: minor` if a repository gains a field, `patch` otherwise.
   - **`format:` is measured** -- export the same capture either side and
     compare the keys. **`renderer: false`** unless you touched the logic
     renderer, which this should not.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push, and never upload.** The architect pushes; **the maintainer
     decides when anything reaches the wiki.**

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. **Say what the 129 turned out to be** --
that list is the one a reader has to trust, and Task 66 could not sort it.
```
