# 1.26 send from the subject rebuild: each page's change against the live page

Measured 2026-12-16 from `task-W115b` after main `ba43c588a` (T3) was merged, built from main's 1.26 data (no
overlay facts), `wiki-update --version 1.26` dry run against the live wiki.

## Modules first (each a sandbox pass, then live)

| Module | Change | Why |
| --- | --- | --- |
| `Module:Arcade` | `currencyName` takes a currency given as its name | `beyond.currency` is now `"Cosmic Ball"`, not `{"name": "Cosmic Ball"}`; the live module would drop the heading's currency |
| `Module:Bonuses` | a string mark is drawn as a formula fill (`PerLevel.text{kind='formula'}`) | the Lamp's 11 wishes publish the game's `LampBonuses` formulas (`"25 * L"`) in `marks` |

Drafts: `.claude/context/drafts-W115/Module-Arcade.lua`, `Module-Bonuses.lua` (the live text with only these lines changed).

## Data pages of the rebuild

| Page | Change against live |
| --- | --- |
| Arcade | `beyond.currency` as the currency's name (2 rows) |
| Bonuses | Ruled renames (item-type qualifiers: Trophy, Nametag, Replica; Emperor, Card Set, Plushies told apart by number; equal rows merged); 2530 rows pictured (live 2515), none loses its picture; Lamp `marks` as formulas; Jelly Operation curves; +3 stats (Active Kill Per Kill, Drop Table Item Chance, Dungeon Attack Mana Regen). **Not carried over**: Redox Rates (Build Speed) and Celestial Skulls (Multikill Tier); Infinite Resources' `$` mark (Jar Rupie and Fountain value) |
| Cards | `cardDrop` calculator: inputs and outputs only (rule records dropped; `Module:Cards` reads inputs, outputs) |
| DailyGifts | Misc reward names as text (`"Gem"`, `"Arcade Ball"`): the live module draws them with `T.name`, which printed a table before |
| Divinity | 1.25 to 1.26; calculator keys no live reader uses dropped; two offering cost rows written in exponent form |
| Item | 24 filler-named items left out (CraftMat15-17, EquipmentShirts8-9, NPCtoken8, SailTr*, Spice9, W6item1-10); `misc1Value` where a first bonus exists; `bonusNames`, `slotsUsed`, `success` added |
| ItemSource | CraftMat15-17's 3 rows left out. **Also carries main's newer sources** (+1005 −877 rows: event-box sources and others) |
| SuperTalents | 1.25 to 1.26; curve defaults and `inputReq: 0` left out |
| Talent | `feeds`: Rares Everywhere! gains Drop Table Item Chance; Redox Rates loses Build Speed |
| Tome | 1.23 to 1.26; points formulas carry the game's `ifless` guard (GameTable and the calculator take it) |
| UpgradeVault | `pow(1, L)` dropped from 30 cost formulas; 21 totals differ in the last digit |
| Caverns | **Held**: every table's fields changed; needs a new `Module:Caverns` (below) |

## Main's pages in the same send

| Page | Change against live |
| --- | --- |
| EventPets | Cropfall 2026's `last_build` 1.23a to 1.23b |

LimitedSpecials is left out: the new page writes a build label ("0.1.60") where readers need the date the
special appeared ("2022-07-12"); the page is to take the capture's date from the history. Anvil and ItemUses (1.24 to 1.26) and ItemRecipe (1.21 to 1.26, +23 recipes) also differ from live; they are
left out unless main's owner adds them.

## Caverns: what the new module must draw from

Every table is keyed by `index` (or `position`, `key`) and renamed; the values blocks `fountain`, `majiks`,
`braverySword`, `monumentChests`, `fountainBars` and `grids` are reshaped; `fountainMarble` folded into `fountain`.
The rebuild's data lacks columns the live page draws: amplifiers' score per level and curve, a schematic's
Kaipu level and currency name (now `costResource`), the Lamp's wish, unlock, base, perLevel, made and values (now
`bonuses` formulas and `lampCostCurves`), the Bravery sword's and monument chests' least/most/reroll/story
fields (now inputs and outputs). The layers' efficiency is the game's value, four times the live column
(36000 against 9000 at layer 1): check which the screen shows before drawing it.
