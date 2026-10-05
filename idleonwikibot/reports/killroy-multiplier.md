# Killroy's Skull Shop: two bonuses shown as multipliers and applied as percentages

Build 1.22 (`N.js` 49a106e5ea60). Offsets are into that file. Read from the code,
2026-10-05.

## What is wrong

Two permanent Skull Shop bonuses print a multiplier, but the code that uses them
treats that multiplier as a percentage. A bonus the shop shows as **1.44x** is
applied as **x1.0144**: the 0.44 extra the shop promises is about a hundredth of
what the player receives.

| Shop offer | Its text | Where it is applied |
| --- | --- | --- |
| `SkullShopDesc[16]` | "Permanently boosts the drops of Masterclasses by {x" | Masterclass drops |
| `SkullShopDesc[17]` | "Permanently boosts EXP gain for all World 7 skills by {x" | Research EXP and Spelunking EXP |

## The value

Both bonuses come from `RandomEvent("KillroyBonuses", t)` (10,658,684), with `L`
the number of purchases:

- offer 16, `t = 4`, `L = OptionsListAccount[468]`: `v = 1 + L/(200 + L) * 1.3`, at most 2.3
- offer 17, `t = 5`, `L = OptionsListAccount[469]`: `v = 1 + L/(150 + L) * 0.8`, at most 1.8

The shop prints `ceil(100 * v) / 100` followed by `x` (offers 16 and 17,
around 4,288,773).

## Where it is applied

| Offer | Function | Offset | How it reads `v` |
| --- | --- | ---: | --- |
| 16 | `Summoning("AllMasterclassDropz")` | 10,757,157 | `* (1 + v/100)` |
| 17 | `ResearchStuff("ResearchEXPmulti")` | 11,033,342 | `* (1 + v/100)` |
| 17 | `Spelunk("SpelunkingExpMulti")` | 10,996,081 | `* (1 + (v + ArcadeBonus(56) + ShopUpgBonus(59))/100)`: `v` is added to a sum of percentages |

The three other multiplier offers, 11, 13 and 14, are read as `Math.max(1, v)`
by their users (`Sailing("BoatArtiMulti")`, `FarmingStuffs("NextCropChance")`,
the Jade gain in `Ninja`), so they apply what the shop shows. Offers 16 and 17
are the only ones read as percentages.

## Shown against applied

| Purchases | Offer 16 shows | Offer 16 applies | Offer 17 shows | Research EXP applies | Spelunking EXP gets |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 10 | 1.07x | x1.0106 | 1.05x | x1.0105 | +1.05% |
| 100 | 1.44x | x1.0143 | 1.32x | x1.0132 | +1.32% |
| 500 | 1.93x | x1.0193 | 1.62x | x1.0162 | +1.62% |
| no limit | 2.30x | x1.023 | 1.80x | x1.018 | +1.80% |

The applied figure reads `v` itself, not the shop's rounded figure: at 100
purchases offer 16 is x1.01433.

## What would make them agree

Either the users read `v` as the others do (`* Math.max(1, v)` for drops and
Research EXP, and `v` as a multiplier on Spelunking EXP), or the shop prints the
percentage it applies (`+{%`) instead of a multiplier. Which one is intended is
the developer's to say.

## The wiki

The Killroy's Slaughterhouse page states both figures for offers 16 and 17:
the game's text with its range, then the value the game applies and the
100-purchase pair.
