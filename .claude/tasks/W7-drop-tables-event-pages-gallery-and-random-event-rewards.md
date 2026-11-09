# Task W7 — Drop tables for openable items, event pages from old builds, Gallery sources and random event rewards

**Model:** Opus · **Effort:** `high` · **Size:** L — openable items' drop rules read from the code (current build and old builds for past events), new tables on item and event pages, and two page sections moved from hand-kept to generated.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean**: fewest calls, batched scripts, short reports. This task may build repositories and code facts.

## Source

GitHub [#9 Claude To-Do List (Part 7)](https://github.com/BigCoight/IdleonWikiBot4.0/issues/9) (the maintainer's list). Each item below is one box there. Tick it when its change is live, and comment on what was done.

## The work

1. **Openable items' drop tables, as the current build opens them with no event running:**
   - [[Beach Oyster]]: the items it drops and their chances, plus a second table of the monsters it can spawn when opened.
   - [[Phone Box]], [[Golden Oyster]] and [[Egg Capsule]]: the items each drops and their chances.
2. **Spring Splendor:** the Spring Baggie drop table on [[Events/Spring Splendor]], generated from the game code. Read it from the build the event ran in if the current one no longer holds it. It replaces the hand-kept table. Draw the same table on the [[Spring Baggie]] item page.
3. **Easter 2021:** the quest table and the item drop tables on [[Events/Easter/2021]], generated from that event's build. `archive/` holds the old builds, and the archive index names the build that ran the event.
4. **Event pets link to Pets:** in every event page's Event Pet section, a pet's name links to [[Pets]], not to an enemy page. The changelog's pet links are W121's; this item is the event pages only.
5. **The Gallery:** Slot Sources and Slot Tier Sources on [[The Gallery]] become tables generated from the game code, replacing the hand-written ones. The issue marks this one **important**.
6. **Random Events:** for each random event boss on [[Random Events]], add the base dungeon credits and dungeon flurbos it drops.

One drop-table shape is shared by every openable item. If the library lacks a piece of it, add it there once, with a test (`docs/library.md`). Every chance is read from the game, never typed. A rule that differs between builds is a rules fact run against its build.

## Acceptance

- Each page above draws its table from the bot's data, with its notes page empty.
- Each publish is sandboxed at 375 px and on desktop, with a red/green change list, and gets the maintainer's go before each write.
- Each box on #9 is ticked when its change is live. **CHECK, DON'T RECALL.**
