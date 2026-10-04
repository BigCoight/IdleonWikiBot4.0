# Task W25 — Calculators scoped to their row, from the bot's data

**Model:** Opus · **Size:** M · **Touches:** a calculator gadget (handed to the maintainer: `MediaWiki:Gadget-*`, `MediaWiki:Gadgets-definition`), `wiki/Module_GameTable.lua` (a level box), the pages that use calculators

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, then
W19's decisions 12, 13 and 18 in
[`context/decisions/look_w19.md`](../context/decisions/look_w19.md). Proposed in
W19 and confirmed by the maintainer as a task of its own
([`context/state/calculator-task-proposal.md`](../context/state/calculator-task-proposal.md));
filed 2026-10-03.

## What there is, measured 2026-10-03

- **The gadget**: `MediaWiki:Gadgets-definition` loads `Calculator.js` by
  default (category "Pages using gadget Calculator"), which loads
  mediawiki.org's `ext.gadget.Global-Calculator` (`Template:Calculator`'s
  script). The script itself is not on this wiki.
- **Where it is used**: 3 articles, Arcane Cultist, Farming and Coral Reef, and
  4 sandbox pages, all through `Template:Calculator`.
- **A field is a `<span class="calculator-field" id="calculator-field-<name>">`**;
  a formula field carries `data-calculator-formula`, written by editors in the
  article or a notes page (Arcane Cultist's Wand Drops:
  `round(lvl5*5*max(1,bonus39))`, and four stat formulas on `bonus5`).
- **Fields are found by page-wide `id`.** A page that draws a field twice
  breaks it: on a W19 sandbox each of Arcane Cultist's 6 ids appeared 8 times
  and Wand Drops showed "?". W19 keeps one copy of every cell (decision 18), so
  today's calculators work; the limit stays.
- Formulas are hand-written; a game change does not reach them.

## What it builds

1. **A wiki-owned calculator gadget, scoped to its element** (a card, a table
   row, a list line): a field is found within its own scope by a `data-` name,
   so a table drawn twice, or a card and a row of the same data, keeps working.
2. **Level inputs from the bot's data**: a row with per-level values
   (`{N per level}`, published through `Module:GameTable`'s `p.perLevel`) gets a
   level box that recomputes that row's amounts, with no hand-written formula.
3. **Formulas that are not per-level** (Wand Drops' quality stats) kept with the
   data on the notes page as now, read by the new gadget within the row's
   scope.
4. **Migration** of the three articles' calculators, page by page, with the
   maintainer's go; the old gadget stays until no page uses it.

## How it runs

1. **Read-only, a stop**: every calculator on the three articles, its fields
   and formulas, and the gadget's design shown on the sandbox, with the
   questions.
2. **The gadget and the level box**, on the sandbox; gadget pages handed to the
   maintainer (the bot does not edit `MediaWiki:`).
3. **The migration**, one article per go.

## Open questions

1. **Which rows get a level box**: every row with a `{N per level}`, or only
   where a reader is likely to compute (upgrade tables)?
2. **The old gadget**: removed from the definition once no page uses it, or
   kept?

## Coordination

W24 and W26 run alongside (2026-10-03). W26 reshapes the cards in
`Module:GameTable`; this task's module changes wait until W26 merges, then build
on the new markup. W24 also edits Coral Reef.

## Acceptance

- A field drawn twice on one page computes in both places.
- A row with per-level values recomputes from its level box, checked against
  the game's value at three levels.
- The three articles' calculators give the same results before and after.
- Gadget pages tested on the sandbox and handed over.
