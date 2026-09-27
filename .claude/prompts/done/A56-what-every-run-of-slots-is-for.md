# Dispatch prompt - Task A56

| | |
| --- | --- |
| **Task** | 56 - What every run of slots is for |
| **Brief** | [`.claude/tasks/A56-what-every-run-of-slots-is-for.md`](../../tasks/done/A56-what-every-run-of-slots-is-for.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Blocked on Task A55 merging.** Every input it reads is on that branch. |

**Why this model.** Phase 3 is the hard one and it is hard in a way that looks
easy. "A rough comment on what the loop could be doing" is one sentence away
from the failure this project's first principle names, and the whole skill is
assembling a note that reads as a conclusion while containing nothing but
quotes. Phase 1 is a new evidence class again, and phase 2 turns on a
distinction -- block versus member -- the codebase has already got wrong once.

**Why L.** 53 containers, 204 runs, a new route, a new report, and a partition
to derive and check against four real saves.

**Why now.** The maintainer read Task A55's report and asked for the rest of it in
the same breath. The two things that made `TowerInfo` legible were built for
other reasons and neither is used for this; the measurement says they generalise
-- 38 of 53 containers tile, 14 of them exactly against a real save -- so the
work is closing a gap rather than opening one.

**The traps worth naming at dispatch.**

1. **"All save slots labelled" is not the deliverable and the brief says so.**
   2,018 of 2,862 have no route. A worker that comes back with 2,862 labels has
   invented two thousand names and failed the task; one that comes back with the
   ceiling stated as a number has done what was asked.
2. **A striped block must not give its members the row's name.**
   `save.TowerInfo[27]` is something *about* the 3D Printer. This is the
   wrong-depth mistake, and it arrived last time by a route that did not look
   like guessing -- `Holes[11]` recorded as "Bell extra calculations" because one
   consumer took the whole row.
3. **No generated English in the dossier.** Not even marked, not even behind a
   flag. The maintainer asked for "a rough comment"; the agreed answer is that
   the comment is made of quotes and the reader draws the conclusion.
4. **Do not put anything on a rendered loop header.** `logic` already writes
   `# walks save.TowerInfo[9..17]` there. That line is derived and provable; a
   dossier is neither, and the deciphered output is not where a guess belongs.
5. **`27..53` is the calibration case.** One tutorial string says `0` means the
   build requirement is met. That is not enough to separate "remaining cost"
   from "stage counter", and a worker who names it anyway has shown exactly what
   this task must not do.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 56 - What every run of slots is for
BRIEF: .claude/tasks/A56-what-every-run-of-slots-is-for.md

Three phases. 1 and 2 are independent; 3 reads both.

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - .claude/context/decisions/identification.md -- decisions 22, 24, 76 and
     233-237, which this task operates under and does not revisit.
   - core/extract/indexes.py -- the runs, the loop bounds, and what it refuses.
   - core/extract/paired.py -- the alignment, and what makes one evidence
     rather than proximity.
   - core/naming/subjects/spans.py -- the span subject, and the blind spot its
     docstring names.
   - core/naming/persist.py -- the writer, and why it appends and never edits.
   - overrides/names/save_indexes/README.md -- the span/member distinction, and
     the `Holes[11]` entry that had to be removed.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. Re-take every number in the brief; none of them are yours yet.
   - The bundle is at archive/bundles/<hash>.js.gz for any capture. Decompress
     to a scratch path, never into the repository.
   - The 53 containers, the 38 that tile, the 14 that match a real save.
   - The 2,862 / 844 / 1,108 / 910 split of the slot backlog.
   - 12 runs with both kinds of evidence, 158 with one, 34 with neither.
   - **Establish the comparison route's false-positive rate before building on
     it**, the way Task A55 did with the paired index: the loose form, the tight
     form, and what the difference costs.

3. ASK BEFORE WRITING CODE -- once per phase.
   - Phase 1: what counts as "compared against" -- which call shapes, and how
     close. Bring the false positives, not only the successes.
   - Phase 2: what a block that tiles but does not match a save means, and what
     a gap means. **A gap is a result if it has a reason written beside it.**
   - Phase 3: what a dossier may contain, and what it must refuse. Bring the
     ugliest run you found, not the clearest.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> .claude/context/decisions/identification.md, with reasoning.
   - **A new evidence class is a decision.** Name it, say what it claims, and
     say what would refute it.
   - What the data cannot settle -> reports/questions-for-the-developer.md.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-56-<short-slug> ../wt-56 HEAD
         cd ../wt-56
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.
   - `generated/` is gitignored, so the worktree starts without it. Regenerate
     what you need with `extract` and `logic --markdown`; do not link it in.

6. EXECUTE, to the standards you read in step 1.
   - **Nothing is promoted to `confirmed` by machine.** Decision 22 is untouched.
   - **A striped block does not name its members.** Name the block; leave the
     slots alone.
   - **The dossier is made of quotes.** No generated sentence about what a loop
     is doing, marked or otherwise, and nothing on a rendered loop header.
   - **State the ceiling as a number.** How many slots have no route after
     everything this task adds is the headline, not a footnote.
   - Files in the tree that are not yours: leave them exactly alone.
   - **A commit per phase**, reviewable on its own.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **The block partition per container, with its gaps.** Paste the table.
   - **The comparison route's reach and its false-positive rate**, both forms.
   - **A dossier for all 204 runs**, and the ones with no evidence saying so.
   - **`save.TowerInfo`'s five blocks recorded**, with `27..53` an open question
     rather than a name.
   - **The ceiling**: slots with no route, before and after.
   - The test count has not fallen, and there is a test per new route.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row, any new questions.

9. FINISH: write `.claude/changes/A56-<slug>.md`, then commit and stop.
   - Declare `bump:` yourself. **`renderer:` is measured, not judged** -- render
     one capture's logic with `main`'s code and with yours and diff it.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push.** **Never merge a red branch.**

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. **State plainly how many slots still have
no route** -- that number is the honest result of this task, and a report that
buries it has answered a different question.
```
