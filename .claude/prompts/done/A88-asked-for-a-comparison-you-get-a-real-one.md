# Dispatch prompt - Task A88

| | |
| --- | --- |
| **Task** | 88 - Asked for a comparison, you get a real one |
| **Brief** | [`.claude/tasks/A88-asked-for-a-comparison-you-get-a-real-one.md`](../../tasks/done/A88-asked-for-a-comparison-you-get-a-real-one.md) |
| **Model** | **Opus** |
| **Effort** | **M** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. **Amends decision 96** -- read it first. |

**Why this model.** The CLI half is mechanical. The app half is not: re-deriving
is the whole pipeline over 23.5 MB of JavaScript and the app answers web
requests, so "just do it" turns a page that silently lies into a page that
silently hangs. And the caution being overturned was written for a real
incident -- 272 cards that had not changed -- so it has to be overturned
precisely, keeping the half that was right.

**Why M.** Three call sites, one flag inverted, one cache rule, one real
question.

**Why now.** It happened today. Capturing 1.21 wrote a changelog whose header
explains what is wrong with it and prints the command to fix it, instead of
running it.

**The traps worth naming at dispatch.**

1. **"Says so" is not the part being removed.** `rederive.py` says which half of
   the old caution was right: *"The half of that which was right is the
   `quietly`."* A run that re-derives must say so **every run**, not only the
   first. Losing that is failing this task, not simplifying it.
2. **Nothing re-derives unasked.** The maintainer was explicit: *"I only want it
   to update if I call on it through the app or the cli."* No sweep, no eager
   rebuild, no background job, no re-deriving on capture unless the command that
   captured was asked for a comparison.
3. **The app cannot simply block.** Say what it does and why; that is the
   judgement, and it is the reason this is not a Sonnet task.
4. **Do not delete decision 96.** Amend it and record what changed. The
   pointing goes; the saying stays.
5. **Superseded cache entries are 768 MB today.** Replace rather than
   accumulate -- but this is `generated/`, so removal is by rule, never a bulk
   delete of a directory you have not enumerated.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 88 - Asked for a comparison, you get a real one
BRIEF: .claude/tasks/A88-asked-for-a-comparison-you-get-a-real-one.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - core/store/rederive.py, the module docstring in full -- it is the argument
     this task rests on, including which half of the old caution was right and
     why an entry recording nothing is stale. `_stale` at :182 is the rule.
   - core/cli/wiki.py:290 -- the shape to copy. It already does this.
   - core/cli/changelog.py:90 -- the flag that inverts, and the reason written
     in its help, which you are changing.
   - core/app/views.py:603 and :657 -- the app's two comparison calls, neither
     of which re-derives or says it did not.
   - core/store/report.py:43 -- `AT_THE_TIME` and `REDERIVED`, both of which
     survive.
   - .claude/context/decisions/archive.md, decision 96 -- what you are amending.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. Every number in the brief is the architect's; re-take them.
   - The cache: each entry's recorded format and renderer against what this code
     writes, and the bytes each holds.
   - **How long one re-derivation actually takes**, timed. The app decision
     rests on it and nobody has the number.
   - Which surfaces compare, and what each does today when the pair disagrees.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides this and expects a question round first.
   - **What the app does while re-deriving**, with your timing behind it.
     Refuse with the reason, offer it, or run it and stream progress.
   - **What the inverted flag is called**, and what it means for someone who
     deliberately wants at-the-time artefacts.
   - **When a superseded entry is removed** -- on write, on read, or by a
     command.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/foundations.md`, with reasoning.
   - **Amend decision 96 in `.claude/context/decisions/archive.md`**, saying what
     changed and why. Do not delete it.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-88-<short-slug> ../wt-88 HEAD
         cd ../wt-88
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.
   - **A worktree checks out almost no `generated/`**, and the cache lives
     there. Verify against the main checkout and say how.

6. EXECUTE, to the standards you read in step 1.
   - **A run that re-derives says so, every run.**
   - **Nothing re-derives unless a command asked for a comparison.**
   - **Both modes survive** -- at-the-time is still reachable and still labelled.
   - **Never bulk-delete a directory.** A superseded entry is removed by the
     rule that identifies it, one at a time, and the run says what it removed.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **`changelog 1.20d 1.21` with no flags, re-derived**, and the header saying
     so. Both are on disk today.
   - **`update` against an older-format predecessor re-deriving** rather than
     warning.
   - **The app's behaviour**, shown.
   - **Two consecutive runs of the same pair**, both saying what they did.
   - **A test that nothing re-derives without a command asking.**
   - **Cache size before and after**, and what was removed.
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A88-<slug>.md`, then commit and stop.
   - `bump: minor`. **`format: false`, `renderer: false`** -- this changes when
     artefacts are rebuilt, not their shape. Say so from the comparison.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push, and never upload.**
   - **Residue goes in `.claude/tasks/<slug>.md` with no number**, and you say so
     in your report. The architect numbers it at merge.

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. **Lead with what the app does**, and with
the timing that decided it.
```
