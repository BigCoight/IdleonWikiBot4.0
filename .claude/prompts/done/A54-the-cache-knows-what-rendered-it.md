# Dispatch prompt - Task A54

| | |
| --- | --- |
| **Task** | 54 - The cache knows what rendered it |
| **Brief** | [`.claude/tasks/A54-the-cache-knows-what-rendered-it.md`](../../tasks/done/A54-the-cache-knows-what-rendered-it.md) |
| **Model** | **Sonnet** |
| **Effort** | **S** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** May take a worktree. |

**Why this model.** The cause is found, proved and handed over with a
reproduction that takes one command. The judgement in it is small and the brief
names it: what to do with cache entries that predate the stamp. This is the rare
one where Opus buys nothing.

**Why S.** Two counters already exist and are already stamped onto the entry.
Nothing reads them back. The fix is a comparison at a known line.

**Why now.** It defeats a feature that shipped four hours ago, and it defeats it
silently -- the run prints `already re-derived, reading the cache` and hands back
a number that is wrong by two orders of magnitude.

**The traps worth naming at dispatch.**

1. **Do not fix this by clearing the cache.** Re-deriving is the whole pipeline
   over 23.5 MB of JavaScript; the cache is what makes the second comparison
   cheap, and a fix that throws it away has traded one defect for a slow tool.
2. **Do not widen when re-derivation fires.** Task A52 deliberately kept it asked
   for rather than automatic in the general case. This is about a stale entry
   being served, not about when the feature triggers.
3. **The measurement is the acceptance test.** 16-and-91 against 1-and-0 on the
   same pair. A worker that fixes the comparison but cannot reproduce those
   numbers has not confirmed the fix.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 54 - The cache knows what rendered it
BRIEF: .claude/tasks/A54-the-cache-knows-what-rendered-it.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - .claude/context/decisions/archive.md -- Task A52's decisions on the two
     counters and on when re-derivation fires. You are not revisiting them.
   - core/store/rederive.py, whole file. It is short, you are changing its
     cache, and its own docstring at :155 names this failure on another axis.
   - core/store/release.py -- where `format_version` and `renderer_version`
     come from.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. REPRODUCE BEFORE YOU FIX. The cause is handed to you; confirm it yourself.
         .venv/Scripts/python.exe -m idleonwikibot changelog 1.20c 1.20d
     Then delete `generated/cache/rederived/9772dd7f002f` and run it again.
   - The two runs must differ. **If they do not, stop and say so** -- something
     has already rebuilt the entry and your baseline is gone; rebuild a stale
     one deliberately before going further.
   - `generated/` is regenerable by design, so deleting a cache entry is safe.
     Deleting anything under `archive/` is not, and is not part of this task.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides architecture and expects a question round first.
   - **The question is what to do with entries already on disk that carry no
     stamp.** Treating unstamped as stale is the safe reading and costs a
     rebuild; treating it as current reproduces this bug exactly once more.
     Say which you would choose and why, then let it be overruled.
   - Bring what a rejected entry should print. Silence is what made this
     expensive to find.

4. RECORD THE ANSWER.
   - Decision -> `.claude/context/decisions/archive.md`, with the reasoning.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-54-<short-slug> ../wt-54 HEAD
         cd ../wt-54
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.

6. EXECUTE, to the standards you read in step 1.
   - The entry is already stamped at `rederive.py:128-129`. Nothing reads it
     back. **Read it back at the hit test rather than stamping it twice.**
   - **The cache stays valuable.** A fix that rebuilds more than it must has
     made the tool slow to remove a wrong number; both are defects.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **`changelog 1.20c 1.20d` reports 1 changed repository and 0 changed rules,
     on a cold cache and on a warm one.** Paste both.
   - **A pre-bump entry is rejected rather than served** -- paste the run and
     what it printed.
   - **A current entry is still reused.** Paste the run that proves the cache
     still saves the pipeline.
   - The test count has not fallen, and there is a new test that would have
     caught this: an entry stamped with an older renderer is not served.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row, any new questions.

9. FINISH: write `.claude/changes/A54-<slug>.md`, then commit and stop.
   - `bump: patch`. **`format: false`, `renderer: false`** -- this changes what
     is served from a cache, not how anything is rendered. If you find otherwise,
     measure it and say so rather than declaring either flag on a guess.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push.** **Never merge a red branch.**

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know.
```
