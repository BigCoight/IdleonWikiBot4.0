# Task W26 — Cards in a grid, in the Main Page's style

**Model:** Opus · **Size:** S · **Touches:** `Template:GameTable/styles.css`, `wiki/Module_GameTable.lua` (only if the markup must change)

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its
"Every bot table" section, and W19's decisions 17–28 in
[`context/decisions/look_w19.md`](../context/decisions/look_w19.md). A follow-up
to W19 (merged).

## What the maintainer asked, as given

> Few things, we have to try and minimise wasted space, there could easily be 4
> or so cards here. Secondly, the main page has this purple border and
> different colour background for the cards. can we do the same thing?

Shown: Smithing's "Beginner Tier" upgrade cards (Boxing Gloves, Wooden Spear, …)
one to a row across the full width, most of each row empty; and the Main Page's
Items box.

## What there is, measured 2026-10-03

- **Upgrade cards are one per row** at every width (W19's U3 on a desktop), so a
  short card leaves most of the row empty.
- **The Main Page's look is in `MediaWiki:Timeless.css`** (the skin), through
  its theme variables:
  - `.mainpage-container`: `border: 1px solid var(--accent-1)` (the purple
    border), `background: var(--base-2)`, `border-radius: 3px`,
    `box-shadow: var(--box-shadow)`, padding `.5em .8em 0`;
  - item tiles: the picture on a `var(--accent-2)` square (48 px, radius 3 px),
    the name bold in `var(--contrast-1)`; on hover `var(--accent-3)`;
  - tile grids: `grid-template-columns: repeat(auto-fill, minmax(140px, 1fr))`
    (120 px on a narrow screen); item lists 3 to a row, 2 on a phone.
- TemplateStyles on MediaWiki 1.43 accepts `var()`, so the cards can use the
  skin's own variables and follow its theme.

## What it builds

1. **Upgrade cards in a grid**: `repeat(auto-fill, minmax(<min>, 1fr))`, the
   minimum chosen so a desktop shows about 4 (around 280 px; shown at 2 or 3
   values), one on a phone. Number cards and boards are checked too.
2. **The Main Page's look on every card**: the purple border, the lighter card
   background, the radius and shadow, and the picture on its accent square,
   through the skin's variables.
3. Nothing about what a card holds changes; one copy of every cell (calculator
   ids) stays.

## How it runs

1. **On the sandbox, a stop**: Smithing's Beginner Tier and two other kinds of
   card page (a number-card table, a board) at 375 px, 850 px and desktop,
   before and after, shown to the maintainer.
2. **Published with the maintainer's go**, one stylesheet edit (and the module
   only if needed), purged and scanned on a page from each bot module.

## Acceptance

- A desktop shows about 4 upgrade cards to a row on Smithing; a phone one.
- Cards carry the Main Page's border, background and picture square, in light
  and dark themes.
- No page that draws through `Module:GameTable` renders worse at any width.
