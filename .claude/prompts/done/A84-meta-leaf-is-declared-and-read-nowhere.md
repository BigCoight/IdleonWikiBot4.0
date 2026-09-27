# Dispatch prompt - Task A84

| | |
| --- | --- |
| **Task** | 84 - `Meta.leaf` is declared 27 times and read nowhere |
| **Brief** | [`.claude/tasks/A84-meta-leaf-is-declared-and-read-nowhere.md`](../../tasks/done/A84-meta-leaf-is-declared-and-read-nowhere.md) |
| **Model** | **Sonnet** |
| **Effort** | **S** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. Task A83's residue. |

**Why this model.** Both outcomes are small edits. The judgement -- whether the
key was meant to do something or was always decoration -- is the maintainer's,
and the brief asks for it as a question rather than assuming either way.

**Why S.** One accessor, one key, 27 declarations across 26 files.

**Why now.** 83 was sent to decide whether `Scaling` should declare it and found
the key does nothing at all. Every declaration added from here is another one to
unpick.

**The traps worth naming at dispatch.**

1. **Deleting is not obviously right.** 27 models declared it, which is 27
   authors saying *this thing is one value, not a container*. That intent may be
   worth wiring up rather than throwing away -- find out what it was for before
   proposing to remove it.
2. **The test proves the accessor, not the behaviour.** `test_model_base.py`
   asserts `is_leaf()` returns True with the key and False without. That passed
   through all 27 declarations while the key changed nothing, so a green suite
   says nothing here.
3. **83 measured the rendering already.** A changed curve prints as one line
   from `SAID`, byte-identical with `leaf = True` and without. Do not re-derive
   that conclusion; extend it to the other 26.
4. **If it gets wired up, that is a changelog behaviour change** and `format`/
   pages move. Measure rather than assume.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 84 - `Meta.leaf` is declared 27 times and read nowhere
BRIEF: .claude/tasks/A84-meta-leaf-is-declared-and-read-nowhere.md

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - models/base.py -- `META_KEYS`, `is_leaf`, and the comment saying why `Meta`
     is read with getattr rather than declared on the base.
   - core/diff/presentation.py:1-31 -- the three `Meta` keys that do work, in
     their own words. `leaf` is not among them, which is the point.
   - tests/test_model_base.py -- the two tests, and what they actually assert.
   - .claude/context/decisions/foundations.md -- 83's section on why `Scaling`
     does not declare it.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. Every number in the brief is task A83's; re-take them.
   - The 27 declarations across 26 files, and what each model is.
   - Every reader of `is_leaf` and of `meta("leaf")`, in `idleonwikibot/` and
     `tests/`.
   - **What the key was for.** `git log -S'leaf'` on `models/base.py` and on the
     first model to declare it. The intent is in the history, not the code.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides this and expects a question round first.
   - **Wire it up or take it out**, with what each costs. If wiring it up, show
     a rendered changelog line for one of the 27 that changes, before and after.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decision -> `.claude/context/decisions/foundations.md`, with the reasoning
     and with what the key was originally for.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-84-<short-slug> ../wt-84 HEAD
         cd ../wt-84
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.

6. EXECUTE, to the standards you read in step 1.
   - **A green suite is not evidence here.** The tests passed throughout.
   - If the key goes, `META_KEYS` refuses it afterwards, so a model that
     declares it fails loudly rather than being ignored again.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **What the key was for**, from the history.
   - **Every declaration accounted for** -- removed, or now doing something.
   - **A rendered changelog line before and after** for a model that declares
     it, whichever way it went.
   - **`format` measured** if any page or export moved; false if none did.
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A84-<slug>.md`, then commit and stop.
   - `bump: patch` if the key goes, `minor` if it starts doing something.
     **`format:` measured. `renderer: false`.**
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push, and never upload.**
   - **Residue goes in `.claude/tasks/<slug>.md` with no number**, and you say so
     in your report. The architect numbers it at merge.

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know.
```
