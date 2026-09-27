# Dispatch prompt - Task A35

| | |
| --- | --- |
| **Task** | 35 - What a real save is worth |
| **Brief** | [`.claude/tasks/A35-the-save-as-an-oracle.md`](../../tasks/done/A35-the-save-as-an-oracle.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **READY. Absorbs Task A36.** Four saves and **431 of the game's own answers** already on disk; 283 checkable against rules we have. Three parts. |

**Why this model.** A real value is the most persuasive evidence this project
has ever had and the easiest to over-read. Four saves are **one account**, so a
slot at 0 may be content this player never reached -- and a name derived from
that will look *more* convincing than anything the code produced, because it has
a real number behind it. The brief's rule is that a value may refute a proposal
alone but may support one only alongside code evidence; a worker that finds it
too cautious will quietly produce a confident atlas nobody can trust. Part C carries two more. A save is one environment and a zeroed one, so treating
it as a stronger fidelity check than 30 random draws would weaken the check while
appearing to strengthen it. And the oracle values are true of one account at one
moment: pairing a 2026-08-24 answer with the wrong save or the wrong build
produces a disagreement that means nothing and looks exactly like a defect.


**Why this effort.** More than one session. A loader, an evidence pass over
2,268 slots, and a statement interpreter that is a bigger build than the
expression evaluator was.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 35 - What a real save is worth
BRIEF: .claude/tasks/A35-the-save-as-an-oracle.md

1. READ, then the source files your brief names.
   - .claude/standards/coding_style.md
   - .claude/standards/architecture_patterns.md
   - .claude/context/decisions/foundations.md
   - .claude/context/decisions/identification.md
   - .claude/context/state/overview.md
   - .claude/context/state/findings.md
   - .claude/context/state/structural.md
   - .claude/tasks/done/A24-save-slots-from-writes.md, which is the method this
     extends and the ceiling this lifts. Read its foot: three things its own
     brief had wrong, all measured rather than argued.
   - docs/save-slots.md and docs/unknown-indexes.md, which are the two reports
     this task changes.
   - That list is complete. `decisions_log.md` and `current_state.md` are indexes.
   - Measure before you believe anything. Plausible assumptions about this
     game's data have been wrong repeatedly, and confidently.
   - Read narrowly: `grep -n` to locate, `sed -n` for the span. Whole files only
     when you will rewrite them; `grep "def test_"` beats reading test bodies.
     The source is ~293,000 tokens and will not fit.

2. THE SAVE IS THE ACCOUNT'S OWN DATA.
   - Read it from a path the maintainer gives you, outside the repository.
   - Do not commit it, do not copy it into the tree, do not paste its contents
     into a report. It carries the account's usernames.
   - If a report needs an example value, use one that is not a name.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides architecture and expects a question round first.
   - Ask your brief's open questions, plus anything it did not anticipate.
   - **Show every option; do not describe it.** A question is one real input and
     what each option would produce from it, side by side. Take the input from
     the actual save and the actual corpus, never an invented one -- a made-up
     example hides exactly the awkward cases the question is about.
   - **Say which you would choose and why**, then let it be overruled.
   - Never default past a decision that is theirs. Nothing open? Say so, carry on.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/identification.md`, **with the
     reasoning**; that is what stops a question being reopened. Amend your brief.
   - Another worker live? Report decisions, do not number them -- 46 was claimed
     twice.
   - What the save cannot settle -> `docs/questions-for-the-developer.md`.

5. WAIT YOUR TURN, THEN BRANCH.
   - **One working tree**, so a second worker waits rather than running beside
     you. Clear only when both print nothing:
         git status --porcelain
         git branch --list 'task-*' --no-merged main
   - Busy means **queued, not blocked**. Say what you wait for, then re-check:
         while [ -n "$(git status --porcelain)$(git branch --list 'task-*' --no-merged main)" ]; do sleep 60; done
   - Branch (safe to re-run):
         git switch -c task-35-<short-slug> 2>/dev/null || git switch task-35-<short-slug>

6. EXECUTE, to the standards you read in step 1.
   - **The rule that governs this task: a value refutes on its own; it supports
     only alongside something the code already said.** A slot whose only
     evidence is a save value goes to the report, not to a name. Report the
     refutations first -- they are the half that cannot be a confident wrong
     name.
   - **One save is one account.** A slot that is 0 in it may be content this
     player has not reached. Say so wherever a zero is used as evidence.
   - Nothing is promoted to `confirmed`. That is the maintainer's edit.
   - A test that must change, changes deliberately, and you say what the new
     expectation is.
   - **Commit to your branch as you go**, whenever a piece is green.
   - **Files in the tree that are not yours: leave them exactly alone.** Say in
     your report that they were there.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - Regenerate `docs/save-slots.md` and `docs/unknown-indexes.md` and report
     the before and after counts, including what is still unreachable.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row, any new questions.
   - Measurements go to `.claude/context/state/findings.md`.

9. FINISH: write `.claude/changes/A35-<slug>.md`, then commit, merge and release.
   - **Never push.** The architect pushes.

Report what you could not name, and why, in the same detail as what you could.
The ceiling is the deliverable as much as the atlas is.
```
