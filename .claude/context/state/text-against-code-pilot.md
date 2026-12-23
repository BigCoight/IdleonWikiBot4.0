# The pilot: World 7's bonuses read against the code (1.27a)

253 readings: 240 of World 7, and the 12 held-back rows (13 readings) unmarked. 9 Sonnet readers, one Opus second reader. Cost 1.13 million tokens (997,000 and 131,000), about three times the estimate. The files are in the shared notes folder, `L4-pilot/`; they name the test rows, so no reader is given them.

| Open test bugs (9) | |
| --- | --- |
| found | Perfect Purification, Fancy Facet, Cell Metabolism |
| unsure | Killroy's +1 Grade, Gambit bonus 3, True Godly Blessings |
| missed | Ender Pearl (on the page), Arrowhead and the World 1 Royal Statue (not on the page) |

No control was called a disagreement (0 of 3).

Of 34 disagreements, checked against the code: 21 real, 12 false, 1 not settled (Pink Amber). The second reader refuted none: it let 7 false ones stand, and called 5 false ones and one real one unproven.

False: 7 "1.05x for every N" texts that add rather than compound (the screen's total shows the applied value, as with Final Ballad of the Snail); 5 Spelunking chapters whose screen fills `}` with the value itself.

## Real, and not known before

| Bonus | Text | Code | Difference |
| --- | --- | --- | --- |
| Spelunking elixir 1 | {% of stamina used is given back (25) | reads elixir 3's amount, `ElixirEffectQTY(2)` | 30%, not 25% |
| Overstim Meter | each Overstim LV gives +$% Amber, 30 + level | multiplied by the upgrade's level again | at level 10: 400% a LV, not 40% |
| Grey Hardhat | 2x statue drops give +{% more | `round(2 + sum/100)`, no roll | at 30% nothing; 3x from 50% |
| Depthing the POW | 1.02x for every Depth | `2 + depths/100` | 2x at 0 Depths, half the text's step |
| Research square 31 | +1 minimum roll for each failed roll | failed rolls times the square's second value | read by the second reader as +3 at level 3 |
| Research square 171 | max LV of all Day and Night Market upgrades | leaves out Land Plots, Overgrowth and Land Rank | 3 of 16 get nothing |
| Spelunking chapter 3, bonus 0 | +{% Max Stamina | added to the flat sum | +5 stamina, not +5% |
| Dancing Coral 5 | +{% Minehead DMG and Money | added to the flat damage sum | +5 damage, not +5%; money is right |
| Spelunking elixir 5 | lose {% POW each descent (20) | divided by 1.2 | 16.7% |
| Research square 48 | reduces Refinery cycle time by {% | time divided by 1 + v/100 | 20% at a value of 25 |
| Research squares 130, 131, 132, 152, 169 | }x Class EXP, }x Coins | one term of a percent sum | raises the sum only |

Also found, known already: Amber Supply Swap, square 149, Davey Jones Returns.

## Before a full run

- Show the code that fills a text's marks on the screen; show the soft caps after a factor; read a value rule's second form (`ArtifactBonus(i, 1)`).
- Tell readers to check every tier of the row, and that a step that adds agrees where the screen's total shows the applied value.
- The second reader must see more code than the first, or it cannot refute anything.
- The same shape over all 4,203 readings would cost about 15 to 19 million tokens.
