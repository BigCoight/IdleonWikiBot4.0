# Task W36 — Gaming: the Fertilizer upgrades priced in bits, and the Seashell rank calculator

**Model:** Opus · **Size:** M · **Touches:** `core/wiki/subjects/gaming.py`, `Module:Gaming` and its data page, a bit display shared by every page that prices in bits, the Gaming article

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its
"Calculators and template quirks" section, and the coins rule ("Coins have one
list"), which the bits follow.

## Source

GitHub issue #4 on `BigCoight/IdleonWikiBot4.0`, "Claude To-Do List (Part 3)",
filed by tomxc on 2026-10-05. Quoted as given.

## What was asked

1. > On Gaming page, Fertilizer section, add a table that provides more info
   > about each of the 3 upgrades, and add calculators that show the bit cost
   > for each level and the corresponding increases in effect. For bit costs,
   > display the values with bit units as the game has them, so instead of
   > only white bits, change the display to different color bits up to gold
   > bits with the corresponding change in base value for each bit type. Bit
   > value notation uses the M, B, T, Q system for all bit colors until the
   > highest bit color of gold bits, when it continues into e notation at e18
   > (so no QQ display in this case).
2. > On Gaming page, Imports section, Elegant Seashell rank table, add
   > calculator to display the rank info for any rank after the rank 40+ table
   > cell

## What there is, measured 2026-10-05

- `Module:Gaming` draws the Elegant Seashell ranks (`p.shellRanks`), grouped by
  the picture the Gaming screen draws, ending in a "40+" cell.
- `GamingUpgradeRepo` and `GamingSeashellRankRepo` exist
  (`models/world5/gaming_upgrade.py`, `gaming_seashell_rank.py`); whether the
  Fertilizer upgrades' cost and effect curves are in them is the first
  measurement.
- **Coins** have one list, `Module:CoinDisplay/coins.json`, read by the
  module, the gadget and `Common.js`. Bits get the same shape: one list of bit
  colours with their base values, read everywhere a bit price is drawn.

**Repositories (the maintainer, 2026-10-05: "yes")**: this task may build
`GamingFertilizerRepo` and the Fertilizer branches of the `gaming_rules` fact.

## What it builds

1. **The Fertilizer table**: the three upgrades from the game's data, their
   effect and cost per level, with a level box and cost lines (the gadget's
   `levelGroup`), the cost drawn in bit colours.
2. **The bit display**: the game's bit colours and base values from its code,
   in one list; a bit amount drawn as the game draws it (M, B, T, Q per colour,
   e notation past e18 in gold). The gadget draws it the same way, from the
   same list.
3. **The Seashell rank calculator**: an "at N" box beside the 40+ cell, giving
   a rank's requirement for any rank past 40, from the formula the table is
   drawn from.

## How it runs

1. **Read-only, a stop**: the upgrades' curves and the bit colours with their
   code lines, the rank formula past 40, and the three drafts on the sandbox
   at 375 px and desktop.
2. **Published with the maintainer's go**; the gadget part goes to the
   maintainer to install.

## Coordination

W34 converts subjects to a declared form; **the Gaming subject and
`Module:Gaming` are W36's** until it merges. Messages copy the wiki agent.

## Acceptance

- The Fertilizer table and its calculator agree with the game at three levels.
- Bit costs show colours and notation as the game does, from one list.
- The Seashell box gives the requirement for any rank past 40.
- **CHECK, DON'T RECALL**: every figure re-read from its source.
