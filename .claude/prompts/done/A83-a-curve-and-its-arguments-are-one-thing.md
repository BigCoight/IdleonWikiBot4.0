# Dispatch prompt - Task A83

| | |
| --- | --- |
| **Task** | 83 - A curve and its arguments are one thing |
| **Brief** | [`.claude/tasks/A83-a-curve-and-its-arguments-are-one-thing.md`](../../tasks/done/A83-a-curve-and-its-arguments-are-one-thing.md) |
| **Note** | [`.claude/notes/curves-across-the-models.md`](../../notes/curves-across-the-models.md) — the survey, read it first |
| **Model** | **Opus** |
| **Effort** | **M** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. |

**Why this model.** The six substitutions are mechanical. Everything else is a
judgement with a wrong answer that looks right: whether `StampData`'s nine other
values are a second curve, which of two duplicate abstractions survives, whether
a curve prints as one changelog line, and — the one that matters — **not**
converting the 3,196 rows that look identical and are not.

**Why M.** Task A79 wrote the survey with its counts, so the discovery half is
already paid for. Six repositories, one model decision, one rendering decision.

**Why now.** 79 did this once for `Bubble` and the maintainer asked for the rest
in the same breath. `Scaling` already lives in `models/common/` waiting for it.

**The traps worth naming at dispatch.**

1. **Group C is not yours. 3,196 rows across 52 repositories carry `x1`, `x2`
   and upward with nothing naming a function.** They look exactly like Group A
   and are not. Converting one is the invented meaning this task exists to
   prevent -- decision 22, and the largest single way to get this wrong.
2. **The test is whether the game or the wiki names them**, never whether a name
   can be thought of. 79 named the card's `x1`/`x2` because `{{InfoCard}}`
   publishes them; it left the bubble's alone because nothing does.
3. **`ChapterBonus`'s `x3`-`x6` are not the curve.** Only `x1`, `x2` and
   `scaling` are. The other four stay until something says what they are.
4. **`wiki-changes --rebuild` when checking a page on a branch.** The cache is
   keyed on the format and renderer versions, both assigned at merge, so a
   branch that changed a model is otherwise served pages built before the change
   and you will read them as if they were yours.
5. **`formula.Bonus` is imported by nothing but its own tests.** It is not
   background you must preserve -- it is one of the two things you are choosing
   between.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 83 - A curve and its arguments are one thing
BRIEF: .claude/tasks/A83-a-curve-and-its-arguments-are-one-thing.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - **.claude/notes/curves-across-the-models.md -- the survey, first and in
     full.** It was written by the task that made this change once and carries
     the counts, the two decisions and what the change costs.
   - models/common/scaling.py -- the model.
   - models/formula.py -- `Bonus`, the same idea, held by nothing.
   - models/world2/bubble.py and repos/world2/bubble_repo.py -- the worked
     example: what moves to the repository and what the field becomes.
   - models/card/card.py -- the contrast, where the values *were* nameable.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. Every number in the note is task A79's; re-take them.
   - Group A's six repositories and their row counts.
   - How many of each repository's curves `formula.is_known` reads.
   - **Read one converted row end to end** -- export, changelog line, wiki page
     -- before converting a second.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides this and expects a question round first.
   - **`StampData`'s nine other values**: a second curve with its own
     vocabulary, or nine values that stay. Say which and why.
   - **`Scaling` or `formula.Bonus`** -- which survives, and what happens to the
     other. One of them.
   - **`Meta.leaf` on `Scaling`**, shown as a rendered changelog line for a
     changed curve, before and after -- not described.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/foundations.md`, with reasoning.
   - Group B's two -> `reports/questions-for-the-developer.md`, with their
     counts. They are questions, not edits.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-83-<short-slug> ../wt-83 HEAD
         cd ../wt-83
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.
   - **A worktree checks out almost no `generated/`.** Verify against the main
     checkout's data and say how.

6. EXECUTE, to the standards you read in step 1.
   - **Group A only. Group C is not converted** -- 3,196 rows that look the same
     and name no function.
   - **One repository at a time**, its row count checked before the next.
   - **`ChapterBonus`'s `x3`-`x6` stay.**
   - **A name comes from the game or the wiki, never from what sounds right.**
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **Six repositories converted, each with its row count before and after.**
   - **A changed curve's changelog line, before and after**, with `Meta.leaf`
     settled.
   - **Which of `Scaling` and `Bonus` went**, and proof nothing still imports
     the dead one.
   - **Group C untouched** -- how you checked.
   - **`format` measured** against a full export either side, not assumed.
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A83-<slug>.md`, then commit and stop.
   - `bump: minor`. **`format:` measured** -- the export shape changes, so say
     so from the comparison. **`renderer: false`** unless you touched the logic
     renderer.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push, and never upload.**
   - **Residue goes in `.claude/tasks/<slug>.md` with no number**, and you say so
     in your report. The architect numbers it at merge.

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. **Say what you did not convert and why** --
that restraint is half of this task.
```
