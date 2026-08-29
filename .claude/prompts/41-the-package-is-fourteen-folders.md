# Dispatch prompt - Task 41

| | |
| --- | --- |
| **Task** | 41 - The package is fourteen folders and the ones you'd add to are lost in it |
| **Brief** | [`.claude/tasks/41-the-package-is-fourteen-folders.md`](../tasks/41-the-package-is-fourteen-folders.md) |
| **Model** | Sonnet |
| **Effort** | **M** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready, but ordered — must not run beside Task 37 or Task 40**, both of which edit files this task moves. |

**Why this model.** It is a move, and decision 102 already measured that the churn
in a move of this shape is zero-risk: a missed import is an `ImportError`, caught
by `mypy --strict` and 2,092 tests. 1,656 import lines change and none of them can
fail quietly. The judgement is narrow and the brief names where it sits.

**Why this effort.** A session. The mechanical half is large and safe; the half
that needs care is 108 documentation references, which is reading rather than
thinking.

**The risk worth naming at dispatch.** It is not the code. **Nothing tests a
document**, and a stale `python -m idleonwikibot.tools.X` in a brief hands a future
worker a command that no longer exists — decision 102's own recorded lesson, from
96 references to `python -m cli` across 39 files. The second risk is scope: a move
that also rewrites cannot be verified by "the tests still pass", because the tests
moved too.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 41 - The package is fourteen folders and the ones you'd add to are lost in it
BRIEF: .claude/tasks/41-the-package-is-fourteen-folders.md

1. READ, then the source files your brief names.
   - .claude/standards/coding_style.md
   - .claude/standards/architecture_patterns.md
   - .claude/context/decisions/foundations.md -- decisions 102 and 103 are the
     last move of this exact shape, including what its risk turned out to be.
   - .claude/context/state/structural.md -- the current layout, the standing
     length exclusions, and the conventions that are enforced rather than stated.
   - docs/adding-a-data-type.md -- the document this task exists to make
     unnecessary. Read it before deciding what "the folders a person opens" means.
   - idleonwikibot/paths.py -- PACKAGE_ROOT and REPO_ROOT, and why the difference
     is invisible at a call site.
   - That list is complete. `decisions_log.md` and `current_state.md` are indexes.
   - Measure before you believe anything. Plausible assumptions about this
     project have been wrong repeatedly, and confidently.
   - Read narrowly: `grep -n` to locate, `sed -n` for the span. Whole files only
     when you will rewrite them. The source is ~293,000 tokens and will not fit.

2. CHECK THE ORDERING BEFORE ANYTHING ELSE.
   - This task moves `tools/`, `logic/`, `cli/` and `app/`. Task 37 edits the
     first two and Task 40 rewrites the last two.
   - Step 5's queue guard catches a worker that is *live*. It does not catch one
     that finished an hour ago and left the board stale. **Read the board.** If
     37 or 40 is not marked done, stop and say so rather than starting.

3. MEASURE, then propose.
   - Re-measure the package: files and lines per folder. The brief's table is from
     2026-08-29 and moves.
   - Group `tools/`'s thirty modules by **what each one actually imports and
     reads**, not by filename. The brief offers one reading of the filenames; say
     where yours disagrees with it.
   - Establish what the four `against_bare*` modules are: four generations of one
     tool, or four different checks sharing a name badly. Read what each asserts.
     **Report it either way and do not consolidate them** -- the value check they
     belong to is Task 37's live subject.

4. ASK BEFORE MOVING ANYTHING.
   - The maintainer guides architecture and expects a question round first.
   - **Show every option; do not describe it.** The subfolder's name will be read
     in an import line ten thousand times, so show **real import statements from
     this tree**, each way, side by side -- not a description of how each name
     feels. Same for the `tools/` grouping and for whether `templates/` stays at
     the top.
   - **Say which you would choose and why**, then let it be overruled.
   - Never default past a decision that is theirs. Nothing open? Say so, carry on.

5. WAIT YOUR TURN, THEN BRANCH.
   - **One working tree**, so a second worker waits rather than running beside
     you. Clear only when both print nothing:
         git status --porcelain
         git branch --list 'task-*' --no-merged main
   - Busy means **queued, not blocked**. Say what you wait for, then re-check:
         while [ -n "$(git status --porcelain)$(git branch --list 'task-*' --no-merged main)" ]; do sleep 60; done
   - Branch (safe to re-run). Never `git switch main` holding uncommitted work:
         git switch -c task-41-<short-slug> 2>/dev/null || git switch task-41-<short-slug>

6. EXECUTE, to the standards you read in step 1.
   - **The rule that governs this task: do not rewrite while moving.** A move that
     also changes behaviour cannot be verified by "the tests still pass", because
     the tests moved too. If something wants refactoring, name it and leave it.
   - Use `git mv`, so history follows the file and the diff reads as a rename.
   - **Do not flatten a package into the new subfolder.** `logic/`, `store/`,
     `diff/` and the rest keep their names and contents; they move as they are.
   - **The documentation is the risky half, not the code.** 108 references to
     `idleonwikibot.tools.` live in 15 markdown files -- briefs, prompts,
     decisions, `docs/`. Nothing tests a document. Fix every one, and put the grep
     pattern you used in your report so the next mover has it.
   - Several `docs/` pages are **generated by the tools being moved**, so their
     invocation lines change. Regenerate rather than hand-edit, and say which.
   - **Commit to your branch as you go** -- the layout move, then the tools
     grouping, then the documentation, as separate commits. A single commit
     renaming four hundred files is unreviewable.
   - **Files in the tree that are not yours: leave them exactly alone.** Do not
     commit, stash, `git clean`, or move them. Say in your report that they were
     there.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - `tests/test_imports.py` is the one that matters here -- one parametrised case
     per module, and the only thing that sees a circular import.
   - Run `python -m idleonwikibot --help` and one command from each group; run one
     moved tool from each cluster under its new path. Paste them.
   - `grep -rn "idleonwikibot\.tools\." .claude/ docs/` returns nothing stale.
   - Paste `ls idleonwikibot/` and let it speak for the task.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row, any new questions.
   - Measurements go to `.claude/context/state/structural.md`, which carries the
     layout this task changes.
   - `docs/adding-a-data-type.md` must match the new layout.

9. FINISH: write `.claude/changes/41-<slug>.md`, then commit, merge and release.
   - Format in `changes/README.md`. **`format: false`** unless you have measured
     otherwise -- moving a module does not change the shape of exported data, and
     if it did, that would be a defect rather than a flag to set.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
         git switch main && git merge --no-ff task-41-<short-slug>
         python -m idleonwikibot release
   - **Never push.** The architect pushes. **Never merge a red branch.**

Report what you moved, what you grouped, and what you deliberately left alone, in
the same detail. A folder listing that explains itself is the deliverable.
```
