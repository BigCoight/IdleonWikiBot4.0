# Dispatch prompt - Task A43

| | |
| --- | --- |
| **Task** | 43 - Patch day, and the first live test of the naming scheme |
| **Brief** | [`.claude/tasks/A43-the-first-patch-since-everything-changed.md`](../../tasks/done/A43-the-first-patch-since-everything-changed.md) |
| **Model** | **Opus** |
| **Effort** | **M** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Task A42 merged at 4.43.0 and the tree is clear. The build is already installed; no steamcmd needed. |

**Why this model.** Running the commands is mechanical. **Reading the output is
not**, and this particular patch is the hardest reading this project has offered:
every capture is stamped `formatVersion: 3` and the code is now `5`, so Tasks A33
and 37's own rewrites of the rendered logic sit between the two sides. A plain
changelog will show a large diff that is **entirely ours**. A worker that reports
it as a patch has published a fiction; a worker that dismisses the whole report
has thrown away the real changes inside it. Telling those apart is the judgement
this task is.

**Why this effort.** A session. `update` is one command and the suite is short;
the time goes into the two changelog readings and into saying which is which.

**What makes it worth dispatching now rather than later.** Task A40's Rule 3 --
the build names itself from `RANDOlist`, a hotfix takes the next unused letter --
shipped hours ago and **has never seen a real patch**. This one is the test, and
the answer is knowable in advance: the new bundle still states `v1.20`, so the
scheme should say `1.20c`. Measured before the brief was written, so the worker
has something to be wrong against.

**The two risks worth naming at dispatch.**

1. **A wrong label reaches a committed archive.** `--force` exists, but undoing
   one is a commit to revert and a `versions.toml` row to unpick. If the
   inference does not say `1.20c`, stop before capturing.
2. **Reporting our own format drift as the game's patch.** This is
   `state/findings.md`'s second pattern in its purest form.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 43 - Patch day, and the first live test of the naming scheme
BRIEF: .claude/tasks/A43-the-first-patch-since-everything-changed.md

1. READ, then the source files your brief names.
   - .claude/standards/coding_style.md
   - .claude/context/decisions/foundations.md
   - .claude/context/decisions/archive.md -- 27, 88, 90 and 96: the hash is the
     identity, the label is data, a capture is at-the-time, and what the format
     version is for. This task is 96's first live firing.
   - .claude/context/decisions/app.md -- Task A40's five CLI rules, which this is
     the first patch to exercise.
   - .claude/context/state/findings.md -- read "The patterns that keep repeating"
     FIRST, then the patch-day section under it. That is the last time this was
     done and three of the four patterns are live in this task.
   - .claude/context/state/overview.md for the counters you will re-measure.
   - idleonwikibot/core/store/stated_version.py -- what the naming test turns on.
   - That list is complete. `decisions_log.md` and `current_state.md` are indexes.
   - Measure before you believe anything. Plausible assumptions about this
     game's data have been wrong repeatedly, and confidently.
   - Read narrowly: `grep -n` to locate, `sed -n` for the span.

2. WAIT YOUR TURN, THEN BRANCH. Do this before running anything that writes.
   - **One working tree.** A capture taken during another task's work once
     baked a half-ported export into the archive, so this runs even though the
     tree was clear when the task was written. Clear only when both print nothing:
         git status --porcelain
         git branch --list 'task-*' --no-merged main
   - Busy means **queued, not blocked**. Say what you wait for, then re-check:
         while [ -n "$(git status --porcelain)$(git branch --list 'task-*' --no-merged main)" ]; do sleep 60; done
   - Branch (safe to re-run). Never `git switch main` holding uncommitted work:
         git switch -c task-43-<short-slug> 2>/dev/null || git switch task-43-<short-slug>

3. GREEN BEFORE, GREEN AFTER. Run the suite before you capture anything:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - A patch can break a repository, and that is **news rather than a fault** --
     but only if you know the tree was green going in.

4. NAME THE BUILD, AND LET IT NAME ITSELF.
   - Run `python -m idleonwikibot game` and paste it.
   - Run `update` with **no `--version`**. That is the test.
   - **It must say `1.20c`.** The new bundle still states `v1.20`, so it is a
     third hotfix and the next unused letter is `c`. If it says anything else --
     `1.22` from the `_back_to_work_on_v1.22` teaser, `1.21`, a bare hash --
     **stop before it captures** and report what it produced and why.
   - Confirm three things that have never fired together: the banner was found by
     shape and not by index; `capture()` accepted `1.20c` against a stated `1.20`
     by the hotfix-suffix rule; `next_label` offered `c` off the three labels that
     exist rather than off a count.

5. THE TWO READINGS, AND SAY WHICH IS WHICH.
   - Every capture is stamped `formatVersion: 3`; the code is now `5`. Tasks A33
     and 37 rewrote how the logic renders -- counters renamed to `index`, ladders
     unfolded, `while`, `not`, `+= 1`, brackets dropped.
   - So run `changelog 1.20b 1.20c` **and** `changelog 1.20b 1.20c --rederive`,
     and report both. **The plain one will show a large diff that is ours, not
     the game's.** Do not report it as a patch and do not throw the whole thing
     away -- the real changes are inside it.
   - **Say whether the format warning actually fired.** If it did not, that is a
     finding worth more than the patch report.

6. THE REST OF THE SUITE.
   - The four diffs individually; `images`; `sprites --report`; `export`;
     `validate`; `commands`.
   - **Run bare `export` and bare `logic` at least once** -- Rule 4 says they
     default to the newest capture. Confirm they pick `1.20c` and say so. That is
     Rule 4's first live test.
   - Watch for what only a new build stresses: a newly *failing* section (the
     only result here that is a defect rather than news), a `typeGen` no model
     claims, a sprite sheet with no derivable grid, a new `_customBlock_` the
     corpus does not cover.

7. VERIFY, AND RE-MEASURE.
   - The three checks from step 3, green again.
   - `archive list` shows `1.20c` newest, with `bundle+pak`.
   - `generated/exported/latest/` refreshed; its `git diff` is the patch.
   - Re-state every counter -- repositories, rows, problems, rules, assets named,
     `_customBlock_` coverage. **A patch moves all of them and the board's
     numbers are from 1.20b.**

8. DO NOT FIX WHAT THIS TURNS UP.
   - Report a defect and let it be scoped. **A patch day that also changes the
     code cannot say which of the two moved a number.**
   - Measurements go to `.claude/context/state/` -- the file whose subject they
     are, replacing the number they supersede rather than appending beside it.
   - Update `.claude/MASTER_STATE.md`: your row, the counters, any new questions.

9. FINISH: write `.claude/changes/A43-<slug>.md`, then commit, merge and release.
   - `bump: minor` -- a capture is a new capability of the archive.
   - **`format: false`** unless you changed code, which this task should not.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
         git switch main && git merge --no-ff task-43-<short-slug>
         python -m idleonwikibot release
   - **Never push.** The architect pushes.

Lead your report with the naming scheme, because that is what was asked. Then the
patch: what the game changed, kept separate from what we changed. Then anything
that broke.
```
