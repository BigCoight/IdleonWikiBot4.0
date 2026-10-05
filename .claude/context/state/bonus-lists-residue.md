# W32 residue: what the bonus lists leave open

Items the bonus lists leave open. Each names what reopens it and who acts.

## The repositories should store each bonus's curve

`Module:Bonuses/data.json` draws a row's level calculator from a curve. Where
the repository holds only the pieces (a per-level number, a base, a rule the
game applies to them), `core/wiki/subjects/bonuses.py` puts them together. The
curve is game data and belongs on the repository row, as `Scaling` or a curve
field, so every subject reads one value. Owner: the Architect (repositories).

| Repository | What the game does with it | Read in the bundle |
| --- | --- | --- |
| `WorshipPrayerRepo` | bonus `round(PrayerInfo[i][3] × max(1, 1 + (level − 1)/10))`; the curse the same over `[4]`, which the model calls `curse_quantity_per_level` though it is the curse's base | `prayersReal` |
| `SpelunkingUpgradeRepo` | `SpelunkUpg[t][4] × level` | `Spelunk("ShopUpgBonus")` |
| `JarCollectibleRepo` | `level × HolesInfo[67][t]`'s second field `× (1 + LegendPTS_bonus(29)/100)` | `Holes2("JarCollectibleBonus")` |
| `ZenithMarketUpgradeRepo` | `floor(ZenithMarket[t][4] × level)` | `Spelunk("ZenithMarketBonus")` |
| `RoyalStatueRepo` | `base + per × (level − 1)`, its `}` one plus that over 100 | `subjects/royal_guardian.py` `_multiplier` |
| `ExoticMarketUpgradeRepo` | `bonusValue` a level, or `bonusValue × level ÷ (EXOTIC_HALF + level)` where `diminishing` is 1 | `subjects/farming.py` `exotic_curve` |
| `ArcadeBonusRepo` | its `scaling` read as `add`, `decay` or `intervalAdd`, any other kind none | `subjects/arcade.py` `_arcade_curve` |
| `FarmingLandRankUpgradeRepo` | the value a level, or `most × value × level ÷ (half + level)` | `curve_most`, `curve_half` |
| `CookingMealRepo` | `level × MealINFO[r][2]` (`bonusQty`), times the meal multipliers | `TalentCalc(-6)` |
| `GrimoireUpgradeRepo`, `TesseractUpgradeRepo` | `level × GrimoireUpg[t][5]` / `ArcaneUpg[t][5]` (`value`), times other bonuses | `Summoning("GrimoireUpgBonus")`, `ArcaneType("ArcaneUpgBonus")` |
| `SneakingUpgradeRepo` | `level × NinjaUpg[t][5]` (`bonusPerLevel`); four upgrades add an account term | `Ninja` upgrade bonus |

## Module:PerLevel has no notation for two of the game's scalings

The lists leave these rows' marks unfilled. Owner: whoever owns `Module:PerLevel`
and `subjects/shared.py` `scaling_curve`.

| Scaling | The game's value at level L (`ArbitraryCode5Inputs`) | Rows |
| --- | --- | --- |
| `add` with an x2 | `x1·L + x2·L(L+1)/2` | 9 talents (Brute Efficiency…) |
| `reduce` | `x1 − x2·L` (PerLevel's `add` would write "+ −2 per level") | Bored To Death |

`intervalAdd` (`x1 + ⌊L/x2⌋`) is drawn by PerLevel but `scaling_curve` returns
none for it; the lists read it themselves.

## Texts whose marks are not fills

| System | What the marks are |
| --- | --- |
| Achievements | reward texts carry `*`, `{` and `&` as display marks ("*{3% Class EXP bonus &for all characters"); the amount is fixed, so no curve. The lists should show them as the game's achievement screen does. |

## Marks the game fills from the player's progress

These rows' `{`, `}` or `$` stand for a total the game reads from the save (a
count, points, discoveries), not a level, so no curve draws them; the lists
leave the mark as the game's text has it. A calculator for them would take
that count as its input. 59 rows on 1.22:

| System | What fills the mark |
| --- | --- |
| The Caverns (16) | the building's running total ("Total Bonus: {x") |
| Card Sets (10) | `Cards[3]`, the set's total from the stars held |
| Crop Scientist (9) | crops discovered |
| Summoning win bonuses (8) | wins in each circuit |
| Gambit (6) | powers of 10 of the gambit points |
| Tome (3), Gaming Superbits (3), Laboratory (3), an Elixir (1) | tome points, spelunk discoveries, the lab's own counts |

Measurements also multiply their base by the measured stat's progress; the
lists draw the base by level only.
