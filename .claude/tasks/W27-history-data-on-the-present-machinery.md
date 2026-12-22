# Task W27: History's data, on the present machinery

**Model:** Opus · **Effort:** `high` · **Size:** L. The reasoning is in porting about twenty modules onto machinery that has changed under them, and in the fingerprints that decide what is compared again.

**Read [`.claude/WORKER.md`](../WORKER.md) first**, then the design, [`history-design.md`](../context/decisions/history-design.md): it is signed off and is the spec. This task is section 7's A; sections 2 (left out, faults), 3 and 5 say what the data must be. **Lean:** fewest calls, batched scripts, short reports.

## Where to start

- **The branch starts from T6's** (`claude/task-t6-0c6433`), not yet on main. T6 rewrote `core/wiki/changelog_history.py` and `core/cli/wiki_changes.py`, and added `core/wiki/row_arrivals.py`, `core/diff/stored_change.py` and input digests per repository (`core/export/input_digests.py`). Read those before building the design's kept row keys and fingerprints: extend them, never add a second set.
- T6 may still commit. Never write to its branch; merge main into yours once T6 is on it.
- **The code to port** is on `keep/w121-cool-solomon`, which holds all of `task-W121` and its later fixes. Read it with `git show`; nothing is merged from it.

## The work

In the design's order, each a green commit: renames applied when drawing; fingerprints per repository; row keys kept per build; entities and item sources; the 256 entity pages and the system pages; the faults of section 2.

- Task W29 (entries by hand) edits `Module_Changelog.lua`, `Template_Changelog.wiki` and a new `core/wiki/changelog_notes.py` meanwhile. Leave those alone.
- Publish the page shape early: once the data of one entity and one system builds, commit it with a cut, so the drawing (W28) can start on it.

**Added by the maintainer, 2026-12-22:** the changelog shows **The Slab**, items added to it and removed from it only. A change of order is never shown or counted.

## Rules

- Nothing is written to the wiki, sandbox included, without the maintainer's go in the session: a dry run, the ask, then the write.
- A question the design does not answer goes to the maintainer with real rows; the design is not reopened.
- `generated/history/changes/` holds comparisons that took 3 to 4 hours. Never delete or rewrite them; a run that would compare every pair again is a fault to fix, not to wait for.

## Done when

- A new build adds its own changes without comparing an older pair, and a renamed repository keeps its rows; both are tested on cuts.
- All data pages build, their sizes are within the design's figures or the difference is explained, and each fault of section 2 has a test.
- `health` is no higher.
