# The findings, run in the game's own code (1.27a)

2026-12-23. Each finding of the full run is a case: the save slot that turns the bonus on, the number its text is about, and what the text says must
happen to that number. The game is started on a save with the bonus off and on, twice: with 35 systems of the save emptied ("bare") and with all of
them kept ("full"). Then every proposed fix is made in one changed bundle, and the case is asked again.

| Result | Findings |
| --- | --- |
| Confirmed: the text fails in the game and holds with the proposed fix | 169 |
| Confirmed: the text fails; the text is to change, not the code | 6 |
| A matter of the reading: the game does what another plain reading of the text says | 82 |
| Not a fault: the game does what the text says | 1 |

Trading Rank (008-18) is the one that is no fault: the 10 PTS read as this upgrade's come with a value of the outpost's own (`RoyalMaps` 12), whatever the upgrade.

## Where the text can be read two ways

A run compares the game with one reading of the text, ours. It cannot say which reading the game's maker meant. The Amethyst Rhinestone showed it:
"1.5x faster, applied TWICE" was read as 1.5 x 1.5 = 2.25x, and the game gives 1.5 + 1.5 = 3x on purpose. So a case may now name a second reading,
and the numbers are held against that one too. A finding that fits it is listed apart and is not called a fault. Three readings are known:

| The text | Our first reading | The other reading, which the game follows | Findings |
| --- | --- | --- | --- |
| "applied twice", "1.25x each level" | multiply again each time | each time gives the figure again: 3x, or 2x at the fourth level | 3 |
| `1.05x` beside another `1.05x` | 1.05 x 1.05 | they add up first: 1.10x | 38 |
| `-50% cost`, `30% cheaper` | half the price | the price divided by 1.50 | 41 |

- Settled by the maintainer as no fault: the 41 divisions (Lava uses "100% cheaper" for half off), the 38 multipliers that add up, and the Amethyst Rhinestone.
  That leaves 2 to settle: Profoun-tain and RNG Oxidizing Layer. The table above counts all 82 by what the run found.
- One of the 169 is a placeholder: Blind Adrenaline (053-26), talent 113, is on none of the 33 talent tabs; the Barbarian tab holds talent 81 between 112
  and 114. The other findings were held against the game's own ways to get them, where it has data for that: every item, stamp and set piece has a source,
  every pet an offer, a pull or an event, every talent a tab, every battle reward a battle.
- For a multiplier in a shared sum the check is that the bonus gives something, and no more than its figure. For a price it is the division itself, or less where another bonus shares the divisor.
- The game cannot mean the first reading of "cheaper" everywhere: on the full save the Gold Coupon's figure adds up to 7,479%, and with the proposed
  fixes the sneaking upgrades' price and the ninja's knocked-out time fall below 0. Those fixes must not be proposed as they stand.
- Six texts say themselves that they multiply ("Multiplicative, so +5% here would change a 1 in 100 to 1 in 95", "a brand new multiplier"). They stay
  confirmed: BREWSTACHIO, DONUT DRINK, FUR REFRESHER, Merciless Units, Unit Blood, Cardiovascular.
- A wrong size is no reading: adding 50 where 0.50 is meant (arena ranks 19 and 24) stays confirmed.

## What a confirmation says, and what it does not

- 111 findings were measured on the piece of code that holds the bonus. Each was followed to the last number it goes into. For 78 the game was asked
  for that number, and the bonus moves it in all 78. For 33 the piece stands in an event, a random draw or a place no question reaches, and the code after it was
  read instead: "read" in the last column. None of the 111 was refuted.
- With the fix the last number is that of a game with every other fix made too, so compare the shares, not the amounts.
- "The number itself" means the case already measures a named function's answer.
- By the reviewers' confidence, 138 of the 175 confirmed are high, 21 medium and 16 low.
- Some cases set what the maps, a screen or the laboratory work out, where a save alone does not reach that state.
- The last offer of the Killroy Skull Shop (037-32) names nothing to measure: the bundle's one read of it is the shop's own print, and four likely numbers do not move.
- For the arena ranks 16 and 21 the case takes all the ranks with the same effect together: each is earned first and alone gives what it says.
- The figure a text shows was asked of the game where a call gives it, and typed from the finding elsewhere.
- Many are judged on the bare account only, because on a full one the sum a bonus joins holds others.

Cases: `tests/fixtures/text_findings/`. Slots: `overrides/names/bonus_slots.toml`. Run: `python -m idleonwikibot.core.tools.checks.property_findings`
(`--only` takes finding numbers). The same numbers as data: `game` on each row of `L4-full/findings.json` in the shared notes folder.

## Confirmed, and the fix is right (169)

| Finding | Text of the case | Now | With the fix | The last number |
| --- | --- | --- | --- | --- |
| BOATY BUBBLE (003-31) | +{% Sailing Speed for all boats | 1.192 to 2.201 (1.847x), bare: 1.00935 more, where the text says 1.26168 | 1.24 to 2.502 (2.017x), bare | boat speed: 8.836e+06 to 1.632e+07 (1.847x); with the fix 1.134e+07 to 2.288e+07 (2.017x) |
| OJ JOOCE (005-32) | +{% Sailing Speed | 15.52 to 15.72 (1.013x), bare: 0.208 more, where the text says 0.26 | 19.15 to 19.41 (1.014x), bare | boat speed: 8.836e+06 to 8.955e+06 (1.013x); with the fix 1.134e+07 to 1.15e+07 (1.014x) |
| Crawler Card (012-30) | +28% Sailing Speed (Passive), card level 7 | 1 to 1.224 (1.224x), bare: 0.224 more, where the text says 0.28 | 1 to 1.28 (1.28x), bare | boat speed: 7.478e+06 to 9.153e+06 (1.224x); with the fix 9.218e+06 to 1.18e+07 (1.28x) |
| Kattlekruk Card (013-38) | +42% Sailing Speed (Passive), card level 7 | 1.192 to 1.528 (1.282x), bare: 0.336 more, where the text says 0.42 | 1.24 to 1.66 (1.339x), bare | boat speed: 8.914e+06 to 1.143e+07 (1.282x); with the fix 1.143e+07 to 1.53e+07 (1.339x) |
| Popped Corn (018-29) | +{% Sailing Speed | 15.52 to 18 (1.16x), bare: 2.48608 more, where the text says 3.1076 | 19.15 to 22.29 (1.164x), bare | boat speed: 8.836e+06 to 1.025e+07 (1.16x); with the fix 1.134e+07 to 1.32e+07 (1.164x) |
| Bagur (019-38) | +{% Sailing Speed | 15.52 to 19.52 (1.258x), bare: 4 more, where the text says 5 | 19.15 to 24.15 (1.261x), bare | boat speed: 8.836e+06 to 1.111e+07 (1.258x); with the fix 1.134e+07 to 1.43e+07 (1.261x) |
| Purrmep (019-55) | +{% Boat Sailing speed | 1.192 to 1.804 (1.514x), bare: 0.612269 more, where the text says 0.765337 | 1.24 to 2.005 (1.617x), bare | boat speed: 8.836e+06 to 1.337e+07 (1.514x); with the fix 1.134e+07 to 1.834e+07 (1.617x) |
| Sailboat Stamp (034-12) | +{% Sailing Speed | 15.52 to 16.32 (1.052x), bare: 0.8 more, where the text says 1 | 19.15 to 20.15 (1.052x), bare | boat speed: 8.836e+06 to 9.292e+06 (1.052x); with the fix 1.134e+07 to 1.193e+07 (1.052x) |
| MSA now gives +{% bonus Sailing Speed (041-01) | MSA now gives +{% bonus Sailing Speed | 14.58 to 15.52 (1.064x), bare: 0.936 more, where the text says 1.17 | 17.98 to 19.15 (1.065x), bare | boat speed: 8.303e+06 to 8.836e+06 (1.064x); with the fix 1.065e+07 to 1.134e+07 (1.065x) |
| SAILING 200 (044-14) | +15% BOAT SAILING SPEED | 15.52 to 15.65 (1.009x), bare: 0.136 more, where the text says 0.15 | 19.15 to 19.3 (1.008x), bare | boat speed: 8.836e+06 to 8.914e+06 (1.009x); with the fix 1.134e+07 to 1.143e+07 (1.008x) |
| 10 AD Tablet (044-66) | +}% speed | 15.52 to 40.6 (2.617x), bare: 25.088 more, where the text says 31.36 | 19.15 to 50.51 (2.638x), bare | boat speed: 8.836e+06 to 2.312e+07 (2.617x); with the fix 1.134e+07 to 2.992e+07 (2.638x) |
| C. Shanti Minor (048-53) | +20% Sailing SPD | 15.52 to 15.68 (1.01x), bare: 0.16 more, where the text says 0.2 | 19.15 to 19.35 (1.01x), bare | boat speed: 8.836e+06 to 8.927e+06 (1.01x); with the fix 1.134e+07 to 1.146e+07 (1.01x) |
| Boat (049-65) | %@Sailing Spd | 1.936 to 24.38 (12.59x), bare: 22.4479 more, where the text says 28.0599 | 2.17 to 30.23 (13.93x), bare | boat speed: 1.102e+06 to 1.389e+07 (12.59x); with the fix 1.285e+06 to 1.791e+07 (13.93x) |
| Speedy Sailing (060-29) | +{% Faster Sailing speed for all boats! | 15.52 to 16.32 (1.052x), bare: 0.8 more, where the text says 1 | 19.15 to 20.15 (1.052x), bare | boat speed: 8.836e+06 to 9.292e+06 (1.052x); with the fix 1.134e+07 to 1.193e+07 (1.052x) |
| LO COST MO JADE (003-49) | The Jade Cost of 'Currency Conduit' scales {% slower: at level 0 nothing has scaled yet | 4.421 to 2.239 (0.5065x), bare: changes by -2.18163, which the text does not say | 0.6856 to 0.6856 (1x), bare | the number itself |
| Demonicle (036-04) | The first 5 upgrades in the Royal Armory are 50% cheaper: the 6th and the 9th | 71.57 to 71.57 (1x), bare: 1 times, where the text says 0.5 | 71.57 to 35.78 (0.5x), bare | the number itself |
| Pair (036-19) | The first 10 upgrades in the Royal Armory are an extra 30% cheaper | 71.57 to 71.57 (1x), bare: 1 times, where the text says 0.7 | 35.78 to 25.05 (0.7x), bare | the number itself |
| Cheaper Bargain (046-44) | The cost of 'Way of Bargain' upgrade goes up }x slower, level 100 (2x slower is half the growth) | 0.13 to 0.1219 (0.9375x), bare: 0.9375 times, where the text says 0.5 | 0.13 to 0.065 (0.5x), bare | Way of Bargain price: 1.265e+07 to 3.193e+06 (0.2524x); with the fix 1.962e+06 to 3.673e+04 (0.01872x) |
| Cheaper Stealth (046-47) | The cost of 'Way of Stealth' upgrade goes up }x slower, level 100 (2x slower is half the growth) | 0.08 to 0.075 (0.9375x), bare: 0.9375 times, where the text says 0.5 | 0.08 to 0.04 (0.5x), bare | Way of Stealth price: 0.9873 to 0.2834 (0.2871x); with the fix 0.1531 to 0.0084 (0.05486x) |
| +{% reduction in Atom Upgrade Costs, so you can upgrade Atoms more!! (058-19) | 20% reduction in Atom Upgrade Costs, level 4 (5% each) | 2.023e+10 to 1.58e+10 (0.7812x), bare: 0.78125 times, where the text says 0.8 | 2.023e+10 to 1.618e+10 (0.8x), bare | the number itself |
| Cob Enjoyer (001-31) | +15% All Skill EXP | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.45 to 20.6 (1.007x), bare | the number itself |
| Long Live Bagur (002-01) | +10% All Skill EXP | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.45 to 20.55 (1.005x), bare | the number itself |
| Smokin' Stars (002-26) | +20% All Skill EXP | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.45 to 20.65 (1.01x), bare | the number itself |
| Supernatural Gamer (002-34) | +10% All Skill EXP | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.45 to 20.55 (1.005x), bare | the number itself |
| Carrotman (010-07) | +{ Base Efficiency for All Skills (Carrotman): Spelunking | 23.01 to 23.01 (1x), bare: adds nothing | 1363 to 2293 (1.683x), bare | the number itself |
| Spring Splendor Card (013-26) | +14% All Skill EXP (Passive), card level 7 | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.45 to 20.55 (1.005x), bare | the number itself |
| Whale (014-10) | 2x All Skill EXP gain | 19.81 to 19.81 (1x), bare: 1 times, where the text says 2 | 20.45 to 40.89 (2x), bare | the number itself |
| Bloque (014-18) | +20% All Skill EXP | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.45 to 20.65 (1.01x), bare | the number itself |
| CHIZOAR_SET (022-26) | +40% All Skill EXP Gain | 4.452e+07 to 4.452e+07 (1x), bare: does not rise | 19.77 to 20.17 (1.02x), bare | the number itself |
| Skilley Skillet (029-59) | +{% Skill EXP for all skills | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.44 to 20.63 (1.009x), bare | the number itself |
| Motherlode Trickledown (031-13) | +50% All Skill EXP gain, 5 Motherlode Layers | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.45 to 20.95 (1.024x), bare | the number itself |
| Trench Trickledown (031-34) | +50% All Skill EXP gain, 5 Motherlode Layers | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.45 to 20.95 (1.024x), bare | the number itself |
| Golden Ham (033-14) | Increases Skill EXP earned from all skills by [% | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.45 to 20.85 (1.02x), bare | the number itself |
| Multitool Stamp (034-15) | +{ All Skill Efficiency (Multitool Stamp): Spelunking | 23.01 to 23.01 (1x), bare: adds nothing | 1363 to 1923 (1.411x), bare | the number itself |
| Galvanic Processor (037-58) | +{ Base Efficiency for all skills (Galvanic Processor): Spelunking | 23.01 to 23.01 (1x), bare: adds nothing | 1363 to 1944 (1.427x), bare | the number itself |
| Skillium Fancyson (038-68) | 4x higher EXP gain for all skills, except Research and W7 Skill 3 | 19.81 to 19.81 (1x), bare: 1 times, where the text says 4 | 20.45 to 81.78 (4x), bare | the number itself |
| Myriad Crate (042-46) | +{% All Skills exp | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 19.87 to 20.7 (1.042x), bare | the number itself |
| MINING 400 (044-06) | +10% ALL SKILL EXP | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 25.27 to 25.37 (1.004x), bare | the number itself |
| MINING 1000 (044-08) | +25% ALL SKILL EXP | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 25.37 to 25.62 (1.01x), bare | the number itself |
| Happy Dude (057-45) | +100% Exp Gain for all Skills, talent level 100 | 4.707e+07 to 4.707e+07 (1x), bare: adds nothing | 20.45 to 21.93 (1.072x), bare | the number itself |
| Greatest Desire (025-43) | Desire a currency, making them worth }x more when collected: Moolah, level 60 | 1.304 to 2.608 (2x), bare: 2 times, where the text says 4 | 1.304 to 5.215 (4x), bare | the number itself |
| Stackin' Monayy (025-57) | Moolah Stacks are worth }x more, level 100 | 92.2 to 130.4 (1.414x), bare: 1.41414 times, where the text says 2 | 6521 to 1.304e+04 (2x), bare | the number itself |
| Grand Captain (001-51) | 20% Captain EXP for sailing | 0 to 3, bare: 3 more, where the text says 20 | 0 to 20, bare | captain EXP: 1.919 to 1.956 (1.02x); with the fix 1.919 to 2.169 (1.13x) |
| ALL FOR KILL (002-64) | Attack Talents give +{% higher bonuses to Offline Gains | 0 to 25, bare: 25 more, where the text says 36.3636 | 0 to 36.36, bare | AFK attack talents: 10.91 to 13.31 (1.221x); with the fix 10.91 to 14.41 (1.321x) |
| COOKIN ROADKILL (002-67) | Cranium Cooking lasts {% longer, level 1000 | 1 to 1.75 (1.75x), bare: 1.75 times, where the text says 2.1215 | 1 to 2.121 (2.121x), bare | read: The time is handed to the buff as it is. |
| Uber Gifts (011-19) | The passive bonus of your gifts is }x higher! | 1 to 5 (5x), bare: 5 times, where the text says 10.99 | 1 to 10.99 (10.99x), bare | gifts: 100 to 500 (5x); with the fix 100 to 1099 (10.99x) |
| Glowfish Card (012-57) | +21% Research EXP (Passive), card level 7 | 0 to 20, bare: 20 more, where the text says 21 | 0 to 21, bare | research EXP: 5.904 to 6.653 (1.127x); with the fix 148 to 167.7 (1.133x) |
| Gilded Efaunt Card (013-37) | +105 Star Talent Pts (Passive), card level 7 | 0 to 100, bare: 100 more, where the text says 105 | 0 to 105, bare | star talent points: 4637 to 4737 (1.022x); with the fix 4637 to 4742 (1.023x) |
| Domeo Magmus Card (013-39) | +10.5% Total Drop Rate (Passive), card level 7 | 0 to 10, bare: 10 more, where the text says 10.5 | 0 to 10.5, bare | drop rate: 23.07 to 23.24 (1.007x); with the fix 23.23 to 23.4 (1.008x) |
| Chizoar Card (013-42) | +56% Cog Build Spd (Passive), card level 7 | 0 to 50, bare: 50 more, where the text says 56 | 0 to 56, bare | cog build speed: 1 to 1.5 (1.5x); with the fix 1 to 1.56 (1.56x) |
| Cool Bird (014-05) | 4x Coins from Mobs (Cool Bird) | 1 to 5 (5x), bare: 5 times, where the text says 6 | 1 to 6 (6x), bare | monster cash: 8.642e+05 to 4.321e+06 (5x); with the fix 2.598e+06 to 1.039e+07 (4x) |
| Mallay (014-09) | 1.30x Drop Rate (Mallay) | 23.04 to 29.95 (1.3x), bare: 1.3 times, where the text says 1.5 | 23.19 to 34.79 (1.5x), bare | the number itself |
| Abomination Slayer XI (015-33) | +100% Tempest Minimum DMG, level 100 | 0.2 to 0.7 (3.5x), bare: 0.5 more, where the text says 1 | 0.2 to 1.2 (6x), bare | least damage in Tempest Form: 0.2 to 0.7 (3.5x); with the fix 0.2 to 1.2 (6x) |
| Abomination Slayer XIV (015-36) | +{% Multishot Chance in Tempest Mode | 0 to 800, bare: 800 more, where the text says 2000 | 0 to 2000, bare | the number itself |
| Fire Weapon Drops (016-14) | +{% chance for Fire Tempest Weapons to be more powerful: level 240 to level 400 | 0.92 to 0.92 (1x), bare: adds nothing | 0.92 to 1 (1.087x), bare | read: It is the least of the random number that, to the 15th power, gives the weapon's power and its other stats. |
| Grass Weapon Drops (016-15) | +{% chance for Grass Tempest Weapons to be more powerful: level 240 to level 400 | 0.92 to 0.92 (1x), bare: adds nothing | 0.92 to 1 (1.087x), bare | read: It is the least of the random number that, to the 15th power, gives the weapon's power and its other stats. |
| Ice Weapon Drops (016-17) | +{% chance for Ice Tempest Weapons to be more powerful: level 240 to level 400 | 0.92 to 0.92 (1x), bare: adds nothing | 0.92 to 1 (1.087x), bare | read: It is the least of the random number that, to the 15th power, gives the weapon's power and its other stats. |
| Multishot (016-36) | +{% Multishot Chance in Tempest Mode | 0 to 800, bare: 800 more, where the text says 1000 | 0 to 1000, bare | the number itself |
| Tempest Accuracy III (016-70) | +{% Multishot Chance in Tempest Mode | 0 to 800, bare: 800 more, where the text says 2000 | 0 to 2000, bare | the number itself |
| Wind Weapon Drops (017-42) | +{% chance for Wind Tempest Weapons to be more powerful: level 240 to level 400 | 0.92 to 0.92 (1x), bare: adds nothing | 0.92 to 1 (1.087x), bare | read: It is the least of the random number that, to the 15th power, gives the weapon's power and its other stats. |
| Armadillo (019-61) | +3 base damage for every 10 Max HP you have | 0 to 45, bare: 45 more, where the text says 6924 | 0 to 7359, bare | read: It is added to the base damage, which every factor of the dungeon damage multiplies. |
| Muscle Memory (020-07) | Each skilling action increases damage by +0.5% up to +50%: 200 actions | 0 to 100, bare: 100 more, where the text says 50 | 0 to 50, bare | read: It joins the sum of percentages that is one of the three factors of the dungeon damage. |
| +{ Critters (024-39) | +{ Critters | 0 to 20, bare: 20 more, where the text says 30.15 | 0 to 30.15, bare | critters: 2208 to 4311 (1.952x); with the fix 3327 to 8080 (2.429x) |
| MAESTRO (026-41) | +{% PRINTER SAMPLE SIZE (MAESTRO) | 0 to 5, bare: 5 more, where the text says 5.71028 | 0 to 5.71, bare | printer sample size: 0.3583 to 0.4083 (1.14x); with the fix 0.3583 to 0.4154 (1.159x) |
| Ribbon Winning (029-09) | +{% chance for rare quality | 0.1 to 0.65 (6.5x), bare: 0.55 more, where the text says 0.75 | 0.1 to 0.85 (8.5x), bare | read: A random number is held against it for each step of the ribbon. |
| Craps (029-51) | +{% chance to get an AFK Reroll | 0 to 10.75, bare: 10.7526 more, where the text says 14 | 0 to 14, bare | read: A random number from 0.05 to 100 is held against it. |
| Ball Timer Stamp (034-55) | +{hr Arcade Ball claim max time | 0 to 10, bare: 10 more, where the text says 11.3208 | 0 to 11.32, bare | arcade claim time: 1.728e+05 to 2.088e+05 (1.208x); with the fix 1.728e+05 to 2.136e+05 (1.236x) |
| Grounded Motherboard (037-60) | +30% Move Speed if total is less than 170%: from 162.5% | 1.62 to 1.75 (1.08x), bare: 0.13 more, where the text says 0.3 | 1.62 to 1.92 (1.185x), bare | read: It is the character's speed, rounded down to a hundredth. |
| Slow Roast Wiz starts at { sec every wave (039-15) | Slow Roast Wiz starts at { sec every wave | 0 to 1.44e+04, bare: 14400 more, where the text says 18000 | 0 to 1.8e+04, bare | read: The wave's clock is set to it. |
| }x cheaper summoning upgrades per 50 upg LVs (039-30) | }x cheaper summoning upgrades per 50 upg LVs | 1 to 50 (50x), bare: 50 times, where the text says 61 | 1 to 61 (61x), bare | summoning cost: 6.681e+16 to 1710 (2.56e-14x); with the fix 6.681e+16 to 348.5 (5.216e-15x) |
| Crown Craze (040-23) | Boosts your odds of revealing Blue Crown backgrounds by }x | 0.06667 to 0.1 (1.5x), bare: 1.5 times, where the text says 2 | 0.06667 to 0.1333 (2x), bare | blue crown odds: 0.06667 to 0.1 (1.5x); with the fix 0.06667 to 0.1333 (2x) |
| Arrowhead (044-68) | 2.50x higher chance to get rare chests! | 1 to 1.75 (1.75x), bare: 1.75 times, where the text says 2.5 | 1 to 2.5 (2.5x), bare | read: The chest's random number is divided by it, and is then held against each rarity's own limit. |
| Ender Pearl (045-12) | +7% Research AFK gains rate, the last form | 0 to 6, bare: 6 more, where the text says 7 | 0 to 7, bare | research AFK: 0.05 to 0.11 (2.2x); with the fix 0.05 to 0.12 (2.4x) |
| +{% Rare Chest Chance (045-43) | +40% Rare Chest Chance | 1 to 1.2 (1.2x), bare: 1.2 times, where the text says 1.4 | 1 to 1.4 (1.4x), bare | read: The chest's random number is divided by it, and is then held against each rarity's own limit. |
| Jeweled Cards (050-41) | {% chance to draw a Jeweled variant of any card | 0 to 0.15, bare: 0.15 more, where the text says 5.4 | 0 to 5.4, bare | read: A random number is held against it for each card drawn. |
| Blood Marrow (056-60) | +{% Multiplicative Meal Cooking Spd per total LV of all Meals: 500 levels | 1.01 to 2.448 (2.423x), bare: 2.42349 times, where the text says 144.773 | 1 to 144.8 (144.8x), bare | cooking speed: 7.536e+17 to 1.826e+18 (2.423x); with the fix 7.659e+17 to 1.109e+20 (144.8x) |
| Attacks On Simmer (057-12) | Attack moves boost your AFK gains +{% more | 0 to 25, bare: 25 more, where the text says 30 | 0 to 30, bare | AFK attack talents: 9.623 to 12.03 (1.25x); with the fix 9.623 to 12.51 (1.3x) |
| Tiptoe Quickness (057-28) | +{% Movement Speed, if you're under 200% Speed: from 164% | 1.64 to 1.75 (1.067x), bare: 0.11 more, where the text says 0.16 | 1.64 to 1.8 (1.098x), bare | read: It is the character's speed, rounded down to a hundredth. |
| Dungeon Wallop (001-38) | 4% Crit Chance Bonus for all characters outside of dungeon | 0 to 5, bare: 5 more, where the text says 4 | 0 to 4, bare | critical chance: 2361 to 2366 (1.002x); with the fix 2361 to 2365 (1.002x) |
| I LOVE These Mobs (001-59) | 10 Tab 3 Talent Pts | 0 to 8, bare: 8 more, where the text says 10 | 0 to 10, bare | talent points of tab 3: 5256 to 5264 (1.002x); with the fix 5256 to 5266 (1.002x) |
| BREWSTACHIO (002-65) | +{% Brew Speed. This a multiplicative bonus | 1.617 to 2.033 (1.258x), bare: 1.25773 times, where the text says 1.41667 | 1.617 to 2.29 (1.417x), bare | brew speed, last: 7432 to 9347 (1.258x); with the fix 7432 to 1.053e+04 (1.417x) |
| PROWESESSARY (003-54) | The Prowess Bonus for every skill is multiplied by {: with no other prowess there is none to multiply | -0.1 to 0.1415 (-1.415x), bare: changes by 0.241509, which the text does not say | 0 to 0, bare | Mining prowess: 0.002778 to 0.1028 (37x); with the fix 0.002778 to 0.002778 (1x) |
| DONUT DRINK (005-07) | +{% Chance to breed a new pet. Multiplicative | 6 to 6.663 (1.11x), bare: 1.1105 times, where the text says 1.663 | 6 to 9.978 (1.663x), bare | breeding chance: 1.5 to 1.666 (1.11x); with the fix 1.5 to 2.494 (1.663x) |
| FUR REFRESHER (005-17) | +{% higher Shiny Critter chance. This is a multiplier | 3.376 to 4.643 (1.375x), full: 1.37536 times, where the text says 2.2672 | 1 to 1.24 (1.24x), bare | shiny critter chance: 6 to 7.44 (1.24x); with the fix 6 to 7.44 (1.24x) |
| THUMB POW (005-63) | you'll get {% more Class EXP than you usually do | 50 to 63 (1.26x), bare: 1.26 times, where the text says 1.13 | 50 to 56.5 (1.13x), bare | EXP conversion: 0.5 to 0.63 (1.26x); with the fix 0.5 to 0.565 (1.13x) |
| PLUNGING SWORD (006-17) | Boosts base damage by +{ | 6.194e+04 to 6.221e+04 (1.004x), bare: 276.579 more, where the text says 10000 | 6.214e+04 to 7.214e+04 (1.161x), bare | the number itself |
| Magnesium - Trap Compounder (008-32) | Every day, critters gained from traps increases by +{%: day 60, level 20 | 1.061e+07 to 1.061e+07 (1x), bare: 1 times, where the text says 13 | 1.599e+07 to 2.078e+08 (13x), bare | the number itself |
| Nitrogen - Construction Trimmer (008-34) | Gold trimmed construction slots give +{% more build rate than before | 3 to 4.5 (1.5x), bare: 1.5 times, where the text says 2.5 | 3 to 7.5 (2.5x), bare | trimmed slot, last: 3 to 4.5 (1.5x); with the fix 3 to 7.5 (2.5x) |
| Arena rank 19: 1.30X TOTAL SPELUNKING POW (009-53) | 1.30X TOTAL SPELUNKING POW | 2261 to 7.01e+04 (31x), bare: 31 times, where the text says 1.3 | 2279 to 2962 (1.3x), bare | the number itself |
| Arena rank 24: 1.50X TOTAL SPELUNKING POW (009-59) | 1.50X TOTAL SPELUNKING POW | 7.01e+04 to 1.832e+05 (2.613x), bare: 2.6129 times, where the text says 1.5 | 2962 to 4444 (1.5x), bare | the number itself |
| Pastpresent Brood (010-36) | The 4th Breeding Multi, Pastpres, 1.75x bigger, level 5 | 2.728 to 3.95 (1.448x), bare: 1.44762 times, where the text says 1.75 | 2.728 to 4.775 (1.75x), bare | the number itself |
| Fishermaster (010-46) | +15% Fishing Efficiency, now and forever. | 1.553e+09 to 1.68e+09 (1.081x), bare: 1.08136 times, where the text says 1.15 | 1.613e+09 to 1.855e+09 (1.15x), bare | the number itself |
| Glunko The Massive (014-46) | Glunko upgraded: 5x Total Damage, from 3x | 3 to 3 (1x), bare: 1 times, where the text says 1.66667 | 3 to 5 (1.667x), bare | max damage: 3.127e+13 to 3.127e+13 (1x); with the fix 4.387e+13 to 7.312e+13 (1.667x) |
| Slime (014-47) | +25% Golden Balls earned in Arcade for Upgrades (Slime) | 3 to 4 (1.333x), bare: 1.33333 times, where the text says 1.25 | 3 to 3.75 (1.25x), bare | read: The bought upgrade and the server's own factor multiply it; the rounded result is added to the balls. |
| Class Exp (020-68) | +{% Class Exp, and nothing about the skills' EXP, level 100 | 1801 to 1823 (1.012x), bare: changes by 22.5, which the text does not say | 1807 to 1807 (1x), bare | the number itself |
| $% cheaper Farming Upgrades (021-06) | $% cheaper Farming Upgrades | 2.535e+30 to 1.056e+30 (0.4167x), bare: 0.416667 times, where the text says 0.44 | 2.535e+30 to 1.056e+30 (0.4167x), bare | the number itself |
| DEMENTIA_SET (022-28) | +50% Critters gained (DEMENTIA_SET) | 1.015e+07 to 1.015e+07 (1x), bare: 1 times, where the text says 1.5 | 1.018e+07 to 1.527e+07 (1.5x), bare | the number itself |
| Glass Dice (022-66) | +50% total Crystal Mob Spawn Chance | 0.001501 to 0.004001 (2.665x), bare: 2.66533 times, where the text says 1.5 | 0.001501 to 0.002252 (1.5x), bare | the number itself |
| RANK BOOST (025-01) | Plots earn +{% more Rank XP when a crop is collected | 6.644e+07 to 1.701e+10 (256x), bare: 256 times, where the text says 16 | 6.644e+07 to 1.063e+09 (16x), bare | read: It is added to the plot's rank EXP. |
| +{% Spelunking EXP Gain (026-21) | +{% Spelunking EXP Gain | 5.67 to 8.17 (1.441x), bare: 1.44091 times, where the text says 3.5 | 38.4 to 134.4 (3.5x), bare | the number itself |
| GOLDEN SPRINKLER (028-48) | a 30% chance to not use up its charge! Each additional purchase boosts this chance by 1.5x: the second | 0.3 to 0.43 (1.433x), bare: 1.43333 times, where the text says 1.5 | 0.3 to 0.45 (1.5x), bare | the number itself |
| Optimal Optometry (035-14) | your Kaleidoscopes have a 1.06x larger boost to adjacent magnifiers! | 0.3 to 0.36 (1.2x), bare: 1.2 times, where the text says 1.06 | 0.3 to 0.318 (1.06x), bare | the number itself |
| Pure Opal Navette (038-12) | +10% higher effects from all active bonuses and jewels within the Mainframe | 0.5 to 0.5 (1x), bare: 1 times, where the text says 1.1 | 0.5 to 0.55 (1.1x), bare | the number itself |
| COOKING 200 (044-61) | +10% COOKING EFFICIENCY | 8.089e+04 to 8.12e+04 (1.004x), bare: 1.00384 times, where the text says 1.1 | 8.264e+04 to 9.09e+04 (1.1x), bare | the number itself |
| Gum Drop (048-65) | +15% to get a Time Candy | 0 to 20, bare: 20 more, where the text says 15 | 0 to 15, bare | the number itself |
| Trapezoidburg (049-45) | +20% Critters/Trap | 1041 to 1043 (1.002x), bare: 1.00192 times, where the text says 1.2 | 1041 to 1250 (1.201x), bare | the number itself |
| Merciless Units (050-47) | Increases the DMG of all summoned units in competition by a brand new multiplier of +{% | 3 to 3.8 (1.267x), bare: 1.26667 times, where the text says 1.8 | 3 to 5.4 (1.8x), bare | the number itself |
| Unit Blood (051-05) | Increases the HP of all summoned units in competition by a brand new multiplier of +{% | 3.8 to 4.8 (1.263x), bare: 1.26316 times, where the text says 2 | 3.8 to 7.6 (2x), bare | unit HP: 5.8 to 6.8 (1.172x); with the fix 5.8 to 9.6 (1.655x) |
| <x Winner Bonuses (051-43) | <x Winner Bonuses: 50 points | 13.12 to 13.12 (1x), bare: 1 times, where the text says 1.5 | 13.12 to 19.69 (1.5x), bare | the number itself |
| Fuel Capacity I (052-59) | +{ max Fuel Capacity | 200 to 300 (1.5x), bare: 100 more, where the text says 50 | 200 to 250 (1.25x), bare | the number itself |
| Fuel Capacity II (052-60) | +{ max Fuel Capacity (without the text's own x bonus) | 200 to 600 (3x), bare: 400 more, where the text says 200 | 200 to 400 (2x), bare | the number itself |
| Fuel Capacity III (052-61) | +{ max Fuel Capacity (without the text's own x bonus) | 200 to 3200 (16x), bare: 3000 more, where the text says 1500 | 200 to 1700 (8.5x), bare | the number itself |
| Fuel Capacity IV (052-62) | +{ max Fuel Capacity (without the text's own x bonus) | 200 to 2.02e+04 (101x), bare: 20000 more, where the text says 10000 | 200 to 1.02e+04 (51x), bare | the number itself |
| Fuel Capacity V (052-63) | +{ max Fuel Capacity (without the text's own x bonus) | 200 to 1.002e+05 (501x), bare: 100000 more, where the text says 50000 | 200 to 5.02e+04 (251x), bare | the number itself |
| Blind Adrenaline (053-26) | +}% Damage (Blind Adrenaline) | 1364 to 1401 (1.027x), bare: 37.3737 more, where the text says 14.9495 | 1364 to 1379 (1.011x), bare | max damage: 1.042e+13 to 1.048e+13 (1.006x); with the fix 1.462e+13 to 1.466e+13 (1.002x) |
| Spelunking Specialty (054-31) | +{% Max Stamina | 3234 to 3291 (1.018x), bare: 1.01763 times, where the text says 1.57143 | 3234 to 5082 (1.571x), bare | the number itself |
| Smart Efficiency (055-59) | Increases the total efficiency of all specialized skills by {% | 0 to 9386, full: 9386 more, where the text says 938.6 | 0 to 368.5, bare | worship efficiency: 8.314e+05 to 8.314e+05 (1x); with the fix 8.486e+05 to 3.194e+06 (3.764x) |
| Cardiovascular! (057-16) | +{% additional card drop chance. It's multiplicative | 1.483 to 1.589 (1.072x), bare: 1.07151 times, where the text says 1.375 | 1.539 to 2.117 (1.375x), bare | the number itself |
| Mega Crit (057-27) | can Mega Crit for +}% more dmg (200% is there without it) | 6 to 6 (1x), bare: 0 more, where the text says 2 | 11.44 to 13.44 (1.175x), bare | read: It is the multiplier the hit is dealt with. |
| Weapon Craft (060-44) | All crafted weapons give +{% more damage. | 0 to 20, bare: 20 more, where the text says 50 | 0 to 50, bare | max damage: 1.042e+13 to 1.045e+13 (1.003x); with the fix 1.462e+13 to 1.473e+13 (1.007x) |
| Too Cute To Live (002-45) | 5% Total Multikill on all monsters | 0 to 1, bare: 1 more, where the text says 5 | 0 to 5, bare | multikill: 210 to 210 (1x); with the fix 210 to 211 (1.005x) |
| MAGE IS BEST (003-07) | All purple passive bonuses give {x more to mages: Tachyon Bubble | 88.67 to 88.67 (1x), bare: 1 times, where the text says 4.96533 | 88.67 to 440.3 (4.965x), bare | the number itself |
| SEVERAPURPLE (003-17) | The following purple bubbles give {x higher bonus: the 5th | 62.5 to 62.5 (1x), bare: 1 times, where the text says 4.41969 | 62.5 to 276.2 (4.42x), bare | the number itself |
| WARRIORS RULE (004-20) | All orange passive bubbles give {x more to warriors: Royal Riches | 14.29 to 14.29 (1x), bare: 1 times, where the text says 4.96533 | 14.29 to 70.93 (4.965x), bare | the number itself |
| ARCHER OR BUST (004-24) | All green passive bonuses give {x more to archers: Dust Bubble | 33.33 to 33.33 (1x), bare: 1 times, where the text says 4.96533 | 33.33 to 165.5 (4.965x), bare | the number itself |
| Parchment of Enchantment (007-61) | Verminous Rats now have a 1 in 1000 chance to drop Parchments: none before | 0.001 to 0.001 (1x), bare: 0 more, where the text says 0.001 | 0 to 0.001, bare | the number itself |
| Royal Marble (008-01) | Mobs have a 1 in $ chance to drop Marble: the odds of the map one stands on | 909.1 to 909.1 (1x), bare: 1 times, where the text says 11.8 | 909.1 to 1.073e+04 (11.8x), bare | read: It is the number the screen prints. |
| No Upgrade Selected (010-33) | upgrading this 'nothing' bonus actually boosts breeding exp gain 1% per LV, level 100 | 27.93 to 29.93 (1.072x), bare: 2 more, where the text says 1 | 46 to 47 (1.022x), bare | the number itself |
| Rarity of the Egg (010-37) | }x Chance to increase the rarity of another egg, level 10, an egg of rarity 1 | 0.0841 to 0.4046 (4.811x), bare: 4.81094 times, where the text says 3.5 | 0.0841 to 0.2944 (3.5x), bare | read: A random number is held against it, and the egg goes up one rarity. |
| Insider Trading (010-52) | All stamps cost 5% less coins to upgrade. | 1 to 0.92 (0.92x), bare: 0.92 times, where the text says 0.95 | 1 to 0.95 (0.95x), bare | stamp price: 10 to 9.2 (0.92x); with the fix 10 to 9.5 (0.95x) |
| 2X Smoke (010-66) | You now get double Smoked Meat when curing! At most two portions, level 999 | 1 to 20.98 (20.98x), bare: 19.98 more, where the text says 1 | 1 to 2 (2x), bare | the number itself |
| Litterfish Card (012-62) | +35% Spelunk Amber (Passive), card level 7 | 1 to 2.05 (2.05x), bare: 2.05 times, where the text says 1.35 | 1 to 1.35 (1.35x), bare | amber: 4.537 to 9.3 (2.05x); with the fix 4.576 to 6.178 (1.35x) |
| Mr Pig (014-04) | Mr Pig upgraded still gives Storage Quickref Usage | 1 to 0 (0x), bare: changes by -1, which the text does not say | 1 to 1 (1x), bare | read: The click on the stamp screen asks this itself. |
| Rift Spooker (014-41) | Rift Spooker upgraded: 7 PTS for Cooking Mastery | 479 to 487 (1.017x), bare: 8 more, where the text says 7 | 479 to 486 (1.015x), bare | the number itself |
| Rift Jocund (014-42) | 2x Kills for Opening Portals and Deathnote (Rift Jocund) | 1 to 2.5 (2.5x), bare: 2.5 times, where the text says 3 | 1 to 3 (3x), bare | kills for each kill: 1.418 to 3.546 (2.5x); with the fix 1.418 to 2.836 (2x) |
| Samurai Guardian (014-68) | Samurai Guardian upgraded: 4x Villager EXP | 1 to 3.68 (3.68x), bare: 3.68 times, where the text says 4 | 1 to 4 (4x), bare | villager EXP: 3.312e+11 to 1.219e+12 (3.68x); with the fix 3.317e+11 to 1.327e+12 (4x) |
| Dreadnaught Captain (015-09) | Glimbo's Swap Meet's prices are 15.00x cheaper (Dreadnaught Captain, upgraded) | 4.488e+06 to 8.977e+05 (0.2x), bare: 0.2 times, where the text says 0.0666 | 4.488e+06 to 2.989e+05 (0.0666x), bare | the number itself |
| Whallamus (015-21) | 15x Class EXP (Whallamus, upgraded) | 1 to 14.5 (14.5x), bare: 14.5 times, where the text says 15 | 1 to 15 (15x), bare | class EXP: 820.3 to 1.19e+04 (14.5x); with the fix 165.3 to 2479 (15x) |
| PRODUCT DOUBLER (024-70) | +{% chance for crops to be worth 2x when collected: at most 2x, level 500 | 1 to 16 (16x), bare: 16 times, where the text says 2 | 1 to 2 (2x), bare | crop value: 2 to 25 (12.5x); with the fix 2 to 3 (1.5x) |
| +{% Resources from Caverns (026-24) | +{% Resources from Caverns: The Fountain | 1.7 to 1.7 (1x), bare: 1 times, where the text says 3.04158 | 1.7 to 5.171 (3.042x), bare | the number itself |
| Autumn Squirrel (027-13) | +{% acorns found | 50.12 to 229.8 (4.586x), bare: 4.58594 times, where the text says 6 | 50.12 to 300.7 (6x), bare | read: Rounded down it is the acorns; those above 100 are added to the count at once. |
| Dirty Shovel (027-19) | +{% big nugget luck, level 1 to level 100 | 2.355 to 297.2 (126.2x), bare: 126.2 times, where the text says 2.2396 | 2.378 to 5.326 (2.24x), bare | read: It is the size of the nugget, before the dream's factor. |
| Classy Discoveries (027-49) | 1.01x Class EXP per Spelunk Discovery | 0 to 11.29, bare: 11.2889 more, where the text says 2.26127 | 0 to 2.261, bare | class EXP: 69.06 to 779.6 (11.29x); with the fix 69.48 to 157.1 (2.261x) |
| Coin Supercharger (029-50) | +{% Cash for each world you've reached: standing in the first world, seven reached | 7 to 1 (0.1429x), bare: changes by -6, which the text does not say | 7 to 7 (1x), bare | read: The guild bonus times it is added to the percentages of monster cash. The map moves other parts of that sum too. |
| Cavern Resource Stamp (034-47) | +{% more Resources from all Caverns: The Fountain | 1.7 to 1.7 (1x), bare: 1 times, where the text says 1.66667 | 1.7 to 2.833 (1.667x), bare | the number itself |
| Shrine World Tour (037-42) | A shrine placed within town acts in EVERY map of that world: this one stands on another monster map | 0 to 50.7, bare: changes by 50.7, which the text does not say | 0 to 0, bare | the number itself |
| Spelunker Obol (037-45) | 1.50x higher effects from all active Jewels: the Pure Opal Navette | 10 to 10 (1x), bare: 1 times, where the text says 1.5 | 10 to 15 (1.5x), bare | the number itself |
| Grounded Processor (037-62) | +60% Drop Rate if total is less than 5.00x: from 4.75x | 4.75 to 5 (1.053x), bare: 0.25 more, where the text says 0.6 | 4.75 to 5.35 (1.126x), bare | read: The result is written over the total drop rate. |
| Sapphire Rhinestone (038-23) | Construction slot 1 has }x building Speed: 4.5x with Spelunker Obol | 3 to 3 (1x), bare: 1 times, where the text says 1.5 | 3 to 4.5 (1.5x), bare | the number itself |
| Multiplies your chance to get Double Snail Mail each day by }x (039-45) | Multiplies your chance to get Double Snail Mail each day by }x: a day with no double | 5 to 14 (2.8x), bare: changes by 9, which the text does not say | 5 to 5 (1x), bare | read: The day's reset adds it to the mail. |
| Multiplies Class EXP gain by }x (039-52) | Multiplies Class EXP gain by }x | 69.06 to 69.06 (1x), bare: 1 times, where the text says 2.725 | 69.48 to 189.3 (2.725x), bare | the number itself |
| WORSHIP 200 (044-58) | +10% WORSHIP EFFICIENCY | 0 to 0, bare: 0 more, where the text says 10 | 0 to 10, bare | read: It is added to the percentages that multiply the whole Worship efficiency. The character's own Worship level moves that number too, so it is not asked for. |
| Charming Symbols (046-43) | }x chance to find rarer symbols! | 1 to 1.667 (1.667x), bare: 1.66667 times, where the text says 2 | 1 to 2 (2x), bare | read: A tenth of it is held against a random number for the first step; the next two steps divide the upgrade by 200. |
| Kelp Primeval (047-07) | }x Total Spelunking POW, chapter level 100 | 2261 to 2261 (1x), bare: 1 times, where the text says 1.27778 | 2279 to 2912 (1.278x), bare | the number itself |
| Amber Mitosis (047-44) | Objects now have a {% chance to drop DOUBLE amber: 1% at level 1, 40% at level 40 | 0.06 to 0.45 (7.5x), bare: 7.5 times, where the text says 40 | 0.01 to 0.4 (40x), bare | the number itself |
| Doublethink Memory (047-58) | There's a {% chance to get TWO elixir usages | 1 to 1 (1x), bare: 0 more, where the text says 0.6 | 1 to 1.6 (1.6x), bare | read: It is how many times the elixir's effect is done. |
| Luck of the Draw (050-42) | All special units are >x more likely to be drawn: the one of upgrade 71 | 0.06 to 0.06 (1x), bare: 1 times, where the text says 1.2 | 0.06 to 0.072 (1.2x), bare | the number itself |
| Curse Of Mr Looty Booty (054-37) | -}% Total Damage (Curse Of Mr Looty Booty) | 1 to 0.5011 (0.5011x), bare: 0.501149 times, where the text says 0.144828 | 1 to 0.1448 (0.1448x), bare | max damage: 1.042e+13 to 5.827e+12 (0.5592x); with the fix 1.462e+13 to 2.948e+12 (0.2016x) |
| Get 1 Anvil Production Point, and also gain +{ extra pts every 10 Smithing Lvs (054-55) | Get 1 Anvil Production Point, talent level 100 | 143 to 243 (1.699x), bare: 100 more, where the text says 1 | 143 to 144 (1.007x), bare | read: The points already spent are taken from it, and the rest is what can be spent. |
| Some Commandments (055-43) | }% faster Whale cooldown, level 200 | 1e+06 to 2.813e+05 (0.2813x), bare: 0.281299 times, where the text says 0.546784 | 1e+06 to 5.468e+05 (0.5468x), bare | read: The result is the cooldown. |
| Generational Gemstones (055-55) | boosts all gemstone bonuses by {x | 153 to 153 (1x), bare: 1 times, where the text says 2.35766 | 153 to 360.7 (2.358x), bare | the number itself |
| Active Afk'Er (055-64) | AFK Gains Rate for all Specialized Skills is increased by {% | 2.665 to 2.665 (1x), bare: adds nothing | 2.677 to 2.836 (1.06x), bare | the number itself |
| Primo Prisma (056-66) | Arcane mobs have a {x higher chance of dropping Prisma bubbles (sixth world) | 1 to 24.54 (24.54x), bare: 24.5366 times, where the text says 3.23116 | 1 to 3.231 (3.231x), bare | prisma chance: 1.99e-07 to 6.134e-06 (30.82x); with the fix 2.038e-07 to 8.273e-07 (4.059x) |
| +{% EXP Gain for the lowest leveled character in your family. (058-01) | +48% EXP Gain for the lowest leveled character in your family, level 12 (4% each) | 0 to 36, bare: 36 more, where the text says 48 | 0 to 48, bare | class EXP: 858.1 to 1231 (1.434x); with the fix 172.8 to 248.9 (1.44x) |
| +{% EXP for Sailing, Divinity, and Gaming skills. Experience POINTS!!! (058-18) | +25% EXP for Sailing, Divinity, and Gaming skills, level 5 (5% each) | 0 to 50, bare: 50 more, where the text says 25 | 0 to 25, bare | sailing EXP: 1.407 to 1.907 (1.355x); with the fix 19.48 to 19.73 (1.013x); gaming EXP: 47.9 to 97.9 (2.044x); with the fix 47.9 to 72.9 (1.522x); Divinity EXP: 1619 to 1632 (1.008x); with the fix 3.088e+04 to 3.1e+04 (1.004x) |
| +{% Palette Luck (059-25) | +{% Palette Luck, the epilogue's sixth bonus | 10.23 to 10.23 (1x), bare: adds nothing | 10.23 to 15.25 (1.491x), bare | the number itself |
| Major Discount (060-05) | All upgrades in the Vault are $% cheaper | 6e+04 to 6e+04 (1x), bare: 1 times, where the text says 0.238095 | 450 to 107.1 (0.2381x), bare | the number itself |
| Shiny Snitch (060-69) | Shiny Critters drop in bundles of { instead of 1. | 1 to 119 (119x), bare: 119 times, where the text says 118 | 1 to 118 (118x), bare | read: The dropped bundle is this times the opening's own multiplier, rounded. |
| Arena rank 25: 35% RESEARCH EXP GAINS (X-25) | 35% RESEARCH EXP GAINS | 7.215 to 7.215 (1x), bare: does not rise | 112.6 to 137.6 (1.222x), bare | the number itself |

## A matter of the reading: the game does what another plain reading says (82)

| Finding | Text of the case | Now | With the fix | The last number |
| --- | --- | --- | --- | --- |
| Best Plate (001-10) | -10% lower cost to upgrade meals at the Dinner Table | 10 to 9.091 (0.9091x), bare: 0.909091 times, where the text says 0.9 | 10 to 9 (0.9x), bare | the number itself |
| ATOM SPLIT (003-27) | +{% lower particle cost for upgrading all atoms | 2.023e+10 to 1.805e+10 (0.8923x), bare: 0.892308 times, where the text says 0.87931 | 2.023e+10 to 1.779e+10 (0.8793x), bare | the number itself |
| Atom Redux (027-60) | All atom upgrading is now 10% cheaper | 2.023e+10 to 1.839e+10 (0.9091x), bare: 0.909091 times, where the text says 0.9 | 2.023e+10 to 1.821e+10 (0.9x), bare | the number itself |
| Crescent Bling (036-10) | All Sushi upgrades are 25% cheaper | 6 to 4.8 (0.8x), bare: 0.8 times, where the text says 0.75 | 6 to 4.5 (0.75x), bare | the number itself |
| CHOCO MILKSHAKE (004-69) | -{% Kitchen Upgrading Cost. | 2.073e+07 to 1.564e+07 (0.7547x), bare: 0.754717 times, where the text says 0.675 | 1.415e+07 to 9.548e+06 (0.675x), bare | the number itself |
| ENVELOPE PILE (006-07) | Decreases the cost of upgrading stamp MAX LEVELS by -{% | 1 to 0.8 (0.8x), bare: 0.8 times, where the text says 0.75 | 1 to 0.75 (0.75x), bare | stamp material: 3.516e+06 to 2.812e+06 (0.8x); with the fix 3.516e+06 to 2.637e+06 (0.75x) |
| GARLIC GLOVE (006-08) | Decreases the cost of all kitchen upgrades by -{% | 2.073e+07 to 1.535e+07 (0.7407x), bare: 0.740741 times, where the text says 0.65 | 1.415e+07 to 9.195e+06 (0.65x), bare | the number itself |
| Neon - Damage N' Cheapener (008-33) | reduces the cost of all atom upgrades by {% | 2.023e+10 to 1.686e+10 (0.8333x), bare: 0.833333 times, where the text says 0.8 | 2.023e+10 to 1.618e+10 (0.8x), bare | the number itself |
| Arena rank 7: -50% KITCHEN UPGRADE COSTS (009-68) | -50% KITCHEN UPGRADE COSTS | 1.943e+07 to 1.295e+07 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 1.132e+07 to 5.658e+06 (0.5x), bare | the number itself |
| Dog (010-04) | 20% Lower Minimum Travel Time for Sailing | 120 to 100 (0.8333x), bare: 0.833333 times, where the text says 0.8 | 120 to 96 (0.8x), bare | the number itself |
| Experience Sale I (016-08) | +50% reduction in cost for the Moon of Experience upgrade, level 10 | 1.173e+07 to 7.819e+06 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 1.173e+07 to 5.864e+06 (0.5x), bare | the number itself |
| Experience Sale II (016-09) | +50% reduction in cost for the Moon of Experience upgrade, level 5 | 1.173e+07 to 7.819e+06 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 1.173e+07 to 5.864e+06 (0.5x), bare | the number itself |
| Experience Sale III (016-10) | +45% reduction in cost for the Moon of Experience upgrade, level 3 | 1.173e+07 to 8.089e+06 (0.6897x), bare: 0.689655 times, where the text says 0.55 | 1.173e+07 to 6.451e+06 (0.55x), bare | the number itself |
| Experience Sale IV (016-11) | +40% reduction in cost for the Moon of Experience upgrade, level 2 | 1.173e+07 to 8.378e+06 (0.7143x), bare: 0.714286 times, where the text says 0.6 | 1.173e+07 to 7.037e+06 (0.6x), bare | the number itself |
| Experience Sale V (016-12) | +50% reduction in cost for the Moon of Experience upgrade, level 2 | 1.173e+07 to 7.819e+06 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 1.173e+07 to 5.864e+06 (0.5x), bare | the number itself |
| Printer Sale I (016-42) | +50% reduction in cost for the Moon of Print upgrade, level 10 | 4.145 to 2.763 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 4.145 to 2.073 (0.5x), bare | the number itself |
| Printer Sale II (016-43) | +50% reduction in cost for the Moon of Print upgrade, level 5 | 4.145 to 2.763 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 4.145 to 2.073 (0.5x), bare | the number itself |
| Pristine Sale I (016-45) | +50% reduction in cost for the Pristine Collector upgrade, level 10 | 1.973e+10 to 1.315e+10 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 1.973e+10 to 9.865e+09 (0.5x), bare | the number itself |
| Pristine Sale II (016-46) | +50% reduction in cost for the Pristine Collector upgrade, level 5 | 1.973e+10 to 1.315e+10 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 1.973e+10 to 9.865e+09 (0.5x), bare | the number itself |
| Sneaky Sale I (016-50) | +50% reduction in cost for the Moon of Sneak upgrade, level 10 | 21.6 to 14.4 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 21.6 to 10.8 (0.5x), bare | the number itself |
| Sneaky Sale II (016-51) | +50% reduction in cost for the Moon of Sneak upgrade, level 5 | 21.6 to 14.4 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 21.6 to 10.8 (0.5x), bare | the number itself |
| Sneaky Sale III (016-52) | +40% reduction in cost for the Moon of Sneak upgrade, level 2 | 21.6 to 15.43 (0.7143x), bare: 0.714286 times, where the text says 0.6 | 21.6 to 12.96 (0.6x), bare | the number itself |
| Snoozer Sale I (016-53) | +50% reduction in cost for the Moon of Sleep upgrade, level 10 | 7.268e+08 to 4.845e+08 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 7.268e+08 to 3.634e+08 (0.5x), bare | the number itself |
| Snoozer Sale II (016-54) | +50% reduction in cost for the Moon of Sleep upgrade, level 5 | 7.268e+08 to 4.845e+08 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 7.268e+08 to 3.634e+08 (0.5x), bare | the number itself |
| Snoozer Sale III (016-55) | +45% reduction in cost for the Moon of Sleep upgrade, level 3 | 7.268e+08 to 5.012e+08 (0.6897x), bare: 0.689655 times, where the text says 0.55 | 7.268e+08 to 3.997e+08 (0.55x), bare | the number itself |
| Snoozer Sale IV (016-56) | +40% reduction in cost for the Moon of Sleep upgrade, level 2 | 7.268e+08 to 5.191e+08 (0.7143x), bare: 0.714286 times, where the text says 0.6 | 7.268e+08 to 4.361e+08 (0.6x), bare | the number itself |
| -30% Kitchen Upgrade Costs (026-11) | -30% Kitchen Upgrade Costs | 1.684e+07 to 1.295e+07 (0.7692x), bare: 0.769231 times, where the text says 0.7 | 8.083e+06 to 5.658e+06 (0.7x), bare | the number itself |
| Hot Pink (026-62) | {% cheaper Atom costs at the Atom Collider | 2.023e+10 to 1.233e+10 (0.6098x), bare: 0.609756 times, where the text says 0.36 | 2.023e+10 to 7.282e+09 (0.36x), bare | the number itself |
| Big Jar Mach VII (030-38) | reducing the production amount required to make jars by 30% | 3000 to 2308 (0.7692x), bare: 0.769231 times, where the text says 0.7 | 3000 to 2100 (0.7x), bare | the number itself |
| Jar Production Line (031-04) | The requirement to make a jar is 5% lower per POW 10 jars made of the previous type (100 made) | 3000 to 2727 (0.9091x), bare: 0.909091 times, where the text says 0.9 | 3000 to 2700 (0.9x), bare | the number itself |
| Atomic Stamp (034-46) | +{% Lower Atom Upgrade Costs | 2.023e+10 to 1.821e+10 (0.9x), bare: 0.9 times, where the text says 0.888889 | 2.023e+10 to 1.798e+10 (0.8889x), bare | the number itself |
| AMETHYST HEARTSTONE (035-66) | All skilling caverns require {% less Resources to get opals! | 440 to 293.3 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 440 to 220 (0.5x), bare | the number itself |
| Mongo (036-20) | All Summoning upgrades are 200% cheaper | 5 to 1.667 (0.3333x), bare: 0.333333 times, where the text says 0.01 | 5 to 0.05 (0.01x), bare | the number itself |
| Emerald Rhinestone (038-07) | }% reduced incubation egg time | 909.3 to 860.6 (0.9465x), full: 0.946453 times, where the text says 0.552 | 7200 to 7200 (1x), bare | the number itself |
| BARGAIN (041-27) | All Masterclass upgrades cost +50% less than before, level 5 | 1 to 0.6667 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 1 to 0.5 (0.5x), bare | the number itself |
| Toasted Lunarite Dumplings (041-42) | Each Ore Muncher Rank reduces their Feed Cost by +$%, 50 ranks | 1 to 0.6667 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 1 to 0.5 (0.5x), bare | the number itself |
| Taunting Mark (045-63) | -{% KO time (Taunting Mark, level 100) | 7200 to 4490 (0.6236x), bare: 0.623594 times, where the text says 0.396393 | 7200 to 1874 (0.2603x), bare | the number itself |
| Gold Coupon (045-65) | If in Inventory, all Ninja Knowledge is {% cheaper (Gold Coupon, level 100) | 1.837 to 1.233 (0.6711x), bare: 0.671141 times, where the text says 0.51 | 1.06 to 0.5407 (0.51x), bare | the number itself |
| Amber Hoard (054-30) | All Spelunking Shop upgrades are {% cheaper for every total Royal Statue LV you have | 0.0875 to 0.05833 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 0.0875 to 0.04375 (0.5x), bare | the number itself |
| Woah, That Was Fast! (054-61) | All attack talent cooldowns are {% lower | 0.9074 to 0.7473 (0.8235x), bare: 0.823513 times, where the text says 0.76383 | 0.9074 to 0.6931 (0.7638x), bare | the number itself |
| Glitterbug (060-62) | Giant Mobs are {% less likely to spawn. | 0.006667 to 0.003745 (0.5618x), bare: 0.561798 times, where the text says 0.22 | 0.006667 to 0.001467 (0.22x), bare | the number itself |
| RNG Oxidizing Layer (031-22) | the success chance for next time goes up by 1.25x. This happens every fail: ten fails | 1 to 3.5 (3.5x), bare: 3.5 times, where the text says 9.3132 | 1 to 9.313 (9.313x), bare | bell method chance: 0.6 to 0.9 (1.5x); with the fix 0.6 to 0.9 (1.5x) |
| Best Bloomie (001-09) | 1.05x All Essence Gain | 1.05 to 1.1 (1.048x), bare: 1.04762 times, where the text says 1.05 | 1.05 to 1.103 (1.05x), bare | white essence an hour: 1.369e+04 to 1.434e+04 (1.048x); with the fix 1.403e+04 to 1.473e+04 (1.05x) |
| Broken Controller (001-23) | 1.05x Bit Gain in Gaming | 1.208e+26 to 1.265e+26 (1.048x), bare: 1.04762 times, where the text says 1.05 | 1.24e+26 to 1.302e+26 (1.05x), bare | the number itself |
| Ceramic Sneaking (001-27) | 1.03x Jade Gain | 6.862e+77 to 7.046e+77 (1.027x), full: 1.02679 times, where the text says 1.03 | 7.039e+78 to 7.25e+78 (1.03x), full | the number itself |
| I Like This Mob (001-60) | Mob Breedability multiplier goes up 1.20x faster | 52.75 to 55.76 (1.057x), bare: 1.05714 times, where the text says 1.2 | 52.75 to 63.29 (1.2x), bare | the number itself |
| Lucky Harvest (002-02) | 1.05x Bit Gain in Gaming | 1.208e+26 to 1.265e+26 (1.048x), bare: 1.04762 times, where the text says 1.05 | 1.24e+26 to 1.302e+26 (1.05x), bare | the number itself |
| Lucky Stealy (002-03) | 1.05x Jade Gain | 6.739e+77 to 7.046e+77 (1.045x), full: 1.04545 times, where the text says 1.05 | 6.905e+78 to 7.25e+78 (1.05x), full | the number itself |
| Regalis My Beloved (002-16) | 1.01x larger Winners Bonuses from Summoning | 656 to 660.7 (1.007x), bare: 1.00704 times, where the text says 1.01 | 674.8 to 681.5 (1.01x), bare | the number itself |
| Spectre Stars (002-28) | 1.01x larger Winners Bonuses from Summoning | 656 to 660.7 (1.007x), bare: 1.00704 times, where the text says 1.01 | 674.8 to 681.5 (1.01x), bare | the number itself |
| Straw Hat Stacking (002-29) | 1.01x DMG Multiplier for all characters | 1.191 to 1.201 (1.008x), bare: 1.00839 times, where the text says 1.01 | 1.193 to 1.205 (1.01x), bare | max damage: 1.241e+13 to 1.252e+13 (1.008x); with the fix 1.745e+13 to 1.762e+13 (1.01x) |
| This, is, Summoning! (002-40) | 1.05x All Essence Gain | 1.05 to 1.1 (1.048x), bare: 1.04762 times, where the text says 1.05 | 1.05 to 1.103 (1.05x), bare | white essence an hour: 1.369e+04 to 1.434e+04 (1.048x); with the fix 1.403e+04 to 1.473e+04 (1.05x) |
| Top Floor Sneaking (002-47) | 1.07x Jade Gain | 6.617e+77 to 7.046e+77 (1.065x), full: 1.06481 times, where the text says 1.07 | 6.776e+78 to 7.25e+78 (1.07x), full | the number itself |
| W6 is Donezo (002-58) | 1.01x DMG Multiplier for all characters | 1.191 to 1.201 (1.008x), bare: 1.00839 times, where the text says 1.01 | 1.193 to 1.205 (1.01x), bare | max damage: 1.241e+13 to 1.252e+13 (1.008x); with the fix 1.745e+13 to 1.762e+13 (1.01x) |
| Arena rank 14: 2X MONSTER CASH (009-48) | 2X MONSTER CASH | 8.524e+05 to 8.642e+05 (1.014x), bare: 1.01379 times, where the text says 2 | 1.299e+06 to 2.598e+06 (2x), bare | the number itself |
| Arena rank 15: 1.40X TOTAL DAMAGE (009-49) | 1.40X TOTAL DAMAGE | 1.2 to 1.6 (1.333x), bare: 1.33333 times, where the text says 1.4 | 1.2 to 1.68 (1.4x), bare | max damage: 8.174e+12 to 1.042e+13 (1.275x); with the fix 1.101e+13 to 1.462e+13 (1.329x) |
| Arena rank 16: 1.25X GREY DNA FROM TRASHING (009-50) | 1.25X GREY DNA FROM TRASHING, four times over | 1 to 2 (2x), bare: 2 times, where the text says 2.44141 | 1 to 2.441 (2.441x), bare | grey DNA of a pet: 4 to 8.5 (2.125x); with the fix 4 to 10.48 (2.621x) |
| Arena rank 2: 1.20X TOTAL DAMAGE (009-54) | 1.20X TOTAL DAMAGE | 241.3 to 241.5 (1.001x), full: 1.00083 times, where the text says 1.2 | 1 to 1.2 (1.2x), bare | max damage: 7.012e+12 to 8.174e+12 (1.166x); with the fix 9.441e+12 to 1.101e+13 (1.166x) |
| Arena rank 21: 10X COOKING SPEED (009-56) | 10X COOKING SPEED, and 20X COOKING SPEED of a later rank | 7.536e+17 to 2.261e+19 (30x), bare: 30 times, where the text says 200 | 7.659e+17 to 1.532e+20 (200x), bare | the number itself |
| Arena rank 22: 1.25X GREY DNA FROM TRASHING (009-57) | 1.25X GREY DNA FROM TRASHING | 1.25 to 1.5 (1.2x), bare: 1.2 times, where the text says 1.25 | 1.25 to 1.562 (1.25x), bare | grey DNA of a pet: 5.135 to 6 (1.168x); with the fix 5.135 to 6.56 (1.278x) |
| Arena rank 27: 1.25X GREY DNA FROM TRASHING (009-61) | 1.25X GREY DNA FROM TRASHING | 1.5 to 1.75 (1.167x), bare: 1.16667 times, where the text says 1.25 | 1.562 to 1.953 (1.25x), bare | grey DNA of a pet: 6 to 7.38 (1.23x); with the fix 6.56 to 8.32 (1.268x) |
| Arena rank 28: 20X COOKING SPEED (009-62) | 20X COOKING SPEED | 7.536e+18 to 2.261e+19 (3x), bare: 3 times, where the text says 20 | 7.659e+18 to 1.532e+20 (20x), bare | the number itself |
| Arena rank 29: 1.25X GREY DNA FROM TRASHING (009-63) | 1.25X GREY DNA FROM TRASHING | 1.75 to 2 (1.143x), bare: 1.14286 times, where the text says 1.25 | 1.953 to 2.441 (1.25x), bare | grey DNA of a pet: 7.38 to 8.5 (1.152x); with the fix 8.32 to 10.48 (1.26x) |
| Arena rank 5: 1.5X MONSTER CASH (009-67) | 1.5X MONSTER CASH | 8.465e+05 to 8.524e+05 (1.007x), bare: 1.00695 times, where the text says 1.5 | 8.661e+05 to 1.299e+06 (1.5x), bare | the number itself |
| Five Aces in the Deck (010-47) | Card drop rate boosted by 1.20x for all areas of the game. | 1.283 to 1.483 (1.156x), bare: 1.15591 times, where the text says 1.2 | 1.283 to 1.539 (1.2x), bare | the number itself |
| Forge Cap Smuggling (010-48) | Boosts Forge Capacity by a smoking hot 1.30x | 2.654e+04 to 3.052e+04 (1.15x), bare: 1.15 times, where the text says 1.3 | 2.654e+04 to 3.45e+04 (1.3x), bare | the number itself |
| Loot Table Tampering (010-54) | All items from Random Event Bosses are 1.20x more likely to drop than before. | 1.75 to 1.95 (1.114x), bare: 1.11429 times, where the text says 1.2 | 1.75 to 2.1 (1.2x), bare | the number itself |
| Real Love (011-15) | All happiness gained for Bubba from all sources is now }x higher! | 36.24 to 40.24 (1.11x), full: 1.11038 times, where the text says 2 | 1 to 2 (2x), bare | the number itself |
| Verminous (014-25) | 1.50x multiplier to Gold Food (Verminous) | 1.25 to 1.75 (1.4x), bare: 1.4 times, where the text says 1.5 | 1.25 to 1.875 (1.5x), bare | golden food, base damage: 4.715e+04 to 1.459e+05 (3.094x); with the fix 8.539e+04 to 2.805e+05 (3.285x) |
| Pirate Deckhand (015-08) | Multiplies ALL Research Grid bonuses by 1.15x | 1.01 to 1.16 (1.149x), bare: 1.14851 times, where the text says 1.15 | 1.01 to 1.161 (1.15x), bare | the number itself |
| EMPEROR_SET (022-31) | Ribbons give 1.20x more multi: what a rank 20 ribbon adds to 1x | 4 to 4.25 (1.062x), bare: 1.0625 times, where the text says 1.2 | 4 to 4.8 (1.2x), bare | the number itself |
| SECRET_SET (022-40) | 1.25x Gold Food effect | 1.5 to 1.75 (1.167x), bare: 1.16667 times, where the text says 1.25 | 1.5 to 1.875 (1.25x), bare | golden food, base damage: 1.25e+05 to 1.459e+05 (1.167x); with the fix 2.244e+05 to 2.805e+05 (1.25x) |
| 1.25x Dungeon Credits and Flurbos gained (026-10) | 1.25x Dungeon Credits and Flurbos gained | 12.5 to 13.12 (1.05x), bare: 1.05 times, where the text says 1.25 | 12.5 to 15.62 (1.25x), bare | the number itself |
| 1.20x Chance to find Sailing Artifacts (026-12) | 1.20x Chance to find Sailing Artifacts | 93.04 to 108.6 (1.167x), bare: 1.16667 times, where the text says 1.2 | 95.41 to 114.5 (1.2x), bare | the number itself |
| SHAMAN (026-44) | {x HIGHER BONUSES FROM GOLDEN FOODS (SHAMAN) | 2.523 to 3.435 (1.361x), bare: 1.36114 times, where the text says 1.72905 | 2.523 to 4.363 (1.729x), bare | the number itself |
| Magenta (026-67) | }x extra King Tokens per hour | 1.316 to 1.636 (1.243x), bare: 1.24323 times, where the text says 1.32 | 1.316 to 1.737 (1.32x), bare | king tokens: 10.03 to 12.47 (1.243x); with the fix 10.03 to 13.24 (1.32x) |
| Flowin Stamp (034-03) | +{% Charge Rate per Hour, multiplier | 1.25 to 2.25 (1.8x), bare: 1.8 times, where the text says 2 | 1.25 to 2.5 (2x), bare | worship charge an hour: 4.385 to 7.893 (1.8x); with the fix 4.385 to 8.77 (2x) |
| Poker Chip (037-66) | Your weapon gives 1.25x more Weapon Power, beside other bonuses of 100% | 2 to 2.25 (1.125x), bare: 1.125 times, where the text says 1.25 | 2 to 2.5 (1.25x), bare | weapon power: 1158 to 1259 (1.087x); with the fix 1158 to 1360 (1.174x) |
| Active Learning (059-30) | }x more Class EXP gained from defeating monsters | 1.353 to 3.353 (2.478x), bare: 2.47823 times, where the text says 3 | 1.353 to 4.059 (3x), bare | read: The EXP of a kill is multiplied by it, then by the star signs' and the shrine's own factors. |
| Vial Overtune (060-43) | All vials give }x higher bonuses. | 184.1 to 207.5 (1.127x), full: 1.12712 times, where the text says 1.3 | 39 to 50.7 (1.3x), bare | the number itself |
| Profoun-tain (018-62) | Each level gives 1.25x all coins value: four levels, 2.44x | 1 to 2 (2x), bare: 2 times, where the text says 2.44141 | 1 to 2.441 (2.441x), bare | fountain: 1.7 to 3.4 (2x); with the fix 1.7 to 4.15 (2.441x) |
| Amethyst Rhinestone (038-01) | Meal cooking is 1.5x faster, applied TWICE if all 3 purple jewels are active | 1.5 to 3 (2x), bare: 2 times, where the text says 1.5 | 1.5 to 2.25 (1.5x), bare | the number itself |

## Confirmed; the text is to change (6)

| Finding | Text of the case | Now | With the fix | The last number |
| --- | --- | --- | --- | --- |
| Revival of the Undead Battalion (042-69) | Boats at LV 400+ find 3x more Treasure, are 3x faster, and have 3x Artifact Find Chance: nothing about Captain EXP | 3.838 to 11.51 (3x), bare: changes by 7.6755, which the text does not say | 3.838 to 11.51 (3x), bare | the number itself |
| Coralcave Crab Card (012-49) | +7% Gallery Bonus (Passive), and nothing about Research EXP | 4.966 to 5.154 (1.038x), bare: changes by 0.187415, which the text does not say | 94.72 to 98.29 (1.038x), bare | the number itself |
| Stone Drops II (016-62) | +{% drop chance for Tempest Rings that give element damage, level 100 | 0.1 to 0.1 (1x), bare: 1 times, where the text says 4 | 0.1 to 0.1 (1x), bare | the number itself |
| Mana Is Life (056-13) | {% dmg taken is dealt to MP. Also, +}% Multikill per Damage Tier: the mana regenerated | 1 to 1.239 (1.239x), bare: changes by 0.23871, which the text does not say | 1 to 1.239 (1.239x), bare | mana a second: 1.6 to 1.982 (1.239x); with the fix 1.6 to 1.982 (1.239x) |
| PETTING THE RIFT (003-53) | +{% Shiny Mob Chance for every new Rift level you reach: the chance of a new pet | 1 to 6 (6x), bare: changes by 5, which the text does not say | 1 to 6 (6x), bare | breeding chance: 0.25 to 1.5 (6x); with the fix 0.25 to 1.5 (6x) |
| Permanently boosts something... Current bonus is {x (037-32) | Permanently boosts something... Current bonus is {x, 1000 purchases | 1.042e+13 to 1.042e+13 (1x), bare: adds nothing | 1.462e+13 to 1.462e+13 (1x), bare | the number itself |

## Not a fault: the game does what the text says (1)

| Finding | Text of the case | Now | With the fix | The last number |
| --- | --- | --- | --- | --- |
| Trading Rank (008-18) | Each Trading Rank of an Outpost gives +1 PTS: every 5 ranks at level 6 | 239 to 286 (1.197x), bare | 239 to 286 (1.197x), bare | the number itself |
