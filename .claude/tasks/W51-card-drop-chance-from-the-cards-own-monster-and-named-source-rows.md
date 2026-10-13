# Task W51 — Card drop chance from the card's own monster, and every card source row named with its chance

**Model:** Opus · **Size:** S · **Touches:** `CardDropChanceRepo` and the card item's `dropchance` (this task may change that repository), the card pages' sources table (`Module:ItemSources` and the source rows it reads)

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.** **Lean**: fewest calls, short reports.

## Source

The maintainer, 2026-10-13, from a player's report: W3 cards' infobox drop rate does not match their monster's drop table (Neyeptune Card: infobox 1 in 100, Neyeptune drops it 1 in 10K). The maintainer:

> Claude needs to list only mob odds for card drop in the infobox and never list card pack drop rate ... and fix the source table to correctly default to listing the mob's odds

## What there is, measured 2026-10-13

- `CardDropChance` is **the highest chance any source gives** (the overworld monster, its dungeon version, a fishing pool, a shared table), chosen so a dungeon entry of 0 could not blank a card. Card packs are not in it.
- **Neyeptune Card**: infobox 1 in 100 is the Glacial Basement dungeon version's card chance; the overworld Neyeptune drops it 1 in 10K; the sources table shows the Glacial Basement row with no chance ("—").
- **Amarok Card**: infobox 1 in 22.2 comes from a shared drop table Amarok also rolls, shown in the sources table as a row named "Drop" (the shared table has no name drawn); Amarok's own row is 1 in 25.

- **`Module:ItemSources` changed at revision 104157** (W50: the summary's rows moved into a local `named()`; `p.brief` added for `Module:ItemDetails`). Build on the live revision and keep `p.brief`.

## What it builds

1. **The infobox's drop chance is the card's own monster's** (the overworld monster the card is named for, `CardData.Monster`), read from that monster's drop list; only where it has none, the next source by a stated rule (never a card pack); a card with no monster source shows none.
2. **The sources table**: the card's monster's row first; a shared table's row named for the table (never a bare "Drop"); a dungeon row carries its card chance.
3. Every card page checked: infobox chance and the monster row agree.

## How it runs

1. **Read-only, a stop**: every card whose infobox chance changes (before and after), and the rule for cards with no monster drop.
2. **Repository, then publish** with the maintainer's go.

## Acceptance

Neyeptune Card shows 1 in 10K, Amarok Card 1 in 25; no source row is named "Drop"; the Glacial Basement row shows its chance. **CHECK, DON'T RECALL.**
