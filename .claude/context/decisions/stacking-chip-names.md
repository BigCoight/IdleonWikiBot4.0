# Hand-listed bonuses that draw no Stacks chip

Measured on build 1.23 with the stat lists as the branch builds them (Anvil and Bubble Cauldron speed read Town Skill Production, and a hand-listed bonus of an included stat shows that stat's chip). Every `bonuses=` name on the 29 Skillingbonus pages was checked against every stat its call names and the stats those include: 107 names, 80 draw no chip.

## Why, and what each cause needs

| Cause | Names | What the trace shows | Resolution |
|---|---:|---|---|
| The list names no stat | 18 | Cooking New Recipe Speed (7), Skill AFK (7), Other (2) and Worship Utility (2) are hand lists, so no chip can come from a stat. Their names are held by stats the game has (Cooking Fire Speed, All Skill AFK Gains and the per-skill AFK stats, Fishing Minigame and Mining Minigame, Worship Charge Capacity). | Give each call `stat=` its holders' stats; the template call is edited, not the data. |
| Held by another stat the call omits | 37 | The bonus is a row of a sibling stat: Dwarven Supplies (Bonus 2) is Mining Prowess's while the call names Multi-Ore Chance, Taped Up Timber (Bonus 2) is Choppin Prowess's, Bug Hunting Supplies (Bonus 1) is Catching Efficiency's, Emerald Ulthurite is Shiny Speed's, Fishhead Pendant is Fishing EXP's, Construction Container is Shrine EXP's (named on the Construction EXP and Build Speed lists), the thirteen All Stats items are rows of STR, AGI, WIS and LUK. Science Spare Parts (Bonus 1) and (Bonus 2) are on each other's lab list: Bonus 1 says Lab Efficiency and sits on Laboratory EXP, Bonus 2 says Lab EXP and sits on Laboratory Efficiency. | Add the holder to the call's `stat=` or move the name; swap the two Science Spare Parts. |
| The data already has it under another name | 4 | MSA Mealing, MSA Big Bits, MSA Sailing and MSA Skill EXP are the superbits' titles; the stats read `MSA_Bonus(t)` and the data holds `MSA Bonus (Cooking Speed)`, `(Gaming Bits)`, `(Sailing Speed)` and `(Skill EXP)` in the same four stats, with chips. The hand name is a second row for the same bonus. | Delete the hand name from each call; its note, if any, moves to the data name's row. |
| No stat the data builds reads it | 21 | Not traced to the game's code one by one. The stat's formula has no term the resolver maps to these rows (it also reports no unresolved term for most of these stats). They are the consumables (Critter Numnums, Soulble Gum), the cards named for Shiny Critter Chance (the formula `TotalRareChance` reads stamps, a bubble, two vials and a talent, no card), the Jade Emporium's Science Crayon, Featherpen and Paintbrush, the carry-capacity stamps (Bugsack, Bag o Heads) on AFK lists, the Meals row Orange, and single talents and cards. | Each needs a read of the game's code for what applies it before it is listed, moved or dropped. |

Another gap, found on the way and not on these lists: Cooking Speed reports one unresolved term, `CalcTalentMAP['arenaCruc']`, the Crucible Mode's count of bonuses open, so the Crucible's 10X and 20X Cooking Speed bonuses are in no list.

## Every name

| Why no chip | Page | List | Call's stat | Name | Held by | Game text |
|---|---|---|---|---|---|---|
| held by another stat | Alchemy | Bubble Cauldrons | Bubble Cauldron Speed | Changing the Code | Alchemy Bubble Slots | Unlock the 2nd Alchemy Bubble slot for ALL players. Don't go |
| held by another stat | Alchemy | Bubble Cauldrons | Bubble Cauldron Speed | Cookin Roadkill | Alchemy EXP | Cranium Cooking lasts {% longer, gives {% more progress per  |
| held by another stat | Alchemy | Bubble Cauldrons | Bubble Cauldron Speed | S-M-R-T | Bubble Cost | -10% Bubble upgrading costs |
| held by another stat | All | % All Stats | Percentage All Stats | All Rounderi (Bonus 1) | STR | +1% All Stat |
| held by another stat | All | % All Stats | Percentage All Stats | Cascading Scaled Cape of Krieg | AGI, LUK, STR… | 6% All Stats |
| held by another stat | All | % All Stats | Percentage All Stats | Ele Sorcerer Pointed Hat | AGI, LUK, STR… | 5% All Stats |
| held by another stat | All | % All Stats | Percentage All Stats | Equinox Ring | AGI, LUK, STR… | 10% All Stats |
| held by another stat | All | % All Stats | Percentage All Stats | Giant Violet | AGI, LUK, STR… | 10% All Stats |
| held by another stat | All | % All Stats | Percentage All Stats | Jagged Obol of Massive Trolling | AGI, LUK, STR… | 3% All Stats |
| held by another stat | All | % All Stats | Percentage All Stats | Magma Core Battleskirt (Damage) | Damage, Dungeon Damage | 4% Total Damage |
| held by another stat | All | % All Stats | Percentage All Stats | Magma Core Headdress | AGI, LUK, STR… | 6% All Stats |
| held by another stat | All | % All Stats | Percentage All Stats | Soles of the Troll | AGI, LUK, STR… | 3% All Stats |
| held by another stat | All | % All Stats | Percentage All Stats | The Emperor's Opal | AGI, LUK, STR… | 6% All Stats |
| held by another stat | All | % All Stats | Percentage All Stats | Thin Veil of The Troll | AGI, LUK, STR… | 4% All Stats |
| held by another stat | All | % All Stats | Percentage All Stats | Trollish Garb | AGI, LUK, STR… | 3% All Stats |
| held by another stat | All | % All Stats | Percentage All Stats | Twisted Scales | AGI, LUK, STR… | 3% All Stats |
| held by another stat | All | General All Stat | All Stats | All Rounder (Bonus 1) | STR | +4 All Stats |
| held by another stat | All | General All Stat | All Stats | Sandy Pot | AGI, LUK, STR… | +15 Base All Stats (STR/AGI/WIS/LUK) |
| held by another stat | All | General All Stat | All Stats | Stat Graph Stamp | AGI, LUK, STR… | +{ All Stats. ''All Stats'' means STR, AGI, WIS, and LUK |
| held by another stat | All | General All Stat | All Stats | Stat Wallstreet Stamp | AGI, LUK, STR… | +{ All Stats. |
| held by another stat | Breeding | Breedability & Fenceyard Slots | Breedability Speed, Fenceyard Slots | Emerald Ulthurite | Shiny Speed | Shiny Mobs in the Fenceyard level up their Passive Bonuses + |
| held by another stat | Breeding | Shiny Chance/Speed | Shiny Speed | Petting The Rift | New Pet Odds | +{% Shiny Mob Chance for every new Rift level you reach. Go  |
| held by another stat | Catching | Catching Prowess, Multi-Bug Chance | Multi-Bug Chance | Bug Hunting Supplies (Bonus 1) | Catching Efficiency | % Catchin Efficiency |
| held by another stat | Choppin | Choppin Prowess, Multi-Log Chance | Multi-Log Chance | Taped Up Timber (Bonus 2) | Choppin Prowess | % Prowess Effect |
| held by another stat | Construction | Buildings | Build Speed | Construction Container | Shrine EXP | % Shrine Charge Rate |
| held by another stat | Construction | Construction EXP Gain | Construction EXP | Construction Container | Shrine EXP | % Shrine Charge Rate |
| held by another stat | Fishing | Utility & Minigame | Fishing Minigame | Fishhead Pendant | Fishing EXP | 15% Fishing XP Gain |
| held by another stat | Gaming | Gaming Bits | Gaming Bits | Spectre Stars | Winner Bonus Multi | 1.01x larger Winners Bonuses from Summoning |
| held by another stat | General | Skilling EXP Gain | Skill EXP | Anotha One | Bucket Fill Rate | Gives you a 2nd Golden Bucket, which fills faster as describ |
| held by another stat | General | Skilling EXP Gain | Skill EXP | Happy Dude | Alchemy EXP, Catching EXP, Choppin EXP… | Increases Exp Gain for all Skills by {% |
| held by another stat | General | Skilling EXP Gain | Skill EXP | Left Hand of Learning | Catching EXP, Choppin EXP, Cooking EXP… | +{% Skill EXP Gain for your other characters, if their Skill |
| held by another stat | General | Skilling Efficiency | All Skill Efficiency, Base Skill Efficiency | Right Hand of Action | Catching Efficiency, Choppin Efficiency, Fishing Efficiency… | +{% Skill Efficiency for your other characters, if their Ski |
| held by another stat | Laboratory | Laboratory EXP | Laboratory EXP | Green Tube | All Skill AFK Gains, Catching AFK Gains, Choppin AFK Gains… | Players to the left of you in Lab get +{% Lab EXP, including |
| held by another stat | Laboratory | Laboratory EXP | Laboratory EXP | Science Spare Parts (Bonus 1) | Laboratory Efficiency | Lab Efficiency |
| held by another stat | Laboratory | Laboratory Efficiency | Laboratory Efficiency | Science Spare Parts (Bonus 2) | Laboratory EXP | % Lab EXP gain |
| held by another stat | Mining | Mining Prowess, Multi-Ore Chance | Multi-Ore Chance | Dwarven Supplies (Bonus 2) | Mining Prowess | % Prowess Effect |
| held by another stat | Smithing | Anvil Production | Anvil Production Speed | Make or Break | Alchemy Research Speed, Build Speed | +{% Production Rate in Town Skills |
| list has no stat= | Cooking | Cooking New Recipe Speed |  | Cabbage | Cooking Fire Speed, Cooking Speed | +{% Cooking Spd per Ten |
| list has no stat= | Cooking | Cooking New Recipe Speed |  | Canopy | Cooking Fire Speed | +{% Recipe Cooking Spd |
| list has no stat= | Cooking | Cooking New Recipe Speed |  | Diamond Chef | Cooking Fire Speed, Cooking Speed | {x faster Meal and Fire Kitchen Speeds for every Meal at Lv  |
| list has no stat= | Cooking | Cooking New Recipe Speed |  | Pie | Cooking Fire Speed | +{% Recipe Cooking Spd |
| list has no stat= | Cooking | Cooking New Recipe Speed |  | Richelin Kitchen | Cooking Fire Speed, Cooking Speed | Upgrades 1 kitchen, in order from first to last, to a Richel |
| list has no stat= | Cooking | Cooking New Recipe Speed |  | Spice Stamp | Cooking Fire Speed | +{% New Recipe Cooking Speed |
| list has no stat= | Cooking | Cooking New Recipe Speed |  | Spook Pint | Cooking Fire Speed | +{% New Recipe Cooking Speed |
| list has no stat= | General | Other |  | Antifun Spirit | Fishing Minigame, Mining Minigame | +{% Minigame Reward Multi |
| list has no stat= | General | Other |  | Miniature Game | Fishing Minigame, Mining Minigame | +30% minigame reward |
| list has no stat= | General | Skill AFK |  | Arcade Bonus (Fighting AFK Gains) | All Skill AFK Gains, Catching AFK Gains, Choppin AFK Gains… | +{% AFK Gains Rate |
| list has no stat= | General | Skill AFK |  | Card Set Bonus (Mining AFK Gains) | All Skill AFK Gains, Catching AFK Gains, Choppin AFK Gains… | {% Skill AFK Gain Rate |
| list has no stat= | General | Skill AFK |  | Giftmas Snoozy Cap | All Skill AFK Gains, Catching AFK Gains, Choppin AFK Gains… | 10% All Afk Gain |
| list has no stat= | General | Skill AFK |  | Merit Shop (Fighting AFK Gains) | All Skill AFK Gains, Catching AFK Gains, Choppin AFK Gains… | +2% AFK Gains for your first { characters in your family. |
| list has no stat= | General | Skill AFK |  | The Big Comatose | Catching AFK Gains, Choppin AFK Gains, Cooking AFK Gains… | +2% Skill AFK Gain |
| list has no stat= | General | Skill AFK |  | The OG Skiller (Bonus 1) |  | +5% Carry Cap |
| list has no stat= | General | Skill AFK |  | Tick Tock | Catching AFK Gains, Choppin AFK Gains, Cooking AFK Gains… | +{% AFK Gains Rate for both Fighting and Skills |
| list has no stat= | Worship | Utility |  | Charge Syphon | Worship Charge Capacity | Steal charge from all your players, giving you {% of it. +}% |
| list has no stat= | Worship | Utility |  | Soulble Gum |  | Increases Soul Gain by 25% 125% chance to be consumed every  |
| no stat reads it | Alchemy | Bubble Cauldrons | Bubble Cauldron Speed | Bubble Breakthrough (Bonus 2) |  | +{% Alchemy EXP. Also, +}% odds of New Bubble when brewing o |
| no stat reads it | All | % All Stats | Percentage All Stats | Spelunker Obol |  | 1.50x higher effects from all active Jewels within the Mainf |
| no stat reads it | Breeding | Breedability & Fenceyard Slots | Breedability Speed, Fenceyard Slots | Science Crayon |  | Adds a new bonus type to your crop scientist's Data Sheet! S |
| no stat reads it | Breeding | Shiny Chance/Speed | Shiny Speed | Science Crayon |  | Adds a new bonus type to your crop scientist's Data Sheet! S |
| no stat reads it | Catching | Catching AFK Gain and Capacity | Catching AFK Gains | Bugsack Stamp |  | +{% Carry Capacity for Catching Items |
| no stat reads it | Construction | Refinery | Refinery Cycle Time | Refinery Throttle |  | Automatically trigger { Refinery Cycles. Still costs materia |
| no stat reads it | Construction | Shrines | Shrine EXP, Shrine EXP When Moved, Shrine EXP Away From Its Map | Chaotic Chizoar Card |  | +{% Shrine Effects (Passive) |
| no stat reads it | Cooking | Cooking Speed | Cooking Speed | Apocalypse Chow (Bonus 1) |  | +{% Cooking EXP and Eff for every mob you kill over 1m times |
| no stat reads it | Cooking | Cooking Speed | Cooking Speed | Science Featherpen |  | Adds a new bonus type to your crop scientist's Data Sheet! S |
| no stat reads it | Fishing | Fishing AFK Gain & Capacity | Fishing AFK Gains | Bag o Heads Stamp |  | +{% Carry Capacity for Fishing Items |
| no stat reads it | Fishing | Utility & Minigame | Fishing Minigame | Worming Undercover |  | {% chance to wake the sleeper agent worm within the fish, le |
| no stat reads it | General | Prowess | Mining Prowess, Choppin Prowess, Fishing Prowess, Catching Prowess | The OG Skiller (Bonus 1) |  | +5% Carry Cap |
| no stat reads it | General | Skilling Efficiency | All Skill Efficiency, Base Skill Efficiency | Toilet Paper Postage |  | Stamps giving Skill Efficiency will give {x higher bonuses. |
| no stat reads it | Strength | General STR | STR | Orange |  | +{% VIP Library PTS |
| no stat reads it | Trapping | Critter Percentage, Utility | Critter Quantity, Remote Trap Collection | Science Paintbrush |  | Adds a new bonus type to your crop scientist's Data Sheet! S |
| no stat reads it | Trapping | Shiny Critters | Shiny Critter Chance | Blobfish Card |  | +{% Shiny Critter Chance |
| no stat reads it | Trapping | Shiny Critters | Shiny Critter Chance | Critter Numnums |  | Increases Shiny Odds by 25% 125% chance to be consumed every |
| no stat reads it | Trapping | Shiny Critters | Shiny Critter Chance | Froge Card |  | +{% Shiny Critter Chance |
| no stat reads it | Trapping | Shiny Critters | Shiny Critter Chance | Mousey Card |  | +{% Shiny Critter Chance |
| no stat reads it | Trapping | Shiny Critters | Shiny Critter Chance | Pingy Card |  | +{% Shiny Critter Chance |
| no stat reads it | \The Caverns | Bucket Fill Rate | Bucket Fill Rate | Measurement (6) |  | +{% HARP STRING EXP |
| read as MSA_Bonus(t); numeric branch not followed | Cooking | Cooking Speed | Cooking Speed | MSA Mealing |  | MSA now gives +10% bonus Meal Cooking speed per 10 total Wav |
| read as MSA_Bonus(t); numeric branch not followed | Gaming | Gaming Bits | Gaming Bits | MSA Big Bits |  | MSA now gives +50% Bits for Gaming per 10 total Waves |
| read as MSA_Bonus(t); numeric branch not followed | General | Skilling EXP Gain | Skill EXP | MSA Skill EXP |  | MSA now gives +1% bonus Skill Exp per 10 total Waves |
| read as MSA_Bonus(t); numeric branch not followed | Sailing | Sailing Speed | Sailing Speed | MSA Sailing |  | MSA now gives +1% bonus Sailing Speed per 10 total Waves |

## Resolved (2026-10-19)

All 80 are settled, as recorded in `build-1-23-residue.md`, decision 12: 55 draw their holders' code through `Module:Bonuses`; 8 duplicates and 10 names applied elsewhere are removed from their lists; 5 belong to the named stat Shiny Critter Chance When Collected; Toilet Paper Postage and Apocalypse Chow wait on the stat graph.
