---
task: W39-trap-birthday
bump: minor
format: false
renderer: false
---
- Every trap item page draws its Trap Data from the game's trap box tiers
  (`Module:Trapping/data.json`) through `{{ItemSections}}`: each box type the
  trap can choose, 1 up to its own. The nine hand-typed `{{Traps/row}}` tables
  (Cardboard, Silkskin, Wooden, Natural, Steel, Meaty, Forbidden, Containment
  of the Zrgyios, Prehistoric) are replaced; Royal and Egalitarian already
  drew it. They corrected three rounded times (Natural's 2633.33 and 8633.33
  minutes, the last Royal tier's 40316.67) and a shiny rate drawn on boxes
  with no shiny.
- `Module:Trapping` draws one `Module:GameTable` card a box: picture, name, a
  chip naming the multipliers the box touches, one on the box the page's trap
  adds, a GameCalculator slider over the box's tiers with "Tier n of N", and
  the tier's Time and each touched multiplier with its rate an hour in
  brackets (`100× (0.833×/h)`). A multiplier 0 on every tier of a box has no
  line; one 0 on some tiers is written `0×`. Every tier the game's Place Trap
  screen offers is drawn, Wooden Traps' five included. The Trapping article's
  Trap Box Efficiency table is the same cards.
- Each slider's fields carry their box in the id (`trap3tier`), so a slider
  moves only its card; a value under 1,000 is first written without a hover,
  as the gadget's game format writes it. Units are text after a field.
- `Template:Traps/row` and `Template:Traps/head` are used by no article. The
  Trapping article's link to the table points at its section.
- Checks: the change is Lua and wikitext; no bot Python changed, so no test
  file applies and none ran. `ruff` passed on the three scratch scripts. Live
  re-check after the purge of 2,300 pages: 11 trap pages and Trapping, 63
  sliders, 0 errors, 0 bad numbers, no repeated field id.
- Not in this change: the Journeyman "It's Your Birthday Droptable" section.
  It is converted once the talent's roll is read from the game's code into a
  repository.
