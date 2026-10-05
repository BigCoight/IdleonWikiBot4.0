---
task: W35
bump: minor
format: false
renderer: false
---
- **Item sources read from more of the game.** `ItemSourceRepo`'s routes
  move to `repos/item/sources/`, one module per family (`shops`, `drops`,
  `opened`, `rewards`, `crafted`, `custom`), and gain: card packs (all seven,
  a new account's odds of one pack giving a card, `CardPackCardRepo`), the
  Liquid Shop, the Level Up Gift bubble, Arcade balls (odds per ball), the
  Idle Skilling Crossover, Mining, Choppin and Catching nodes, traps (each
  critter, its shiny and its card), the forge, obol combining, obol stacks
  (exact odds including the raised third draw, `ObolStackRepo`), a random
  event boss's loot, Worship totem battles (each Soul by its totem's map),
  talents and star signs that roll items (It's Your Birthday!, Milkyway
  Candies, Gum Drop, Gum Drop Major), the Flurbo Shop's keychain rows and a
  dungeon's Loot Dice (keychains by tier), the Trash Island trades, the
  running event's box drop, and each dungeon's kill drops and monster cards
  by dungeon (`dungeon_kills` code fact, `DungeonKillRepo`).
- **Corrections.** The Flurbo Shop's rows 0 to 3 are keychain draws, not the
  dungeon keys their ids spell; a critter's and a Soul's own drop list is the
  trap's or the battle's, not a second source; an item the Gem Shop always
  sells is not a Limited Special; the Souls' code grant is Worship's and the
  island trades' grant is Island Expeditions', not Trapping's or the weekly
  shop's.
- **Code grants that name a place publish as that place** (`publish_as` in
  `overrides/names/code_grants.toml`): the Gem Shop's, the dungeons', the
  islands'. `overrides/tables/custom_sources.toml` keeps only what no route
  reads (27 entries), each under the kind it is, and is published in the
  data page.
- **Wiki naming** (`core/wiki/subjects/item_source.py`): a Gem Shop or
  Limited Special offer keeps its title only where it says more than the
  item's name, capitalised as a title; a bubble links its cauldron page at
  its heading; a dungeon and the giant-monster table take the wiki's names
  from `overrides/wiki/source_names.toml`.
- **`Module:ItemSources`**: a Type for every kind, linked to the page about
  it. An editor's note (`Template:ItemWrittenSourceStore`) is drawn as a row of
  its own, after the sources the game gives, and never replaces one;
  `Remove=yes` takes a read source off an item's page, its pages listed in a
  tracking category.
- **The old source system retired on the wiki.** No item page reads
  `ExtraSourceData` or `Module:SourcesQuery` any more. The 25 game items whose
  pages kept the old infoboxes draw `{{ItemInfobox}}` and `{{ItemSources}}`;
  the old infoboxes no longer query a Source line or a card's drop chance.
  `Module:Skilling`, `Module:RandomEvents` and the Critters, Refinery and
  Skilling row templates no longer emit `{{Sources/datarow}}`; the template
  and the module are marked retired.
- **Measured.** Build 1.22's data page: 7,211 sources on 2,084 items, from
  6,367 before. Of the 1,473 written sources on item pages, 1,306 are read
  from the game and 12 contradicted by it, and are removed; 70 event rows and
  84 others have no game source and stay, each with a Category. Of the 1,107
  `Sources/datarow` calls on hub pages, 972 are read from the game, 12
  contradicted and 88 already on the item's page; 13 moved to their item's
  page and the rest are removed. 158 written sources remain on item pages.

`format: false`: `ItemSourceRepo`'s exported keys and its TypeScript model
are identical between `main` and this branch (both exported from build 1.22);
the `SourceKind` enum gains 17 values, and `CardPackCardRepo`,
`ObolStackRepo` and `DungeonKillRepo` add exports of their own.
`renderer: false`: no rendered logic text moved. Tests: the 56 test files
that import the changed modules, 1,447 passed and 130 skipped for the
extracted builds a worktree does not hold; ruff and mypy clean on the 25
changed modules. `dungeon_kills` is a new code fact: `extract --facts-only`
on 1.22 adds it to `main`'s sections.
