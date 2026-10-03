# Proposed task: calculators scoped to their row, drawn from the bot's data

Raised in W19 on 2026-10-03; confirmed by the maintainer as a task of its
own. For the architect to file on the board. W19 does not build it.

## What there is

- The wiki's calculators run on the Calculator gadget:
  `MediaWiki:Gadget-Calculator.js` loads mediawiki.org's
  `ext.gadget.Global-Calculator` (Template:Calculator's script). The script is
  not on this wiki.
- A field is a `<span class="calculator-field" id="calculator-field-<name>">`;
  a formula field carries `data-calculator-formula`, written by editors in
  the article or a notes page (Arcane Cultist's Wand Drops:
  `round(lvl5*5*max(1,bonus39))`, and four stat formulas on `bonus5`).
- **Fields are found by `id`.** A page that draws a field twice breaks it:
  on `User:BigCoight/sandbox/Table Looks/Upgrade List` each of Arcane
  Cultist's 6 calculator ids appeared 8 times, and the Wand Drops
  calculator showed "?" (W19 decision 12).
- Formulas are hand-written, apart from the game data they compute from; a
  game change does not reach them.
- In the browser pane the gadget's loader state stayed "loading", so its
  behaviour there could not be observed.

## What the task would build

1. **A wiki-owned calculator gadget**, scoped to the element that holds it (a
   card, a table row, a list line) instead of page-wide ids: a field is found
   within its own scope by a `data-` name, so a table drawn in two forms, or
   twice on one page, keeps working.
2. **Level inputs from the bot's data**: a row with per-level values
   (`{N per level}`, already published by the subject modules through
   `Module:GameTable`'s `p.perLevel`) gets a level box that recomputes that
   row's amounts, with no hand-written formula.
3. **Formulas that are not per-level** (Wand Drops' quality stats) held with
   the data on the notes page as now, but read by the new gadget within the
   row's scope.
4. **Migration** of the existing calculators, page by page, with the
   maintainer's go; the old gadget stays until no page uses it.

## Questions for the maintainer

1. Gadget pages (`MediaWiki:Gadget-*`, `MediaWiki:Gadgets-definition`) are
   not the bot's: written and tested on the sandbox, handed over, as W19
   does for its own gadget.
2. Which pages use the Calculator gadget today: count with
   `Category:Pages using gadget Calculator` before planning the migration.
3. Order relative to W19's new look: W19's opt-in draws each table once
   (decision 12, option 1), so the old gadget keeps working meanwhile; the
   new gadget is not a prerequisite.

## Size and model

Size M: one gadget (JS and CSS), additions to `Module:GameTable` for the
level box, and a migration list. Opus: the formula reading and the
migration need tracing through each page's notes.
