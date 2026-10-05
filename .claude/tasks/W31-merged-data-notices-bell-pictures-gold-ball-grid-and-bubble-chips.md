# Task W31 — One Data notice per page, full Bell Action pictures, the Gold Ball 3×3 grid, and bubble chips by level

**Model:** Sonnet 5.5 · **Size:** M · **Touches:** `wiki/Module_GameTable.lua` (the notice heading, card styles), `wiki/Module_Alchemy.lua` (chips), `wiki/Module_Caverns.lua`, `wiki/Module_Arcade.lua`, the TemplateStyles they use

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its
"Every bot table" and "Cards read well (W26)" sections.

## Source

GitHub issue #3 on `BigCoight/IdleonWikiBot4.0`, "Claude To-Do List (Part 2)",
filed by tomxc (items 2, 5, 6, 8). Quoted as given.

## What was asked

1. > Dancing Coral page has two Data notices; is it possible to detect when a
   > page would generate more than one row of Data notices and combine them to
   > reduce redundant text?
2. > Cards for The_Caverns/Shallow_Caverns The Bell Actions section should have
   > special CSS styling to not limit the image into a square, so the full
   > image label can be seen.

   With a screenshot of the wanted look:
   https://github.com/user-attachments/assets/1185cba1-9f15-4f59-b89c-fd1742bf0bf4
3. > On https://idleon.wiki/wiki/Arcade/Gold_Ball_Shop_Rotations have special
   > css styling to force cards to display in a 3x3 grid (3 cards per row, 3
   > rows) to match the in-game appearance
4. > On Alchemy Bubble cards, show these level thresholds for the chips
   > instead: Lv 25, 50, 100, 200, 500, 1000, 2000, 5000, 10,000, 20,000,
   > 50,000, 100K

## What there is, measured 2026-10-04

- **Dancing Coral** (765 bytes): one call, `{{#invoke:CoralReef|dancing}}`,
  yet two Data notices render. Find where each comes from (one per `T.draw`
  call, or per data page) before choosing the fix.
- The other three: measure on the live pages (which module draws them, the
  card style in use, the chip levels today).

## What it builds

1. **One Data notice per page**: where a page's tables would draw several,
   one notice names every data page and notes page they read. A rule in
   `Module:GameTable`, so every page gets it.
2. **Bell Actions cards**: the picture at its own aspect, label whole, as in
   the screenshot; a card option, not a page-only hack, if other boards can
   use it.
3. **Gold Ball Shop Rotations**: three cards per row at desktop, as the game
   shows; at 375 px whatever the guide's board rule gives.
4. **Bubble chips** at the levels above, on every Alchemy bubble card.

## How it runs

1. **Read-only, a stop**: each item's source located, and each change drafted
   on the sandbox at 375 px and desktop, before and after side by side.
2. **Published with the maintainer's go**, revision-guarded, purged and
   scanned; W26's scroll-performance rule kept (no translucent layers).

## Coordination (W30, W31 and W32 run together, 2026-10-05)

The dispatch prompt's COORDINATION section is the rule: who owns each shared
file, that a request to the owner waits for the answer, and that every message
copies the wiki agent. In short: **W31** owns `Module:GameTable` and the
notes modules, and W32 publishes no table until W31's GameTable change is
live; **W32** owns `core/bonuses/`, `StatBonusRepo` and `bonus_fields.toml`,
and W30 tells it each new field that states a bonus; **W30** owns Minigames'
Darts table and its new repositories.

## Acceptance

- Dancing Coral, and every page that drew several, shows one Data notice.
- The four pages render with no error at 375 px and desktop.
- **CHECK, DON'T RECALL**: every page and count re-read before it is relied
  on.
