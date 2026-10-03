# Task W26 — Make every card read well: a style list, a check, and one review sheet

**Model:** Opus · **Size:** M · **Touches:** `Template:GameTable/styles.css`, `wiki/Module_GameTable.lua`, subject modules where a card's content order is set, `standards/wiki_editing.md`, a review sheet on the sandbox, `.claude/scratch/card_check.py`

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its
"Every bot table" section, and W19's decisions 17–28 in
[`context/decisions/look_w19.md`](../context/decisions/look_w19.md). A follow-up
to W19 (merged).

## What the maintainer asked, as given

> Few things, we have to try and minimise wasted space, there could easily be 4
> or so cards here. Secondly, the main page has this purple border and
> different colour background for the cards. can we do the same thing?
>
> Specifically with the recipe cards here, we should have the recipe start at
> the bottom, and we should have the quantities like 1x Crimson String instead
> of Crimson string 1. We can update a lot of the styles to read better, but I
> dont know how to get the worker to know whats wrong without me looking though
> every single table.

Shown: Smithing's "Beginner Tier" upgrade cards (Boxing Gloves, Wooden Spear,
…) one to a row across the full width; each card lists its materials as
`Crimson String 1`, then "Recipe From Start of the tab", then `# 1 Exp 3 LV 1`.
And the Main Page's Items box.

## The approach: rules, a check, one sheet

The maintainer should not have to look at every table. So:

1. **A written style list** in `standards/wiki_editing.md` ("Cards read
   well"), seeded with the rules below. Every comment the maintainer makes
   becomes a rule, applied to every table of its kind, not a fix to one table.
2. **An automatic check** (`.claude/scratch/card_check.py`) that renders every
   bot table and flags what a script can see: a quantity written after its item
   (`Crimson String 1`), a card far wider than its content, empty lines, a raw
   placeholder. Re-run at the end; it stays as a check, like W24's
   `bonus_sweep.py`.
3. **One review sheet**: a sandbox page (`User:<account>/sandbox/Card Review`)
   drawing one sample card from **every** bot table through the live module, so
   the wiki renders it with the real CSS, grouped by kind (upgrade, number,
   board, recipe). The maintainer opens it once, on a phone and a desktop, and
   names what reads badly. Before it is shown, a reviewer pass checks every
   sample against the style list and fixes what the list already covers, so
   the maintainer sees what is left.

## Seed rules (the maintainer, 2026-10-03)

- **Quantity before the item**: `1x Crimson String`, not `Crimson String 1`.
- **What it is first, where it comes from last**: a recipe card's materials and
  numbers at the top, "Recipe From …" at the bottom.
- **No wasted width**: cards in a grid, `repeat(auto-fill, minmax(<min>, 1fr))`
  with the minimum chosen so a desktop shows about 4 upgrade cards (around
  280 px; shown at 2 or 3 values), one on a phone.
- **The Main Page's frame on every card**, through the skin's own variables
  (`MediaWiki:Timeless.css`): `border: 1px solid var(--accent-1)` (purple),
  `background: var(--base-2)`, `border-radius: 3px`,
  `box-shadow: var(--box-shadow)`; the picture on a `var(--accent-2)` square
  (48 px, radius 3 px); hover `var(--accent-3)`. TemplateStyles on MediaWiki
  1.43 accepts `var()`, so the cards follow the light and dark themes.
- Unchanged: what a card holds; one copy of every cell (calculator ids).

## How it runs

1. **The sheet and the seed rules, on the sandbox, a stop**: the review sheet
   built, the seed rules applied on the sandbox, shown at 375 px, 850 px and
   desktop. The maintainer's comments become rules.
2. **The rules applied**, with the maintainer's go: the stylesheet, the
   module's card layout (content order, quantity form), and any subject module
   that sets a card's order; published, purged, and checked by
   `card_check.py` and on the sheet.
3. **The style list written into the guide**, so later tables follow it.

## Coordination

W24 and W25 change bot modules and `Module:GameTable` too. Merge `main` before
publishing; a stylesheet edit reaches every bot table at once.

## Acceptance

- Smithing's recipe cards read `1x Crimson String` with "Recipe From" at the
  bottom, about 4 to a row on a desktop, one on a phone.
- Every card carries the Main Page's frame, in light and dark themes.
- `card_check.py` reports nothing on a re-run over every bot table.
- The review sheet exists and stays, so the next comment round is one page.
- The guide's "Cards read well" list holds every rule agreed.
