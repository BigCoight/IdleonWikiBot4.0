# Dispatch prompt - Task 46

| | |
| --- | --- |
| **Task** | 46 - Sixty tests are the whole suite |
| **Brief** | [`.claude/tasks/46-sixty-tests-are-the-whole-suite.md`](../tasks/46-sixty-tests-are-the-whole-suite.md) |
| **Model** | **Opus** |
| **Effort** | **M** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Independent of Tasks 44 and 45 -- it touches `tests/`, `pytest.ini` and the dispatch template, and neither of them does. |

**Why this model.** The mechanical half is straightforward: a session fixture, a
marker, a sampling rule. The half that is not is deciding **what may be sampled
without the check ceasing to be a check** -- and this suite's slowest members are
precisely the ones that have caught real defects. `test_monster_sheets` is the
test decision 140 credits with finding **58 sheets named after the wrong
monster**. A worker optimising for wall time can make this suite fast and useless
in an afternoon, and every number in the report will look like progress.

**Why this effort.** A session. Fewer than 60 tests are 90% of the runtime and
three of the four causes are shape rather than substance.

**The measurement that scopes it**: 2,173 tests take 213s; **1,931 of them take
34s.** One test function is parametrised over all 50 captures and costs ~57s, and
its own docstring calls that growth a feature -- it was written when the archive
held one capture.

**Two things are settled** (maintainer, 2026-08-30): **`pytest-xdist` is
approved**, and `test_monster_sheets` and the all-captures `test_export` **do not
need to run often**. That removes the largest question this task would have had
and replaces it with an ordering rule: **parallelism is lossless and sampling is
lossy, so parallelise first, re-measure, and only sample what is still slow.** At
24 cores the 50-capture export may cost three seconds and need no sampling at
all.

**The three risks worth naming at dispatch.**

1. **Making the suite fast by making it test less.** The brief's hard constraint,
   and the verification step demands a broken repository still fail the sampled
   run. **"Runs less often" must be a schedule, not a deletion** -- a check that
   runs on no occasion is a deleted check with extra steps.
2. **Marking a test `slow` because it is inconvenient.** The marker means *needs
   real game data*. A marker meaning "I did not want to wait" is worthless within
   a month.
3. **Fixing the tests and not the template.** The dispatch template tells every
   worker to run the full suite at least twice. That is the cause of the
   complaint, and leaving it means nothing changes.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 46 - Sixty tests are the whole suite
BRIEF: .claude/tasks/46-sixty-tests-are-the-whole-suite.md

1. READ, then the source files your brief names.
   - .claude/standards/coding_style.md -- its testing section.
   - .claude/context/decisions/foundations.md -- the test-suite section: the
     session fixture, the narrowed exception, why the marker lives in pytest.ini,
     and why pytest-xdist was refused. Part C revisits that last one.
   - .claude/context/decisions/archive.md -- decision 168, why the export test
     asks the archive rather than naming labels, and what it cost when it was
     pinned instead. **Do not undo that.**
   - .claude/context/decisions/identification.md -- decision 140, what
     `test_monster_sheets` is for and the 58 wrong names it caught.
   - .claude/MASTER_STATE.md's prompt template -- the steps that run the suite.
   - tests/conftest.py, pytest.ini.
   - That list is complete.
   - Measure before you believe anything.
   - Read narrowly: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. The brief's table is one run and two suites overlapped on the
   machine while it was taken, so treat the absolute numbers as a hypothesis and
   the ordering as the finding.
         .venv/Scripts/python.exe -m pytest -q --durations=30
   - Establish the split yourself: how long the whole suite takes, and how long
     it takes without the expensive files. Report both.
   - **For each of the top twenty, say what it is protecting.** That list is what
     the rest of the task is judged against, and a test whose value you cannot
     state is one you are about to break.

3. ASK BEFORE CHANGING ANYTHING.
   - The maintainer guides architecture and expects a question round first.
   - **Show every option; do not describe it.** For the 50-capture
     parametrisation, show the actual sampling rules under consideration, the
     seconds each costs, and **what each one stops catching**. For the marker
     vocabulary, show the real commands and their real times.
   - **xdist is approved, so the open question is the distribution mode.**
     `--dist loadfile` protects the 14-second session fixtures by keeping a
     file's tests on one worker -- **and pins all 50 export cases to one worker
     too, so that file becomes the critical path.** The two wants collide on
     exactly that file, and the export cases do not need the decipherer.
     **Measure `load`, `loadfile` and `loadscope` rather than reasoning about
     them.**
   - **Ask how "runs when its subject moves" should be expressed** -- a marker
     the patch-day step selects, a command the template names, or both -- and
     say what a person has to remember. **A rule nobody has to remember beats
     one they do.**
   - **Say which you would choose and why**, then let it be overruled.
   - Never default past a decision that is theirs.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/foundations.md`, with the reasoning.
   - Another worker live? Report decisions, do not number them.

5. WAIT YOUR TURN, THEN BRANCH.
   - **One working tree.** Clear only when both print nothing:
         git status --porcelain
         git branch --list 'task-*' --no-merged main
   - Busy means **queued, not blocked**. Say what you wait for, then re-check:
         while [ -n "$(git status --porcelain)$(git branch --list 'task-*' --no-merged main)" ]; do sleep 60; done
   - Branch (safe to re-run). Never `git switch main` holding uncommitted work:
         git switch -c task-46-<short-slug> 2>/dev/null || git switch task-46-<short-slug>

6. EXECUTE, to the standards you read in step 1.
   - **Parallelise before you sample.** Sampling loses coverage and xdist does
     not; measure what is still slow after `-n auto` before writing any sampling
     rule. If nothing needs sampling, that is the result.
   - **The rule that governs this task: no test may be deleted, weakened, or made
     to assert less in order to be faster.** Speed comes from how often a check
     runs and how much data it runs over, never from what it asserts. If a check
     genuinely has to go, that is a finding to report, not a change to make.
   - **Where a full sweep becomes a sample, the full sweep stays one documented
     command**, and you name it.
   - **A sample that cannot fail is not a test.** Break a repository on purpose,
     show the sampled export run fails, put it back. Paste both.
   - **`ImageCache()` built three times is a shape, not a cost.** A session
     fixture changes no assertion; measure it before and after.
   - **The `slow` marker means "needs real game data or a real archive".** Extend
     it to the tests that actually meet that description -- it covers three
     today. Do not use it to mean "slow and I did not want to wait".
   - **Change the dispatch template in `MASTER_STATE.md` in the same task.** A
     fast default for the loop, area-scoped runs (`tests/` is 79 files named
     after what they cover), and the full suite once before the merge. Without
     this the complaint is unaddressed however fast the suite gets.
   - **Commit as you go**, by cause rather than in one sweep.
   - **Files in the tree that are not yours: leave them exactly alone.**

7. VERIFY.
   - **The full suite passes and the test count has not fallen.** Paste it before
     and after. A count that drops means something was removed.
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - Paste the fast loop command and its time, and the full-sweep command and
     its time.
   - `test_monster_sheets` timed before and after.
   - Say how many tests carry `slow` now, against three today.
   - Paste the broken-repository check from step 6.

8. UPDATE `.claude/MASTER_STATE.md` -- your row, the template, any new questions.
   - Timings go to `.claude/context/state/structural.md`.

9. FINISH: write `.claude/changes/46-<slug>.md`, then commit, merge and release.
   - `bump: patch` -- no capability changes. **`format: false`.**
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
         git switch main && git merge --no-ff task-46-<short-slug>
         python -m idleonwikibot release
   - **Never push.** The architect pushes. **Never merge a red branch.**

Report what you chose not to speed up, and why, in the same detail as what you
did. A suite that is fast and still catches the 58 wrong names is the
deliverable.
```
