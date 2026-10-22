# Task W93 — Items sharing a name get their own page and picture

**Model:** Sonnet 5.5 · **Size:** M

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its "Code that lasts", "Go easy on the wiki's server" and "Design on sandbox copies" sections above all. **Lean**: fewest calls, batched scripts, short reports.

## Source

The maintainer, 2026-10-22: the new Witch Hat page shows the wrong picture. 1.24 adds a second item named "Witch Hat": `EquipmentHats145`, the Halloween 2026 hat; the old one is `EquipmentHats26`.

## State on the wiki (set by the 1.24 update)

- `Witch Hat` pins `EquipmentHats26` (`{{ItemInfobox|EquipmentHats26}}` and the rest).
- The new page `Witch Hat (Halloween 2026)` draws `EquipmentHats145`; its sprite is `File:Witch Hat (Halloween 2026).png`, taken from `assets/data/EquipmentHats145.png`.

## What is wrong

- The infobox module builds the picture as `'File:' .. name .. '.png'` from the item's display name, so both pages show `Witch Hat.png`, the old hat.
- `ItemDisplay` links by name, so links to the new hat lead to the old hat's page.
- The bot's picture index (`wiki-pictures`, `generated/exported/1.24/pictures.json`) matches `EquipmentHats145` to `Witch Hat.png` "by row name" without checking that the sprite is the same.

- A second case, set up by the 1.24 update: `Halloween Pumpkin` is now the card page (`CardsY18`, with its drop table); the hat `EquipmentHats36`, item name "Halloween Pumpkin", moved to `Halloween Pumpkin (Hat)` and is pinned there. `{{ItemDisplay|Halloween Pumpkin}}` and the hat's picture still resolve by name, so they reach the card page and `Halloween Pumpkin.png`. `Halloween Grave` is a card page too (`CardsY25`); `Halloween Grave Card` and `Halloween Pumpkin Card` redirect to the card pages. The field must give `EquipmentHats36` the page `Halloween Pumpkin (Hat)` and `EquipmentHats145` the page `Witch Hat (Halloween 2026)`; an item whose name a card page or another kind of page holds is a shared name too.

## The work

- An item whose display name another item also holds carries its own page and picture name in `Module:Item/data.json`. The infobox and `ItemDisplay` read them, falling back to the name for every other item. Which item keeps the plain name, and how the other's page is named (here "(Halloween 2026)"), is a rule drawn from the game: ask, shown on every shared name in 1.24, not only this one.
- The picture index refuses a name match whose sprite differs from the wiki file (SHA-1 or pixels; the index already finds files by SHA-1). The row then gets the file its own naming gives, or says why it has none.
- `Module:Item` and `ItemDisplay` are widely used: design on sandbox copies, save each live module once with the maintainer's go, data page first.

## Acceptance

Both Witch Hat pages show their own picture, links to each reach its own page, and the picture index matches no shared-name row to another item's sprite on 1.24. Tests check invariants. **CHECK, DON'T RECALL.**
