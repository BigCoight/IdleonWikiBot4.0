# Arcade on 1.26: change list

Live: `Module:Arcade` rev 106845, `Module:Arcade/data.json` rev 105424 (built from 1.23).
Draft: `.claude/context/drafts-W115/Module-Arcade.lua`; data: `wiki-data --version 1.26 --only Arcade`.
Rendered through the Scribunto console with the 1.26 data swapped in (nothing saved): `all`, `costs`, `shop`, `beyond` draw with no error.

## Bonus Rotation table (`{{ArcadeShopTable}}`, `p.all`)

- The one Max Bonus column becomes six: the bonus at level 100, 101 (Cosmic Ball) and 102 (Omega Arcade Ball), each without and with the Spirit Reindeer. Level 102 with the Spirit Reindeer is the old Max Bonus. The levels and currencies come from the data (`beyond`); the values are the game's ArcadeBonus run at each level.
- Base Damage: 100 / 200, 202 / 404, 612 / 1.23 K.
- The article's sentence above the table ("Max bonus is listed at level 100, with Omega ball upgrade applied and the Spirit Reindeer pet's bonus") no longer describes the table: the article's text, for the wiki to reword.

## Data page

- 74 bonuses to 77 (1.26's three new ones). Rotation 76's `purchasable` list is the wiki's.
- `bonuses` adds `cost` (the price formula, was `costFormula`), `costToMaxReduced` (was `values.reducedCosts`), `maxBonusOwned`, `steps`; drops `func`, `x1`, `x2`, `isPercent` (the curve is `curve`, the unit is `unit`).
- `beyond` gives each level's bonus with and without the companion and the counter; `multiplier` is worked out by the module from the first bonus's curve. Currency is `{name}` or `{item}`.
- `odds` drops `picture`; `buckets`' rewards name their id `reward`: the module numbers the picture from the id.
- The `values` table goes.

## Module

- `p.all`: the six columns above.
- `p.costs`: reads each bonus's `costToMaxReduced` (was `values.reducedCosts`).
- `p.beyond`: names the currency from `{name}`/`{item}`; the multiplier from the first bonus's curve.
- `p.buckets`, `p.odds`: reward pictures from the id; the panel note written from `panelChance`.
- `p.store`: `isPercent`, `func`, `x1`, `x2` are stored empty in the ArcadeShop Cargo table. Only `Template:ArcadeShopStore`'s and `Template:StampDataStore`'s documentation names them; no query reads them.

## Readers of the data page

`Module:Arcade`, `Template:ArcadeShop`, `Template:ArcadeShopStore`, `Template:ArcadeShopTable`, `Data:Arcade`, `Arcade/Gold Ball Shop Rotations`. No other module reads `Module:Arcade/data.json`.

## Writes asked for (the sandbox pass)

1. `Module:Arcade/sandbox`: the draft, reading `Module:Arcade/sandbox/data.json` (last revision checked first).
2. `Module:Arcade/sandbox/data.json`: the 1.26 data.
3. `User:<bot>/sandbox/Arcade`: the article's calls against the sandbox module; `User:<bot>/sandbox/Arcade/Changes`: red/green against the live page.

The live `Module:Arcade` and its data page wait for a later go.
