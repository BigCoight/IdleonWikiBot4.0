# Batch 3: rendered differences from the live modules

Every call of each subject compared with compare.py (TemplateSandbox, local
GameTable, data as the bot builds it now). Calls not listed are byte-identical.

- Sailing Ships: none (8 of 8 calls the same).
- Tasks (69 of 77 the same):
  - A task or purchase text the game ends with a space loses that space
    (invisible in the render; 1 task table, 1 shop).
  - The merit shop's `}` words are drawn ("Inventory Bag B / C / E / F / H",
    "Nautilus Shoes / Pants / Torso / Helmet"); the live module drew none,
    since a list read through mw.loadJsonData cannot be joined with
    table.concat (7 shops).
- Wind Walker, Worship, Breeding, Dungeon, Dungeon Items, Portal Requirements,
  Card Pack, Limited Specials, Anvil (tab), Trapping: none.
- Events (54 of 55 the same, compared on the live data page; not published in
  this batch): Summer Break 2023's Beach Oyster says where it cannot be opened
  in full ("in the Colosseum or in The Rift"); the live module dropped the
  second place, its list being read through mw.loadJsonData.
