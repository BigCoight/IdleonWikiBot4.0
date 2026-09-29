# Task W8 — Explain each Royal Armory placeholder, per level

**Model:** Opus · **Size:** M · **Touches:** `repos/misc/upgrades/armory_upgrade_repo.py`, `core/wiki/subjects/royal_armory.py` (the Armory's data page since W9), `wiki/Module_RoyalArmory.lua`

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.** It
follows W1, which published the table: build on its module and data page.

## What and why

The Bonus column of
[The Royal Armory](https://idleon.wiki/wiki/Royal_Guardian#The_Royal_Armory)
prints the game's descriptions, which carry placeholders: `{` for the upgrade's
bonus, `$` for a value the game computes. The page shows them as `X`, which
tells a reader nothing. Each is to be explained from the game's code: under the
description, in `<small>`, **the amount per level with its unit or label**. In
some cases the placeholder is replaced by a full sentence instead.

## The maintainer's cases, and the rows behind them

Shelf `n` is `ArmoryUpg[Research[43][n-1]]`, as W1 publishes it. The columns
are shown as the game ships them on 1.22.

| Shelf | Row | Upgrade | Description as shipped | Wanted |
| --- | --- | --- | --- | --- |
| 2 | 46 | Royal Talent Points I | `+{ Talent PTS for the Royal Guardian class.` | `+1 Talent PTS per level` under it |
| 3 | 58 | Solo Militia Status | `… each kill has a {% chance to count as extra!` | `+4% per level` |
| 5 | 9 | Blunder Outpost PTS | `All of your Outposts in World 1 get +{ PTS …` | `+1 PTS per level` |
| 8 | 37 | Parchment of Enchantment | `… a 1 in $ chance to drop Parchments …` | Left as it is, **unless** the change in the chance per level can be worked out; then state it |
| 12 | 71 | Trading Rank | `Each Trading Rank of an Outpost gives +1 PTS for Upgrades.$` | Replace `$` with `You now get +1 additional PTS every X Ranks`, and explain that X starts at 10 and falls by 1 each level |
| 17 | 79 | Compounding Outposting | `… Currently giving $` | Explain the **four** bonuses that can be selected, one active at a time |
| 28 | 68 | Kingdom Sovereignty | `… Next Unit: $` | Replace with a table, collapsed by default, of the unit gained at each level: level 1 Commander in World 1, level 10 Knight in World 3, and so on |

The maintainer's per-level figures above are expectations to check against the
code, not values to copy. **Every shelf with a placeholder gets the same
treatment**, not only these seven.

## The Bonus Per Lv column goes

The maintainer, 2026-09-29: **remove the "Bonus Per Lv" column** where its values
can be folded into the full description text, as other tables were today. The
per-level figure appears in the Bonus description itself (the placeholder
filled, and the `<small>` line under it). The column is dropped only when every
row's value is carried into its description. A row whose value cannot be
carried is named in the report, and the column then stays until the maintainer
rules.

## Where the values come from

`ArmoryUpgBonus` (505 references in `N.js`) computes each upgrade's bonus;
`ArmoryUpgCost`, `ArmoryUpgTotal` and `ArmoryUpgUNLOCKED` sit beside it. The
description's `{` and `$` are filled by the code that draws the Armory; find
that code, and read each shelf's formula from it. `harness/` runs a game
function offline where reading is not enough.

- **Per-level amount**: from the formula, as a number with its unit (`PTS`,
  `%`, `Talent PTS`). A formula that is not linear in the level is stated as
  what it is, not flattened to a single per-level figure.
- **Every number** through `{{Numdisplay}}` (or `Module:NumberFormater`) per the
  guide's Numbers section; a chance through `{{Chancedisplay}}`.

## Open questions

1. **Where the explanation lives**: computed by the bot into `data.json`, one
   field per row, or written by editors in the notes? A formula the bot reads
   from the code belongs to the bot. A sentence like Shelf 12's is wording.
2. **Shelf 28's table**: are the units per level in a game table, or only in
   the code? The table is published from whichever holds it.

## Acceptance

- Every shelf whose description carries `{` or `$` shows an explanation from
  the game's code, or states why none can be given.
- Shelves 2, 3, 5, 12, 17 and 28 read as the table above asks, with the values
  checked against the code. Shelf 8 states the per-level change, or is left
  as it is with the reason.
- Shelf 28's table is collapsed by default.
- The "Bonus Per Lv" column is gone, and every row's per-level value is in its
  description; or the rows that cannot be carried are named.
- A test pins at least one per-level value per formula kind on 1.22.
- The page renders with no errors, no `<BAD NUMBER>` and no `1 in INF`.
