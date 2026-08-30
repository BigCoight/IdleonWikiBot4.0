# Dispatch prompt - Task 44

| | |
| --- | --- |
| **Task** | 44 - The code tells its own history, and it should state its own behaviour |
| **Brief** | [`.claude/tasks/44-the-code-tells-its-own-history.md`](../tasks/44-the-code-tells-its-own-history.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready, ordered after Task 43.** That one captures a build and re-measures the counters; this touches almost every file, and the other order makes a patch report unreadable. |

**Why this model.** A find-and-replace would do the mechanical half and destroy
the valuable half. **The facts worth keeping are inside the sentences being
removed** -- `PatchNotesInfo` is not the source, the version is matched by shape
and never by row, a grid is not decided by connectedness. Each of those reads as
narrative and is actually specification, and telling them apart is the task. A
worker that strips prose by pattern will delete a day of somebody's future work
in a commit that looks tidy.

**Why this effort.** 6,808 comment and docstring lines, with the markers
clustered in about forty files. The reading is per-docstring and cannot be
batched.

**The three risks worth naming at dispatch.**

1. **Deleting the only copy of a fact.** Several of these measurements exist
   nowhere but in a docstring. The brief's rule is move-then-delete, and the
   report must say how many were moved. **A report claiming zero moved is a
   report that lost something.**
2. **Touching behaviour.** This task edits comments, docstrings and one standards
   document. The export must come out byte-identical, and that is the check.
3. **Not changing the rule that produced it.** `coding_style.md` currently says a
   comment recording a rejected option is worth its lines -- **that instruction
   wrote all 292 decision references.** Leave it and the narrative regrows.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 44 - The code tells its own history, and it should state its own behaviour
BRIEF: .claude/tasks/44-the-code-tells-its-own-history.md

1. READ, then the source files your brief names.
   - .claude/standards/coding_style.md -- the rule you are changing. Read its
     "Comments and docstrings" section first; it is the cause of the problem.
   - .claude/standards/architecture_patterns.md
   - .claude/context/decisions/foundations.md -- decision 108 for what a recorded
     decision keeps, and why the reasoning stays. This task moves reasoning out
     of code and into there; 108 is the shape it takes when it arrives.
   - .claude/context/state/findings.md -- "The patterns that keep repeating".
     That is the kind of fact that must survive this task.
   - .claude/context/decisions_log.md and current_state.md -- the indexes, so you
     know where a rescued fact belongs.
   - That list is complete.
   - Measure before you believe anything. Plausible assumptions about this
     project have been wrong repeatedly, and confidently.
   - Read narrowly: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST, and build the worklist.
   - Re-run the marker counts; the brief's are from 2026-08-30 and move.
         grep -rniE "decision [0-9]|Task [0-9]|the maintainer|2026-" idleonwikibot --include=*.py
   - Rank the files. About forty carry almost all of it; the rest of the package
     is already fine and **must not be churned for uniformity**.
   - **Before editing, export the newest capture and keep the tree.** It is the
     only way to prove at the end that nothing moved.

3. ASK BEFORE WRITING.
   - The maintainer guides architecture and expects a question round first.
   - **Show every option; do not describe it.** Take **three real docstrings from
     this tree** -- one heavy module, one function, one that is already fine --
     and show them before and after, side by side. A description of a house style
     cannot be judged; a rewritten docstring can.
   - Put the new `coding_style.md` wording up the same way: the current paragraph
     and your replacement, verbatim, not a summary of the change.
   - **Say which you would choose and why**, then let it be overruled.
   - Never default past a decision that is theirs. Nothing open? Say so, carry on.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/foundations.md`, with the reasoning.
     This changes a standard, so it belongs there rather than in a subject file.
   - Another worker live? Report decisions, do not number them.

5. WAIT YOUR TURN, THEN BRANCH.
   - **One working tree.** Clear only when both print nothing:
         git status --porcelain
         git branch --list 'task-*' --no-merged main
   - Busy means **queued, not blocked**. Say what you wait for, then re-check:
         while [ -n "$(git status --porcelain)$(git branch --list 'task-*' --no-merged main)" ]; do sleep 60; done
   - Branch (safe to re-run). Never `git switch main` holding uncommitted work:
         git switch -c task-44-<short-slug> 2>/dev/null || git switch task-44-<short-slug>

6. EXECUTE, to the standards you read in step 1.
   - **The rule that governs this task: nothing is deleted until it exists
     somewhere else.** For every piece of history you remove -- check whether
     `.claude/context/` already holds it; if it does, delete the narrative and do
     not cite the decision number; **if it does not, move it there first.**
   - **A tried-and-failed fact is the highest-value thing in this codebase.** It
     stops somebody spending a day. If one lives only in a docstring, it goes to
     `state/` before the docstring loses it.
   - **Keep the rule, drop the discovery.** "Today it sits at row 61 of 115, it
     moves whenever the developer adds a row" becomes "matched by shape, never by
     row position: the row moves between builds". Same fact, no story.
   - **Do not touch behaviour.** Comments, docstrings and one standards document.
     A single character outside a string or comment is out of scope.
   - **Do not churn a file that is already fine.** Length is not the test;
     whether a reader needs it to use the code correctly is the test.
   - **Do not compress a subtle module into a one-liner.** Formal is the target,
     not short.
   - **`Args:`/`Returns:`/`Raises:`, `#:` field docs, test comments saying what
     would go wrong, and the override files' headers all stay as they are.**
   - Change `standards/coding_style.md` in the same task, or the next worker
     writes the narrative back.
   - **Commit as you go**, by area rather than in one sweep. A single commit
     touching six hundred files is unreviewable.
   - **Files in the tree that are not yours: leave them exactly alone.**

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **`mypy` matters most here** -- a docstring edit that clips a line
     continuation is how this task breaks something silently.
   - **Export the newest capture again and diff it against the tree you kept in
     step 2. It must be byte-identical.** Paste the result. Anything else means
     behaviour moved and the task has failed its one hard constraint.
   - Re-run the marker grep. Name every survivor and why it survived.
   - **Report the count of facts moved into `.claude/context/` rather than
     deleted, with the list.** If it is zero, go back and look again.
   - Paste three of the heaviest modules' docstrings, before and after.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row, any new questions.
   - The comment-line count goes to `.claude/context/state/structural.md`.

9. FINISH: write `.claude/changes/44-<slug>.md`, then commit, merge and release.
   - `bump: patch` -- no capability changes. **`format: false`**, and if your
     byte-identical check passed you have already proved it.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
         git switch main && git merge --no-ff task-44-<short-slug>
         python -m idleonwikibot release
   - **Never push.** The architect pushes. **Never merge a red branch.**

Report what you moved rather than deleted in as much detail as what you removed.
A docstring a stranger can act on is the deliverable.
```
