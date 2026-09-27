# Dispatch prompt - Task A40

| | |
| --- | --- |
| **Task** | 40 - One way in: one layout, one CLI, one page that shows it |
| **Brief** | [`.claude/tasks/A40-one-way-in.md`](../../tasks/done/A40-one-way-in.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready, queueable.** Absorbs Task A41. Three parts, run in order: layout, CLI, app. |

**Absorbs Task A41** (decision 94). Both were cleanup and both move or rewrite
`cli/`, `app/`, `tools/` and `logic/`. **A rename colliding with an edit is the
worst merge this repository can produce** -- git resolves it silently into a file
that exists twice or not at all -- so they could never have run in parallel, and
one read-in serves both.

**Part 2's argument scheme is decided and signed off** (maintainer, 2026-08-29)
and is written into the brief as five rules. This worker implements it. That
removes the largest question round the task would have had, and replaces it with
a rule that matters more: **if implementing the scheme turns up something it gets
wrong, say so and ask -- do not quietly deviate.**

**Why Opus.** Rule 2 relaxes a guard that exists because of a real incident:
`logic` refuses a version/bundle mismatch, and the scheme warns instead. The
brief argues the refusal becomes unnecessary once a label resolves to its
archived bundle -- **that is an argument to check, per command, not a conclusion
to implement.** A worker that takes it on faith removes the one thing standing
between a wrong label and an archived capture that cannot be regenerated. Rule 3
then lets the tool name a build with nothing typed and nothing confirmed, which
is only sound in chronological order.

**Why L.** Three parts. Part 1 moves every package; Part 2 touches every command;
Part 3 was a session on its own.

**The three risks worth naming at dispatch.**

1. **Part 1's risk is not the code.** 1,656 import lines change and none can fail
   quietly. **Nothing tests a document**, and 108 references to
   `idleonwikibot.tools.` live in 15 markdown files -- decision 102's own recorded
   lesson.
2. **A warning that scrolls past is not a warning.** Replacing a refusal with a
   line nobody reads is strictly worse than leaving the refusal.
3. **Never fake a progress bar.** The obvious way to make a four-minute command
   feel better is a bar that fills at a made-up rate, and that is a lie about the
   one thing the reader is watching.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 40 - One way in: one layout, one CLI, one page that shows it
BRIEF: .claude/tasks/A40-one-way-in.md

1. READ, then the source files your brief names.
   - .claude/standards/coding_style.md
   - .claude/standards/architecture_patterns.md
   - .claude/context/decisions/foundations.md -- 102 and 103 are the last move of
     Part 1's exact shape, including what its risk turned out to be.
   - .claude/context/decisions/app.md -- what the app is, and 151-153 for the
     command runner's tiers and confirmation.
   - .claude/context/decisions/archive.md -- 27, 88 and 90: the hash is the
     identity, the label is an annotation, and a capture cannot be regenerated.
   - .claude/context/state/overview.md and state/structural.md
   - docs/adding-a-data-type.md -- the document Part 1 exists to make
     unnecessary. Read it before deciding what "the folders a person opens" means.
   - idleonwikibot/cli/common.py -- the shared-argument pattern to extend.
   - idleonwikibot/cli/logic.py -- its module docstring is the incident behind
     the guard Rule 2 relaxes. Read it before touching that guard.
   - idleonwikibot/store/archive.py for `by_label` and `read_bundle`;
     idleonwikibot/store/stated_version.py for what Rule 3 turns on.
   - idleonwikibot/app/commands.py -- how the page is generated from argparse.
   - idleonwikibot/templates/app/base.html -- the whole design system, 68 lines.
   - That list is complete. `decisions_log.md` and `current_state.md` are indexes.
   - Measure before you believe anything. Plausible assumptions about this
     project have been wrong repeatedly, and confidently.
   - Read narrowly: `grep -n` to locate, `sed -n` for the span. Whole files only
     when you will rewrite them. The source is ~293,000 tokens and will not fit.

2. MEASURE FIRST, then look at it.
   - Re-measure the package: files and lines per folder. The brief's table moves.
   - Re-run the argument audit rather than trusting the brief's: walk
     `app.commands.every_command()` and group the ArgSpecs by `dest`.
   - Group `tools/`'s thirty modules by **what each one actually imports and
     reads**, not by filename. Say where yours disagrees with the brief's.
   - Establish what the four `against_bare*` modules are: four generations of one
     tool, or four different checks sharing a name badly. Report either way.
   - Re-run the 49-capture stated-version measurement Rule 3 rests on. **If it no
     longer comes back 49/49 clean, stop and say so before automating a name.**
   - Run `python -m idleonwikibot app` and open all four views before changing a
     line. Confirm each of the brief's seven awkwardnesses is still there.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides architecture and expects a question round first.
   - **Show every option; do not describe it.** A question is one real input and
     what each option would produce from it, side by side, taken from the actual
     tree. The subfolder's name will be read in an import line ten thousand
     times, so show **real import statements**, each way -- not a description of
     how each name feels. Same for the `tools/` grouping, for whether
     `templates/` stays at the top, and for any layout question in Part 3.
   - **Say which you would choose and why**, then let it be overruled.
   - **Part 2's scheme is not open.** Its five rules are signed off. Ask about
     what implementing them turns up -- a command the rules do not cover, a place
     Rule 2's argument does not hold, a name that collides. Do not re-propose
     spellings that are already decided.
   - Never default past a decision that is theirs. Nothing open? Say so, carry on.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/app.md`, **with the reasoning**;
     that is what stops a question being reopened. Amend your brief to match.
   - Part 2's five rules are the maintainer's and want numbering, including the
     49-capture measurement behind Rule 3.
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

6. EXECUTE, in the brief's order: Part 1, then Part 2, then Part 3.
   The move is mechanical and zero-risk, so doing it first means every later
   edit happens once, in the final location.

   - **Part 1's rule: do not rewrite while moving.** A move that also changes
     behaviour cannot be verified by "the tests still pass", because the tests
     moved too. If something wants refactoring, name it and leave it for Part 2.
     Use `git mv`, so history follows the file. Do not flatten a package.
   - **Part 1's real risk is the documentation.** 108 references in 15 markdown
     files, and nothing tests a document. Fix every one and put the grep pattern
     in your report. Several `docs/` pages are generated by the tools being
     moved -- regenerate rather than hand-edit, and say which.
   - **Part 2's rule: do not remove a guard to fit the brief.** Verify Rule 2's
     argument per command. Where it holds the refusal goes; where it does not,
     say so and keep it. A wrong label reaching `exported/<label>/logic/` writes
     one build's rules under another build's name, into an artefact
     `archive capture` reads verbatim and nothing can regenerate.
   - **A warning that scrolls past is not a warning.** Say how you made it
     unmissable, and make a test hold you to it.
   - **Part 3's rule: never fake a progress bar.** `export` has ~150
     repositories, `images` ~15,000 files, `sprites` 219 sheets -- those get real
     bars, and emitting the count may mean touching the command, which is in
     scope. Every other long command shows its current step by name.
   - **Part 3 is a reskin, not a rewrite.** Keep the existing token names and add
     to them. No dependency, no build step, nothing fetched from a network. Do
     not change what a view says.
   - **Report what you left alone and why.** `changelog`'s optional `old`/`new`
     is a deliberate convenience; uniformity is a means here, not the goal.
   - A test that must change, changes deliberately, and you say what the new
     expectation is.
   - **Commit to your branch as you go** -- at minimum the layout move, the tools
     grouping, the documentation sweep, the CLI, and the page as separate
     commits. A single commit renaming four hundred files is unreviewable.
   - **Files in the tree that are not yours: leave them exactly alone.** Do not
     commit, stash, `git clean`, or move them. Say in your report that they were
     there.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - Paste `ls idleonwikibot/` and let it speak for Part 1.
   - `grep -rn "idleonwikibot\.tools\." .claude/ docs/` returns nothing stale.
   - Paste `extract --version 1.19` reading the **archived** 1.19 bundle; a label
     the archive does not hold warning and still working; bare `update`
     reporting today's install as already captured with no argument; bare
     `export` using the newest capture and saying so.
   - Grep the help text for the claim that the bundle does not state its version.
     It does, in all 49 captures. Nothing should still say otherwise.
   - Then verify the app in a browser, not by reading templates: all four views
     render; the runner still streams, refuses a second run, and demands typed
     confirmation where it did. Say which commands gained a real count. Confirm
     the page renders with the network off.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row, any new questions.
   - Layout measurements go to `.claude/context/state/structural.md`; the rest to
     `.claude/context/state/findings.md`.
   - `docs/adding-a-data-type.md` must match the new layout.

9. FINISH: write `.claude/changes/A40-<slug>.md`, then commit, merge and release.
   - Format in `changes/README.md`. `format: true` only if the SHAPE of exported
     data changed -- measure it, do not judge it. Moving a module and renaming a
     CLI argument are not format changes; changing which bundle a command reads
     could be.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
         git switch main && git merge --no-ff task-40-<short-slug>
         python -m idleonwikibot release
   - **Never push.** The architect pushes. **Never merge a red branch.**

Report what you moved, what you changed, and what you deliberately left alone, in
the same detail. A folder listing and a `--help` that explain themselves are the
deliverable.
```
