# Task W27 — Draw the Bestiary and its table from the enemy data

**Model:** Sonnet 5.5 · **Size:** S · **Touches:** `wiki/Module_Enemy.lua` (or a small `Module:Bestiary`), the Bestiary and Bestiary/Table articles

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its
"Every bot table" section (`Module:GameTable`), and W15's
[`context/decisions/enemies.md`](../context/decisions/enemies.md).

## What and why

The maintainer asked for the Bestiary to be drawn by the bot (2026-10-04). Its
companion, Bestiary/Table, is broken since W15.

## What there is, measured 2026-10-04

- **[Bestiary](https://idleon.wiki/wiki/Bestiary)** (6,645 bytes): 153
  hand-typed `{{Bestiary/entry|1=<Monster>}}` tiles in 11
  `{{Special/FeaturesBox}}` boxes, headed by pictures: `BH_header.png`,
  `YYD_header.png`, `FT_header.png`, `HN_header.png`, `SP_header.png`,
  `SV_header.png`, `SD_header.png` (worlds 1–7), `Boss_header.png`,
  `Events_header.png`, `Dungeon_header.png`, `The Rift_header.png`. Edited by
  hand, last 2026-01-31.
- **`Template:Bestiary/entry`**: the tile, with the monster's `<Name> Idle.gif`
  (re-uploaded 2026-10-04 with even margins), an `{{Area}}` tooltip, and a link;
  `w7=` shows `World_7_Embargo.gif`.
- **[Bestiary/Table](https://idleon.wiki/wiki/Bestiary/Table)** (2,331 bytes):
  nine `{{Enemies/head}}` tables filled by DPL from pages that use
  `{{InfoEnemy}}`. **No page uses `{{InfoEnemy}}` since W15**, so it renders nine
  empty tables.
- **`Module:Enemy/data.json`** (W15): 394 monsters, each with `name`, `page`,
  `category`, `world`, `area`, `alsoAreas`, `attack`, `health`, `defence`,
  `exp`, `accuracy`, `speed`, `respawn`, `coins`, `weakness`, `card`, `prev`,
  `next` (the game's order), `drops`.

## What it builds

1. **The Bestiary drawn from the data**: one call per box (or one for the page),
   each box's tiles in the game's order, with the same headers, tiles
   (`Template:Bestiary/entry` kept) and tooltips. Which monsters go in Bosses,
   Events, Dungeons and The Rift comes from `category`, checked against today's
   lists.
2. **Bestiary/Table drawn from the data**: one sortable comparison per world
   (attack, health, defence, accuracy, EXP, speed, respawn, weakness), through
   `Module:GameTable`'s `T.draw`, `style = 'table'` (a comparison reads as a
   table, not cards).
3. Today's 153 tiles counted against the drawn ones: every monster on the page
   today is still there, and any the data adds or drops is named.

## How it runs

1. **Read-only, a stop**: the 153 tiles against the data, box by box (which
   match, which the data places elsewhere, which it adds), and the two pages
   drawn on the sandbox, shown at 375 px and desktop.
2. **Published with the maintainer's go**, revision-guarded, purged and
   scanned.

## Acceptance

- Bestiary: every box drawn from data in the game's order, the 153 tiles
  accounted for, the look unchanged.
- Bestiary/Table: every world's table filled, sortable, readable at 375 px.
- No render shows an error.
- **CHECK, DON'T RECALL**: every count and name above re-read from its source
  before it is relied on.
