# Dispatch prompt - Task A99

| | |
| --- | --- |
| **Task** | 99 - A re-derived capture is the same capture |
| **Brief** | [`.claude/tasks/A99-a-re-derived-capture-is-the-same-capture.md`](../../tasks/done/A99-a-re-derived-capture-is-the-same-capture.md) |
| **Model** | **Opus** |
| **Effort** | **M** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. **Absorbs tasks A96 and A97.** |

**Why this model.** One fault is a non-total sort whose effect appears in one
rule of 1,497 and only sometimes; the other is a race whose effect is a
plausible-looking cache entry. Both are the kind that a green suite and a
successful-looking run will happily report as fine, and both need measurement
rather than reasoning to close.

**Why M.** Two small changes and a lot of re-deriving to prove them. A single
re-derivation is about 144 seconds, so budget for the runs.

**Why now.** Task A88 made every surface re-derive on demand. Everything now
rests on re-derivation being reproducible, and it is not.

**The traps worth naming at dispatch.**

1. **Fix the race before trusting any determinism measurement.** A worker
   chasing the sort while a second process can be writing the same directory is
   chasing ghosts. The order matters and it is not the order the brief lists
   them in.
2. **Two matching runs prove nothing here.** Run one and two agreed and run
   three did not. Say how many runs you did.
3. **The renderer bump is expected, not a failure.** Changing the rendered text
   puts every archived capture behind and makes the next comparison re-derive
   both sides once. That is correct and 88 already handles it. Do not contort
   the fix to avoid it.
4. **`sorted(key=len)` is the suspect, not the proven cause.** 96 says so
   plainly: `_units` and `counted` are deterministic, so the varying order is
   upstream. If a total order does not fix it, the finding is what else is
   moving -- and that is a better result than a green run you cannot explain.
5. **The standing test is the deliverable, not the two fixes.** Task A48 made the
   GIFs deterministic and that lesson stayed in one file, which is why this
   defect reappeared in rule rendering. A worker who fixes both faults and
   leaves no test has done the visible half. Mark it `slow`; the project already
   uses `slow` and `archive` for exactly this.
6. **A lock is the worse fix for the race.** The second run would wait five
   minutes or refuse, and refusing is what the page is trying not to do.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 99 - A re-derived capture is the same capture
BRIEF: .claude/tasks/A99-a-re-derived-capture-is-the-same-capture.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - **.claude/tasks/done/A96-one-rule-in-1497-is-not-reproducible.md** and
     **.claude/tasks/done/A97-two-runs-can-build-one-cache-entry-at-once.md** --
     the two findings, with their measurements and their proposed first steps.
   - core/logic/simplify_hoists.py -- `_repeated_reads`, and what else in that
     module could carry an order.
   - core/store/rederive.py -- `_run_pipeline`, `_complete`, `_stale`,
     `_remove_entry`.
   - core/app/runner.py -- `claim`, and why its lock is the app's alone.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. Every number in the briefs is somebody else's; re-take them.
   - **Fix the race first**, then measure determinism. In that order.
   - Re-derive one bundle enough times to say something -- two agreeing runs is
     what hid this. Record every hash.
   - `DungAction.SwitchActivated` specifically, which is the rule that moved.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides this and expects a question round first.
   - **Where the varying order actually comes from**, with the evidence. A total
     order on the sort may hide it rather than fix it, and those are different.
   - **How the entry is made atomic**, shown as a diff.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/foundations.md`, with reasoning.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-99-<short-slug> ../wt-99 HEAD
         cd ../wt-99
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.
   - **Write only inside your own worktree.**
   - **A worktree checks out almost no `generated/`**, and re-derivation needs
     the archive. Verify against the main checkout and say how.

6. EXECUTE, to the standards you read in step 1.
   - **The race first, then the sort.**
   - **Leave a standing test that derivation is a pure function of its inputs**,
     marked `slow`. Two derivations of one bundle, byte-compared, run by the
     suite. This is the deliverable; the two fixes are what it catches today.
   - **No exclusive lock on the entry directory.**
   - **Do not weaken a comparison to make it agree.** The point is that the text
     is the same, not that the diff is empty.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **The standing test, and its output** -- the thing that stops the next
     instance being found by a reader noticing a wrong number.
   - **One bundle re-derived N times, byte-identical**, with N stated and every
     hash pasted.
   - **The same with a second run racing it** -- the test this merge exists for.
   - **`DungAction.SwitchActivated` identical every run.**
   - **Whether the sort was the only non-determinism**, answered from
     measurement. If not, what else.
   - **A killed run leaves something no reader mistakes for an entry**, shown.
   - **`renderer:` measured and declared.**
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A99-<slug>.md`, then commit and stop.
   - `bump: patch` unless something exported moved. **`format:` measured.**
     **`renderer:` measured** -- it very likely moved, and that is expected.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push, and never upload.**
   - **Residue goes in `.claude/tasks/<slug>.md` with no number**, and you say so
     in your report. The architect numbers it at merge.

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. **Lead with how many times you re-derived
and what you got**, because that is the only thing that settles this.
```
