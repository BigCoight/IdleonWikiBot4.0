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

## For W3 part 2: the event repositories

W3 builds each event edition's subpage from these repositories, on the build
that ran the edition (`events.md` §3). Every repository below reads
`_customblocks`, which `extract --version <label> --facts-only` writes into a
build's existing sections from its archived bundle (about 100 s a build); the
eight builds are extracted and exported: 1.00, 1.02, 1.04c, 1.07, 1.09a, 1.14a,
1.19b, 1.22. A record a build predates is absent and its repository is empty
(`event_names` before 1.09a).

| Repository | Key | Fields the page reads | Code site (1.22) |
| --- | --- | --- | --- |
| `RunningEventRepo` | `running` | `server_keys`; `epochs[]` (`epoch` ms UTC, `test`); `names` (`Event_Game_Name`, `Event_BoxDrop`, `Event_BoxDropNAME`, `Event_EndedSentence`, `Event_BigPetName`, `Event_SpectacularPetType`, `…Cost`); `pity_starts[]` (`value`, `set_in`); `pity_counts_down_in` | `_customBlock_eventStatus`; `_customBlock_RunCodeOfType` `Event_*`; `OptionsListAccount[344]` |
| `EventMinigamePrizeRepo` | `method:minigame:tier` | `minigame`, `live`, `tier`, `test`, `row`, `account_slots` (`310` Event Points, `324`, `74`, `75`, `383`), `items[]` (`item`, `quantity`), `ribbons[]`, `computed[]`, `chance_shown`, `chance` (live chain only) | `ActorEvents_670`: `_event_Events`, `_event_7`, `_customEvent_OwlStuffz` |
| `EventShopLineupRepo` | `position` | `upgrade_index`, `upgrade` (name from `EventShopRepo`) | `ActorEvents_670.init`, `_GenINFO[38]` |
| `EventShopRepo` | upgrade name | `index`, `name`, `description`, `price` (this build's) | `NinjaInfo[39]` |
| `EventBoxRepo` | `box:index` | `box`, `trigger`, `opens_with`, `item`/`family`/`monster`, `quantity`/`quantity_low`/`quantity_high`, `chance`, `ranges[]`, `picks[]`, `states[]`, `grants[]` | `ActorEvents_38._customEvent_OpenEventBox`, `2`, `3` |
| `EventBoxDropRepo` | `drop` | `item` (the name resolved from `RunningEventRepo` from 1.09a), `item_from`, `one_in`, `one_in_at_least`, `one_in_base`, `one_in_steps[]`, `level_above`, `caps[]`, `on_drop`, `at_cap`, `tokens[]` (`item`, `unless`, `sets`), `gates[]`, `place` | `ActorEvents_1._event_KILL` |
| `ItemUseRepo` | `item:index` | `used`, `item`/`family`, `account_slot`, `quantity`/`quantity_low`/`quantity_high`/`quantity_computed`, `times`/`times_low`/`times_high`, `chance`, `picks[]`, `ranges[]` | `ActorEvents_38` inventory `if` chain: Gem Envelope `Quest71`, Skeleton Key `Quest120` (from 1.19), and the other items whose use rolls |
| `CrossoverRewardRepo` | `tier` | `drops[]` (`item`, `quantity`, `times`), `raises`, `sets` | `ActorEvents_345._customBlock_ActionBlock`, `"GiveIdleSkillingReward"` |
| `DailyDigRepo` | `kind` | `kind_field` (4), `drops[]` (`item`/`item_from`, `quantity` with `EventFun[n]`, `times`), `raises` (`325` plays, `383`) | `ActorEvents_91._event_Updating2`, chat `dig` |

`EventMinigamePrizeRepo`'s key carries the method's name, which differs
between builds (`_event_Kangaroo` in 1.00, `_event_Events` in 1.22);
a page matches a tier across editions by `minigame` and `tier`.

Read each text field as the others above: `said(field)` for the game's string;
`number(field)` for a number. `chance` is a fraction (`0.3535`); the page's own
percentage rounding is the page's.

**Traced per edition** (every value from the build's `_customblocks`, checked
against `events.md` §3):

| Build | Server key | End (UTC) | Box drop | Roll 1 in | Selector | Odds, best tier | Lineup (first 4) | Pity |
| --- | --- | --- | --- | --- | ---: | --- | --- | ---: |
| 1.00 | `SummerFRlessgo` | 2025-06-26 08:01:01 | `Quest49` | max(4, 4 + 3⌊L/25⌋ + 30⌊L/300⌋) | 2 | 1.108% | 21 1 10 19 | 58 |
| 1.02 | `WeeklyDealz` | 2025-11-24 07:59:57 | `Quest109` | max(3, 3 + 2⌊L/25⌋ + 20⌊L/300⌋) | 0 | 1.70% | 24 5 9 22 | 38 |
| 1.04c | `SummerSummer` | 2025-12-01 14:47:51 and 2025-12-31 14:47:51 | `Quest113` | as 1.02 | 1 | 2.50% | 3 14 12 7 | 49 |
| 1.07 | `LovelyDovey` | 2026-03-09 17:00:00 | `Quest40` | as 1.02 | 2 | 1.962% | 0 34 21 10 | 39 |
| 1.09a | `NowayyyYes` | 2026-03-27 07:00:00 | `Quest117` (named) | as 1.02 | 3 | 1.804% | 2 8 20 41 | 48 |
| 1.14a | `EventioG` | 2026-05-04 07:00:00 | `Quest85` (named) | as 1.02 | 1 | 2.037% | 9 22 24 45 | 52 |
| 1.19b | `SummerFunner` | 2026-07-08 19:00:00 | `Quest49` (named) | as 1.02 | 2 | 1.776% | 0 1 6 12 | 59 |
| 1.22 | `CropFun` | 2026-09-21 07:00:00 | `Quest109` (named) | as 1.02, and level above 12 | 4 | 1.318% | 10 7 53 30 | 59 |

The pity start is set in `ActorEvents_266._customBlock_OnPlayStart4`, a static
block of the behaviour, not in `_event_Drawing` as `events.md` §2 has it.

**Summer Break 2025's Buried Treasure** is the `"j"` chain of 1.00
(`EventMinigamePrizeRepo` rows `_customEvent_OwlStuffz:2:*` on 1.00): six tiers
from `27<=_GenINFO[227]`, Deadbones Nametag, Buried Treasure Chest and Prisma
Bubbles (`account_slots["383"]` 20, 8, 4). Its odds are 1.00's `_DT1` string,
the live minigame's (selector 2).

**How the wiki's tables compare**: `code-literal-tables-against-the-wiki.md`,
*Events*.
