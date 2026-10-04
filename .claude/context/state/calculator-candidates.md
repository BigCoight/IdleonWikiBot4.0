# Calculator candidates

Measured 2026-10-04 over every bot data page (`generated/exported/1.22/wiki/*-data.json`,
built by `wiki-data`): the fields a calculator can compute from: per-level bonuses
(`perLevel`, `bonusPerLevel`), costs and their growth (`cost`, `costs`, `base`,
`baseCost`, `growth`, `costGrowth`, `increment`), the game's curve parameters (`func`,
`x1`, `x2`, `curve`, `formula`, `scaling`) and caps (`maxLevel`, `max`, `cap`). A count is
how many such fields the page carries; `lists` are its tables and their rows.

| Fields | Data page | Fields by kind | Tables (rows) |
| ---: | --- | --- | --- |
| 1360 | `Module:Talent/data.json` | `{'x1': 680, 'x2': 680}` | `{'talents': 680}` |
| 936 | `Module:LimitedSpecials/data.json` | `{'max': 312, 'cost': 312, 'increment': 312}` | `{'periods': 44}` |
| 760 | `Module:Alchemy/data.json` | `{'x1': 226, 'x2': 226, 'func': 226, 'costs': 42, 'base': 22, 'growth': 18}` | `{'charge': 35, 'shop': 18, 'vials': 86, 'vialLevels': 13, 'sigils': 24}` |
| 486 | `Module:WindWalker/data.json` | `{'cost': 162, 'growth': 162, 'maxLevel': 162}` | `{'abominations': 35, 'compass': 162}` |
| 452 | `Module:PostOffice/data.json` | `{'base': 118, 'growth': 118, 'curve': 72, 'x1': 72, 'x2': 72}` | `{'streaks': 40, 'boxes': 24, 'companies': 6}` |
| 412 | `Module:Anvil/data.json` | `{'costs': 412}` | `{'tabs': 7}` |
| 369 | `Module:Caverns/data.json` | `{'perLevel': 137, 'cost': 126, 'baseCost': 66, 'maxLevel': 25, 'base': 14, 'cap': 1}` | `{'villagers': 5, 'layers': 4, 'measurements': 17, 'studies': 18, 'sediments': 10, 'schematics': 106, 'majiks': 3, 'fountain': 3, 'cove': 23, 'monuments': 3, 'amplifiers': 8, 'justiceCases': 90, 'lamp': 12, 'gambit': 19, 'bellActions': 4, 'bellMethods': 6}` |
| 302 | `Module:SailingShips/data.json` | `{'costs': 302}` | `{'islands': 17, 'artifacts': 41, 'captains': 5, 'slots': 19, 'frames': 7, 'chests': 6}` |
| 292 | `Module:Arcade/data.json` | `{'maxLevel': 73, 'func': 73, 'x1': 73, 'x2': 73}` | `{'bonuses': 73, 'buckets': 7, 'odds': 22, 'reducedCosts': 73}` |
| 270 | `Module:UpgradeVault/data.json` | `{'perLevel': 90, 'maxLevel': 90, 'baseCost': 90}` | `{'upgrades': 90, 'glimbo': 22}` |
| 249 | `Module:RoyalArmory/data.json` | `{'baseCost': 83, 'bonusPerLevel': 83, 'maxLevel': 83}` | `{'upgrades': 83}` |
| 246 | `Module:Summoning/data.json` | `{'perLevel': 82, 'cost': 82, 'maxLevel': 82}` | `{'upgrades': 82, 'stones': 9, 'battles': 114}` |
| 236 | `Module:Spelunking/data.json` | `{'bonusPerLevel': 68, 'maxLevel': 68, 'levels': 48, 'x1': 32, 'x2': 20}` | `{'rocks': 115, 'tunnels': 10, 'upgrades': 68, 'elixirs': 12, 'hauls': 12, 'amber': 5, 'chapters': 20}` |
| 209 | `Module:JellyOperator/data.json` | `{'cost': 120, 'maxLevel': 40, 'perLevel': 40, 'levels': 9}` | `{'upgrades': 40, 'obstructions': 72, 'cells': 8, 'cellLevels': 19}` |
| 177 | `Module:Tesseract/data.json` | `{'cost': 59, 'perLevel': 59, 'maxLevel': 59}` | `{'upgrades': 59}` |
| 165 | `Module:Grimoire/data.json` | `{'cost': 55, 'perLevel': 55, 'maxLevel': 55}` | `{'upgrades': 55}` |
| 144 | `Module:DungeonItems/data.json` | `{'base': 48, 'perLevel': 48, 'maxLevel': 48}` | `{'items': 48}` |
| 140 | `Module:Tome/data.json` | `{'scaling': 122, 'curve': 6, 'x1': 6, 'x2': 6}` | `{'lines': 122}` |
| 120 | `Module:Research/data.json` | `{'maxLevel': 60, 'perLevel': 60}` | `{'observations': 43, 'postyNotes': 14, 'shapes': 10, 'lenses': 3}` |
| 111 | `Module:Sneaking/data.json` | `{'base': 49, 'perLevel': 28, 'growth': 25, 'scale': 8, 'scaling': 1}` | `{'floors': 12, 'twins': 12, 'upgrades': 28, 'emporium': 47, 'hats': 15, 'hands': 12, 'charms': 25, 'gems': 8, 'symbols': 3, 'pristine': 23}` |
| 110 | `Module:Gemshop/data.json` | `{'cost': 110}` | `{'purchasables': 110}` |
| 99 | `Module:Cooking/data.json` | `{'perLevel': 74, 'base': 25}` | `{'meals': 74, 'spices': 26, 'recipes': 74, 'ribbons': 25, 'kitchens': 10}` |
| 92 | `Module:SushiStation/data.json` | `{'bonusPerLevel': 46, 'maxLevel': 46}` | `{'sushi': 64, 'upgrades': 46}` |
| 81 | `Module:StarSigns/data.json` | `{'cost': 81}` | `{'signs': 81, 'charts': 3, 'constellations': 49}` |
| 80 | `Module:LegendTalents/data.json` | `{'maxLevel': 40, 'perLevel': 40}` | `{'talents': 40}` |
| 72 | `Module:Guilds/data.json` | `{'x1': 18, 'x2': 18, 'maxLevel': 18, 'baseCost': 18}` | `{'bonuses': 18, 'tasks': 20, 'giftbox': 20}` |
| 69 | `Module:Gaming/data.json` | `{'cost': 69}` | `{'superbits': 69, 'palette': 37, 'mutations': 9, 'shellRanks': 45, 'bogLog': 13, 'snails': 56, 'paletteTips': 8}` |
| 60 | `Module:Minehead/data.json` | `{'maxLevel': 30, 'perLevel': 30}` | `{'upgrades': 30, 'opponents': 32, 'lowers': 3}` |
| 51 | `Module:Divinity/data.json` | `{'costs': 51}` | `{'odds': 6, 'offerings': 51, 'styles': 8}` |
| 49 | `Module:AtomCollider/data.json` | `{'perLevel': 16, 'baseCost': 16, 'costGrowth': 16, 'maxLevel': 1}` | `{'opens': 5, 'atoms': 16}` |
| 48 | `Module:Tasks/data.json` | `{'cost': 48}` | `{'worlds': 7, 'unlocks': 7, 'trophies': 128, 'tabs': 6}` |
| 48 | `Module:Farming/data.json` | `{'perLevel': 16, 'maxLevel': 16, 'cost': 16}` | `{'seeds': 7, 'crops': 330, 'landRanks': 20, 'stickers': 7, 'eventStickers': 2, 'markets': 16}` |
| 46 | `Module:Laboratory/data.json` | `{'cost': 46}` | `{'nodes': 18, 'jewels': 24, 'chips': 22}` |
| 44 | `Module:SaltLick/data.json` | `{'perLevel': 11, 'maxLevel': 11, 'baseCost': 11, 'costGrowth': 11}` | `{'upgrades': 11}` |
| 44 | `Module:CoralReef/data.json` | `{'cost': 15, 'perLevel': 13, 'costGrowth': 10, 'maxLevel': 4, 'levels': 2}` | `{'fish': 4, 'kid': 6, 'dancing': 9, 'corals': 4}` |
| 44 | `Module:Classes/data.json` | `{'x1': 22, 'x2': 22}` | `{'family': 22, 'arcaneCrystal': 50, 'masters': 4}` |
| 43 | `Module:WeeklyBattles/data.json` | `{'base': 22, 'cost': 21}` | `{'tasks': 25, 'actions': 22, 'bosses': 9, 'shop': 21}` |
| 40 | `Module:Poppy/data.json` | `{'perLevel': 20, 'cost': 20}` | `{'bonuses': 7, 'megas': 12, 'upgrades': 12, 'tarUpgrades': 8}` |
| 32 | `Module:ItemExtras/data.json` | `{'bonusPerLevel': 32}` | `{'sets': 192, 'cards': 273, 'stamps': 128, 'statues': 32, 'toolkits': 28, 'goldenFoods': 17, 'trapBoxTiers': 56}` |
| 32 | `Module:Construction/data.json` | `{'cap': 24, 'costs': 8}` | `{'flags': 8, 'tinyFlags': 12, 'jewelCogs': 6, 'boostCogs': 4, 'refineryRanks': 24, 'salts': 8}` |
| 29 | `Module:Dungeon/data.json` | `{'levels': 29}` | `{'enemies': 48, 'rooms': 42, 'jobs': 18, 'frogParts': 8, 'keychains': 25, 'grandfroggers': 4}` |
| 28 | `Module:Equinox/data.json` | `{'maxLevel': 14, 'perLevel': 14}` | `{'upgrades': 14, 'challenges': 77, 'bar': 10}` |
| 22 | `Module:ZenithMarket/data.json` | `{'maxLevel': 11, 'perLevel': 11}` | `{'purchases': 11}` |
| 20 | `Module:Killroy/data.json` | `{'curve': 8, 'formula': 6, 'perLevel': 6}` | `{'shop': 20, 'rooms': 6, 'prime': 252}` |
| 19 | `Module:Worship/data.json` | `{'maxLevel': 19}` | `{'prayers': 19, 'totems': 8, 'towers': 9, 'ranks': 17, 'sizes': 4}` |
| 19 | `Module:Dungeons/data.json` | `{'cost': 19}` | `{'ranks': 90, 'party': 10, 'traits': 9, 'shop': 19, 'enhancers': 14}` |
| 18 | `Module:Orion/data.json` | `{'perLevel': 9, 'cost': 9}` | `{'bonuses': 6, 'megas': 10, 'upgrades': 9}` |
| 13 | `Module:Breeding/data.json` | `{'max': 13}` | `{'genes': 34, 'territories': 27, 'arena': 16, 'mobs': 68, 'upgrades': 13, 'eggs': 11, 'hearts': 10, 'shinyLevels': 20, 'arenaWaves': 50}` |
| 9 | `Module:Clamworks/data.json` | `{'perLevel': 9}` | `{'promotions': 9, 'upgrades': 9}` |
| 7 | `Module:Bubba/data.json` | `{'perLevel': 7}` | `{'upgrades': 28, 'gifts': 6, 'bonuses': 7, 'megaflesh': 12}` |
| 7 | `Module:BigFish/data.json` | `{'max': 7}` | `{'advice': 7}` |
| 6 | `Module:Islands/data.json` | `{'costs': 6}` | `{'islands': 6, 'shimmer': 22}` |
| 6 | `Module:Bosses/data.json` | `{'cap': 5, 'base': 1}` | `{'bosses': 6, 'worldBosses': 4}` |
| 2 | `Module:Forging/data.json` | `{'perLevel': 1, 'maxLevel': 1}` | `{}` |

## Tables that list a value per level, step or rank

A calculator beside these answers "what at level N" without scrolling: Emperor
showdowns (48 per cycle, health `135e12 × 1.52^n`), Killroy Prime (252), Cooking's meal
levels (1–160), Classes' Arcane Crystal (50), Dungeons' ranks (90), Gaming's shell
ranks (45), Breeding's arena waves (50), shiny levels (20) and hearts (10), Construction's
refinery ranks (24), Alchemy's vial levels (13), Post Office streaks (40), Island
Expedition costs, Jelly Operator cell levels (19).
