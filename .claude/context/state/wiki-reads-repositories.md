# The wiki's raw reads, and the repository that now carries each

For the wiki agent's switch (W9). Every read below is one the wiki's code makes
today on branch `item-templates-of-our-own` directly from a section; the right
column is the repository and field that carries the same value. **Checked on
1.22**: each page function's output was computed both ways and compared as JSON
-- 14 page functions, 446 rows, 0 differences. The check is reproduced by the
expressions in the *Read as* column.

## How to read a field so the page does not change

- **Text** is `DisplayText`. The page's output is `said(field.raw)`: `.raw` is
  the game's own string, `|`, `{` and underscores included. `str(field)` is the
  readable form, which drops `|` and trims, and changes the page.
- **Numbers** are `Numeric` (a float) or `Count` (an int). The page's output is
  `number(field)`, which writes a whole number without a decimal point.
- **A field that is `None`** is a value the game does not hold at that position.
  Where the page wrote `""` for it (Bravery's last foe), it writes `""` for
  `None`.
- **Rows the game ships as placeholders are kept**, in `as_list`. The page's own
  filters stay the page's: Bolaia's `BRUH` caverns, the Cove's `IDK_Broh`, the
  monuments past Wisdom.

## The table

| Page code (branch `item-templates-of-our-own`) | Raw read today | Repository | Read as | Rows on 1.22 |
| --- | --- | --- | --- | ---: |
| `caverns/camp.py` `sediment_rows` | `HolesInfo[21]` | `SedimentRepo` | `sediment`: `index`; `rocks`: `number(rocks_to_clear)` | 10 |
| `caverns/monuments.py` `amplifier_rows` | `HolesInfo[28]` (pairs) | `DenAmplifierRepo` | `amplifier`: `index`; `name`: `said(name.raw)`; `effect`: `said(description.raw)` | 8 |
| `caverns/monuments.py` `monument_rows`, unlocks | `HolesInfo[30]`, `[31]` | `MonumentUnlockRepo` | rows with `monument == m`, in `position` order; `hours`: `number(hours_required)`; `bonus`: `said(description.raw)`. A row whose `hours_required` is `None` is past the hours list, which `zip` dropped. | 24 of 46 |
| `caverns/monuments.py` `monument_rows`, rewards | `HolesInfo[32]`, `[37]` | `MonumentRewardRepo` | rows with `monument == m`; `bonus`: `said(description.raw)`; `value`: `number(value)`; `decays`: `number(value) >= 30` (the page's rule) | 30 of 58 |
| `caverns/monuments.py` `bravery_lines`, foes | `HolesInfo[33]`, `[34]` | `BraveryEnemyRepo` | `foe`: `said(name.raw)`, `""` for `None`; `line`: `said(line.raw)`, `""` for `None` | 25 |
| `caverns/monuments.py` `bravery_lines`, endings | `HolesInfo[35]`, `[36]` | `BraveryLineRepo` | `defeat`: rows with `kind == "defeat"`; `fled`: `kind == "fled"`; `said(text.raw)` | 10 + 20 |
| `caverns/buff_caverns.py` `harp_rows`, strings | `HolesInfo[45]`, `[47]` | `HarpStringRepo` | `strum`: `said(strum_effect.raw)`; `bonus`: `said(level_bonus.raw)` -- the repository splits at the game's `_@_LV_bonus:_`, so the page's `partition("@")`, `strip()` and `replace("LV bonus:", "")` are not needed; `perLevel`: `number(level_bonus_per_level)` | 7 |
| `caverns/buff_caverns.py` `jar_rows`, jars | `HolesInfo[65]` | `JarTypeRepo` | `bonus`: `said(description.raw)` | 10 |
| `caverns/buff_caverns.py` `jar_rows`, collectibles | `HolesInfo[67]` | `JarCollectibleRepo` | `name`: `said(name.raw)`; `value`: `number(bonus_per_level)`; `bonus`: `said(description.raw)` | 40 |
| `caverns/buff_caverns.py` `gambit_rows` | `HolesInfo[71]` | `GambitBonusRepo` | `value`: `number(value)`; `grows`: `grows_with_points`; `text`: `said(description.raw)`; `note`: `""` for `None`, else `said(note.raw)` | 19 |
| `caverns/buff_caverns.py` `bell_method_rows` | `HolesInfo[60]`, `[42]` | `BellMethodRepo` | `text`: `said(description.raw)`; `baseCost`: `number(base_cost)` | 6 |
| `caverns/camp.py` `measurement_rows` | `HolesInfo[50]`, `[52]`, `[53]`, `[54]` | `MeasurementRepo` | `bonus`: `said(description.raw)`; `statIndex`: `stat_index`; `stat`: `said(stat.raw)`; `currency`: `cost_resource` | 17 |
| `caverns/camp.py` `study_rows` | `HolesInfo[68]`, `[69]`, `[70]` | `BolaiaStudyRepo` | skip rows whose `description` is `None` or whose `cavern.raw == "BRUH"`; `name`: `said(cavern.raw)`; `bonus`: `said(description.raw)`; `perLevel`: `number(bonus_per_level)` | 18 of 20 |
| `caverns/workshop.py` `schematic_rows` | `HolesBuildings`, `HolesInfo[40]` | `HoleBuildingRepo` | rows with `position` not `None`, sorted by `position`; `name`: `said(name.raw)`; `currency`: `cost_resource`; `description`: `said(description.raw)`; `build_cost`: `flat_cost` where `flat_cost_applies`, else the curve chosen by `cost_resource` (the page's column 2) | 106 of 107 |
| `caverns/workshop.py` `majik_rows`, `maxLevel` | `HolesInfo[56 + group][index]` | `CosmoUpgradeRepo` | `maxLevel`: `1 + enhance_max_level` | 33 |
| `caverns/workshop.py` `cove_rows` | `RandoListo2[11..14]` | `CoveUpgradeRepo` | `upgrade`: `index`; `page`: `page`; `name`: `said(name.raw)`; `description`: `said(description.raw)`; `perLevel`: `number(bonus_per_level)`; `costBase`: `number(cost_base)` | 23 of 24 |
| `data_pages.py`, quest table `reclaimable` | `NpcRepo.section("QuestsToRECLAIM")` | `QuestNameRepo` | the set `{q.internal_name for q in QuestNameRepo if q.reclaimable}` -- the same 40 quests | 40 |

## What changed in the repositories the pages already read

- **`HoleBuildingRepo`: `display_order` is gone; `position` replaces it.** The
  old field paired row *i* with `HolesInfo[40][i]`, another building's place:
  99 of 107 rows were wrong on 1.22. `position` is the index at which
  `HolesInfo[40]` names the row, which is what the page's `schematic_rows`
  computed for itself.
- **`HoleBuildingRepo`: the columns are named by the rules that read them.**
  Column 1 `frame` (was `x1`), column 2 `cost_resource` (was `x2`), column 3
  `flat_cost` (was `max_level`, which it is not), column 4
  `flat_cost_applies`, a `bool` (was `x3`, `1.0` or `None`).
- **`CosmoUpgradeRepo` gains `enhance_max_level`.**

## Not covered here

- `JusticeCaseRepo` is built for the Glowshroom Tunnels' NPC-interaction table,
  which no page code reads yet.
- The pages' own literals from the game's code -- `AMP_SCORE`, `AMP_MAX`,
  `LAMP_BONUSES`, `RUPIES`, `MAJIKS_MADE`, `COMPOUNDING`, the study bases and
  caps -- are code literals, not raw section reads, and have no repository.
