---
task: W25
bump: minor
format: true
renderer: false
---
- **Exotic Market data.** `Module:Farming/data.json` gains `exotic`: the
  game's 60 Exotic Market upgrades (`ExoticMarketUpgradeRepo`) in the game's
  order, each with its text, crop and bonus curve in the shared curve shape
  (`add`, or `decay` with x2 = 1000 where the game marks it diminishing). The
  20 placeholder rows (`NAME_MAGNI`) are left out. `format: true` for the new
  key. New test `tests/test_farming_exotic.py`.
- **GameCalculator, a gadget of the wiki's own**
  (`MediaWiki:Gadget-GameCalculator.js`, built by
  `.claude/scratch/W25/build_gadget.py` from mediawiki.org's Global-Calculator
  revision 8138392). It runs beside the Calculator gadget on its own `gtc-`
  classes. It adds the game's formula kinds (all of `Common.js`'s, 747,000
  values equal), numbers as `{{Numdisplay}}` writes them, `full`, `coins` and
  `picture` formats, the formula on hover, page fields, two-way fields, and
  level boxes (`span.gt-per` fills computed from their row's box, a box of
  their own outside rows, clamping). Every typed box carries a calculator
  mark, follows the skin's colours and widens with its digits up to six. It
  loads on `Category:Pages using gadget GameCalculator`.
- **The eleven `Common.js` calculators moved onto it** (decisions 17-27):
  `Template:ItemStampBonus`, `ItemStatueBonus`, `ItemGoldenFoodBonus`,
  `Boxdata`, `Talent`, `FamilyBonus`, `Guildbonus`, `Prayer`, `Stampdata`,
  `FarmUpg`, `Bubble`, and the four cauldron articles' settings box (page
  fields). `Common.js`'s blocks now run on nothing.
- **Level boxes on every generated table.** `Module:PerLevel` writes each fill
  as `span.gt-per` and adds the gadget's category. `Module:GameTable` gives
  each row with a fill, or with a formula naming its box (`lvl<key>`), one
  level box: a chip-shaped input pinned to a card's top right corner, after
  the name in a table. A row's `maxLevel` caps the box; `level = false` or
  `|level=no` turns boxes off.
- **The last Calculator-gadget fields moved:** the Tesseract notes, Coral
  Reef's costs (now the next level's cost) and Farming's Exotic Market.
  `Template:Calculator` is used on no article.
- **Sushi Station** drops the `Base Value / Level` column.

**Wiki writes, each with the maintainer's go,** read back identical:
`Template:GameCalculator` 100363; step 1 and 2 templates 100478-100492,
100523, 100524; `Module:PerLevel` 100531; `Module:GameTable` 100953, 101009;
`Module:SushiStation` 100954; `Module:GameTable` 101057 and 101065 (a table's box on the title's line); `Module:Tesseract` 101010;
`Data:Tesseract Notes` 101011; `Module:CoralReef` 101012; `Module:Farming`
101013. The maintainer installed the gadget: last build 7f11c695, revision
101014.

**Measured after publishing:**
- 24 articles with level boxes: 717 boxes, 0 errors, all in the gadget's
  category, 0 Calculator-gadget fields.
- 216 pages with `Common.js`-replacement calculators: 3,177 fields, 0 errors.
- All 2,827 pages that use `Module:GameTable` render without a module error
  after step 3, and all 2,821 after the title-line placement (101065).

**Tests:** run in `wt-W25` on the files the change touches:
`tests/test_farming_crops.py`, `tests/test_farming_exotic.py` and
`tests/test_wiki_world6_subjects.py`, 19 passed. They ran against the main
checkout's extracted 1.22 sections (read through a pytest plugin that points
`idleonwikibot.paths` there); in the worktree alone, 16 of them skip because
1.22 is not extracted. `ruff` and `mypy` on `farming.py` and the test file: no
issues. Gadget tests (`node`): number ladder 28 of 28, game functions 747,000
equal.
