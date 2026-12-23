# The confirmed code faults by importance (1.27a)

168 findings, 122 rows: findings with one mistake behind them share a row. Score = how much of the bonus is wrong (1 to 4) x what it affects (1 to 3) x how many players it
reaches (1 to 2), halved where the player gets too much (unless 5x or more), times 0.75 or 0.5 for medium or low confidence. A row gains a tenth for each further bonus, at most half.
What it affects and how many it reaches are judged by hand, not measured. Scores and scales: `L4-full/page/ranking.py` in the shared notes folder. Trust the three groups more than the exact place.

## Fix first (12 and over)

| No. | Score | Finding | Says | Gives |
| --- | --- | --- | --- | --- |
| 1 | 27 | All skill EXP misses ten of the skills: Myriad Crate (042-46), Cob Enjoyer (001-31), Supernatural Gamer (002-34), CHIZOAR_SET (022-26), Golden Ham (033-14), MINING 400 (044-06), Long Live Bagur (002-01), Smokin' Stars (002-26), Spring Splendor Card (013-26), Bloque (014-18), Motherlode Trickledown (031-13), Trench Trickledown (031-34), MINING 1000 (044-08) | +83.3% EXP in every skill at 100,000 boxes | +0% for the ten skills left out |
| 2 | 16 | Too Cute To Live (002-45) | 5% | 1% |
| 3 | 16 | Magnesium - Trap Compounder (008-32) | 13x critters (+1200% at level 20, day 60) | 1x for traps collected by hand (21x for remote collection that starts at 60%) |
| 4 | 13.2 | Arena Spelunking power is 100 times too big: Arena rank 24: 1.50X TOTAL SPELUNKING POW (009-59), Arena rank 19: 1.30X TOTAL SPELUNKING POW (009-53) | 1.50x | 51x alone; 81x together with rank 19's bonus |
| 5 | 12 | Grand Captain (001-51) | +20% | +3% |
| 6 | 12 | Mallay (014-09) | 1.50x when upgraded | 1.30x |
| 7 | 12 | Glunko The Massive (014-46) | upgraded: 5x damage, 9x class EXP, 2x drop rate | upgraded: 3x damage, 5x class EXP, 1.5x drop rate |
| 8 | 12 | Coin Supercharger (029-50) | +116.7% at level 100 with World 7 reached | +16.67% while standing in World 1 |
| 9 | 12 | Skilley Skillet (029-59) | +18.75% EXP in every skill at level 200 | +0% for Construction, Breeding, Laboratory, Sailing and Research EXP; +18.75 in the sums of the rest |
| 10 | 12 | Multiplies Class EXP gain by }x (039-52) | 2.5x | 1x without the superbit Classy Discoveries |
| 11 | 12 | Active Afk'Er (055-64) | +14.3% AFK gains for every specialized skill at level 100 | +14.3% for Choppin, +0% for the others |
| 12 | 12 | Cardiovascular! (057-16) | 1.375x (level 100) | 1.17x (2.2 to 2.575, with +100% from other card drop bonuses) |
| 13 | 12 | Major Discount (060-05) | 76.19% cheaper for every Vault upgrade at level 80 | 0% cheaper for upgrades 33 and later, 76.19% for 0 to 32 |
| 14 | 12 | Weapon Craft (060-44) | +50% (level 5, before mastery) | +20% (before mastery), added into the shared damage sum |
| 15 | 12 | RANK BOOST (025-01) | +1500% (16x) at level 500 | 256x at level 500 with no other rank EXP bonus (16 x 16) |
| 16 | 12 | Dirty Shovel (027-19) | +126.2% (2.26x) at level 100 | 126.2x |
| 17 | 12 | Classy Discoveries (027-49) | 1.89x with 64 discoveries | 6.63x |

## Worth fixing (6 to 12)

| No. | Score | Finding | Says | Gives |
| --- | --- | --- | --- | --- |
| 18 | 9.9 | Rare chest chance is halved: +{% Rare Chest Chance (045-43), Arrowhead (044-68) | +40% | +20% |
| 19 | 9.6 | Bubble boosts skip the newest small bubbles: WARRIORS RULE (004-20), MAGE IS BEST (003-07), ARCHER OR BUST (004-24) | 2.33x for Royal Riches (+{% Resource Collection Rate) (level 100) | 1x for Royal Riches (+{% Resource Collection Rate) |
| 20 | 9.6 | Base efficiency for all skills misses Spelunking: Carrotman (010-07), Multitool Stamp (034-15), Galvanic Processor (037-58) | +100 base efficiency in all skills at shiny level 5 | +0 Spelunking Efficiency |
| 21 | 9 | Sailing speed is a fifth short: BOATY BUBBLE (003-31), OJ JOOCE (005-32), Crawler Card (012-30), Kattlekruk Card (013-38), Popped Corn (018-29), Bagur (019-38), Purrmep (019-55), Sailboat Stamp (034-12), MSA now gives +{% bonus Sailing Speed (041-01), 10 AD Tablet (044-66), C. Shanti Minor (048-53), Boat (049-65), Speedy Sailing (060-29), SAILING 200 (044-14) | +135% | +108% |
| 22 | 9 | Whale (014-10) | 2x EXP in every skill (2.5x upgraded) | 1x for Smithing, Alchemy, Construction, Sailing and Research EXP; 2x for the rest |
| 23 | 9 | Glass Dice (022-66) | +50% of the total chance | +0.25 percentage points: +500% on the bare 0.05%, +12.5% on a chance of 2% |
| 24 | 9 | Skillium Fancyson (038-68) | 4x EXP for Smithing, Alchemy and Construction at level 4 | 1x (no change) for Smithing, Alchemy and Construction |
| 25 | 9 | Mega Crit (057-27) | 9x damage (a 5x crit plus 400%, level 100) | 6x damage |
| 26 | 9 | Happy Dude (057-45) | +100% EXP in every skill at talent level 100 | +0% for the twelve skills left out |
| 27 | 9 | PRODUCT DOUBLER (024-70) | 2x | 16x at level 500 |
| 28 | 9 | Curse Of Mr Looty Booty (054-37) | -80% total damage at level 200 | -46.7% total damage (13580 instead of 25462.6 in the sweep) |
| 29 | 8.8 | Worship mastery and Smart Efficiency need each other: WORSHIP 200 (044-58), Smart Efficiency (055-59) | +10% | +0% without the talent Smart Efficiency; +200% where the talent is worth 20 |
| 30 | 8 | Nitrogen - Construction Trimmer (008-34) | 7.5x build rate at level 10 (+150% on 3x) | 4.5x build rate (+50% on 3x) |
| 31 | 8 | DEMENTIA_SET (022-28) | +50% critters gained | +0% critters from traps collected by hand (10 stays 10); +50 points of remote collection only |
| 32 | 8 | +{% Spelunking EXP Gain (026-21) | +250% | +2.5% on a multiplier of about 100x (101.4x to 103.9x) |
| 33 | 8 | Sapphire Rhinestone (038-23) | 4.5x with Spelunker Obol | 3x |
| 34 | 8 | Doublethink Memory (047-58) | 99% chance of a second use at level 99 | 0% (always one use); 100% at level 100 |
| 35 | 8 | +{% EXP Gain for the lowest leveled character in your family. (058-01) | +48% at level 12 | +36% |
| 36 | 8 | Get 1 Anvil Production Point, and also gain +{ extra pts every 10 Smithing Lvs (054-55) | 1 point at talent level 100 | 100 points |
| 37 | 6.6 | Cavern resources miss the Fountain: +{% Resources from Caverns (026-24), Cavern Resource Stamp (034-47) | +150% in every cavern, at 1,000,000 points | +0% for rupies and Fountain coins |
| 38 | 6.6 | Armory discounts reach the wrong upgrades: Demonicle (036-04), Pair (036-19) | 50% off places 1 to 5 | 0% off places 2, 3 and 5; 50% off places 6 to 9 |
| 39 | 6.6 | Movement speed bonuses stop at 175%: Grounded Motherboard (037-60), Tiptoe Quickness (057-28) | 192% (+30%, from 162%) | 175% (+13%, from 162%) |
| 40 | 6 | BREWSTACHIO (002-65) | 1.417x (+41.67% at bubble level 500) | 1.208x (with 100% from the three other bonuses) |
| 41 | 6 | Parchment of Enchantment (007-61) | 0 before buying, 1 in 1,000 after | 1 in 1,000 before buying, 1 in 1,000 after |
| 42 | 6 | Cool Bird (014-05) | 6x when upgraded | 5x |
| 43 | 6 | Dreadnaught Captain (015-09) | 15x cheaper, upgraded | 5x cheaper, for prices under 1,000,000,000 |
| 44 | 6 | +{ Critters (024-39) | +25 critters (250 crops, multiplier 1) | +20 critters (250 crops, multiplier 1) |
| 45 | 6 | Grounded Processor (037-62) | 5.35x from a total of 4.75x | 5.00x |
| 46 | 6 | Pure Opal Navette (038-12) | 1.10x on every active bonus and jewel | 1.067x on jewels (1.6 / 1.5); 1x on the other mainframe bonuses |
| 47 | 6 | COOKING 200 (044-61) | +10% (271.8 to 298.9) | +3.9% at most (271.8 to 282.5) |
| 48 | 6 | Kelp Primeval (047-07) | 0.28x at level 100 | 1x until level 389 |
| 49 | 6 | <x Winner Bonuses (051-43) | 1.5x on every winner bonus at 50 points | 1x on winner bonuses 19, 20, 22 and 24; 1.45x on the others beside a 10% task bonus |

## Minor (under 6)

| No. | Score | Finding | Says | Gives |
| --- | --- | --- | --- | --- |
| 50 | 5 | Fountain square root takes in the coin bonuses: Greatest Desire (025-43), Stackin' Monayy (025-57) | 4x at level 60 | 2x on Moolah, Shilling, Greane and Oldmoney |
| 51 | 4.5 | SEVERAPURPLE (003-17) | 2.08x for the 5th purple bubble (level 100) | 1x for the 5th; the 7th gets the 2.08x |
| 52 | 4.5 | Abomination Slayer XI (015-33) | +100% (level 100) | +50% (level 100) |
| 53 | 4.5 | Luck of the Draw (050-42) | 1.2x for all seven special units at level 10 | 1.2x for three units, 1x (no change) for the other four |
| 54 | 4.5 | 2X Smoke (010-66) | 2 portions (level 999) | 21 portions (level 999, 98% of the time; otherwise 20) |
| 55 | 4.5 | +{% EXP for Sailing, Divinity, and Gaming skills. Experience POINTS!!! (058-18) | +25% at level 5 | +50% |
| 56 | 4.2 | Fuel upgrades are added as a percentage: Fuel Capacity I (052-59), Fuel Capacity II (052-60), Fuel Capacity III (052-61), Fuel Capacity IV (052-62), Fuel Capacity V (052-63) | +50 fuel capacity at level 1 | +100 fuel capacity at level 1 on the bare base of 200 |
| 57 | 4 | I LOVE These Mobs (001-59) | 10 | 8 |
| 58 | 4 | ALL FOR KILL (002-64) | +36.4% at level 1000 | +25% |
| 59 | 4 | Royal Marble (008-01) | 1 in 990 (level 1) | 1 in 11,683 in the seventh world (level 1) |
| 60 | 4 | Fishermaster (010-46) | +15% Fishing Efficiency | +9.5% (at 1000 Strength, Fishing level 50) |
| 61 | 4 | Rift Jocund (014-42) | 3x (upgraded) | 2.5x |
| 62 | 4 | Craps (029-51) | 14% (level 50) | about 10.75% (level 50, no talent) |
| 63 | 4 | Spelunker Obol (037-45) | 1.5x | 1x for this one jewel |
| 64 | 4 | Blood Marrow (056-60) | 144.8x | 2.45x |
| 65 | 3.9 | Tempest weapon luck stops early: Fire Weapon Drops (016-14), Grass Weapon Drops (016-15), Ice Weapon Drops (016-17), Wind Weapon Drops (017-42) | +500% (level 500) | the same as +240% for Weapon Power and +180% for Speed (level 500) |
| 66 | 3.6 | Tempest multishot stops at 800%: Abomination Slayer XIV (015-36), Tempest Accuracy III (016-70), Multishot (016-36) | +2000% (level 2000) | +800% (level 2000, no other source) |
| 67 | 3.4 | LO COST MO JADE (003-49) | scales 99% slower | scales 0% slower; the whole cost is 49.7% lower |
| 68 | 3.4 | Merciless Units (050-47) | 1.80x at level 10 | 1.40x at level 10 beside other upgrades worth 100% |
| 69 | 3.4 | Unit Blood (051-05) | 2x at level 10 | 1.42x at level 10 beside other upgrades worth 140% |
| 70 | 3.3 | Sneaking costs slow down far less than shown: Cheaper Bargain (046-44), Cheaper Stealth (046-47) | 2x slower at level 100 | 1.067x slower at level 100 |
| 71 | 3 | DONUT DRINK (005-07) | 1.05x (1 in 100 becomes 1 in 95) | 1.025x (1 in 100 becomes about 1 in 97.6, with 100% from the bubble and rift) |
| 72 | 3 | Uber Gifts (011-19) | 10.99x at level 999 | 5x |
| 73 | 3 | Domeo Magmus Card (013-39) | +10.5% at card level 7 | +10% |
| 74 | 3 | Mr Pig (014-04) | storage use and infinite teleporting, upgraded | no storage use, and no teleport at 0 teleports left |
| 75 | 3 | Whallamus (015-21) | 15x Class EXP, upgraded | 14.5x |
| 76 | 3 | Armadillo (019-61) | +68 base damage (level 5, 200 Max HP) | +51 base damage (level 5, 200 Max HP) |
| 77 | 3 | $% cheaper Farming Upgrades (021-06) | 20% cheaper at 20 points (60% at 140 points) | 16.7% cheaper at 20 points (58.3% at 140 points) |
| 78 | 3 | Autumn Squirrel (027-13) | 6x acorns at level 100 | 4.59x |
| 79 | 3 | Crown Craze (040-23) | 2x (level 100) | 1.5x (level 100) |
| 80 | 3 | Trapezoidburg (049-45) | +20% (30 to 36) | +6.7% (30 to 32) with a base of 30; +20% only at the bare base of 10 |
| 81 | 3 | Jeweled Cards (050-41) | 18% | 15% |
| 82 | 3 | Generational Gemstones (055-55) | 2.2x for every gemstone at level 200 | 1x for gemstone 5, 2.2x for the others |
| 83 | 3 | +{% Palette Luck (059-25) | +100% Palette Luck, for a bonus that stands at 100 | +0% without Super Bit 38, +100% with it |
| 84 | 3 | No Upgrade Selected (010-33) | +100% (level 100) | +200% |
| 85 | 3 | Litterfish Card (012-62) | +35% (card level 7) | +105% |
| 86 | 3 | Spelunking Specialty (054-31) | 61 max stamina (+57.1%) at level 100, from 39 | 96 max stamina (+57 points) at level 100, from 39 |
| 87 | 3 | Some Commandments (055-43) | 71.4% faster at level 200 | 231% faster (cooldown divided by 3.31) |
| 88 | 3 | Primo Prisma (056-66) | 2.71x at talent level 100 | 20.6x on maps 250 to 299 (chance 0.0206 against 0.0027 on the first maps) |
| 89 | 2.2 | Muscle Memory (020-07) | +50% (200 actions, level 1) | +100% (200 actions, level 1) |
| 90 | 2.2 | Class Exp (020-68) | +22.5% class EXP at level 100, and nothing about skill EXP | +22.5% class EXP and also +22.5% in the skill EXP sum at level 100 |
| 91 | 2 | COOKIN ROADKILL (002-67) | 112.1% longer at level 1000 | 75% longer |
| 92 | 2 | PLUNGING SWORD (006-17) | +10000 base damage at the last level | +6613 base damage (with 222 from other sources) |
| 93 | 2 | Pastpresent Brood (010-36) | 4.77x multi at level 5 (1.75x bigger than 2.73x) | 3.95x multi (1.45x bigger) |
| 94 | 2 | Glowfish Card (012-57) | +21% at card level 7 | +20% |
| 95 | 2 | Chizoar Card (013-42) | +56% at card level 7 | +50% |
| 96 | 2 | MAESTRO (026-41) | +5.71% (2000 bonus levels) | +5% (2000 bonus levels) |
| 97 | 2 | Ribbon Winning (029-09) | +75% (level 50, Writhing Grimoire level 50) | +55% (same levels, no bundle) |
| 98 | 2 | Slow Roast Wiz starts at { sec every wave (039-15) | 18000 sec (level 30) | 14400 sec (level 30) |
| 99 | 2 | }x cheaper summoning upgrades per 50 upg LVs (039-30) | 61x cheaper (level 60) | 50x cheaper (level 60) |
| 100 | 2 | Charming Symbols (046-43) | 2x at level 50 | 1.67x for the first step |
| 101 | 2 | Attacks On Simmer (057-12) | +26.7% | +25% |
| 102 | 2 | Arena rank 25: 35% RESEARCH EXP GAINS (X-25) | +35% Research EXP on reaching rank 25 | +0% on reaching rank 25 (paid at rank 24) |
| 103 | 2 | Dungeon Wallop (001-38) | 4% | 5% |
| 104 | 2 | PROWESESSARY (003-54) | 0.10 (0.05 multiplied by 2) | 0.15 (0.05 + 0.10) |
| 105 | 2 | THUMB POW (005-63) | 1.13x Class EXP at a vial figure of 13 | 1.26x Class EXP (with a talent value of 50) |
| 106 | 2 | Gum Drop (048-65) | 15% | 20% |
| 107 | 1.5 | FUR REFRESHER (005-17) | 1.26x at a vial figure of +26% | 1.173x (with 50% from the second vial) |
| 108 | 1.5 | GOLDEN SPRINKLER (028-48) | 101% (30% x 1.5 x 1.5 x 1.5) at 4 purchases; 45% at 2 | 60% at 4 purchases; 43% at 2 |
| 109 | 1.5 | Rarity of the Egg (010-37) | 3.5x (level 10) | 4.81x (level 10, egg of rarity 1) |
| 110 | 1.5 | Shrine World Tour (037-42) | a shrine in a monster map works in 1 map | it works in every map of its world |
| 111 | 1.1 | +{% reduction in Atom Upgrade Costs, so you can upgrade Atoms more!! (058-19) | 20% less at level 4 | 21.9% less at level 4, alone (28 in the divisor) |
| 112 | 1 | Gilded Efaunt Card (013-37) | +105 at card level 7 | +100 |
| 113 | 1 | Samurai Guardian (014-68) | 4x Villager EXP, upgraded | 3.68x |
| 114 | 1 | Ball Timer Stamp (034-55) | +11.32 hr (level 500) | +10 hr (level 500) |
| 115 | 1 | Ender Pearl (045-12) | +7% | +6% |
| 116 | 1 | Insider Trading (010-52) | 5% less | 8% less |
| 117 | 1 | Shiny Snitch (060-69) | 118 per bundle at level 50 (20 at level 1) | 119 (21 at level 1) |
| 118 | 0.5 | Rift Spooker (014-41) | 7 points (upgraded) | 8 points (7.5, rounded up) |
| 119 | 0.5 | Multiplies your chance to get Double Snail Mail each day by }x (039-45) | 2.5x the chance of a double | the amount itself multiplied, 3.2 mails on average for 1 |
| 120 | 0.4 | Slime (014-47) | +50% upgraded (+25% not upgraded) | +67% upgraded on the rewards of 3 and 6 (+33% not upgraded) |
| 121 | 0.4 | Optimal Optometry (035-14) | 31.8% boost (1.06x of 30%) | 36% boost (1.2x of 30%) |
| 122 | 0.4 | Amber Mitosis (047-44) | 40% at level 40 | 45% |
