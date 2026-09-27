# Dispatch prompt - Task A68

| | |
| --- | --- |
| **Task** | 68 - One thing, one row |
| **Brief** | [`.claude/tasks/A68-one-thing-one-row.md`](../../tasks/done/A68-one-thing-one-row.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. **Sequence against 65 and 66** -- see below. |

**Why this model.** The scan is easy and the judgement is not. 584 pairs overlap
and most of them should be left exactly as they are; the work is sorting *this is
the same thing* from *this is a subset of that* from *these two lists happen to
be the same length*. Five of the ten pairs with identical key sets are the last
kind, and a worker that merges on key equality would merge them.

**Why L.** 168 repositories, 584 pairs, and every merge is a breaking change to a
consumer that has to be declared and checked.

**Why now.** The maintainer asked, and two tasks have just made the cost visible:
65 aligned our export with a consumer field by field, and 66 writes wiki pages
from eleven repositories. Both get harder the longer one subject stays split
across three files.

**Sequencing.** 65 and 66 are merged and released as of 4.55.0, so their
measurements are stable and this can read them. **Do not start while a task is
live in `repos/` or `models/`.** `../wt-63` is live and is in `core/tools/scenes/`
-- disjoint, but check rather than assume.

**The traps worth naming at dispatch.**

1. **Identical keys are not identity.** `ArenaBonusRepo` and `RiftTaskRepo` share
   all 16 keys because both are `0..15`. Decision 24 exists because this has
   produced wrong answers here twice. Named keys are evidence; positions are not.
2. **The maintainer's own example is wrong about the mechanism** and the brief
   says so. The talent repositories do not share an array -- `category` is an
   output folder. Do not "confirm" a shared array that is not there; say what is.
3. **A merge breaks a reader.** The fork imports `model/`, `enum/` and `data/` by
   name and the wiki export reads eleven repositories, `ItemRepo`, `EnemyRepo`
   and `NpcRepo` among them. Keeping a thin view under the old name is often the
   right answer.
4. **Report before merging.** A generated report proposes and a human confirms.
   That is a working agreement, and here it is also the only way the maintainer
   can see 584 pairs without reading them all.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 68 - One thing, one row
BRIEF: .claude/tasks/A68-one-thing-one-row.md

Two halves. The report is the whole of the first and nothing merges until the
maintainer has read it.

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - .claude/context/decisions/identification.md -- decision 24, and why a
     coincidence of size has fooled this project twice.
   - repos/registry.py and repos/base.py:148 -- how a repository declares its
     sections and reads one.
   - repos/item/specific_item_repo.py -- the closest thing to a joined family
     already, and the model for what a merge looks like.
   - tests/test_export_differences.py and export_differences.toml -- where a
     change a consumer can see is declared.
   - .claude/tasks/done/A65-*.md -- what the fork reads and how differences are
     recorded. .claude/tasks/done/A66-*.md -- the eleven repositories the wiki
     export writes from.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. Every number in the brief is the architect's; re-take them.
   - 168 keyed repositories; 584 pairs at >=90% containment; 10 pairs with
     identical key sets, of which 5 are numeric `0..N`.
   - The three real families: Item/ItemDetail/SpecificItem at 2,461,
     Enemy/Monster at 409, Pet/PetStat at 68.
   - The talent family as it actually is: five repositories, one subject, and
     `TalentEnhancementRepo` intersecting `TalentRepo` in 11 rows.
   - **Resolve `MapPortalsRepo`/`MapSceneRepo` explicitly.** 327 numeric keys,
     both indexed by map, so it may be real identity wearing a numeric key.
     Whichever it is, say what settled it.

3. ASK BEFORE MERGING ANYTHING.
   - The maintainer guides this and expects a question round first.
   - **Bring the report, not a summary of it.** Then bring the merges you
     propose, each with the consumer it affects and what replaces the old file.
   - **Show the item trio as a real diff** -- three files becoming one, with the
     view that keeps the old names working, or the argument that no view is
     needed. It is the largest and the template for the rest.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/foundations.md`, with reasoning.
   - The overlap figures -> `.claude/context/state/`.
   - Another worker live? Report decisions, do not number them.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-68-<short-slug> ../wt-68 HEAD
         cd ../wt-68
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.
   - `../wt-63` is someone else's tree. Leave it alone.

6. EXECUTE, to the standards you read in step 1.
   - **Nothing merges on key equality alone.** A named key is evidence; a
     position is not.
   - **No exported file disappears without a stated replacement**, and a merge
     that costs a consumer a rewrite for no gain is not an improvement.
   - Every merge is declared where 65's differences are declared.
   - **A commit per merge**, reviewable on its own, so one can be reverted
     without the others.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **reports/repo-overlap.md covers all 168**, every pair sorted into the four
     kinds with a count in each. Paste the counts.
   - **The five numeric pairs are named as coincidence**, and MapPortals/MapScene
     is resolved with its evidence.
   - **The talent family is described as it is**, not as an array they share.
   - **Each merge names the consumer it affects** -- fork, wiki, both, neither.
   - **A data diff of the export** showing only what the merges moved.
   - The test count has not fallen.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A68-<slug>.md`, then commit and stop.
   - Declare `bump:` yourself. **`format: true`** if any exported file is
     renamed, removed or gains a field -- measured, not judged.
     **`renderer: false`** unless you touched the logic renderer.
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push.** **Never merge a red branch.**

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. **List the overlaps you decided to leave
alone and why** -- with 584 pairs, that list is the substance of the judgement.
```
