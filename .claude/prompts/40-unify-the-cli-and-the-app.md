# Dispatch prompt - Task 40

| | |
| --- | --- |
| **Task** | 40 - One CLI, said the same way everywhere, and an app that shows it |
| **Brief** | [`.claude/tasks/40-unify-the-cli-and-the-app.md`](../tasks/40-unify-the-cli-and-the-app.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready, queueable.** Five signed-off rules for the CLI surface, then the page that shows it. |

**Grew from a reskin, and the model and effort grew with it.** It was dispatched
as Sonnet/M -- 68 lines of CSS and six named awkwardnesses. The audit of
2026-08-29 turned it into a change to the CLI's semantics, and the app came
along because `app/commands.py` *generates the page from the real argparse
surface*: a form field exists because an argument exists. Reskinning without
fixing the surface would paint over the thing the page is honestly reporting.

**The argument scheme is decided and signed off** (maintainer, 2026-08-29) and
is written into the brief as five rules. This worker implements it. That removes
the largest question round this task would otherwise have had, and replaces it
with a rule that matters more: **if implementing the scheme turns up something
it gets wrong, say so and ask -- do not quietly deviate.**

**Why Opus.** Rule 2 relaxes a guard that exists because of a real incident.
`logic` currently refuses a version/bundle mismatch, and the scheme warns
instead. The brief argues the refusal becomes unnecessary once a label resolves
to its archived bundle -- but that is an argument to *check*, per command, not a
conclusion to implement. A worker that takes it on faith removes the one thing
standing between a wrong label and an archived capture that cannot be
regenerated. Rule 3 then lets the tool name a build with nothing typed and
nothing confirmed, which is only sound in chronological order.

**Why L.** Five rules, four of which touch every command, then a page that was
a session on its own.

**The two risks worth naming at dispatch.**

1. **A warning that scrolls past is not a warning.** Replacing a refusal with a
   line nobody reads is strictly worse than leaving the refusal.
2. **Never fake a progress bar.** The obvious way to make a four-minute command
   feel better is a bar that fills at a made-up rate, and that is a lie about
   the one thing the reader is watching. A bar only where a real denominator
   exists.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 40 - One CLI, said the same way everywhere, and an app that shows it
BRIEF: .claude/tasks/40-unify-the-cli-and-the-app.md

1. READ, then the source files your brief names.
   - .claude/standards/coding_style.md
   - .claude/standards/architecture_patterns.md
   - .claude/context/decisions/foundations.md
   - .claude/context/decisions/app.md -- what the app is and is not, and
     decisions 151-153 for the runner's tiers and confirmation.
   - .claude/context/decisions/archive.md -- decisions 27, 88 and 90: the hash
     is the identity, the label is an annotation, and a capture cannot be
     regenerated.
   - .claude/context/state/overview.md
   - idleonwikibot/cli/common.py -- the shared-argument pattern to extend.
   - idleonwikibot/cli/logic.py -- its module docstring is the incident behind
     the guard Rule 2 relaxes. Read it before touching that guard.
   - idleonwikibot/store/archive.py for `by_label` and `read_bundle`.
   - idleonwikibot/store/stated_version.py -- `stated_version` and
     `agrees_with`, which Rule 3 turns on. Task 32 built it; nothing outside
     `sweep` uses it yet.
   - idleonwikibot/app/commands.py -- how the page is generated from argparse.
   - idleonwikibot/templates/app/base.html -- the whole design system, 68 lines.
   - That list is complete. `decisions_log.md` and `current_state.md` are indexes.
   - Measure before you believe anything. Plausible assumptions about this game's
     data have been wrong repeatedly, and confidently.
   - Read narrowly: `grep -n` to locate, `sed -n` for the span. Whole files only
     when you will rewrite them; `grep "def test_"` beats reading test bodies.
     The source is ~293,000 tokens and will not fit.

2. MEASURE FIRST, then look at it.
   - Re-run the argument audit rather than trusting the brief's table:
     walk `app.commands.every_command()` and group the ArgSpecs by `dest`.
     22 commands on 2026-08-29; that number moves.
   - Run `python -m idleonwikibot app` and open all four views before changing a
     line. Confirm each of the brief's seven awkwardnesses is still there, and
     say so if one is not. The captures table is 49 rows, and that moves.
   - Re-run the 49-capture stated-version measurement Rule 3 rests on. If it no
     longer comes back 49/49 clean, stop and say so before automating a name.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides architecture and expects a question round first.
   - Ask your brief's open questions, plus anything it did not anticipate.
   - **Show every option; do not describe it.** A question is one real input and
     what each option would produce from it, side by side. Take the input from
     the actual CLI and the actual app, never an invented one -- for a renaming
     question that means the real command line before and after; for the new
     check, its real printed output under each design; for a layout question,
     the real 49-row table rendered both ways.
   - **Say which you would choose and why**, then let it be overruled.
   - **The scheme itself is not open.** Its five rules are signed off. Ask about
     what implementing them turns up -- a command the rules do not cover, a
     place Rule 2's argument does not hold, a name that collides. Do not
     re-propose spellings that are already decided.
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

6. EXECUTE, to the standards you read in step 1. Rules 1-5 first, then Part D.
   - **The rule that governs Rule 2: do not remove a guard to fit the brief.**
     The brief argues the mismatch refusal becomes unnecessary once a label
     resolves to its archived bundle. Verify that per command. Where it holds,
     the refusal goes; where it does not, say so and keep it. A wrong label
     reaching `exported/<label>/logic/` writes one build's rules under another
     build's name, into an artefact `archive capture` reads verbatim and nothing
     can regenerate.
   - **A warning that scrolls past is not a warning.** Say how you made it
     unmissable, and make a test hold you to it.
   - **The rule that governs Part D: never fake a progress bar.** `export` has
     ~150 repositories, `images` ~15,000 files, `sprites` 219 sheets -- those
     get real bars, and emitting the count may mean touching the command, which
     is in scope. Every other long command shows its current step by name.
   - **Part D is a reskin, not a rewrite.** Keep the existing token names and
     add to them. No dependency, no build step, nothing fetched from a network.
     Do not change what a view says.
   - **Report what you left alone and why.** `changelog`'s optional `old`/`new`
     may be a deliberate convenience; uniformity is a means here, not the goal.
   - A test that must change, changes deliberately, and you say what the new
     expectation is.
   - **Commit to your branch as you go**, whenever a piece is green. Four parts
     is four or more commits, not one at the end.
   - **Files in the tree that are not yours: leave them exactly alone.** Do not
     commit, stash, `git clean`, or move them. Say in your report that they were
     there.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - Paste `extract --version 1.19` reading the **archived** 1.19 bundle, and a
     label the archive does not hold warning and still working.
   - Paste bare `update` reporting today's install as already captured `1.20b`,
     with no argument given, and bare `export` using the newest capture.
   - Grep the help text for the claim that the bundle does not state its
     version. It does, in all 49 captures. Nothing should still say otherwise.
   - Re-run the argument audit from step 2 and paste before and after.
   - Then verify the app in a browser, not by reading templates: all four views
     render; the runner still streams, refuses a second run, and demands typed
     confirmation where it did. Say which commands gained a real count.
   - Confirm the page renders with the network off.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row, any new questions.
   - Measurements go to `.claude/context/state/findings.md`.

9. FINISH: write `.claude/changes/40-<slug>.md`, then commit, merge and release.
   - Format in `changes/README.md`. `format: true` only if the SHAPE of exported
     data changed -- measure it, do not judge it. Renaming a CLI argument is not
     a format change; changing which bundle a command reads could be.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
         git switch main && git merge --no-ff task-40-<short-slug>
         python -m idleonwikibot release
   - **Never push.** The architect pushes. **Never merge a red branch.**

Report what you chose not to change and why, in the same detail as what you did.
A CLI that is honest about which bundle it read is worth more than one that is
uniform about it.
```
