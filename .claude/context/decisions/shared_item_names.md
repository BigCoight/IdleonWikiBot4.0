# Items sharing a name

Decided with the maintainer, 2026-10-22.

1. **Mechanism: `[wiki_names]` in `overrides/tables/item_tables.toml`**, as for `Goldfish (Dungeon)`. The
   wiki's name for the item is its page, its picture file and its `{{ItemDisplay}}` argument, so
   `Module:ItemBox`, `Template:ItemDisplay` and `Module:Item` need no change. A separate
   `page`/`picture` field in `Module:Item/data.json` was rejected: `{{ItemDisplay}}` takes a title,
   so every caller would still have to name the item some other way.
2. **Which item keeps the plain name:** the Slab item (the earlier Slab slot where both are in
   it). The other takes the event and year (`Witch Hat (Halloween 2026)`); an item sharing a name
   with a page of another kind (a monster or card) takes a word for what it is
   (`Halloween Pumpkin (Hat)`, as `Dog Bone (NPC)`). The suffix is the wiki's choice: one line each.
3. **Scope: items with a page** (a Slab slot). Replica trophies and nametags, `Strung Jewels`,
   `Infinite Forge`, `Marvelous Obol Stack`, `Spice`, `Wooden Spear` and `REPLACE ME` have no Slab
   copy sharing a slot, so they get no line; `shared_names.problems` fails a build in which two Slab
   items share a name.
4. **Picture index:** a name match is refused where the wiki file's SHA-1 equals a game sprite
   other than the row's own (`assets/data/<key>.png`). The row takes the wiki file holding its own
   bytes, else records that its name is taken. A stricter test (any SHA-1 difference) was
   rejected: 395 files of 1.24 differ from their same-named sprite because editors upload other
   renders.
