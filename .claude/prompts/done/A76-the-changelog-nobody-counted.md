# Dispatch prompt - Task A76

| | |
| --- | --- |
| **Task** | 76 - The changelog nobody counted |
| **Brief** | [`.claude/tasks/A76-the-changelog-nobody-counted.md`](../../tasks/done/A76-the-changelog-nobody-counted.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. **Sequence after 75**, which is unblocking `main`. |

**Why this model.** Three of the four pieces end in a judgement rather than a
fix. Which repositories deserve a page is the maintainer's call and the task's
job is to propose a rule and its list. The 1,610 unclassified differences have to
be settled by measurement against our own archive rather than by reading a
sample, which is what the last attempt did. And the kind-grouping needs a
repository's own notion of what a row *is*, which no changelog row carries.

**Why L.** 72 reference files, 176 candidate page names, 1,610 differences and a
value limit that reaches published text.

**Why now.** 66 built the renderer and compared it against nothing. The reference
has been sitting on disk unread since, and the maintainer wants these pages
updated.

**Sequencing.** 75 is fixing a red `main`; do not start until it lands. `../wt-70`
is live and is not yours.

**The traps worth naming at dispatch.**

1. **The reference tree is `../IdleonWikiBot3.0`, NOT `-master`.** Task A65
   established `-master` as the baseline for the *export* and that is the
   standing instruction; for the changelog it is the wrong tree and carries only
   the override with the rule it overrides missing. `-master` will mislead you
   quietly.
2. **The published name is not the folder.** `_changes/<Category>/<Repo>.txt` is
   a filing convention. The page is `Changelog/<version>/<Name>` from
   `Repository.py:219`, and `SpecificItemRepo -> Items` is the one override.
3. **An ellipsis must never reach a page.** `VALUE_LIMIT = 70` is right for the
   app and wrong in wikitext, and the first page written carried it. Publishing
   an elision to a public wiki is worse than publishing nothing.
4. **Propose, do not publish.** Which repositories get a page is the maintainer's
   decision. A page created and later withdrawn is undone by hand.
5. **"The game moved" is a measurement, not a reading.** The archive holds fifty
   captures. If a value differs between two of our own builds the game moved; if
   it is identical in every build we hold and different from 3.0's, it is ours.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 76 - The changelog nobody counted
BRIEF: .claude/tasks/A76-the-changelog-nobody-counted.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - .claude/context/state/wiki.md -- every measurement Task A66 took, including
     how the reference export was dated. Its wikitext/ is not one age.
   - core/wiki/changes.py -- the renderer. core/wiki/compare.py -- the
     instrument that already does this job for entity pages.
   - core/diff/changelog.py -- VALUE_LIMIT, _cut and _windowed.
   - reports/repo-overlap.md -- Task A68's sweep. It is the input to the
     which-repositories question, not something to redo.
   - ../IdleonWikiBot3.0/repositories/master/Repository.py:219 -- the page rule,
     and item/SpecificItemRepo.py:136 for the one override. **This tree, not
     -master.**
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. Every number in the brief is the architect's; re-take them.
   - 72 reference files in 8 categories; the page-name rule applied to our
     repositories; how many of the 72 we reproduce today.
   - Establish each reference file's own vintage before reading its
     differences -- the export is not one age and a stale file's differences are
     partly just 3.0 getting older.
   - **Read one page of ours beside 3.0's, in full**, before theorising about
     classes of difference.

3. ASK BEFORE WRITING.
   - The maintainer guides this and expects a question round first.
   - **The which-repositories rule, with its list**, checked against 3.0's 72 and
     every disagreement named. This is a proposal, not a change.
   - **The kind-grouping**: where a row's kind comes from, shown on
     SpecificItemRepo's 12 headings.
   - What replaces the value limit in wikitext, shown on the row that carried an
     ellipsis.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/foundations.md`, with reasoning.
   - Measurements -> `.claude/context/state/wiki.md`.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-76-<short-slug> ../wt-76 HEAD
         cd ../wt-76
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.
   - **A worktree checks out almost no `generated/sections/`**, so any test that
     parametrises over captures collects almost nothing there. That has misled
     two readings of the suite already. Verify against the main checkout's data
     and say how.
   - `../wt-70` is someone else's tree. Leave it alone.

6. EXECUTE, to the standards you read in step 1.
   - **No elision reaches a page**, and the app's changelog stays byte-identical.
   - **Nothing is published.** This task writes pages and compares them; the
     maintainer decides what is uploaded.
   - **The game-moved class is counted from the archive**, never read from a
     sample.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **Of 3.0's 72: how many reproduced, and every class of difference named
     with which side is right.**
   - **The page-name mapping** for the repositories that changed, with the
     override kept.
   - **The which-repositories rule and its list**, with disagreements against
     3.0's 72.
   - **No ellipsis in any page** -- how you checked -- and the app's changelog
     byte-identical.
   - **The 1,610 counted from the archive**, with the count on each side.
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A76-<slug>.md`, then commit and stop.
   - `bump: minor`. **`format:` measured** -- a new exported artefact makes it
     true. **`renderer: false`** unless you touched the logic renderer.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push, and never upload.** The maintainer decides when anything
     reaches the wiki.

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. **Say which repositories you would not give
a page to, and why** -- that list is the half of this the maintainer asked for.
```
