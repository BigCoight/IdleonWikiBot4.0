# Bonus lists: Gaming stats and Imports, Lab links, Glimbo, and stacking tags

The survey before any code, read-only, then the maintainer's answers.

## Measured, 2026-10-12 (1.22, live wiki)

- **Gaming Speed** is `GamingStatType.SproutGrowthTime` (bundle offset 10628373):
  `5000*(1+99*OptionsListAccount[411]) / ((1+2*Gaming[2]/100) * (1+Palette 8/100) *
  (1+Palette 11/100) * (1+(AcornShopBonus 1 + Purrmep minor)/100) *
  (1+(3+ImportItemBonus 4/100)*GamingSprout[29][1]))`. A stat already, unnamed;
  read: Chartreuse, Minty Blue, Purrmep. Not read: Fertilizer Sprout Speed
  (`Gaming[2]`), the Acorn Shop's growth upgrade (`(3L)^0.8`), Kitsune Roxie
  (`GamingSprout[29][1]` its switch, import 4 its level). Slot 411 is unlabelled.
- **Gaming Evolution Chance** is `GamingStatType.SproutGrowthCHANCE` (10629029):
  `min(1, perMUT^(evo+1) * max(1, CropSCbonus 1) / (D_evo*(1+K_evo*floor(lv/10))))`,
  `perMUT = .13+.11*Gaming[7]/(150+Gaming[7])`, `Gaming[7]` the Mutate upgrade's
  level. One row-reading term (Crop Scientist bonus 1).
- **Jewels and chips**: `Laboratory#<Name>` anchors exist for all 24 jewels and 22
  chips; `ItemUses` names each by the same name. Pictures as the Laboratory page
  draws them: `Console_Jewel_<Name>.png`, `Lab_-_<Name>.png`.
- **Companions**: 77 rows on `Module:Bonuses/data.json` with system and page
  Companions, from `bonus_systems.toml`.
- **Glimbo**: Dreadnaught Captain is read in `Minehead.Glimbo_Cost`
  (`max(.2, 1-Companions(57)/100)`) beside Glimbo Coupon; the rule is unnamed.
  `MineheadGlimboTradeRepo` holds 22 trades; none is in `ItemUses`.
- **Imports**: the Gaming article's table is hand-written. Formulas:
  `ImportItemCOST = mant*10^exp/4*1.4^L`; `RatShopBonuses` 5, 3, 2 per level,
  `RatShopCost = 2*(1.15^L+L)`; `RatCrownOdds = min(1, .05*...*1.5^t)`;
  `AcornShopBonus` `1+8L/(250+L)`, `(3L)^.8`, `L^.8`; `LogGameMulti =
  max(1, 1.2^(round-1))`.
- **`<x`**: 18 Winner Bonus texts; the game fills `<` with `1+x/100` as a multiplier.
- **Anotha One** (`HoleBuildingRepo`) takes `{name}.png`, the guild bonus's
  picture; The Caverns page draws it as `Schematic102.png`.
- **Stacking**: a first-cut reader over 6,059 bonus-stat pairs: percent group
  1,829, own percent factor 890, own factor 624, group factor 279, added 138,
  rounded 184, capped 117, floored 89, gates 158, through working variables
  1,224. 368 of 3,859 bonuses stack differently by stat. Curve kinds on the live
  page: add 1,644, decay 575, decayMulti 30, charm 24, intervalAdd 22,
  addRising 11, addDecay 10, power 1, double 1, none 1,907.

## The maintainer's answers, 2026-10-12

1. **The two-source floor goes.** Every rule with one or more terms reading a
   game row is a stat (687 on 1.22 instead of 468). The floor was the earlier
   bonus-list rule that a stat is where two sources meet; it kept 219 one-row
   lookups out, and also kept out Gaming Evolution Chance. The data page still
   carries the named stats.
2. **Repositories, all with the go**: `StatBonusRepo` and its term maps (the two
   Gaming stats, Glimbo Trade Cost, the Gaming save-slot upgrades, imports and
   acorn upgrades as terms); rows for the Acorn Shop's and King Rat's upgrades;
   a Glimbo kind in `ItemUsageRepo` for the 22 trades.
3. **The Imports table is generated** from the game: bonus and bit cost per
   level with a level box, King Rat's and the Squirrel's upgrades with their
   own boxes, Bog Log's multiplier per round. The editors' notes move to the
   Gaming notes page; the article's table becomes one call.
4. **Glimbo gets a second list**, Glimbo Trade Cost, under the existing one.

Defaults stated at the stop and not overruled: the stats are named Gaming
Speed, Gaming Evolution Chance and Glimbo Trade Cost; jewel and chip rows link
`Laboratory#<Name>` with the page's picture and keep their Type text; the
companion bonuses are named Pets at `bonus_systems.toml`; `<` is dropped from
the Winner Bonus texts only; Caverns buildings take `Schematic{n}.png`;
`Module:Bonuses` draws nothing for a list with no rows; `/Sneaking` gains
Sneaking EXP; the growth-tag mapping is the brief's; the tags are built after
the rest, and their display is a stop of its own.

## Answers, 2026-10-12 (later)

5. **Pets pictures** (the maintainer, through the wiki agent): a pet bonus is drawn
   with `<Name> Idle.gif`, the picture the Pets page draws; the sprite sheets
   (Dreadnaught Captain 720x400, Mantaray 840x560, ...) are not used.
6. **Module:Bonuses reads each notes page once per render.** The larger data
   page took Fishing and Choppin past the script time limit (7.8 s); reading
   `Module:Notes` once per page brought them to 4.5 s.
7. **Stacking tags show as A + C**: a chip per row (`+`, `x%`, `S%` with a
   tooltip naming its group, `x`, a divide mark, cap, floor, gate) with the
   growth tag beside it, and one line above each list giving the stat's shape.
   The family headings stay. Rejected: grouping rows by stacking.
8. **Crown chance as generated tables** under King Rat: the base chance per
   Royale evolution (`0.05 x 1.5^E`, capped at 1) with a box for the
   multiplier, and the 10x10 grid of where a found crown lands (row: plant,
   continuing at 0.348; column: evolution, continuing at 0.9), gated by the Log
   Book (`Gaming[11]`) and with no reroll on a crown already reclaimed.
9. **Built in this task** (the maintainer overruled the scope rule for these):
   the snail table's level, bits multiplier and success and fail chances;
   bubble bonuses drawn with the bubble's picture and Arcade bonuses with the
   Arcade icon; and `picture=` on a bonus's note setting its picture.
