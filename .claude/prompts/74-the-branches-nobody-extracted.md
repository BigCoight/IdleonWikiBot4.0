# Dispatch prompt - Task 74

| | |
| --- | --- |
| **Task** | 74 - The branches nobody extracted |
| **Brief** | [`.claude/tasks/74-the-branches-nobody-extracted.md`](../tasks/74-the-branches-nobody-extracted.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. **Sequence after 70**, which is unmerged -- see below. |

**Why this model.** The temptation is 47 special cases, one per function, each of
which works and none of which explains anything. The task is to find the reason
`branches_of` misses 512 branches, and a reason that covers 400 of them is worth
more than a patch that covers all 512 by enumeration -- because the next build
adds branches nobody has enumerated. That is a diagnosis, not a fix.

**Why L.** 512 branches, a corpus that grows by half, and every check in
`core/tools/checks/` running over the larger result.

**Why now.** The maintainer asked where three class-unlock tasks live; the answer
was `ActionBlock`, which is called with 22 names and appears in the corpus once.
Everything that reads the corpus -- the renderer, the rule browser, the
changelog, the three checks -- has been working on a corpus missing a third of
the branches the game actually calls.

**Sequencing.** Task 70's work merged to main on 2026-09-03, so
`core/extract/facts.py` and `facts_pass.py` are there to read. **70 is still
running in `../wt-70`** on further work; leave that tree alone.

**The traps worth naming at dispatch.**

1. **A literal argument is not a branch key.** The architect measured this twice
   and was wrong twice -- 3,849, then 512 -- because `addImgInst` takes image
   names and `DropSomething` takes item ids. The figure that survived counting
   only genuine `"name" == param` tests is **313**. Do not chase the others.
2. **Diagnose before fixing.** 47 special cases is the failure mode, and it looks
   like success until the next patch.
3. **Facts are not this.** `facts.py` says outright it **is not a way to read the
   whole of the game's logic**. Do not widen it into one.
4. **The corpus growing by half is a comparison-visible event.** Every archived
   capture holds the smaller corpus, so a changelog spanning this reads 512 new
   rules as the game adding them. Measure `format` and `renderer` rather than
   declaring either.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 74 - The branches nobody extracted
BRIEF: .claude/tasks/74-the-branches-nobody-extracted.md

Three phases. Phase 1 is a diagnosis and nothing is fixed until it is written.

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - core/logic/dispatch.py -- `branches_of` at :44 and `find_branch` at :91.
     This is the code that misses them.
   - core/extract/ -- how a section pass reaches the bundle, since the branches
     are found there.
   - .claude/context/state/logic.md -- Task 51's 98 of 1,069 checked by nothing,
     which you re-take at the end.
   - core/tools/checks/ -- what runs over the corpus once it is larger.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. Every number in the brief is the architect's; re-take them.
   - Decompress an archived bundle to a scratch path outside the repository.
   - Confirm: 1,373 names used as a string-equality branch test, 1,060 in the
     corpus, **313 missing**. Then split them: 215 written as `else if` at
     least once, 98 plain `if` only.
   - **Confirm the else-if account against the parse tree, not against the
     brief.** The architect's figure has been wrong twice on this measurement --
     3,849 then 512, both by counting literals that are not branch keys.
   - Sample the other way too: the brief claims 400 of 400 branches the corpus
     *does* hold are plain `if`. If that is not so, the diagnosis is wrong.
   - **Holes2 is the odd one**: 41 held, 41 called, 24 of the called not among
     them. Establish what the other 17 held-but-not-called are before assuming
     the two sets should be equal.

3. ASK BEFORE WRITING CODE.
   - The maintainer guides this and expects a question round first.
   - **Bring the cause, with how many of the 512 it accounts for.** If there are
     several, bring the split. A cause that explains under half the corpus gap
     is a partial answer and should be said to be one.
   - Bring one branch shown as `branches_of` sees it and as it actually is.
   - Say what the corpus growing by half does to the three checks, before it
     happens.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/logic.md`, with the reasoning.
   - Measurements -> `.claude/context/state/logic.md`, **replacing** Task 51's
     figures rather than sitting beside them once they are re-taken.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-74-<short-slug> ../wt-74 HEAD
         cd ../wt-74
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.
   - `../wt-70` and `../wt-71` are other people's trees. Leave them alone.

6. EXECUTE, to the standards you read in step 1.
   - **Fix the cause, not the instances.** If you find yourself writing the
     fifth special case, stop and say so.
   - **A branch that cannot be extracted is reported with its reason**, never
     approximated. There is nothing to infer in this task.
   - Do not widen `facts.py`. It is deliberately narrow and says so.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **The cause, and how many of the 512 it accounts for.**
   - **313 re-measured**, split into chained and plain, with what remains.
   - **ActionBlock's 22 in the corpus and rendering**, including the four Kill*
     and MakeOutpost_RG. Paste one.
   - **ArbitraryCode at 70 of 70**, or the shortfall named.
   - **Holes2's two gaps separated**, with a count each.
   - **Task 51's checked-by-nothing figure re-taken**, and the movement
     explained in a sentence.
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/74-<slug>.md`, then commit and stop.
   - Declare `bump:` yourself. **`renderer:` and `format:` are measured**, not
     judged -- the corpus growing by half is comparison-visible, and the
     re-derivation after release depends on getting these right.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push.** **Never merge a red branch.**

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. **If the cause turned out to be several
causes, say what each cost** -- that list is what tells the next reader whether
the extractor is now right or merely larger.
```
