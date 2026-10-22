# Task W84 — Every archived build on the nested changelog and in every page's History, the old pages replaced

**Model:** Opus · **Size:** L

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its "Code that lasts" section above all. **Lean**: fewest calls, batched scripts, short reports.

## Source

The maintainer, 2026-10-21: the changelog all the way back (depending on page sizes), replacing the old per-repository pages (`Changelog/<build>/<repository>`, 970 pages over about 60 builds). W79 built and agreed the page's design on 1.23 (nested by place, values compared whole, position-keyed rows aligned by content, older-build facts held only where their anchor is in that build's code); this task runs it over every build. One `--rebuild` takes 15–20 minutes: run W82's caching first if it has merged. Rows that need a picture read the picture index (`wiki-pictures --version N` per build).

**Starts after W83 and W87** (W87 merges the repositories the backfill reads) (the facts pass with one parse and dispatched slices): about 55 build pairs at today's 15–20 minutes each is too slow; W83 is what makes the backfill run in reasonable time (the maintainer, 2026-10-22).

**And the History backfill** (the maintainer, 2026-10-22): W80 designs the History section and writes its spec (`.claude/context/decisions/history-design.md`); this task builds it from that spec: the per-system slices written beside each changelog data page, the History drawing on entity and system pages through the infobox and `Module:GameTable`, and the slices for every build in the same backfill run as the changelog pages.

**Two layers, so an update or a restructure never re-compares old builds** (the maintainer, 2026-10-22):
- **Stored changes**: each build pair's comparison is saved once, by repository and stable row key, as the raw change (field, before, after, row added or removed). Comparing two builds is the only expensive step and happens once per pair.
- **Drawn history**: the changelog pages and the per-system History files are built from the stored changes by regrouping (places, sibling tables joined by key, labels, compare-whole sentences, player-facing fields). Rebuilding them takes seconds.
- **A new build** adds one comparison and one entry to the systems it changed; nothing older is touched.
- **A restructure** (Arcade Bonus and Arcade Bonus Cost joined into one system, a system moved to another area, a field hidden or renamed, a row renamed) changes only the drawn layer: rebuild it from the stored changes and send the pages that differ (`--changed-only`).
- **A change to what is compared** (a bug in the comparison, a repository that now reads more from old builds) re-compares only the repositories it touches, over the pairs that hold them, and keeps every other stored change.
- A test holds the line: drawing the history twice from the same stored changes gives identical pages, and regrouping never calls the comparison.

**From W80 (2026-10-22):** build from `.claude/context/decisions/history-design.md` (§6: draw from stored changes, not build pages); the prototype is `core/wiki/changelog_history.py`, `Module_History.lua`, `Template_History*`, `wiki-history-calls`. `wiki-changes` without `--rebuild` read a stale cached re-derivation (198 tables against 45 with `--rebuild`): the cache key must cover everything that changes the comparison, or the backfill publishes stale changes.

## The work

0. **Only values a player cares about, before the backfill** (the maintainer, 2026-10-21). A changelog row shows player-facing values only: never sources, routes, references, table names, positions, origins or other internal fields (talent books now show only their highest book level; `TalentBooks.Meta.hide`). Each published model declares what a player reads (its `Meta.hide`, or a list of shown fields), and a test fails on a model that has not decided. **Sibling tables join by key**: repositories keyed by the same index of the same thing are one row (Arcade Bonus and Arcade Bonus Cost: one bonus with its effect and its cost), declared once, not two systems side by side. Shown on the 1.23 sandbox for the maintainer's agreement first.
1. **Every consecutive archived pair** through `wiki-changes <old> <new> --rebuild`, from the archive's data (no re-extraction of old builds), with the broken-repository hold. A system a build could not read shows as not read, never as a change.
2. **Size first**: measure every build's data page and its render (post-expand bytes, time) before any send. A page near the 2 MB cap or slow to render is split by area or its rows capped with "…and N more"; agree the rule with the maintainer on the measured numbers.
3. **Builds only the wiki holds**: map the wiki's labels (0.1.x, the 1.50–1.77 series) to the archive's. A build the archive lacks keeps its old pages, listed for the maintainer; nothing is parsed from them.
4. **Replace the old pages**: once a build's nested page is live, its old pages are listed for the maintainer to delete; links into them (`list=backlinks`) point at the nested page's anchors.
5. Sends in batches of builds, each with a dry run and the maintainer's go.

## Acceptance

Every build's slices written with its changelog page; every entity and system page shows its History as W80's spec draws it.
The backfill and an update use one path: the backfill is every pair's comparison stored once, then the drawn layer built; adding a build stores one comparison and redraws only the systems it changed.

Every build the archive holds has a nested page grouped by place, within the size rule; the 1.23 page live (`Changelog/1.23` created with a go); old pages listed for deletion with their links moved. **CHECK, DON'T RECALL.**
