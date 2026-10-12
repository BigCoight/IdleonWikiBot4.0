# Secretkeeper's location, and Royal Marble drop rates

## Measured, 2026-10-13 (1.22, live wiki)

- One NPC location in the game data is not an area: Secretkeeper's
  `Tutorial`. `Module:NPC` drew it through `{{Area}}`, putting Secretkeeper and
  `Quests/Blunder Hills` in `Category:Error Template Area`. Mobile Phone's
  `Every World Town` did the same through the old `Template:Npc`.
- A kill rolls a Royal Marble with `random < MarbleDrop(floor(map / 50)) *
  max(1, 100 - marbles found)`, `MarbleDrop(w) = 1 / (1000 + 300 * w^2) *
  bonuses`, dropping `RGshard<w>`. The card showed only `1 in 1,000`.

## The maintainer's answers, 2026-10-13

1. **The marble table lists the four marbles the kingdom reaches** (Leafy,
   Sandy, Frosty, Sparkly; Worlds 1 to 4), as the statue flair table does.
2. **One line under it gives the early boost** from the code: the first marble
   is 100x as likely, each one after 1x less, until the 99th.
3. **`Template:Npc` is fixed too**, so Mobile Phone's location is plain text.

Defaults not overruled: a location `Module:Area` does not find is written as
plain text, in `Module:NPC`'s infobox cell and on the Quests subpages.
