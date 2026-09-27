# Dispatch prompt - Task A36

> **FOLDED INTO TASK 35 (decision 94). Do not dispatch this.**
> Dispatch [`35`](A35-the-save-as-an-oracle.md) -- it carries all three parts.

---


| | |
| --- | --- |
| **Task** | 36 - Run every rule against a real save |
| **Brief** | [`.claude/tasks/A36-rules-against-a-real-save.md`](../../tasks/done/A35-the-save-as-an-oracle.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Blocked on the save arriving.** Independent of Task A35 -- neither needs the other's output, and they touch different files. |

**Why this model.** The brief opens by refusing the obvious reading of its own
premise: a save does *not* strengthen the page-against-bundle comparison,
because that check lives on variety and a save is one heavily-zeroed
environment. A worker that misses this will feed the save in as ground truth,
watch the checked count go up, and have made the check weaker while reporting
that it made it stronger. Everything after that is a statement interpreter for
two languages that must agree about `break`, which is ordinary work done
carefully.

**Why this effort.** More than a session. Two interpreters, coverage accounting
that stays honest about what is still unreached, and an absurdity sweep.

**Blocked, not queueable.** Needs the save. The question round can happen first,
and its first question decides the shape of the task.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 36 - Run every rule against a real save
BRIEF: .claude/tasks/A35-the-save-as-an-oracle.md

1. READ, then the source files your brief names.
   - .claude/standards/coding_style.md
   - .claude/standards/architecture_patterns.md
   - .claude/context/decisions/logic.md
   - .claude/context/state/overview.md
   - .claude/context/state/logic.md
   - idleonwikibot/tools/against_bare_values.py and the three modules it uses:
     value_page.py, value_bundle.py, value_eval.py. **Read these before you
     plan anything** -- the expression half of this work exists, its coverage
     table is the thing you are extending, and value_bundle.py is deliberately
     a second implementation of the rewriter's conventions rather than a reuse
     of them. Keep that.
   - tests/test_values.py, which is mostly the proof that the check has teeth.
     Whatever you add gets the same treatment: make each mistake on purpose and
     require it to be caught.
   - That list is complete. `decisions_log.md` and `current_state.md` are indexes.
   - Read narrowly: `grep -n` to locate, `sed -n` for the span. The source is
     ~293,000 tokens and will not fit.

2. HOLD THIS BEFORE YOU DESIGN.
   - The random environments are the fidelity check's power, not a placeholder
     for real data. `a + b * c` and `(a + b) * c` agree whenever `a` is 0, and a
     save is full of zeros. **The save must not replace them.**
   - A rule that cannot be run is not a rule that agrees. The existing tool
     reports unchecked rules by reason and never counts them as passing; if your
     coverage table loses that property it is worse than the one it replaced.

3. THE SAVE IS THE ACCOUNT'S OWN DATA.
   - Read it from a path the maintainer gives you, outside the repository. Do
     not commit it or paste its contents into a report; it carries usernames.

4. ASK BEFORE WRITING CODE.
   - The maintainer guides architecture and expects a question round first.
   - **Ask the oracle question first.** Whether observed in-game values can be
     supplied decides whether this task is "find impossible answers" or "check
     answers against the game", and the second is worth more than the rest of
     the task put together. Twenty tooltip values beat the whole absurdity sweep.
   - Then your brief's other open questions, plus anything it did not anticipate.
   - **Show every option; do not describe it.** One real input, what each option
     produces from it, side by side, taken from the actual corpus.
   - **Say which you would choose and why**, then let it be overruled.

5. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/logic.md`, **with the reasoning**.
   - Another worker live? Report decisions, do not number them.

6. WAIT YOUR TURN, THEN BRANCH.
   - **One working tree.** Clear only when both print nothing:
         git status --porcelain
         git branch --list 'task-*' --no-merged main
   - Busy means **queued, not blocked**:
         while [ -n "$(git status --porcelain)$(git branch --list 'task-*' --no-merged main)" ]; do sleep 60; done
   - Branch (safe to re-run):
         git switch -c task-36-<short-slug> 2>/dev/null || git switch task-36-<short-slug>

7. EXECUTE, to the standards you read in step 1.
   - Report coverage against the existing table: 668 checked, 402 not, by reason.
     Say what your work moved and what it did not.
   - An absurdity is a finding, not a failure: a rule that reads the wrong slot
     is faithful to the bundle and still useless on the page, and no comparison
     against the bundle can see it. Report these separately from disagreements.
   - **Commit to your branch as you go**, whenever a piece is green.
   - **Files in the tree that are not yours: leave them exactly alone.**

8. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - And the four checkers, with their counts before and after your change:
         python -m idleonwikibot.tools.against_bare
         python -m idleonwikibot.tools.against_bare_numbers
         python -m idleonwikibot.tools.against_bare_arithmetic
         python -m idleonwikibot.tools.against_bare_values

9. UPDATE `.claude/MASTER_STATE.md` -- your task's row, any new questions.
   - Measurements go to `.claude/context/state/logic.md`.

10. FINISH: write `.claude/changes/A36-<slug>.md`, then commit, merge and release.
    - **Never push.** The architect pushes.

The number that matters in your report is not how many rules agreed. It is how
many are still unchecked, and why.
```
