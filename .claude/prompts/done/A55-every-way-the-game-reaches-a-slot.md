# Dispatch prompt - Task A55

| | |
| --- | --- |
| **Task** | 55 - Every way the game reaches a slot |
| **Brief** | [`.claude/tasks/A55-every-way-the-game-reaches-a-slot.md`](../../tasks/done/A55-every-way-the-game-reaches-a-slot.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** May take a worktree. |

**Why this model.** Phase 3 is a new evidence class, and deciding what counts as
one is the whole job. The route fires 19 times for `TowerInfo` and once for a
pairing that is plainly meaningless; a worker that tunes it until only certain
cases survive has thrown away the ask, and one that binds everything it finds has
broken decision 22. Phases 1 and 2 are mechanical by comparison but they are
wide -- seven index shapes and two additional access paths across 49,536 sites.

**Why L.** 10,575 non-literal index expressions, 9,512 aliased accesses, 14,206
direct-field accesses, and 963 proposals with nowhere to live.

**Why now.** The maintainer has been reading the rendered logic and seeing
unnamed slots for three tasks running. The names either do not exist, or exist
and are not written down, or are written down and not shown. This closes all
three, and it was the maintainer -- not the tooling -- who spotted that the
indexes are reached indirectly.

**The traps worth naming at dispatch.**

1. **This does not weaken decision 22.** Writing every proposal down is about
   supply. `proposed` still binds nothing, `confirmed` is still a person's act,
   and no machine promotes anything. A worker that "helpfully" confirms
   high-confidence names has failed the task.
2. **Do not change what `update` writes** without asking. `--with-proposals`
   combined with `--markdown` bakes `?` names into `_rules.json`, and a proposal
   inside a capture cannot be regenerated away.
3. **A route that only fires when certain is not the ask.** The maintainer wants
   every slot to carry a proposal. False positives are handled by confidence and
   verdict, not by refusing to guess -- that is what the review view is for.
4. **`*Repo.ts` in Idleon Efficiency is still never evidence.** Phase 3's routes
   are bundle-internal and owe IE nothing; do not let one rule bleed into the
   other in either direction.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 55 - Every way the game reaches a slot
BRIEF: .claude/tasks/A55-every-way-the-game-reaches-a-slot.md

Three phases. 1 and 2 are independent; 3 depends on 2, because a route cannot
pair an index it cannot parse.

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - .claude/context/decisions/identification.md -- decisions 22 and 24, which
     this task operates under and does not revisit.
   - idleonwikibot/overrides/names/save_indexes/README.md -- what evidence an
     entry needs, and the withdrawn `TowerInfo` name at :89.
   - core/naming/ -- the routes, the store, and STORABLE at store.py:61.
   - core/save/evidence.py -- the 848 slots, and the rule that a value refutes
     on its own but supports only beside something the code already said.
   - core/logic/annotate.py:249 -- where a name reaches a rendered rule.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. Re-take every number in the brief; none of them are yours yet.
   - The bundle is at archive/bundles/<hash>.js.gz for any capture. Decompress
     to a scratch path, never into the repository.
   - The index-shape table, the aliased count, the `gameAttributes.h.X` count.
   - The 1,191-against-228 proposal gap.
   - **Establish the paired-index route's false-positive rate before building
     on it.** 13 containers is the loose form's reach; how many are real is the
     number that decides how phase 3 is scored.

3. ASK BEFORE WRITING CODE -- once per phase.
   - Phase 1: where a proposal's confidence and route are recorded, and what a
     file with 1,191 entries does to the review view and to `git diff`.
   - Phase 2: which index shapes are worth following and which are honestly out
     of reach. **A declined shape with a written reason is a result**; a shape
     silently unhandled is the defect this task exists to remove.
   - Phase 3: what makes a pairing evidence rather than proximity, and what
     confidence each route earns. Bring the false positives you found, not only
     the successes.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/identification.md`, with reasoning.
   - **A new evidence class is a decision, not an implementation detail.** Name
     it, say what it claims, and say what would refute it.
   - What the data cannot settle -> `reports/questions-for-the-developer.md`.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-55-<short-slug> ../wt-55 HEAD
         cd ../wt-55
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.

6. EXECUTE, to the standards you read in step 1.
   - **Nothing is promoted to `confirmed` by machine.** Decision 22 is untouched
     by this task: it is about supply, not about binding.
   - **`--with-proposals` stays a flag and stays off by default.**
   - **Do not change what `update` writes** without the maintainer agreeing. A
     `?` name baked into a capture cannot be regenerated away.
   - **Every proposal carries its route and its confidence.** A name with no
     stated route is worse than no name -- it cannot be reviewed or refuted.
   - Phase 3's evidence comes from the bundle. Idleon Efficiency's
     `data/domain/data/*Repo.ts` is generated from this bot and is never
     evidence; that rule stands and is not what phase 3 relies on.
   - **A commit per phase**, reviewable on its own.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **`naming`'s proposal count equals what the files hold.** Paste both.
   - **A slot that only this task wrote shows a `?` name under
     `logic --with-proposals`.** Paste one rule before and after.
   - **The index-shape table, re-measured, with what each shape now reaches**,
     and a written reason for each one declined.
   - **The 848 split into "never written" and "written by a path we could not
     follow".** Paste the new numbers.
   - **`save.TowerInfo[9..17]` carries a name sourced from the bundle**, and the
     developer question list no longer asks about it. If it does not, say why.
   - The test count has not fallen, and there is a test per new route.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row, any new questions.

9. FINISH: write `.claude/changes/A55-<slug>.md`, then commit and stop.
   - Declare `bump:` yourself. **`renderer:` is measured, not judged** -- if a
     newly-named slot changes rendered text, that is a renderer change and the
     counter exists because this was assumed to be zero once already.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push.** **Never merge a red branch.**

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. **List the routes you tried that produced
nothing** -- that list is as useful as the ones that worked.
```
