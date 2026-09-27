# Dispatch prompt - Task A73

| | |
| --- | --- |
| **Task** | 73 - How do I improve this |
| **Brief** | [`.claude/tasks/A73-how-do-i-improve-this.md`](../../tasks/done/A73-how-do-i-improve-this.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. Check against 68 and 71 -- see below. |

**Why this model.** The index is easy and the vocabulary is not. The game writes
`+{% Mob Fighting Damage` and keys it `PetDmg`, and a player searches for "pet
damage"; a text search for that phrase returns **zero rows** while the wiki lists
five. Every grouping past the game's own 260 keys is a judgement about whether
two differently-worded bonuses are the same bonus, and getting it wrong produces
a page that looks authoritative and is missing half its entries.

**Why L.** 88 repositories, ~2,600 templated bonus strings across eight field
names, and a vocabulary that covers two repositories out of eighty-eight.

**Why now.** The maintainer asked, and 66 has just started writing wiki pages --
this is the tab the wiki has that we cannot yet produce.

**Sequencing.** 68 may merge `ItemRepo`/`ItemDetailRepo`/`SpecificItemRepo`, and
71 is widening `SourceRepo`/`UsesRepo`/`DetDropsRepo`. This task reads bonus
fields rather than item identity, so the overlap is small -- but all three read
the same 168 exports. **Say what you checked.**

**The traps worth naming at dispatch.**

1. **The obvious field is often flavour.** A meal's `description` is
   *"Carl loves these!"*; the effect is `bonusText`. **38 repositories have a
   description and no bonus field at all.** Reading the obvious one gives you
   jokes and calls them upgrades.
2. **The game's word is not the player's word.** `Mob` is `Pet`. Reconcile them
   without losing what the game actually said -- the record keeps the game's
   wording, the search finds the player's.
3. **`bonusKey` is evidence and it is partial.** 260 values, two repositories.
   Extending it to the other 86 is inference and is `proposed`, with its route,
   through the naming pipeline that already exists. Do not build a second one.
4. **The wiki is the test, in both directions.** Not just "did we find what it
   lists" but "does it list what we found". An entry we have and it does not is
   either a real find or a wrong grouping, and only checking says which.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 73 - How do I improve this
BRIEF: .claude/tasks/A73-how-do-i-improve-this.md

Four phases. Phase 1 is a survey and nothing is grouped until it is read.

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - .claude/context/decisions/identification.md -- decisions 22 and 24, and how
     a proposal carries its confidence and its route.
   - core/naming/ -- the pipeline this reuses rather than reinvents.
   - repos/world4/meal_repo.py and repos/world2/bubble_repo.py -- the two that
     carry bonusKey, and where its 260 values come from.
   - core/wiki/ -- how a generated page is written, if the answer is a page.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. Every number in the brief is the architect's; re-take them.
   - 88 of 168 repositories with a bonus or description field; 6,519 non-empty
     text rows; ~2,600 carrying the game's `{` placeholder.
   - The eight field names those strings live in, and their counts.
   - 260 distinct bonusKey values across exactly two repositories.
   - 38 repositories with a description and no bonus or effect field.
   - **Read twenty descriptions from ten repositories before deciding anything.**
     The Croissant case -- flavour in `description`, effect in `bonusText` -- is
     the one that decides how phase 1 has to work.

3. ASK BEFORE GROUPING.
   - The maintainer guides this and expects a question round first.
   - **Bring the per-repository field table** -- which field holds the effect,
     for all 88, with the 38 description-only ones resolved.
   - **Bring one bonus reproduced end to end**: Pet Damage, ours beside the
     wiki's five entries, with what we found, what we missed and what we have
     that the wiki does not.
   - Ask what the output is -- a repository, a generated report, a page per
     bonus -- and say which you would choose.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/identification.md`, with reasoning.
   - The vocabulary and its coverage -> `.claude/context/state/`.
   - **68 and 71 may be running** and read the same exports. Report decisions,
     do not number them, and say what you checked.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-73-<short-slug> ../wt-73 HEAD
         cd ../wt-73
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.
   - `../wt-70` is someone else's tree. Leave it alone.

6. EXECUTE, to the standards you read in step 1.
   - **The record keeps the game's wording.** `+{% Mob Fighting Damage` is what
     the game said and stays; the grouping is a layer over it, not a rewrite.
   - **Anything past the 260 keys is `proposed`**, with its route, through the
     existing naming pipeline. Nothing is confirmed by machine.
   - **Do not invent a bonus to make a page look complete.** A string nothing
     classifies is a finding.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **All 88 repositories with their bonus field named**, the 38 resolved.
   - **Pet Damage and Shiny Chance/Speed reproduced, both directions**: for each
     entry the wiki lists, did we find it; for each we found, does it list it.
   - **The 260 keys carried as evidence**, and the proposed count beyond them.
   - **Bonus strings nothing classifies: a count and a sample.**
   - The test count has not fallen, and there is a test that a description-only
     repository does not contribute flavour text as a bonus.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A73-<slug>.md`, then commit and stop.
   - `bump: minor`. **`format:` measured** -- true if a new exported artefact
     appears. **`renderer: false`.**
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push.** **Never merge a red branch.**

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. **Say which groupings you were unsure of**
-- with 86 repositories outside the game's own vocabulary, that list is where the
next reader should start.
```
