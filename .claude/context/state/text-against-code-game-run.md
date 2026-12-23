# The findings, run in the game's own code (1.27a)

2026-12-23. Each finding of the full run is a case: the save slot that turns the bonus on, the number its text is about, and what the text says must
happen to that number. The game is started on a save with the bonus off and on, twice: with 35 systems of the save emptied ("bare") and with all of
them kept ("full"). Then every proposed fix is made in one changed bundle, and the case is asked again.

| Result | Findings |
| --- | --- |
| Confirmed: the text fails in the game and holds with the proposed fix | 164 |
| Confirmed: the text fails; the text is to change, not the code | 3 |
| Not settled: the number is not the text's, now or with the fix | 27 |
| Not settled: the case cannot be run yet | 10 |
| Not settled: the case does not show it, or turns nothing on | 8 |
| No case yet | 46 |

**None of the 45 unsettled ones is refuted.** They are cases to correct first; most of those looked at were faults of the case.

What a confirmation says, and what it does not:

- 72 of the 167 were measured on the piece of code that holds the bonus, taken from the bundle as it stands, not on the last number a player sees.
  The other 95 were measured on a named function's answer.
- 77 of the 167 are of medium confidence and 5 of low: the numbers are now certain, whether the wording promises more is still a judgement.
- The figure a text shows was asked of the game where a call gives it, and typed from the finding elsewhere.
- Many are judged on the bare account only, because on a full one the sum a bonus joins holds others.
- The fixes were tried in the numbers their cases ask about, and nowhere else.

Cases: `tests/fixtures/text_findings/`. Slots: `overrides/names/bonus_slots.toml`. Run: `python -m idleonwikibot.core.tools.checks.property_findings`
(`--only` takes finding numbers). The same numbers as data: `game` on each row of `L4-full/findings.json` in the shared notes folder.

## Confirmed, and the fix is right (164)

| Finding | Text of the case | Now | With the fix |
| --- | --- | --- | --- |
| BOATY BUBBLE (003-31) | +{% Sailing Speed for all boats | 1.192 to 2.201 (1.847x), bare: 1.00935 more, where the text says 1.26168 | 1.24 to 2.502 (2.017x), bare |
| OJ JOOCE (005-32) | +{% Sailing Speed | 15.52 to 15.72 (1.013x), bare: 0.208 more, where the text says 0.26 | 19.15 to 19.41 (1.014x), bare |
| Kattlekruk Card (013-38) | +42% Sailing Speed (Passive), card level 7 | 1.192 to 1.528 (1.282x), bare: 0.336 more, where the text says 0.42 | 1.24 to 1.66 (1.339x), bare |
| Popped Corn (018-29) | +{% Sailing Speed | 15.52 to 18 (1.16x), bare: 2.48608 more, where the text says 3.1076 | 19.15 to 22.29 (1.164x), bare |
| Bagur (019-38) | +{% Sailing Speed | 15.52 to 19.52 (1.258x), bare: 4 more, where the text says 5 | 19.15 to 24.15 (1.261x), bare |
| Purrmep (019-55) | +{% Boat Sailing speed | 1.192 to 1.804 (1.514x), bare: 0.612269 more, where the text says 0.765337 | 1.24 to 2.005 (1.617x), bare |
| Sailboat Stamp (034-12) | +{% Sailing Speed | 15.52 to 16.32 (1.052x), bare: 0.8 more, where the text says 1 | 19.15 to 20.15 (1.052x), bare |
| MSA now gives +{% bonus Sailing Speed (041-01) | MSA now gives +{% bonus Sailing Speed | 14.58 to 15.52 (1.064x), bare: 0.936 more, where the text says 1.17 | 17.98 to 19.15 (1.065x), bare |
| 10 AD Tablet (044-66) | +}% speed | 15.52 to 40.6 (2.617x), bare: 25.088 more, where the text says 31.36 | 19.15 to 50.51 (2.638x), bare |
| Speedy Sailing (060-29) | +{% Faster Sailing speed for all boats! | 15.52 to 16.32 (1.052x), bare: 0.8 more, where the text says 1 | 19.15 to 20.15 (1.052x), bare |
| Best Plate (001-10) | -10% lower cost to upgrade meals at the Dinner Table | 10 to 9.091 (0.9091x), bare: 0.909091 times, where the text says 0.9 | 10 to 9 (0.9x), bare |
| LO COST MO JADE (003-49) | The Jade Cost of 'Currency Conduit' scales {% slower: at level 0 nothing has scaled yet | 4.421 to 2.239 (0.5065x), bare: changes by -2.18163, which the text does not say | 3.384 to 3.384 (1x), bare |
| CHOCO MILKSHAKE (004-69) | -{% Kitchen Upgrading Cost. | 2.073e+07 to 1.564e+07 (0.7547x), bare: 0.754717 times, where the text says 0.675 | 1.415e+07 to 9.548e+06 (0.675x), bare |
| ENVELOPE PILE (006-07) | Decreases the cost of upgrading stamp MAX LEVELS by -{% | 1 to 0.8 (0.8x), bare: 0.8 times, where the text says 0.75 | 1 to 0.75 (0.75x), bare |
| GARLIC GLOVE (006-08) | Decreases the cost of all kitchen upgrades by -{% | 2.073e+07 to 1.535e+07 (0.7407x), bare: 0.740741 times, where the text says 0.65 | 1.415e+07 to 9.195e+06 (0.65x), bare |
| Arena rank 7: -50% KITCHEN UPGRADE COSTS (009-68) | -50% KITCHEN UPGRADE COSTS | 1.943e+07 to 1.295e+07 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 1.132e+07 to 5.658e+06 (0.5x), bare |
| Experience Sale I (016-08) | +50% reduction in cost for the Moon of Experience upgrade, level 10 | 1.173e+07 to 7.819e+06 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 1.173e+07 to 5.864e+06 (0.5x), bare |
| Experience Sale II (016-09) | +50% reduction in cost for the Moon of Experience upgrade, level 5 | 1.173e+07 to 7.819e+06 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 1.173e+07 to 5.864e+06 (0.5x), bare |
| Experience Sale III (016-10) | +45% reduction in cost for the Moon of Experience upgrade, level 3 | 1.173e+07 to 8.089e+06 (0.6897x), bare: 0.689655 times, where the text says 0.55 | 1.173e+07 to 6.451e+06 (0.55x), bare |
| Experience Sale IV (016-11) | +40% reduction in cost for the Moon of Experience upgrade, level 2 | 1.173e+07 to 8.378e+06 (0.7143x), bare: 0.714286 times, where the text says 0.6 | 1.173e+07 to 7.037e+06 (0.6x), bare |
| Experience Sale V (016-12) | +50% reduction in cost for the Moon of Experience upgrade, level 2 | 1.173e+07 to 7.819e+06 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 1.173e+07 to 5.864e+06 (0.5x), bare |
| Printer Sale I (016-42) | +50% reduction in cost for the Moon of Print upgrade, level 10 | 4.145 to 2.763 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 4.145 to 2.073 (0.5x), bare |
| Printer Sale II (016-43) | +50% reduction in cost for the Moon of Print upgrade, level 5 | 4.145 to 2.763 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 4.145 to 2.073 (0.5x), bare |
| Pristine Sale I (016-45) | +50% reduction in cost for the Pristine Collector upgrade, level 10 | 1.973e+10 to 1.315e+10 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 1.973e+10 to 9.865e+09 (0.5x), bare |
| Pristine Sale II (016-46) | +50% reduction in cost for the Pristine Collector upgrade, level 5 | 1.973e+10 to 1.315e+10 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 1.973e+10 to 9.865e+09 (0.5x), bare |
| Sneaky Sale I (016-50) | +50% reduction in cost for the Moon of Sneak upgrade, level 10 | 21.6 to 14.4 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 21.6 to 10.8 (0.5x), bare |
| Sneaky Sale II (016-51) | +50% reduction in cost for the Moon of Sneak upgrade, level 5 | 21.6 to 14.4 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 21.6 to 10.8 (0.5x), bare |
| Sneaky Sale III (016-52) | +40% reduction in cost for the Moon of Sneak upgrade, level 2 | 21.6 to 15.43 (0.7143x), bare: 0.714286 times, where the text says 0.6 | 21.6 to 12.96 (0.6x), bare |
| Snoozer Sale I (016-53) | +50% reduction in cost for the Moon of Sleep upgrade, level 10 | 7.268e+08 to 4.845e+08 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 7.268e+08 to 3.634e+08 (0.5x), bare |
| Snoozer Sale II (016-54) | +50% reduction in cost for the Moon of Sleep upgrade, level 5 | 7.268e+08 to 4.845e+08 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 7.268e+08 to 3.634e+08 (0.5x), bare |
| Snoozer Sale III (016-55) | +45% reduction in cost for the Moon of Sleep upgrade, level 3 | 7.268e+08 to 5.012e+08 (0.6897x), bare: 0.689655 times, where the text says 0.55 | 7.268e+08 to 3.997e+08 (0.55x), bare |
| Snoozer Sale IV (016-56) | +40% reduction in cost for the Moon of Sleep upgrade, level 2 | 7.268e+08 to 5.191e+08 (0.7143x), bare: 0.714286 times, where the text says 0.6 | 7.268e+08 to 4.361e+08 (0.6x), bare |
| -30% Kitchen Upgrade Costs (026-11) | -30% Kitchen Upgrade Costs | 1.684e+07 to 1.295e+07 (0.7692x), bare: 0.769231 times, where the text says 0.7 | 8.083e+06 to 5.658e+06 (0.7x), bare |
| Big Jar Mach VII (030-38) | reducing the production amount required to make jars by 30% | 3000 to 2308 (0.7692x), bare: 0.769231 times, where the text says 0.7 | 3000 to 2100 (0.7x), bare |
| Jar Production Line (031-04) | The requirement to make a jar is 5% lower per POW 10 jars made of the previous type (100 made) | 3000 to 2727 (0.9091x), bare: 0.909091 times, where the text says 0.9 | 3000 to 2700 (0.9x), bare |
| AMETHYST HEARTSTONE (035-66) | All skilling caverns require {% less Resources to get opals! | 440 to 293.3 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 440 to 220 (0.5x), bare |
| Demonicle (036-04) | The first 5 upgrades in the Royal Armory are 50% cheaper: the 6th and the 9th | 71.57 to 71.57 (1x), bare: 1 times, where the text says 0.5 | 71.57 to 35.78 (0.5x), bare |
| Crescent Bling (036-10) | All Sushi upgrades are 25% cheaper | 6 to 4.8 (0.8x), bare: 0.8 times, where the text says 0.75 | 6 to 4.5 (0.75x), bare |
| Pair (036-19) | The first 10 upgrades in the Royal Armory are an extra 30% cheaper | 71.57 to 71.57 (1x), bare: 1 times, where the text says 0.7 | 35.78 to 25.05 (0.7x), bare |
| Mongo (036-20) | All Summoning upgrades are 200% cheaper | 5 to 1.667 (0.3333x), bare: 0.333333 times, where the text says 0.01 | 5 to 0.05 (0.01x), bare |
| Emerald Rhinestone (038-07) | }% reduced incubation egg time | 909.3 to 860.6 (0.9465x), full: 0.946453 times, where the text says 0.552 | 7200 to 7200 (1x), bare |
| BARGAIN (041-27) | All Masterclass upgrades cost +50% less than before, level 5 | 1 to 0.6667 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 1 to 0.5 (0.5x), bare |
| Toasted Lunarite Dumplings (041-42) | Each Ore Muncher Rank reduces their Feed Cost by +$%, 50 ranks | 1 to 0.6667 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 1 to 0.5 (0.5x), bare |
| Taunting Mark (045-63) | -{% KO time (Taunting Mark, level 100) | 7200 to 4490 (0.6236x), bare: 0.623594 times, where the text says 0.396393 | 7200 to 2854 (0.3964x), bare |
| Cheaper Bargain (046-44) | The cost of 'Way of Bargain' upgrade goes up }x slower, level 100 (2x slower is half the growth) | 0.13 to 0.1219 (0.9375x), bare: 0.9375 times, where the text says 0.5 | 0.13 to 0.065 (0.5x), bare |
| Cheaper Stealth (046-47) | The cost of 'Way of Stealth' upgrade goes up }x slower, level 100 (2x slower is half the growth) | 0.31 to 0.2906 (0.9375x), bare: 0.9375 times, where the text says 0.5 | 0.31 to 0.155 (0.5x), bare |
| Woah, That Was Fast! (054-61) | All attack talent cooldowns are {% lower | 0.9074 to 0.7473 (0.8235x), bare: 0.823513 times, where the text says 0.76383 | 0.9074 to 0.6931 (0.7638x), bare |
| Glitterbug (060-62) | Giant Mobs are {% less likely to spawn. | 0.006667 to 0.003745 (0.5618x), bare: 0.561798 times, where the text says 0.22 | 0.006667 to 0.001467 (0.22x), bare |
| Cob Enjoyer (001-31) | +15% All Skill EXP | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.53 to 20.68 (1.007x), bare |
| Long Live Bagur (002-01) | +10% All Skill EXP | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.53 to 20.63 (1.005x), bare |
| Smokin' Stars (002-26) | +20% All Skill EXP | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.53 to 20.73 (1.01x), bare |
| Supernatural Gamer (002-34) | +10% All Skill EXP | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.53 to 20.63 (1.005x), bare |
| Carrotman (010-07) | +{ Base Efficiency for All Skills (Carrotman): Spelunking | 23.01 to 23.01 (1x), bare: adds nothing | 1363 to 2293 (1.683x), bare |
| Spring Splendor Card (013-26) | +14% All Skill EXP (Passive), card level 7 | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.53 to 20.63 (1.005x), bare |
| Whale (014-10) | 2x All Skill EXP gain | 19.81 to 19.81 (1x), bare: 1 times, where the text says 2 | 20.6 to 41.19 (2x), bare |
| Bloque (014-18) | +20% All Skill EXP | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.53 to 20.73 (1.01x), bare |
| CHIZOAR_SET (022-26) | +40% All Skill EXP Gain | 4.452e+07 to 4.452e+07 (1x), bare: does not rise | 19.89 to 20.29 (1.02x), bare |
| Skilley Skillet (029-59) | +{% Skill EXP for all skills | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.53 to 20.72 (1.009x), bare |
| Motherlode Trickledown (031-13) | +50% All Skill EXP gain, 5 Motherlode Layers | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.53 to 21.03 (1.024x), bare |
| Trench Trickledown (031-34) | +50% All Skill EXP gain, 5 Motherlode Layers | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.53 to 21.03 (1.024x), bare |
| Golden Ham (033-14) | Increases Skill EXP earned from all skills by [% | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.53 to 20.83 (1.014x), bare |
| Multitool Stamp (034-15) | +{ All Skill Efficiency (Multitool Stamp): Spelunking | 23.01 to 23.01 (1x), bare: adds nothing | 1363 to 1923 (1.411x), bare |
| Skillium Fancyson (038-68) | 4x higher EXP gain for all skills, except Research and W7 Skill 3 | 19.81 to 19.81 (1x), bare: 1 times, where the text says 4 | 20.6 to 82.38 (4x), bare |
| Myriad Crate (042-46) | +{% All Skills exp | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.02 to 20.85 (1.042x), bare |
| Happy Dude (057-45) | +100% Exp Gain for all Skills, talent level 100 | 4.707e+07 to 4.707e+07 (1x), bare: adds nothing | 20.6 to 22.08 (1.072x), bare |
| Grand Captain (001-51) | 20% Captain EXP for sailing | 0 to 3, bare: 3 more, where the text says 20 | 0 to 20, bare |
| ALL FOR KILL (002-64) | Attack Talents give +{% higher bonuses to Offline Gains | 0 to 25, bare: 25 more, where the text says 36.3636 | 0 to 36.36, bare |
| Uber Gifts (011-19) | The passive bonus of your gifts is }x higher! | 1 to 5 (5x), bare: 5 times, where the text says 10.99 | 1 to 10.99 (10.99x), bare |
| Gilded Efaunt Card (013-37) | +105 Star Talent Pts (Passive), card level 7 | 0 to 100, bare: 100 more, where the text says 105 | 0 to 105, bare |
| Domeo Magmus Card (013-39) | +10.5% Total Drop Rate (Passive), card level 7 | 0 to 10, bare: 10 more, where the text says 10.5 | 0 to 10.5, bare |
| Cool Bird (014-05) | 4x Coins from Mobs (Cool Bird) | 1 to 5 (5x), bare: 5 times, where the text says 6 | 1 to 6 (6x), bare |
| Mallay (014-09) | 1.30x Drop Rate (Mallay) | 23.04 to 29.95 (1.3x), bare: 1.3 times, where the text says 1.5 | 23.19 to 34.79 (1.5x), bare |
| Abomination Slayer XI (015-33) | +100% Tempest Minimum DMG, level 100 | 0.2 to 0.7 (3.5x), bare: 0.5 more, where the text says 1 | 0.2 to 1.2 (6x), bare |
| Ribbon Winning (029-09) | +{% chance for rare quality | 0.1 to 0.65 (6.5x), bare: 0.55 more, where the text says 0.75 | 0.1 to 0.85 (8.5x), bare |
| Craps (029-51) | +{% chance to get an AFK Reroll | 0 to 10.75, bare: 10.7526 more, where the text says 14 | 0 to 14, bare |
| RNG Oxidizing Layer (031-22) | the success chance for next time goes up by 1.25x. This happens every fail: ten fails | 1 to 3.5 (3.5x), bare: 3.5 times, where the text says 9.3132 | 1 to 9.313 (9.313x), bare |
| Ball Timer Stamp (034-55) | +{hr Arcade Ball claim max time | 0 to 10, bare: 10 more, where the text says 11.3208 | 0 to 11.32, bare |
| Slow Roast Wiz starts at { sec every wave (039-15) | Slow Roast Wiz starts at { sec every wave | 0 to 1.44e+04, bare: 14400 more, where the text says 18000 | 0 to 1.8e+04, bare |
| }x cheaper summoning upgrades per 50 upg LVs (039-30) | }x cheaper summoning upgrades per 50 upg LVs | 1 to 50 (50x), bare: 50 times, where the text says 61 | 1 to 61 (61x), bare |
| Crown Craze (040-23) | Boosts your odds of revealing Blue Crown backgrounds by }x | 0.06667 to 0.1 (1.5x), bare: 1.5 times, where the text says 2 | 0.06667 to 0.1333 (2x), bare |
| Arrowhead (044-68) | 2.50x higher chance to get rare chests! | 1 to 1.75 (1.75x), bare: 1.75 times, where the text says 2.5 | 1 to 2.5 (2.5x), bare |
| Ender Pearl (045-12) | +7% Research AFK gains rate, the last form | 0 to 6, bare: 6 more, where the text says 7 | 0 to 7, bare |
| +{% Rare Chest Chance (045-43) | +40% Rare Chest Chance | 1 to 1.2 (1.2x), bare: 1.2 times, where the text says 1.4 | 1 to 1.4 (1.4x), bare |
| Jeweled Cards (050-41) | {% chance to draw a Jeweled variant of any card | 0 to 0.15, bare: 0.15 more, where the text says 5.4 | 0 to 5.4, bare |
| Attacks On Simmer (057-12) | Attack moves boost your AFK gains +{% more | 0 to 25, bare: 25 more, where the text says 30 | 0 to 30, bare |
| Best Bloomie (001-09) | 1.05x All Essence Gain | 1.05 to 1.1 (1.048x), bare: 1.04762 times, where the text says 1.05 | 1.05 to 1.103 (1.05x), bare |
| Broken Controller (001-23) | 1.05x Bit Gain in Gaming | 1.208e+26 to 1.265e+26 (1.048x), bare: 1.04762 times, where the text says 1.05 | 1.24e+26 to 1.302e+26 (1.05x), bare |
| Ceramic Sneaking (001-27) | 1.03x Jade Gain | 7.145e+77 to 7.336e+77 (1.027x), full: 1.02679 times, where the text says 1.03 | 8.906e+77 to 9.173e+77 (1.03x), full |
| Dungeon Wallop (001-38) | 4% Crit Chance Bonus for all characters outside of dungeon | 0 to 5, bare: 5 more, where the text says 4 | 0 to 4, bare |
| I LOVE These Mobs (001-59) | 10 Tab 3 Talent Pts | 0 to 8, bare: 8 more, where the text says 10 | 0 to 10, bare |
| I Like This Mob (001-60) | Mob Breedability multiplier goes up 1.20x faster | 52.75 to 55.76 (1.057x), bare: 1.05714 times, where the text says 1.2 | 52.75 to 63.29 (1.2x), bare |
| Lucky Harvest (002-02) | 1.05x Bit Gain in Gaming | 1.208e+26 to 1.265e+26 (1.048x), bare: 1.04762 times, where the text says 1.05 | 1.24e+26 to 1.302e+26 (1.05x), bare |
| Lucky Stealy (002-03) | 1.05x Jade Gain | 7.017e+77 to 7.336e+77 (1.045x), full: 1.04545 times, where the text says 1.05 | 8.736e+77 to 9.173e+77 (1.05x), full |
| Regalis My Beloved (002-16) | 1.01x larger Winners Bonuses from Summoning | 656 to 660.7 (1.007x), bare: 1.00704 times, where the text says 1.01 | 674.8 to 681.5 (1.01x), bare |
| Spectre Stars (002-28) | 1.01x larger Winners Bonuses from Summoning | 656 to 660.7 (1.007x), bare: 1.00704 times, where the text says 1.01 | 674.8 to 681.5 (1.01x), bare |
| This, is, Summoning! (002-40) | 1.05x All Essence Gain | 1.05 to 1.1 (1.048x), bare: 1.04762 times, where the text says 1.05 | 1.05 to 1.103 (1.05x), bare |
| Top Floor Sneaking (002-47) | 1.07x Jade Gain | 6.889e+77 to 7.336e+77 (1.065x), full: 1.06481 times, where the text says 1.07 | 8.573e+77 to 9.173e+77 (1.07x), full |
| BREWSTACHIO (002-65) | +{% Brew Speed. This a multiplicative bonus | 1.617 to 2.033 (1.258x), bare: 1.25773 times, where the text says 1.41667 | 1.617 to 2.29 (1.417x), bare |
| PROWESESSARY (003-54) | The Prowess Bonus for every skill is multiplied by {: with no other prowess there is none to multiply | -0.1 to 0.1415 (-1.415x), bare: changes by 0.241509, which the text does not say | 0 to 0, bare |
| DONUT DRINK (005-07) | +{% Chance to breed a new pet. Multiplicative | 6 to 6.663 (1.11x), bare: 1.1105 times, where the text says 1.663 | 6 to 9.978 (1.663x), bare |
| THUMB POW (005-63) | you'll get {% more Class EXP than you usually do | 50 to 63 (1.26x), bare: 1.26 times, where the text says 1.13 | 50 to 56.5 (1.13x), bare |
| Nitrogen - Construction Trimmer (008-34) | Gold trimmed construction slots give +{% more build rate than before | 3 to 4.5 (1.5x), bare: 1.5 times, where the text says 2.5 | 3 to 7.5 (2.5x), bare |
| Arena rank 14: 2X MONSTER CASH (009-48) | 2X MONSTER CASH | 8.524e+05 to 8.642e+05 (1.014x), bare: 1.01379 times, where the text says 2 | 1.299e+06 to 2.598e+06 (2x), bare |
| Arena rank 19: 1.30X TOTAL SPELUNKING POW (009-53) | 1.30X TOTAL SPELUNKING POW | 2261 to 7.01e+04 (31x), bare: 31 times, where the text says 1.3 | 2279 to 2962 (1.3x), bare |
| Arena rank 22: 1.25X GREY DNA FROM TRASHING (009-57) | 1.25X GREY DNA FROM TRASHING | 1.25 to 1.5 (1.2x), bare: 1.2 times, where the text says 1.25 | 1.25 to 1.562 (1.25x), bare |
| Arena rank 24: 1.50X TOTAL SPELUNKING POW (009-59) | 1.50X TOTAL SPELUNKING POW | 7.01e+04 to 1.832e+05 (2.613x), bare: 2.6129 times, where the text says 1.5 | 2962 to 4444 (1.5x), bare |
| Arena rank 27: 1.25X GREY DNA FROM TRASHING (009-61) | 1.25X GREY DNA FROM TRASHING | 1.5 to 1.75 (1.167x), bare: 1.16667 times, where the text says 1.25 | 1.562 to 1.953 (1.25x), bare |
| Arena rank 28: 20X COOKING SPEED (009-62) | 20X COOKING SPEED | 7.536e+18 to 2.261e+19 (3x), bare: 3 times, where the text says 20 | 7.735e+18 to 1.547e+20 (20x), bare |
| Arena rank 29: 1.25X GREY DNA FROM TRASHING (009-63) | 1.25X GREY DNA FROM TRASHING | 1.75 to 2 (1.143x), bare: 1.14286 times, where the text says 1.25 | 1.953 to 2.441 (1.25x), bare |
| Arena rank 5: 1.5X MONSTER CASH (009-67) | 1.5X MONSTER CASH | 8.465e+05 to 8.524e+05 (1.007x), bare: 1.00695 times, where the text says 1.5 | 8.661e+05 to 1.299e+06 (1.5x), bare |
| Fishermaster (010-46) | +15% Fishing Efficiency, now and forever. | 1.553e+09 to 1.68e+09 (1.081x), bare: 1.08136 times, where the text says 1.15 | 1.613e+09 to 1.855e+09 (1.15x), bare |
| Five Aces in the Deck (010-47) | Card drop rate boosted by 1.20x for all areas of the game. | 1.314 to 1.589 (1.209x), bare: 1.20932 times, where the text says 1.2 | 1.764 to 2.117 (1.2x), bare |
| Forge Cap Smuggling (010-48) | Boosts Forge Capacity by a smoking hot 1.30x | 2.654e+04 to 3.052e+04 (1.15x), bare: 1.15 times, where the text says 1.3 | 2.654e+04 to 3.45e+04 (1.3x), bare |
| Loot Table Tampering (010-54) | All items from Random Event Bosses are 1.20x more likely to drop than before. | 1.75 to 1.95 (1.114x), bare: 1.11429 times, where the text says 1.2 | 1.75 to 2.1 (1.2x), bare |
| Real Love (011-15) | All happiness gained for Bubba from all sources is now }x higher! | 36.24 to 40.24 (1.11x), full: 1.11038 times, where the text says 2 | 1 to 2 (2x), bare |
| Verminous (014-25) | 1.50x multiplier to Gold Food (Verminous) | 1.25 to 1.75 (1.4x), bare: 1.4 times, where the text says 1.5 | 1.25 to 1.875 (1.5x), bare |
| Slime (014-47) | +25% Golden Balls earned in Arcade for Upgrades (Slime) | 3 to 4 (1.333x), bare: 1.33333 times, where the text says 1.25 | 3 to 3.75 (1.25x), bare |
| Pirate Deckhand (015-08) | Multiplies ALL Research Grid bonuses by 1.15x | 1.01 to 1.16 (1.149x), bare: 1.14851 times, where the text says 1.15 | 1.01 to 1.161 (1.15x), bare |
| $% cheaper Farming Upgrades (021-06) | $% cheaper Farming Upgrades | 2.535e+30 to 1.056e+30 (0.4167x), bare: 0.416667 times, where the text says 0.44 | 2.535e+30 to 1.056e+30 (0.4167x), bare |
| EMPEROR_SET (022-31) | Ribbons give 1.20x more multi: what a rank 20 ribbon adds to 1x | 4 to 4.25 (1.062x), bare: 1.0625 times, where the text says 1.2 | 4 to 4.8 (1.2x), bare |
| SECRET_SET (022-40) | 1.25x Gold Food effect | 1.5 to 1.75 (1.167x), bare: 1.16667 times, where the text says 1.25 | 1.5 to 1.875 (1.25x), bare |
| Glass Dice (022-66) | +50% total Crystal Mob Spawn Chance | 0.001501 to 0.004001 (2.665x), bare: 2.66533 times, where the text says 1.5 | 0.001501 to 0.002252 (1.5x), bare |
| RANK BOOST (025-01) | Plots earn +{% more Rank XP when a crop is collected | 6.644e+07 to 1.701e+10 (256x), bare: 256 times, where the text says 16 | 6.644e+07 to 1.063e+09 (16x), bare |
| 1.25x Dungeon Credits and Flurbos gained (026-10) | 1.25x Dungeon Credits and Flurbos gained | 12.5 to 13.12 (1.05x), bare: 1.05 times, where the text says 1.25 | 12.5 to 15.62 (1.25x), bare |
| 1.20x Chance to find Sailing Artifacts (026-12) | 1.20x Chance to find Sailing Artifacts | 93.04 to 108.6 (1.167x), bare: 1.16667 times, where the text says 1.2 | 93.04 to 111.7 (1.2x), bare |
| +{% Spelunking EXP Gain (026-21) | +{% Spelunking EXP Gain | 5.67 to 8.17 (1.441x), bare: 1.44091 times, where the text says 3.5 | 38.71 to 135.5 (3.5x), bare |
| Magenta (026-67) | }x extra King Tokens per hour | 1.316 to 1.636 (1.243x), bare: 1.24323 times, where the text says 1.32 | 1.316 to 1.737 (1.32x), bare |
| GOLDEN SPRINKLER (028-48) | a 30% chance to not use up its charge! Each additional purchase boosts this chance by 1.5x: the second | 0.3 to 0.43 (1.433x), bare: 1.43333 times, where the text says 1.5 | 0.3 to 0.45 (1.5x), bare |
| Flowin Stamp (034-03) | +{% Charge Rate per Hour, multiplier | 1.25 to 2.25 (1.8x), bare: 1.8 times, where the text says 2 | 1.25 to 2.5 (2x), bare |
| Optimal Optometry (035-14) | your Kaleidoscopes have a 1.06x larger boost to adjacent magnifiers! | 0.3 to 0.36 (1.2x), bare: 1.2 times, where the text says 1.06 | 0.3 to 0.318 (1.06x), bare |
| Merciless Units (050-47) | Increases the DMG of all summoned units in competition by a brand new multiplier of +{% | 3 to 3.8 (1.267x), bare: 1.26667 times, where the text says 1.8 | 3 to 5.4 (1.8x), bare |
| Fuel Capacity I (052-59) | +{ max Fuel Capacity | 200 to 300 (1.5x), bare: 100 more, where the text says 50 | 200 to 250 (1.25x), bare |
| Fuel Capacity II (052-60) | +{ max Fuel Capacity (without the text's own x bonus) | 200 to 600 (3x), bare: 400 more, where the text says 200 | 200 to 400 (2x), bare |
| Fuel Capacity III (052-61) | +{ max Fuel Capacity (without the text's own x bonus) | 200 to 3200 (16x), bare: 3000 more, where the text says 1500 | 200 to 1700 (8.5x), bare |
| Fuel Capacity IV (052-62) | +{ max Fuel Capacity (without the text's own x bonus) | 200 to 2.02e+04 (101x), bare: 20000 more, where the text says 10000 | 200 to 1.02e+04 (51x), bare |
| Fuel Capacity V (052-63) | +{ max Fuel Capacity (without the text's own x bonus) | 200 to 1.002e+05 (501x), bare: 100000 more, where the text says 50000 | 200 to 5.02e+04 (251x), bare |
| Smart Efficiency (055-59) | Increases the total efficiency of all specialized skills by {% | 0 to 1.015e+04, full: 10145.6 more, where the text says 1014.56 | 0 to 368.5, bare |
| Cardiovascular! (057-16) | +{% additional card drop chance. It's multiplicative | 1.483 to 1.589 (1.072x), bare: 1.07151 times, where the text says 1.375 | 1.539 to 2.117 (1.375x), bare |
| Active Learning (059-30) | }x more Class EXP gained from defeating monsters | 1.353 to 3.353 (2.478x), bare: 2.47823 times, where the text says 3 | 1.353 to 4.059 (3x), bare |
| Vial Overtune (060-43) | All vials give }x higher bonuses. | 184.1 to 207.5 (1.127x), full: 1.12712 times, where the text says 1.3 | 39 to 50.7 (1.3x), bare |
| Weapon Craft (060-44) | All crafted weapons give +{% more damage. | 0 to 20, bare: 20 more, where the text says 50 | 0 to 50, bare |
| Too Cute To Live (002-45) | 5% Total Multikill on all monsters | 0 to 1, bare: 1 more, where the text says 5 | 0 to 5, bare |
| Insider Trading (010-52) | All stamps cost 5% less coins to upgrade. | 1 to 0.92 (0.92x), bare: 0.92 times, where the text says 0.95 | 1 to 0.95 (0.95x), bare |
| 2X Smoke (010-66) | You now get double Smoked Meat when curing! At most two portions, level 999 | 1 to 20.98 (20.98x), bare: 19.98 more, where the text says 1 | 1 to 2 (2x), bare |
| Litterfish Card (012-62) | +35% Spelunk Amber (Passive), card level 7 | 1 to 2.05 (2.05x), bare: 2.05 times, where the text says 1.35 | 1 to 1.35 (1.35x), bare |
| Rift Jocund (014-42) | 2x Kills for Opening Portals and Deathnote (Rift Jocund) | 1 to 2.5 (2.5x), bare: 2.5 times, where the text says 3 | 1 to 3 (3x), bare |
| Whallamus (015-21) | 15x Class EXP (Whallamus, upgraded) | 1 to 14.5 (14.5x), bare: 14.5 times, where the text says 15 | 1 to 15 (15x), bare |
| Profoun-tain (018-62) | Each level gives 1.25x all coins value: four levels, 2.44x | 1 to 2 (2x), bare: 2 times, where the text says 2.44141 | 1 to 2.441 (2.441x), bare |
| PRODUCT DOUBLER (024-70) | +{% chance for crops to be worth 2x when collected: at most 2x, level 500 | 1 to 16 (16x), bare: 16 times, where the text says 2 | 1 to 2 (2x), bare |
| Autumn Squirrel (027-13) | +{% acorns found | 50.12 to 229.8 (4.586x), bare: 4.58594 times, where the text says 6 | 50.12 to 300.7 (6x), bare |
| Classy Discoveries (027-49) | 1.01x Class EXP per Spelunk Discovery | 0 to 11.29, bare: 11.2889 more, where the text says 2.26127 | 0 to 2.261, bare |
| Coin Supercharger (029-50) | +{% Cash for each world you've reached: standing in the first world, seven reached | 7 to 1 (0.1429x), bare: changes by -6, which the text does not say | 7 to 7 (1x), bare |
| Cavern Resource Stamp (034-47) | +{% more Resources from all Caverns: The Fountain | 1.7 to 1.7 (1x), bare: 1 times, where the text says 1.66667 | 1.7 to 2.833 (1.667x), bare |
| Charming Symbols (046-43) | }x chance to find rarer symbols! | 1 to 1.667 (1.667x), bare: 1.66667 times, where the text says 2 | 1 to 2 (2x), bare |
| Kelp Primeval (047-07) | }x Total Spelunking POW, chapter level 100 | 2261 to 2261 (1x), bare: 1 times, where the text says 1.27778 | 2279 to 2912 (1.278x), bare |
| Doublethink Memory (047-58) | There's a {% chance to get TWO elixir usages | 1 to 1 (1x), bare: 0 more, where the text says 0.6 | 1 to 1.6 (1.6x), bare |
| Get 1 Anvil Production Point, and also gain +{ extra pts every 10 Smithing Lvs (054-55) | Get 1 Anvil Production Point, talent level 100 | 143 to 243 (1.699x), bare: 100 more, where the text says 1 | 143 to 144 (1.007x), bare |
| Primo Prisma (056-66) | Arcane mobs have a {x higher chance of dropping Prisma bubbles (sixth world) | 1 to 24.54 (24.54x), bare: 24.5366 times, where the text says 3.23116 | 1 to 3.231 (3.231x), bare |
| +{% EXP Gain for the lowest leveled character in your family. (058-01) | +48% EXP Gain for the lowest leveled character in your family, level 12 (4% each) | 0 to 36, bare: 36 more, where the text says 48 | 0 to 48, bare |
| +{% EXP for Sailing, Divinity, and Gaming skills. Experience POINTS!!! (058-18) | +25% EXP for Sailing, Divinity, and Gaming skills, level 5 (5% each) | 0 to 50, bare: 50 more, where the text says 25 | 0 to 25, bare |
| +{% Palette Luck (059-25) | +{% Palette Luck, the epilogue's sixth bonus | 10.23 to 10.23 (1x), bare: adds nothing | 10.23 to 15.25 (1.491x), bare |
| Major Discount (060-05) | All upgrades in the Vault are $% cheaper | 6e+04 to 6e+04 (1x), bare: 1 times, where the text says 0.238095 | 450 to 107.1 (0.2381x), bare |
| Shiny Snitch (060-69) | Shiny Critters drop in bundles of { instead of 1. | 1 to 119 (119x), bare: 119 times, where the text says 118 | 1 to 118 (118x), bare |
| Arena rank 25: 35% RESEARCH EXP GAINS (X-25) | 35% RESEARCH EXP GAINS | 7.215 to 7.215 (1x), bare: does not rise | 113.5 to 138.7 (1.222x), bare |

## No case yet (46)

Greatest Desire (025-43); Stackin' Monayy (025-57); COOKIN ROADKILL (002-67); Fire Weapon Drops (016-14); Grass Weapon Drops (016-15); Ice Weapon Drops (016-17); Wind Weapon Drops (017-42); Armadillo (019-61); Muscle Memory (020-07); +{ Critters (024-39); Grounded Motherboard (037-60); Revival of the Undead Battalion (042-69); Blood Marrow (056-60); Tiptoe Quickness (057-28); PLUNGING SWORD (006-17); Trading Rank (008-18); Magnesium - Trap Compounder (008-32); Pastpresent Brood (010-36); Glunko The Massive (014-46); Stone Drops II (016-62); Class Exp (020-68); DEMENTIA_SET (022-28); Poker Chip (037-66); Pure Opal Navette (038-12); Trapezoidburg (049-45); <x Winner Bonuses (051-43); MAGE IS BEST (003-07); SEVERAPURPLE (003-17); WARRIORS RULE (004-20); ARCHER OR BUST (004-24); Royal Marble (008-01); Rarity of the Egg (010-37); Mr Pig (014-04); Rift Spooker (014-41); Samurai Guardian (014-68); Permanently boosts something... Current bonus is {x (037-32); Shrine World Tour (037-42); Spelunker Obol (037-45); Grounded Processor (037-62); Amethyst Rhinestone (038-01); Sapphire Rhinestone (038-23); Multiplies your chance to get Double Snail Mail each day by }x (039-45); Amber Mitosis (047-44); Luck of the Draw (050-42); Some Commandments (055-43); Active Afk'Er (055-64).

## Not settled: the number is not the text's, now or with the fix (27)

| Finding | Text of the case | Now | With the fix |
| --- | --- | --- | --- |
| Crawler Card (012-30) | +28% Sailing Speed (Passive), card level 7 | 1.192 to 1.224 (1.027x), bare: 0.032 more, where the text says 0.28 | 1.24 to 1.28 (1.032x), bare |
| C. Shanti Minor (048-53) | +20% Sailing SPD | 15.52 to 15.93 (1.027x), bare: 0.414999 more, where the text says 0.2 | 19.15 to 19.66 (1.027x), bare |
| ATOM SPLIT (003-27) | +{% lower particle cost for upgrading all atoms | 724 to 666 (0.9199x), bare: 0.91989 times, where the text says 0.87931 | 700 to 579 (0.8271x), bare |
| Neon - Damage N' Cheapener (008-33) | reduces the cost of all atom upgrades by {% | 724 to 632 (0.8729x), bare: 0.872928 times, where the text says 0.8 | 700 to 500 (0.7143x), bare |
| Dog (010-04) | 20% Lower Minimum Travel Time for Sailing | 97 to 84 (0.866x), bare: 0.865979 times, where the text says 0.8 | 92 to 68 (0.7391x), bare |
| Hot Pink (026-62) | {% cheaper Atom costs at the Atom Collider | 724 to 495 (0.6837x), bare: 0.683702 times, where the text says 0.36 | 700 to 60 (0.08571x), bare |
| Atom Redux (027-60) | All atom upgrading is now 10% cheaper | 781 to 724 (0.927x), bare: 0.927017 times, where the text says 0.9 | 800 to 700 (0.875x), bare |
| Atomic Stamp (034-46) | +{% Lower Atom Upgrade Costs | 724 to 670 (0.9254x), bare: 0.925414 times, where the text says 0.888889 | 700 to 588 (0.84x), bare |
| Gold Coupon (045-65) | If in Inventory, all Ninja Knowledge is {% cheaper (Gold Coupon, level 100) | 1.238 to 0.2062 (0.1666x), bare: 0.166588 times, where the text says -6.4256 | 0.192 to -13.12 (-68.35x), bare |
| +{% reduction in Atom Upgrade Costs, so you can upgrade Atoms more!! (058-19) | 20% reduction in Atom Upgrade Costs, level 4 (5% each) | 909 to 724 (0.7965x), bare: 0.79648 times, where the text says 0.8 | 900 to 700 (0.7778x), bare |
| Glowfish Card (012-57) | +21% Research EXP (Passive), card level 7 | 0 to 15, bare: 15 more, where the text says 21 | 0 to 15, bare |
| Chizoar Card (013-42) | +56% Cog Build Spd (Passive), card level 7 | 48 to 50 (1.042x), bare: 2 more, where the text says 56 | 48 to 56 (1.167x), bare |
| Abomination Slayer XIV (015-36) | +{% Multishot Chance in Tempest Mode | 0 to 800, bare: 800 more, where the text says 0 | 0 to 2000, bare |
| Multishot (016-36) | +{% Multishot Chance in Tempest Mode | 0 to 800, bare: 800 more, where the text says 0 | 0 to 1000, bare |
| Tempest Accuracy III (016-70) | +{% Multishot Chance in Tempest Mode | 0 to 800, bare: 800 more, where the text says 0 | 0 to 2000, bare |
| FUR REFRESHER (005-17) | +{% higher Shiny Critter chance. This is a multiplier | 3.376 to 4.777 (1.415x), full: 1.41505 times, where the text says 2.3832 | 3.738 to 9.762 (2.612x), full |
| Arena rank 15: 1.40X TOTAL DAMAGE (009-49) | 1.40X TOTAL DAMAGE | 8.174e+12 to 1.042e+13 (1.275x), bare: 1.27494 times, where the text says 1.4 | 9.522e+12 to 1.265e+13 (1.329x), bare |
| Arena rank 2: 1.20X TOTAL DAMAGE (009-54) | 1.20X TOTAL DAMAGE | 7.012e+12 to 8.174e+12 (1.166x), bare: 1.16575 times, where the text says 1.2 | 8.168e+12 to 9.522e+12 (1.166x), bare |
| Gum Drop (048-65) | +15% to get a Time Candy | 0 to 51.87, bare: 51.8748 more, where the text says 15 | 0 to 38.91, bare |
| Unit Blood (051-05) | Increases the HP of all summoned units in competition by a brand new multiplier of +{% | 5.8 to 6.8 (1.172x), bare: 1.17241 times, where the text says 2 | 5.8 to 9.6 (1.655x), bare |
| Blind Adrenaline (053-26) | +}% Damage (Blind Adrenaline) | 0 to 37.37, bare: 37.3737 more, where the text says 14.9495 | 0 to 37.37, bare |
| Mega Crit (057-27) | can Mega Crit for +}% more dmg (200% is there without it) | 6 to 6 (1x), bare: 0 more, where the text says 4 | 11.44 to 13.44 (1.175x), bare |
| No Upgrade Selected (010-33) | upgrading this 'nothing' bonus actually boosts breeding exp gain 1% per LV, level 100 | 27.93 to 29.93 (1.072x), bare: 1.07162 times, where the text says 2 | 46.15 to 47.15 (1.022x), bare |
| Dreadnaught Captain (015-09) | Glimbo's Swap Meet's prices are 15.00x cheaper (Dreadnaught Captain, upgraded) | 92 to 18 (0.1957x), bare: 0.195652 times, where the text says 0.0666 | 92 to 6 (0.06522x), bare |
| +{% Resources from Caverns (026-24) | +{% Resources from Caverns: The Fountain | 1.7 to 1.7 (1x), bare: 1 times, where the text says 3.04158 | 8.775e+06 to 1.069e+07 (1.218x), full |
| Dirty Shovel (027-19) | +{% big nugget luck, level 1 to level 100: 126.2% against 10% | 2.355 to 297.2 (126.2x), bare: 126.2 times, where the text says 2.0564 | 2.378 to 5.326 (2.24x), bare |
| Curse Of Mr Looty Booty (054-37) | -}% Total Damage (Curse Of Mr Looty Booty) | 1 to 0.5011 (0.5011x), bare: 0.501149 times, where the text says 0.144828 | 1 to 0.5011 (0.5011x), bare |

## Not settled: the case cannot be run yet (10)

| Finding | Text of the case | Now | With the fix |
| --- | --- | --- | --- |
| SAILING 200 (044-14) | +15% BOAT SAILING SPEED | : no character has the place |  |
| Amber Hoard (054-30) | All Spelunking Shop upgrades are {% cheaper for every total Royal Statue LV you have | : no character has the place |  |
| MINING 400 (044-06) | +10% ALL SKILL EXP | : no character has the place |  |
| MINING 1000 (044-08) | +25% ALL SKILL EXP | : no character has the place |  |
| MAESTRO (026-41) | +{% PRINTER SAMPLE SIZE (MAESTRO) | : no character has the place |  |
| SHAMAN (026-44) | {x HIGHER BONUSES FROM GOLDEN FOODS (SHAMAN) | : no character has the place |  |
| COOKING 200 (044-61) | +10% COOKING EFFICIENCY | : PlayerDATABASE.Sludgev11.Lv0.10 |  |
| Spelunking Specialty (054-31) | +{% Max Stamina | : PlayerDATABASE.Sludgev11.SkillLevels.236 |  |
| WORSHIP 200 (044-58) | +10% WORSHIP EFFICIENCY | : no character has the place |  |
| Generational Gemstones (055-55) | boosts all gemstone bonuses by {x | : PlayerDATABASE.Sludgev11.SkillLevels.432 |  |

## Not settled: the case does not show it (5)

| Finding | Text of the case | Now | With the fix |
| --- | --- | --- | --- |
| Straw Hat Stacking (002-29) | 1.01x DMG Multiplier for all characters | 1.01 to 1.02 (1.01x), bare | 1.01 to 1.02 (1.01x), bare |
| W6 is Donezo (002-58) | 1.01x DMG Multiplier for all characters | 1.01 to 1.02 (1.01x), bare | 1.01 to 1.02 (1.01x), bare |
| Arena rank 16: 1.25X GREY DNA FROM TRASHING (009-50) | 1.25X GREY DNA FROM TRASHING | 1 to 1.25 (1.25x), bare | 1 to 1.25 (1.25x), bare |
| Arena rank 21: 10X COOKING SPEED (009-56) | 10X COOKING SPEED | 7.536e+17 to 7.536e+18 (10x), bare | 7.735e+17 to 7.735e+18 (10x), bare |
| Multiplies Class EXP gain by }x (039-52) | Multiplies Class EXP gain by }x | 69.06 to 69.06 (1x), bare | 69.48 to 69.48 (1x), bare |

## Not settled: the case turns nothing on (3)

| Finding | Text of the case | Now | With the fix |
| --- | --- | --- | --- |
| Boat (049-65) | %@Sailing Spd | 15.52 to 15.52 (1x), bare: 0 more, where the text says 16.9762 | 19.15 to 19.15 (1x), bare |
| Galvanic Processor (037-58) | +{ Base Efficiency for all skills (Galvanic Processor): Spelunking | 23.01 to 23.01 (1x), bare: adds nothing | 1363 to 1363 (1x), bare |
| Parchment of Enchantment (007-61) | Verminous Rats now have a 1 in 1000 chance to drop Parchments: none before | 0.001 to 0.001 (1x), bare: 0 more, where the text says 0.001 | 0.001 to 0.001 (1x), bare |

## Confirmed; the text is to change (3)

| Finding | Text of the case | Now | With the fix |
| --- | --- | --- | --- |
| Coralcave Crab Card (012-49) | +7% Gallery Bonus (Passive), and nothing about Research EXP | 4.966 to 5.154 (1.038x), bare: changes by 0.187415, which the text does not say | 95.46 to 99.06 (1.038x), bare |
| Mana Is Life (056-13) | {% dmg taken is dealt to MP. Also, +}% Multikill per Damage Tier: the mana regenerated | 1 to 1.239 (1.239x), bare: changes by 0.23871, which the text does not say | 1 to 1.239 (1.239x), bare |
| PETTING THE RIFT (003-53) | +{% Shiny Mob Chance for every new Rift level you reach: the chance of a new pet | 1 to 6 (6x), bare: changes by 5, which the text does not say | 1 to 6 (6x), bare |
