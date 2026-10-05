# Trap Data and the Birthday droptable

The maintainer's answers, 2026-10-06, given on rows measured from build 1.22.

## Measured before the answers

- Eleven trap items. Nine carry a hand-typed Trap Data table of
  `{{Traps/row}}` rows (Cardboard, Silkskin, Wooden, Natural, Steel, Meaty,
  Forbidden, Containment of the Zrgyios, Prehistoric). Royal Traps and
  Egalitarian Traps call `{{ItemSections}}`, which draws `Module:Trapping`.
- The 46 hand rows match `Module:Trapping/data.json` except three roundings:
  Natural's 2634 and 8634 minutes (game 2633.33, 8633.33), and the last tier of
  Forbidden, Containment and Prehistoric, 40317 minutes (game 40316.67).
- The hand tables head five columns over the seven cells `{{Traps/row}}`
  writes, and the template takes an absent multiplier as 1: Cardboard shows a
  shiny rate of `3x/h` on a box with no shiny.
- The template's efficiency is `60 / minutes × multiplier`, an amount an hour.
- The talent's roll is the `Gift` animation callback: `randomFloatBetween(0,
  100)` under 4, 10, 13, 14.5, 15, 30, 40, 46, else the Gem, and a second draw
  under 20 drops the item twice. `Module:BirthdayCard` is the Birthday Card
  item's table (a Birthday Hat recipe at 1 in 75, else Spore Cap), not the
  talent's. No repository reads the roll from the code; the bot holds it only
  in `overrides/tables/ability_drops.toml`.

## Answers

1. **A trap page shows every box type the trap can choose**, 1 to its own,
   as the earlier rule in `drawing_hand_written_tables.md` says and
   `Module:Trapping.forItem` draws. The nine hand tables become
   `{{ItemSections}}`, as Royal and Egalitarian already are.
   Rejected: the trap's own box only (the hand tables' shape).
2. **`Module:Trapping` draws through `Module:GameTable` for both readers**:
   the trap item pages and the Trapping article's Trap Box Efficiency table.
   One draw, one look; `Template:Traps/head` and `Template:Traps/row` are left
   with no reader. Rejected: a second draw for the item pages only.
3. **Seven columns, as today**: Box, Time, Qty, EXP, Shiny, and the three
   rates an hour. Multipliers and rates go through `{{Numdisplay}}` and are
   written with `&times;`. A multiplier the box does not have is blank, never
   an implied 1; a 0 the game gives is written `0&times;`.
   Rejected: a multiplier and its rate in one cell.
   **Superseded by 5** after the sandbox: the table read worse than cards.
5. **One card a box, a slider over its tiers** (the maintainer, on the
   sandbox). The card holds the box's picture and name, a chip naming the
   multipliers it touches and one on the box the page's trap adds; its text
   is a GameCalculator range field over the tiers with "Tier n of N", and
   below it foot lines for Time and each touched multiplier at that tier,
   the rate an hour in brackets beside it (`100× (0.833×/h)`). A multiplier
   0 on every tier of the box is not drawn at all, not dashed (shiny on an
   EXP box, Natural Traps' quantity); a 0 on some tiers is written `0×`.
   Each field's id names its box (`trap3tier`), so a slider moves only its
   card. Units are text after the field. Rejected: a tier table inside each
   card; Time and the multipliers as GameTable foot columns, which dash a
   field a card lacks.
6. **Every tier the game offers is drawn.** Wooden Traps has five: the
   Place Trap screen draws all of `TrapBoxInfo[box]` (up to six), including
   the two 5-day tiers of 200× quantity with 0 EXP and 0 quantity with 200×
   EXP.
4. **The Birthday droptable waits for a code fact.** The `Gift` roll is read
   from the code into a repository (bands in the code's order and the
   double-drop chance) by a new task the architect files; the Journeyman
   section is converted after that task merges. This task does the traps.
   Rejected: drawing now from the written override; leaving the section
   unplanned.
