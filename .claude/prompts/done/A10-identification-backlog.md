# Dispatch prompt — Task A10

> **FOLDED INTO TASK 09 (decision 94). Do not dispatch this.**
> Dispatch [`09`](../04-port-gap.md) instead -- it carries both loops.

---


| | |
| --- | --- |
| **Task** | 10 — The identification backlog |
| **Brief** | [`.claude/tasks/done/A10-identification-backlog.md`](../../tasks/04-port-gap.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready, and it must run alone** - phase 0 moves three directories (decision 115), which any other live branch would conflict with. Then the naming work. |

**Why this model.** Two different jobs and both want Opus. `scenes.mbs` is binary format reverse-engineering — a 12-byte directory entry where the resource table uses 8 — with a reader that correctly refuses to guess, and getting it wrong names 318 files incorrectly. The evidence work is worse: this project has twice produced wrong answers from size coincidence, and the standing rule that a minified name is not a name exists because a confident wrong label is more damaging than an admitted gap. A model that reaches for a plausible binding is precisely the failure mode.

**Why this effort.** More than one session, and it does not end. `scenes.mbs` alone is a session of format work. After that it is rounds of ranked proposals with evidence, each needing the maintainer's review, with the count falling faster later as each confirmed binding improves the next proposal.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim -- it is the Standardised Sub-Agent Prompt Template from
`MASTER_STATE.md` with its fields filled and no step removed.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 10 — The identification backlog
BRIEF: .claude/tasks/04-port-gap.md

1. READ, then the source files your brief names.
   - .claude/standards/coding_style.md
   - .claude/standards/architecture_patterns.md
   - .claude/context/decisions/foundations.md
   - .claude/context/decisions/identification.md
   - .claude/context/state/overview.md
   - .claude/context/state/assets.md
   - .claude/context/state/logic.md
   This list is complete for your task -- the decisions and state notes are split
   by subject and these are the parts that govern you. Read more only if
   something you hit points at it; decisions_log.md and current_state.md are the
   indexes.
   Measure before you believe anything. Plausible assumptions about this game's
   data have been wrong repeatedly, and confidently.

   **Read narrowly.** The source is ~293,000 tokens and `logic/rewrite.py` alone
   is 10,500; opening files whole is how a task runs out of context before it
   runs out of work. Locate with `grep -n`, read the span with `sed -n`, and read
   a whole file only when you intend to rewrite a whole file. To learn what a
   module guarantees, `grep "def test_"` over its tests -- the names are the
   specification and the bodies are not.

2. ASK BEFORE WRITING CODE. The maintainer guides architecture personally and
   expects a question round and sign-off. Ask your brief's open questions, plus
   anything it did not anticipate. Do not default your way past a decision that
   is genuinely theirs. Nothing open? Say so and continue.

3. RECORD THE ANSWERS. Decisions go in .claude/context/decisions/<subject>.md
   with their reasoning -- the reasoning is what stops a question being reopened.
   Amend your brief to match. If another worker is live, report your decisions
   instead of numbering them; number 46 was claimed twice.
   What the game's own data cannot settle goes to
   docs/questions-for-the-developer.md, with its evidence.

4. WAIT YOUR TURN, THEN BRANCH.

   **There is one working tree.** Another live task's files are in the checkout
   you are about to edit, and switching branches carries uncommitted work with
   it -- which is how five tasks have already had their branch pulled out from
   under them. So a second worker does not run beside you; it waits.

   Before anything, check the tree is clear:
       git status --porcelain                          # empty
       git branch --list 'task-*' --no-merged main     # empty

   If either prints anything, **you are queued, not blocked**. Wait for it in
   the background rather than giving up or proceeding anyway:
       while [ -n "$(git status --porcelain)$(git branch --list 'task-*' --no-merged main)" ]; do sleep 60; done
   Say that you are waiting and what you are waiting for. When it returns, run
   the two checks again before you trust it -- the maintainer can queue several
   of you at once, and only one wins the race.

   Then branch. This command is safe to run again:
       git switch -c task-10-<short-slug> 2>/dev/null || git switch task-10-<short-slug>
   **Never `git switch main` while you have uncommitted work.** Git carries
   your changes across, so you end up on `main` holding a task's worth of
   edits -- which is how two earlier tasks lost their branch. If you find
   yourself on `main` mid-task, the command above puts you back and brings
   your changes with it.
   `main` must stay releasable at every moment: a capture taken from it is
   archived and cannot be regenerated (decision 89).

5. EXECUTE, to the standards you read in step 1.
   A behaviour-preserving move stays behaviour-preserving. If a test must change,
   change it deliberately and say what the new expectation is.

6. VERIFY. All three pass, and you paste the output:
       .venv/Scripts/python.exe -m pytest -q
       .venv/Scripts/python.exe -m ruff check .
       .venv/Scripts/python.exe -m mypy
   Touching extraction or export? Also run the real pipeline and report its row
   and problem counts.

7. UPDATE .claude/MASTER_STATE.md -- your task's row, and any new questions.
   Anything you measured goes in .claude/context/state/<subject>.md.

8. COMMIT, MERGE, RELEASE. Only if step 6 passed.
   - **Check `git branch --show-current` first.** If it says `main`, stop and
     run step 4's command -- you are about to commit a task to `main`.
   - `git status`: account for every file.
   - Write changes/A10-<short-slug>.md, in the same commit; format in
     changes/README.md. `bump: minor` for a new capability, `patch` for a fix or
     refactor. `format: true` only if the SHAPE of the exported data changed --
     measure that by exporting one capture with old code and new and comparing
     the keys, do not judge it (decision 96). Never edit RELEASES.md yourself.
   - One commit. Subject names the task; body says what changed and what you
     measured, not which files. `Co-Authored-By:` trailer naming your model.
   - git switch main && git merge --no-ff task-10-<short-slug>
     If main moved while you worked, merge it into your branch first and re-run
     step 6 before merging back.
   - python -m idleonwikibot release
     Not there yet? Task A16 has not landed. Say so, leave the fragment, stop --
     never assign a number by hand.
   - Never push. Never merge a red branch: leave the work on the branch, say so,
     and stop. Unfinished is reported as unfinished, not merged and called done.

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know.
```
