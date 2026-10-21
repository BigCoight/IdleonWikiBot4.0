# Hand-typed game data in `idleonwikibot/` (read-only audit, 2026-10-21)

Line numbers are from `main` at `6759ce05`; measure again before acting.

**Why the existing guards do not protect a new build.** The cost tests in `tests/test_cost_formula.py` and `tests/test_formula_tables.py` run against the 1.22 fixture: they prove a hand copy matched 1.22. The decipher text-match tests (`test_wiki_caverns.py`, `test_wiki_sailing_ships.py`) read the installed build but are `@slow` and never run on update day. Only `version.problem()` calls fire during a run.

## A — copies of something the bot already reads (worst)

| Where | Constant | Already read by |
| --- | --- | --- |
| `subjects/arcade.py` (`ARCADE_MAX_LEVEL`, `_ARCADE_COSTS`, `_ARCADE_STANDARD`); `repos/arcade/arcade_bonus_cost_repo.py` (`LEVELS = range(0, 100)`) | top level and `ArcadeCost` branches; 1.23 added levels 101–102 (currencies `OptionsListAccount[324]`, `[625]`) | `ARCADE_COST` fact |
| `bubba.py`, `spelunking/shop.py`, `royal_armory/__init__.py`, `sneaking.py`, `dungeon_items.py`, `sushi_station.py`, `minehead.py`, `grimoire.py`, `tesseract.py`, `orion.py`, `poppy.py`, `minigames.py` (`PRICES`), `caverns/camp.py` | each system's cost formula numbers | `BUBBA_COST`, `SPELUNKING_COST`, `ARMORY_COST`, `SNEAKING_COST`, `DUNGEON_ITEM_COST`, `SUSHI_COST`, `MINEHEAD_COST`, `SUMMONING_COSTS`, `ARCANE_COST`, `MINIGAME_COSTS`, `MEASUREMENT_COST`: extracted every build, used only by tests |
| `atom_collider.py`, `farming.py`, `breeding_tables.py`, `caverns/workshop.py`, `windwalker.py` | cost shape typed (numbers from rows) | `ATOM_COST`, `MARKET_COST`, `BREEDING_COST`, `CAVERNS_SHOP_COSTS`, `COMPASS_COST`, unused |
| `subjects/bonuses.py`, `overrides/tables/enemy_tables.toml` | 50 maps per world | `facts/enemy/enemy_rules.py` reads it |
| `subjects/anvil.py`, `subjects/tasks.py`, `overrides/tables/worlds.toml`, `enemy_tables.toml`, `core/wiki/world_maps.py` | world names, 4–5 copies that disagree (`worlds.toml` lacks Shimmerfin Deep) | (W75) |
| `core/wiki/world_maps.py` | `AREA`/`TOWN` glyph boxes | `repos/misc/font_glyph_repo.py` |
| `subjects/caverns/monuments.py` | `MONUMENTS` | `repos/world5/hole/holes_info.py` `MONUMENT_NAMES` |
| `subjects/caverns/buff_caverns.py` | `HARP_NOTES = 10` | `repos/world5/hole/harp_note_repo.py` |
| `subjects/clamworks.py` | `Spelunky[28]`, `[29]` | `repos/world7/clamworks_upgrade_repo.py` |
| ~90 repository index constants (`HolesInfo` 28–71, `NinjaInfo`, `Spelunky`, `Research`, `Owlz` rows) | entry indices | `overrides/names/section_indexes/*.toml` holds the same indices; no repository consults it |

## B — the game holds it, the bot types it

`caverns/scaling.py` (`_GRIDS` formulas), `caverns/villagers.py` (`_CURVES`, `VillagerExpREQ`), `caverns/layers.py` (`CAVERNS = 4`, layer formulas), `caverns/workshop.py` (`MOST_SCHEMATICS = 105`, `MAJIKS_MADE`, building costs), `caverns/monuments.py` (`AMP_SCORE`, `AMP_MAX`), `caverns/buff_caverns.py` (harp/jar/gambit formulas, `RUPIES`), `caverns/camp.py` (`STUDY_BASE`, `STUDY_CAP`), `sailing.py` (`SHIPS = 20`, boat costs, loot/speed curves, `CAPTAIN_TIERS`), `repos/world5/sailing_slot_cost_facts.py` (`SLOTS = range(2, 21)`), `tasks.py` (`UNLOCKS_FOR_TABS`), `equinox.py` (`NIGHTMARES = 37`), `guilds.py` (`WEEKLY_GP = 30`), `bonuses.py` (`MONUMENT_HALF`, `MEASUREMENT_HALF`, `DIVINITY_HALF`), `bubba.py` (`MEGAFLESH_FILLS`), `cooking.py` (`EXP_FLAVOURS`), `repos/talent/talent_tree_repo.py` (`PER_CLASS = 15`, `PER_SPECIAL = 13`, `SPECIAL_TABS = 5`), `repos/misc/talent_library_vip_repo.py` (`BOOKS = 7`, `FIRST_TALENT = 641`), `repos/misc/achievement_repo.py` (`PER_WORLD = 70`), `core/wiki/star_charts.py` (`CHARTS` starts and counts), `core/wiki/sailing_map.py` (`NEW_ISLANDS`), `overrides/tables/spelunking_amber.toml`, and the "no limit" sentinels in `gaming.py`, `jelly_operator.py`, `gemshop.py`, `royal_armory`, `sushi_station.py`, `grimoire.py`, `tesseract.py`.

## Overrides with no check against the build

`drop_inserts`, `enemy_tables`, `flurbo_keychains`, `gem_shop`, `item_tables`, `killroy_room_upgrades`, `npc_heads`, `randolist`/`randolisto2`, `readouts`, `skill_drops`, `spelunking_chapters`, `talent_names`, `royal_statue_names`, `worship_totem_names`, `companion_groups` (pool width only). Checked: `cauldrons`, `post_offices`, `dungeon_traits`, `hole_tables`, `worlds` (count), `colosseums`, `sailing_islands` (indirect).

## C — the wiki's own choices (keep)

Table ranges where the game has no ceiling (`PURCHASES`, `LEVELS = 500`, `MOST_LAYER = 40`, …), wiki names (`CORAL_NAMES`, `PROMOTIONS`), picture aliases.
