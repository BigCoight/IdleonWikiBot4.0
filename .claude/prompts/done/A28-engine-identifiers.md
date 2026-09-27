# Dispatch prompt - Task A28

> **FOLDED INTO TASK 27 (decision 94). Do not dispatch this.**
> Dispatch [`27`](../../prompts/done/A27-computed-indices.md) -- it carries all five parts.

---


| | |
| --- | --- |
| **Task** | 28 - Make the rendered logic readable |
| **Brief** | [`.claude/tasks/A28-engine-identifiers.md`](../../tasks/done/A27-computed-indices.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready, queueable.** Part A: 673 engine-identifier sites, most untracked by the residue count. Part B: 182 mangled loop headers across 121 rules. |

**Why this model.** Part B is the hardest transform left in the logic. Hoisting
an initialiser out of a C-style loop header changes structure, and a wrong hoist
changes meaning while still reading perfectly -- in the maintainer's own specimen
`t` is assigned from `e++` and then reassigned from `len(...)` in the same
header, so a plausible reading of it is wrong. The two largest residue categories
were left out of scope twice for this reason, and the golden-corpus review is the
only thing between a good pass and a corpus that lies. Part A carries the quieter
trap: the residue count does not track `c.`, `u.` or a constructor, so fixing
them without first counting them would look like a clean sweep of a number that
never included them.

**Why this effort.** More than a session. A residue category set, a receiver
rendering checked against the bundle, a loop transform, and a hand review of the
whole corpus.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 28 - Make the rendered logic readable
BRIEF: .claude/tasks/done/A27-computed-indices.md

1. READ, then the source files your brief names.
   - .claude/standards/coding_style.md
   - .claude/standards/architecture_patterns.md
   - .claude/context/decisions/foundations.md
   - .claude/context/decisions/identification.md
   - .claude/context/decisions/logic.md
   - .claude/context/state/overview.md
   - .claude/context/state/assets.md
   - .claude/context/state/logic.md
   - .claude/context/decisions/app.md
   - That list is complete. `decisions_log.md` and `current_state.md` are indexes.
   - Measure before you believe anything. Plausible assumptions about this game's
     data have been wrong repeatedly, and confidently.
   - Read narrowly: `grep -n` to locate, `sed -n` for the span. Whole files only
     when you will rewrite them; `grep "def test_"` beats reading test bodies.
     The source is ~293,000 tokens and will not fit.

2. ASK BEFORE WRITING CODE.
   - The maintainer guides architecture and expects a question round first.
   - Ask your brief's open questions, plus anything it did not anticipate.
   - **Show every option; do not describe it.** A question is one real input and
     what each option would produce from it, side by side. Take the input from
     the actual corpus, never an invented one -- a made-up example hides exactly
     the awkward cases the question is about.
   - **Say which you would choose and why**, then let it be overruled. A bare
     menu makes the reader do the work twice: infer what each option means, then
     decide.
   - A question that cannot be shown that way is usually two questions, or one
     you have not finished thinking about. Split it or answer it yourself.
   - Never default past a decision that is theirs. Nothing open? Say so, carry on.

3. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/<subject>.md`, **with the reasoning**;
     that is what stops a question being reopened. Amend your brief to match.
   - Another worker live? Report decisions, do not number them -- 46 was claimed
     twice.
   - What the game's data cannot settle -> `docs/questions-for-the-developer.md`.

4. WAIT YOUR TURN, THEN BRANCH.
   - **One working tree**, so a second worker waits rather than running beside
     you: `git switch` carries a live task's files across, and five tasks lost
     their branch that way. Clear only when both print nothing:
         git status --porcelain
         git branch --list 'task-*' --no-merged main
   - Busy means **queued, not blocked**. Say what you wait for, then re-check on
     waking -- several may be queued and one wins:
         while [ -n "$(git status --porcelain)$(git branch --list 'task-*' --no-merged main)" ]; do sleep 60; done
   - Branch (safe to re-run; also recovers a lost branch). Never `git switch main`
     holding uncommitted work:
         git switch -c task-28-<short-slug> 2>/dev/null || git switch task-28-<short-slug>

5. EXECUTE, to the standards you read in step 1.
   - A behaviour-preserving move stays behaviour-preserving. A test that must
     change, changes deliberately, and you say what the new expectation is.
   - **Commit to your branch as you go**, whenever a piece is green -- do not
     save it all for step 8. Uncommitted work is the only kind that can be lost,
     and a branch switch carries it somewhere you did not mean. One task nearly
     lost its last increment this way: it stashed instead, then merged and
     released without it.
   - **Files in the tree that are not yours: leave them exactly alone.** Do not
     commit, stash, `git clean`, or move them. Say in your report that they were
     there. The task that stashed a stray file also swept its own work in and
     did not notice.

6. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - Touching extraction or export? Run the real pipeline and report its row and
     problem counts.

7. UPDATE `.claude/MASTER_STATE.md` -- your task's row, any new questions.
   - Measurements go to `.claude/context/state/<subject>.md`.

8. COMMIT, MERGE, RELEASE. Only if step 6 passed.
   - **`git branch --show-current` must not say `main`.** If it does, stop and run
     step 4's command.
   - `git status`: account for every file, and `git stash list` must not hold
     any of your work. Anything not yours stays where it is.
   - Write `changes/A28-<short-slug>.md` in the same commit (format in
     `changes/README.md`):
         bump: minor    a new capability
         bump: patch    a fix or refactor
         format: true   ONLY if the SHAPE of exported data changed
   - **`format: true` matters most**: a field added or removed, a key renamed, a
     type altered -- anything making today's export differ in shape from
     yesterday's. **Measure it** (export one capture with old code and new,
     compare the keys); do not judge it. It bumps `format_version`, the only
     thing that lets a later comparison warn instead of reporting our model
     change as the game's (decision 96).
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - One commit. Subject names the task; body says what changed and what you
     measured, not which files. End with `Co-Authored-By:` naming your model.
   - Merge, then release. If `main` moved, merge it into your branch first and
     re-run step 6:
         git switch main && git merge --no-ff task-28-<short-slug>
         python -m idleonwikibot release
   - **Never push** -- the architect pushes and handles releases. **Never merge a
     red branch**: leave the work on it, say so, stop. Unfinished is reported as
     unfinished, not merged and called done.

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know.
```
