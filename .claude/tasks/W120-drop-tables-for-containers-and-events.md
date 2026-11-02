# Task W120 — Drop tables for containers and events

**Model:** Sonnet 5.5 · **Effort:** medium · **Size:** L — one pattern (an item's drop table from the game) on six pages, two from old builds, and the item tables' grouping.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean**: fewest calls, batched scripts, short reports.

## Source

Issue #9 (To-Do Part 7). Read each item on GitHub before starting it.

## The work

1. **Beach Oyster**: a drop table (items and chance) and a table of the monsters it can spawn when opened.
2. **Phone Box**, **Golden Oyster**, **Egg Capsule**: what each drops if opened on the current build with no event running.
3. **Events/Spring Splendor**: the Spring Baggie drop table from the game (an old build if the current one lacks it), replacing the manual table; the same table on the Spring Baggie item page.
4. **Events/Easter/2021**: the quest table and item drop tables from that event's build.
5. **Item tables' groups**: an item with both a limited and a normal source is in the main group; today only the first source decides. Tidy how the groups are chosen.

Reuse the enemy subject's drop table handling (sub drop tables, rolls) and the item source repositories; one drop-table drawing for all of them. W115b is rebuilding subjects in `../wt-W115b`: merge `main` into your branch daily.

## Acceptance

No hand-typed drop: each table from the build named on it; sandboxed with a change list before any live write; renders clean at 375 px and desktop. **CHECK, DON'T RECALL.**
