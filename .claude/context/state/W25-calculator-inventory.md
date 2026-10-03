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
