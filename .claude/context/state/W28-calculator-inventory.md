# W28: every calculator candidate, by kind

Read-only, measured 2026-10-04: the 1.22 data pages
(`generated/exported/1.22/wiki/*-data.json`), the live articles through
`api.php` (`action=parse`, counts of `class="gt-level"` and `gt-per`), and the
game's cost code (`N.js` build 25394689, each `"<Name>"==e` branch, the player's
discounts removed). Nothing was written to the wiki.

Decisions in [`decisions/calculators_w28.md`](../decisions/calculators_w28.md):
the cost lines sit in the card and read its level box (1, 2), before discounts
(3), from a formula the data publishes (4); per-level tables get a box over
them, formula-backed ones only (5, 6).

**Shapes** (decision 4): G = `a·g^L`; LG = `(a + b·L)·g^L`; PG = `L + (a + L)·g^L`
or `L + a·g^L`; P = `a + b·L + d·L^p`; U = a rule of its own. "To read" is a rule
not yet read in the game's code; it is read in Part 2 before its kind publishes.

**W24** (open) changes the subject or module marked †: its drafts wait on W24's
merge, or are built on the live module with W24 agreeing the order (as W25 did
with `Module:PerLevel`).

## 1. Upgrades with a level box today: cost lines added

The bonus already computes (W25). Each gets next level, spent and to max
(decision 2), from a `cost` formula added to its rows.

| Data page › table | Article (boxes live) | Cost fields published | Game rule | Shape | Fields the formula reads |
|---|---|---|---|---|---|
| UpgradeVault › upgrades (90) | Upgrade Vault (85) | baseCost, costScaling, totalCost | `VaultUpgCost` | PG ×position | baseCost, costScaling, cost multiplier (repo, unpublished) |
| Grimoire › upgrades (55) | Death Bringer (48) | — (item only) | `GrimoireUpgCost`: `3·1.05^i·(L + (a+L)(g+.01)^L)` | PG | `base_cost`, `cost_scaling` (repo, unpublished), index |
| Tesseract › upgrades (59) | Arcane Cultist (53) | — (item only) | `ArcaneUpgCost` | to read (PG expected) | `base_cost`, `cost_scaling` (repo) |
| Summoning › upgrades (82) | Summoning (73) | cost, costExponent | to read | G expected | cost, costExponent |
| WindWalker › compass (162) † | Wind Walker (147) | cost, growth, costToMax | `CompassUpgCost` (rules.cost) | G; surplus rows U | cost, growth, surplus terms |
| SushiStation › upgrades (46) † | Sushi Station (92) | firstCost, costExponent, costToMax | sushi rule | G | firstCost, costExponent |
| JellyOperator › upgrades (40) † | Jelly (24) | firstCost, levels, costToMax | `UpgCost` (jelly) | U | slot, multiplier, growth |
| LegendTalents › talents (40) † | Legend Talents (37) | — | to read | — | — |
| Minehead › upgrades (30) † | Mr Minehead's Depth Charge (22) | costExponent | to read | — | — |
| SaltLick › upgrades (11) | Salt Lick (10) | baseCost, costGrowth, totalCost | `floor(a·g^L)` | G | baseCost, costGrowth |
| AtomCollider › atoms (16) | Atom Collider (16) | baseCost, costGrowth, costExponent, totalCost | `AtomCost` | LG | baseCost, costGrowth, costExponent |
| CoralReef › corals (4) † | Coral Reef (4) | costBase, costGrowth | `ReefCost` | G | (next cost live since W25) |
| CoralReef › kid (6) † | Coral Kid (4) | cost, costGrowth | `CoralKidUpgCost`: `1e7·6^i·g^L` | G | cost, costGrowth |
| CoralReef › dancing (9) † | Dancing Coral (9) | cost | `DancingCoralCOST`: a fixed price per row | — | none: a fixed price |
| Poppy › upgrades, tarUpgrades (20) | Poppy's Fish Pond (14) | cost, costExponent | `RooCost` | G | cost, costExponent |
| Orion › upgrades (9) | Orion's Feather Enterprise (5) | cost, costExponent | `OwlCost` | LG (to confirm) | cost, costExponent |
| Bubba › upgrades (28) | Bubba's Market of Meats (22) | — | to read | — | — |
| Farming › markets (16) | Farming (78 with Exotic) | cost, costExponent | `MarketCostQTY` | to read | cost, costExponent |
| Sneaking › upgrades (28) | Sneaking (28) | costBase, costExponent | to read | — | costBase, costExponent |
| Caverns › measurements, cove, … † | The Caverns/Cosmo (15), /Bolaia (18) | per table | `MeasurementCost`: `(250+50L)·1.6^…·1.1^L`, `Cost_FountainUPG` | LG, G | per table |
| Breeding › upgrades (13) | Breeding (68) | — (dna, mealCost) | to read | — | — |
| Guilds › bonuses (18) | Guilds (18) | baseCost, costIncrease | `guildtotal` (in the gadget since W25) | P | baseCost, costIncrease |
| Killroy › rooms (6) | Killroy's Slaughterhouse (2) | — | — | — | per-level table, part 4 |
| Equinox › upgrades (14) | Equinox (1) | — | no cost (dream points) | — | none |
| Alchemy › vials (86) | Alchemy/Vials (84) | — | `VialCosts`: a listed price per level (13) | — | part 4, listed |

## 2. Upgrades with no level box today

No row holds a per-level fill (`gt-per` 0 on the article), so a level box has
nothing to drive. A fill is W24's work (every bonus to the per-level standard);
none of these subjects is in W24's change. **Question for the maintainer.**

| Data page › table | Article | Bonus fields | Cost fields | Game rule | Shape |
|---|---|---|---|---|---|
| Arcade › bonuses (73) | Arcade | func, x1, x2 | costToMax | `ArcadeCost`: `round(5 + 3L + L^1.3)`, 4 special rows | P |
| RoyalArmory › upgrades (83) | Royal Guardian | bonusPerLevel (filled into text) | baseCost, costScaling, firstCost, costToMax | `ArmoryUpgCost`: `25·1.24^s(3+5s)·a·g^L`, flat rows | G |
| Spelunking › upgrades (68) | Spelunking | bonusPerLevel | costBase, costIncrement, levelCost | `ShopUpgCost`: `(10+L)·…·g^L·0.25 + L² + 5L` | LG + P |
| DungeonItems › items (48) | Dungeons, RNG Items (5 pages) | base, perLevel | — | `RngUpgCost`: `floor((1+.7L^(1.5+.05L))·(1+(r+1)·4^((r+2.348)/2.348)))` | U |
| ZenithMarket › purchases (11) | Zenith Market | perLevel | costExponent, unlockCost, costToMax | `ZenithMarketCost`: `L + a·g^L`, floor under 1e6 | PG |
| Research › grid squares (60) | Research | perLevel, maxLevel | — | no cost per level (grid points) | none |
| Clamworks › upgrades (9) | The Clamworks | perLevel | — | `Clam_Cost`: `g^L + 3L + L^2.5` (row 0) | P |

## 3. Curves the game runs

| Data page › table | Where it is read | Calculator today | W28 |
|---|---|---|---|
| Talent › talents (680, x1/x2) | editors' `Template:Talent` | GameCalculator since W25 (decision 27) | none: done |
| Alchemy › cauldrons (4×35, func) | `Template:Bubble`, Alchemy/<Cauldron> | done, with costs (`bubblecost`) | none: done |
| Alchemy › vials (86, func) | Alchemy/Vials | level boxes (84) | part 4 for the price |
| PostOffice › boxes (24) | `Template:Boxdata`, Post Office/calculator | done (W25) | none: done |
| Guilds › bonuses (18) | `Template:Guildbonus`, Guilds | done (W25) | none: done |
| Classes › family (22) | `Template:FamilyBonus` | done (W25) | none: done |
| Tome › lines (122, scaling) | The Tome | none | a quantity box per line: points at quantity Q (the Tome's own curves) |
| Spelunking › chapters (20, x1/x2) | Spelunking | none | with part 2's Spelunking question |

## 4. Per-level tables

Decision 6: formula-backed ones get a box over the table; listed ones are named.

| Table | Article | Rows | Formula-backed | W28 |
|---|---|---|---|---|
| Bosses › showdowns | Emperor | 96 | yes: `base·ratio^(N-1)`, reward every 48 | box (draft 3) |
| Killroy › prime | Killroy's Slaughterhouse | 252 | to read (`curve`, `formula` fields) | box if formula |
| Cooking › meal levels | Cooking | 1-160 | `CookingMenuMealCosts` | box † |
| Construction › refinery ranks | Construction | 24 | `costMulti`, `perCycle` per rank: to read | box if formula |
| Classes › arcane crystal | Classes | 50 | to read | box if formula |
| PostOffice › streaks | Post Office | 40 | to read | box if formula |
| JellyOperator › cell levels | Jelly | 19 | to read † | box if formula |
| Alchemy › vial levels | Alchemy/Vials | 13 | no: `VialCosts` list | named |
| Dungeons › ranks | Dungeons | 90 | no: listed | named |
| Gaming › shell ranks | Gaming | 45 | no: listed | named |
| Breeding › arena waves, shiny levels, hearts | Breeding | 50, 20, 10 | no: listed | named |
| Islands › costs | Island Expeditions | 6 | no: listed | named |

## 5. Stepped costs and fixed prices

| Data page › table | Article | Fields | W28 |
|---|---|---|---|
| Gemshop › purchasables (110) | Gem Shop | cost, costIncrement, maxPurchases | a purchase box: next price `cost + inc·n`, spent, to max |
| LimitedSpecials › offers (312) | Gem Shop/Limited Specials | cost, increment, max | as Gem Shop |
| Tasks › shop (7) | Tasks/* | cost, maxPurchases | to read: a purchase box if the price steps |
| Anvil › recipes (84) | Smithing, 73 pages | costs: one recipe's items | named: a recipe, not a level |
| SailingShips › loot, speed (151 rows each) | Sailing | costs per upgrade level, listed | named: listed |
| StarSigns › signs (81) | Star Signs | cost: one unlock | named: one price |
| Divinity › offerings (51) | Divinity | costs, listed | named: listed |
| Construction › salts (8) | Construction | costs, listed | named: listed |
| Laboratory › jewels, chips (46) | Laboratory | cost: one price | named: one price |
| Gaming › superbits (69) | Gaming | cost: one price | named: one price |
| Dungeons › shop (19), WeeklyBattles › shop (21) | Dungeons, Weekly Battles | cost: one price | named: one price |
| Caverns › schematics (106), harp notes, jars | The Caverns/* | cost: one price | named: one price |

## Counts

- Part 1: 25 tables with level boxes on 22 articles get cost lines (8 of them
  after W24); 4 have no cost to compute (Equinox, Dancing Coral, Killroy rooms,
  Research).
- Part 2: 7 tables have no fill, so they have no level box; a question.
- Part 3: 5 curves already have calculators from W25; Tome and Spelunking
  chapters remain.
- Part 4: 7 formula-backed per-level tables (3 to read); 5 listed, named.
- Part 5: 2 stepped (Gem Shop, Limited Specials), 1 to read (Tasks); 9 named.

## Part 1 sandbox pass, measured 2026-10-04

Pages (bot account): `User:BigCoight/sandbox/W28/Upgrade Vault` 101038,
`/Arcade` 101039, `/Emperor` 101030, `/Changes` 101040, test gadget
`User:BigCoight/Calculator.js` 101041 (build 835a2fe9). Categories stripped,
so the installed gadget does not run there; the test copy was loaded by hand,
logged out, in the browser pane (`api.php` revision content, `$.globalEval`,
the content hook fired once).

| Draft | Width | Fields | Measured |
|---|---|---|---|
| Upgrade Vault | 1280 | 90 boxes, 0 unclaimed | Bigger Damage at 0: next 8, spent 0, to max 4,298,553,191; at 100: 1,375 / 37,930 / 4,298,515,260; at 250: 124,011 / 4,196,208 / 4,294,356,982 (coins). Card 373 px before and after typing; 3 a row; no overflow |
| Upgrade Vault | 375 | as above | card 361 px wide, 344 → 362 px tall typed; no overflow, no word broken, no sideways page scroll |
| Arcade | 375 / 1280 | 73 boxes, 0 unclaimed | Base Damage at 0/50/99: +0/+50/+99, next 5/317/695 (the game's `ArcadeCost`), spent 7,359 and to max 25,098 at 50; Total Accuracy 0/20/29.8; Jelly Bloodcells next 20/2,348/7,796. Table 673 px at 375 (scrolls in its own box), 959 px at 1280 |
| Emperor | 375 / 1280 | 1 box | showdown 1: 135 T, 1.30x Ninja Stealth; 48: 4.75 E22 (row 48's); 120: 5.88 E35, 20% cheaper Farming Upgrades; emptied: blank. Box 361 × 48 px at 375; caption "The first 96 showdowns" |

Found and fixed in the drafts on the way: the gadget's limit of 200 fields a
scope skipped the Vault table (445 fields; now 2,000); the cost lines took the
card foot's own classes (`gt-cost`, `gt-costs` in `Template:GameTable/styles.css`)
and doubled the card's height (now `gt-calc-*`); a cost of 0 in coins drew
nothing (now 0).

Checked against the game's own rule: Arcade, all 73 rows at levels 0, 50, 99
(`ArcadeCost` run from the facts pass); the Emperor at showdowns 1, 48, 96
(`BossRules`). Upgrade Vault's formula is the subject's transcription of
`VaultUpgCost`; no facts entry runs that branch yet.

## Status, 2026-10-05

| Set | Tables | State |
|---|---|---|
| 5 | Sneaking, Breeding (costs and each bonus at the level), Arcane Crystal, Killroy Prime, Post Office streaks | live: 101348–101357; 11 articles, 0 errors, 294 boxes, 269 cost lines |
| 6 | Gaming Palette (bonus and level-up chance per colour), Minigames (both bonus tables drawn from data) | live: 101339–101344, 101358; GameTable render check 2,768 pages, 0 errors |
| 7 | Gem Shop, Limited Specials | live: 101367–101371; 42 + 8 boxes, 0 errors |
| 8 | The Tome | live: 101372–101375; 122 boxes, 0 errors; GameTable render check 2,769 pages, 0 errors |
| 9 | Coral Reef and Coral Kid, Caverns measurements / Fountain / Cove, Day and Night Markets, Compass, Sushi Station, Jelly (and a Cell LV box), Minehead, a Meal LV box | live: 101392–101407; 20 articles, 0 errors, 613 boxes, 772 cost lines |

- Tasks › merit shops: a fixed price per purchase (`TaskShopEntry.cost`); what
  climbs is the task completions each level needs. Named: one price.
- Formulas checked against the game's own rules at three inputs:
  `gem_cost_rule` (`GemCost`, 42 purchases), `tome_rules` (`TomePCT`,
  `TomePTS`, every line), `palette_level_up_rule` (`LVupChance`, 37 colours),
  Breeding's `PetUpgBONUS` (13 upgrades).
- Legend Talents: one Legend point a level (`LegendPTS_spent` sums the
  talents' levels). Research grid squares: no cost per level. Dancing Coral: a
  fixed price per row. Named: one price.
- A one-level purchase (max 1) keeps its listed price, with no cost lines; a
  max past 998 is no limit a player reaches, so it draws no To Max line.
