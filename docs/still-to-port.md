# Repositories still to port

Measured against game **1.19**, comparing with `IdleonWikiBot3.0-master`.

Auto-generation only accepts a mapping it can prove — `Model.fromList`, or
explicit keywords where every field reads a plain column of the same row.
Anything else is listed here rather than guessed at, because a wrong column
mapping produces data that looks right and is not.

**39 remaining.**

| Group | Count |
| --- | ---: |
| [Indexed into a ragged section](#indexed-into-a-ragged-section) | 28 |
| [Custom parsing](#custom-parsing) | 1 |
| [Types the generator does not handle](#types-the-generator-does-not-handle) | 2 |
| [Field mapping cannot be trusted](#field-mapping-cannot-be-trusted) | 8 |

## Indexed into a ragged section

The section holds rows of differing width and the repository picks particular ones. Needs the row indices stating explicitly.

| Repository | Area | Section | Notes |
| --- | --- | --- | --- |
| `StampDescriptionRepo` | item | `StampDescriptions` | ragged widths [27, 44, 57] |
| `EmperorBonusRepo` | misc | `EmperorBon` | ragged widths [12, 48] |
| `AmplifierStoneRepo` | misc/world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7] |
| `BellActionRepo` | misc/world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7] |
| `BellBonusRepo` | misc/world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7] |
| `BellImprovementRepo` | misc/world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7] |
| `CourtCaseRepo` | misc/world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7] |
| `GambitBonusRepo` | misc/world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7] |
| `HarpNotesRepo` | misc/world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7] |
| `HarpStringsRepo` | misc/world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7] |
| `HoleJarBonusRepo` | misc/world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7] |
| `HoleJarRepo` | misc/world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7] |
| `MeasurementRepo` | misc/world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7] |
| `MonumentRepo` | misc/world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7] |
| `SedimentRepo` | misc/world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7] |
| `StudyRepo` | misc/world5/hole | `HolesInfo` | ragged widths [1, 2, 4, 5, 6, 7] |
| `SummonEnemyBonusRepo` | misc/world6 | `SummonEnemies` | ragged widths [9, 11, 32, 40, 133, 134] |
| `BubbaCharismaBonusRepo` | misc/world7 | `Spelunky` | ragged widths [5, 6, 7, 8, 9, 10] |
| `BubbaGiftRepo` | misc/world7 | `Spelunky` | ragged widths [5, 6, 7, 8, 9, 10] |
| `BubbaMegafleshRepo` | misc/world7 | `Spelunky` | ragged widths [5, 6, 7, 8, 9, 10] |
| `ClamworksBonusRepo` | misc/world7 | `Spelunky` | ragged widths [5, 6, 7, 8, 9, 10] |
| `DancingCoralBonusRepo` | misc/world7 | `Spelunky` | ragged widths [5, 6, 7, 8, 9, 10] |
| `EventShopBonusRepo` | misc/world7 | `NinjaInfo` | ragged widths [4, 6, 8, 9, 10, 12] |
| `MeritocratyBonusRepo` | misc/world7 | `NinjaInfo` | ragged widths [4, 6, 8, 9, 10, 12] |
| `SushiRepo` | misc/world7 | `Research` | ragged widths [1, 3, 4, 5, 10, 11] |
| `TomeEpilogueBonusRepo` | misc/world7 | `Spelunky` | ragged widths [5, 6, 7, 8, 9, 10] |
| `VoteBonusRepo` | misc/world7 | `NinjaInfo` | ragged widths [4, 6, 8, 9, 10, 12] |
| `ElixirRepo` | misc/world7/spelunking | `Spelunky` | ragged widths [5, 6, 7, 8, 9, 10] |

## Custom parsing

Reads a section but reshapes it in ways the generator cannot infer.

| Repository | Area | Section | Notes |
| --- | --- | --- | --- |
| `CardSetRepo` | misc | `CardSets` | key expression not recognised |

## Types the generator does not handle

Nested models, enums or optionals. Port the inner model first.

| Repository | Area | Section | Notes |
| --- | --- | --- | --- |
| `PostOfficeUpgradesRepo` | misc/world2 | `PostOffUpgradeInfo` | types ['List[PostOfficeUpgrade]'] |
| `InfiniteTerritoryRepo` | misc/world4 | `TerritoryINF` | types ['List[TerritoryEnemy]'] |

## Field mapping cannot be trusted

A field is computed rather than read straight from a column, so auto-mapping would silently produce wrong data.

| Repository | Area | Section | Notes |
| --- | --- | --- | --- |
| `CritterRepo` | item | `TrappingInfo` | a field is computed, not read from a column |
| `GrimoireUpgradeRepo` | misc | `GrimoireUpg` | a field is computed, not read from a column |
| `TesseractUpgradeRepo` | misc | `ArcaneUpg` | a field is computed, not read from a column |
| `UpgradeVaultRepo` | misc | `UpgradeVault` | a field is computed, not read from a column |
| `PrayerRepo` | misc/world3 | `PrayerInfo` | a field is computed, not read from a column |
| `GodInfoRepo` | misc/world5 | `GodsInfo` | a field is computed, not read from a column |
| `PoppyUpgradeRepo` | misc/world7 | `Owlz` | a field is computed, not read from a column |
| `QuestNameRepo` | npc | `SceneNPCquestInfo` | a field is computed, not read from a column |
