# The Bestiary and Bestiary/Table from the enemy data

Read for task W27. Measured on the live wiki and `Module:Enemy/data.json` (build
1.22), 2026-10-04. The question round was answered by the maintainer the same day.

## Measured

- The Bestiary holds 153 tiles in 11 boxes. 128 are monsters the data holds by
  article title; 25 are Dungeon tiles (the data has no `page` for dungeon
  monsters: dungeon articles are a later task). 23 of the 25 match a data
  monster by name. **Dungeon Frog and Blue Gigafrog are not names the game
  holds**: the dungeon spawns `frogG` and `frogBIG`, the game's "Frog" and
  "Gigafrog" (the code gives the Blue one a hue filter), so they are the wiki's
  names for a dungeon variant.
- All 153 tiles link to existing articles and show existing pictures.
- **All 153 tooltips are empty today**: `Template:Bestiary/entry` reads
  `{{{Area}}}`, which no call supplies.
- The data adds, with an article: Ancient Golem and Crystal Glunko (World 5),
  Glunko The Massive and Verminous (Bosses), 12 World 7 monsters (`w7b1`-`w7b12`;
  no Idle or Walking gif on the wiki). Fallen Meteor, Bandit Bob (an NPC page),
  Purple Mushroom and Purple Demon (tutorial) are on no box.
- The data's `prev`/`next` chain is the game's order. It differs from the page
  only for Crystal Carrot (before Wood Mushroom), Boop (the data files it under
  Bosses; the page puts it in World 1) and the Events (Mr Blueberry before Plasti
  Doug in the data's order).
- The dungeon order on the page is `DungMobs` order; the data's array order is
  not. The data holds neither the page's three Dungeon rows (12, 9, 4) nor an
  order for them.
- `IdleOn:Embargoes/Emperor` is active; Massive Troll, Kattlekruk and Emperor are
  filler rows in the game (W15) and are tiled today.

## Decisions

1. **Every monster the data places with an article goes in its box**, picture-less
   tiles allowed: Ancient Golem, Crystal Glunko, Glunko The Massive, Verminous and
   the 12 World 7 monsters. Fallen Meteor, Bandit Bob, Purple Mushroom and Purple
   Demon stay out (no box holds them).
2. **The game's order and category.** Boxes are walked along the `prev`/`next`
   chain. Boop moves from World 1 to Bosses; Crystal Carrot precedes Wood
   Mushroom; Events are in the data's order.
3. **The Dungeon box is the 23 data monsters plus the two wiki-named tiles**,
   drawn from a wiki-owned list of names in today's order and rows. Nothing in
   the data gives the order or rows.
4. **The tile's hover is the monster's infobox**, as an item's hover is: a
   `Detailbox` of the stats, weakness and location, from the JSON. Figures are
   plain text from `Module:NumberFormater`: a hover span cannot sit inside the
   tooltip attribute. A scaled stat reads "Variable".
5. **Bestiary/Table is drawn with `T.draw` and no `style`**: the content chooses,
   so a phone gets number cards. Nine tables as today (Worlds 1-7, Bosses,
   Events); columns Name with picture, Attack, Health, Speed, Accuracy 5%,
   Accuracy 100%, Defense for 0, Experience, Respawn, Weakness, Area.

## Defaults taken (not asked)

- A new small `Module:Bestiary` reads `Module:Enemy/data.json` directly (no Cargo),
  one `#invoke` for the Bestiary and one for the table.
- The nine picture suffixes (`_Walking`, `_Bestiary.png`, `_(boss).png`) are the
  wiki's own file names, held in `Module:Bestiary`.
- `Template:Bestiary/entry` is kept and gains a `Tooltip` parameter.
