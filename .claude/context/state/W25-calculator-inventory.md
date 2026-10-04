# W25: the calculators on Arcane Cultist, Farming and Coral Reef

Read-only inventory, measured 2026-10-03 through `api.php` and in a blank
browser tab. Nothing was written to the wiki.

## The gadget

- `MediaWiki:Gadgets-definition`, line 13:
  `* Calculator[ResourceLoader|default|categories=Pages using gadget Calculator]|Calculator.js`.
- `MediaWiki:Gadget-Calculator.js` (335 bytes) loads
  `https://www.mediawiki.org/w/load.php?modules=ext.gadget.Global-Calculator`.
  Source: `mediawiki.org MediaWiki:Gadget-Global-Calculator.js`, revision
  8138392 (2026-01-09), 1,645 lines, CC BY-SA 3.0/4.0, canonical copy on
  mdwiki.org.
- `Template:Calculator` writes one
  `<span class="calculator-field" id="calculator-field-<id>" data-calculator-...>`
  and adds `Category:Pages using gadget Calculator`.
- The category and `Template:Calculator`'s transclusions hold the same 7
  pages: Arcane Cultist, Farming, Coral Reef and 4 sandbox pages
  (`User:BigCoight/sandbox/Farming`, `.../W23/Farming`, `.../Phone Rule`,
  `.../Table Looks/Upgrade List`).

### Scoping the gadget already has

The script's `setup` (lines 721-730) treats every element with class
`calculator-container` as a scope: its fields are evaluated together, a
duplicate id inside one is renamed `calcdisambig-<n>-...`, and a processed
field loses the `calculator-field` class, so the page-wide pass that follows
does not take it again. Fields outside any container are scoped to the page.
Containers do not nest: the outer one takes every field inside it.

Measured on Arcane Cultist's rendered Wand Drops and Fractal Tesseract cards,
drawn twice in one page, with the script loaded from mediawiki.org:

| Input | Without container | Each copy a `calculator-container` |
|---|---|---|
| Copy A: Fractal 50, Wand Drops 10 | A shows 5% and 1.00x (inputs inert) | A shows 75% and 1.50x |
| Copy B: Fractal 0, Wand Drops 100 | B shows 500% | B shows 500% |
| Copy A's quality stats | B's figures (3, 8, 35, 55) | A's own (3, 7, 18, 38) |

Limits in the script: 200 fields per scope (beyond it the whole scope is
skipped), 2,000 characters per formula. A computed number is written with
`toString`, `toPrecision` or `toFixed`: no thousands separators and no
K/M/B ladder.

## Arcane Cultist (revid 99969)

`{{#invoke:Tesseract|upgrades}}` draws the Tesseract as upgrade cards
(`Module:GameTable`, `<div class="gt-up">`). Three rows' bonus cells are
replaced by `Data:Tesseract Notes` (revid 98413) with calculator fields:

| Row (key) | Bot's data | Note's fields |
|---|---|---|
| Wand Drops (5) | `perLevel` 5, text `up to {% Quality` | input `lvl5`; `bonus5 = round(lvl5*5*max(1,bonus39))`; 8 quality-stat formulas on `bonus5` |
| Ring Drops (23) | `perLevel` 5 | input `lvl23`; `bonus23 = round(lvl23*5*max(1,bonus39))`; 4 stat formulas on `bonus23` |
| Fractal Tesseract (39) | `perLevel` 1, `maxLevel` 50, text `}x higher bonuses` | input `lvl39` (0-50); `bonus39 = 1+(lvl39*0.01)`, precision 3 |

- 18 fields, 6 ids, each once on the page.
- **Wand Drops and Ring Drops read `bonus39` from another row** (Fractal
  Tesseract). A scope narrower than the table breaks them.
- The per-level parts agree with the bot's data (5 per level; Fractal's
  `(1 + {0.01 per level})`). The quality-stat formulas are not in any
  repository.
- Also on the page, not the Calculator gadget: 15 `skillDiv` talent
  calculators (`{{TalentTable}}`) and 1 `familyBonusDiv` (`{{FamilyBonus}}`),
  run by `MediaWiki:Common.js` with the game's formula kinds (`lavaFunc`:
  add, decay, ...), each already scoped to its own `div`. Editors' code;
  not touched by this task.

## Farming (revid 100005)

- The **Exotic Market** table is hand-written in the article: 60
  `{{ExoticTableRow}}` calls, each with an input `lvl0` ... `lvl59` and one
  formula field: 120 fields, 60 ids, each once.
- Every formula is the game's diminishing form, written by hand per row:
  `a * (lvl / (1000 + lvl))`, or `1 + (a * (lvl/(1000+lvl)))/100` for an
  `x` bonus.
- The game holds 80 `MarketExoticInfo` rows (1.22; `ExoticMarketUpgradeRepo`:
  `bonus_value`, `diminishing`). Rows 60-79 are all the placeholder
  `NAME_MAGNI`, so the game has 60 upgrades, the wiki's 60. No `data.json`
  page carried them before W25.
- Datadigging's text is `+$`: the game fills `$` with the bonus rounded up;
  the wiki's formula shows the unrounded fraction (level 1000: game 3, wiki
  2.5).
- The Day and Night markets (`{{#invoke:Farming|market}}`) have no calculator
  on the page. `p.marketCalc` (`Template:FarmUpg`, a `Common.js`
  calculator) exists in `Module:Farming` and is not invoked.

## Coral Reef (revid 99986)

`{{#invoke:CoralReef|corals}}` (`Module:CoralReef`, revid 100146) writes a
"Level Costs" column from the bot's data: a level input and a cost, for the
four corals with a cost (indexes 0, 2, 3, 4):
`coralN_cost = ceil(costBase * pow(costGrowth, coralN_lvl - 1))`.

- 8 fields, 8 ids, each once.
- The game: `ReefCost = CoralReef[t][2] * CoralReef[t][3] ^ (levels owned)`,
  drawn as `Math.ceil` in comma notation. The cost of level N from N - 1 is
  the module's formula: the same price.
- Coral 4 (the Gallery) also has a per-level fill, `+{3 per level}%`; its
  level input does not reach it.

## Per-level rows across the bot's tables

`{N per level}` fills in the live `data.json` pages, counted by field
(`perLevel` and kin); modules that compute the figure in Lua count 0 here:

| Module | Rows | Module | Rows |
|---|---|---|---|
| UpgradeVault | 90 | Minehead | 30 |
| Summoning | 82 | Sneaking | 28 |
| Cooking | 74 | Poppy | 20 |
| Tesseract | 59 | AtomCollider | 16 |
| Grimoire | 55 | Farming (markets) | 16 |
| JellyOperator | 40 | SaltLick | 11 |
| LegendTalents | 40 | CoralReef | 10 |
| Caverns (6 tables) | 130 | Equinox | 10 |
| Bubba | 7 | Killroy | 5 |

At least 723 rows in 21 modules. A fill is written as text by
`T.perLevel` (`{5 per level}`), or by `shared.per_level` with a base
(`{50 + 10 per level}`); some subjects wrap it (`(1 + {0.01 per level})`).

## The Common.js calculators (decision 17), measured 2026-10-03

`MediaWiki:Common.js` (revid 91245, last edited by Rpgmakeracevx) draws eleven
calculators in `$(document).ready`, each in its own `div`, its inputs written
as `<input id="inField">` inside the div, its formulas the game's `lavaFunc`
kinds or functions of its own. Articles counted by `list=embeddedin`,
namespace 0.

| Calculator (div) | Drawn by | Articles | Inputs | Outputs and functions |
|---|---|---|---|---|
| `skillDiv` | `Template:Talent` (editors) | 24 class pages | level (max from the template) | two `lavaFunc` results to 3 decimals |
| `familyBonusDiv` | `Template:FamilyBonus` (editors) | 22 class pages | class level, talent level | `lavaFunc(func, class - tier)` x `1 + decay(talent, 40, 100)/100` |
| `farmMarketDiv` | `Template:FarmUpg` (editors), `Module:Farming` `p.marketCalc` | Farming/Market | level | bonus, cost `cost x exp^(level-1)`, the crop picture swapped by level (md5 file path) |
| `guildBonusDiv` | `Template:Guildbonus` (editors) | Guild Bonuses | level | `lavaFunc`, `10 + level`, cost and total cost (a sum) |
| `boxDiv` | `Template:Boxdata`, from `Module:PostOffice` `p.calculator` | Post Office/calculator | level | three `lavaFunc` results, two with level offsets |
| `stampDiv` | `Template:ItemStampBonus` (bot, via `Module:ItemSections`); `Template:Stampdata` (editors) | 128; 2 | level, percent of max bonus (two-way), Exalt multiplier | bonus, gold cost as coin pictures (`coindisplay`), material cost, upgrades left before the next max-level raise |
| `prayerDiv` | `Template:Prayer` (editors) | Prayers | level (min 1) | bonus and curse `x (1 + (level-1)/10)`, cost with a break at level 6 and The Royal Sampler's own factors |
| `gfoodDiv` | `Template:ItemGoldenFoodBonus` (bot); `Template:Gfoodbonus` (editors) | 17; 0 | quantity, target bonus (two-way, by search) | `goldFoodBonus` (`lavaLog`) |
| `statueDiv` | `Template:ItemStatueBonus` (bot) | 32 | level, target bonus (two-way) | bonus, cost `level^1.17 x 1.35^(level/10) + 1` |
| `cauldDiv` | written in the article | Alchemy/Power, Quicc, High-IQ and Kazam Cauldron | nine page-wide settings: cauldron cost reduction, bubble cost bubble and vial levels, bargain bubble and class levels, shop bargains, rift vial mastery, the SMRT achievement (a checkbox), Prisma bonus | read by every bubble on the page |
| `bubbleDiv` | `Template:Bubble` (editors) | the same 4 pages | level, percent of max (two-way) | each material's cost (`calcBubbleMatCost`, eleven inputs), atom cost, bonus x Prisma |

What GameCalculator does not have yet, for these: page-wide inputs read by
every row (the cauldron settings), two-way inputs (level from a percent of the
max, quantity or level from a target bonus), named functions for the long
formulas (bubble material cost, atom cost, stamp gold and material cost,
prayer cost, golden food bonus), a checkbox input, coin pictures as a number
format, and a picture that changes with a value (the market's crop).
