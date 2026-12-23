# Text against code: the full run (1.27a)

4,220 bonuses were read against the game's code: 3,528 agree, 314 could not be settled and 378 were called wrong. Of those, 28 were judged already in
`text_effect.toml`, 30 were found by the pilot and the re-test, and 15 were faults of our own evidence. The other 305 went to a second reader who tried
to disprove each one with the rule tool: 262 stood, 22 were refuted and 21 stayed unproven. A check against the game's own code then
dropped 4, settled 2 of the unproven ones as real, joined 1 pair and added 1.

**262 findings are listed here.** None is posted, on the wiki, or in `text_effect.toml`. The fixes are proposals; none was run in the game.

- **high** (144): the figure, the target or the limit is plainly another than the text's.
- **medium** (100): the text's wording decides it. A percentage off that is divided, a multiplier that is added to others, or an effect the text leaves out.
- **low** (18): the difference shows only at levels few reach, or the text can be read both ways.

"Read in the game's code" marks a finding also checked in the game's own file. The others rest on the evidence and, where a rule can be run, on the
rule tool; a script matched the quoted code against the evidence, apart from a few findings that
quote more than one rule and carry a remark. "Applied" figures that depend on other bonuses name the ones assumed.

The re-test's own findings are in `text-against-code-retest.md`. One changed: an upgraded Spirit Reindeer gives no Gold Ball bonus at all.

## The clearest ones

| Bonus | Shown | Applied | Fault |
| --- | --- | --- | --- |
| Arena rank 19: 1.30X TOTAL SPELUNKING POW | 1.30x | 31x | 30 is added where 0.30 is meant |
| Arena rank 24: 1.50X TOTAL SPELUNKING POW | 1.50x | 51x alone; 81x together with rank 19's bonus | 50 is added where 0.50 is meant |
| Dirty Shovel | +126.2% (2.26x) at level 100 | 126.2x | a percentage used as the multiplier itself |
| RANK BOOST | +1500% (16x) at level 500 | 256x at level 500 with no other rank EXP bonus (16 x 16) | the bonus is counted twice |
| Smart Efficiency | +201% Worship efficiency at level 100 | +0% without the Worship mastery bonus; +2,010% with it, at level 100 | multiplied by the Worship mastery instead of added |
| +{% Spelunking EXP Gain | +250% | +2.5% on a multiplier of about 100x (101.4x to 103.9x) | added to the finished multiplier |
| Permanently boosts something... Current bonus is {x | 2.67x after 1,000 purchases | 1x, no effect | nothing reads it |
| Multiplies Class EXP gain by }x | 2.5x | 1x without the superbit Classy Discoveries | nothing without one Gaming superbit |
| Arena rank 25: 35% RESEARCH EXP GAINS | +35% Research EXP on reaching rank 25 | +0% on reaching rank 25 (paid at rank 24) | reads rank 24 instead |
| Demonicle | 50% off places 1 to 5 | 0% off places 2, 3 and 5; 50% off places 6 to 9 | discounts the wrong upgrades |
| Glunko The Massive | upgraded: 5x damage, 9x class EXP, 2x drop rate | upgraded: 3x damage, 5x class EXP, 1.5x drop rate | upgrading changes nothing |
| Mallay | 1.50x when upgraded | 1.30x | a limit below the upgraded figure |
| Cool Bird | 6x when upgraded | 5x | a limit below the upgraded figure |
| Dreadnaught Captain | 15x cheaper, upgraded | 5x cheaper, for prices under 1,000,000,000 | a limit below the upgraded figure |
| Grand Captain | +20% | +3% | 3 typed for 20 |
| Too Cute To Live | 5% | 1% | limit written for a 5 that is a 1 |
| Major Discount | 76.19% cheaper for every Vault upgrade at level 80 | 0% cheaper for upgrades 33 and later, 76.19% for 0 to 32 | only the first 33 upgrades |
| Coin Supercharger | +116.7% at level 100 with World 7 reached | +16.67% while standing in World 1 | counts the world you stand in |
| PETTING THE RIFT | +500% Shiny Mob Chance (level 100, Rift 50) | +0% Shiny Mob Chance; +500% New Pet chance | raises another chance |
| SEVERAPURPLE | 2.08x for the 5th purple bubble (level 100) | 1x for the 5th; the 7th gets the 2.08x | 7th bubble instead of the 5th |
| Doublethink Memory | 99% chance of a second use at level 99 | 0% (always one use); 100% at level 100 | never rolled |
| Stone Drops II | +300% Tempest Ring drop chance at level 100 | +0% Tempest Ring drop chance; +300% Tempest stone drop chance at level 100 | raises another drop |
| Litterfish Card | +35% (card level 7) | +105% | the card is counted twice |
| Classy Discoveries | 1.89x with 64 discoveries | 6.63x | 1.03 where the text says 1.01 |
| WORSHIP 200 | +10% | +0% without the talent Smart Efficiency; +200% where the talent is worth 20 | nothing without a talent |

## One cause, many bonuses

### Sailing speed (14, high)

**What they say.** Each gives +X% Sailing Speed.

**What the code gives.** The game adds these bonuses into sums and divides each sum by 125 instead of 100 before it multiplies the boat's speed. Every 1% shown is worth 0.8% of the boat's base speed, at every level.

| Bonus | Where | Shown | Applied |
| --- | --- | --- | --- |
| BOATY BUBBLE | World 2/Alchemy/Alchemy Bubbles | +135% | +108% |
| OJ JOOCE | World 2/Alchemy/Alchemy Bubbles | +26% | +20.8% |
| Crawler Card | Cards | +28% | +22.4% |
| Kattlekruk Card | Cards | +42% | +33.6% |
| Popped Corn | World 4/Cooking/Meals | +100% | +80% |
| Bagur | World 5/Divinity | +500% | +400% |
| Purrmep | World 5/Divinity | +50% | +40% |
| Sailboat Stamp | Items | +100% | +80% |
| MSA now gives +{% bonus Sailing Speed | World 5/Gaming | +100% | +80% |
| SAILING 200 | World 4/Rift/Skill Mastery | +15% | +13.6% |
| 10 AD Tablet | World 5/Sailing/Artifacts | +200% | +160% |
| C. Shanti Minor | World 1/Star Signs | +20% | +16% |
| Boat | World 1/Statues | +100% | +80% |
| Speedy Sailing | Account/Upgrade Vault | +100% | +80% |

```
wrong: (1 + (…the Sailing Speed bonuses…) / 125)
right: (1 + (…the Sailing Speed bonuses…) / 100)
```

The Rift mastery "+15% BOAT SAILING SPEED" also types 17 for its 15: `17 * RiftStuff("RiftSkillBonus,12", 1)` should be `15 * …`.

### All skill EXP (12, high)

**What they say.** Each gives +X% EXP to all skills.

**What the code gives.** The game keeps one shared total of these bonuses, and only some skills add it to their EXP. Mining, Smithing, Choppin, Alchemy, Fishing, Catching, Trapping, Worship and Cooking get it in full. Spelunking divides it by 10 first, so +15% is worth +1.5% there. The other ten get nothing from it: Construction, Breeding, Laboratory, Sailing, Divinity, Gaming, Farming, Sneaking, Summoning and Research. Read in the game's code.

| Bonus | Where | Text |
| --- | --- | --- |
| Cob Enjoyer | Account/Achievements | {15% All Skill EXP |
| Long Live Bagur | Account/Achievements | {10% All Skill EXP |
| Supernatural Gamer | Account/Achievements | {10% All Skill EXP |
| Spring Splendor Card | Cards | +{% All Skill EXP (Passive) |
| Bloque | Account/Pets | +20% All Skill EXP |
| CHIZOAR_SET | Items/Equipment Sets | +{% All Skill EXP Gain |
| Motherlode Trickledown | World 5/The Caverns | +15% All Skill Efficiency, and +10% All Skill EXP gain per Motherlode Layer you've destroyed! |
| Trench Trickledown | World 5/The Caverns | +15% All Skill Efficiency, and +10% All Skill EXP gain per Bottomless Trench Depth you've cast down to! |
| Golden Ham | Items | Increases Skill EXP earned from all skills by [%. |
| Myriad Crate | World 2/Post Office | % All Skills exp |
| MINING 400 | World 4/Rift/Skill Mastery | +10% ALL SKILL EXP |
| MINING 1000 | World 4/Rift/Skill Mastery | +25% ALL SKILL EXP |

```
wrong: Spelunking:                  (1 + SkillStats("AllSkillxpz") / 10 / 100)
       Gaming, one of the ten:      GuildBonuses(14) + Summoning("VaultUpgBonus", 69, 0)
right: Spelunking:                  (1 + SkillStats("AllSkillxpz") / 100)
       Gaming, and the other nine:  GuildBonuses(14) + Summoning("VaultUpgBonus", 69, 0) + SkillStats("AllSkillxpz")
```

The game may mean the later skills to be left out; then the texts need the exception.

### The Compass "Sale" upgrades (16, medium)

**What they say.** Each gives +X% reduction in cost for one Moon upgrade or the Pristine Collector.

**What the code gives.** The game adds up the sales for that upgrade and divides its cost by 1 plus the sum over 100. At +100% the text promises a free upgrade and the cost is halved; at +300% it is a quarter. Every further percent takes off less.

| Bonus | Shown | Applied |
| --- | --- | --- |
| Experience Sale I | -100% | -50% |
| Experience Sale II | 100% off at level 10 | 50% off at level 10 |
| Experience Sale III | 105% off at level 7 | 51.2% off at level 7 |
| Experience Sale IV | 100% off at level 5 | 50% off at level 5 |
| Experience Sale V | 100% off at level 4 | 50% off at level 4 |
| Printer Sale I | 100% off at level 20 | 50% off at level 20 |
| Printer Sale II | 100% off at level 10 | 50% off at level 10 |
| Pristine Sale I | 100% off at level 20 | 50% off at level 20 |
| Pristine Sale II | 100% off at level 10 | 50% off at level 10 |
| Sneaky Sale I | 100% off at level 20 | 50% off at level 20 |
| Sneaky Sale II | 100% off at level 10 | 50% off at level 10 |
| Sneaky Sale III | 100% off at level 5 | 50% off at level 5 |
| Snoozer Sale I | 100% off at level 20 | 50% off at level 20 |
| Snoozer Sale II | 100% off at level 10 | 50% off at level 10 |
| Snoozer Sale III | 105% off at level 7 | 51.2% off at level 7 |
| Snoozer Sale IV | 100% off at level 5 | 50% off at level 5 |

```
wrong: cost * (1 / max(1, WWzCostRed))          WWzCostRed = 1 + (…the sales…) / 100
right: cost * max(0, 2 - max(1, WWzCostRed))
```

A plain subtraction makes the upgrades free at 100%, so the better fix is probably the text: "{% cheaper" with the true figure, as the Vault's Major Discount shows it.

## By system

### World 1/Bribes (5)

#### Fishermaster

**What it says.** The bribe Fishermaster says +15% Fishing Efficiency (beside +25% Fishing EXP, which is not disputed here).

**What the code gives.** One factor of Fishing Efficiency is 1 plus a part that grows with the character's Strength. The code adds the 15% to a sum of percentages that raises only that Strength part, not the whole. At 1000 Strength, Fishing level 50 and a fishing stamp that gives 1% for each Fishing level, the total goes from 5953 to 6521, which is +9.5%. The gain is smaller with less Strength and close to nothing for a character with hardly any; it never reaches 15%.

Shown: +15% Fishing Efficiency. Applied: +9.5% (at 1000 Strength, Fishing level 50). Confidence: high.

```
wrong: (1 + pow(TotalStats("STR") / 100, 0.35) * (1 + (Talent(1, 142 = SKILL STRENGTHEN) + (…) + 15 * GetBribeBonus("29" = Fishermaster) + StampBonus("FishEffPerLv") * save.Lv0[4]) / 100))
right: (1 + pow(TotalStats("STR") / 100, 0.35) * (1 + (Talent(1, 142 = SKILL STRENGTHEN) + (…) + StampBonus("FishEffPerLv") * save.Lv0[4]) / 100)) * (1 + 15 * GetBribeBonus("29" = Fishermaster) / 100)
```

#### Insider Trading

**What it says.** The bribe Insider Trading says all stamps cost 5% less coins to upgrade.

**What the code gives.** The amount the game stores for this bribe is 8, and the stamp cost is multiplied by 1 less 8%. A stamp that would cost 1,000 coins costs 920 and not 950. This holds for every stamp once the bribe is bought. The player gets a larger discount than the text says.

Shown: 5% less. Applied: 8% less. Confidence: high.

```
wrong: (1 - GetBribeBonus("0" = Insider Trading) / 100)   (with the bribe's amount 8)
right: the same line with the bribe's amount set to 5
```

#### Five Aces in the Deck

**What it says.** The bribe Five Aces in the Deck says the card drop rate is boosted by 1.20x for all areas of the game. It is bought once and has no levels.

**What the code gives.** The game adds the bribe's 20 to a sum of the other card drop bonuses, divides that sum by 100 and adds it to a base of 1.2. With no other card drop bonus the card drop multiplier goes from 1.2 to 1.4, which is 1.17x. With another 100% card drop bonus it goes from 2.2 to 2.4, which is only 1.09x. The more card drop bonuses a player has, the less the bribe is worth.

Shown: 1.20x. Applied: 1.09x with 100% of other card drop bonuses (2.2 to 2.4); 1.17x with none (1.2 to 1.4). Confidence: medium.

```
wrong: return 1.2 + (…8 other terms… + GetBribeBonus("10" = Five Aces in the Deck)) / 100 * (1 + Talent(1, 628 = CARDIOVASCULAR!) / 100)
right: return (1 + GetBribeBonus("10" = Five Aces in the Deck) / 100) * (1.2 + (…8 other terms…) / 100 * (1 + Talent(1, 628 = CARDIOVASCULAR!) / 100))
```

#### Forge Cap Smuggling

**What it says.** The bribe Forge Cap Smuggling says it boosts Forge Capacity by 1.30x. It is bought once and has no levels.

**What the code gives.** The game adds the bribe's 30 to the percentage of a vault upgrade that also raises forge capacity, and applies the two as one multiplier. Without that vault upgrade the bribe gives the full 1.30x. With the vault upgrade at 100%, capacity goes from 2.00 to 2.30 times the rest, which is 1.15x. The 100% is an example value: how high that vault upgrade can go is not in the evidence.

Shown: 1.30x. Applied: 1.15x with the vault upgrade at 100% (40 to 46 capacity). Confidence: medium.

```
wrong: (1 + (GetBribeBonus("35" = Forge Cap Smuggling) + Summoning("VaultUpgBonus", 26, 0)) / 100)
right: (1 + GetBribeBonus("35" = Forge Cap Smuggling) / 100) * (1 + Summoning("VaultUpgBonus", 26, 0) / 100)
```

#### Loot Table Tampering

**What it says.** The bribe Loot Table Tampering says all items from Random Event Bosses are 1.20x more likely to drop than before. It is bought once and has no levels.

**What the code gives.** The game works out a loot multiplier from the number of players at the boss, and the bribe adds a flat 0.20 to it. For one player the multiplier goes from 1.00 to 1.20, which is the stated 1.20x. For ten players it goes from 1.50 to 1.70, which is 1.13x. Another account bonus is added to the same number, 0.05 for each point of it, and lowers the bribe's share further.

Shown: 1.20x. Applied: 1.13x with ten players (1.50 to 1.70); 1.20x alone. Confidence: medium.

```
wrong: floor(100 * pow(max(1, i), 0.177) + (5 * save.OptionsListAccount[166] + GetBribeBonus("39" = Loot Table Tampering))) / 100
right: floor((100 * pow(max(1, i), 0.177) + 5 * save.OptionsListAccount[166]) * (1 + GetBribeBonus("39" = Loot Table Tampering) / 100)) / 100
```

### World 1/Dungeons/Passive Stats (1)

#### Class Exp

**What it says.** The dungeon passive Class Exp, bought with Flurbos, says it gives +{% Class Exp. At level 100 that is +22.5%. It names no other effect.

**What the code gives.** The game adds the passive's percentage to the sum of class EXP bonuses, as stated. It also adds the same percentage to the sum of bonuses for the EXP of all skills, so at level 100 it gives +22.5 points there as well. A separate passive in the same shop, Skilling Exp, is the one that says it does that. The player gets more than is written, not less.

Shown: +22.5% class EXP at level 100, and nothing about skill EXP. Applied: +22.5% class EXP and also +22.5% in the skill EXP sum at level 100. Confidence: medium.

```
wrong: prayersReal(2, 0) + prayersReal(17, 0) - prayersReal(1, 1) - prayersReal(9, 1) + (…6 other terms… + FlurboShop(2 = Deluxe Keychain))
right: prayersReal(2, 0) + prayersReal(17, 0) - prayersReal(1, 1) - prayersReal(9, 1) + (…6 other terms…)
```

### World 1/Dungeons/RNG Items (2)

#### Armadillo

**What it says.** The item says +{ base damage for every 10 Max HP you have: 3 at level 1 and 3.4 at level 5. It names no limit. With 200 Max HP at level 5 that is 20 times 3.4, or +68 base damage.

**What the code gives.** The code counts Max HP only up to 150, so at most 15 steps of 10 HP are paid. At level 5 the bonus never goes above 51 base damage (15 times 3.4), however much Max HP the player has. It is right up to 150 HP and falls short above that. How much Max HP a player can reach in the dungeon is not shown by the evidence.

Shown: +68 base damage (level 5, 200 Max HP). Applied: +51 base damage (level 5, 200 Max HP). Confidence: high.

```
wrong: floor(min(DungeonStat("HP"), 150) / 10) * cache.DNSM.DungeonStats.hpDmgArma
right: floor(DungeonStat("HP") / 10) * cache.DNSM.DungeonStats.hpDmgArma
```

#### Muscle Memory

**What it says.** The item says each skilling action raises damage by +{% (0.5% at level 1), up to +50%. At level 1 the limit should be reached after 100 actions.

**What the code gives.** The code multiplies the percentage by the number of skilling actions and stops at 100%, not at 50%. At level 1 a player has +50% after 100 actions, as the text says, but keeps gaining until 200 actions, where the bonus is +100%. The player gets up to twice the stated limit.

Shown: +50% (200 actions, level 1). Applied: +100% (200 actions, level 1). Confidence: high.

```
wrong: min(100, cache.DNSM.DungeonStats.skillingDmg * cache.DNSM.skillingDmgVAL)
right: min(50, cache.DNSM.DungeonStats.skillingDmg * cache.DNSM.skillingDmgVAL)
```

### World 1/Ore Muncher (1)

#### Toasted Lunarite Dumplings

**What it says.** The Toasted Lunarite Dumplings food says each Ore Muncher Rank reduces that muncher's feed cost by a percentage. The percentage is 1 plus 1 for each level of this food, so with the food at level 2 it reads 3% for each rank, or 150% at 50 ranks.

**What the code gives.** The code multiplies the rank by the percentage and divides the cost by 1 + that total/100. With the food at level 2, 10 ranks should take off 30% and take off 23.1%. At 50 ranks the total is 150, so the cost is divided by 2.5 and falls by 60%. The more ranks a muncher has, the less each further rank takes off. The highest food level and rank a player can reach are not in the evidence, so level 2 and 50 ranks are examples.

Shown: 150% less (3% for each of 50 ranks). Applied: 60% less (cost x 0.4). Confidence: medium.

```
wrong: 1 / (1 + save.Research[19][round(2 * t)] * OreMunch("CostReduxPerRank", t, 0) / 100)
right: max(0, 1 - save.Research[19][round(2 * t)] * OreMunch("CostReduxPerRank", t, 0) / 100)
```

### World 1/Star Signs (2)

#### Gum Drop

**What it says.** The Gum Drop star sign says +15% to get a Time Candy when claiming 8 or more hours of AFK gains.

**What the code gives.** The code adds 20, not 15, to the chance of a Time Candy. When the player claims AFK gains of at least 7.9 hours, the game draws a number from 0 to 100 and gives the candy if it is below that chance. A player with this sign alone therefore gets a candy on 20% of such claims, more than the text says.

Shown: 15%. Applied: 20%. Confidence: high; read in the game's code.

```
wrong: cache.DNSM.StarSigns.TimeCandy = 20 + cache.DNSM.StarSigns.TimeCandy
right: cache.DNSM.StarSigns.TimeCandy = 15 + cache.DNSM.StarSigns.TimeCandy
```

#### Trapezoidburg

**What it says.** The Trapezoidburg star sign says +20% Critters per trap.

**What the code gives.** The code adds 2 plain critters to the base number a trap gives, before the multipliers. That base starts at 10, so a player with no other base bonus does get 12 instead of 10, which is 20%. Seven other terms, among them a vial, a Post Office box and shiny pets, are part of the same base. Once they bring it to 30 (an example figure), the sign takes it from 30 to 32, which is 6.7%, and the share shrinks further as the base grows.

Shown: +20% (30 to 36). Applied: +6.7% (30 to 32) with a base of 30; +20% only at the bare base of 10. Confidence: high; read in the game's code.

```
wrong: return floor(…7 other terms… + cache.DNSM.StarSigns.pctCritter)
right: return floor((…7 other terms…) * (1 + cache.DNSM.StarSigns.pctCritter / 100)) (with the sign setting 20 instead of 2)
```

### World 2/Alchemy/Alchemy Bubbles (16)

#### ALL FOR KILL

**What it says.** The bubble ALL FOR KILL says attack talents give a percentage higher bonus to Offline Gains. The figure climbs towards 40% and shows 26.7% at level 200 and 36.4% at level 1000.

**What the code gives.** The code uses the bubble's figure up to 25 and ignores the rest. The figure reaches 25% at about level 167, and every level after that adds nothing. The run was made for the offline damage of attack talents, with no other bonus set. The evidence does not give a highest bubble level, so level 1000 is an example.

Shown: +36.4% at level 1000. Applied: +25%. Confidence: high.

```
wrong: min(cache.DNSM.AlchBubbles.AttackAfk, 25)
right: cache.DNSM.AlchBubbles.AttackAfk
```

#### COOKIN ROADKILL

**What it says.** The bubble COOKIN ROADKILL says Cranium Cooking lasts a percentage longer. The figure climbs towards 120% and shows 80% at level 140 and 112.1% at level 1000.

**What the code gives.** When Cranium Cooking is cast, the code lengthens it by the bubble's figure, but by 75% at most. The figure reaches 75% at about level 117, and later levels make the talent last no longer. The progress per kill and the Alchemy EXP named in the same text do use the full figure. The evidence does not give a highest bubble level, so level 1000 is an example.

Shown: 112.1% longer at level 1000. Applied: 75% longer. Confidence: high.

```
wrong: (1 + min(cache.DNSM.AlchBubbles.AlchemyACTIVE, 75) / 100)
right: (1 + cache.DNSM.AlchBubbles.AlchemyACTIVE / 100)
```

#### GOSPEL LEADER

**What it says.** The bubble GOSPEL LEADER says it gives +{% Max Charge per 10 Worship levels. With a bubble figure of 30 and Worship level 100, that reads as 10 times +30%, so +300% Max Charge.

**What the code gives.** The code multiplies the bubble's figure by the number of full 10 Worship levels and adds the result as plain charge points, like the Worship stamp does. With a figure of 30 and Worship level 100 it adds 300 charge, whatever the Max Charge was. A player with 500 Max Charge from elsewhere gets 800, while +300% would give 2000. It pays less than the text when the rest of the Max Charge is over 100, and more when it is under 100.

Shown: 2000 Max Charge (500 with +300%). Applied: 800 Max Charge (500 + 300). Confidence: high.

```
wrong: (StampBonus("WorshipMax") + cache.DNSM.AlchBubbles.maxCharge * floor(save.Lv0[9] / 10))
right: StampBonus("WorshipMax"), with the whole sum inside max(50, …) multiplied by (1 + cache.DNSM.AlchBubbles.maxCharge * floor(save.Lv0[9] / 10) / 100)
```

#### MAGE IS BEST

**What it says.** MAGE IS BEST says that all purple passive bubbles, the smaller sized ones, give {x more to mage-based characters. At bubble level 100 that is 2.33x.

**What the code gives.** The code goes through the purple cauldron's bubbles by number, starting at 0, and applies the multiplier only to numbers below 30. Bubbles from the 31st on keep their plain value, 1x. Tachyon Bubble (+{% Extra Tachyons) is one of these: the reader places it at number 32, and the game reads it under the name M13, which has no ACTIVE mark, the mark the code uses for bubbles that must be equipped. The first 30 are not affected by this limit, apart from number 16, which the code also skips.

Shown: 2.33x for Tachyon Bubble (+{% Extra Tachyons) (level 100). Applied: 1x for Tachyon Bubble (+{% Extra Tachyons). Confidence: high.

```
wrong: if save.CharacterClass > 6 and G != 16 and G < 30:
right: if save.CharacterClass > 6 and G != 16:
```

#### SEVERAPURPLE

**What it says.** SEVERAPURPLE says the 1st, 3rd, 5th, 13th and 15th purple bubbles give {x higher bonus than displayed. At bubble level 100 that is 2.08x.

**What the code gives.** The code names the purple bubbles 0, 2, 6, 12 and 14. It counts from 0, so these are the 1st, 3rd, 7th, 13th and 15th. The 5th bubble, which the text names, gets nothing, and the 7th, which the text does not name, gets the multiplier instead. The other four are as the text says.

Shown: 2.08x for the 5th purple bubble (level 100). Applied: 1x for the 5th; the 7th gets the 2.08x. Confidence: high.

```
wrong: index8 != 0 and index8 != 2 and index8 != 6 and index8 != 12 and index8 != 14
right: index8 != 0 and index8 != 2 and index8 != 4 and index8 != 12 and index8 != 14
```

#### PETTING THE RIFT

**What it says.** PETTING THE RIFT promises +{% Shiny Mob Chance for every Rift level reached. At bubble level 100 that is 10% per Rift level, so +500% at Rift level 50.

**What the code gives.** The code uses the bubble in the chance to get a new pet when breeding, and nowhere else in the evidence. There it adds the bubble's value times the Rift level, together with a vial's new pet bonus. At bubble level 100 and Rift level 50 the new pet chance is 6 times as high, and the shiny chance does not change. The name the game gives the bubble, NewPetRift, also points to new pets, so the text may be what is wrong and not the code.

Shown: +500% Shiny Mob Chance (level 100, Rift 50). Applied: +0% Shiny Mob Chance; +500% New Pet chance. Confidence: high; read in the game's code.

```
wrong: (1 + (cache.DNSM.AlchVials.NewPet + cache.DNSM.AlchBubbles.NewPetRift * save.Rift[0]) / 100)
right: (1 + cache.DNSM.AlchVials.NewPet / 100)   (and the shiny chance multiplied by (1 + cache.DNSM.AlchBubbles.NewPetRift * save.Rift[0] / 100); its code is not in the evidence). Or the text: '+{% New Pet Chance for every new Rift level'
```

#### PROWESESSARY

**What it says.** The bubble PROWESESSARY says the Prowess Bonus of every skill is multiplied by {. With a bubble figure of 2, the Prowess Bonus should double.

**What the code gives.** The code takes the bubble's figure minus 1, divides it by 10 and adds that to the Prowess Bonus. This added part, together with the star sign and meal prowess, can never pass 0.1. For example, a Catching Prowess Bonus of 0.05 from cards or the like should become 0.10 at a bubble figure of 2, but becomes 0.15. Any bubble figure above 2 adds nothing more, and a player whose star signs and meals already give 0.1 gets nothing from the bubble.

Shown: 0.10 (0.05 multiplied by 2). Applied: 0.15 (0.05 + 0.10). Confidence: high.

```
wrong: cache.DNSM.ProwessALL = max(0, min(0.1, (cache.DNSM.AlchBubbles.ProwessMulti - 1) / 10 + (0.001 * cache.DNSM.StarSigns.SkillProw + 0.0005 * MealBonus("Sprow"))))
right: cache.DNSM.ProwessALL = max(0, min(0.1, 0.001 * cache.DNSM.StarSigns.SkillProw + 0.0005 * MealBonus("Sprow"))), and each skill's returned prowess multiplied by max(1, cache.DNSM.AlchBubbles.ProwessMulti)
```

#### WARRIORS RULE

**What it says.** WARRIORS RULE says that all orange passive bubbles, the smaller sized ones, give {x more to warrior-based characters. At bubble level 100 that is 2.33x.

**What the code gives.** The code goes through the orange cauldron's bubbles by number, starting at 0, and applies the multiplier only to numbers below 30. Bubbles from the 31st on keep their plain value, 1x. Royal Riches (+{% Resource Collection Rate) is one of these: the reader places it at number 33, and the game reads it under the name W14, which has no ACTIVE mark, the mark the code uses for bubbles that must be equipped. The first 30 are not affected by this limit, apart from number 16, which the code also skips.

Shown: 2.33x for Royal Riches (+{% Resource Collection Rate) (level 100). Applied: 1x for Royal Riches (+{% Resource Collection Rate). Confidence: high; read in the game's code.

```
wrong: if save.CharacterClass > 6 and G != 16 and G < 30:
right: if save.CharacterClass > 6 and G != 16:
```

#### ARCHER OR BUST

**What it says.** ARCHER OR BUST says that all green passive bubbles, the smaller sized ones, give {x more to archer-based characters. At bubble level 100 that is 2.33x.

**What the code gives.** The code goes through the green cauldron's bubbles by number, starting at 0, and applies the multiplier only to numbers below 30. Bubbles from the 31st on keep their plain value, 1x. Dust Bubble (+{% Extra Dust) is one of these: the reader places it at number 32, and the game reads it under the name A13, which has no ACTIVE mark, the mark the code uses for bubbles that must be equipped. The first 30 are not affected by this limit, apart from number 16, which the code also skips.

Shown: 2.33x for Dust Bubble (+{% Extra Dust) (level 100). Applied: 1x for Dust Bubble (+{% Extra Dust). Confidence: high.

```
wrong: if save.CharacterClass > 6 and G != 16 and G < 30:
right: if save.CharacterClass > 6 and G != 16:
```

#### THUMB POW

**What it says.** The vial THUMB POW says that converting Skill EXP with the EXP CONVERTER star talent gives {% more Class EXP than usual. At a vial figure of 13 that is 1.13x the usual Class EXP.

**What the code gives.** The code adds the vial's figure to the conversion percentage of the talent, instead of raising the converted Class EXP by it. For example, when the talent converts 50%, a vial figure of 13 makes it 63%, which is 1.26x the usual Class EXP and not 1.13x. The player gets more than the text says while the talent gives under 100, and less when it gives over 100. The 50 is an example talent value; the evidence does not show the talent's range.

Shown: 1.13x Class EXP at a vial figure of 13. Applied: 1.26x Class EXP (with a talent value of 50). Confidence: high.

```
wrong: (Talent(1, 626 = EXP CONVERTER) + cache.DNSM.AlchVials.ClassEXPconvert)
right: Talent(1, 626 = EXP CONVERTER) * (1 + cache.DNSM.AlchVials.ClassEXPconvert / 100)
```

#### BREWSTACHIO

**What it says.** The bubble BREWSTACHIO says it gives +{% Brew Speed and that this is a multiplicative bonus. At bubble level 500 its text shows +41.67%, which as a multiplier would be 1.417x.

**What the code gives.** The code adds the bubble's percentage to three other brew speed percentages and turns the total into one factor. The bubble is therefore a multiplier of its own only while the other three are all 0. For example, if those three give 100% together, the factor goes from 2 to 2.4167, which is 1.208x instead of 1.417x. The 100% is an example: the evidence does not name the three others or show their size.

Shown: 1.417x (+41.67% at bubble level 500). Applied: 1.208x (with 100% from the three other bonuses). Confidence: medium.

```
wrong: (1 + (…3 other terms… + cache.DNSM.AlchBubbles.BrewSpd) / 100)
right: (1 + (…3 other terms…) / 100) * (1 + cache.DNSM.AlchBubbles.BrewSpd / 100)
```

#### ATOM SPLIT

**What it says.** The bubble says all atom upgrades cost {% fewer particles. Its figure rises with level towards a limit of 14%.

**What the code gives.** The game adds the bubble's figure to eight other atom cost bonuses and divides the cost by 1 plus that sum over 100. At the 14% limit, with no other bonus, the cost is divided by 1.14, which makes it 12.3% lower and not 14% lower. Every other bonus in the sum makes the bubble's own share smaller still. The limit is approached and never quite reached.

Shown: -14%. Applied: -12.28%. Confidence: medium.

```
wrong: 1 / (1 + (…5 other terms… + cache.DNSM.AlchBubbles.Y5) / 100)
right: max(0, 1 - (…5 other terms… + cache.DNSM.AlchBubbles.Y5) / 100)
```

#### LO COST MO JADE

**What it says.** The bubble says the jade cost of Currency Conduit scales {% slower, meaning the cost should climb more gently with each level. Its figure rises towards a limit of 99%.

**What the code gives.** The game leaves the growth per level alone and divides the whole cost by 1 plus the bubble's figure over 100. At the 99% limit the cost is divided by 1.99, so every level costs 49.7% less, whether it is level 10 or level 50. The cost still climbs exactly as fast from one level to the next: from level 10 to level 50 it grows about 45 times with the bubble and without it. The limit is approached and never quite reached.

Shown: scales 99% slower. Applied: scales 0% slower; the whole cost is 49.7% lower. Confidence: medium.

```
wrong: (1 / (1 + cache.DNSM.AlchBubbles.Y10 / 100)) * NinjaUpg_entry * pow(NinjaUpg_entry2, Ninja_entry)
right: NinjaUpg_entry * pow(1 + (NinjaUpg_entry2 - 1) * (1 - cache.DNSM.AlchBubbles.Y10 / 100), Ninja_entry)
```

#### CHOCO MILKSHAKE

**What it says.** The vial says kitchen upgrades cost {% less. Its figure follows a curve towards 50% and is 32.5% at level 13.

**What the code gives.** The game adds the vial's figure to the Garlic Glove sigil's and divides the kitchen upgrade cost by 1 plus that sum over 100. At level 13 with no sigil the cost is divided by 1.325, which makes it 24.5% lower and not 32.5% lower. With the sigil active the vial's own share is smaller still, because both sit in one sum.

Shown: -32.5%. Applied: -24.5%. Confidence: medium.

```
wrong: 1 + 1 / ((1 + (cache.DNSM.AlchVials.Kcosts + Labb("SigilBonus", "Blank", 18, 0)) / 100) * (…)
right: 1 + max(0, 1 - (cache.DNSM.AlchVials.Kcosts + Labb("SigilBonus", "Blank", 18, 0)) / 100) / ((…)
```

#### DONUT DRINK

**What it says.** The vial DONUT DRINK says its chance to breed a new pet is multiplicative, and that +5% changes a 1 in 100 chance into 1 in 95. That is a multiplier of 1.05x.

**What the code gives.** The code adds the vial's percentage to the new pet bubble's percentage times the player's rift level, and turns the total into one factor. The text is right only for a player without that bubble bonus. For example, when the bubble and the rift together give 100%, +5% from the vial moves the factor from 2.00 to 2.05, which is 1.025x: 1 in 100 becomes about 1 in 97.6. The 100% is an example; the higher the bubble or the rift, the less the vial adds.

Shown: 1.05x (1 in 100 becomes 1 in 95). Applied: 1.025x (1 in 100 becomes about 1 in 97.6, with 100% from the bubble and rift). Confidence: medium.

```
wrong: (1 + (cache.DNSM.AlchVials.NewPet + cache.DNSM.AlchBubbles.NewPetRift * save.Rift[0]) / 100)
right: (1 + cache.DNSM.AlchVials.NewPet / 100) * (1 + cache.DNSM.AlchBubbles.NewPetRift * save.Rift[0] / 100)
```

#### FUR REFRESHER

**What it says.** The vial FUR REFRESHER says its Shiny Critter chance is a multiplier: +1% from this vial means 1.01x, so a 5% chance becomes 5.05%.

**What the code gives.** The code adds this vial's percentage to the percentage of the second shiny chance vial and turns the total into one factor. The text is right only while the second vial gives nothing. For example, if the second vial gives 50%, +1% from this one moves the factor from 1.50 to 1.51, which is 1.0067x: a 5% chance becomes 5.033%. With +26% from this vial the player gets 1.173x instead of 1.26x. The 50% is an example, since the evidence does not show the second vial's figure.

Shown: 1.26x at a vial figure of +26%. Applied: 1.173x (with 50% from the second vial). Confidence: medium.

```
wrong: (1 + (cache.DNSM.AlchVials.Shiny1 + cache.DNSM.AlchVials.Shiny2) / 100)
right: (1 + cache.DNSM.AlchVials.Shiny1 / 100) * (1 + cache.DNSM.AlchVials.Shiny2 / 100)
```

### World 2/Alchemy/Sigils (3)

#### PLUNGING SWORD

**What it says.** The sigil PLUNGING SWORD says it boosts base damage by +10000 at its last level.

**What the code gives.** The code adds 10000 to the total base damage, then shrinks that total: only the part over 4000 is kept, raised to the power 0.91, and a total still over 15000 has its excess raised to the power 0.84. For a player with 222 base damage from elsewhere, +10000 raises the total to about 6835, a gain of about 6613. A player whose other sources already add up to 30000 gains only about 1400. The shrinking applies to base damage from every source, not only this sigil, and the evidence does not show whether the game mentions it anywhere. Bonuses that raise the sigil itself are left out here.

Shown: +10000 base damage at the last level. Applied: +6613 base damage (with 222 from other sources). Confidence: high.

```
wrong: cache.DNSM.DamageDealtLIST[0] = 4000 + max(pow(cache.DNSM.DamageDealtLIST[0] - 4000, 0.91), 0)
right: cache.DNSM.DamageDealtLIST[0] = 4000 + max(pow(cache.DNSM.DamageDealtLIST[0] - Labb("SigilBonus", "Blank", 4, 0) - 4000, 0.91), 0), with Labb("SigilBonus", "Blank", 4, 0) added after both reductions
```

#### ENVELOPE PILE

**What it says.** The sigil says it lowers the cost of upgrading stamp max levels by {%. The figure is 75% at its last tier.

**What the code gives.** The game divides the cost of raising a stamp's max level by 1 plus the sigil's figure over 100. At the last tier the cost is divided by 1.75, so it is 42.9% lower and not 75% lower: a cost of 100 becomes 57.1 where the text promises 25. The game's sigil rule can raise this figure further through an artifact and another bonus, which changes the number but not the way it is divided.

Shown: -75%. Applied: -42.9%. Confidence: medium.

```
wrong: (1 / (1 + Labb("SigilBonus", "Blank", 6, 0) / 100))
right: max(0, 1 - Labb("SigilBonus", "Blank", 6, 0) / 100)
```

#### GARLIC GLOVE

**What it says.** The sigil says it lowers the cost of all kitchen upgrades by {%. The figure is 95% at its last tier.

**What the code gives.** The game adds the sigil's figure to the Choco Milkshake vial's and divides the kitchen upgrade cost by 1 plus that sum over 100. At the last tier with no vial the cost is divided by 1.95, so it is 48.7% lower and not 95% lower. With the vial active the sigil's own share is smaller still. The game's sigil rule can raise this figure further through an artifact and another bonus, which changes the number but not the way it is divided.

Shown: -95%. Applied: -48.7%. Confidence: medium.

```
wrong: 1 + 1 / ((1 + (cache.DNSM.AlchVials.Kcosts + Labb("SigilBonus", "Blank", 18, 0)) / 100) * (…)
right: 1 + max(0, 1 - (cache.DNSM.AlchVials.Kcosts + Labb("SigilBonus", "Blank", 18, 0)) / 100) / ((…)
```

### World 2/Island Expeditions (3)

#### 1.25x Dungeon Credits and Flurbos gained

**What it says.** The second Fractal Isle reward says 1.25x Dungeon Credits and Flurbos gained. It is unlocked once, at 200 hours, and has no levels.

**What the code gives.** The game adds 25% to the sum of the card bonus for Flurbos and the other bonuses beside it, and does the same in the sum for Dungeon Credits. With none of the others it gives the full 1.25x. With 100% from cards the Flurbo multiplier goes from 2.50 to 2.8125 and the Credit multiplier from 6.4 to 7.2, which is 1.125x each. The 100% is an example value.

Shown: 1.25x. Applied: 1.125x where cards already give 100% (2.5 to 2.8125). Confidence: medium.

```
wrong: (1 + (25 * RandomEvent("FractalIslandBonus", 1, 999) + CardBonus(67 = +{% Dungeon Flurbos)) / 100 + floor(…))
right: (1 + 0.25 * RandomEvent("FractalIslandBonus", 1, 999)) * (1 + CardBonus(67 = +{% Dungeon Flurbos) / 100 + floor(…))
```

#### -30% Kitchen Upgrade Costs

**What it says.** The Fractal Island bonus for 750 hours says -30% Kitchen Upgrade Costs, so a price of 100 should become 70.

**What the code gives.** The game divides the kitchen upgrade price by 1.30 instead of multiplying it by 0.70. A price of 100 becomes 76.9, so the player gets about 23.1% off instead of 30%. Other kitchen price bonuses divide separately, so they do not change this bonus's own share. The code also adds a flat 1 spice to every price, which no bonus lowers, so on the very smallest prices the saving is a little less again.

Shown: 30% off. Applied: 23.1% off. Confidence: medium.

```
wrong: 1 / ((…) * (1 + 30 * RandomEvent("FractalIslandBonus", 2, 999) / 100) * …)
right: (1 - 30 * RandomEvent("FractalIslandBonus", 2, 999) / 100) / ((…) * …)
```

#### 1.20x Chance to find Sailing Artifacts

**What it says.** The fourth Fractal Isle reward says 1.20x Chance to find Sailing Artifacts. It is unlocked once, at 2,500 hours, and has no levels.

**What the code gives.** The game adds 20% to a sum of twelve other artifact chance bonuses and applies the sum as one multiplier. With none of the others it gives the full 1.20x. Where the others already give 100%, the multiplier goes from 2.0 to 2.2, which is 1.10x. The more artifact chance a player has in that sum, the less the reward adds.

Shown: 1.20x. Applied: 1.10x where the other bonuses in the sum give 100% (2.0 to 2.2). Confidence: medium.

```
wrong: (1 + (…3 other terms… + (20 * RandomEvent("FractalIslandBonus", 3, 999) + (…))) / 100)
right: (1 + 0.2 * RandomEvent("FractalIslandBonus", 3, 999)) * (1 + (…3 other terms… + (…)) / 100)
```

### World 2/Killroy/Skull Shop (1)

#### Permanently boosts something... Current bonus is {x

**What it says.** The last offer of the Killroy Skull Shop says it permanently boosts something, and shows the current bonus as a multiplier. After 100 purchases it shows 1.67x, after 1000 purchases 2.67x, and it comes close to 3x.

**What the code gives.** The game works the multiplier out and prints it in the shop, and the evidence holds no other use of it. No stat, drop or gain is multiplied by it, so the player pays skulls for a number that changes nothing, the same as 1x. The text does not name what should be boosted, so the intended effect is not known.

Shown: 2.67x after 1,000 purchases. Applied: 1x, no effect. Confidence: high; read in the game's code.

```
wrong: this._DummyText2 = StringTools.replace(this._DummyText2, "{", str(ceil(100 * RandomEvent("KillroyBonuses", 7, 0)) / 100))
right: a factor * RandomEvent("KillroyBonuses", 7, 0) in the stat it is meant to boost (the text does not name one)
```

### World 3/Atom Collider (3)

#### Magnesium - Trap Compounder

**What it says.** The atom Magnesium - Trap Compounder says critters gained from traps increase by +{% every day, for up to 60 days. At atom level 20 and day 60 that is +1200%, or 13x the critters.

**What the code gives.** The code uses the atom only in the percentage of critters received when traps are collected remotely, the collection tied to the EAGLE EYE talent. No other stat in the evidence reads it, so traps collected by hand give no extra critters: 1x instead of 13x. In remote collection the figure is added as points and is not a percentage increase: a remote percentage of 60 becomes 1260 at level 20 and day 60, which is 21x. The 60 is an example value.

Shown: 13x critters (+1200% at level 20, day 60). Applied: 1x for traps collected by hand (21x for remote collection that starts at 60%). Confidence: high.

```
wrong: Talent(1, 310 = EAGLE EYE) + (cache.DNSM.AlchVials.TrapOvision + Windwalker("CompassBonus", 42, 0) + (AtomCollider("AtomBonuses", 11, 0) * save.OptionsListAccount[363] + (…)))
right: Talent(1, 310 = EAGLE EYE) + (cache.DNSM.AlchVials.TrapOvision + Windwalker("CompassBonus", 42, 0) + (…)), with the critters of every trap multiplied by (1 + AtomCollider("AtomBonuses", 11, 0) * save.OptionsListAccount[363] / 100)
```

#### Nitrogen - Construction Trimmer

**What it says.** The atom Nitrogen - Construction Trimmer says gold trimmed construction slots give +{% more build rate than before. At atom level 10 that is +150%, so 2.5 times the build rate of before.

**What the code gives.** A trimmed slot builds at 3x without the atom. The code adds the atom's percentage to that 3, so level 10 makes it 4.5x, which is only 50% more than before. For +150% more it would have to be 7.5x. At every level the gain is a third of the figure shown: level 1 shows +15% and gives 3.15x, which is +5%.

Shown: 7.5x build rate at level 10 (+150% on 3x). Applied: 4.5x build rate (+50% on 3x). Confidence: high.

```
wrong: (3 + AtomCollider("AtomBonuses", 6, 0) / 100)
right: 3 * (1 + AtomCollider("AtomBonuses", 6, 0) / 100)
```

#### Neon - Damage N' Cheapener

**What it says.** Neon says it reduces the cost of all atom upgrades by {%, at 1% for each level, so 20% at level 20.

**What the code gives.** The game adds Neon's figure to eight other atom cost bonuses and divides the cost by 1 plus that sum over 100. At level 20 with no other bonus the cost is divided by 1.2, which makes it 16.7% lower and not 20% lower. The gap widens with level (50 shown gives 33.3%), and other bonuses in the sum make Neon's own share smaller still. Level 20 is only an example, since the evidence does not state the highest level.

Shown: -20%. Applied: -16.7%. Confidence: medium.

```
wrong: 1 / (1 + (…5 other terms… + AtomCollider("AtomBonuses", 9, 0)) / 100)
right: max(0, 1 - (…5 other terms… + AtomCollider("AtomBonuses", 9, 0)) / 100)
```

### World 3/Bubba (3)

#### Uber Gifts

**What it says.** Uber Gifts says the passive bonus of your gifts is a multiplier higher. The multiplier grows by 0.01x per level, so the last level, 999, shows 10.99x.

**What the code gives.** The code multiplies each gift's passive bonus by the same figure, but never by more than 5. The limit is reached at level 400. The 599 levels after it raise the figure on the screen and change nothing about the gifts.

Shown: 10.99x at level 999. Applied: 5x. Confidence: high.

```
wrong: min(5, 1 + Bubbastuff("TotUpgBonus", 17, 0) / 100)
right: (1 + Bubbastuff("TotUpgBonus", 17, 0) / 100)
```

#### 2X Smoke

**What it says.** 2X Smoke says curing gives double Smoked Meat {% of the time. The value is 2% per level, so from level 50 it is every time, and at its last level, 999, the text reads '1,998% of the time'.

**What the code gives.** The code adds the percentage, as a number, to a random number between 0 and 1 and rounds down to get how many extra portions are given. Up to 100% (level 50) that is exactly what the text says. Above that it gives more than double: at 200% (level 100) every cure gives triple, and at 1,998% (level 999) almost every cure gives 21 portions. The text never says that more than double is possible.

Shown: 2 portions (level 999). Applied: 21 portions (level 999, 98% of the time; otherwise 20). Confidence: medium.

```
wrong: (1 + floor(randomFloat() + Bubbastuff("SmokeMeat_2xChancePCT", 0, 0) / 100))
right: (1 + min(1, floor(randomFloat() + Bubbastuff("SmokeMeat_2xChancePCT", 0, 0) / 100)))
```

#### Real Love

**What it says.** The Bubba upgrade Real Love says all happiness gained for Bubba from all sources is }x higher, and the screen fills in 1 + level/100. At level 100 it reads 2x.

**What the code gives.** The game adds the upgrade's 1% per level to two other happiness percentages, the one from Bubba's Charisma and the one from gifts, and applies the three as one multiplier. With neither of the others, level 100 does give 2x. With a Charisma bonus of 100%, a petting worth 20 happiness becomes 30, which is 1.5x. The 100% is an example value.

Shown: 2x at level 100. Applied: 1.5x at level 100 with a 100% Charisma bonus (20 to 30 happiness). Confidence: medium.

```
wrong: (1 + (Bubbastuff("TotUpgBonus", 20, 0) + Bubbastuff("CharismaBonus", 2, 0) + Bubbastuff("GiftPassiveBonus", 1, 999)) / 100)
right: (1 + Bubbastuff("TotUpgBonus", 20, 0) / 100) * (1 + (Bubbastuff("CharismaBonus", 2, 0) + Bubbastuff("GiftPassiveBonus", 1, 999)) / 100)
```

### World 3/Worship/Prayers (2)

#### Shiny Snitch

**What it says.** Shiny Critters drop in bundles of the figure instead of 1: bundles of 20 at level 1 and 118 at the last level, 50.

**What the code gives.** The game drops 1 plus the prayer's figure, so the player gets 21 at level 1 and 119 at level 50. The difference is always one critter. The total is then multiplied by a separate bonus to rare trap drops, which is 1 when the player has none of it.

Shown: 118 per bundle at level 50 (20 at level 1). Applied: 119 (21 at level 1). Confidence: high.

```
wrong: round((1 + prayersReal(3, 0)) * TrappingStuffs("RareBonusOnOpenMULTI", 0))
right: round(max(1, prayersReal(3, 0)) * TrappingStuffs("RareBonusOnOpenMULTI", 0))
```

#### Glitterbug

**What it says.** The curse of the Glitterbug prayer says Giant Mobs are a percentage less likely to spawn. At the last prayer level, 30, the text reads 78% less likely.

**What the code gives.** The code divides the Giant Mob chance by 1 + value/100. At prayer level 30 the chance is divided by 1.78, so Giant Mobs are 43.8% less likely and not 78%. The curse is therefore much milder than the text says: a player keeps 56% of the chance where the text leaves 22%.

Shown: 78% less likely at level 30. Applied: 43.8% less likely (chance x 0.562). Confidence: medium.

```
wrong: 1 / ((…) * (1 + prayersReal(18, 1) / 100))
right: (1 - prayersReal(18, 1) / 100) / (…)
```

### World 4/Breeding/Breeding Upgrades (3)

#### No Upgrade Selected

**What it says.** The text shown while no breeding upgrade is selected says that upgrading this 'nothing' bonus boosts breeding EXP gain by 1% per level. At its last level, 100, that is +100%.

**What the code gives.** The code adds 2% breeding EXP per level, twice the figure in the text. At level 100 that is +200%, so a player with no other breeding EXP bonus gets 3 times the EXP and not 2 times. It is added in one sum with 9 other bonuses, as a plain percentage. The player gets more than the text says at every level.

Shown: +100% (level 100). Applied: +200%. Confidence: high.

```
wrong: 2 * save.Breeding[2][0]
right: save.Breeding[2][0]
```

#### Rarity of the Egg

**What it says.** Rarity of the Egg unlocks a chance to raise another egg's rarity, and its effect is written as }x Chance. The value is 1 + 0.25 per level, so at its last level, 10, that is 3.5x (before an achievement that can raise it).

**What the code gives.** The chance is a base number raised to a power and then multiplied by the figure shown. The power is 1 plus the egg's current rarity, so it is 2 for an egg of rarity 1. The upgrade also raises that base number, from 0.29 by 0.005 per level to 0.34 at level 10, which the text does not mention. For an egg of rarity 1 the chance at level 10 is therefore 4.81 times what the plain base would give, not 3.5 times, and the difference grows with the egg's rarity. The evidence does not show the screen's own line that fills in the figure.

Shown: 3.5x (level 10). Applied: 4.81x (level 10, egg of rarity 1). Confidence: medium.

```
wrong: pow(0.29 + 0.005 * save.Breeding[2][5], 1 + save.Breeding[0][index2]) * Breeding("PetUpgBONUS", "0", 5, 0)
right: pow(0.29, 1 + save.Breeding[0][index2]) * Breeding("PetUpgBONUS", "0", 5, 0)
```

#### Pastpresent Brood

**What it says.** The upgrade Pastpresent Brood says it makes the 4th Breeding Multi, Pastpres, 1.75x bigger at its last level, 5.

**What the code gives.** The Pastpres multi is a sum: 1, plus 0.1 for each world past the first, plus a part that grows with the number of mobs discovered in the previous world. The code multiplies only that last part by the upgrade's 1.75. For example, a pet of the second world with 10 mobs discovered in the first has a multi of 2.73x without the upgrade's boost. At level 5 it becomes 3.95x, which is 1.45x bigger, and not 4.77x. The fewer mobs are discovered, the less the upgrade does.

Shown: 4.77x multi at level 5 (1.75x bigger than 2.73x). Applied: 3.95x multi (1.45x bigger). Confidence: low.

```
wrong: 1 + 0.1 * save.PixelHelperActor[22].ActorEvents_548._GenINFO[44] + max(1, min(3, 1 + 0.15 * save.Breeding[2][7])) * pow(…)
right: (1 + 0.1 * save.PixelHelperActor[22].ActorEvents_548._GenINFO[44] + pow(…)) * max(1, min(3, 1 + 0.15 * save.Breeding[2][7]))
```

### World 4/Breeding/Pet Arena (14)

#### Arena rank 19: 1.30X TOTAL SPELUNKING POW

**What it says.** The pet arena bonus of rank 19 (crucible arena) says 1.30X TOTAL SPELUNKING POW.

**What the code gives.** The code adds 30 to 1 without dividing it by 100, as it does for the percentages beside it. Owning the bonus therefore multiplies Spelunking POW by 31 and not by 1.30. The bonus of rank 24, which says 1.50X, is added to the same sum as 50, so both together give 81x where the texts promise 1.95x.

Shown: 1.30x. Applied: 31x. Confidence: high; read in the game's code.

```
wrong: (30 * Breeding(…) + 50 * Breeding(…) + 1)
right: (1 + 30 * Breeding(…) / 100) * (1 + 50 * Breeding(…) / 100)
```

#### Arena rank 24: 1.50X TOTAL SPELUNKING POW

**What it says.** The pet arena bonus of rank 24 (crucible arena) says 1.50X TOTAL SPELUNKING POW.

**What the code gives.** The code adds 50 to a sum without dividing it by 100. That sum starts at 1 and already holds 30 from the bonus of rank 19, which is earned earlier. Spelunking POW therefore goes from 31x to 81x, which is 2.61x and not 1.50x; alone, the bonus would be 51x. The same bonus also adds 35 percentage points to a sum of Research EXP bonuses, which the text does not say.

Shown: 1.50x. Applied: 51x alone; 81x together with rank 19's bonus. Confidence: high; read in the game's code.

```
wrong: (30 * Breeding(…) + 50 * Breeding(…) + 1)
right: (1 + 30 * Breeding(…) / 100) * (1 + 50 * Breeding(…) / 100)
```

#### Arena rank 25: 35% RESEARCH EXP GAINS

**What it says.** Rank 25 of the pet arena (round 85) gives +35% Research EXP.

**What the code gives.** The Research EXP rule asks for the wrong rank. The arena's later ranks are numbered from 0, rank 25 is number 9, and the rule reads number 8, which is rank 24. The +35% therefore arrives at round 70, together with rank 24's Spelunking bonus, and reaching rank 25 gives nothing.

Shown: +35% Research EXP on reaching rank 25. Applied: +0% on reaching rank 25 (paid at rank 24). Confidence: high; read in the game's code.

```
wrong: 35 * Breeding("PetArenaCrucBonus", "0", 8, 0)
right: 35 * Breeding("PetArenaCrucBonus", "0", 9, 0)
```

#### Arena rank 14: 2X MONSTER CASH

**What it says.** The pet arena bonus of rank 14 says 2X MONSTER CASH: monster cash doubles.

**What the code gives.** The code adds this bonus as 1 to a sum that also holds the arena's own 1.5x cash bonus, a friend bonus and a statue bonus. The 1.5x bonus comes at an earlier arena round, so a player who earns this one already has it. The factor then goes from 1.5 to 2.5, which is 1.67x and not 2x. Any friend or statue cash bonus makes it worth less still.

Shown: 2x. Applied: 1.67x (with the 1.5x arena bonus and no friend or statue bonus). Confidence: medium.

```
wrong: (1 + (0.5 * Breeding("PetArenaBonus", "0", 5, 0) + Thingies("FriendBonusStatz", 5, 0) / 100 + (Breeding("PetArenaBonus", "0", 14, 0) + ArbitraryCode("StatueBonusGiven19") / 100)))
right: (1 + (0.5 * Breeding("PetArenaBonus", "0", 5, 0) + Thingies("FriendBonusStatz", 5, 0) / 100 + ArbitraryCode("StatueBonusGiven19") / 100)) * (1 + Breeding("PetArenaBonus", "0", 14, 0))
```

#### Arena rank 15: 1.40X TOTAL DAMAGE

**What it says.** The pet arena bonus of rank 15 says 1.40X TOTAL DAMAGE.

**What the code gives.** The code adds 40 to a sum of percentage damage bonuses from chips, meals, achievements and the arena's own 1.20x bonus, and makes one factor of the total. The 1.20x bonus comes at an earlier arena round, so even with nothing else the factor goes from 1.2 to 1.6, which is 1.33x. For a player whose other bonuses in the sum come to 200%, it goes from 3.0 to 3.4, which is 1.13x. The 200% is an example.

Shown: 1.40x. Applied: 1.13x (with 200% from the other bonuses in the sum; 1.33x at best once the 1.20x bonus is owned). Confidence: medium.

```
wrong: (1 + (20 * Breeding("PetArenaBonus", "0", 2, 0) + 40 * Breeding("PetArenaBonus", "0", 15, 0) + (chipBonuses("dmg") + MealBonus("TotDmg")) + …) / 100)
right: (1 + (20 * Breeding("PetArenaBonus", "0", 2, 0) + (chipBonuses("dmg") + MealBonus("TotDmg")) + …) / 100) * (1 + 40 * Breeding("PetArenaBonus", "0", 15, 0) / 100)
```

#### Arena rank 16: 1.25X GREY DNA FROM TRASHING

**What it says.** The pet arena bonus of rank 16 (crucible arena) says 1.25X GREY DNA FROM TRASHING. Four ranks (16, 22, 27 and 29) carry the same text, so all four should come to 1.25 multiplied four times, 2.44x.

**What the code gives.** The code counts how many of the four bonuses are owned, divides by 4 and adds 1, so each one adds 0.25 instead of multiplying by 1.25. This one is earned first and gives its full 1.25x while it is alone. With the other three owned it moves the factor from 1.75 to 2, which is 1.14x. All four together give 2x and not 2.44x. The result is also rounded down to whole DNA, which can hide a part of the gain when a pet gives little.

Shown: 1.25x. Applied: 1.14x (with the other three owned). Confidence: medium.

```
wrong: (1 + (…3 other terms… + Breeding(…)) / 4)
right: (1 + (…3 other terms…) / 4) * (1 + Breeding(…) / 4)
```

#### Arena rank 2: 1.20X TOTAL DAMAGE

**What it says.** The pet arena bonus of rank 2 says 1.20X TOTAL DAMAGE.

**What the code gives.** The code adds 20 to a sum of percentage damage bonuses from chips, meals, achievements and the arena's own 1.40x bonus, and makes one factor of the total. It is a full 1.20x only while all the others are 0. For a player whose other bonuses in the sum come to 200%, the factor goes from 3.0 to 3.2, which is 1.07x. The 200% is an example.

Shown: 1.20x. Applied: 1.07x (with 200% from the other bonuses in the sum). Confidence: medium.

```
wrong: (1 + (20 * Breeding("PetArenaBonus", "0", 2, 0) + 40 * Breeding("PetArenaBonus", "0", 15, 0) + (chipBonuses("dmg") + MealBonus("TotDmg")) + …) / 100)
right: (1 + (40 * Breeding("PetArenaBonus", "0", 15, 0) + (chipBonuses("dmg") + MealBonus("TotDmg")) + …) / 100) * (1 + 20 * Breeding("PetArenaBonus", "0", 2, 0) / 100)
```

#### Arena rank 21: 10X COOKING SPEED

**What it says.** The pet arena bonus of rank 21 (crucible arena) says 10X COOKING SPEED.

**What the code gives.** The code adds 9 to a sum that starts at 1 and also holds 20 for the later bonus of rank 28, which says 20X. Alone, this bonus is the full 10x. Once the rank 28 bonus is owned as well, the sum is 30 with this bonus and 21 without it, so it is worth 1.43x. Both together give 30x, where 10x and 20x would give 200x.

Shown: 10x. Applied: 1.43x (with the 20X bonus owned; 10x while alone). Confidence: medium.

```
wrong: (9 * Breeding(…) + 20 * Breeding(…) + 1)
right: (1 + 9 * Breeding(…)) * (1 + 19 * Breeding(…))
```

#### Arena rank 22: 1.25X GREY DNA FROM TRASHING

**What it says.** The pet arena bonus of rank 22 (crucible arena) says 1.25X GREY DNA FROM TRASHING. Four ranks (16, 22, 27 and 29) carry the same text, so all four should come to 1.25 multiplied four times, 2.44x.

**What the code gives.** The code counts how many of the four bonuses are owned, divides by 4 and adds 1, so each one adds 0.25 instead of multiplying by 1.25. This one is earned second and moves the factor from 1.25 to 1.5, which is 1.2x. With all four owned its share is 1.14x. All four together give 2x and not 2.44x. The result is also rounded down to whole DNA, which can hide a part of the gain when a pet gives little.

Shown: 1.25x. Applied: 1.2x when earned, 1.14x with all four owned. Confidence: medium.

```
wrong: (1 + (…3 other terms… + Breeding(…)) / 4)
right: (1 + (…3 other terms…) / 4) * (1 + Breeding(…) / 4)
```

#### Arena rank 27: 1.25X GREY DNA FROM TRASHING

**What it says.** The pet arena bonus of rank 27 (crucible arena) says 1.25X GREY DNA FROM TRASHING. Four ranks (16, 22, 27 and 29) carry the same text, so all four should come to 1.25 multiplied four times, 2.44x.

**What the code gives.** The code counts how many of the four bonuses are owned, divides by 4 and adds 1, so each one adds 0.25 instead of multiplying by 1.25. This one is earned third and moves the factor from 1.5 to 1.75, which is 1.17x. With all four owned its share is 1.14x. All four together give 2x and not 2.44x. The result is also rounded down to whole DNA, which can hide a part of the gain when a pet gives little.

Shown: 1.25x. Applied: 1.17x when earned, 1.14x with all four owned. Confidence: medium.

```
wrong: (1 + (…3 other terms… + Breeding(…)) / 4)
right: (1 + (…3 other terms…) / 4) * (1 + Breeding(…) / 4)
```

#### Arena rank 28: 20X COOKING SPEED

**What it says.** The pet arena bonus of rank 28 (crucible arena) says 20X COOKING SPEED.

**What the code gives.** The code adds 20 to a sum that starts at 1 and already holds 9 from the 10X bonus of rank 21, which comes at an earlier arena round. Cooking speed therefore goes from 10x to 30x, which is 3x and not 20x. Both together give 30x instead of 200x. If it stood alone, the bonus would be 21x, because the code adds 20 and not 19.

Shown: 20x. Applied: 3x (10x to 30x). Confidence: medium.

```
wrong: (9 * Breeding(…) + 20 * Breeding(…) + 1)
right: (1 + 9 * Breeding(…)) * (1 + 19 * Breeding(…))
```

#### Arena rank 29: 1.25X GREY DNA FROM TRASHING

**What it says.** The pet arena bonus of rank 29 (crucible arena) says 1.25X GREY DNA FROM TRASHING. Four ranks (16, 22, 27 and 29) carry the same text, so all four should come to 1.25 multiplied four times, 2.44x.

**What the code gives.** The code counts how many of the four bonuses are owned, divides by 4 and adds 1, so each one adds 0.25 instead of multiplying by 1.25. This one is earned last and moves the factor from 1.75 to 2, which is 1.14x. All four together give 2x and not 2.44x. The result is also rounded down to whole DNA, which can hide a part of the gain when a pet gives little.

Shown: 1.25x. Applied: 1.14x. Confidence: medium.

```
wrong: (1 + (…3 other terms… + Breeding(…)) / 4)
right: (1 + (…3 other terms…) / 4) * (1 + Breeding(…) / 4)
```

#### Arena rank 5: 1.5X MONSTER CASH

**What it says.** The pet arena bonus of rank 5 says 1.5X MONSTER CASH.

**What the code gives.** The code adds this bonus as 0.5 to a sum that starts at 1 and also holds the arena's later 2X cash bonus, a friend bonus and a statue bonus. It is a full 1.5x only while the others are 0. Once the 2X bonus of rank 14 is owned, the factor is 2.5 with this bonus and 2 without it, so it is worth 1.25x. Any friend or statue cash bonus makes it worth less still.

Shown: 1.5x. Applied: 1.25x (with the 2X arena bonus and no friend or statue bonus). Confidence: medium.

```
wrong: (1 + (0.5 * Breeding("PetArenaBonus", "0", 5, 0) + Thingies("FriendBonusStatz", 5, 0) / 100 + (Breeding("PetArenaBonus", "0", 14, 0) + ArbitraryCode("StatueBonusGiven19") / 100)))
right: (1 + (Thingies("FriendBonusStatz", 5, 0) / 100 + (Breeding("PetArenaBonus", "0", 14, 0) + ArbitraryCode("StatueBonusGiven19") / 100))) * (1 + 0.5 * Breeding("PetArenaBonus", "0", 5, 0))
```

#### Arena rank 7: -50% KITCHEN UPGRADE COSTS

**What it says.** The pet arena bonus says kitchen upgrade costs are 50% lower. It is a single unlock with no levels.

**What the code gives.** Once unlocked, the bonus makes the game divide the kitchen upgrade cost by 1.5. A cost of 100 becomes 66.7, which is 33.3% lower, where half price would be 50. To halve the cost the game would have to divide by 2.

Shown: -50%. Applied: -33.3%. Confidence: medium.

```
wrong: (1 + 0.5 * Breeding("PetArenaBonus", "0", 7, 0))
right: (1 / (1 - 0.5 * Breeding("PetArenaBonus", "0", 7, 0)))
```

### World 4/Breeding/Shiny Pets (2)

#### Carrotman

**What it says.** The shiny bonus of the Carrotman pet says it gives base efficiency for all skills, 20 for each shiny level. At shiny level 5 that is +100. Gigafrog, Mashed Potato and Sand Giant carry the same words.

**What the code gives.** The code adds the 20 for each shiny level to a base efficiency sum shared by the skills. Mining, Choppin, Fishing, Catching, Trapping, Worship, Cooking and Laboratory Efficiency read that sum. Spelunking Efficiency is worked out by its own rule, which never reads it, so Spelunking gets nothing. The highest shiny level is not in the evidence, so level 5 is an example; the bonus to Spelunking is 0 at every level.

Shown: +100 base efficiency in all skills at shiny level 5. Applied: +0 Spelunking Efficiency. Confidence: high.

```
wrong: Breeding("ShinyBonusS", "Nah", 22, -1) + StampBonus("BaseAllEff") + …
right: SkillStats.AllBaseSkillEff stays as it is; Spelunk.SpelunkingEfficiency adds SkillStats("AllBaseSkillEff") to its base   (that rule's own code is not in the evidence)
```

#### Dog

**What it says.** The Dog's shiny bonus says the minimum travel time for sailing is {% lower, at 1% for each shiny level, so 20% at level 20.

**What the code gives.** The minimum travel time starts at 120 minutes, and the game divides it by 1 plus a sum over 100 that holds this bonus and two others. At shiny level 20 with neither of the others it is 120 divided by 1.2, which is 100 minutes or 16.7% lower, where 20% lower would be 96 minutes. The game also never lets the time go below 15 minutes. Level 20 is only an example, since the evidence does not state the highest shiny level.

Shown: -20% (96 minutes). Applied: -16.7% (100 minutes). Confidence: medium.

```
wrong: 120 / (1 + (cache.DNSM.FamBonusQTYs[44] + (Breeding("ShinyBonusS", "Nah", 18, -1) + Thingies("LegendPTS_bonus", 11, 0))) / 100)
right: 120 * (1 - (cache.DNSM.FamBonusQTYs[44] + (Breeding("ShinyBonusS", "Nah", 18, -1) + Thingies("LegendPTS_bonus", 11, 0))) / 100)
```

### World 4/Laboratory (2)

#### Spelunker Obol

**What it says.** Spelunker Obol says 1.50x higher effects from all active Jewels within the Mainframe.

**What the code gives.** Every jewel's value is multiplied by this bonus except one. Jewel number 119 in the code, the one that makes Spelunker Obol itself stronger, is returned as it is, so it gets 1x instead of 1.5x. The lab screen multiplies the figure in every jewel's text by the bonus, so for this jewel it also shows a higher number than the game uses.

Shown: 1.5x. Applied: 1x for this one jewel. Confidence: high.

```
wrong: elif e == 119:
    return JewelDesc_entry
right: elif e == 119:
    return JewelDesc_entry * CustomLists.LabMainBonus[8][5]
```

#### Shrine World Tour

**What it says.** Shrine World Tour says that a shrine placed within town, instead of in a monster map, acts as though it is placed in every map of that world. A shrine in a monster map should still work only in its own map.

**What the code gives.** The game only compares worlds: it checks that the character's map and the shrine's map belong to the same group of 50 maps. It never checks that the shrine is in a town. With this lab bonus on, a shrine left in any monster map also works in every map of its world, so moving it to town is not needed.

Shown: a shrine in a monster map works in 1 map. Applied: it works in every map of its world. Confidence: low.

```
wrong: MainframeBonus(5) == 1 and floor(save.CurrentMap / 50) == floor(save.ShrineInfo[t][0] / 50)
right: MainframeBonus(5) == 1 and save.ShrineInfo[t][0] % 50 == 0 and floor(save.CurrentMap / 50) == floor(save.ShrineInfo[t][0] / 50)
```

### World 4/Laboratory/Lab Chips (4)

#### Galvanic Processor

**What it says.** The Galvanic Processor lab chip says it gives +250 Base Efficiency for all skills. It has one tier.

**What the code gives.** The code adds the 250 to a base efficiency sum shared by the skills. Mining, Choppin, Fishing, Catching, Trapping, Worship, Cooking and Laboratory Efficiency read that sum. Spelunking Efficiency is worked out by its own rule, which never reads it, so Spelunking gets nothing.

Shown: +250 base efficiency in all skills. Applied: +0 Spelunking Efficiency. Confidence: high.

```
wrong: … + cache.DNSM.BoxRewards["20b"] + chipBonuses("eff") + …
right: SkillStats.AllBaseSkillEff stays as it is; Spelunk.SpelunkingEfficiency adds SkillStats("AllBaseSkillEff") to its base   (that rule's own code is not in the evidence)
```

#### Grounded Motherboard

**What it says.** The chip says +30% Move Speed if the total is less than 170%. With a total of 162% before the chip, the player should have 192%.

**What the code gives.** The code adds the chip's 30% and then stops movement speed at 175%. A player at 162% gets 175%, a gain of 13 points instead of 30. The full 30 is given only when the total before the chip is 145% or less, so between 145% and 170% the chip gives less than it says.

Shown: 192% (+30%, from 162%). Applied: 175% (+13%, from 162%). Confidence: high.

```
wrong: min(1.75, floor(100 * (cache.DNSM.PlayerSpeedBonusDN + (SaltLick(7 = +{% Movement Speed. Doesn't work if you'r…) + chipBonuses("move") + (Talent(1, 641 = TIPTOE QUICKNESS) + Labb("SigilBonus", "Blank", 13, 0))) / 100)) / 100)
right: min(1.75, floor(100 * (cache.DNSM.PlayerSpeedBonusDN + (SaltLick(7 = +{% Movement Speed. Doesn't work if you'r…) + (Talent(1, 641 = TIPTOE QUICKNESS) + Labb("SigilBonus", "Blank", 13, 0))) / 100)) / 100) + chipBonuses("move") / 100 (the chip after the limit, still only while the total before it is below 1.7)
```

#### Grounded Processor

**What it says.** Grounded Processor says +60% Drop Rate if the total is less than 5.00x. At a total of 4.75x that should give 5.35x.

**What the code gives.** The game checks that the total is under 5.00x, adds the chip's 0.60x, and then cuts the result at 5.00x. A player at 4.75x ends at 5.00x and gets only 0.25x from the chip. The closer the total is to 5.00x the less the chip gives, down to almost nothing. Below 4.40x it gives its full 60%.

Shown: 5.35x from a total of 4.75x. Applied: 5.00x. Confidence: high.

```
wrong: t[e] = min(5, TotStatMAP_entry + chipBonuses("dr") / 100)
right: t[e] = TotStatMAP_entry + chipBonuses("dr") / 100
```

#### Poker Chip

**What it says.** The Poker Chip says the weapon gives 1.25x more Weapon Power.

**What the code gives.** The code adds the chip's 25% to three other percentage bonuses to weapon power and applies the four as one multiplier. A player with none of the other three gets the full 1.25x. If the other three come to 100% (an example figure), the weapon goes from 2.00x to 2.25x, so the chip is worth 1.125x. The evidence does not name the other three bonuses, so how large they can become is not known here.

Shown: 1.25x weapon power. Applied: 1.125x when the three other bonuses total 100%; 1.25x only when they are all 0. Confidence: medium.

```
wrong: (cache.DNSM.TotalStatsDN * (1 + (…3 other terms… + chipBonuses("weppow")) / 100)
right: (cache.DNSM.TotalStatsDN * (1 + (…3 other terms…) / 100) * (1 + chipBonuses("weppow") / 100)
```

### World 4/Laboratory/Lab Jewels (4)

#### Pure Opal Navette

**What it says.** The Pure Opal Navette says all active bonuses and jewels in the Mainframe are 10% higher, as a 1.10x multiplier, except for Spelunker Obol.

**What the code gives.** The code uses the jewel in one place only: it adds 0.10 to mainframe bonus 8, the bonus that multiplies the jewels. That bonus goes from 1.5x to 1.6x, so every jewel it multiplies gets 1.067x stronger and not 1.10x. The other mainframe bonuses are returned without this jewel in them, so they get nothing. The reader takes bonus 8 to be Spelunker Obol, the one bonus the text excludes; its name is not in the evidence, but the figures do not depend on it.

Shown: 1.10x on every active bonus and jewel. Applied: 1.067x on jewels (1.6 / 1.5); 1x on the other mainframe bonuses. Confidence: high.

```
wrong: elif e == 8:
    return LabMainBonus_entry + MainframeBonus(119) / 100
right: elif e == 8:
    return LabMainBonus_entry (and every other active bonus and jewel returned as its value * (1 + MainframeBonus(119) / 100))
```

#### Sapphire Rhinestone

**What it says.** Sapphire Rhinestone says construction slot 1 is trimmed and has }x building speed. The screen fills in 3 times the lab's jewel multiplier, so with Spelunker Obol (1.50x to all jewels) it shows 4.5x.

**What the code gives.** The jewel only decides that the slot is trimmed. The speed of a trimmed slot is worked out in another place, which starts from a fixed 3 and never reads the jewel. The jewel multiplier therefore raises the number on the screen to 4.5x, while the slot keeps building at 3x. Other bonuses, one from the Atom Collider and one Legend Talent, can raise that 3x, but not the jewel.

Shown: 4.5x with Spelunker Obol. Applied: 3x. Confidence: high.

```
wrong: (3 + AtomCollider("AtomBonuses", 6, 0) / 100)
right: (max(3, CustomLists.JewelDesc[3][12] * MainframeBonus(8)) + AtomCollider("AtomBonuses", 6, 0) / 100)
```

#### Emerald Rhinestone

**What it says.** The Emerald Rhinestone jewel says it reduces egg incubation time by 28%. It has one tier, so 28% is its base figure (another lab bonus can raise the number on the screen).

**What the code gives.** An egg takes 7,200 seconds before bonuses, and the code divides that by 1 + 28/100. That gives 5,625 seconds, which is 21.9% less, where 28% less would be 5,184 seconds. The 28 also shares its sum with the incubation bonuses from meals, alchemy, an achievement, the rift and voting, so each of them takes off less still when the others are active.

Shown: 28% less time. Applied: 21.9% less time (7,200 s to 5,625 s). Confidence: medium.

```
wrong: return 7200 / (1 + (MainframeBonus(111) + (…)) / 100)
right: return 7200 * (1 - MainframeBonus(111) / 100) / (1 + (…) / 100)
```

#### Amethyst Rhinestone

**What it says.** Amethyst Rhinestone says meal cooking is 1.5x faster, and that the bonus is applied twice if all 3 purple jewels are active. A 1.5x applied twice is 1.5 * 1.5 = 2.25x.

**What the code gives.** The game does not multiply by 1.5 a second time. With all three purple jewels active it doubles the multiplier itself, from 1.5x to 3x, and cooking speed is multiplied by that. The player gets 3x where the text describes 2.25x. This is without Spelunker Obol, the lab bonus that raises all jewels; with it at 1.5 the figures are 5.06x and 4.5x.

Shown: 2.25x. Applied: 3x. Confidence: low.

```
wrong: 2 * JewelDesc_entry * MainframeBonus(8)
right: pow(JewelDesc_entry * MainframeBonus(8), 2)
```

### World 4/Rift/Skill Mastery (2)

#### WORSHIP 200

**What it says.** The Worship skill mastery at level 200 says +10% Worship efficiency, with no other condition.

**What the code gives.** The game multiplies the 10% by the value of the talent Smart Efficiency. A character without that talent has a value of 0 there and gets nothing from the mastery. A character whose talent value is 20 gets +200% instead of +10%. The bonus is added to other percent bonuses before they multiply the efficiency.

Shown: +10%. Applied: +0% without the talent Smart Efficiency; +200% where the talent is worth 20. Confidence: high; read in the game's code.

```
wrong: 10 * Talent(1, 445 = SMART EFFICIENCY) * RiftStuff("RiftSkillBonus,8", 1)
right: 10 * RiftStuff("RiftSkillBonus,8", 1)
```

#### COOKING 200

**What it says.** The Rift mastery bonus at Cooking level 200 says +10% Cooking Efficiency.

**What the code gives.** The code adds 10 plain points to the base number that cooking efficiency starts from, before the multipliers. That base starts at 250 and grows with strength, stamps and gear. With nothing else in it, efficiency goes from 271.8 to 282.5, a rise of 3.9%. A player with more base efficiency gets a still smaller rise.

Shown: +10% (271.8 to 298.9). Applied: +3.9% at most (271.8 to 282.5). Confidence: high; read in the game's code.

```
wrong: (EtcBonus("62" = COOKING EFFICNCY) + 10 * RiftStuff("RiftSkillBonus,9", 1) + cache.DNSM.BoxRewards["19a"])
right: (EtcBonus("62" = COOKING EFFICNCY) + cache.DNSM.BoxRewards["19a"]), with the whole product multiplied by (1 + 10 * RiftStuff("RiftSkillBonus,9", 1) / 100)
```

### World 4/Tome Epilogue (1)

#### +{% Palette Luck

**What it says.** The Tome epilogue bonus gives more Palette Luck, by a percentage that grows with the Tome score up to 200%.

**What the code gives.** The bonus works only for a player who owns another upgrade, the Gaming Super Bit numbered 38 in the code. Without it the game multiplies the bonus by 0, so a shown +100% Palette Luck adds nothing. With it the full 100% is added to the other Palette Luck bonuses in the same sum. The evidence does not give the Super Bit's name.

Shown: +100% Palette Luck, for a bonus that stands at 100. Applied: +0% without Super Bit 38, +100% with it. Confidence: medium.

```
wrong: (4 * save.Lv0[15] * Spelunk("DoWeHaveLoreN1", 8, 0) + GamingStatType("PaletteBonus", 37, 0) + Thingies("LoreEpiBon", 5, 0)) * GamingStatType("SuperBitType", 38, 0)
right: (4 * save.Lv0[15] * Spelunk("DoWeHaveLoreN1", 8, 0) + GamingStatType("PaletteBonus", 37, 0)) * GamingStatType("SuperBitType", 38, 0) + Thingies("LoreEpiBon", 5, 0)
```

### World 5/Gaming (2)

#### Autumn Squirrel

**What it says.** Autumn Squirrel says +{% acorns found, 5% per level. At level 100 it shows +500%, which is 6x the acorns.

**What the code gives.** The acorns grow with the time since the squirrel was last used, and the game takes that time to the power of 0.85, so that long waits pay less and less. The bonus is multiplied into the time before that power, so it is weakened as well. At level 100 the player gets 6 to the power of 0.85, about 4.59x the acorns instead of 6x; at level 20 it is 1.80x instead of 2x.

Shown: 6x acorns at level 100. Applied: 4.59x. Confidence: high.

```
wrong: floor(pow(save.GamingSprout[27][1] * (1 + GamingStatType("ImportItemBonus", 2, 0) / 100) / 3600, 0.85))
right: floor(pow(save.GamingSprout[27][1] / 3600, 0.85) * (1 + GamingStatType("ImportItemBonus", 2, 0) / 100))
```

#### Dirty Shovel

**What it says.** Dirty Shovel says +{% big nugget luck. At level 100 it shows +126.2%, which reads as 2.26x.

**What the code gives.** The game does not divide the number by 100. It multiplies the size roll of every nugget by the number itself, so the +126.2% shown at level 100 makes the roll 126.2 times as big. Without any level the number is 1, which changes nothing, so it is a multiplier shown as a percent. At level 10 the text says +5.1% and the roll is 5.1x.

Shown: +126.2% (2.26x) at level 100. Applied: 126.2x. Confidence: high; read in the game's code.

```
wrong: this._DL1.push(GamingStatType("ImportItemBonus", 1, 0) * (1 / pow(randomFloatBetween(0.00001, 1), 0.64)) * …)
right: this._DL1.push((1 + GamingStatType("ImportItemBonus", 1, 0) / 100) * (1 / pow(randomFloatBetween(0.00001, 1), 0.64)) * …)
```

### World 5/Gaming/Gaming Palette (2)

#### Hot Pink

**What it says.** The Hot Pink palette colour says Atom costs at the Atom Collider are {% cheaper, where the figure climbs towards 80 as the colour is levelled (before any bonus that strengthens the whole palette). Near that limit it shows 80% cheaper.

**What the code gives.** The game divides the atom price by 1 + figure/100 instead of taking the figure off. At a shown 80% the price is divided by 1.8, so the player gets 44.4% off; at a shown 40%, reached at level 25, it is 28.6% off. This figure is also added to the other atom price bonuses before the division, so with those active it takes off less still. Bonuses that strengthen the palette can push the shown figure past 80, which widens the gap.

Shown: 80% off (the limit of the level curve). Applied: 44.4% off, with no other atom price bonus. Confidence: medium.

```
wrong: 1 / (1 + (…5 other terms… + GamingStatType("PaletteBonus", 35, 0)) / 100)
right: (1 - GamingStatType("PaletteBonus", 35, 0) / 100) / (1 + (…5 other terms…) / 100)
```

#### Magenta

**What it says.** The palette colour Magenta says }x extra King Tokens per hour, and the screen fills in 1 plus its percentage. At level 100, with nothing raising the palette, the percentage is 32, so it reads 1.32x.

**What the code gives.** The game adds the colour's percentage to the percentage of a Research Grid square that also raises King Tokens, and applies the two as one multiplier. Without that square the full 1.32x is given. With the square at 100%, King Tokens per hour go from 2.10 to 2.436, which is 1.16x. The 100% is an example: how high that square goes is not in the evidence.

Shown: 1.32x at level 100. Applied: 1.16x at level 100 with the Research Grid square at 100% (2.10 to 2.436). Confidence: medium.

```
wrong: (1 + (GamingStatType("PaletteBonus", 36, 0) + ResearchStuff("Grid_Bonus", 108, 0)) / 100)
right: (1 + GamingStatType("PaletteBonus", 36, 0) / 100) * (1 + ResearchStuff("Grid_Bonus", 108, 0) / 100)
```

### World 5/Gaming/Gaming Superbits (2)

#### Classy Discoveries

**What it says.** The superbit Classy Discoveries says 1.01x Class EXP per Spelunk Discovery. With 64 discoveries that is 1.01 multiplied by itself 64 times, 1.89x.

**What the code gives.** The game multiplies Class EXP by 1.03 for each discovery, not 1.01. With 64 discoveries the player gets 6.63x Class EXP where the text promises 1.89x, and the gap grows with every discovery. What the Total Bonus line under the text shows is not known.

Shown: 1.89x with 64 discoveries. Applied: 6.63x. Confidence: high; read in the game's code.

```
wrong: pow(1.03, len(save.Spelunk[6])) * GamingStatType("SuperBitType", 24, 0)
right: pow(1.01, len(save.Spelunk[6])) * GamingStatType("SuperBitType", 24, 0)
```

#### Atom Redux

**What it says.** The Atom Redux superbit says all atom upgrading is now 10% cheaper, so a price of 500 should become 450.

**What the code gives.** The game divides the atom price by 1.10 instead of taking 10% off. A price of 500 becomes 454, which is 9.1% off at best. This figure is also added to the other atom price bonuses before the division, so with those active it takes off less still. For example, beside bonuses that already total 100, the price goes from 1/2 to 1/2.1 of the original, only 4.8% less.

Shown: 10% off. Applied: 9.1% off, with no other atom price bonus. Confidence: medium.

```
wrong: 1 / (1 + (…5 other terms… + (10 * GamingStatType("SuperBitType", 21, 0) + (…))) / 100)
right: (1 - 10 * GamingStatType("SuperBitType", 21, 0) / 100) / (1 + (…5 other terms… + (…)) / 100)
```

### World 5/Sailing/Artifacts (2)

#### Arrowhead

**What it says.** The Arrowhead artifact's tiers say they give a 1.25x higher chance to get rare chests at the ancient tier, rising to 2.50x at the last, verisimilitude, tier.

**What the code gives.** When a chest is added, the game divides a random roll by a factor, and a smaller roll gives a rarer chest. That factor is 1 plus the tier's percentage divided by 200, not by 100. The verisimilitude tier holds 150, so the factor is 1.75 instead of 2.50, and the ancient tier holds 25, so it is 1.125 instead of 1.25. This is without a captain's own rare chest bonus, which is added to the same percentage and halved with it.

Shown: 2.50x. Applied: 1.75x. Confidence: high.

```
wrong: cache.DNSM.AddChestzDL[3] /= (1 + (CaptBonusCalc(4, save.Boats[floor(e)][0]) + Sailing("ArtifactBonus", 9, 1)) / 200)
right: cache.DNSM.AddChestzDL[3] /= (1 + (CaptBonusCalc(4, save.Boats[floor(e)][0]) + Sailing("ArtifactBonus", 9, 1)) / 100)
```

#### Ender Pearl

**What it says.** The Ender Pearl artifact gives +1% Research AFK gains rate, and its last tier, verisimilitude, says the main bonus is seventupled. That is +7%.

**What the code gives.** The game stores the artifact's tier as a number: 1 for the plain artifact, 2 for ancient, and so on up to 7 for verisimilitude. The AFK gains formula adds that number as a percentage but never counts more than 6. The first six tiers give what they say, +1% to +6%. The seventh also gives +6%, so upgrading from the sixth tier to the seventh adds nothing.

Shown: +7%. Applied: +6%. Confidence: high.

```
wrong: min(6, round(save.Sailing[3][36]))
right: min(7, round(save.Sailing[3][36]))
```

### World 5/Sailing/Captains (1)

#### +{% Rare Chest Chance

**What it says.** A sailing captain with this bonus says +X% Rare Chest Chance. X is, for example, 40, the top of the range the bonus lists.

**What the code gives.** When a chest is added, the game divides a random roll by a factor, and a smaller roll gives a rarer chest. The factor is 1 plus the captain's percentage divided by 200, not by 100. A captain showing +40% makes the factor 1.20 instead of 1.40, so the bonus is worth +20%. The Arrowhead artifact's percentage is added to the captain's before the division and is halved too.

Shown: +40%. Applied: +20%. Confidence: high.

```
wrong: cache.DNSM.AddChestzDL[3] /= (1 + (CaptBonusCalc(4, save.Boats[floor(e)][0]) + Sailing("ArtifactBonus", 9, 1)) / 200)
right: cache.DNSM.AddChestzDL[3] /= (1 + (CaptBonusCalc(4, save.Boats[floor(e)][0]) + Sailing("ArtifactBonus", 9, 1)) / 100)
```

### World 5/The Caverns (3)

#### RNG Oxidizing Layer

**What it says.** The building says that each time you clean the bell and fail to get a new Improvement Method, the chance for next time goes up by 1.25x, on every fail, until you succeed. Ten fails in a row would make the chance 1.25 to the power 10, or 9.31 times the starting chance.

**What the code gives.** The code adds 25% of the starting chance for each fail instead of multiplying by 1.25 again. The first fail gives 1.25x as stated, the fourth gives 2x where the text gives 2.44x, and the tenth gives 3.5x where the text gives 9.31x. With 10 methods already found the starting chance is 6.7%, so after ten fails the player has 23.3% instead of 62.1%. The chance is also stopped at 90%.

Shown: 9.31x (10 fails). Applied: 3.5x (10 fails). Confidence: high.

```
wrong: (1 + Holes("B_UPG", 43, 25) * save.Holes[11][31] / 100)
right: pow(1 + Holes("B_UPG", 43, 25) / 100, save.Holes[11][31])
```

#### Big Jar Mach VII

**What it says.** Big Jar Mach VII says it reduces the production amount required to make jars by 30%, so a jar that needs 1,000 production should need 700.

**What the code gives.** The game divides the production needed by 1.30 instead of multiplying it by 0.70. The first jar type goes from 1,000 to 769 production, which is 23.1% less instead of 30%. The upgrade is bought once, so the gap is the same for every jar type.

Shown: 30% less (1,000 becomes 700). Applied: 23.1% less (1,000 becomes 769.2). Confidence: medium.

```
wrong: (1000 + 2000 * t) / ((1 + Holes("B_UPG", 67, 30) / 100) * (1 + Holes("B_UPG", 74, 5) * getLOG(save.Holes[11][round(max(0, t - 1) + 40)]) / 100))
right: (1000 + 2000 * t) * (1 - Holes("B_UPG", 67, 30) / 100) / (1 + Holes("B_UPG", 74, 5) * getLOG(save.Holes[11][round(max(0, t - 1) + 40)]) / 100)
```

#### Jar Production Line

**What it says.** Jar Production Line says the requirement to make a jar is 5% lower for each power of 10 jars made of the previous type. With 10,000,000,000 (10 to the power 10) of the previous jar made, that is 50% lower; its example of 100 jars gives 10%.

**What the code gives.** The game divides the requirement by 1 + 5% per power of 10, instead of lowering it by that percentage. With 100 of the previous jar made, the second jar type goes from 3,000 to 2,727 production, 9.1% lower instead of 10%. With 10,000,000,000 made it goes to 2,000, 33.3% lower instead of 50%. The example in the text calls the jar '10% quicker', and that wording does match the division, so the fault is only in the words '5% lower'.

Shown: 50% lower at 10,000,000,000 jars made (10% lower at 100). Applied: 33.3% lower at 10,000,000,000 jars made (9.1% lower at 100). Confidence: medium.

```
wrong: (1000 + 2000 * t) / ((1 + Holes("B_UPG", 67, 30) / 100) * (1 + Holes("B_UPG", 74, 5) * getLOG(save.Holes[11][round(max(0, t - 1) + 40)]) / 100))
right: (1000 + 2000 * t) / (1 + Holes("B_UPG", 67, 30) / 100) * max(0, 1 - Holes("B_UPG", 74, 5) * getLOG(save.Holes[11][round(max(0, t - 1) + 40)]) / 100)
```

### World 5/The Caverns/Cosmo Upgrades (1)

#### Profoun-tain

**What it says.** Each level of Profoun-tain is said to give 1.25x all coins value and 1.10x Marble rate. At its 4 levels (the limit before it is enhanced further) that reads as 1.25 four times over, 2.44x coins, and 1.46x Marble rate.

**What the code gives.** The levels are added together instead of multiplied. Every level adds 25% of the starting coin value and 10% of the starting Marble rate, so 4 levels give 2x coins and 1.4x Marbles. The first level matches the text; every later level gives less than the multiplier it promises.

Shown: 2.44x coins at 4 levels. Applied: 2x. Confidence: low.

```
wrong: (1 + 25 * Holes("CosmoBonusQTY", 0, 4) / 100)
right: pow(1.25, Holes("CosmoBonusQTY", 0, 4))
```

### World 5/The Caverns/Fountain (2)

#### Greatest Desire

**What it says.** Greatest Desire says that holding a click on a currency makes that currency worth a multiplier more when collected. The multiplier grows by 5% per level, so level 60 shows 4x.

**What the code gives.** The first six currencies get the full multiplier when desired. If the desired currency is Moolah, Shilling, Greane or Oldmoney, the code multiplies desire, base value and the total currency multiplier together and takes the square root of all of it. A 4x desire is then worth only 2x. The unlock texts of Moolah, Shilling and Greane announce a reduction of the total currency multiplier, but not of desire. Level 60 is an example; the evidence does not give the highest level.

Shown: 4x at level 60. Applied: 2x on Moolah, Shilling, Greane and Oldmoney. Confidence: high.

```
wrong: pow(Holes2("Fount_DesireMulti", 0, 0) * Holes2("Fount_CurrencyBaseValue", t, 0) * Holes2("Fount_CurrencyALLmulti", 0, 0), 0.5)
right: Holes2("Fount_DesireMulti", 0, 0) * pow(Holes2("Fount_CurrencyBaseValue", t, 0) * Holes2("Fount_CurrencyALLmulti", 0, 0), 0.5)
```

#### Stackin' Monayy

**What it says.** Stackin' Monayy says Moolah Stacks are worth a multiplier more. The multiplier grows by 1% per level, so level 100 shows 2x.

**What the code gives.** The upgrade doubles Moolah's base value at level 100, as shown. The value of a collected Moolah stack is then the square root of the base value times the total currency multiplier, so a doubled base value makes the stack worth only about 1.41x. The game announces the square root for the total currency multiplier, but not for the base value. Level 100 is an example; the evidence does not give the highest level.

Shown: 2x at level 100. Applied: 1.41x. Confidence: high.

```
wrong: pow(Holes2("Fount_DesireMulti", 0, 0) * Holes2("Fount_CurrencyBaseValue", t, 0) * Holes2("Fount_CurrencyALLmulti", 0, 0), 0.5)
right: Holes2("Fount_CurrencyBaseValue", t, 0) * pow(Holes2("Fount_DesireMulti", 0, 0) * Holes2("Fount_CurrencyALLmulti", 0, 0), 0.5)
```

### World 5/The Caverns/Gambit (2)

#### +{% Spelunking EXP Gain

**What it says.** The Gambit bonus says +{% Spelunking EXP Gain, and its value is 250, so it reads +250% at least. The bonus may show a larger number with more Gambit points.

**What the code gives.** The game divides the bonus by 100 and adds the result, 2.5, to the finished Spelunking EXP multiplier. A player with no other bonus goes from about 1x to 3.5x, which is close to the stated +250%. A player whose other bonuses make 101.4x goes to 103.9x, which is only +2.5%. The bonus stays the same 2.5 however large the rest becomes.

Shown: +250%. Applied: +2.5% on a multiplier of about 100x (101.4x to 103.9x). Confidence: high; read in the game's code.

```
wrong: max(1, Holes("GambitBonuses", 14, 0) / 100 + (…) * (…) * max(1, RandomEvent("KillroyBonuses", 5, 0)) * SkillStats("AllSkillxpMULTI") * (…)
right: max(1, (1 + Holes("GambitBonuses", 14, 0) / 100) * (…) * (…) * max(1, RandomEvent("KillroyBonuses", 5, 0)) * SkillStats("AllSkillxpMULTI") * (…)
```

#### +{% Resources from Caverns

**What it says.** The Gambit bonus says +{% Resources from Caverns, with no cavern left out. The figure grows with Gambit Points: at 1,000,000 points it shows +150%.

**What the code gives.** The bonus raises the bucket fill rate of The Well and the notes made in The Harp by the figure shown. It is not in the code that works out what a rupie from The Jars is worth, nor in the value of the coins in The Fountain. Those two get +0% however many Gambit Points the player has.

Shown: +150% in every cavern, at 1,000,000 points. Applied: +0% for rupies and Fountain coins. Confidence: high.

```
wrong: Holes.JarRupieValue: … * (1 + StampBonus("CavernRes") / 100) * (1 + Holes2("Cglunko_upgBon", 14, 0) / 100); Holes2.Fount_CurrencyALLmulti: (1 + Holes2("Fountain_BonTOT", 0, 0) / 100) * (1 + Holes2("Cglunko_upgBon", 14, 0) / 100) * …
right: the same two products, each with one more factor: * (1 + Holes("GambitBonuses", 3, 0) / 100)
```

### World 5/The Caverns/Jar Collectibles (1)

#### AMETHYST HEARTSTONE

**What it says.** The Amethyst Heartstone says all skilling caverns require {% less Resources to get opals, at 10% for each one owned. With 10 owned it shows 100% less, which reads as no resources needed.

**What the code gives.** The game divides the resources needed by 1 + figure/100 instead of taking the figure off. With 1 owned the first opal goes from 440 to 400 resources, 9.1% less instead of 10%; with 10 owned it goes to 220, 50% less instead of 100%. The figure is also added to other bonuses that lower the same requirement (two of them come from the Bolaia studies) before the division, so with those active it takes off less still. How many heartstones a player can own is not in the evidence.

Shown: 100% less with 10 owned. Applied: 50% less with 10 owned, with no other bonus to it. Confidence: medium.

```
wrong: 200 * pow(2.2, 1 + save.Holes[11][round(1 + 2 * t)]) / (1 + (Holes("JarCollectibleBonus", 5, 0) + Holes("StudyBolaiaBonuses", 1, 0) * save.Holes[11][1] + Holes("StudyBolaiaBonuses", 7, 0) * save.Holes[11][3] + (…)) / 100)
right: 200 * pow(2.2, 1 + save.Holes[11][round(1 + 2 * t)]) * max(0, 1 - Holes("JarCollectibleBonus", 5, 0) / 100) / (1 + (Holes("StudyBolaiaBonuses", 1, 0) * save.Holes[11][1] + Holes("StudyBolaiaBonuses", 7, 0) * save.Holes[11][3] + (…)) / 100)
```

### World 6/Compass (9)

#### Abomination Slayer XI

**What it says.** The upgrade says +{level}% Tempest Minimum DMG, 1% per level, with a maximum level of 999999 and no limit named. At level 100 the screen reads +100%.

**What the code gives.** Minimum damage in Tempest Form is a share of maximum damage. It starts at 20%, this upgrade adds its percentage, and the code stops the total at 70%. So the upgrade gives its full figure up to level 50 (+50%), and every level bought after that adds nothing while the shown figure keeps rising. The price grows 5.1 times per level, so it is not known whether a player can afford level 51.

Shown: +100% (level 100). Applied: +50% (level 100). Confidence: high.

```
wrong: min(0.7, 0.2 + Windwalker("CompassBonus", 70, 0) / 100)
right: 0.2 + Windwalker("CompassBonus", 70, 0) / 100
```

#### Stone Drops II

**What it says.** The compass upgrade Stone Drops II says +3% drop chance per level for Tempest Rings that give element damage, so +300% at level 100.

**What the code gives.** The game adds the upgrade's 3% per level to the drop chance of Tempest stones, not rings. At level 1 the stone drop chance goes from 0.25% to 0.2575%, and at level 100 the upgrade adds +300% to it. The drop chance of Tempest Rings stays at 0.05% whatever the upgrade's level. The upgrade's own name, Stone Drops II, fits what the code does, so the text is probably the part that is wrong.

Shown: +300% Tempest Ring drop chance at level 100. Applied: +0% Tempest Ring drop chance; +300% Tempest stone drop chance at level 100. Confidence: high.

```
wrong: 0.0025 * Windwalker("TempestAllDropBonus", 0, 0) * (1 + (Windwalker("CompassBonus", 110, 0) + (Windwalker("CompassBonus", 113, 0) + Windwalker("CompassBonus", 82, 0))) / 100)
right: text: "+{% drop chance for Tempest Stones that give element damage" (the code stays as it is)
```

#### Abomination Slayer XIV

**What it says.** The upgrade says +{level}% Multishot Chance in Tempest Mode, 1% per level, with a maximum level of 999999 and no limit named. At level 2000 the screen reads +2000%.

**What the code gives.** The code adds this upgrade to the three other sources of multishot chance (the Multishot and Tempest Accuracy III upgrades and the Elemental Mayhem talent) and stops the sum at 800%. Each full 100% is one more arrow, so 800% is 8 extra arrows. With no other source this upgrade stops counting at level 800, and with other sources it stops sooner. The shown figure keeps rising.

Shown: +2000% (level 2000). Applied: +800% (level 2000, no other source). Confidence: low.

```
wrong: min(800, Windwalker("CompassBonus", 18, 0) + (Windwalker("CompassBonus", 125, 0) + Windwalker("CompassBonus", 73, 0) + Talent(2, 426 = ELEMENTAL MAYHEM) * (Windwalker("CompassUpgTotal", 0, 0) / 100)))
right: Windwalker("CompassBonus", 18, 0) + (Windwalker("CompassBonus", 125, 0) + Windwalker("CompassBonus", 73, 0) + Talent(2, 426 = ELEMENTAL MAYHEM) * (Windwalker("CompassUpgTotal", 0, 0) / 100))
```

#### Fire Weapon Drops

**What it says.** The upgrade says +{level}% chance for Fire Tempest Weapons that drop to be more powerful, 1% per level, with a maximum level of 999999 and no limit named. At level 500 the screen reads +500%.

**What the code gives.** No chance is rolled. When the weapon drops, its Weapon Power and its Speed are each a random number multiplied by a second random number raised to the power 15, and that second number is drawn between a lowest value and 1. The upgrade only raises the lowest value: for Weapon Power from 0.8 up to at most 0.92, reached at level 240, and for Speed from 0.4 up to at most 0.7, reached at level 180. On average the Weapon Power multiplier goes from about 0.30 at level 0 to about 0.58 at level 240, and levels past 240 change nothing.

Shown: +500% (level 500). Applied: the same as +240% for Weapon Power and +180% for Speed (level 500). Confidence: low.

```
wrong: min(0.7, 0.4 + Windwalker("TempestWeaponXtraPowerChance", Windwalker("TempestWepDrop", MonsterDrops_entry2, 0), 0) / 600)
right: min(1, 0.4 + Windwalker("TempestWeaponXtraPowerChance", Windwalker("TempestWepDrop", MonsterDrops_entry2, 0), 0) / 600) (the draw cannot go above 1, so a limit stays at level 360; the Weapon Power line needs the same change, 0.92 to 1, which it reaches at level 400. A true "+N% chance" would need a roll the code does not have.)
```

#### Grass Weapon Drops

**What it says.** The upgrade says +{level}% chance for Grass Tempest Weapons that drop to be more powerful, 1% per level, with a maximum level of 999999 and no limit named. At level 500 the screen reads +500%.

**What the code gives.** No chance is rolled. When the weapon drops, its Weapon Power and its Speed are each a random number multiplied by a second random number raised to the power 15, and that second number is drawn between a lowest value and 1. The upgrade only raises the lowest value: for Weapon Power from 0.8 up to at most 0.92, reached at level 240, and for Speed from 0.4 up to at most 0.7, reached at level 180. On average the Weapon Power multiplier goes from about 0.30 at level 0 to about 0.58 at level 240, and levels past 240 change nothing.

Shown: +500% (level 500). Applied: the same as +240% for Weapon Power and +180% for Speed (level 500). Confidence: low.

```
wrong: min(0.7, 0.4 + Windwalker("TempestWeaponXtraPowerChance", Windwalker("TempestWepDrop", MonsterDrops_entry2, 0), 0) / 600)
right: min(1, 0.4 + Windwalker("TempestWeaponXtraPowerChance", Windwalker("TempestWepDrop", MonsterDrops_entry2, 0), 0) / 600) (the draw cannot go above 1, so a limit stays at level 360; the Weapon Power line needs the same change, 0.92 to 1, which it reaches at level 400. A true "+N% chance" would need a roll the code does not have.)
```

#### Ice Weapon Drops

**What it says.** The upgrade says +{level}% chance for Ice Tempest Weapons that drop to be more powerful, 1% per level, with a maximum level of 999999 and no limit named. At level 500 the screen reads +500%.

**What the code gives.** No chance is rolled. When the weapon drops, its Weapon Power and its Speed are each a random number multiplied by a second random number raised to the power 15, and that second number is drawn between a lowest value and 1. The upgrade only raises the lowest value: for Weapon Power from 0.8 up to at most 0.92, reached at level 240, and for Speed from 0.4 up to at most 0.7, reached at level 180. On average the Weapon Power multiplier goes from about 0.30 at level 0 to about 0.58 at level 240, and levels past 240 change nothing.

Shown: +500% (level 500). Applied: the same as +240% for Weapon Power and +180% for Speed (level 500). Confidence: low.

```
wrong: min(0.7, 0.4 + Windwalker("TempestWeaponXtraPowerChance", Windwalker("TempestWepDrop", MonsterDrops_entry2, 0), 0) / 600)
right: min(1, 0.4 + Windwalker("TempestWeaponXtraPowerChance", Windwalker("TempestWepDrop", MonsterDrops_entry2, 0), 0) / 600) (the draw cannot go above 1, so a limit stays at level 360; the Weapon Power line needs the same change, 0.92 to 1, which it reaches at level 400. A true "+N% chance" would need a roll the code does not have.)
```

#### Multishot

**What it says.** The upgrade says +{5 x level}% chance to shoot multiple arrows in Tempest Form, with a maximum level of 999999 and no limit named. At level 200 the screen reads +1000%.

**What the code gives.** The code adds this upgrade to the three other sources of multishot chance (the Abomination Slayer XIV and Tempest Accuracy III upgrades and the Elemental Mayhem talent) and stops the sum at 800%. Each full 100% is one more arrow, so 800% is 8 extra arrows. With no other source this upgrade stops counting at level 160, and with other sources it stops sooner. The shown figure keeps rising by 5% per level.

Shown: +1000% (level 200). Applied: +800% (level 200, no other source). Confidence: low.

```
wrong: min(800, Windwalker("CompassBonus", 18, 0) + (Windwalker("CompassBonus", 125, 0) + Windwalker("CompassBonus", 73, 0) + Talent(2, 426 = ELEMENTAL MAYHEM) * (Windwalker("CompassUpgTotal", 0, 0) / 100)))
right: Windwalker("CompassBonus", 18, 0) + (Windwalker("CompassBonus", 125, 0) + Windwalker("CompassBonus", 73, 0) + Talent(2, 426 = ELEMENTAL MAYHEM) * (Windwalker("CompassUpgTotal", 0, 0) / 100))
```

#### Tempest Accuracy III

**What it says.** The upgrade says +{level}% accuracy and +{level}% Multishot chance in Tempest Form, with a maximum level of 999999 and no limit named. At level 2000 the screen reads +2000% for both.

**What the code gives.** The code adds this upgrade to the three other sources of multishot chance (the Multishot and Abomination Slayer XIV upgrades and the Elemental Mayhem talent) and stops the sum at 800%. Each full 100% is one more arrow, so 800% is 8 extra arrows. With no other source the multishot half stops counting at level 800, and with other sources it stops sooner. The accuracy half has no such limit in the evidence.

Shown: +2000% multishot (level 2000). Applied: +800% multishot (level 2000, no other source). Confidence: low.

```
wrong: min(800, Windwalker("CompassBonus", 18, 0) + (Windwalker("CompassBonus", 125, 0) + Windwalker("CompassBonus", 73, 0) + Talent(2, 426 = ELEMENTAL MAYHEM) * (Windwalker("CompassUpgTotal", 0, 0) / 100)))
right: Windwalker("CompassBonus", 18, 0) + (Windwalker("CompassBonus", 125, 0) + Windwalker("CompassBonus", 73, 0) + Talent(2, 426 = ELEMENTAL MAYHEM) * (Windwalker("CompassUpgTotal", 0, 0) / 100))
```

#### Wind Weapon Drops

**What it says.** The upgrade says +{level}% chance for Wind Tempest Weapons that drop to be more powerful, 1% per level, with a maximum level of 999999 and no limit named. At level 500 the screen reads +500%.

**What the code gives.** No chance is rolled. When the weapon drops, its Weapon Power and its Speed are each a random number multiplied by a second random number raised to the power 15, and that second number is drawn between a lowest value and 1. The upgrade only raises the lowest value: for Weapon Power from 0.8 up to at most 0.92, reached at level 240, and for Speed from 0.4 up to at most 0.7, reached at level 180. On average the Weapon Power multiplier goes from about 0.30 at level 0 to about 0.58 at level 240, and levels past 240 change nothing.

Shown: +500% (level 500). Applied: the same as +240% for Weapon Power and +180% for Speed (level 500). Confidence: low.

```
wrong: min(0.7, 0.4 + Windwalker("TempestWeaponXtraPowerChance", Windwalker("TempestWepDrop", MonsterDrops_entry2, 0), 0) / 600)
right: min(1, 0.4 + Windwalker("TempestWeaponXtraPowerChance", Windwalker("TempestWepDrop", MonsterDrops_entry2, 0), 0) / 600) (the draw cannot go above 1, so a limit stays at level 360; the Weapon Power line needs the same change, 0.92 to 1, which it reaches at level 400. A true "+N% chance" would need a roll the code does not have.)
```

### World 6/Emperor (1)

#### $% cheaper Farming Upgrades

**What it says.** The Emperor bonus for farming says $% cheaper Farming Upgrades. After the first award, worth 20 points, the screen shows 20% cheaper.

**What the code gives.** The game turns the bonus's points into a discount of points / (points + 100). With 20 points the cost falls by 16.7%, not the 20% the screen shows, because the screen works out (points + 4) / (points + 100). With 140 points, after seven awards, the screen shows 60% and the cost falls by 58.3%. With no points at all the screen's formula gives 4% while the cost is not lowered.

Shown: 20% cheaper at 20 points (60% at 140 points). Applied: 16.7% cheaper at 20 points (58.3% at 140 points). Confidence: high.

```
wrong: floor((Thingies("EmperorBon", i, 0) + 4) / (Thingies("EmperorBon", i, 0) + 100) * 1000) / 10
right: floor(Thingies("EmperorBon", i, 0) / (Thingies("EmperorBon", i, 0) + 100) * 1000) / 10
```

### World 6/Farming/Crop Scientist (1)

#### +{ Critters

**What it says.** The Crop Scientist bonus says +{ Critters, and the screen fills in 0.1 for every crop found, times the Crop Scientist multiplier. With 250 crops found and a multiplier of 1 it reads +25 Critters, and no limit is named.

**What the code gives.** Where the bonus is added to the critters a trap gives, the code counts at most 20 of it. With a multiplier of 1 that is reached at 200 crops found, and sooner when other bonuses raise the multiplier. From then on the screen's figure keeps rising and the traps give no more.

Shown: +25 critters (250 crops, multiplier 1). Applied: +20 critters (250 crops, multiplier 1). Confidence: high.

```
wrong: min(20, FarmingStuffs("CropSCbonus", 6, 0))
right: FarmingStuffs("CropSCbonus", 6, 0)
```

### World 6/Farming/Farming Market (2)

#### RANK BOOST

**What it says.** The farming market upgrade RANK BOOST says plots earn +3% more Rank XP per level when a crop is collected, so +1500% at its last level, 500, which is 16x.

**What the code gives.** When a crop is collected the game multiplies the plot's rank EXP by the upgrade's percentage. The same product also holds the general rank EXP multiplier, and that one already includes the upgrade, in a sum with three other bonuses. At level 500 with none of the others the gain is 16 times 16, which is 256x instead of 16x. The more the three others give, the less the second time adds. The player gets more than is written, not less.

Shown: +1500% (16x) at level 500. Applied: 256x at level 500 with no other rank EXP bonus (16 x 16). Confidence: high; read in the game's code.

```
wrong: (1 + FarmingStuffs("BasketUpgQTY", 0, 7) / 100) * (…) * (save.FarmPlot[floor(this._DN1)][0] + 1) * FarmingStuffs("OGmulti", this._DN1, 0) * (…) * max(1, FarmingStuffs("LandRankEXPmulti", 0, 0))
right: (…) * (save.FarmPlot[floor(this._DN1)][0] + 1) * FarmingStuffs("OGmulti", this._DN1, 0) * (…) * max(1, FarmingStuffs("LandRankEXPmulti", 0, 0))
```

#### PRODUCT DOUBLER

**What it says.** PRODUCT DOUBLER says it gives a chance for crops to be worth 2x when collected, 3% per level. At its last level, 500, it shows +1500% chance, which can only be read as always 2x.

**What the code gives.** A chance above 100% is not wasted. The game divides the chance by 100, adds a random number between 0 and 1, and rounds 1 plus that down, so every full 100% adds another whole crop value. At level 100 (300%) crops are worth 4x, and at level 500 (1500%) they are worth 16x, not 2x. The text never says that the chance goes past the double.

Shown: 2x. Applied: 16x at level 500. Confidence: medium.

```
wrong: max(1, floor(1 + (randomFloat() + (FarmingStuffs("BasketUpgQTY", 0, 5) + …) / 100)))
right: min(2, max(1, floor(1 + (randomFloat() + (FarmingStuffs("BasketUpgQTY", 0, 5) + …) / 100))))
```

### World 6/Grimoire (1)

#### Ribbon Winning

**What it says.** The upgrade says +{% chance for rare quality on Daily Ribbons, 1% per level to level 50. The Writhing Grimoire upgrade multiplies it by up to 1.5, so at level 50 the screen can read +75%.

**What the code gives.** A ribbon has a 10% chance of its own, the upgrade adds its percentage, and one bundle adds 15 more. The code stops the total at 65%, so this upgrade can add 55 percentage points at most, or 40 with the bundle. At level 50 without Writhing Grimoire and without the bundle it is right (60% in total). It falls short once Writhing Grimoire passes 1.1x, or from 41% shown when the bundle is owned.

Shown: +75% (level 50, Writhing Grimoire level 50). Applied: +55% (same levels, no bundle). Confidence: high.

```
wrong: min(0.65, 0.1 + (Summoning("GrimoireUpgBonus", 5, 0) + 15 * save.BundlesReceived.bun_v) / 100)
right: min(1, 0.1 + (Summoning("GrimoireUpgBonus", 5, 0) + 15 * save.BundlesReceived.bun_v) / 100)
```

### World 6/Orblet Market (1)

#### BARGAIN

**What it says.** The BARGAIN upgrade says all Masterclass upgrades cost 10% less for each level. At its last level, 25, the text reads 250% less than before.

**What the code gives.** The code divides the cost by 1 + value/100, where value is 10 for each level bought. At level 1 the cost falls by 9.1% and not 10%. At level 25 the value is 250, so the cost is divided by 3.5, which is 71.4% less. A cut of 250% is impossible, so the text can never be right from level 10 on.

Shown: 250% less at level 25. Applied: 71.4% less at level 25 (cost x 0.2857). Confidence: medium.

```
wrong: 1 / (1 + Thingies("OrbletMarketBonus", 7, 0) / 100)
right: max(0, 1 - Thingies("OrbletMarketBonus", 7, 0) / 100)
```

### World 6/Royal Armory (3)

#### Parchment of Enchantment

**What it says.** Parchment of Enchantment says Verminous Rats now have a 1 in $ chance to drop Parchments of Enchantment. A player reads this as the upgrade that starts the drop: none before it, 1 in 1,000 once it is bought.

**What the code gives.** The rule for the drop chance gives 1 in 1,000 when the upgrade is owned and also 1 in 1,000 when it is not. The code for a killed rat checks the character's class and then rolls against that chance; it has no check for this upgrade in what the evidence shows. So the rats can drop parchments before the upgrade is bought, and buying it does not change the chance by itself. What it does do is let the other parchment bonuses count, since they are only added on the owned side. What happens after a successful roll is not in the evidence.

Shown: 0 before buying, 1 in 1,000 after. Applied: 1 in 1,000 before buying, 1 in 1,000 after. Confidence: high; read in the game's code.

```
wrong: if RoyalG("ArmoryUpgBonus", 37, 0) >= 1 then 0.001 * (…) else 0.001
right: if RoyalG("ArmoryUpgBonus", 37, 0) >= 1 then 0.001 * (…) else 0
```

#### Royal Marble

**What it says.** Royal Marble says mobs in maps with outposts have a 1 in $ chance to drop Marble. At level 1 with no other marble bonus the screen writes 1 in 990, whichever world the player is in.

**What the code gives.** The odds depend on the world: the base is 1 in 1,000 + 300 times the square of the world's number, counted from 0 for the first world. The screen always works it out for 0, but the drop uses the number of the map the player is on. In the seventh world (number 6) the base is 1 in 11,800, so at level 1 the real odds are 1 in 11,683 and not 1 in 990. In the first world the screen is right. The drop roll is also multiplied by 100 less a saved count, never below 1; what that count holds is not in the evidence, and while it is under 99 the drop is likelier than these odds.

Shown: 1 in 990 (level 1). Applied: 1 in 11,683 in the seventh world (level 1). Confidence: high; read in the game's code.

```
wrong: CommaNotation(1 / RoyalG("MarbleDrop", 0, 0))
right: CommaNotation(1 / RoyalG("MarbleDrop", floor(save.CurrentMap / 50), 0))
```

#### Trading Rank

**What it says.** The upgrade Trading Rank says each Trading Rank of an Outpost gives +1 PTS for Upgrades. Once owned, the screen adds that you get 1 additional PTS every so many ranks: every 10 ranks at level 1 and every 5 ranks at level 6.

**What the code gives.** The code gives the additional points for ranks as the screen says. It then also adds 10 PTS to every outpost as soon as the upgrade has at least 1 level, whatever the outpost's rank. An outpost at rank 20 with the upgrade at level 6 gets 4 additional PTS for its ranks plus the unmentioned 10, so 14. The flat 10 does not grow with the upgrade's level.

Shown: 4 additional PTS at level 6 and Trading Rank 20. Applied: 14 additional PTS (4 + 10). Confidence: low.

```
wrong: cache.DNSM.rArmoryPTS += 10
right: (the line removed, or the text extended with: and +10 PTS)
```

### World 6/Sneaking (5)

#### Charming Symbols

**What it says.** Charming Symbols says }x chance to find rarer symbols, 2% per level. At level 50 its value is 100 and the screen shows 2x.

**What the code gives.** A symbol is made rarer by a row of rolls, each tried only if the one before it hit. The screen shows 1 + value / 100, but the first roll uses value / 150 and the later ones value / 200. At level 50 the first step up is 1.67x as likely, not 2x, and each later roll by itself is 1.5x as likely. Because the rolls follow one another, the second step up is 2.5x as likely overall and the third 3.75x.

Shown: 2x at level 50. Applied: 1.67x for the first step. Confidence: high.

```
wrong: randomFloat() < 0.1 * (1 + Ninja("NLbonuses", 20, 0) / 150)
right: randomFloat() < 0.1 * (1 + Ninja("NLbonuses", 20, 0) / 100)
```

#### Taunting Mark

**What it says.** The Taunting Mark charm says it takes a percentage off the time a ninja stays knocked out (KO time). At charm level 100 the text reads 40.67%.

**What the code gives.** The code divides the two-hour KO time (7,200 seconds) by 1 + value/100. At charm level 100 that leaves 5,118 seconds, which is 28.9% less and not 40.67%. The value shares its sum with a Jade upgrade that also shortens KO time, so it takes off less still when that upgrade is owned. The highest charm level a player can reach is not in the evidence, so level 100 is an example.

Shown: 40.67% less KO time at level 100. Applied: 28.9% less KO time (7,200 s to 5,118 s). Confidence: medium.

```
wrong: return 7200 / (1 + (Ninja("NLbonuses", 15, 0) + Ninja("NinjaBonus", t, 1)) / 100)
right: return 7200 * (1 - Ninja("NinjaBonus", t, 1) / 100) / (1 + Ninja("NLbonuses", 15, 0) / 100)
```

#### Gold Coupon

**What it says.** The Gold Coupon charm says all Ninja Knowledge upgrades are a percentage cheaper while it is in the inventory. At charm level 100 the text reads 49% cheaper.

**What the code gives.** The code divides the Jade cost by 1 + value/100. At charm level 100 the cost is divided by 1.49, so it falls by 32.9% and not 49%. The gap grows with the level: at level 1 the text reads 4.24% and the cost falls by 4.07%. The highest charm level a player can reach is not in the evidence, so level 100 is an example.

Shown: 49% cheaper at level 100. Applied: 32.9% cheaper (cost x 0.671). Confidence: medium.

```
wrong: 1 / (1 + Ninja("NinjaBonus", 11, -1) / 100)
right: (1 - Ninja("NinjaBonus", 11, -1) / 100)
```

#### Cheaper Bargain

**What it says.** Cheaper Bargain says the cost of the 'Way of Bargain' upgrade goes up a number of times slower. The number is 1 + level/100, so at level 100 the screen reads 2x slower.

**What the code gives.** The code divides the part of the cost that grows by 1 + level/1500 and not by 1 + level/100. At level 100 that is 1.067 times slower. Each level of 'Way of Bargain' then raises its cost by about 12.2% instead of 13%, where 2x slower would be 6.5%. The upgrade needs level 1,500 to do what the screen shows at level 100. The highest level a player can buy is not in the evidence, so level 100 is an example.

Shown: 2x slower at level 100. Applied: 1.067x slower at level 100. Confidence: medium.

```
wrong: (NinjaUpg_entry2 - 1) / (1 + Ninja("NLbonuses", 26, 0) / 1500)
right: (NinjaUpg_entry2 - 1) / (1 + Ninja("NLbonuses", 26, 0) / 100)
```

#### Cheaper Stealth

**What it says.** Cheaper Stealth says the cost of the 'Way of Stealth' upgrade goes up a number of times slower. The number is 1 + level/100, so at level 100 the screen reads 2x slower.

**What the code gives.** The code divides the part of the cost that grows by 1 + level/1500 and not by 1 + level/100. At level 100 that is 1.067 times slower. Each level of 'Way of Stealth' then raises its cost by 7.5% instead of 8%, where 2x slower would be 4%. The upgrade needs level 1,500 to do what the screen shows at level 100. The highest level a player can buy is not in the evidence, so level 100 is an example.

Shown: 2x slower at level 100. Applied: 1.067x slower at level 100. Confidence: medium.

```
wrong: (NinjaUpg_entry2 - 1) / (1 + Ninja("NLbonuses", 18, 0) / 1500)
right: (NinjaUpg_entry2 - 1) / (1 + Ninja("NLbonuses", 18, 0) / 100)
```

### World 6/Sneaking/Jade Emporium (1)

#### Optimal Optometry

**What it says.** Optimal Optometry says Kaleidoscopes have a 1.06x larger boost to the magnifiers next to them. From the starting boost of 30% that would make 31.8%.

**What the code gives.** The code adds 6 percentage points to the Kaleidoscope's boost instead of multiplying it by 1.06. With no other Kaleidoscope upgrade the boost goes from 30% to 36%, which is 1.2x larger, so the player gets more than the text says. Other upgrades add to the same boost, and the 6 points are worth exactly 1.06x only when the boost is already 100%; above that they are worth less.

Shown: 31.8% boost (1.06x of 30%). Applied: 36% boost (1.2x of 30%). Confidence: low.

```
wrong: return (30 + (ResearchStuff("Grid_Bonus", 52, 0) + (ResearchStuff("Grid_Bonus", 72, 0) + (6 * Ninja("EmporiumBonus", 46, 0) + JellyOperation("RoG_BonusQTY", 25, 0))))) / 100
right: return (30 + (ResearchStuff("Grid_Bonus", 52, 0) + (ResearchStuff("Grid_Bonus", 72, 0) + JellyOperation("RoG_BonusQTY", 25, 0)))) * (1 + 6 * Ninja("EmporiumBonus", 46, 0) / 100) / 100
```

### World 6/Summoning (5)

#### Jeweled Cards

**What it says.** The Summoning upgrade Jeweled Cards says it gives a chance to draw a Jeweled variant of any card, 6% for each level. At its last level, 3, it shows 18%.

**What the code gives.** When a card is drawn, the game takes the upgrade's value as the chance but never lets it pass 15%. Levels 1 and 2 give the 6% and 12% they show. Level 3 shows 18% and gives 15%, so that level adds 3% rather than 6%. Anything that raises the upgrade's value further is shown but gives nothing more.

Shown: 18%. Applied: 15%. Confidence: high.

```
wrong: randomFloat() < min(0.15, 0.01 * Summoning("SummUpgBonus", 32, 0))
right: randomFloat() < 0.01 * Summoning("SummUpgBonus", 32, 0)
```

#### Luck of the Draw

**What it says.** All special units are more likely to be drawn instead of slime. The upgrade is worth 2 per level, which the code uses as 2%, so level 10 is 1.2 times as likely (before anything that raises the upgrade itself).

**What the code gives.** The game draws a unit by testing seven special units in turn, each with its own chance. Only the first three (the code's unit types 4, 3 and 5, with chances of 7%, 4% and 5%) are multiplied by the upgrade. The other four (types 2, 1, 6 and 7, with 3%, 5%, 4% and 2%) keep the same chance at every level. At level 10 type 4 goes from 7% to 8.4%, while type 2 stays at 3%. The evidence does not name the units behind these type numbers.

Shown: 1.2x for all seven special units at level 10. Applied: 1.2x for three units, 1x (no change) for the other four. Confidence: high.

```
wrong: else if randomFloat() < 0.03 and save.Summon[0][36] >= 1 then 2 else if randomFloat() < 0.05 and save.Summon[0][45] >= 1 then 1 else if randomFloat() < 0.04 and save.Summon[0][69] >= 1 then 6 else if randomFloat() < 0.02 and save.Summon[0][71] >= 1 then 7 else 0
right: else if randomFloat() < 0.03 * (1 + Summoning("SummUpgBonus", 19, 0) / 100) and save.Summon[0][36] >= 1 then 2 else if randomFloat() < 0.05 * (1 + Summoning("SummUpgBonus", 19, 0) / 100) and save.Summon[0][45] >= 1 then 1 else if randomFloat() < 0.04 * (1 + Summoning("SummUpgBonus", 19, 0) / 100) and save.Summon[0][69] >= 1 then 6 else if randomFloat() < 0.02 * (1 + Summoning("SummUpgBonus", 19, 0) / 100) and save.Summon[0][71] >= 1 then 7 else 0
```

#### <x Winner Bonuses

**What it says.** This summoning win bonus says "<x Winner Bonuses", a multiplier on the winner bonuses, where < is its size. With 50 points of it the player would expect every winner bonus to be 1.5x.

**What the code gives.** The code leaves this bonus out for winner bonuses 19, 20, 22 and 24, which stay exactly as they were. For the rest it adds the points to a percentage shared with an artifact, a task, two achievements, the Emperor bonus and a set bonus. With 10% already there from the task, 50 points take a bonus from 385 to 560, which is 1.45x and not 1.5x. The names of bonuses 19, 20, 22 and 24 are not in the evidence, nor is the screen code that fills in <.

Shown: 1.5x on every winner bonus at 50 points. Applied: 1x on winner bonuses 19, 20, 22 and 24; 1.45x on the others beside a 10% task bonus. Confidence: high.

```
wrong: elif t in (20, 22, 24, 31):
    return cache.DNSM.SummWinBonus[floor(t)]
… * (1 + (…6 other terms… + Summoning("WinBonus", 31, 0)) / 100)
right: elif t == 31:
    return cache.DNSM.SummWinBonus[floor(t)]
elif t in (20, 22, 24):
    return cache.DNSM.SummWinBonus[floor(t)] * (1 + Summoning("WinBonus", 31, 0) / 100)
… * (1 + (…6 other terms…) / 100) * (1 + Summoning("WinBonus", 31, 0) / 100) (also for bonus 19)
```

#### Merciless Units

**What it says.** Merciless Units says it raises the damage of all summoned units by a brand new multiplier of +{%, where { is 8 per level. At level 10 that is a separate 1.80x.

**What the code gives.** The code adds this upgrade's percentage to that of other summoning damage upgrades and applies them as one multiplier. If the others give 100% (an example figure), level 10 takes unit damage from 2.0 to 2.8, which is 1.4x and not 1.8x. It gives the full 1.80x only while those other upgrades are at 0. The more they are levelled, the less this one multiplies.

Shown: 1.80x at level 10. Applied: 1.40x at level 10 beside other upgrades worth 100%. Confidence: medium.

```
wrong: (1 + (Summoning("SummUpgBonus", 51, 0) + (…)) / 100)
right: (1 + Summoning("SummUpgBonus", 51, 0) / 100) * (1 + (…) / 100)
```

#### Unit Blood

**What it says.** Unit Blood says it raises the HP of all summoned units by a brand new multiplier of +{%, where { is 10 per level. At level 10 that is a separate 2x.

**What the code gives.** The code adds this upgrade's percentage to that of other summoning health upgrades and applies them as one multiplier. If the others give 140% (what the reader's Undying Units gives at level 10), level 10 of Unit Blood takes that multiplier from 2.4x to 3.4x, which is 1.42x and not 2x. It is a separate 2x only while the others are at 0. The whole unit's HP rises from 4.4 to 5.4 in that example, because 2 points of base HP are not multiplied at all.

Shown: 2x at level 10. Applied: 1.42x at level 10 beside other upgrades worth 140%. Confidence: medium.

```
wrong: (1 + (Summoning("SummUpgBonus", 50, 0) + (…)) / 100)
right: (1 + Summoning("SummUpgBonus", 50, 0) / 100) * (1 + (…) / 100)
```

### World 7/Jelly Operation (4)

#### Demonicle

**What it says.** Demonicle says the first 5 upgrades in the Royal Armory are 50% cheaper, so each of the first 5 in the list should cost half.

**What the code gives.** The Armory passes an upgrade's place in the list to the price rule. The discount then looks that number up as if it were the upgrade's own number, so it reaches the wrong upgrades: places 2, 3 and 5 cost the same with and without it. A number that is not in the list counts twice, so places 6 to 9 get the bonus doubled. The price is also divided by 1 + the bonus/100, which takes off less than the figure. Demonicle's 50% makes places 6 to 9 half price and place 10 a third cheaper, and does nothing for the upgrades it names.

Shown: 50% off places 1 to 5. Applied: 0% off places 2, 3 and 5; 50% off places 6 to 9. Confidence: medium; read in the game's code.

```
wrong: Math.ceil((5 - Research[43].indexOf("" + t)) / 5) * RoG_BonusQTY(11)      // t is already the place in the list
right: (t < 5 ? 1 : 0) * RoG_BonusQTY(11)
```

#### Crescent Bling

**What it says.** Crescent Bling says all Sushi upgrades are 25% cheaper, so a price of 12 should become 9.

**What the code gives.** The game divides the price of a Sushi upgrade by 1.25 instead of taking 25% off. A price of 12 becomes 9.6, which is 20% off. The bonus is a single unlock with one figure, so the gap is the same for every Sushi upgrade.

Shown: 25% off. Applied: 20% off. Confidence: medium.

```
wrong: (1 / (1 + JellyOperation("RoG_BonusQTY", 18, 0) / 100))
right: (1 - JellyOperation("RoG_BonusQTY", 18, 0) / 100)
```

#### Pair

**What it says.** Pair says the first 10 upgrades in the Royal Armory are an extra 30% cheaper. The first 5 should then be 80% cheaper together with Demonicle's 50%, and the next 5 should be 30% cheaper.

**What the code gives.** The Armory passes an upgrade's place in the list to the price rule. The discount then looks that number up as if it were the upgrade's own number, so it reaches the wrong upgrades: places 2, 3 and 5 cost the same with and without it. A number that is not in the list counts twice, so places 6 to 9 get the bonus doubled. The price is also divided by 1 + the bonus/100, which takes off less than the figure. Pair's 30% has the same fault over the first 10 upgrades.

Shown: 30% off places 1 to 10. Applied: 0% off places 2, 3 and 5; counted twice at places 6 to 9. Confidence: medium; read in the game's code.

```
wrong: Math.ceil((10 - Research[43].indexOf("" + t)) / 10) * RoG_BonusQTY(26)
right: (t < 10 ? 1 : 0) * RoG_BonusQTY(26)
```

#### Mongo

**What it says.** Mongo says all Summoning upgrades are 200% cheaper. Read literally that is more than the whole price, so upgrades would be free.

**What the code gives.** The game divides the price of a Summoning upgrade by 1 + 200/100, which is 3. A price of 10 becomes 3.33, so the player gets 66.7% off and still pays a third. The bonus is a single unlock with one figure, so this is the same for every Summoning upgrade.

Shown: 200% off. Applied: 66.7% off. Confidence: medium.

```
wrong: (1 / (1 + JellyOperation("RoG_BonusQTY", 27, 0) / 100))
right: max(0, 1 - JellyOperation("RoG_BonusQTY", 27, 0) / 100)
```

### World 7/Legend Talents (1)

#### Skillium Fancyson

**What it says.** Skillium Fancyson says it multiplies the EXP gain of all skills except Research and the third World 7 skill. At its last level, 4, it shows 4x.

**What the code gives.** The multiplier is one factor of a shared 'all skill EXP multiplier', and each skill's own EXP rule has to include that shared multiplier. Mining, Choppin, Fishing, Catching, Trapping, Worship, Cooking, Breeding, Sailing and Spelunking were run and go up 4 times at level 4. Smithing, Alchemy and Construction EXP leave the shared multiplier out, so they stay at 1x at every level. The text does not name these three as exceptions.

Shown: 4x EXP for Smithing, Alchemy and Construction at level 4. Applied: 1x (no change) for Smithing, Alchemy and Construction. Confidence: high.

```
wrong: elif e == 5:
    return 1 + SkillStats("AllSkillxpz") / 100 + (…10 other terms… + cache.DNSM.AlchBubbles.AlchemyACTIVE) / 100
right: elif e == 5:
    return SkillStats("AllSkillxpMULTI") * (1 + SkillStats("AllSkillxpz") / 100 + (…10 other terms… + cache.DNSM.AlchBubbles.AlchemyACTIVE) / 100)
(and the same factor in the Smithing and Construction EXP rules)
```

### World 7/Luminous Menagerie (2)

#### Slow Roast Wiz starts at { sec every wave

**What it says.** The boost says Slow Roast Wiz starts at { sec every wave, 600 seconds per level, and names no limit. At level 30 the screen reads 18000 sec.

**What the code gives.** The code sets the starting time to the boost's figure but never above 14400 seconds, which is 4 hours. That is reached at level 24, and levels after that raise the shown figure only. The evidence names no last level for the boost.

Shown: 18000 sec (level 30). Applied: 14400 sec (level 30). Confidence: high.

```
wrong: min(14400, MenagerieStuff("BoostQTY", 15, 0))
right: MenagerieStuff("BoostQTY", 15, 0)
```

#### }x cheaper summoning upgrades per 50 upg LVs

**What it says.** The boost says summoning upgrades are }x cheaper for every 50 upgrade levels, where the number is 1 + the boost's level. At level 60 it reads 61x, and no limit is named.

**What the code gives.** The code divides an upgrade's cost by this number once for every 50 levels the upgrade has, but it counts the number as at most 50. The figure is right up to boost level 49 (50x), and later levels change nothing. The price of the boost grows 2.1 times per level, so it is not known whether a player can get past level 49.

Shown: 61x cheaper (level 60). Applied: 50x cheaper (level 60). Confidence: high.

```
wrong: min(50, 1 + MenagerieStuff("BoostQTY", 7, 0) / 100)
right: (1 + MenagerieStuff("BoostQTY", 7, 0) / 100)
```

### World 7/Meritocracy (2)

#### Multiplies Class EXP gain by }x

**What it says.** The meritocracy bonus says it multiplies Class EXP gain by 2.5x, for every player while it is active.

**What the code gives.** The game puts this bonus in one product with the superbit Classy Discoveries, which counts as 1 when the player owns it and 0 when not. Without that superbit the whole product is 0, and the game then uses 1 instead, so the meritocracy bonus gives nothing. Only players who have bought Classy Discoveries get the 2.5x.

Shown: 2.5x. Applied: 1x without the superbit Classy Discoveries. Confidence: high; read in the game's code.

```
wrong: max(1, pow(1.03, len(save.Spelunk[6])) * GamingStatType("SuperBitType", 24, 0) * (1 + Summoning2("MeritocBonusz", 27, 0) / 100))
right: max(1, pow(1.03, len(save.Spelunk[6])) * GamingStatType("SuperBitType", 24, 0)) * (1 + Summoning2("MeritocBonusz", 27, 0) / 100)
```

#### Multiplies your chance to get Double Snail Mail each day by }x

**What it says.** The meritocracy bonus says it multiplies the chance to get Double Snail Mail each day by 2.5x. The usual amount would stay the same and a double would come more often.

**What the code gives.** The game multiplies the day's amount of Snail Mail itself by 2.5, together with a random part, and then rounds it down. With no other bonus a player gets 1 mail a day without it and 2, 3 or 4 mails with it, 3.2 on average. Every day is better, also a day on which nothing was doubled, so it is not a chance. The same bonus also passes the double that the text names.

Shown: 2.5x the chance of a double. Applied: the amount itself multiplied, 3.2 mails on average for 1. Confidence: low.

```
wrong: save.Gaming[13] += floor((1 + Summoning2("MeritocBonusz", 2, 0) / 100) * (…) * …)
right: save.Gaming[13] += floor((…) * …) * (if randomFloat() < <the chance of a double> * (1 + Summoning2("MeritocBonusz", 2, 0) / 100) then 2 else 1) (the evidence holds no such chance)
```

### World 7/Minehead (1)

#### Crown Craze

**What it says.** The upgrade says it boosts the odds of revealing Blue Crown backgrounds by }x, which is 1 + 1% per level. At its last level, 100, the screen reads 2x.

**What the code gives.** A tile has a 6.67% chance of a Blue Crown, and the code multiplies it by the shown number but stops at 10%. Ten percent is 1.5 times the starting chance and is reached at level 50. Levels 51 to 100 raise the shown figure and change nothing.

Shown: 2x (level 100). Applied: 1.5x (level 100). Confidence: high.

```
wrong: min(0.1, 0.06666666666666667 * (1 + Minehead("UpgradeQTY", 15, 0) / 100))
right: 0.06666666666666667 * (1 + Minehead("UpgradeQTY", 15, 0) / 100)
```

### World 7/Research (1)

#### Revival of the Undead Battalion

**What it says.** The research square says boats at LV 400+ become the Undead Battalion: they find 3x more Treasure, are 3x faster and have 3x higher Artifact Find Chance. It has one level and lists only those three effects.

**What the code gives.** The three stated effects are given. The code puts them in one shared boat multiplier, and Captain EXP uses that multiplier too. So captains on such a boat also earn 3x EXP, which the text does not tell the player.

Shown: no Captain EXP bonus named (level 1). Applied: 3x Captain EXP (level 1, boat at LV 400). Confidence: medium.

```
wrong: (1 + 2 * max(0, min(1, floor((save.Boats[floor(i)][3] + save.Boats[floor(i)][5] + 99600) / 100000) * ResearchStuff("Grid_Bonus", 105, 1))))
right: The code can stay; the text needs the fourth effect: "These boats find 3x more Treasure, are 3x faster, have 3x higher Artifact Find Chance, and give 3x Captain EXP!"
```

### World 7/Spelunking/Spelunking Lore (1)

#### Kelp Primeval

**What it says.** The first bonus of the Kelp Primeval chapter says }x Total Spelunking POW. At level 100 the screen shows 0.28x, which reads as losing most of the power.

**What the code gives.** The number starts near 0 and grows slowly with the level: 10 * level / (level + 3500). The game uses it only when it is above 1, and otherwise uses 1. At level 100 the power is therefore unchanged, 1x, not 0.28x. The bonus does nothing at all until level 389, which the text never says; from there the shown multiplier is the real one. This is without the artifact that makes this chapter bonus stronger, with which 1x is reached earlier.

Shown: 0.28x at level 100. Applied: 1x until level 389. Confidence: low.

```
wrong: max(1, Spelunk("ChapterBonus", 5, 0))
right: (1 + Spelunk("ChapterBonus", 5, 0)), with the screen showing the same 1 + value
```

### World 7/Spelunking/Spelunking Shop (2)

#### Doublethink Memory

**What it says.** Each level gives 1% chance to get two elixir uses from a Memorized Elixir instead of one, so level 99 of 100 shows a 99% chance.

**What the code gives.** The game works out the number of uses as 1 plus the upgrade's percentage divided by 100, rounded down, and never rolls a chance. At level 99 that is 1.99, rounded down to 1, so the player always gets one use. Only at the last level, 100, does it reach 2, and then the second use is certain. Levels 1 to 99 therefore do nothing by themselves.

Shown: 99% chance of a second use at level 99. Applied: 0% (always one use); 100% at level 100. Confidence: high.

```
wrong: while n < floor(1 + Spelunk("ShopUpgBonus", 58, 0) / 100):
right: while n < floor(1 + randomFloat() + Spelunk("ShopUpgBonus", 58, 0) / 100):
```

#### Amber Mitosis

**What it says.** Amber Mitosis says objects now have a {% chance to drop double amber, 1% per level. At its last level, 40, it shows 40%.

**What the code gives.** The game adds a fixed 5% to the upgrade's figure, so the chance is 45% at level 40 and 6% at level 1, where the text says 1%. The 5% is there even without the upgrade, so objects can already drop double amber before it is bought. The text mentions neither.

Shown: 40% at level 40. Applied: 45%. Confidence: medium.

```
wrong: (5 + (Spelunk("ShopUpgBonus", 42, 0) + …)) / 100
right: (Spelunk("ShopUpgBonus", 42, 0) + …) / 100
```

### World 7/Sushi Station (5)

#### Fuel Capacity I

**What it says.** Fuel Capacity I says +50 max Fuel Capacity per level, a plain amount.

**What the code gives.** The code reads the 50 as a percentage and adds it to the percentages of the other fuel capacity upgrades. The base capacity they raise is 200, so one level gives 100 more fuel and not 50: twice the figure. A knowledge bonus raises that base, and a bundle, an event shop item and the later upgrades' multipliers come on top, so for most players one level gives still more.

Shown: +50 fuel capacity at level 1. Applied: +100 fuel capacity at level 1 on the bare base of 200. Confidence: high.

```
wrong: (1 + (…4 other terms… + SushiStuff("UpgradeQTY", 1, 0)) / 100)
right: (1 + (…4 other terms…) / 100), with SushiStuff("UpgradeQTY", 1, 0) added to the base: (200 + SushiStuff("KnowledgeBonusTOT", 3, 0) + SushiStuff("UpgradeQTY", 1, 0))
```

#### Fuel Capacity II

**What it says.** Fuel Capacity II says +200 max Fuel Capacity per level, a plain amount.

**What the code gives.** The code reads the 200 as a percentage and adds it to the percentages of the other fuel capacity upgrades. The base capacity they raise is 200, so one level gives 400 more fuel and not 200: twice the figure. A knowledge bonus raises that base, and a bundle, an event shop item and the later upgrades' multipliers come on top, so for most players one level gives still more. The separate Fuel Cap multiplier in the same text, 1.01x at level 1, is applied as written and is left out of these figures.

Shown: +200 fuel capacity at level 1. Applied: +400 fuel capacity at level 1 on the bare base of 200. Confidence: high.

```
wrong: (1 + (…4 other terms… + SushiStuff("UpgradeQTY", 2, 0)) / 100)
right: (1 + (…4 other terms…) / 100), with SushiStuff("UpgradeQTY", 2, 0) added to the base: (200 + SushiStuff("KnowledgeBonusTOT", 3, 0) + SushiStuff("UpgradeQTY", 2, 0))
```

#### Fuel Capacity III

**What it says.** Fuel Capacity III says +1,500 max Fuel Capacity per level, a plain amount.

**What the code gives.** The code reads the 1,500 as a percentage and adds it to the percentages of the other fuel capacity upgrades. The base capacity they raise is 200, so one level gives 3,000 more fuel and not 1,500: twice the figure. A knowledge bonus raises that base, and a bundle, an event shop item and the later upgrades' multipliers come on top, so for most players one level gives still more. The separate Fuel Cap multiplier in the same text, 1.01x at level 1, is applied as written and is left out of these figures.

Shown: +1,500 fuel capacity at level 1. Applied: +3,000 fuel capacity at level 1 on the bare base of 200. Confidence: high.

```
wrong: (1 + (…4 other terms… + SushiStuff("UpgradeQTY", 3, 0)) / 100)
right: (1 + (…4 other terms…) / 100), with SushiStuff("UpgradeQTY", 3, 0) added to the base: (200 + SushiStuff("KnowledgeBonusTOT", 3, 0) + SushiStuff("UpgradeQTY", 3, 0))
```

#### Fuel Capacity IV

**What it says.** Fuel Capacity IV says +10,000 max Fuel Capacity per level, a plain amount.

**What the code gives.** The code reads the 10,000 as a percentage and adds it to the percentages of the other fuel capacity upgrades. The base capacity they raise is 200, so one level gives 20,000 more fuel and not 10,000: twice the figure. A knowledge bonus raises that base, and a bundle, an event shop item and the later upgrades' multipliers come on top, so for most players one level gives still more. The separate Fuel Cap multiplier in the same text, 1.01x at level 1, is applied as written and is left out of these figures.

Shown: +10,000 fuel capacity at level 1. Applied: +20,000 fuel capacity at level 1 on the bare base of 200. Confidence: high.

```
wrong: (1 + (…4 other terms… + SushiStuff("UpgradeQTY", 4, 0)) / 100)
right: (1 + (…4 other terms…) / 100), with SushiStuff("UpgradeQTY", 4, 0) added to the base: (200 + SushiStuff("KnowledgeBonusTOT", 3, 0) + SushiStuff("UpgradeQTY", 4, 0))
```

#### Fuel Capacity V

**What it says.** Fuel Capacity V says +50,000 max Fuel Capacity per level, a plain amount.

**What the code gives.** The code reads the 50,000 as a percentage and adds it to the percentages of the other fuel capacity upgrades. The base capacity they raise is 200, so one level gives 100,000 more fuel and not 50,000: twice the figure. A knowledge bonus raises that base, and a bundle, an event shop item and the later upgrades' multipliers come on top, so for most players one level gives still more. The separate Fuel Cap multiplier in the same text, 1.01x at level 1, is applied as written and is left out of these figures.

Shown: +50,000 fuel capacity at level 1. Applied: +100,000 fuel capacity at level 1 on the bare base of 200. Confidence: high.

```
wrong: (1 + (…4 other terms… + SushiStuff("UpgradeQTY", 5, 0)) / 100)
right: (1 + (…4 other terms…) / 100), with SushiStuff("UpgradeQTY", 5, 0) added to the base: (200 + SushiStuff("KnowledgeBonusTOT", 3, 0) + SushiStuff("UpgradeQTY", 5, 0))
```

### Account/Achievements (18)

#### Dungeon Wallop

**What it says.** The achievement Dungeon Wallop says it gives a 4% Crit Chance bonus for all characters outside of dungeons.

**What the code gives.** The code adds 5 to the critical chance, in percent, when the achievement is earned. In the run the chance rose from 6.55% to 11.55%. The player gets 1% more than the text says.

Shown: 4%. Applied: 5%. Confidence: high.

```
wrong: 5 * AchieveStatus(184 = Dungeon Wallop)
right: 4 * AchieveStatus(184 = Dungeon Wallop)
```

#### Grand Captain

**What it says.** The achievement Grand Captain says its reward is 20% Captain EXP for sailing.

**What the code gives.** Once the achievement is done, the code adds 3 to the sum of Captain EXP percentages, so the player gets +3% instead of +20%. Another achievement in the same sum, True Naval Captain, does add 20. The achievement has no levels, so the difference is always there.

Shown: +20%. Applied: +3%. Confidence: high; read in the game's code.

```
wrong: 3 * AchieveStatus(310 = Grand Captain)
right: 20 * AchieveStatus(310 = Grand Captain)
```

#### I LOVE These Mobs

**What it says.** The achievement I LOVE These Mobs says it gives 10 Talent Points for talent tab 3.

**What the code gives.** The code that counts a character's tab 3 talent points adds 8 when this achievement is earned. The achievement counts as 1 once earned and is multiplied by 8. The player gets 2 points fewer than the text says.

Shown: 10. Applied: 8. Confidence: high.

```
wrong: 8 * AchieveStatus(219 = I LOVE These Mobs)
right: 10 * AchieveStatus(219 = I LOVE These Mobs)
```

#### Smokin' Stars

**What it says.** The Smokin' Stars achievement says it gives 20% All Skill EXP. It is a single reward with no levels.

**What the code gives.** The code adds the reward to one shared sum of skill EXP bonuses. Only Mining, Smithing, Choppin, Fishing, Alchemy, Catching, Trapping, Worship, Cooking and Spelunking EXP read that sum. Construction, Breeding, Laboratory, Sailing, Divinity, Gaming, Farming, Sneaking, Summoning and Research EXP have their own sums, which leave this bonus out, so those ten skills get nothing from it. In the ten skills that do read it, the amount is also wrong: the code adds 25%, not the 20% the text shows.

Shown: +20% EXP in every skill. Applied: +25% in ten skills, +0% in the other ten. Confidence: high.

```
wrong: 25 * AchieveStatus(284 = Smokin' Stars)
right: 20 * AchieveStatus(284 = Smokin' Stars)   (and the same term in the own sums of the ten skills that lack it)
```

#### Too Cute To Live

**What it says.** The achievement Too Cute To Live promises 5% Total Multikill on all monsters.

**What the code gives.** The code asks the game's achievement check for this achievement's number and limits the answer to at most 5. That check answers 1 for a finished achievement, except for a short list worth 5, 10 or 20, and this one (number 148) is not on the list. The player therefore gets 1% multikill and not 5%. This holds for everyone who has finished it.

Shown: 5%. Applied: 1%. Confidence: high; read in the game's code.

```
wrong: min(5, AchieveStatus(148 = Too Cute To Live))
right: 5 * AchieveStatus(148 = Too Cute To Live)
```

#### Best Bloomie

**What it says.** The achievement Best Bloomie says it gives 1.05x All Essence Gain. A player expects the total to be multiplied by 1.05 when it is earned.

**What the code gives.** The code adds this achievement's 5% to the 5% of the achievement This, is, Summoning! and multiplies by the sum. Alone it gives the full 1.05x. With both earned the pair gives 1.10x instead of 1.05 times 1.05, which is 1.1025x. For a player who already has This, is, Summoning!, earning this one multiplies the total by 1.10 / 1.05, about 1.048x.

Shown: 1.05x. Applied: 1.048x. Confidence: medium.

```
wrong: (1 + (5 * AchieveStatus(372 = Best Bloomie) + 5 * AchieveStatus(374 = This is Summoning!)) / 100)
right: (1 + 5 * AchieveStatus(372 = Best Bloomie) / 100) * (1 + 5 * AchieveStatus(374 = This is Summoning!) / 100)
```

#### Best Plate

**What it says.** The achievement says upgrading meals at the Dinner Table costs 10% less. It is a single reward with no levels.

**What the code gives.** Once the achievement is earned, the game divides the meal upgrade cost by 1.1 instead of taking 10% off it. A meal upgrade that cost 100 then costs 90.9, which is 9.1% less and not 10% less. The difference is the same for every meal and level.

Shown: -10%. Applied: -9.09%. Confidence: medium.

```
wrong: (1 / min(5, max(1, 1 + 10 * AchieveStatus(233 = Best Plate) / 100)))
right: (1 - 10 * AchieveStatus(233 = Best Plate) / 100)
```

#### Broken Controller

**What it says.** The achievement Broken Controller says it gives 1.05x Bit Gain in Gaming. A player expects the total to be multiplied by 1.05 when it is earned.

**What the code gives.** The code adds this achievement's 5% to the 5% of the achievement Lucky Harvest and multiplies by the sum. Alone it gives the full 1.05x. With both earned the pair gives 1.10x instead of 1.05 times 1.05, which is 1.1025x. For a player who already has Lucky Harvest, earning this one multiplies the total by 1.10 / 1.05, about 1.048x.

Shown: 1.05x. Applied: 1.048x. Confidence: medium.

```
wrong: (1 + (AchieveStatus(296 = Lucky Harvest) + AchieveStatus(307 = Broken Controller)) / 20)
right: (1 + AchieveStatus(296 = Lucky Harvest) / 20) * (1 + AchieveStatus(307 = Broken Controller) / 20)
```

#### Ceramic Sneaking

**What it says.** The achievement Ceramic Sneaking says it gives 1.03x Jade Gain. A player expects their jade to be multiplied by 1.03 when it is earned.

**What the code gives.** The code adds this achievement's 3% to the percentages of Lucky Stealy (5%) and Top Floor Sneaking (7%) and multiplies jade by the sum. Alone it gives the full 1.03x. With all three earned the sum is 1.15x, where separate multipliers would give about 1.157x. For a player who already has the other two, earning this one raises the sum from 1.12 to 1.15, which is about 1.027x.

Shown: 1.03x. Applied: 1.027x. Confidence: medium.

```
wrong: R = 1 + (3 * AchieveStatus(366 = Ceramic Sneaking) + (5 * AchieveStatus(369 = Lucky Stealy) + 7 * AchieveStatus(367 = Top Floor Sneaking))) / 100
right: R = (1 + 3 * AchieveStatus(366 = Ceramic Sneaking) / 100) * (1 + 5 * AchieveStatus(369 = Lucky Stealy) / 100) * (1 + 7 * AchieveStatus(367 = Top Floor Sneaking) / 100)
```

#### I Like This Mob

**What it says.** The achievement I Like This Mob says the mob breedability multiplier goes up 1.20x faster.

**What the code gives.** The code adds this achievement's 20% to the percentages from the breeding pet upgrade, the breeding meal and a star sign, and multiplies by the sum. With none of those held it gives the full 1.20x. With 50% already held from them, the speed goes from 1.5 to 1.7, which is about 1.133x. The more the others give, the less this one is worth.

Shown: 1.20x. Applied: 1.133x. Confidence: medium.

```
wrong: (1 + (Breeding("PetUpgBONUS", "0", 3, 0) + MealBonus("Breed") + (20 * AchieveStatus(218 = I Like This Mob) + cache.DNSM.StarSigns["57a"])) / 100)
right: (1 + (Breeding("PetUpgBONUS", "0", 3, 0) + MealBonus("Breed") + cache.DNSM.StarSigns["57a"]) / 100) * (1 + 20 * AchieveStatus(218 = I Like This Mob) / 100)
```

#### Lucky Harvest

**What it says.** The achievement Lucky Harvest says it gives 1.05x Bit Gain in Gaming. A player expects the total to be multiplied by 1.05 when it is earned.

**What the code gives.** The code adds this achievement's 5% to the 5% of the achievement Broken Controller and multiplies by the sum. Alone it gives the full 1.05x. With both earned the pair gives 1.10x instead of 1.05 times 1.05, which is 1.1025x. For a player who already has Broken Controller, earning this one multiplies the total by 1.10 / 1.05, about 1.048x.

Shown: 1.05x. Applied: 1.048x. Confidence: medium.

```
wrong: (1 + (AchieveStatus(296 = Lucky Harvest) + AchieveStatus(307 = Broken Controller)) / 20)
right: (1 + AchieveStatus(296 = Lucky Harvest) / 20) * (1 + AchieveStatus(307 = Broken Controller) / 20)
```

#### Lucky Stealy

**What it says.** The achievement Lucky Stealy says it gives 1.05x Jade Gain. A player expects their jade to be multiplied by 1.05 when it is earned.

**What the code gives.** The code adds this achievement's 5% to the percentages of Ceramic Sneaking (3%) and Top Floor Sneaking (7%) and multiplies jade by the sum. Alone it gives the full 1.05x. With all three earned the sum is 1.15x, where separate multipliers would give about 1.157x. For a player who already has the other two, earning this one raises the sum from 1.10 to 1.15, which is about 1.045x.

Shown: 1.05x. Applied: 1.045x. Confidence: medium.

```
wrong: R = 1 + (3 * AchieveStatus(366 = Ceramic Sneaking) + (5 * AchieveStatus(369 = Lucky Stealy) + 7 * AchieveStatus(367 = Top Floor Sneaking))) / 100
right: R = (1 + 3 * AchieveStatus(366 = Ceramic Sneaking) / 100) * (1 + 5 * AchieveStatus(369 = Lucky Stealy) / 100) * (1 + 7 * AchieveStatus(367 = Top Floor Sneaking) / 100)
```

#### Regalis My Beloved

**What it says.** The achievement Regalis My Beloved says it makes the winner bonuses from Summoning 1.01x larger.

**What the code gives.** The code adds this achievement's 1% to the other percentages that enlarge winner bonuses, among them 1% from the achievement Spectre Stars, and multiplies by the sum. With none of the others held it gives the full 1.01x. With Spectre Stars and another 10% held, the sum goes from 1.11 to 1.12, which is about 1.009x. The more the others give, the less this one is worth.

Shown: 1.01x. Applied: 1.009x. Confidence: medium.

```
wrong: (1 + (…6 other terms… + AchieveStatus(373 = Regalis My Beloved)) / 100)
right: (1 + (…6 other terms…) / 100) * (1 + AchieveStatus(373 = Regalis My Beloved) / 100)
```

#### Spectre Stars

**What it says.** The achievement Spectre Stars says it makes the winner bonuses from Summoning 1.01x larger.

**What the code gives.** The code adds this achievement's 1% to the other percentages that enlarge winner bonuses, among them 1% from the achievement Regalis My Beloved, and multiplies by the sum. With none of the others held it gives the full 1.01x. With Regalis My Beloved and another 10% held, the sum goes from 1.11 to 1.12, which is about 1.009x. The more the others give, the less this one is worth.

Shown: 1.01x. Applied: 1.009x. Confidence: medium.

```
wrong: (1 + (…6 other terms… + AchieveStatus(379 = Spectre Stars)) / 100)
right: (1 + (…6 other terms…) / 100) * (1 + AchieveStatus(379 = Spectre Stars) / 100)
```

#### Straw Hat Stacking

**What it says.** The achievement Straw Hat Stacking says it gives a 1.01x damage multiplier for all characters.

**What the code gives.** The code adds this achievement's 1% to the damage percentage from the Tome and to the 1% of the achievement W6 is Donezo, and multiplies damage by the sum. With neither held it gives the full 1.01x. With 50% held from the Tome, the sum goes from 1.50 to 1.51, which is about 1.007x. The more the Tome gives, the less this one is worth.

Shown: 1.01x. Applied: 1.007x. Confidence: medium.

```
wrong: (1 + (Summoning("TomeBonus", 6, 0) + AchieveStatus(371 = Straw Hat Stacking) + AchieveStatus(384 = W6 is Donezo)) / 100)
right: (1 + (Summoning("TomeBonus", 6, 0) + AchieveStatus(384 = W6 is Donezo)) / 100) * (1 + AchieveStatus(371 = Straw Hat Stacking) / 100)
```

#### This, is, Summoning!

**What it says.** The achievement This, is, Summoning! says it gives 1.05x All Essence Gain. A player expects the total to be multiplied by 1.05 when it is earned.

**What the code gives.** The code adds this achievement's 5% to the 5% of the achievement Best Bloomie and multiplies by the sum. Alone it gives the full 1.05x. With both earned the pair gives 1.10x instead of 1.05 times 1.05, which is 1.1025x. For a player who already has Best Bloomie, earning this one multiplies the total by 1.10 / 1.05, about 1.048x.

Shown: 1.05x. Applied: 1.048x. Confidence: medium.

```
wrong: (1 + (5 * AchieveStatus(372 = Best Bloomie) + 5 * AchieveStatus(374 = This is Summoning!)) / 100)
right: (1 + 5 * AchieveStatus(372 = Best Bloomie) / 100) * (1 + 5 * AchieveStatus(374 = This is Summoning!) / 100)
```

#### Top Floor Sneaking

**What it says.** The achievement Top Floor Sneaking says it gives 1.07x Jade Gain. A player expects their jade to be multiplied by 1.07 when it is earned.

**What the code gives.** The code adds this achievement's 7% to the percentages of Ceramic Sneaking (3%) and Lucky Stealy (5%) and multiplies jade by the sum. Alone it gives the full 1.07x. With all three earned the sum is 1.15x, where separate multipliers would give about 1.157x. For a player who already has the other two, earning this one raises the sum from 1.08 to 1.15, which is about 1.065x.

Shown: 1.07x. Applied: 1.065x. Confidence: medium.

```
wrong: R = 1 + (3 * AchieveStatus(366 = Ceramic Sneaking) + (5 * AchieveStatus(369 = Lucky Stealy) + 7 * AchieveStatus(367 = Top Floor Sneaking))) / 100
right: R = (1 + 3 * AchieveStatus(366 = Ceramic Sneaking) / 100) * (1 + 5 * AchieveStatus(369 = Lucky Stealy) / 100) * (1 + 7 * AchieveStatus(367 = Top Floor Sneaking) / 100)
```

#### W6 is Donezo

**What it says.** The achievement W6 is Donezo says it gives a 1.01x damage multiplier for all characters.

**What the code gives.** The code turns the achievement into 1 point and adds it to the Tome's damage percentage and to the 1 point of the achievement Straw Hat Stacking, then divides the total by 100 and adds 1. It is a full 1.01x only while the other two give nothing. For example, if the Tome gives 50% and Straw Hat Stacking is owned, the factor goes from 1.51 to 1.52, which is 1.0066x. The Tome's 50% is an example; the more the Tome gives, the less the achievement is worth.

Shown: 1.01x. Applied: 1.0066x (with a Tome bonus of 50% and Straw Hat Stacking owned). Confidence: medium.

```
wrong: (1 + (Summoning("TomeBonus", 6, 0) + AchieveStatus(371 = Straw Hat Stacking) + AchieveStatus(384 = W6 is Donezo)) / 100)
right: (1 + (Summoning("TomeBonus", 6, 0) + AchieveStatus(371 = Straw Hat Stacking)) / 100) * (1 + AchieveStatus(384 = W6 is Donezo) / 100)
```

### Account/Gem Shop (1)

#### GOLDEN SPRINKLER

**What it says.** The Golden Sprinkler gives a 30% chance for the garden Sprinkler to keep its charge, and each further purchase boosts this chance by 1.5x. Read as written, the four purchases give 30%, 45%, 67.5% and 101%, so the fourth makes the Sprinkler free.

**What the code gives.** The code holds one typed chance per purchase: 30%, 43%, 53% and 60%. The second purchase is worth 1.43x the first, the third 1.23x the second and the fourth 1.13x the third. With all four purchases the player has a 60% chance instead of a certain one. The roll also caps this chance, together with a palette bonus, at 82%, so 100% can never be reached.

Shown: 101% (30% x 1.5 x 1.5 x 1.5) at 4 purchases; 45% at 2. Applied: 60% at 4 purchases; 43% at 2. Confidence: low.

```
wrong: if save.GemItemsPurchased[131] == 2 then 0.43 else if save.GemItemsPurchased[131] == 3 then 0.53 else if save.GemItemsPurchased[131] == 4 then 0.6 else 0
right: if save.GemItemsPurchased[131] == 2 then 0.45 else if save.GemItemsPurchased[131] == 3 then 0.675 else if save.GemItemsPurchased[131] == 4 then 1 else 0 (and the cap of 0.82 in the roll lifted)
```

### Account/Guild Bonuses (3)

#### Coin Supercharger

**What it says.** The guild bonus Coin Supercharger says +{% Cash for each world you've reached. At its last level, 100, the figure is 16.67%, so a player who has reached World 7 should get 7 times that, +116.7%.

**What the code gives.** The game does not look at how many worlds the player has reached. It takes the number of the map the character is on, and counts 50 maps to a world, so the bonus is multiplied by the world the character is standing in. A player who has reached World 7 gets +116.7% there but only +16.67% while fighting in World 1. The bonus is also added to other cash bonuses before they multiply the coins.

Shown: +116.7% at level 100 with World 7 reached. Applied: +16.67% while standing in World 1. Confidence: high; read in the game's code.

```
wrong: (GuildBonuses(8 = Coin Supercharger) * (1 + floor(save.CurrentMap / 50)))
right: (GuildBonuses(8 = Coin Supercharger) * <the number of worlds the player has reached>) (the evidence does not show where the game keeps that number)
```

#### Craps

**What it says.** The guild bonus Craps says +{% chance to get an AFK Reroll. At its last level, 50, the figure is +14%.

**What the code gives.** The code adds the bonus to the Reroll Pls talent and raises the sum to the power 0.9 before rolling it. At level 50 with no talent points the chance is 14 to the power 0.9, about 10.75%, not 14%. The sum is also stopped at 40%, which only matters when the talent adds a lot. The bonus is used at its full figure in a second place, a roll when AFK gains are claimed, which the text does not mention.

Shown: 14% (level 50). Applied: about 10.75% (level 50, no talent). Confidence: high.

```
wrong: min(pow(Talent(1, 27 = REROLL PLS) + GuildBonuses(15 = Craps), 0.9), 40)
right: min(pow(Talent(1, 27 = REROLL PLS), 0.9) + GuildBonuses(15 = Craps), 100)
```

#### Skilley Skillet

**What it says.** The Skilley Skillet guild bonus says it gives a percentage of Skill EXP for all skills. At its last level, 200, that is 18.75%.

**What the code gives.** The code adds the bonus to the shared skill EXP sum and to the own sums of Divinity, Farming, Gaming, Sneaking and Summoning, so 15 of the 20 skills get it. Construction, Breeding, Laboratory and Research EXP never read it and get nothing. Sailing adds it to its multiplier, but a boat's trip awards EXP times the smaller of 1 and that multiplier. The multiplier starts at 1, so the bonus adds nothing to Sailing EXP either, although the skills screen shows the higher figure.

Shown: +18.75% EXP in every skill at level 200. Applied: +0% for Construction, Breeding, Laboratory, Sailing and Research EXP; +18.75 in the sums of the rest. Confidence: high.

```
wrong: giveEXP(13, Sailing("CaptainEXPgain", save.Boats[i][1], 0) * min(1, Sailing("SailingExpMulti", 0, 0)))   (Sailing; the EXP rules of Construction, Breeding, Laboratory and Research are not quoted in the evidence)
right: giveEXP(13, Sailing("CaptainEXPgain", save.Boats[i][1], 0) * max(1, Sailing("SailingExpMulti", 0, 0)))   (and + GuildBonuses(14 = Skilley Skillet) in the EXP sums of Construction, Breeding, Laboratory and Research)
```

### Account/Merit Shops (3)

#### +{% EXP Gain for the lowest leveled character in your family.

**What it says.** Each level of this merit shop bonus shows +4% EXP for the lowest level character, so +48% at level 12.

**What the code gives.** The shop's screen multiplies the level by 4, which is the figure in the bonus's own data. The EXP rule multiplies the same level by 3. At level 12 the player sees +48% and gets +36%.

Shown: +48% at level 12. Applied: +36%. Confidence: high; read in the game's code.

```
wrong: 3 * save.Tasks[2][0][2]
right: 4 * save.Tasks[2][0][2]
```

#### +{% EXP for Sailing, Divinity, and Gaming skills. Experience POINTS!!!

**What it says.** Each level of this merit shop bonus shows +5% EXP for Sailing, Divinity and Gaming, so +25% at level 5.

**What the code gives.** The shop's screen multiplies the level by 5, which is the figure in the bonus's own data. The EXP rules of the three skills multiply it by 10, so the bonus is twice as good as shown: +50% at level 5. For Sailing the multiplier is then lost, because Sailing EXP is limited to 1x (see the earlier findings).

Shown: +25% at level 5. Applied: +50%. Confidence: high; read in the game's code.

```
wrong: 10 * save.Tasks[2][4][4]
right: 5 * save.Tasks[2][4][4]
```

#### +{% reduction in Atom Upgrade Costs, so you can upgrade Atoms more!!

**What it says.** The task shop upgrade says it gives a percentage reduction in Atom Upgrade Costs. Its row holds 5 for each level, so at its last level, 4, that is 20%. The screen that fills in the number is not in the evidence, so the 5 is taken from the row.

**What the code gives.** The code adds 7 for each level, not 5, to a sum of cost reductions, and divides the atom cost by 1 + the sum/100. At level 4 the upgrade adds 28 and, on its own, the cost is divided by 1.28, which is 21.9% less. At level 1 it takes off 6.5% where the row says 5%. The sum is shared with eight other bonuses, so with those owned it takes off less than this.

Shown: 20% less at level 4. Applied: 21.9% less at level 4, alone (28 in the divisor). Confidence: medium.

```
wrong: 7 * save.Tasks[2][4][6]
right: 5 * save.Tasks[2][4][6]
```

### Account/Pets (13)

#### Mr Pig

**What it says.** Mr Pig gives Storage Quickref usage and infinite teleporting, and the upgraded text still lists both.

**What the code gives.** The game stores 1 for a plain Mr Pig and 1.5 for an upgraded one, and most of the checks behind these two perks ask for exactly 1. Upgrading therefore switches the storage perk off. Teleporting is only half lost: with at least one teleport left an upgraded Mr Pig still teleports without using it up, because that check also accepts 1.5, but with none left the teleport is refused.

Shown: storage use and infinite teleporting, upgraded. Applied: no storage use, and no teleport at 0 teleports left. Confidence: high; read in the game's code.

```
wrong: Companions(30 = Mr Pig) == 1
right: Companions(30 = Mr Pig) >= 1
```

#### Cool Bird

**What it says.** The pet Cool Bird says 4x Coins from Mobs, and 6x Coins from Mobs once it is upgraded.

**What the code gives.** The game stores the pet's bonus as the part above 1x: 3 for the normal pet and 5 for the upgraded one. The code adds 1 to that bonus, but uses 4 of it at most. The normal pet therefore gives its 4x, and the upgraded pet gives 5x instead of 6x. That an upgraded pet passes its stored 5 to this rule is taken from the pet's data; the step that fills it in was not in the evidence.

Shown: 6x when upgraded. Applied: 5x. Confidence: high; read in the game's code.

```
wrong: (1 + min(4, Companions(24 = Cool Bird)))
right: (1 + min(5, Companions(24 = Cool Bird)))
```

#### Mallay

**What it says.** The pet Mallay says 1.30x Drop Rate, and 1.50x Drop Rate once it is upgraded.

**What the code gives.** The game stores the pet's bonus as the part above 1x: 0.3 for the normal pet and 0.5 for the upgraded one. The code adds 1 to that bonus and limits the result to 1.3. The upgraded pet therefore gives the same 1.30x as the normal one, and the upgrade adds no Drop Rate. That an upgraded pet passes its stored 0.5 to this rule is taken from the pet's data; the step that fills it in was not in the evidence.

Shown: 1.50x when upgraded. Applied: 1.30x. Confidence: high; read in the game's code.

```
wrong: min(1.3, 1 + Companions(26 = Mallay))
right: min(1.5, 1 + Companions(26 = Mallay))
```

#### Whale

**What it says.** The Whale companion says it gives 2x Class EXP and 2x All Skill EXP. The upgraded pet says 2.5x for both.

**What the code gives.** Class EXP does double. For skills, the pet is part of a separate skill EXP multiplier that 15 of the 20 skills use. Smithing, Alchemy, Construction and Research EXP never use that multiplier, so they stay at 1x. Sailing works the multiplier out, but a boat's trip awards EXP times the smaller of 1 and that multiplier, so it can never go above 1x.

Shown: 2x EXP in every skill (2.5x upgraded). Applied: 1x for Smithing, Alchemy, Construction, Sailing and Research EXP; 2x for the rest. Confidence: high.

```
wrong: giveEXP(13, Sailing("CaptainEXPgain", save.Boats[i][1], 0) * min(1, Sailing("SailingExpMulti", 0, 0)))   (Sailing; the EXP rules of Smithing, Alchemy, Construction and Research, which never read SkillStats("AllSkillxpMULTI"), are not quoted in the evidence)
right: giveEXP(13, Sailing("CaptainEXPgain", save.Boats[i][1], 0) * max(1, Sailing("SailingExpMulti", 0, 0)))   (and SkillStats("AllSkillxpMULTI") * … in the EXP rules of Smithing, Alchemy, Construction and Research)
```

#### Rift Spooker

**What it says.** The upgraded Rift Spooker says it gives 4x Cooking Mastery EXP and 7 points for Cooking Mastery.

**What the code gives.** The game keeps the number 1 for the pet before the upgrade and 1.5 after it. The points rule multiplies that number by 5, so the plain pet gives 5 points, as its text says, and the upgraded pet 7.5. The points left to spend are rounded to a whole number, and the half is rounded up, so the player gets 8 points and not 7. This holds for both kinds of Cooking Mastery points. The EXP part is right at 4x.

Shown: 7 points (upgraded). Applied: 8 points (7.5, rounded up). Confidence: high.

```
wrong: 5 * Companions(87 = Rift Spooker)
right: floor(5 * Companions(87 = Rift Spooker))
```

#### Rift Jocund

**What it says.** The upgraded Rift Jocund says it gives 3x Kills for Opening Portals and Deathnote. Before the upgrade the text says 2x.

**What the code gives.** The game keeps the number 1 for the pet before the upgrade and 1.5 after it. The kills rule multiplies by 1 plus that number. The plain pet therefore gives 2x, as its text says, but the upgraded pet gives 2.5x and not 3x. A player with the upgraded pet gets five sixths of the kills the text promises.

Shown: 3x (upgraded). Applied: 2.5x. Confidence: high; read in the game's code.

```
wrong: (1 + Companions(14 = Rift Jocund))
right: (1 + ceil(Companions(14 = Rift Jocund)))   (or the pet's upgraded number set to 2)
```

#### Glunko The Massive

**What it says.** The companion Glunko The Massive says 3x Total Damage, 5x Class EXP gain and 1.5x Drop Rate. Upgraded, it says 5x Total Damage, 9x Class EXP gain and 2x Drop Rate.

**What the code gives.** Each companion holds one number for its plain form and one for its upgraded form, and the code turns that number into the bonuses. For this companion both numbers are 1, so upgrading it leaves 3x damage, 5x class EXP and 1.5x drop rate. The formulas would give exactly the upgraded text if the upgraded number were 2. The step that hands the upgraded number to the formulas is not in the evidence, so this rests on the companion's data row.

Shown: upgraded: 5x damage, 9x class EXP, 2x drop rate. Applied: upgraded: 3x damage, 5x class EXP, 1.5x drop rate. Confidence: high; read in the game's code.

```
wrong: "bonus2": 1.0
right: "bonus2": 2.0
```

#### Samurai Guardian

**What it says.** The upgraded Samurai Guardian says 4x Villager EXP and +33 Opals. The normal one says 3x and +25, which is right.

**What the code gives.** The game stores one number for the companion: 1 when normal and 1.34 when upgraded. Villager EXP is multiplied by 1 + 2 times that number, so the upgraded companion gives 1 + 2 * 1.34 = 3.68x instead of 4x. Opals get 25 times that number, 33.5, and the total is rounded, so the upgrade gives 34 Opals, one more than the text says.

Shown: 4x Villager EXP, upgraded. Applied: 3.68x. Confidence: high; read in the game's code.

```
wrong: (1 + 2 * Companions(13 = Samurai Guardian))
right: ceil(1 + 2 * Companions(13 = Samurai Guardian))
```

#### Dreadnaught Captain

**What it says.** The upgraded Dreadnaught Captain says the prices of Glimbo's Swap Meet are 15.00x cheaper. The normal one says 5.00x, which is right.

**What the code gives.** The upgraded companion takes 93.34% off a price, which would leave about one fifteenth of it. The game has two branches: when the price before the companion is under 1,000,000,000, it never lets the price fall below 20% of the full one, so the upgrade gives 5x cheaper, the same as the normal companion. Only prices of 1,000,000,000 or more may fall to 1% and get the full 15x. The upgrade therefore does nothing for every trade that costs less than that.

Shown: 15x cheaper, upgraded. Applied: 5x cheaper, for prices under 1,000,000,000. Confidence: high; read in the game's code.

```
wrong: max(0.2, 1 - Companions(57 = Dreadnaught Captain) / 100)
right: max(0.01, 1 - Companions(57 = Dreadnaught Captain) / 100)
```

#### Whallamus

**What it says.** The upgraded Whallamus says 15x Class EXP and 15 Legend Talent points. The normal one says 10x and 10, which is right.

**What the code gives.** The game stores one number for the companion: 1 when normal and 1.5 when upgraded. Class EXP is multiplied by 1 + 9 times that number, so the upgraded companion gives 1 + 9 * 1.5 = 14.5x instead of 15x. The Legend Talent points are 10 times the number, 15, as the text says.

Shown: 15x Class EXP, upgraded. Applied: 14.5x. Confidence: high; read in the game's code.

```
wrong: (1 + 9 * Companions(37 = Whallamus))
right: ceil(1 + 9 * Companions(37 = Whallamus))
```

#### Verminous

**What it says.** The companion Verminous says +10000% additive Gold Food bonus effect and a 1.50x multiplier to Gold Food. Upgraded, it says +20000% and a 2x multiplier.

**What the code gives.** The game adds the companion's 50% to the percentage of the equipment set that raises golden food (25% when the set is worn) and applies the two as one multiplier. With the set worn the multiplier goes from 1.25 to 1.75, which is 1.40x, and from 1.25 to 2.25 upgraded, which is 1.80x. Without the set the full 1.50x and 2x are given. The additive +10000% and +20000% are applied as stated.

Shown: 2x upgraded (1.50x not upgraded). Applied: 1.80x upgraded with the set worn (1.40x not upgraded). Confidence: medium.

```
wrong: (1 + (GetSetBonus("SECRET_SET", "Bonus", 0, 0) + 50 * Companions(174)) / 100)
right: (1 + GetSetBonus("SECRET_SET", "Bonus", 0, 0) / 100) * (1 + 50 * Companions(174) / 100)
```

#### Pirate Deckhand

**What it says.** The companion Pirate Deckhand says it multiplies ALL Research Grid bonuses by 1.15x. Upgraded, it says 1.25x.

**What the code gives.** The game adds the companion's 15 (25 upgraded) to a sum of four other bonuses that also raise every Research Grid bonus, and applies the sum as one multiplier. With none of the others it does give 1.15x and 1.25x. If the others add up to 50%, the multiplier goes from 1.50 to 1.75 upgraded, which is 1.17x, or to 1.65 not upgraded, which is 1.10x. The 50% is an example: how high the four others go is not in the evidence.

Shown: 1.25x upgraded (1.15x not upgraded). Applied: 1.17x upgraded (1.10x not upgraded) where the other four add up to 50%. Confidence: medium.

```
wrong: 1 + (Companions(55 = Pirate Deckhand) + (…)) / 100
right: (1 + Companions(55 = Pirate Deckhand) / 100) * (1 + (…) / 100)
```

#### Slime

**What it says.** The companion Slime says +25% Golden Balls earned in the Arcade for upgrades. Upgraded, it says +50%.

**What the code gives.** The game has a fixed golden ball reward for each kind of result and the companion adds a fixed whole number to each. The rewards of 12, 200, 500 and 3,000 rise by exactly 25%, or 50% upgraded. The reward of 3 rises to 4, which is +33%, and to 5 upgraded, which is +67%; the reward of 6 rises to 8 and 10, the same percentages; the reward of 75 rises to 95 and 115, which is +27% and +53%. The player gets more than is written, never less.

Shown: +50% upgraded (+25% not upgraded). Applied: +67% upgraded on the rewards of 3 and 6 (+33% not upgraded). Confidence: low.

```
wrong: round((3 + Companions(7 = Slime)) * (1 + Summoning("ArcadeGballsExtraPCT", 0, 0) / 100) * value)
right: round(3 * (1 + 0.25 * Companions(7 = Slime)) * (1 + Summoning("ArcadeGballsExtraPCT", 0, 0) / 100) * value)
```

### Account/Upgrade Vault (4)

#### Major Discount

**What it says.** All upgrades in the Vault are cheaper. The screen turns the 4 per level into the true discount, so at the last level, 80, it shows 76.19% cheaper.

**What the code gives.** The discount applies only to the Vault's first 33 upgrades, numbered 0 to 32 in the code. At level 80 the cost of upgrade 32 falls from 10000 to 2380.95, which is the 76.19% shown. The cost of upgrade 33 stays at 5000 at every level, and the same branch prices every upgrade after it. A player who has reached those later upgrades pays full price for them.

Shown: 76.19% cheaper for every Vault upgrade at level 80. Applied: 0% cheaper for upgrades 33 and later, 76.19% for 0 to 32. Confidence: high; read in the game's code.

```
wrong: Math.max(.01,1/(1+c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[437])/100))
right: Math.max(.01,1/(1+m._customBlock_Summoning("VaultUpgBonus",13,0)/100)*(1/(1+c.asNumber(a.engine.getGameAttribute("OptionsListAccount")[437])/100)))
```

#### Weapon Craft

**What it says.** Weapon Craft says all crafted weapons give +{% more damage. The screen fills in the upgrade's own value, 10 per level, so at its last level, 5, the player is shown +50% (before the vault's mastery bonus).

**What the code gives.** The code takes only 0.4 of that value: 4 per level, 20 at level 5. It adds those 20 points to one large damage percentage together with 17 other bonuses, so the real rise in damage is smaller still for a player who has many of them. In a test run with those other bonuses filled in, all five levels together raised damage by 13%. The damage line also has no check for a crafted weapon, so the bonus counts with any weapon.

Shown: +50% (level 5, before mastery). Applied: +20% (before mastery), added into the shared damage sum. Confidence: high.

```
wrong: 0.4 * Summoning("VaultUpgBonus", 10, 0)
right: Summoning("VaultUpgBonus", 10, 0)
```

#### Active Learning

**What it says.** Active Learning says monsters give }x more Class EXP, and the screen fills in 1 + value/100. At its last level, 100, the value is 200 before the vault's mastery bonus, so the player is shown 3x Class EXP.

**What the code gives.** The code adds the upgrade's 200 to two other percentages, the family EXP bonus and the card bonus 'Monster EXP While Active', and only then turns the sum into one multiplier. If those two together give 50%, Class EXP goes from 1.5x to 3.5x, which is 2.33 times as much and not 3 times. The larger those two bonuses are, the less the upgrade is worth; the 3x is right only for a player who has neither.

Shown: 3x (level 100, before mastery). Applied: 2.33x (with 50% from the family and card bonuses). Confidence: medium.

```
wrong: (1 + (cache.DNSM.FamBonusQTYs[40] + CardBonus(20 = +{% Monster EXP While Active) + Summoning("VaultUpgBonus", 39, 0)) / 100)
right: (1 + (cache.DNSM.FamBonusQTYs[40] + CardBonus(20 = +{% Monster EXP While Active)) / 100) * (1 + Summoning("VaultUpgBonus", 39, 0) / 100)
```

#### Vial Overtune

**What it says.** Vial Overtune says all vials give }x higher bonuses, and the screen fills in 1 + value/100. At its last level, 3, the value is 30, so the player is shown 1.30x.

**What the code gives.** The code adds the upgrade's 30 to another vial percentage and turns the sum into one multiplier. That other percentage is a bonus of the Rift: once the Rift is past level 34 it is twice a number the game keeps, and before that it is 0. If the Rift bonus stands at 50%, vials go from 1.5x to 1.8x, which is 1.20 times as much and not 1.30 times. Before that Rift level the 1.30x is right.

Shown: 1.30x (level 3). Applied: 1.20x (with a Rift vial bonus of 50%). Confidence: medium.

```
wrong: cache.DNSM.CauldStatDNzz += Summoning("VaultUpgBonus", 42, 0)
(1 + cache.DNSM.CauldStatDNzz / 100)
right: (1 + cache.DNSM.CauldStatDNzz / 100) * (1 + Summoning("VaultUpgBonus", 42, 0) / 100)   (with the += line removed)
```

### Cards (7)

#### Frigid Soul Card

**What it says.** The Frigid Soul Card (and the Oozie Soul Card with the same words) says +7% Max Charge per card level, so +49% at card level 7.

**What the code gives.** The game adds the card's number to the worship charge capacity as plain charge, 7 per card level, not as a percentage of the capacity. At card level 7 a capacity of 200 becomes 249, which is +24.5% instead of +49%, and a capacity of 1,000 would become 1,049, which is +4.9%. The capacity is also never below 50, so while all charge bonuses together are under 50 the card changes nothing. Only at a capacity of exactly 100 is +49 the same as +49%.

Shown: +49% at card level 7. Applied: +49 charge at card level 7 (+4.9% on a capacity of 1,000). Confidence: high.

```
wrong: floor(max(50, (CardBonus(52 = +{% Max Charge) + cache.DNSM.BoxRewards["18b"]) + (…)))
right: floor(max(50, (1 + CardBonus(52 = +{% Max Charge) / 100) * (cache.DNSM.BoxRewards["18b"] + (…))))
```

#### Glowfish Card

**What it says.** The Glowfish Card says it passively gives +3% Research EXP per card level. At the highest card level, 7, that is +21%.

**What the code gives.** The code multiplies the card level by the same figure, but uses 20 at most. Up to card level 6 the player gets what the card shows. At level 7 the limit applies, and the player gets +20% instead of +21%.

Shown: +21% at card level 7. Applied: +20%. Confidence: high.

```
wrong: min(3 * RunCodeOfTypeXforThingY("CardLv", "w7b8"), 20)
right: 3 * RunCodeOfTypeXforThingY("CardLv", "w7b8")
```

#### Litterfish Card

**What it says.** The Litterfish Card gives +{% Spelunk Amber, 5% per card level. At card level 7 that is +35%.

**What the code gives.** The Amber rule counts this card twice in the same sum: once as 5 per card level, at most 40, and once more as 10 per card level, at most 100. Together that is 15% per card level. At card level 7 Amber is multiplied by 2.05 and not by 1.35. The player gets three times the figure on the card. It is not known whether the second count was meant for a different card.

Shown: +35% (card level 7). Applied: +105%. Confidence: high; read in the game's code.

```
wrong: (1 + (min(5 * RunCodeOfTypeXforThingY("CardLv", "w7a7"), 40) + min(10 * RunCodeOfTypeXforThingY("CardLv", "w7a7"), 100)) / 100)
right: (1 + min(5 * RunCodeOfTypeXforThingY("CardLv", "w7a7"), 40) / 100)
```

#### Gilded Efaunt Card

**What it says.** The Gilded Efaunt Card says it passively gives +15 Star Talent Points per card level. At the highest card level, 7, that is +105.

**What the code gives.** The code multiplies the card level by the same figure, but uses 100 at most. Up to card level 6 the player gets what the card shows. At level 7 the limit applies, and the player gets +100 instead of +105.

Shown: +105 at card level 7. Applied: +100. Confidence: high.

```
wrong: min(15 * RunCodeOfTypeXforThingY("CardLv", "Boss2C"), 100)
right: 15 * RunCodeOfTypeXforThingY("CardLv", "Boss2C")
```

#### Domeo Magmus Card

**What it says.** The Domeo Magmus Card says it passively gives +1.5% Total Drop Rate per card level. At the highest card level, 7, that is +10.5%.

**What the code gives.** The code multiplies the card level by the same figure, but uses 10 at most. Up to card level 6 the player gets what the card shows. At level 7 the limit applies, and the player gets +10% instead of +10.5%. These are points in a sum with other Drop Rate bonuses.

Shown: +10.5% at card level 7. Applied: +10%. Confidence: high.

```
wrong: min(1.5 * RunCodeOfTypeXforThingY("CardLv", "mini5a"), 10)
right: 1.5 * RunCodeOfTypeXforThingY("CardLv", "mini5a")
```

#### Chizoar Card

**What it says.** The Chizoar Card says it passively gives +8% Cog Build Speed per card level. At the highest card level, 7, that is +56%.

**What the code gives.** The code multiplies the card level by the same figure, but uses 50 at most. Up to card level 6 the player gets what the card shows. At level 7 the limit applies, and the player gets +50% instead of +56%.

Shown: +56% at card level 7. Applied: +50%. Confidence: high.

```
wrong: min(8 * RunCodeOfTypeXforThingY("CardLv", "Boss3A"), 50)
right: 8 * RunCodeOfTypeXforThingY("CardLv", "Boss3A")
```

#### Coralcave Crab Card

**What it says.** The Coralcave Crab Card says it gives +1% Gallery Bonus per card level, passively, so +7% at card level 7. It names no other effect.

**What the code gives.** The game gives the stated +1% Gallery Bonus per card level, up to 10. It also adds the same +1% per card level to the sum of Research EXP bonuses, so at card level 7 a player with no other bonus gains 1.07x Research EXP. The text never says so. The player gets more than is written, not less.

Shown: +7% Gallery Bonus at card level 7, and nothing about Research EXP. Applied: +7% Gallery Bonus and also +7% Research EXP at card level 7. Confidence: medium.

```
wrong: (1 + (…21 other terms… + min(RunCodeOfTypeXforThingY("CardLv", "w7a11"), 10)) / 100)
right: (1 + (…21 other terms…) / 100)
```

### Events/Event Shop (1)

#### Glass Dice

**What it says.** The event shop upgrade Glass Dice says +50% total Crystal Mob Spawn Chance. It is bought once and has no levels.

**What the code gives.** The game adds a fixed 5 beside the product of all other crystal bonuses and then divides by 2,000, so the upgrade adds 0.25 percentage points to the chance. With no other bonus the chance goes from 0.05% to 0.30%, which is six times as much. Once other bonuses have brought it to 0.5% the upgrade is worth exactly +50%, and at 2% it goes to 2.25%, which is +12.5%. The more a player has invested in crystal chance, the less it gives.

Shown: +50% of the total chance. Applied: +0.25 percentage points: +500% on the bare 0.05%, +12.5% on a chance of 2%. Confidence: high.

```
wrong: (5 * Summoning("EventShopOwned", 42, 0) + (1 + Talent(1, 26 = CMON OUT CRYSTALS) / 100) * (…) * (1 + Talent(1, 619 = CRYSTALS 4 DAYYS) / 100) * (1 + StampBonus("CrySpawn") / 100) * (…)) / 2000
right: (1 + 0.5 * Summoning("EventShopOwned", 42, 0)) * (1 + Talent(1, 26 = CMON OUT CRYSTALS) / 100) * (…) * (1 + Talent(1, 619 = CRYSTALS 4 DAYYS) / 100) * (1 + StampBonus("CrySpawn") / 100) * (…) / 2000
```

### Items (6)

#### Prayday Stamp

**What it says.** The Prayday Stamp says it gives +{% Max Charge, where { is the stamp's value, 1 per level. At level 100 a player with 200 max charge would expect 400.

**What the code gives.** The code adds the stamp's value to max charge as plain points. At stamp level 100 a player with 200 max charge gets 300, a rise of 50% and not 100%. The higher the player's max charge is, the smaller the share the stamp adds. Max charge is also never below 50, so while all the sources together come to less than 50 the stamp changes nothing.

Shown: 400 max charge (+100%) at stamp level 100, from 200. Applied: 300 max charge (+100 points) at stamp level 100, from 200. Confidence: high.

```
wrong: return floor(max(50, (…) + ((GetBuffBonuses(475, 2) + (StampBonus("WorshipMax") + cache.DNSM.AlchBubbles.maxCharge * floor(save.Lv0[9] / 10))) + …)))
right: return floor(max(50, ((…) + ((GetBuffBonuses(475, 2) + (cache.DNSM.AlchBubbles.maxCharge * floor(save.Lv0[9] / 10))) + …)) * (1 + StampBonus("WorshipMax") / 100)))
```

#### Multitool Stamp

**What it says.** The Multitool Stamp says it gives efficiency in all skills, 10 for each stamp level. At level 10 that is +100.

**What the code gives.** The code adds the 10 for each stamp level to a base efficiency sum shared by the skills. Mining, Choppin, Fishing, Catching, Trapping, Worship, Cooking and Laboratory Efficiency read that sum. Spelunking Efficiency is worked out by its own rule, which never reads it, so Spelunking gets nothing. The highest stamp level is not in the evidence, so level 10 is an example; the bonus to Spelunking is 0 at every level.

Shown: +100 efficiency in all skills at stamp level 10. Applied: +0 Spelunking Efficiency. Confidence: high.

```
wrong: Breeding("ShinyBonusS", "Nah", 22, -1) + StampBonus("BaseAllEff") + …
right: SkillStats.AllBaseSkillEff stays as it is; Spelunk.SpelunkingEfficiency adds SkillStats("AllBaseSkillEff") to its base   (that rule's own code is not in the evidence)
```

#### Cavern Resource Stamp

**What it says.** The Cavern Resource Stamp says +{% more Resources from all Caverns. At stamp level 500 it shows +66.67%.

**What the code gives.** The stamp raises the bucket fill rate of The Well, the notes made in The Harp and the worth of rupies from The Jars, each by the figure shown. The code for the value of the coins in The Fountain does not use it, so the coins of that cavern get +0% at any stamp level.

Shown: +66.67% at level 500. Applied: +0% for Fountain coins. Confidence: high.

```
wrong: (1 + Holes2("Fountain_BonTOT", 0, 0) / 100) * (1 + Holes2("Cglunko_upgBon", 14, 0) / 100) * …
right: (1 + StampBonus("CavernRes") / 100) * (1 + Holes2("Fountain_BonTOT", 0, 0) / 100) * (1 + Holes2("Cglunko_upgBon", 14, 0) / 100) * …
```

#### Ball Timer Stamp

**What it says.** The stamp says +{hr Arcade Ball claim max time. Its value climbs towards 12 hours: 10 hours at level 150, 10.43 at level 200 and 11.32 at level 500. No limit is named.

**What the code gives.** The arcade starts from 48 hours of claim time and the code adds at most 10 hours from this stamp. The figure is right up to level 150, and every level after that adds nothing. At level 500 the player has 58 hours of claim time where the stamp promises 59.32. The highest level the stamp can reach is not in the evidence.

Shown: +11.32 hr (level 500). Applied: +10 hr (level 500). Confidence: high.

```
wrong: min(10, StampBonus("ArcadeTimeMax"))
right: StampBonus("ArcadeTimeMax")
```

#### Flowin Stamp

**What it says.** The Flowin Stamp says it gives +{% Charge Rate per Hour as a multiplier, where { is the stamp's value, 1 per level. At level 100 that reads as 2x charge rate, whatever else the player has.

**What the code gives.** The code adds the stamp's value to the Charge Rate bonus from cards and applies the two as one percentage. With no such card equipped the stamp does give the full 2x at level 100. With cards worth 50% charge rate (an example figure), the rate goes from 1.5x to 2.5x, so the stamp is worth 1.67x. The more the cards give, the less the stamp multiplies.

Shown: 2x charge rate at stamp level 100. Applied: 1.67x at stamp level 100 beside cards worth 50%; 2x only without such cards. Confidence: medium.

```
wrong: (1 + (CardBonus(54 = +{% Charge Rate) + StampBonus("WorshipCharge")) / 100)
right: (1 + CardBonus(54 = +{% Charge Rate) / 100) * (1 + StampBonus("WorshipCharge") / 100)
```

#### Atomic Stamp

**What it says.** The Atomic Stamp says it gives +{% Lower Atom Upgrade Costs, where the figure climbs towards 20 as the stamp is levelled. Near that limit it shows 20% lower costs.

**What the code gives.** The game divides the atom price by 1 + figure/100 instead of taking the figure off. At a shown 20% the price is divided by 1.2, so the player gets 16.7% off; at a shown 10%, reached at level 80, it is 9.1% off. This figure is also added to the other atom price bonuses before the division, so with those active it takes off less still.

Shown: 20% off (the limit of the level curve). Applied: 16.7% off, with no other atom price bonus. Confidence: medium.

```
wrong: 1 / (1 + (…5 other terms… + StampBonus("AtomCost")) / 100)
right: (1 - StampBonus("AtomCost") / 100) / (1 + (…5 other terms…) / 100)
```

### Items/Equipment Sets (3)

#### DEMENTIA_SET

**What it says.** The equipment set DEMENTIA_SET says +50% Critters and Souls gained when it is worn.

**What the code gives.** For souls the game adds the set's 50% to a sum of soul bonuses, as a percentage bonus normally works. For critters it only adds 50 points to the percentage of a trap's critters handed over when traps are collected remotely, which needs the Hunter talent Eagle Eye. The number of critters a trap itself gives is the same with and without the set. A player who collects traps by hand gets no extra critters from the set.

Shown: +50% critters gained. Applied: +0% critters from traps collected by hand (10 stays 10); +50 points of remote collection only. Confidence: high.

```
wrong: (1 + MealBonus("Critter") / 100) * (1 + TalentCalc(57 = SPECIES EPOCH) / 100) * (…) * (1 + Summoning("VaultUpgBonus", 50, 0) / 100) * TrappingStuffs("BaseQTY", 1) * (…) * TrappingStuffs("TrapQtyBonus", 0)
right: (1 + GetSetBonus("DEMENTIA_SET", "Bonus", 0, 0) / 100) * (1 + MealBonus("Critter") / 100) * (1 + TalentCalc(57 = SPECIES EPOCH) / 100) * (…) * (1 + Summoning("VaultUpgBonus", 50, 0) / 100) * TrappingStuffs("BaseQTY", 1) * (…) * TrappingStuffs("TrapQtyBonus", 0), and the set taken out of TrappingStuffs.CollectAllPCT
```

#### EMPEROR_SET

**What it says.** The equipment set EMPEROR_SET says Ribbons and Exalted Stamps give }x more multi, which with the set's value of 20 reads 1.20x.

**What the code gives.** For a ribbon the game adds 5 percentage points for every 4 ranks of the ribbon. A rank 20 ribbon goes from a 5.00x to a 5.25x meal bonus, which is 1.05x, and a ribbon below rank 4 gains nothing. For exalted stamps it adds 20 points to a sum that starts at 100 and holds six other bonuses, so with none of those the exalted bonus goes from +100% to +120%, which is the stated 1.20x, and with others adding 100 it goes from +200% to +220%, which is 1.10x.

Shown: 1.20x. Applied: 1.05x on a rank 20 ribbon (5.00x to 5.25x); 1.10x on exalted stamps where other bonuses add 100. Confidence: medium.

```
wrong: 1 + (floor(…) + (floor(t / 4) * (GetSetBonus("EMPEROR_SET", "Bonus", 0, 0) / 4) + (…))) / 100; 100 + (…6 other terms… + GetSetBonus("EMPEROR_SET", "Bonus", 0, 0))
right: 1 + (1 + GetSetBonus("EMPEROR_SET", "Bonus", 0, 0) / 100) * (floor(…) + (…)) / 100; (1 + GetSetBonus("EMPEROR_SET", "Bonus", 0, 0) / 100) * (100 + (…6 other terms…))
```

#### SECRET_SET

**What it says.** The equipment set SECRET_SET says }x Gold Food effect, which with the set's value of 25 reads 1.25x.

**What the code gives.** The game adds the set's 25% to the companion Verminous's 50% (100% when that companion is upgraded) and applies the two as one multiplier. A player without that companion gets the full 1.25x. With the companion the multiplier goes from 1.50 to 1.75, which is 1.17x, and with the upgraded one from 2.00 to 2.25, which is 1.13x.

Shown: 1.25x. Applied: 1.13x with the upgraded companion Verminous; 1.17x with the plain one (151.65 to 176.925 in total). Confidence: medium.

```
wrong: (1 + (GetSetBonus("SECRET_SET", "Bonus", 0, 0) + 50 * Companions(174)) / 100)
right: (1 + GetSetBonus("SECRET_SET", "Bonus", 0, 0) / 100) * (1 + 50 * Companions(174) / 100)
```

### Talents (19)

#### Blind Adrenaline

**What it says.** Blind Adrenaline says "+}% Damage. -}% Mastery", and } is the talent's second value. At level 100 both figures read 13.3%.

**What the code gives.** The code raises damage by the talent's first value, which at level 100 is 33.3 and not 13.3. The player gets 20 percentage points more damage bonus than the description says. The value is added to 17 other percentage bonuses to damage. The talent's short bonus line, "+{% Dmg & -}% Mastery", names the right value, so only the description is wrong.

Shown: +13.3% damage at level 100. Applied: +33.3% damage at level 100 (added to the other damage percentages). Confidence: high.

```
wrong: Talent(1, 113 = BLIND ADRENALINE)
right: Talent(2, 113 = BLIND ADRENALINE) (or the description's first } changed to {)
```

#### Spelunking Specialty

**What it says.** Spelunking Specialty says +{% Max Stamina. At level 100 that is +57.1%.

**What the code gives.** The code adds the talent's value as plain stamina points. At level 100 a player whose max stamina is 39 gets 96, a rise of 146%, where 57.1% more would be 61. For a player with little stamina the talent therefore gives far more than the text says. The two agree when the stamina it is added to is about 100, and above that the player gets less than the figure.

Shown: 61 max stamina (+57.1%) at level 100, from 39. Applied: 96 max stamina (+57 points) at level 100, from 39. Confidence: high.

```
wrong: (14 + cache.DNSM.SpelunkyDN + (… + (Spelunk("ShopUpgBonus", 5, 0) + Spelunk("ChapterBonus", 3, 0) + getbonus2(1, 236, -1))))
right: (14 + cache.DNSM.SpelunkyDN + (… + (Spelunk("ShopUpgBonus", 5, 0) + Spelunk("ChapterBonus", 3, 0)))) * (1 + getbonus2(1, 236, -1) / 100)
```

#### Curse Of Mr Looty Booty

**What it says.** The talent gives more drop rate and takes off total damage, each with its own figure. At talent level 200 the text shows +46.7% drop rate and -80% total damage.

**What the code gives.** The damage rule takes off the drop rate figure, not the damage figure. At talent level 200 the player loses 46.7% of total damage instead of the 80% shown; at level 100 it is 35% instead of 60%. The two figures differ at every level, so the penalty is always smaller than the text says. The evidence does not give the talent's highest level, so 200 is an example.

Shown: -80% total damage at level 200. Applied: -46.7% total damage (13580 instead of 25462.6 in the sweep). Confidence: high; read in the game's code.

```
wrong: (1 - Talent(1, 24 = CURSE OF MR LOOTY BOOTY) / 100)
right: (1 - Talent(2, 24 = CURSE OF MR LOOTY BOOTY) / 100)
```

#### Get 1 Anvil Production Point, and also gain +{ extra pts every 10 Smithing Lvs

**What it says.** The talent gives 1 Anvil Production Point, plus an extra amount for every 10 Smithing levels. The 1 is written as a fixed number, so it reads the same at every talent level.

**What the code gives.** The game adds the talent's own level as points, not 1. At talent level 100 the player gets 100 points from this part, and the extra points for Smithing levels come on top as described. The two agree only at talent level 1. The text may have been meant as 1 point per talent level, but it does not say so.

Shown: 1 point at talent level 100. Applied: 100 points. Confidence: high; read in the game's code.

```
wrong: save.Lv0[2] + save.SkillLevels[281] + Talent(1, 281 = ACME ANVIL) * floor(save.Lv0[2] / 10)
right: save.Lv0[2] + min(1, save.SkillLevels[281]) + Talent(1, 281 = ACME ANVIL) * floor(save.Lv0[2] / 10)
```

#### Some Commandments

**What it says.** The talent makes Uwu Rawrrr last longer by its first value, and gives a double summon chance and a faster Whale cooldown, both by its second value. At talent level 200 the text shows 71.4% faster Whale cooldown.

**What the code gives.** The talent's first value (300 at talent level 200) is the one for how long Uwu Rawrrr lasts; its second value (71.4 at that level) is the one the text shows for the Whale cooldown. The game divides the cooldown by 1 plus the first value over 130, which is 3.31 at level 200, instead of by 1.71. A cooldown of 100 seconds becomes 31 seconds instead of about 58. The player gets a much shorter cooldown than shown at every level. That attack 362 is the Whale is inferred: 361 and 363 are the two attacks with the double summon chance. The talent's highest level is not in the evidence, so 200 is an example.

Shown: 71.4% faster at level 200. Applied: 231% faster (cooldown divided by 3.31). Confidence: high; read in the game's code.

```
wrong: e[t] = ceil(i[s] / (1 + Talent(1, 424 = SOME COMMANDMENTS) / 130))
right: e[t] = ceil(i[s] / (1 + Talent(2, 424 = SOME COMMANDMENTS) / 100))
```

#### Generational Gemstones

**What it says.** The talent boosts all Sneaking gemstone bonuses by a multiplier, 2.2x at talent level 200.

**What the code gives.** The game multiplies the bonus of each gemstone by the talent's value, except the one numbered 5 in the code. That gemstone's bonus is worked out separately and stays the same at every talent level. Gemstone 5 is itself the one that raises the bonuses of the other gemstones, so the others also miss that extra gain. The evidence does not give its name in the game. The talent's highest level is not in the evidence, so 200 is an example.

Shown: 2.2x for every gemstone at level 200. Applied: 1x for gemstone 5, 2.2x for the others. Confidence: high.

```
wrong: if t == 5 then CustomMaps.NjEQ["NjGem" + t][3] + CustomMaps.NjEQ["NjGem" + t][5] * (…)
right: if t == 5 then (CustomMaps.NjEQ["NjGem" + t][3] + CustomMaps.NjEQ["NjGem" + t][5] * (…)) * max(1, getbonus2(1, 432, -1))
```

#### Smart Efficiency

**What it says.** Smart Efficiency says it raises the total efficiency of all specialized skills by {%. At level 100 that is 201%.

**What the code gives.** For Laboratory the code gives the 201% as written, and for Choppin it adds it to the other efficiency percentages. For Worship the code multiplies the talent's value by 10 and by a Rift mastery bonus for Worship, which counts as 0 until the player has it and is taken to count as 1 after that. Without that mastery bonus the talent adds nothing to Worship efficiency. With it the talent adds 2,010% at level 100 instead of 201%. It looks as if the 10 belongs to the mastery bonus alone, which would then be a plain +10%.

Shown: +201% Worship efficiency at level 100. Applied: +0% without the Worship mastery bonus; +2,010% with it, at level 100. Confidence: high; read in the game's code.

```
wrong: (10 * Talent(1, 445 = SMART EFFICIENCY) * RiftStuff("RiftSkillBonus,8", 1) + cache.DNSM.BoxRewards["18a"] + (…))
right: (Talent(1, 445 = SMART EFFICIENCY) + 10 * RiftStuff("RiftSkillBonus,8", 1) + cache.DNSM.BoxRewards["18a"] + (…))
```

#### Active Afk'Er

**What it says.** The AFK gains rate of all Specialized Skills is increased, by 14.3% at talent level 100.

**What the code gives.** Only Choppin gets the bonus: its AFK gains rate goes from 85% to 99.3% at talent level 100. The rates of Laboratory, Divinity, Cooking, Mining, Fishing and Catching do not change at any level of the talent. The text does not say which skills it calls specialized, and the tool holds no AFK rate rule for Worship. Whichever others are meant, no other rate is known to read the talent.

Shown: +14.3% AFK gains for every specialized skill at level 100. Applied: +14.3% for Choppin, +0% for the others. Confidence: high; read in the game's code.

```
wrong: cache.DNSM.AFKgainzzDNz = (0.5 + (…8 other terms… + Talent(1, 449 = ACTIVE AFK'ER)) / 100) * cache.DNSM.AFKgainzzALLmulti
right: the same term, + Talent(1, 449 = ACTIVE AFK'ER), added to the sum of each other specialized skill's AFK rate (AFKgainrates.Laboratory and so on), whose code is not in the evidence
```

#### Charge Syphon

**What it says.** The second value of Charge Syphon is given as a percentage of Max Charge for 1 minute. The talent's row works it out as 4,000 + 1,000 per level, so at level 100 the text reads +104,000% Max Charge.

**What the code gives.** While the buff is on, the code adds the talent's second value to Max Charge as plain points, in the same sum as the other flat bonuses. A player with 480 Max Charge at talent level 100 goes to 104,480, where +104,000% of 480 would give 499,680. The two agree only for a player whose Max Charge is 100; above that the player gets less than the text says, below it more.

Shown: 499,680 Max Charge (480 raised by 104,000%, level 100). Applied: 104,480 Max Charge. Confidence: high.

```
wrong: (GetBuffBonuses(475, 2) + (…)) + round(…) * max(cache.DNSM.AlchBubbles.worshipACTIVE, 1)
right: ((…) + round(…) * max(cache.DNSM.AlchBubbles.worshipACTIVE, 1)) * (1 + GetBuffBonuses(475, 2) / 100)
```

#### Attacks On Simmer

**What it says.** The talent Attacks On Simmer says attack moves boost AFK gains by a percentage more than they normally do. At level 200 it shows +26.7%.

**What the code gives.** The code gives the figure shown up to 25%, which the talent reaches at level 167. Every level after that raises the number in the text and changes nothing: level 200 shows +26.7% and gives +25%. The text says nothing of a limit. A library book reached level 215 in one of the states tried, so levels above 167 look reachable; the true highest level is not known.

Shown: +26.7%. Applied: +25%. Confidence: high.

```
wrong: min(Talent(1, 624 = ATTACKS ON SIMMER), 25)
right: Talent(1, 624 = ATTACKS ON SIMMER)
```

#### Cardiovascular!

**What it says.** Cardiovascular! promises an additional card drop chance and says outright that it is multiplicative, 'so it always helps'. At talent level 100 its value is 37.5%, so card drop chance should become 1.375 times what it was.

**What the code gives.** The game's card drop multiplier is a fixed base of 1.2 plus the sum of the player's other card drop bonuses, and the talent multiplies only that sum, not the 1.2. A player with +100% from other bonuses goes from 2.2x to 2.575x at talent level 100, which is 1.17 times as much and not 1.375 times. A player with no other card drop bonus gets nothing at all from the talent. The more other bonuses there are, the closer the gain comes to the 37.5% shown.

Shown: 1.375x (level 100). Applied: 1.17x (2.2 to 2.575, with +100% from other card drop bonuses). Confidence: high.

```
wrong: return 1.2 + (…) / 100 * (1 + Talent(1, 628 = CARDIOVASCULAR!) / 100)
right: return (1.2 + (…) / 100) * (1 + Talent(1, 628 = CARDIOVASCULAR!) / 100)
```

#### Mega Crit

**What it says.** Mega Crit says that with over 100% crit chance a hit can Mega Crit for +}% more damage. That second value is 200 + 2 per level, so at talent level 100 the text reads +400% more damage.

**What the code gives.** A mega crit takes the player's crit damage multiplier, adds the talent's value divided by 100 (4 at level 100), and then cuts the result off at 6 times normal damage. A normal crit is itself limited to 5 times. A player whose crits already do 5x therefore does 6x on a mega crit, where 5 plus the 400% shown would be 9x; that is only 20% more than a normal crit. The full value arrives only while crit damage plus the talent's value stays at 6 or below, which at level 100 means a crit damage of 2x or less.

Shown: 9x damage (a 5x crit plus 400%, level 100). Applied: 6x damage. Confidence: high.

```
wrong: save.dummyCritDmgMulti = min(6, CritDamage() + max(2, min(6, Talent(2, 640 = MEGA CRIT) / 100)))
right: save.dummyCritDmgMulti = CritDamage() + max(2, Talent(2, 640 = MEGA CRIT) / 100)
```

#### Tiptoe Quickness

**What it says.** The talent Tiptoe Quickness says it gives movement speed if the player is under 200% speed. At level 200 it shows +16.7%, so a player at 164% should reach about 180%.

**What the code gives.** The code treats two groups differently. A player whose speed before this bonus is above 175% can be raised as far as 200%. A player at 175% or less is stopped at 175%, together with the salt lick, lab chip and sigil speed added in the same place. In the run, a player at 164% with the talent at level 200 ended at 175%, a gain of 11% instead of 16.7%. Players who stay under 175% with the bonus get all of it.

Shown: +16.7%. Applied: +11%. Confidence: high.

```
wrong: t = min(1.75, floor(100 * (cache.DNSM.PlayerSpeedBonusDN + (SaltLick(7 = +{% Movement Speed. Doesn't work if you'r…) + chipBonuses("move") + (Talent(1, 641 = TIPTOE QUICKNESS) + Labb("SigilBonus", "Blank", 13, 0))) / 100)) / 100)
right: t = min(2, floor(100 * (cache.DNSM.PlayerSpeedBonusDN + (SaltLick(7 = +{% Movement Speed. Doesn't work if you'r…) + chipBonuses("move") + (Talent(1, 641 = TIPTOE QUICKNESS) + Labb("SigilBonus", "Blank", 13, 0))) / 100)) / 100)
```

#### Happy Dude

**What it says.** The talent Happy Dude says it increases EXP gain for all skills, by 1% per level. At talent level 100 that is +100%.

**What the code gives.** The talent is not part of a shared bonus: each skill's EXP rule has to read it, and only eight do. Mining, Smithing, Choppin, Fishing, Alchemy, Catching, Trapping and Worship get the percentage. Construction, Cooking, Breeding, Laboratory, Sailing, Divinity, Gaming, Farming, Sneaking, Summoning, Spelunking and Research never read it and get nothing at any level. Level 100 is an example; the evidence does not give the talent's highest level.

Shown: +100% EXP in every skill at talent level 100. Applied: +0% for the twelve skills left out. Confidence: high.

```
wrong: return 1 + SkillStats("AllSkillxpz") / 100 + (…10 other terms… + Talent(1, 75 = HAPPY DUDE)) / 100
(Alchemy, which has the talent; the EXP rules of the twelve skills listed have no such term)
right: (1 + (…other terms… + Talent(1, 75 = HAPPY DUDE)) / 100)
(the talent added to the EXP rule of each of the twelve skills)
```

#### Amber Hoard

**What it says.** The Amber Hoard talent says all Spelunking Shop upgrades are a percentage cheaper for every Royal Statue level the player has in total. At talent level 100 the percentage is 16.67 for each statue level, so 3 statue levels should make upgrades 50% cheaper.

**What the code gives.** The code multiplies the percentage by the statue levels and divides the price by 1 + that total/100. With 16.67% and 3 statue levels the total is 50, so the price is divided by 1.5 and falls by 33.3%, not 50%. With 6 statue levels the text promises 100% off, and the price is only halved. The number of statue levels a player can reach is not in the evidence, so 3 is an example.

Shown: 50% cheaper (talent level 100, 3 statue levels). Applied: 33.3% cheaper (price x 0.667). Confidence: medium.

```
wrong: 1 / (1 + max(0, getbonus2(1, 235, -1) * cache.DNSM.CalcTalentMAP[235]) / 100)
right: max(0, 1 - getbonus2(1, 235, -1) * cache.DNSM.CalcTalentMAP[235] / 100)
```

#### Woah, That Was Fast!

**What it says.** The talent Woah, That Was Fast! says all attack talent cooldowns are a percentage lower. At talent level 100 the text reads 21.4% lower, and it approaches 30% at very high levels.

**What the code gives.** The code divides the cooldown by 1 + value/100. At talent level 100 the cooldown is divided by 1.214, so it is 17.6% shorter and not 21.4%. A 100-second cooldown becomes 83 seconds (rounded up) where the text promises 79. The cooldown bonus from Post Office boxes shares the same sum, so the talent takes off less still when that is owned.

Shown: 21.4% lower at level 100. Applied: 17.6% lower (cooldown / 1.214). Confidence: medium.

```
wrong: i[s].cooldown / ArbitraryCode("AtkCooldownDEC")
right: i[s].cooldown * (1 - Talent(1, 289) / 100) / (1 + cache.DNSM.BoxRewards.cooldown / 100)
```

#### Mana Is Life

**What it says.** Mana Is Life says part of the damage taken is dealt to MP, and that the player gets +}% Multikill per damage tier, where } is the talent's second value. At level 100 that is 20%. It says nothing about MP regeneration.

**What the code gives.** The code gives the Multikill bonus while the talent's buff is on, and also adds the same second value to the player's MP regeneration rate. At level 100 that is +20% MP regeneration, added to the Pulsation talent and the MP regeneration cards. This part does not check that the buff is on, so it works from the moment the talent has a level. The player gets a bonus the text leaves out.

Shown: no MP regeneration bonus. Applied: +20% MP regeneration at level 100 (1.10% to 1.32% of max MP per second). Confidence: medium.

```
wrong: (Talent(1, 629 = PULSATION) + (Talent(2, 469 = MANA IS LIFE) + CardBonus(51 = +{% MP regen rate)))
right: (Talent(1, 629 = PULSATION) + CardBonus(51 = +{% MP regen rate)) (or the text naming the MP regeneration)
```

#### Primo Prisma

**What it says.** Arcane mobs have a higher chance of dropping Prisma bubbles, 2.71x at talent level 100.

**What the code gives.** The game multiplies the talent's figure by 1.5 once for each full 50 in the number of the current map; the maps are numbered in blocks of 50, one block for each world. On maps 0 to 49 the player gets the 2.71x shown at talent level 100, on maps 50 to 99 it is 4.07x, and on maps 250 to 299 it is 20.6x. Without the talent the chance is the same on all of those maps, so the whole increase comes from the talent. The text says nothing about the map making a difference.

Shown: 2.71x at talent level 100. Applied: 20.6x on maps 250 to 299 (chance 0.0206 against 0.0027 on the first maps). Confidence: medium.

```
wrong: max(1, Talent(1, 594 = PRIMO PRISMA) * pow(1.5, floor(save.CurrentMap / 50)))
right: max(1, Talent(1, 594 = PRIMO PRISMA))
```

#### Blood Marrow

**What it says.** The talent Blood Marrow says it gives +X% multiplicative meal cooking speed for each total level of all meals. At talent level 200, X is 1.0%. With 500 meal levels in total, compounding that gives about 144.8x cooking speed.

**What the code gives.** The code does compound the percentage over all meal levels and gets 144.8 at talent level 200 with 500 meal levels. The cooking speed formula then treats that 144.8 as a percentage: it adds 1 to 144.8 / 100, which is 2.45x. The gap grows with the number of meal levels. The code also never counts more than 1.2% for each meal level, which matters only above about talent level 290. The talent's screen shows the 144.8, but the evidence does not say with which unit. The talent's own window shows the same applied percentage ("% Cooking Spd"), so a player who opens it sees the true figure: only the word "Multiplicative" misleads.

Shown: 144.8x. Applied: 2.45x. Confidence: low; read in the game's code.

```
wrong: (1 + TalentCalc(59 = BLOOD MARROW) / 100)
right: TalentCalc(59 = BLOOD MARROW)
```

### Talents/Family Bonuses (2)

#### MAESTRO

**What it says.** The Maestro family bonus says +{% Printer Sample Size and names no limit. Its value follows a curve that climbs towards 6%: 5% at 500 bonus levels and 5.71% at 2000.

**What the code gives.** The code counts at most 5% of the family bonus towards the printer's sample size. The figure is right up to 500 bonus levels, and everything the curve adds after that is lost. The most that can be lost from the curve alone is just under 1 percentage point. The evidence does not show how many levels a Maestro can reach, or whether another bonus raises the family bonus and brings the limit sooner.

Shown: +5.71% (2000 bonus levels). Applied: +5% (2000 bonus levels). Confidence: high.

```
wrong: min(5, cache.DNSM.FamBonusQTYs[6])
right: cache.DNSM.FamBonusQTYs[6]
```

#### SHAMAN

**What it says.** The Shaman family bonus says its figure, a multiplier from 1x towards 1.4x, in higher bonuses from golden foods. At level 300 the figure is 1.3x.

**What the code gives.** The game adds the family multiplier to the sum of all other golden food bonuses instead of multiplying by it, so the 1.3x of level 300 adds 0.3 to that sum. Where the other bonuses give 100%, the golden food multiplier goes from 2.0 to 2.3, which is 1.15x. With the companion Verminous alone, which puts +10000% in the same sum, 0.3 is worth less than 1%. The full figure is only given where no other golden food bonus exists.

Shown: 1.3x at level 300. Applied: 1.15x at level 300 where other golden food bonuses give 100% (2.0 to 2.3). Confidence: medium.

```
wrong: (max(cache.DNSM.FamBonusQTYs[66], 1) + (…) / 100)
right: max(cache.DNSM.FamBonusQTYs[66], 1) * (1 + (…) / 100)
```

## Not listed as findings

### Dropped by the check against the game's code

- Silkrode Motherboard: the equipped trophy's MISC bonuses are doubled in the stat code, which the evidence did not show. (Its extra +10% Gallery Bonus is real and not in the text.)
- All Food Effect (card set): it also reaches boost foods, not health food alone.
- Rift Hivemind: it pays 5 Prisma Bubbles when owned and 2 more when upgraded, 7 in all.
- Billcye Tri: the chance for an extra box is rolled when an order is completed.

### Refuted by the second reader

- Yellow Water: The square root is in the code, but the game tells the player. The upgrades that unlock Moolah, Shilling and Greane (currencies 6, 7 and 8) say: 'have a base value of $, but only get 鉢(Total Currency Multi) which is: ^'. The odd character is read here as the font's root sign, which is what the code does; the picture of it was not seen. No such sentence was found for the fourth rooted currency, Oldmoney (9).
- Currency Booster I: The square root is in the code, but the game tells the player. The upgrades that unlock Moolah, Shilling and Greane (currencies 6, 7 and 8) say: 'have a base value of $, but only get 鉢(Total Currency Multi) which is: ^'. The odd character is read here as the font's root sign, which is what the code does; the picture of it was not seen. No such sentence was found for the fourth rooted currency, Oldmoney (9).
- Green Water: The square root is in the code, but the game tells the player. The upgrades that unlock Moolah, Shilling and Greane (currencies 6, 7 and 8) say: 'have a base value of $, but only get 鉢(Total Currency Multi) which is: ^'. The odd character is read here as the font's root sign, which is what the code does; the picture of it was not seen. No such sentence was found for the fourth rooted currency, Oldmoney (9).
- Currency Booster II: The square root is in the code, but the game tells the player. The upgrades that unlock Moolah, Shilling and Greane (currencies 6, 7 and 8) say: 'have a base value of $, but only get 鉢(Total Currency Multi) which is: ^'. The odd character is read here as the font's root sign, which is what the code does; the picture of it was not seen. No such sentence was found for the fourth rooted currency, Oldmoney (9).
- Turn and Push: The square root is in the code, but the game tells the player. The upgrades that unlock Moolah, Shilling and Greane (currencies 6, 7 and 8) say: 'have a base value of $, but only get 鉢(Total Currency Multi) which is: ^'. The odd character is read here as the font's root sign, which is what the code does; the picture of it was not seen. No such sentence was found for the fourth rooted currency, Oldmoney (9).
- Red Water: The square root is in the code, but the game tells the player. The upgrades that unlock Moolah, Shilling and Greane (currencies 6, 7 and 8) say: 'have a base value of $, but only get 鉢(Total Currency Multi) which is: ^'. The odd character is read here as the font's root sign, which is what the code does; the picture of it was not seen. No such sentence was found for the fourth rooted currency, Oldmoney (9).
- Currency Booster III: The square root is in the code, but the game tells the player. The upgrades that unlock Moolah, Shilling and Greane (currencies 6, 7 and 8) say: 'have a base value of $, but only get 鉢(Total Currency Multi) which is: ^'. The odd character is read here as the font's root sign, which is what the code does; the picture of it was not seen. No such sentence was found for the fourth rooted currency, Oldmoney (9).
- Trench ~ Coin Synergy: The square root is in the code, but the game tells the player. The upgrades that unlock Moolah, Shilling and Greane (currencies 6, 7 and 8) say: 'have a base value of $, but only get 鉢(Total Currency Multi) which is: ^'. The odd character is read here as the font's root sign, which is what the code does; the picture of it was not seen. No such sentence was found for the fourth rooted currency, Oldmoney (9).
- +{% FOUNTAIN COINS VALUE: The square root is in the code, but the game tells the player. The upgrades that unlock Moolah, Shilling and Greane (currencies 6, 7 and 8) say: 'have a base value of $, but only get 鉢(Total Currency Multi) which is: ^'. The odd character is read here as the font's root sign, which is what the code does; the picture of it was not seen. No such sentence was found for the fourth rooted currency, Oldmoney (9).
- Eclectoplasmaticism: The limit exists but was not reached: the most the tool gave is about 45% against a limit of 100%.
- SEAWATER: No chance is rolled, but the added fraction of a kill equals the average the text promises, so the player loses or gains nothing over many kills.
- Glitched Acc Formula: The text writes a percentage, not a multiplier, and the code adds 2 to the percentage sum that raises accuracy. Percentages that share a sum are ordinary for such a text, and the accuracy formula applied afterwards makes the gain larger, not smaller, when nothing else shares the sum.
- Windwalker Hood: The text writes a percentage (+25% Dust Multi), not a multiplier such as 1.25x, so adding 25 points to the dust percentage is what the player is shown. No text says the hat has a factor of its own.
- Windwalker Hood: The text writes a percentage (+25% Dust Multi), not a multiplier such as 1.25x, so adding 25 points to the dust percentage is what the player is shown. No text says the hat has a factor of its own.
- Monster Decimator: The text gives a chance, not a multiplier. A {% chance that a kill counts double is worth {% more kills on average, and the code adds exactly that to the kills counted.
- Power Overwhelming: The code raises the Weapon Power that goes into damage by the talent's percentage, which is what "Weapon Power Effect" says. The text gives no figure for the damage itself and writes no multiplier.
- Monolithialism: The talent's full value is added to the multikill total. The squeeze above 200 and 250 is a rule for the whole total from every source, and it runs only on maps numbered 300 and up.
- Lampar: The text says the pet is not in the game, and its row is not marked as released, so no player is shown a wrong figure.
- Little Sprinkler: The text is about speed, and the bonus multiplies the time inside the power, so every number of charges is reached exactly the stated percent faster.
- Briar Patch Runner: The two powers are not two alternative formulas: they are two parts of one formula, multiplied together, so the talent counts in both. Doubling AGI's effect gives 2^0.6 times 2^0.35 = 1.93 times, close to the 2 times shown, not the 1.15x or 1.28x of the claim. A small shortfall remains (see the figures).
- Deforesting All Doubt: The two powers are two parts of one formula, multiplied together, not two alternative formulas, so the talent counts in both. +100% gives 2^0.6 times 2^0.35 = 1.93 times, close to the 2 times shown, not the +27% or +52% of the claim. A shortfall remains, mostly at high talent levels or low WIS (see the figures).
- Skill Wiz: The part to the power 0.6 is multiplied, in the same formula, by a second WIS part where the talent counts in full. Together they give more than the text's figure, not less. In Worship and Laboratory Efficiency the talent multiplies the WIS part by exactly the figure shown.

### Unproven

- Cost Saver: The text's mark is $, not the usual {, its row is flagged as a discount, and the evidence does not show the screen code that fills the mark. The tool's sweep prints no text figure either. If the screen prints the real discount the text is right, so the claim cannot be settled here.
- Perma Sale: The text's mark is $, not the usual {, its row is flagged as a discount, and the evidence does not show the screen code that fills the mark. The tool's sweep prints no text figure either. If the screen prints the real discount the text is right, so the claim cannot be settled here.
- CARRY CAPACITY: The claim rests on ore and logs being missing from a list of readers. The tool has no value rule for MaxCapacity.bOre or MaxCapacity.bLog, so their code could be neither read nor run, and a missing entry is no proof.
- Broken Ball: The runs had to fill about 1500 unknown terms with 1, which may itself switch the shrinking on, and with 0 the damage is 0. The multiplier is applied as written and the shrinking would hit every damage bonus alike, so it is not settled that this text is wrong in normal play.
- Always Adding: The claim's 1.49x looks at one of the three rolls only. Taken together the gain is above the shown figure at level 20, and the text does not say which size counts as bigger, so there is no single number to hold it against.
- Bettah Numbahs: The claim's 2.9x leaves out the higher starting number. Depending on which number counts as bigger the gain is below or above the 11x shown, and the text does not say which it means.
- Moar Moar Multi's: The claim's 1.9x looks at one of the three rolls only. Taken together the gain is above the shown figure at level 100, and the text does not say which size counts as bigger.
- Speedna: The text can be read either way: a limit of 1000% on total speed, or on the speed above 100% that it is counting. The code does the second.
- Tenteyecle: The limit in Arcanist form belongs to another upgrade whose own text is not in the evidence, and that upgrade's screen writes the applied chance.
- Backup Energy: The limit starts to matter only at talent level 550, and nothing shows that level can be reached.
- Bored To Death: The floor of 100 seconds passes the shown time only above talent level 250, and nothing shows that level can be reached.
- Dummy Thicc Stats: The limit is real, but it needs a best dummy DPS of 43 powers of 10 or far more, and nothing shows a player can reach that.
- Trapper Drone: Each level adds 1 critter to a base that starts at 10, which is exactly 10% of that base. Whether the other terms of the sum are meant as further percentages of the 10 or as a larger base is not settled by the evidence.
- GRAVEL POUND: The term beside this bonus is cut out of the evidence as min(…), and it read 0 in every run, so nothing shows that another bonus really shares the sum.
- PUFF PUFF GO: The rule gives 2 per level, but the evidence does not show the forging code that uses it, so what one point is worth as a card chance is not known. A point could stand for half a percent, or for a percent.
- High Polymer Limbs: The squaring is real, but it does not settle that a player gets more than stated. The talent is added to three other Weapon Power bonuses before the square: with none of them, 100% makes the Weapon Power part 4 times as large, with 200% from the others it makes it only 1.78 times as large. The text can also mean that Weapon Power counts for that much more, which is what the code does.
- 1st, 3rd purchase give +1 Build Slot, 2nd, 4th purchase give +1 Food Slot.: The two lines are shown under a test for the Tutorial, in evidence that leaves lines out: elsewhere it prints statements from different branches one under the other. The second line may be the Tutorial's own branch, in which case nothing is overwritten. The start-up code is not a rule and cannot be run.

## What the run could not see

- A bonus nothing reads has no evidence page and was not judged. Arena rank 25 was found only because its neighbour was.
- 314 readings are unsure: their evidence does not hold enough code.
- Each bonus was read once, so a wrong "agrees" is possible: the re-test missed 3 of 14 known bugs.
