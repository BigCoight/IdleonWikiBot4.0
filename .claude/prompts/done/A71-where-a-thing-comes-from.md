# Dispatch prompt - Task A71

| | |
| --- | --- |
| **Task** | 71 - Where a thing comes from, and what it is for |
| **Brief** | [`.claude/tasks/A71-where-a-thing-comes-from.md`](../../tasks/done/A71-where-a-thing-comes-from.md) |
| **Model** | **Opus** |
| **Effort** | **L** (S under an hour, M a session, L more than one session) |
| **Status** | **Ready.** Take a worktree. **Overlaps 68** -- see below. |

**Why this model.** The mining is easy and wrong by default. Forty-six
repositories reference an item id and most of those references are not sources:
`AssetRepo` names 634 items because they **have pictures**, `SlabItemSortRepo`
438 because they are **in the slab**. A worker that treats a reference as a
source produces a repository that looks comprehensive and tells a reader that a
card drops from its own artwork. Sorting reference from source is the judgement,
and it is decision 24 wearing different clothes.

**Why L.** 46 repositories to classify, a 25 MB bundle to search, three
repositories to widen, two of them untyped, and every addition visible to two
consumers.

**Why now.** 732 items have no source and 1,853 no use, and Task A66 has just
started writing wiki pages from these repositories -- a page that says nothing
about where an item comes from is a page a reader has to leave.

**Overlaps Task A68.** 68 is consolidating repositories and may merge `ItemRepo`,
`ItemDetailRepo` and `SpecificItemRepo`, and it reads the same 168 exports.
**Run one, then the other. If 68 is live, wait or take a different phase order,
and say what you checked.**

**The traps worth naming at dispatch.**

1. **A reference is not a source.** This is the whole task. `AssetRepo`'s 634 and
   `SlabItemSortRepo`'s 438 are the two that will inflate a count and mean
   nothing.
2. **In the code search, a prefix is not an item and a computed argument is not
   an answer.** `DropSomething("Bone")` means four items and `Bone` is none of
   them; 78 of its 328 calls compute what they drop, and the renderer can read
   an expression without evaluating it.
3. **Do not pad the coverage.** 673 items genuinely unaccounted is a publishable
   number. Decision 22: an admitted gap beats an invented source, and a source
   nobody can trace is worse than none.
4. **Hand-written data never goes back into Python.**
   `overrides/tables/custom_sources.toml` exists because 3.0 held this as 405
   lines of Python and 43 `addToSource` calls. Do not rebuild that.
5. **These three repositories are consumed** -- by 66's wiki export and by the
   fork 65 aligned with. A field added is declared, not slipped in.

Everything above is dispatch metadata and is not part of the prompt. Paste the
block below verbatim.

---

```
You are a worker agent on IdleonWikiBot 4.0 at
C:\Users\AJZul\Desktop\IdleonWork\IdleonWikiBot4.0

TASK: 71 - Where a thing comes from, and what it is for
BRIEF: .claude/tasks/A71-where-a-thing-comes-from.md

Four phases. Phase 1 is a classification and nothing is mined until it is read.

1. READ, then the source your brief names.
   - .claude/standards/coding_style.md
   - .claude/context/decisions/identification.md -- decisions 22 and 24, and the
     two times a coincidence was read here as evidence.
   - repos/item/ -- SourceRepo, UsesRepo, DetDropsRepo as they stand.
   - overrides/tables/custom_sources.toml -- the hand-written kind, and its
     header on the 405 lines of Python it replaced.
   - core/wiki/source.py and core/wiki/drops.py -- how the wiki export consumes
     these, so a shape change is a change you can see the effect of.
   - export_differences.toml -- where a consumer-visible change is declared.
   - Read narrowly elsewhere: `grep -n` to locate, `sed -n` for the span.

2. MEASURE FIRST. Every number in the brief is the architect's; re-take them.
   - SourceRepo 1,684 rows and 2,771 entries across ten kinds; DetDrops 826 and
     5,835; Uses 608 and 1,625.
   - 732 items with no source, 59 of them placeholders; 1,853 with no use.
   - 46 of 168 repositories referencing an item id, 21 of them referencing items
     nothing records.
   - **Open the five largest of those 21 and read them** before deciding
     anything. AssetRepo and SlabItemSortRepo are the two the brief says are
     mentions; confirm that yourself rather than taking it.
   - **The code search, on the archived bundle, not a live install**:
     archive/bundles/<hash>.js.gz, decompressed to a scratch path outside the
     repository. Confirm DropSomething 328/250/113/54, addNewItem 36/36/36/16,
     givReward 24/23/23/0 -- and then look for shapes those three do not cover.

3. ASK BEFORE MINING.
   - The maintainer guides this and expects a question round first.
   - **Bring the classification of all 46 as a table** -- source, use, or
     mention, one line of reason each. That table is the decision; the mining
     follows from it.
   - **Bring three proposed new sources in full**, from three different
     repositories, showing the item, the source and the route. One should be a
     case you are unsure of.
   - **Bring the code search's patterns as a table before mining from it**,
     including what you tried that found nothing, and how you propose to handle
     a prefix and a computed argument.
   - Ask whether a kind should be added or an existing one stretched.
   - Say which you would choose and why, then let it be overruled.

4. RECORD THE ANSWERS.
   - Decisions -> `.claude/context/decisions/identification.md`, with reasoning.
   - The coverage figures -> `.claude/context/state/`.
   - **Task A68 may be running** and touches the same repositories. Report
     decisions, do not number them, and say what you checked.

5. TAKE A WORKTREE (decision 190), and skip the wait:
         git worktree add -b task-71-<short-slug> ../wt-71 HEAD
         cd ../wt-71
   - **Never link anything into or out of it.** **Never remove it**, and never
     use `--force` on one. You commit and stop; the architect sweeps it.
   - `../wt-63` is someone else's tree. Leave it alone.

6. EXECUTE, to the standards you read in step 1.
   - **Every source records the repository it was mined from.** A wrong one must
     be traceable to its route rather than argued about.
   - **A reference is not a source.** When in doubt it is a mention, and the
     mention list is part of the deliverable.
   - **Nothing hand-written goes into Python.** custom_sources.toml, always.
   - **Do not pad.** An item with no honest source keeps none.
   - **A commit per phase**, reviewable on its own.
   - Files in the tree that are not yours: leave them exactly alone.

7. VERIFY. All three pass, and you paste the output:
         .venv/Scripts/python.exe -m pytest -q
         .venv/Scripts/python.exe -m ruff check .
         .venv/Scripts/python.exe -m mypy
   - **All 46 classified**, with the mentions listed by name.
   - **The code search as a table**: every pattern, its calls, items added --
     including the patterns that added none. No item sourced from an unresolved
     computed argument, and no prefix expanded past the items that exist.
   - **The 732 and the 1,853 re-measured**, with the fall stated and what
     accounts for it.
   - **DetDrops and Uses entries carry a kind**, from SourceRepo's vocabulary.
   - **Items still unaccounted: a count and a sample.**
   - **A data diff of the export** showing only the new fields and rows.
   - The test count has not fallen, and there is a test that a mention-only
     repository contributes no sources.

8. UPDATE `.claude/MASTER_STATE.md` -- your task's row only, any new questions.

9. FINISH: write `.claude/changes/A71-<slug>.md`, then commit and stop.
   - `bump: minor`. **`format: true`** -- rows and fields are added; measure it.
     **`renderer: false`.**
   - **Never edit `RELEASES.md`.** You declare a level; the merge assigns a number.
   - **In a worktree you cannot merge and must not try.** Commit, report, stop.
   - **Never push.** **Never merge a red branch.**

REPORT: what changed, what you measured, what you deliberately did not do, and
anything the maintainer should know. **List the repositories you classified as
mentions and why** -- that list is what stops the next person mining AssetRepo
for drop chances.
```
