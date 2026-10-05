# Task W39 — Trap Data and the Birthday droptable from the game

**Model:** Opus · **Size:** S · **Touches:** the trap item pages' Trap Data table (`Template:Traps/row` and what replaces it), the item subject's trap-box tiers, the Journeyman article's "It's Your Birthday Droptable" section, `Module:BirthdayCard` if it already holds the same table

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.**

## Source

GitHub issue #4 on `BigCoight/IdleonWikiBot4.0`, "Claude To-Do List (Part 3)",
two items added 2026-10-06 by tomxc. Quoted as given.

> On individual item pages of all [Trap Box Sets](https://idleon.wiki/wiki/Trap_Box_Sets)
> items, convert the Trap Data table from manual to automatically generated
> with game code. Also use `&times;` instead of `x` when appropriate.
>
> Convert on Journeyman page, the table under `It's Your Birthday Droptable`
> section from manual to automatically generated from game code (and format as
> a proper wikitable)

## What there is, measured 2026-10-06

- **Trap items** (e.g. Cardboard Traps, 322 bytes): `{{ItemInfobox}}`,
  `{{ItemSources}}`, then a hand-typed "Trap Data" wikitable of
  `{{Traps/row||minutes=20|qty=1|xp=1}}` rows (Time, Qty Multi, XP Multi,
  Shiny Multi, Efficiency).
- **The bot already publishes each trap box's tiers**: `Module:ItemExtras`'
  `trapBoxTiers` block (`ordering`, `time`, `qtyX`, `expX`, `shinyX`), stored
  by `Template:TrapBoxTierStore`.
- **Journeyman**: the "It's Your Birthday Droptable" section is a bare table of
  9 rows (Talent Point Reset Fragment 4%, the Time Candies, Average EXP Potion,
  the Experience Balloons, Gem 54%), followed by a note.
- **`Module:BirthdayCard`** (W30) draws the Birthday Card item's drops from the
  game's open-item code; whether the talent "It's Your Birthday!" rolls the
  same table is the first measurement.

## What it builds

1. **Trap Data drawn from the trap-box tiers**, through `Module:GameTable`,
   on every trap item page: time, quantity, EXP and shiny multipliers written
   with `&times;`, and Efficiency computed as today's template does (its
   formula read and kept).
2. **The Birthday droptable drawn from the game**: the talent's drop table from
   the code (or `Module:BirthdayCard`'s, if it is the same), as a GameTable
   table with chances through `{{Chancedisplay}}`; the note kept where it says
   what the game does not.
3. **The hand-typed tables replaced**, with the maintainer's go.

## How it runs

1. **Read-only, a stop**: the trap tiers against today's tables on every trap
   page, the talent's drop table with its code lines, and both drafted on the
   sandbox at 375 px and desktop.
2. **Published with the maintainer's go**.

## Coordination

W34 (subjects declared) converts the item subject; **the trap tables and the
Journeyman section are W39's** until it merges. Messages copy the wiki agent.

## Acceptance

- Every trap item's Trap Data matches the game's tiers, with `&times;`.
- The Birthday droptable matches the game's roll.
- No render error at 375 px or desktop.
- **CHECK, DON'T RECALL**: every value re-read from its source.
