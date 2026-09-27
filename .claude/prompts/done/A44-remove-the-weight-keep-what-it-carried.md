# Dispatch prompt - Task A44

| | |
| --- | --- |
| **Task** | 44 - Remove the weight, keep what it was carrying |
| **Brief** | [`.claude/tasks/A44-remove-the-weight-keep-what-it-carried.md`](../../tasks/done/A44-remove-the-weight-keep-what-it-carried.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready, ordered after Task A45**, which is live in `core/diff/`. Absorbs Task A46. |

**Absorbs Task A46** (decision 94). Both remove accumulated weight from the same
codebase, both must change the rule that produced it, and **they collide on 49
files**: 49 of the 80 files in `tests/` carry the narrative Part One strips, and
Part Two restructures `tests/`. Run apart, one rewrites the docstrings of files
the other is moving -- the same hazard that folded 41 into 40.

**Two things are settled** (maintainer, 2026-08-30): **`pytest-xdist` is
approved** -- this machine has 24 cores -- and **`test_monster_sheets` and the
all-captures `test_export` do not need to run often.**

**Why this model.** Both halves have the same failure mode and it is the one this
project keeps meeting: **the thing that looks like noise is often the thing that
saves you**, and removing it looks like progress in every number. A worker can
strip prose by pattern and delete a day of somebody's future work; a worker can
make the suite fast by making it test less. Both commits would look tidy and both
reports would look good. Telling the load-bearing from the decorative is the task.

**Why this effort.** More than a session. 6,808 comment lines with the markers
clustered in about forty files, plus a suite restructure, plus two standards.

**The order matters and is not the order the halves were written in.** Change the
two rules first, then do the suite work in the new style, then sweep the whole
package with `tests/` settled. Sweeping first means sweeping files the suite work
then moves.

**The four risks worth naming at dispatch.**

1. **Deleting the only copy of a fact.** Several measurements exist nowhere but a
   docstring. Move-then-delete, and **a report claiming nothing was moved is one
   that lost something.**
2. **Making the suite fast by making it test less.** `test_monster_sheets` is
   what decision 140 credits with catching 58 sheets named after the wrong
   monster. **"Runs less often" must be a schedule, not a deletion.**
3. **Touching behaviour in Part One.** Comments, docstrings and two documents.
   The export must come out byte-identical.
4. **Fixing the tests and not the template.** The template tells every worker to
   run the full suite at least twice. That is the cause of the complaint.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 44 - Remove the weight, keep what it was carrying
BRIEF: .claude/tasks/A44-remove-the-weight-keep-what-it-carried.md

1. READ, then the source files your brief names.
   - .claude/standards/coding_style.md -- the comment rule Part One changes.
     Read its "Comments and docstrings" section first; it is the cause.
   - .claude/standards/architecture_patterns.md
   - .claude/context/decisions/foundations.md -- decision 108 for what a recorded
     decision keeps and why the reasoning stays; and the test-suite section for
     the session fixture and why pytest-xdist was refused.
   - .claude/context/decisions/archive.md -- decision 168, why the export test
     asks the archive rather than naming labels. **Do not undo that.**
   - .claude/context/decisions/identification.md -- decision 140, what
     `test_monster_sheets` is for and the 58 wrong names it caught.
   - .claude/context/state/findings.md -- "The patterns that keep repeating".
     Both halves are instances of it.
   - .claude/MASTER_STATE.md's prompt template -- the test steps Part Two changes.
   - tests/conftest.py, pytest.ini.
   - That list is complete.
   - Measure before you believe anything. Plausible assumptions about this
     project have been wrong repeatedly, and confidently.
   - Read narrowly: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST, both halves.
   - The markers, ranked by file. About forty carry almost all of it; the rest of
     the package is already fine and **must not be churned for uniformity**.
         grep -rniE "decision [0-9]|Task [0-9]|the maintainer|2026-" idleonwikibot --include=*.py
   - The suite, and the split. The brief's table is one run with two suites
     overlapping on the machine, so treat the absolutes as a hypothesis and the
     ordering as the finding.
         .venv/Scripts/python.exe -m pytest -q --durations=30
   - **For each of the twenty slowest tests, say what it is protecting.** A test
     whose value you cannot state is one you are about to break.
   - **Before editing, export the newest capture and keep the tree.** It is the
     only way to prove at the end that Part One moved nothing.

3. ASK BEFORE CHANGING ANYTHING.
   - The maintainer guides architecture and expects a question round first.
   - **Show every option; do not describe it.** For Part One, take **three real
     docstrings from this tree** -- a heavy module, a function, one already fine
     -- and show them before and after. Put the new `coding_style.md` wording up
     the same way: the current paragraph and your replacement, verbatim.
   - **The marking of what runs when is open; xdist is not.** Ask how "runs when
     its subject moves" should be expressed -- a marker the patch-day step
     selects, a command the template names, or both -- and say what a person has
     to remember. **A rule nobody has to remember beats one they do.**
   - **Say which you would choose and why**, then let it be overruled.
   - Never default past a decision that is theirs.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/foundations.md`, with the reasoning.
     Both halves change a standard, so they belong there rather than a subject
     file.
   - Another worker live? Report decisions, do not number them.

5. WAIT YOUR TURN, THEN BRANCH.
   - **One working tree.** Clear only when both print nothing:
         git status --porcelain
         git branch --list 'task-*' --no-merged main
   - Busy means **queued, not blocked**. Say what you wait for, then re-check:
         while [ -n "$(git status --porcelain)$(git branch --list 'task-*' --no-merged main)" ]; do sleep 60; done
   - Branch (safe to re-run). Never `git switch main` holding uncommitted work:
         git switch -c task-44-<short-slug> 2>/dev/null || git switch task-44-<short-slug>

6. EXECUTE, in the brief's order: the two rules, then the suite, then the sweep.

   THE RULE OVER BOTH HALVES: remove the weight, keep what it was carrying.
   Nothing is deleted until it exists somewhere else, and nothing is made faster
   by making it assert less.

   - **Part One: move, then delete.** Check whether `.claude/context/` already
     holds the fact; if it does, delete the narrative and drop the citation. **If
     it does not, move it there first.** A tried-and-failed fact is the
     highest-value thing in this codebase -- it stops somebody spending a day.
   - **Keep the rule, drop the discovery.** "Today it sits at row 61 of 115, it
     moves whenever the developer adds a row" becomes "matched by shape, never by
     row position: the row moves between builds".
   - **Part One touches no behaviour.** A single character outside a string or
     comment is out of scope, and the export must come out byte-identical.
   - **Do not churn a file that is already fine**, and do not compress a subtle
     module into a one-liner. Formal is the target, not short.
   - **`Args:`/`Returns:`/`Raises:`, `#:` field docs, test comments saying what
     would go wrong, and the override headers all stay.**
   - **Part Two: parallelise before you sample.** Sampling loses coverage and
     xdist does not. Measure what is still slow after `-n auto` **before** writing
     any sampling rule; if nothing needs sampling, that is the result.
   - **The distribution mode is the open question and the two goals collide on
     one file.** `--dist loadfile` protects the 14-second decipherer fixture and
     also pins all 50 export cases to one worker. The export cases do not need
     the decipherer. Measure `load`, `loadfile`, `loadscope`.
   - **A sample that cannot fail is not a test.** Break a repository on purpose,
     show the run fails, put it back. Paste both.
   - **The `slow` marker means "needs real game data or a real archive"**, not
     "slow and I did not want to wait". It covers three tests today.
   - **Change both standards in this task** -- `coding_style.md`'s comment rule
     and `MASTER_STATE.md`'s test steps -- or the next worker writes the
     narrative back and runs the full suite ten times.
   - **Commit as you go**, by half and by cause. A single commit touching six
     hundred files is unreviewable.
   - **Files in the tree that are not yours: leave them exactly alone.**

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **The test count has not fallen.** Paste it before and after.
   - **The export is byte-identical.** Export the newest capture again and diff
     against the tree you kept in step 2. Anything else means Part One moved
     behaviour.
   - **`mypy` matters most for Part One** -- a docstring edit that clips a line
     continuation is how it breaks something silently.
   - Re-run the marker grep. Name every survivor and why it survived.
   - **Report the count of facts moved into `.claude/context/` rather than
     deleted, with the list.** If it is zero, go back and look again.
   - Paste three of the heaviest modules' docstrings, before and after.
   - Paste the fast loop command and its time, the full-sweep command and its
     time, the xdist wall time and the mode that chose it, and
     `test_monster_sheets` before and after.
   - Say how many tests carry `slow` now, against three today.
   - Paste the broken-repository check.

8. UPDATE `.claude/MASTER_STATE.md` -- your row, the template, any new questions.
   - Comment counts and timings go to `.claude/context/state/structural.md`.

9. FINISH: write `.claude/changes/A44-<slug>.md`, then commit, merge and release.
   - `bump: patch` -- no capability changes. **`format: false`**, and if the
     byte-identical check passed you have already proved it.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
         git switch main && git merge --no-ff task-44-<short-slug>
         python -m idleonwikibot release
   - **Never push.** The architect pushes. **Never merge a red branch.**

Report what you moved rather than deleted, and what you chose not to speed up, in
the same detail as what you changed. A docstring a stranger can act on, and a
suite that is fast and still catches the 58 wrong names, are the deliverable.
```
