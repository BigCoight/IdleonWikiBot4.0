---
task: W13
bump: minor
format: true
renderer: false
---
- **Seven more of the wiki's hand-written tables are drawn from the game's
  data**, each by one `#invoke` over a bot-written `Module:*/data.json`: the
  Royal Armory (Royal Guardian), Research's Grid, Farming's crops (330 row
  calls become one) and Sticker Depot, Cooking's Unlocking Recipes and
  Ribbon Multipliers, Breeding's Unlockable Mobs and Upgrade Tab, Gaming's
  Superbits and Palette, and the Dungeon ranks (1 to 90). Two new data pages,
  `Module:Gaming/data.json` and `Module:Dungeons/data.json`, with
  `subjects/gaming.py` and `subjects/dungeons.py`.
- **Item bonus slots keep the space the game's leading `_` stands for.**
  `models/item/definition.py`'s `_misc` joined `250` and `_BASE_DAMAGE` as
  `250Base Damage`; 22 values on 1.22 change in the export's `misc1`/`misc2`
  and in `Module:Item/data.json`.
- **Eleven code facts** (`_customblocks`): `armory_fills`, `crop_rules`,
  `sticker_depot`, `research_grid_fills`, `ribbon_rules`, `recipe_rules`,
  `cooking_spices`, `breeding_upgrades`, `gaming_layout`, `palette_rules`,
  `dungeon_ranks`. `core/extract/pushed.py` gains `push_at`, the push call
  itself for a value the code computes.
- **Twelve new repositories**, each documented with what its values mean and
  what the game does with them: `ArmoryFillsRepo`, `ResearchGridFillsRepo`
  (Worlds/7); `FarmingCropRepo`, `FarmingEventStickerRepo` (Worlds/6);
  `CookingRecipeRepo`, `CookingRibbonRepo`, `CookingSpiceRepo`,
  `BreedingUpgradeEffectRepo` (Worlds/4); `GamingSuperbitPlaceRepo`,
  `GamingPalettePlaceRepo`, `GamingPaletteRuleRepo` (Worlds/5);
  `DungeonRankRepo` (Dungeons).
- **Published values the game contradicts, corrected:** Farming's seeds all
  start from 0.3 (`SeedInfo[0][5]`), not their own column 5;
  `Module:GameTable`'s chance writes every significant digit, so a chance under
  1e-15 no longer draws `1 in INF`.
- **Gaming's Superbits and Palette are boards readable on a phone.**
  `Module:GameTable` gains `p.cards`, a board in the game's shape on every
  screen. On a wide screen each card holds its full text; on a phone each is a
  numbered tile linking to its line in a key below the board. The CSS is
  `Template:GameTable/styles.css` (TemplateStyles). `.claude/standards/wiki_editing.md`
  makes it the standard for any table laid out as a game's board.
- `subjects/royal_armory.py` is a package (`royal_armory/__init__.py`,
  `fills.py`); `subjects/shared.py` gains `figure`, `per_level` and
  `without_phrases`.

`format` was measured: build 1.22 exported with `main` (079e6585) and with
this branch, into two empty folders over the same sections, JSON only. The new
side has 24 files the old one lacks (the 12 repositories, under `list/` and
`repo/`); no file the old one has is missing; no key changed. Values changed in
`ItemRepo`, `SpecificItemRepo` and `StatBonusRepo` (`list/` and `repo/`): the
22 bonus slots' text. `FarmingEventStickerRepo.description` is classified in
`overrides/names/bonus_fields.toml` (Effect, the same text as
`EventShopUpgradeRepo.description`).

`renderer` is false: no rendered logic text moved (the change reads the
bundle into new `_customblocks` records and reads nothing through the logic
renderer).

Tests ran in the wt-W13 worktree, against a copy of build 1.22's sections
with the new facts extracted into it (`extract --facts-only`); other builds
are not in that copy, so their 124 tests skipped. Full suite: 4538 passed, 124 skipped, 4 failed. Three
(`test_docs::test_the_commands_page_is_what_the_parser_renders` and two in
`test_paths`) fail only under the plugin that points the run at the copy, and
pass without it (18 passed); `test_wiki_titles::test_a_new_page_is_named_in_title_case`
fails on `main` as well, on `Template:CompanionTable/price` (W1). ruff clean;
mypy reports the 80 errors in 7 files `main` reports, none in this change. After the merge,
`extract --facts-only --version 1.22` must run on `main` before the new tests
can read the facts.
