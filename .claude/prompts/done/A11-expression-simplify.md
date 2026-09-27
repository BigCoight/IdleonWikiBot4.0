# Dispatch prompt — Task A11

| | |
| --- | --- |
| **Task** | 11 — Logic quality: expressions, input names, honest diffs |
| **Brief** | [`.claude/tasks/done/A11-expression-simplify.md`](../../tasks/done/A11-expression-simplify.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready. Absorbs Tasks A12 and A17** (decision 94). Decisions 60–64 settle the simplification forks; decision 22 governs the naming half. |

**Why this model.** Sonnet was right for the simplification half alone. The task
now carries Task A12 as well, which is inference rather than proof, and the whole
risk of the merge is a worker that lets the second half's standards leak into the
first -- applying a *good-looking* inferred name the way it applied a provable
rewrite an hour earlier. Holding two different standards of evidence inside one
task, and knowing which one is in force, is the judgement being paid for.

**Why this effort.** More than a session: nine mechanical rewrites, then a
renderer fix, then an open-ended proposal loop that ends when the maintainer stops
confirming rather than when the code runs. **Land them in that order** -- the
cheap certain work first, so a session that runs short still delivers.

**On the simplification half specifically.** Every transform here is provable and the risky ones were removed by the maintainer's answers: general bracket stripping is out (decision 60), `engine-cast` is out (61), inline conditionals are out (62). What remains is nine mechanical rewrites onto a pass that already exists, with a verification method Task A06 has already proved out. The three genuine traps — prefix-matching an augmented assignment, non-commuting `-` and `/`, and `.indexOf(y) == 0` meaning different things for strings and arrays — are each named in the brief with the negative test that catches them. That is a task Sonnet holds well; Opus would be paying for judgement the answers already removed.

**Why this effort.** A session. Nine transform families over roughly 1,200 sites, but they are small and independent, and `logic/simplify.py` is already the right home. The golden-corpus review is the slow part, and Task A06 left the baseline in place.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim -- it is the Standardised Sub-Agent Prompt Template from
`MASTER_STATE.md` with its fields filled and no step removed.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 11 — Logic quality: expressions, input names, honest diffs
BRIEF: .claude/tasks/done/A11-expression-simplify.md

1. READ, then the source files your brief names.
   - .claude/standards/coding_style.md
   - .claude/standards/architecture_patterns.md
   - .claude/context/decisions/foundations.md
   - .claude/context/decisions/logic.md
   - .claude/context/state/overview.md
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
       git switch -c task-11-<short-slug> 2>/dev/null || git switch task-11-<short-slug>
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
   - Write changes/A11-<short-slug>.md, in the same commit; format in
     changes/README.md. `bump: minor` for a new capability, `patch` for a fix or
     refactor. `format: true` only if the SHAPE of the exported data changed --
     measure that by exporting one capture with old code and new and comparing
     the keys, do not judge it (decision 96). Never edit RELEASES.md yourself.
   - One commit. Subject names the task; body says what changed and what you
     measured, not which files. `Co-Authored-By:` trailer naming your model.
   - git switch main && git merge --no-ff task-11-<short-slug>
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
