# Task A89 — The tables nobody has opened since 2023

**The survey is `.claude/notes/wiki-tables-we-could-generate.md`**, swept
2026-09-06 against the live wiki and a 1.21 build, read-only throughout. It is
not restated here — **read it first.** Re-take its numbers; everything below is
which parts are work and which are not.

## The shape that decides everything

The wiki declares **32 Cargo tables**. Ten are already ours. The other 22 split
in two, and the split is the whole of the planning:

**Stored from one page.** One editor typed every row into a single page and
nobody has opened it since. `SlabOrder` is **1,847 rows on
`Template:SlabOrder`, last edited 2023-01-20**, read by 16 pages. These are the
stale ones and **the ones our architecture already replaces cleanly** — a data
page plus a store template, no article touched.

**Stored from one page per thing.** `Items` is 1,689 rows across 1,689 article
infoboxes, and it is **accurate**, because each row is maintained by whoever
cares about that article. Its gap is coverage, not correctness, and closing it
means writing articles.

**Only the first kind is this task.**

## What is in scope

- **The one-page tables the note lists as stale**, `SlabOrder` first: it is the
  largest, the oldest and the one 16 pages read.
- **`Achievements`: five rows.** The game has renamed five and the wiki has the
  old names — `I LOVE These Pets` → `Mobs`, `Petless` → `Mobless`, `Big Frog
  Sad` → `Big Frog Big Sad`, and two more. A five-row fix, not a migration.

## What is not

- **`Items`, `Cards`, `Stamps`, `AnvilCraft`** — measured and current. The note
  lists them so nobody measures them again. `AnvilCraft` agrees on all 410 rows.
- **`AreaData` must not be automated whole.** `x`, `y`, `Size` and the two
  colour columns are **hand-placed so the world map draws correctly**;
  generating them wrecks the map. Only `Area`, `World` and `ID` are ours, and 5
  of the 33 "missing" are ours under another name.
- **`DefenseList` is not ready.** The note says so in its own words: *"I have not
  confirmed we hold this."* It reads like a curve rather than a table, and task
  A83 has just moved curves into `models/common/scaling.py`. **Confirm we hold it
  before it goes on any list**, and if we do not, that is the finding.
- **The 108 without pages are article-writing**, not a data job.

## Two traps the sweep already walked into

Both are the note's, and both will recur:

**A derived column looks exactly like a stale one.** `Items.SellPrice` first
measured as 411 rows wrong, concentrated in equipment. It is not wrong: for a
craftable the wiki stores the summed material value, and it matches our totals
on **409 of 409**. Comparing a column means knowing what the column means.

**A normaliser can invent a disagreement.** Enemy `Health` first measured as 27
rows wrong because the wiki writes `2.5e+16` and the reader took `2.5`. Read
properly it is 6, and four of those are the wiki writing `Variable` on purpose.

## Already decided

**Nothing is uploaded by this task.** Reading the wiki needs no account and the
sweep was read-only; publishing is the maintainer's call, as it was for 66 and
76. Three of our tables — `QuestStore`, `NPCStore`, `DialogueStore` — are built
and not yet pasted, and that is the maintainer's decision too, not a gap.

## Acceptance

- **A proposal per one-page table**: what we would generate, what it replaces,
  and what a reader gains. The maintainer decides which are published.
- **`SlabOrder` shown end to end** — our 1,847-row equivalent beside the wiki's,
  compared by row and value, not counted.
- **`DefenseList` answered**: do we hold it, or not.
- **The five achievement renames**, as a five-row change.
- **Nothing uploaded, and `AreaData`'s hand-placed columns untouched.**
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

The note carries every table with its row count, its storing page, its last-edit
date and what reads it. `core/wiki/data_pages.py` is how a data page and its
store template are built; `core/wiki/client.py` is the read-only API client and
says why reading needs no account.
