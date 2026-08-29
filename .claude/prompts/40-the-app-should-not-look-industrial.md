# Dispatch prompt - Task 40

| | |
| --- | --- |
| **Task** | 40 - The app works and looks like a debug page |
| **Brief** | [`.claude/tasks/40-the-app-should-not-look-industrial.md`](../tasks/40-the-app-should-not-look-industrial.md) |
| **Model** | Sonnet |
| **Effort** | **M** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready, queueable.** All the app's styling is 68 lines in one `<style>` block. Six concrete awkwardnesses are named; the constraints are hard. |

**Why this model.** The work is hand-written CSS and template structure against
tight, stated constraints -- no dependency, no build step, nothing fetched from a
network, four views that must keep working. The brief names what is wrong rather
than leaving it to taste, so the judgement left is narrow.

**Why this effort.** A session. Styling, two regroupings that use data already
computed, and emitting a count from the three commands that have one.

**The risk worth naming at dispatch.** The obvious way to make a long command
*feel* better is a progress bar that fills at a made-up rate, and that is a lie
about the one thing the reader is watching. A bar only where a real denominator
exists; a named step everywhere else. A worker that ships a smooth fake bar has
made the page worse while making it prettier.

**Renumbered from 37**, which Task 35 had already claimed for the statement
language. Nothing about the work changed.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 40 - The app works and looks like a debug page
BRIEF: .claude/tasks/40-the-app-should-not-look-industrial.md

1. READ, then the source files your brief names.
   - .claude/standards/coding_style.md
   - .claude/standards/architecture_patterns.md
   - .claude/context/decisions/foundations.md
   - .claude/context/decisions/app.md -- what the app is and is not, and
     decisions 151-153 for the command runner's tiers and confirmation.
   - .claude/context/state/overview.md
   - .claude/tasks/done/07-local-app.md and done/20-command-gui.md, which built
     the four views and the runner you are reskinning.
   - idleonwikibot/templates/app/base.html -- the whole design system, 68 lines.
   - idleonwikibot/app/views.py and server.py for routing and what each view
     is handed.
   - That list is complete. `decisions_log.md` and `current_state.md` are indexes.
   - Measure before you believe anything. Plausible assumptions about this game's
     data have been wrong repeatedly, and confidently.
   - Read narrowly: `grep -n` to locate, `sed -n` for the span. Whole files only
     when you will rewrite them; `grep "def test_"` beats reading test bodies.
     The source is ~293,000 tokens and will not fit.

2. LOOK AT IT FIRST. Run `python -m idleonwikibot app` and open all four views
   before changing a line. The brief names six awkwardnesses; confirm each one
   is still there and say so if it is not. The captures table is 49 rows, and
   that number moves.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides architecture and expects a question round first.
   - Ask your brief's open questions, plus anything it did not anticipate.
   - **Show every option; do not describe it.** A question is one real input and
     what each option would produce from it, side by side. Take the input from
     the actual app, never an invented one -- for a layout question that means
     the real 49-row table or the real 22 commands, rendered both ways, not a
     description of how they would look.
   - **Say which you would choose and why**, then let it be overruled.
   - Never default past a decision that is theirs. Nothing open? Say so, carry on.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/app.md`, **with the reasoning**;
     that is what stops a question being reopened. Amend your brief to match.
   - Another worker live? Report decisions, do not number them -- 46 was claimed
     twice.

5. WAIT YOUR TURN, THEN BRANCH.
   - **One working tree**, so a second worker waits rather than running beside
     you. Clear only when both print nothing:
         git status --porcelain
         git branch --list 'task-*' --no-merged main
   - Busy means **queued, not blocked**. Say what you wait for, then re-check:
         while [ -n "$(git status --porcelain)$(git branch --list 'task-*' --no-merged main)" ]; do sleep 60; done
   - Branch (safe to re-run). Never `git switch main` holding uncommitted work:
         git switch -c task-40-<short-slug> 2>/dev/null || git switch task-40-<short-slug>

6. EXECUTE, to the standards you read in step 1.
   - **The rule that governs this task: never fake a progress bar.** A bar needs
     a denominator. `export` has ~150 repositories, `images` ~15,000 files,
     `sprites` 219 sheets -- those get real bars, and emitting the count may
     mean touching the command, which is in scope. Every other long command
     shows its current step by name. A bar that fills at a made-up rate is a lie
     about the one thing the reader is watching it for.
   - **This is a reskin, not a rewrite.** A view that stops working is a failure
     however good it looks. Do not change what a view *says* -- the changelog's
     content is settled by Tasks 21, 26 and 29.
   - **Keep the existing token names** (`--ink --dim --bg --panel --border
     --accent --warn --mono`) and add to them. Hand-written CSS in files the app
     serves; no build step.
   - No new dependency, no CSS framework, no icon package, no web font fetched
     from anywhere. The app runs offline against a local archive and must keep
     doing so.
   - A test that must change, changes deliberately, and you say what the new
     expectation is.
   - **Commit to your branch as you go**, whenever a piece is green.
   - **Files in the tree that are not yours: leave them exactly alone.** Do not
     commit, stash, `git clean`, or move them. Say in your report that they were
     there.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - Then verify in a browser, not by reading templates: all four views render;
     the command runner still streams, still refuses a second run, and still
     demands typed confirmation where it did.
   - **Say which commands gained a real count**, and confirm every other long
     command shows a named step rather than a bar.
   - Confirm no external font, script or stylesheet is fetched -- the page must
     render with the network off.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row, any new questions.
   - Measurements go to `.claude/context/state/findings.md`.

9. FINISH: write `.claude/changes/40-<slug>.md`, then commit, merge and release.
   - Format in `changes/README.md`. `format: true` only if the SHAPE of exported
     data changed -- which this task should not touch at all.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
         git switch main && git merge --no-ff task-40-<short-slug>
         python -m idleonwikibot release
   - **Never push.** The architect pushes. **Never merge a red branch.**

Report what you chose not to change and why, in the same detail as what you did.
A page that is honest about a four-minute command is worth more than one that is
pretty about it.
```
