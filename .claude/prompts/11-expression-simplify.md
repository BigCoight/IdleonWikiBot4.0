# Dispatch prompt — Task 11

| | |
| --- | --- |
| **Task** | 11 — Logic quality: expressions, input names, honest diffs |
| **Brief** | [`.claude/tasks/11-expression-simplify.md`](../tasks/11-expression-simplify.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready. Absorbs Tasks 12 and 17** (decision 94). Decisions 60–64 settle the simplification forks; decision 22 governs the naming half. |

**Why this model.** Sonnet was right for the simplification half alone. The task
now carries Task 12 as well, which is inference rather than proof, and the whole
risk of the merge is a worker that lets the second half's standards leak into the
first -- applying a *good-looking* inferred name the way it applied a provable
rewrite an hour earlier. Holding two different standards of evidence inside one
task, and knowing which one is in force, is the judgement being paid for.

**Why this effort.** More than a session: nine mechanical rewrites, then a
renderer fix, then an open-ended proposal loop that ends when the maintainer stops
confirming rather than when the code runs. **Land them in that order** -- the
cheap certain work first, so a session that runs short still delivers.

**On the simplification half specifically.** Every transform here is provable and the risky ones were removed by the maintainer's answers: general bracket stripping is out (decision 60), `engine-cast` is out (61), inline conditionals are out (62). What remains is nine mechanical rewrites onto a pass that already exists, with a verification method Task 06 has already proved out. The three genuine traps — prefix-matching an augmented assignment, non-commuting `-` and `/`, and `.indexOf(y) == 0` meaning different things for strings and arrays — are each named in the brief with the negative test that catches them. That is a task Sonnet holds well; Opus would be paying for judgement the answers already removed.

**Why this effort.** A session. Nine transform families over roughly 1,200 sites, but they are small and independent, and `logic/simplify.py` is already the right home. The golden-corpus review is the slow part, and Task 06 left the baseline in place.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim -- it is the Standardised Sub-Agent Prompt Template from
`MASTER_STATE.md` with its fields filled and no step removed.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 11 — Logic quality: expressions, input names, honest diffs
BRIEF: .claude/tasks/11-expression-simplify.md
       .claude/tasks/17-logic-diff-undercount.md   (absorbed, run second)
       .claude/tasks/12-input-naming.md            (absorbed, run third)

Follow these steps in order.

1. READ FIRST, in this order:
   - .claude/standards/coding_style.md
   - .claude/standards/architecture_patterns.md
   - .claude/context/decisions/foundations.md
   - .claude/context/decisions/logic.md
   - .claude/context/state/overview.md
   - .claude/context/state/logic.md
   - your task brief above
   **This list is deliberately short.** The decisions log and the state notes
   are split by subject; these are the parts that govern your task. Read more
   only if something you hit points at it -- `.claude/context/decisions_log.md`
   and `.claude/context/current_state.md` are the indexes.
   Then read the actual source files your brief names. Measure before you
   believe anything: this project has repeatedly found that plausible
   assumptions about the game's data are wrong.

2. ASK CLARIFYING QUESTIONS BEFORE WRITING CODE.
   Architecture is guided personally by the maintainer, who expects a question
   round and sign-off before implementation. Your task brief lists open questions; ask those, plus
   anything you find that the brief did not anticipate. Do not pick a default and
   proceed on a decision that is genuinely the maintainer's.
   If the brief has no open questions and nothing new arises, say so and continue.

3. UPDATE THE DOCS WITH THE ANSWERS.
   Record decisions in .claude/context/decisions_log.md with the reasoning, and
   amend your task brief so it reflects what was actually agreed. The reasoning
   matters more than the decision -- it is what stops the question being reopened.
   If another worker is running at the same time, report your decisions rather
   than numbering them yourself: two workers both claimed number 46 on
   2026-08-24 and it took an audit to catch.

4. BRANCH, THEN EXECUTE.
   Before you change a single file:
       git switch main
       git pull --ff-only 2>/dev/null || true
       git switch -c task-11-<short-slug>
   Work only on that branch. `main` must stay releasable at every moment,
   because a capture taken from it goes into an archive that cannot be
   regenerated -- an in-flight model change once made a comparison report 272
   of 273 cards as changed by the game, when it was our own working tree.

   Execute to the standards you read in step 1. In particular:
   - Fail loudly and fast. Never emit a plausible-looking value in place of a
     real one.
   - Comments explain why this and not the obvious alternative.
   - Match the surrounding code's voice. This codebase reads as one author.
   - Behaviour-preserving moves stay behaviour-preserving. If a test needs
     changing, change it deliberately and say what the new expectation is.
   - No new dependencies without asking.

5. VERIFY. All three must pass, and you must paste the output:
   .venv/Scripts/python.exe -m pytest -q
   .venv/Scripts/python.exe -m ruff check .
   .venv/Scripts/python.exe -m mypy
   For anything touching extraction or export, also confirm the real pipeline
   still runs and report the row and problem counts.

6. UPDATE .claude/MASTER_STATE.md:
   - mark your task done, or record precisely where you stopped and why
   - move any new questions into "Questions outstanding"
   - add anything you discovered to .claude/context/current_state.md, with
     measurements rather than impressions

7. COMMIT ON YOUR BRANCH, THEN MERGE AND RELEASE.
   Everything above must have passed first.
   - Check `git status` and account for every file. Anything you did not mean to
     create does not go in.
   - Write your release fragment, `changes/11-<short-slug>.md`. It is part of
     the same commit. See `changes/README.md` for the format; in short:
         bump: minor   a new capability
         bump: patch   a fix or refactor, exported output byte-identical
         format: true  only if the SHAPE of the exported data changed
     **Measure `format`, do not judge it.** Export the same capture with the old
     code and with yours and compare the keys present. Getting this wrong is what
     made a report claim the game changed 272 cards when it changed one.
     **Never edit `RELEASES.md` yourself** -- it is written on `main`, after the
     merge, and editing it from a branch reintroduces the conflict the fragment
     exists to prevent. You declare a level; the merge assigns the number.
   - One commit on your branch. Write the message the way this repository's
     `git log` already reads: a subject line naming the task, then what changed,
     what you measured, and any decision a reader would otherwise have to
     reverse-engineer. Not a file list. End with a `Co-Authored-By:` trailer
     naming the model you are.
   - Then merge, keeping the branch visible in the history:
         git switch main
         git merge --no-ff task-11-<short-slug>
     If `main` moved while you worked, merge it into your branch first, re-run
     step 5, and only then merge back. A merge that needs conflict resolution is
     a merge that needs the tests run again.
   - Then release:
         python -m cli release
     It consumes your fragment, assigns the number, and appends to `RELEASES.md`.
     If that command does not exist yet, Task 16 has not landed -- say so, leave
     the fragment in place, and stop. Do not assign a number by hand.
   - **Never push.** There is no remote, and whether to have one is still open.
   - **Never merge a red branch.** If step 5 failed, leave the work on the branch,
     say so, and stop. An unfinished task is reported as unfinished, not merged
     and described as done. The branch is exactly what makes stopping safe.

REPORT: what you changed, what you measured, what you deliberately did not do,
and anything you found that the maintainer should know about.
```
