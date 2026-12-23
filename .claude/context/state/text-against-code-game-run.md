# The findings, run in the game's own code (1.27a)

2026-12-23. Each finding of the full run is a case: the save slot that turns the bonus on, the number its text is about, and what the text says must
happen to that number. The game is started on a save with the bonus off and on, twice: with 35 systems of the save emptied ("bare") and with all of
them kept ("full"). Then every proposed fix is made in one changed bundle, and the case is asked again.

| Result | Findings |
| --- | --- |
| Confirmed: the text fails in the game and holds with the proposed fix | 251 |
| Confirmed: the text fails; the text is to change, not the code | 6 |
| Not a fault: the game does what the text says | 1 |

Trading Rank (008-18) is the one that is no fault: the 10 PTS read as this upgrade's come with a value of the outpost's own (`RoyalMaps` 12), whatever the upgrade.

What a confirmation says, and what it does not:

- 111 of the 257 were measured on the piece of code that holds the bonus, taken from the bundle as it stands, not on the last number a player sees.
  The others were measured on a named function's answer.
- By the reviewers' confidence, 139 are high, 100 medium and 18 low. The numbers are certain; whether the wording promises more is still a judgement for the medium and low ones.
- Some cases set what the maps, a screen or the laboratory work out, where a save alone does not reach that state.
- The last offer of the Killroy Skull Shop (037-32) names nothing to measure: the bundle's one read of it is the shop's own print, and four likely numbers do not move.
- For the arena ranks 16 and 21 the case takes all the ranks with the same effect together: each is earned first and alone gives what it says.
- The figure a text shows was asked of the game where a call gives it, and typed from the finding elsewhere.
- Many are judged on the bare account only, because on a full one the sum a bonus joins holds others.
- The fixes were tried in the numbers their cases ask about, and nowhere else.

Cases: `tests/fixtures/text_findings/`. Slots: `overrides/names/bonus_slots.toml`. Run: `python -m idleonwikibot.core.tools.checks.property_findings`
(`--only` takes finding numbers). The same numbers as data: `game` on each row of `L4-full/findings.json` in the shared notes folder.

## Confirmed, and the fix is right (251)

| Finding | Text of the case | Now | With the fix |
| --- | --- | --- | --- |
| BOATY BUBBLE (003-31) | +{% Sailing Speed for all boats | 1.192 to 2.201 (1.847x), bare: 1.00935 more, where the text says 1.26168 | 1.24 to 2.502 (2.017x), bare |
| OJ JOOCE (005-32) | +{% Sailing Speed | 15.52 to 15.72 (1.013x), bare: 0.208 more, where the text says 0.26 | 19.15 to 19.41 (1.014x), bare |
| Crawler Card (012-30) | +28% Sailing Speed (Passive), card level 7 | 1 to 1.224 (1.224x), bare: 0.224 more, where the text says 0.28 | 1 to 1.28 (1.28x), bare |
| Kattlekruk Card (013-38) | +42% Sailing Speed (Passive), card level 7 | 1.192 to 1.528 (1.282x), bare: 0.336 more, where the text says 0.42 | 1.24 to 1.66 (1.339x), bare |
| Popped Corn (018-29) | +{% Sailing Speed | 15.52 to 18 (1.16x), bare: 2.48608 more, where the text says 3.1076 | 19.15 to 22.29 (1.164x), bare |
| Bagur (019-38) | +{% Sailing Speed | 15.52 to 19.52 (1.258x), bare: 4 more, where the text says 5 | 19.15 to 24.15 (1.261x), bare |
| Purrmep (019-55) | +{% Boat Sailing speed | 1.192 to 1.804 (1.514x), bare: 0.612269 more, where the text says 0.765337 | 1.24 to 2.005 (1.617x), bare |
| Sailboat Stamp (034-12) | +{% Sailing Speed | 15.52 to 16.32 (1.052x), bare: 0.8 more, where the text says 1 | 19.15 to 20.15 (1.052x), bare |
| MSA now gives +{% bonus Sailing Speed (041-01) | MSA now gives +{% bonus Sailing Speed | 14.58 to 15.52 (1.064x), bare: 0.936 more, where the text says 1.17 | 17.98 to 19.15 (1.065x), bare |
| SAILING 200 (044-14) | +15% BOAT SAILING SPEED | 15.52 to 15.65 (1.009x), bare: 0.136 more, where the text says 0.15 | 19.15 to 19.3 (1.008x), bare |
| 10 AD Tablet (044-66) | +}% speed | 15.52 to 40.6 (2.617x), bare: 25.088 more, where the text says 31.36 | 19.15 to 50.51 (2.638x), bare |
| C. Shanti Minor (048-53) | +20% Sailing SPD | 15.52 to 15.68 (1.01x), bare: 0.16 more, where the text says 0.2 | 19.15 to 19.35 (1.01x), bare |
| Boat (049-65) | %@Sailing Spd | 1.936 to 24.38 (12.59x), bare: 22.4479 more, where the text says 28.0599 | 2.17 to 30.23 (13.93x), bare |
| Speedy Sailing (060-29) | +{% Faster Sailing speed for all boats! | 15.52 to 16.32 (1.052x), bare: 0.8 more, where the text says 1 | 19.15 to 20.15 (1.052x), bare |
| Best Plate (001-10) | -10% lower cost to upgrade meals at the Dinner Table | 10 to 9.091 (0.9091x), bare: 0.909091 times, where the text says 0.9 | 10 to 9 (0.9x), bare |
| ATOM SPLIT (003-27) | +{% lower particle cost for upgrading all atoms | 2.023e+10 to 1.805e+10 (0.8923x), bare: 0.892308 times, where the text says 0.87931 | 2.023e+10 to 1.779e+10 (0.8793x), bare |
| LO COST MO JADE (003-49) | The Jade Cost of 'Currency Conduit' scales {% slower: at level 0 nothing has scaled yet | 4.421 to 2.239 (0.5065x), bare: changes by -2.18163, which the text does not say | 0.6856 to 0.6856 (1x), bare |
| CHOCO MILKSHAKE (004-69) | -{% Kitchen Upgrading Cost. | 2.073e+07 to 1.564e+07 (0.7547x), bare: 0.754717 times, where the text says 0.675 | 1.415e+07 to 9.548e+06 (0.675x), bare |
| ENVELOPE PILE (006-07) | Decreases the cost of upgrading stamp MAX LEVELS by -{% | 1 to 0.8 (0.8x), bare: 0.8 times, where the text says 0.75 | 1 to 0.75 (0.75x), bare |
| GARLIC GLOVE (006-08) | Decreases the cost of all kitchen upgrades by -{% | 2.073e+07 to 1.535e+07 (0.7407x), bare: 0.740741 times, where the text says 0.65 | 1.415e+07 to 9.195e+06 (0.65x), bare |
| Neon - Damage N' Cheapener (008-33) | reduces the cost of all atom upgrades by {% | 2.023e+10 to 1.686e+10 (0.8333x), bare: 0.833333 times, where the text says 0.8 | 2.023e+10 to 1.618e+10 (0.8x), bare |
| Arena rank 7: -50% KITCHEN UPGRADE COSTS (009-68) | -50% KITCHEN UPGRADE COSTS | 1.943e+07 to 1.295e+07 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 1.132e+07 to 5.658e+06 (0.5x), bare |
| Dog (010-04) | 20% Lower Minimum Travel Time for Sailing | 120 to 100 (0.8333x), bare: 0.833333 times, where the text says 0.8 | 120 to 96 (0.8x), bare |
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
| Hot Pink (026-62) | {% cheaper Atom costs at the Atom Collider | 2.023e+10 to 1.233e+10 (0.6098x), bare: 0.609756 times, where the text says 0.36 | 2.023e+10 to 7.282e+09 (0.36x), bare |
| Atom Redux (027-60) | All atom upgrading is now 10% cheaper | 2.023e+10 to 1.839e+10 (0.9091x), bare: 0.909091 times, where the text says 0.9 | 2.023e+10 to 1.821e+10 (0.9x), bare |
| Big Jar Mach VII (030-38) | reducing the production amount required to make jars by 30% | 3000 to 2308 (0.7692x), bare: 0.769231 times, where the text says 0.7 | 3000 to 2100 (0.7x), bare |
| Jar Production Line (031-04) | The requirement to make a jar is 5% lower per POW 10 jars made of the previous type (100 made) | 3000 to 2727 (0.9091x), bare: 0.909091 times, where the text says 0.9 | 3000 to 2700 (0.9x), bare |
| Atomic Stamp (034-46) | +{% Lower Atom Upgrade Costs | 2.023e+10 to 1.821e+10 (0.9x), bare: 0.9 times, where the text says 0.888889 | 2.023e+10 to 1.798e+10 (0.8889x), bare |
| AMETHYST HEARTSTONE (035-66) | All skilling caverns require {% less Resources to get opals! | 440 to 293.3 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 440 to 220 (0.5x), bare |
| Demonicle (036-04) | The first 5 upgrades in the Royal Armory are 50% cheaper: the 6th and the 9th | 71.57 to 71.57 (1x), bare: 1 times, where the text says 0.5 | 71.57 to 35.78 (0.5x), bare |
| Crescent Bling (036-10) | All Sushi upgrades are 25% cheaper | 6 to 4.8 (0.8x), bare: 0.8 times, where the text says 0.75 | 6 to 4.5 (0.75x), bare |
| Pair (036-19) | The first 10 upgrades in the Royal Armory are an extra 30% cheaper | 71.57 to 71.57 (1x), bare: 1 times, where the text says 0.7 | 35.78 to 25.05 (0.7x), bare |
| Mongo (036-20) | All Summoning upgrades are 200% cheaper | 5 to 1.667 (0.3333x), bare: 0.333333 times, where the text says 0.01 | 5 to 0.05 (0.01x), bare |
| Emerald Rhinestone (038-07) | }% reduced incubation egg time | 909.3 to 860.6 (0.9465x), full: 0.946453 times, where the text says 0.552 | 7200 to 7200 (1x), bare |
| BARGAIN (041-27) | All Masterclass upgrades cost +50% less than before, level 5 | 1 to 0.6667 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 1 to 0.5 (0.5x), bare |
| Toasted Lunarite Dumplings (041-42) | Each Ore Muncher Rank reduces their Feed Cost by +$%, 50 ranks | 1 to 0.6667 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 1 to 0.5 (0.5x), bare |
| Taunting Mark (045-63) | -{% KO time (Taunting Mark, level 100) | 7200 to 4490 (0.6236x), bare: 0.623594 times, where the text says 0.396393 | 7200 to 1874 (0.2603x), bare |
| Gold Coupon (045-65) | If in Inventory, all Ninja Knowledge is {% cheaper (Gold Coupon, level 100) | 1.837 to 1.233 (0.6711x), bare: 0.671141 times, where the text says 0.51 | 1.06 to 0.5407 (0.51x), bare |
| Cheaper Bargain (046-44) | The cost of 'Way of Bargain' upgrade goes up }x slower, level 100 (2x slower is half the growth) | 0.13 to 0.1219 (0.9375x), bare: 0.9375 times, where the text says 0.5 | 0.13 to 0.065 (0.5x), bare |
| Cheaper Stealth (046-47) | The cost of 'Way of Stealth' upgrade goes up }x slower, level 100 (2x slower is half the growth) | 0.31 to 0.2906 (0.9375x), bare: 0.9375 times, where the text says 0.5 | 0.31 to 0.155 (0.5x), bare |
| Amber Hoard (054-30) | All Spelunking Shop upgrades are {% cheaper for every total Royal Statue LV you have | 0.0875 to 0.05833 (0.6667x), bare: 0.666667 times, where the text says 0.5 | 0.0875 to 0.04375 (0.5x), bare |
| Woah, That Was Fast! (054-61) | All attack talent cooldowns are {% lower | 0.9074 to 0.7473 (0.8235x), bare: 0.823513 times, where the text says 0.76383 | 0.9074 to 0.6931 (0.7638x), bare |
| +{% reduction in Atom Upgrade Costs, so you can upgrade Atoms more!! (058-19) | 20% reduction in Atom Upgrade Costs, level 4 (5% each) | 2.023e+10 to 1.58e+10 (0.7812x), bare: 0.78125 times, where the text says 0.8 | 2.023e+10 to 1.618e+10 (0.8x), bare |
| Glitterbug (060-62) | Giant Mobs are {% less likely to spawn. | 0.006667 to 0.003745 (0.5618x), bare: 0.561798 times, where the text says 0.22 | 0.006667 to 0.001467 (0.22x), bare |
| Cob Enjoyer (001-31) | +15% All Skill EXP | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.45 to 20.6 (1.007x), bare |
| Long Live Bagur (002-01) | +10% All Skill EXP | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.45 to 20.55 (1.005x), bare |
| Smokin' Stars (002-26) | +20% All Skill EXP | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.45 to 20.65 (1.01x), bare |
| Supernatural Gamer (002-34) | +10% All Skill EXP | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.45 to 20.55 (1.005x), bare |
| Carrotman (010-07) | +{ Base Efficiency for All Skills (Carrotman): Spelunking | 23.01 to 23.01 (1x), bare: adds nothing | 1363 to 2293 (1.683x), bare |
| Spring Splendor Card (013-26) | +14% All Skill EXP (Passive), card level 7 | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.45 to 20.55 (1.005x), bare |
| Whale (014-10) | 2x All Skill EXP gain | 19.81 to 19.81 (1x), bare: 1 times, where the text says 2 | 20.45 to 40.89 (2x), bare |
| Bloque (014-18) | +20% All Skill EXP | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.45 to 20.65 (1.01x), bare |
| CHIZOAR_SET (022-26) | +40% All Skill EXP Gain | 4.452e+07 to 4.452e+07 (1x), bare: does not rise | 19.77 to 20.17 (1.02x), bare |
| Skilley Skillet (029-59) | +{% Skill EXP for all skills | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.44 to 20.63 (1.009x), bare |
| Motherlode Trickledown (031-13) | +50% All Skill EXP gain, 5 Motherlode Layers | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.45 to 20.95 (1.024x), bare |
| Trench Trickledown (031-34) | +50% All Skill EXP gain, 5 Motherlode Layers | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.45 to 20.95 (1.024x), bare |
| Golden Ham (033-14) | Increases Skill EXP earned from all skills by [% | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 20.45 to 20.85 (1.02x), bare |
| Multitool Stamp (034-15) | +{ All Skill Efficiency (Multitool Stamp): Spelunking | 23.01 to 23.01 (1x), bare: adds nothing | 1363 to 1923 (1.411x), bare |
| Galvanic Processor (037-58) | +{ Base Efficiency for all skills (Galvanic Processor): Spelunking | 23.01 to 23.01 (1x), bare: adds nothing | 1363 to 1944 (1.427x), bare |
| Skillium Fancyson (038-68) | 4x higher EXP gain for all skills, except Research and W7 Skill 3 | 19.81 to 19.81 (1x), bare: 1 times, where the text says 4 | 20.45 to 81.78 (4x), bare |
| Myriad Crate (042-46) | +{% All Skills exp | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 19.87 to 20.7 (1.042x), bare |
| MINING 400 (044-06) | +10% ALL SKILL EXP | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 25.27 to 25.37 (1.004x), bare |
| MINING 1000 (044-08) | +25% ALL SKILL EXP | 4.707e+07 to 4.707e+07 (1x), bare: does not rise | 25.37 to 25.62 (1.01x), bare |
| Happy Dude (057-45) | +100% Exp Gain for all Skills, talent level 100 | 4.707e+07 to 4.707e+07 (1x), bare: adds nothing | 20.45 to 21.93 (1.072x), bare |
| Greatest Desire (025-43) | Desire a currency, making them worth }x more when collected: Moolah, level 60 | 1.304 to 2.608 (2x), bare: 2 times, where the text says 4 | 1.304 to 5.215 (4x), bare |
| Stackin' Monayy (025-57) | Moolah Stacks are worth }x more, level 100 | 92.2 to 130.4 (1.414x), bare: 1.41414 times, where the text says 2 | 6521 to 1.304e+04 (2x), bare |
| Grand Captain (001-51) | 20% Captain EXP for sailing | 0 to 3, bare: 3 more, where the text says 20 | 0 to 20, bare |
| ALL FOR KILL (002-64) | Attack Talents give +{% higher bonuses to Offline Gains | 0 to 25, bare: 25 more, where the text says 36.3636 | 0 to 36.36, bare |
| COOKIN ROADKILL (002-67) | Cranium Cooking lasts {% longer, level 1000 | 1 to 1.75 (1.75x), bare: 1.75 times, where the text says 2.1215 | 1 to 2.121 (2.121x), bare |
| Uber Gifts (011-19) | The passive bonus of your gifts is }x higher! | 1 to 5 (5x), bare: 5 times, where the text says 10.99 | 1 to 10.99 (10.99x), bare |
| Glowfish Card (012-57) | +21% Research EXP (Passive), card level 7 | 0 to 20, bare: 20 more, where the text says 21 | 0 to 21, bare |
| Gilded Efaunt Card (013-37) | +105 Star Talent Pts (Passive), card level 7 | 0 to 100, bare: 100 more, where the text says 105 | 0 to 105, bare |
| Domeo Magmus Card (013-39) | +10.5% Total Drop Rate (Passive), card level 7 | 0 to 10, bare: 10 more, where the text says 10.5 | 0 to 10.5, bare |
| Chizoar Card (013-42) | +56% Cog Build Spd (Passive), card level 7 | 0 to 50, bare: 50 more, where the text says 56 | 0 to 56, bare |
| Cool Bird (014-05) | 4x Coins from Mobs (Cool Bird) | 1 to 5 (5x), bare: 5 times, where the text says 6 | 1 to 6 (6x), bare |
| Mallay (014-09) | 1.30x Drop Rate (Mallay) | 23.04 to 29.95 (1.3x), bare: 1.3 times, where the text says 1.5 | 23.19 to 34.79 (1.5x), bare |
| Abomination Slayer XI (015-33) | +100% Tempest Minimum DMG, level 100 | 0.2 to 0.7 (3.5x), bare: 0.5 more, where the text says 1 | 0.2 to 1.2 (6x), bare |
| Abomination Slayer XIV (015-36) | +{% Multishot Chance in Tempest Mode | 0 to 800, bare: 800 more, where the text says 2000 | 0 to 2000, bare |
| Fire Weapon Drops (016-14) | +{% chance for Fire Tempest Weapons to be more powerful: level 240 to level 400 | 0.92 to 0.92 (1x), bare: adds nothing | 0.92 to 1 (1.087x), bare |
| Grass Weapon Drops (016-15) | +{% chance for Grass Tempest Weapons to be more powerful: level 240 to level 400 | 0.92 to 0.92 (1x), bare: adds nothing | 0.92 to 1 (1.087x), bare |
| Ice Weapon Drops (016-17) | +{% chance for Ice Tempest Weapons to be more powerful: level 240 to level 400 | 0.92 to 0.92 (1x), bare: adds nothing | 0.92 to 1 (1.087x), bare |
| Multishot (016-36) | +{% Multishot Chance in Tempest Mode | 0 to 800, bare: 800 more, where the text says 1000 | 0 to 1000, bare |
| Tempest Accuracy III (016-70) | +{% Multishot Chance in Tempest Mode | 0 to 800, bare: 800 more, where the text says 2000 | 0 to 2000, bare |
| Wind Weapon Drops (017-42) | +{% chance for Wind Tempest Weapons to be more powerful: level 240 to level 400 | 0.92 to 0.92 (1x), bare: adds nothing | 0.92 to 1 (1.087x), bare |
| Armadillo (019-61) | +3 base damage for every 10 Max HP you have | 0 to 45, bare: 45 more, where the text says 6924 | 0 to 7359, bare |
| Muscle Memory (020-07) | Each skilling action increases damage by +0.5% up to +50%: 200 actions | 0 to 100, bare: 100 more, where the text says 50 | 0 to 50, bare |
| +{ Critters (024-39) | +{ Critters | 0 to 20, bare: 20 more, where the text says 30.15 | 0 to 30.15, bare |
| MAESTRO (026-41) | +{% PRINTER SAMPLE SIZE (MAESTRO) | 0 to 5, bare: 5 more, where the text says 5.71028 | 0 to 5.71, bare |
| Ribbon Winning (029-09) | +{% chance for rare quality | 0.1 to 0.65 (6.5x), bare: 0.55 more, where the text says 0.75 | 0.1 to 0.85 (8.5x), bare |
| Craps (029-51) | +{% chance to get an AFK Reroll | 0 to 10.75, bare: 10.7526 more, where the text says 14 | 0 to 14, bare |
| RNG Oxidizing Layer (031-22) | the success chance for next time goes up by 1.25x. This happens every fail: ten fails | 1 to 3.5 (3.5x), bare: 3.5 times, where the text says 9.3132 | 1 to 9.313 (9.313x), bare |
| Ball Timer Stamp (034-55) | +{hr Arcade Ball claim max time | 0 to 10, bare: 10 more, where the text says 11.3208 | 0 to 11.32, bare |
| Grounded Motherboard (037-60) | +30% Move Speed if total is less than 170%: from 162.5% | 1.62 to 1.75 (1.08x), bare: 0.13 more, where the text says 0.3 | 1.62 to 1.92 (1.185x), bare |
| Slow Roast Wiz starts at { sec every wave (039-15) | Slow Roast Wiz starts at { sec every wave | 0 to 1.44e+04, bare: 14400 more, where the text says 18000 | 0 to 1.8e+04, bare |
| }x cheaper summoning upgrades per 50 upg LVs (039-30) | }x cheaper summoning upgrades per 50 upg LVs | 1 to 50 (50x), bare: 50 times, where the text says 61 | 1 to 61 (61x), bare |
| Crown Craze (040-23) | Boosts your odds of revealing Blue Crown backgrounds by }x | 0.06667 to 0.1 (1.5x), bare: 1.5 times, where the text says 2 | 0.06667 to 0.1333 (2x), bare |
| Arrowhead (044-68) | 2.50x higher chance to get rare chests! | 1 to 1.75 (1.75x), bare: 1.75 times, where the text says 2.5 | 1 to 2.5 (2.5x), bare |
| Ender Pearl (045-12) | +7% Research AFK gains rate, the last form | 0 to 6, bare: 6 more, where the text says 7 | 0 to 7, bare |
| +{% Rare Chest Chance (045-43) | +40% Rare Chest Chance | 1 to 1.2 (1.2x), bare: 1.2 times, where the text says 1.4 | 1 to 1.4 (1.4x), bare |
| Jeweled Cards (050-41) | {% chance to draw a Jeweled variant of any card | 0 to 0.15, bare: 0.15 more, where the text says 5.4 | 0 to 5.4, bare |
| Blood Marrow (056-60) | +{% Multiplicative Meal Cooking Spd per total LV of all Meals: 500 levels | 1.01 to 2.448 (2.423x), bare: 2.42349 times, where the text says 144.773 | 1 to 144.8 (144.8x), bare |
| Attacks On Simmer (057-12) | Attack moves boost your AFK gains +{% more | 0 to 25, bare: 25 more, where the text says 30 | 0 to 30, bare |
| Tiptoe Quickness (057-28) | +{% Movement Speed, if you're under 200% Speed: from 164% | 1.64 to 1.75 (1.067x), bare: 0.11 more, where the text says 0.16 | 1.64 to 1.8 (1.098x), bare |
| Best Bloomie (001-09) | 1.05x All Essence Gain | 1.05 to 1.1 (1.048x), bare: 1.04762 times, where the text says 1.05 | 1.05 to 1.103 (1.05x), bare |
| Broken Controller (001-23) | 1.05x Bit Gain in Gaming | 1.208e+26 to 1.265e+26 (1.048x), bare: 1.04762 times, where the text says 1.05 | 1.24e+26 to 1.302e+26 (1.05x), bare |
| Ceramic Sneaking (001-27) | 1.03x Jade Gain | 6.862e+77 to 7.046e+77 (1.027x), full: 1.02679 times, where the text says 1.03 | 7.039e+78 to 7.25e+78 (1.03x), full |
| Dungeon Wallop (001-38) | 4% Crit Chance Bonus for all characters outside of dungeon | 0 to 5, bare: 5 more, where the text says 4 | 0 to 4, bare |
| I LOVE These Mobs (001-59) | 10 Tab 3 Talent Pts | 0 to 8, bare: 8 more, where the text says 10 | 0 to 10, bare |
| I Like This Mob (001-60) | Mob Breedability multiplier goes up 1.20x faster | 52.75 to 55.76 (1.057x), bare: 1.05714 times, where the text says 1.2 | 52.75 to 63.29 (1.2x), bare |
| Lucky Harvest (002-02) | 1.05x Bit Gain in Gaming | 1.208e+26 to 1.265e+26 (1.048x), bare: 1.04762 times, where the text says 1.05 | 1.24e+26 to 1.302e+26 (1.05x), bare |
| Lucky Stealy (002-03) | 1.05x Jade Gain | 6.739e+77 to 7.046e+77 (1.045x), full: 1.04545 times, where the text says 1.05 | 6.905e+78 to 7.25e+78 (1.05x), full |
| Regalis My Beloved (002-16) | 1.01x larger Winners Bonuses from Summoning | 656 to 660.7 (1.007x), bare: 1.00704 times, where the text says 1.01 | 674.8 to 681.5 (1.01x), bare |
| Spectre Stars (002-28) | 1.01x larger Winners Bonuses from Summoning | 656 to 660.7 (1.007x), bare: 1.00704 times, where the text says 1.01 | 674.8 to 681.5 (1.01x), bare |
| Straw Hat Stacking (002-29) | 1.01x DMG Multiplier for all characters | 1.191 to 1.201 (1.008x), bare: 1.00839 times, where the text says 1.01 | 1.193 to 1.205 (1.01x), bare |
| This, is, Summoning! (002-40) | 1.05x All Essence Gain | 1.05 to 1.1 (1.048x), bare: 1.04762 times, where the text says 1.05 | 1.05 to 1.103 (1.05x), bare |
| Top Floor Sneaking (002-47) | 1.07x Jade Gain | 6.617e+77 to 7.046e+77 (1.065x), full: 1.06481 times, where the text says 1.07 | 6.776e+78 to 7.25e+78 (1.07x), full |
| W6 is Donezo (002-58) | 1.01x DMG Multiplier for all characters | 1.191 to 1.201 (1.008x), bare: 1.00839 times, where the text says 1.01 | 1.193 to 1.205 (1.01x), bare |
| BREWSTACHIO (002-65) | +{% Brew Speed. This a multiplicative bonus | 1.617 to 2.033 (1.258x), bare: 1.25773 times, where the text says 1.41667 | 1.617 to 2.29 (1.417x), bare |
| PROWESESSARY (003-54) | The Prowess Bonus for every skill is multiplied by {: with no other prowess there is none to multiply | -0.1 to 0.1415 (-1.415x), bare: changes by 0.241509, which the text does not say | 0 to 0, bare |
| DONUT DRINK (005-07) | +{% Chance to breed a new pet. Multiplicative | 6 to 6.663 (1.11x), bare: 1.1105 times, where the text says 1.663 | 6 to 9.978 (1.663x), bare |
| FUR REFRESHER (005-17) | +{% higher Shiny Critter chance. This is a multiplier | 3.376 to 4.643 (1.375x), full: 1.37536 times, where the text says 2.2672 | 1 to 1.24 (1.24x), bare |
| THUMB POW (005-63) | you'll get {% more Class EXP than you usually do | 50 to 63 (1.26x), bare: 1.26 times, where the text says 1.13 | 50 to 56.5 (1.13x), bare |
| PLUNGING SWORD (006-17) | Boosts base damage by +{ | 6.194e+04 to 6.221e+04 (1.004x), bare: 276.579 more, where the text says 10000 | 6.214e+04 to 7.214e+04 (1.161x), bare |
| Magnesium - Trap Compounder (008-32) | Every day, critters gained from traps increases by +{%: day 60, level 20 | 1.061e+07 to 1.061e+07 (1x), bare: 1 times, where the text says 13 | 1.599e+07 to 2.078e+08 (13x), bare |
| Nitrogen - Construction Trimmer (008-34) | Gold trimmed construction slots give +{% more build rate than before | 3 to 4.5 (1.5x), bare: 1.5 times, where the text says 2.5 | 3 to 7.5 (2.5x), bare |
| Arena rank 14: 2X MONSTER CASH (009-48) | 2X MONSTER CASH | 8.524e+05 to 8.642e+05 (1.014x), bare: 1.01379 times, where the text says 2 | 1.299e+06 to 2.598e+06 (2x), bare |
| Arena rank 15: 1.40X TOTAL DAMAGE (009-49) | 1.40X TOTAL DAMAGE | 1.2 to 1.6 (1.333x), bare: 1.33333 times, where the text says 1.4 | 1.2 to 1.68 (1.4x), bare |
| Arena rank 16: 1.25X GREY DNA FROM TRASHING (009-50) | 1.25X GREY DNA FROM TRASHING, four times over | 1 to 2 (2x), bare: 2 times, where the text says 2.44141 | 1 to 2.441 (2.441x), bare |
| Arena rank 19: 1.30X TOTAL SPELUNKING POW (009-53) | 1.30X TOTAL SPELUNKING POW | 2261 to 7.01e+04 (31x), bare: 31 times, where the text says 1.3 | 2279 to 2962 (1.3x), bare |
| Arena rank 2: 1.20X TOTAL DAMAGE (009-54) | 1.20X TOTAL DAMAGE | 241.3 to 241.5 (1.001x), full: 1.00083 times, where the text says 1.2 | 1 to 1.2 (1.2x), bare |
| Arena rank 21: 10X COOKING SPEED (009-56) | 10X COOKING SPEED, and 20X COOKING SPEED of a later rank | 7.536e+17 to 2.261e+19 (30x), bare: 30 times, where the text says 200 | 7.659e+17 to 1.532e+20 (200x), bare |
| Arena rank 22: 1.25X GREY DNA FROM TRASHING (009-57) | 1.25X GREY DNA FROM TRASHING | 1.25 to 1.5 (1.2x), bare: 1.2 times, where the text says 1.25 | 1.25 to 1.562 (1.25x), bare |
| Arena rank 24: 1.50X TOTAL SPELUNKING POW (009-59) | 1.50X TOTAL SPELUNKING POW | 7.01e+04 to 1.832e+05 (2.613x), bare: 2.6129 times, where the text says 1.5 | 2962 to 4444 (1.5x), bare |
| Arena rank 27: 1.25X GREY DNA FROM TRASHING (009-61) | 1.25X GREY DNA FROM TRASHING | 1.5 to 1.75 (1.167x), bare: 1.16667 times, where the text says 1.25 | 1.562 to 1.953 (1.25x), bare |
| Arena rank 28: 20X COOKING SPEED (009-62) | 20X COOKING SPEED | 7.536e+18 to 2.261e+19 (3x), bare: 3 times, where the text says 20 | 7.659e+18 to 1.532e+20 (20x), bare |
| Arena rank 29: 1.25X GREY DNA FROM TRASHING (009-63) | 1.25X GREY DNA FROM TRASHING | 1.75 to 2 (1.143x), bare: 1.14286 times, where the text says 1.25 | 1.953 to 2.441 (1.25x), bare |
| Arena rank 5: 1.5X MONSTER CASH (009-67) | 1.5X MONSTER CASH | 8.465e+05 to 8.524e+05 (1.007x), bare: 1.00695 times, where the text says 1.5 | 8.661e+05 to 1.299e+06 (1.5x), bare |
| Pastpresent Brood (010-36) | The 4th Breeding Multi, Pastpres, 1.75x bigger, level 5 | 2.728 to 3.95 (1.448x), bare: 1.44762 times, where the text says 1.75 | 2.728 to 4.775 (1.75x), bare |
| Fishermaster (010-46) | +15% Fishing Efficiency, now and forever. | 1.553e+09 to 1.68e+09 (1.081x), bare: 1.08136 times, where the text says 1.15 | 1.613e+09 to 1.855e+09 (1.15x), bare |
| Five Aces in the Deck (010-47) | Card drop rate boosted by 1.20x for all areas of the game. | 1.314 to 1.589 (1.209x), bare: 1.20932 times, where the text says 1.2 | 1.764 to 2.117 (1.2x), bare |
| Forge Cap Smuggling (010-48) | Boosts Forge Capacity by a smoking hot 1.30x | 2.654e+04 to 3.052e+04 (1.15x), bare: 1.15 times, where the text says 1.3 | 2.654e+04 to 3.45e+04 (1.3x), bare |
| Loot Table Tampering (010-54) | All items from Random Event Bosses are 1.20x more likely to drop than before. | 1.75 to 1.95 (1.114x), bare: 1.11429 times, where the text says 1.2 | 1.75 to 2.1 (1.2x), bare |
| Real Love (011-15) | All happiness gained for Bubba from all sources is now }x higher! | 36.24 to 40.24 (1.11x), full: 1.11038 times, where the text says 2 | 1 to 2 (2x), bare |
| Verminous (014-25) | 1.50x multiplier to Gold Food (Verminous) | 1.25 to 1.75 (1.4x), bare: 1.4 times, where the text says 1.5 | 1.25 to 1.875 (1.5x), bare |
| Glunko The Massive (014-46) | Glunko upgraded: 5x Total Damage, from 3x | 3 to 3 (1x), bare: 1 times, where the text says 1.66667 | 3 to 5 (1.667x), bare |
| Slime (014-47) | +25% Golden Balls earned in Arcade for Upgrades (Slime) | 3 to 4 (1.333x), bare: 1.33333 times, where the text says 1.25 | 3 to 3.75 (1.25x), bare |
| Pirate Deckhand (015-08) | Multiplies ALL Research Grid bonuses by 1.15x | 1.01 to 1.16 (1.149x), bare: 1.14851 times, where the text says 1.15 | 1.01 to 1.161 (1.15x), bare |
| Class Exp (020-68) | +{% Class Exp, and nothing about the skills' EXP, level 100 | 1801 to 1823 (1.012x), bare: changes by 22.5, which the text does not say | 1807 to 1807 (1x), bare |
| $% cheaper Farming Upgrades (021-06) | $% cheaper Farming Upgrades | 2.535e+30 to 1.056e+30 (0.4167x), bare: 0.416667 times, where the text says 0.44 | 2.535e+30 to 1.056e+30 (0.4167x), bare |
| DEMENTIA_SET (022-28) | +50% Critters gained (DEMENTIA_SET) | 1.015e+07 to 1.015e+07 (1x), bare: 1 times, where the text says 1.5 | 1.018e+07 to 1.527e+07 (1.5x), bare |
| EMPEROR_SET (022-31) | Ribbons give 1.20x more multi: what a rank 20 ribbon adds to 1x | 4 to 4.25 (1.062x), bare: 1.0625 times, where the text says 1.2 | 4 to 4.8 (1.2x), bare |
| SECRET_SET (022-40) | 1.25x Gold Food effect | 1.5 to 1.75 (1.167x), bare: 1.16667 times, where the text says 1.25 | 1.5 to 1.875 (1.25x), bare |
| Glass Dice (022-66) | +50% total Crystal Mob Spawn Chance | 0.001501 to 0.004001 (2.665x), bare: 2.66533 times, where the text says 1.5 | 0.001501 to 0.002252 (1.5x), bare |
| RANK BOOST (025-01) | Plots earn +{% more Rank XP when a crop is collected | 6.644e+07 to 1.701e+10 (256x), bare: 256 times, where the text says 16 | 6.644e+07 to 1.063e+09 (16x), bare |
| 1.25x Dungeon Credits and Flurbos gained (026-10) | 1.25x Dungeon Credits and Flurbos gained | 12.5 to 13.12 (1.05x), bare: 1.05 times, where the text says 1.25 | 12.5 to 15.62 (1.25x), bare |
| 1.20x Chance to find Sailing Artifacts (026-12) | 1.20x Chance to find Sailing Artifacts | 93.04 to 108.6 (1.167x), bare: 1.16667 times, where the text says 1.2 | 95.41 to 114.5 (1.2x), bare |
| +{% Spelunking EXP Gain (026-21) | +{% Spelunking EXP Gain | 5.67 to 8.17 (1.441x), bare: 1.44091 times, where the text says 3.5 | 38.4 to 134.4 (3.5x), bare |
| SHAMAN (026-44) | {x HIGHER BONUSES FROM GOLDEN FOODS (SHAMAN) | 2.523 to 3.435 (1.361x), bare: 1.36114 times, where the text says 1.72905 | 2.523 to 4.363 (1.729x), bare |
| Magenta (026-67) | }x extra King Tokens per hour | 1.316 to 1.636 (1.243x), bare: 1.24323 times, where the text says 1.32 | 1.316 to 1.737 (1.32x), bare |
| GOLDEN SPRINKLER (028-48) | a 30% chance to not use up its charge! Each additional purchase boosts this chance by 1.5x: the second | 0.3 to 0.43 (1.433x), bare: 1.43333 times, where the text says 1.5 | 0.3 to 0.45 (1.5x), bare |
| Flowin Stamp (034-03) | +{% Charge Rate per Hour, multiplier | 1.25 to 2.25 (1.8x), bare: 1.8 times, where the text says 2 | 1.25 to 2.5 (2x), bare |
| Optimal Optometry (035-14) | your Kaleidoscopes have a 1.06x larger boost to adjacent magnifiers! | 0.3 to 0.36 (1.2x), bare: 1.2 times, where the text says 1.06 | 0.3 to 0.318 (1.06x), bare |
| Poker Chip (037-66) | Your weapon gives 1.25x more Weapon Power, beside other bonuses of 100% | 2 to 2.25 (1.125x), bare: 1.125 times, where the text says 1.25 | 2 to 2.5 (1.25x), bare |
| Pure Opal Navette (038-12) | +10% higher effects from all active bonuses and jewels within the Mainframe | 0.5 to 0.5 (1x), bare: 1 times, where the text says 1.1 | 0.5 to 0.55 (1.1x), bare |
| COOKING 200 (044-61) | +10% COOKING EFFICIENCY | 8.089e+04 to 8.12e+04 (1.004x), bare: 1.00384 times, where the text says 1.1 | 8.264e+04 to 9.09e+04 (1.1x), bare |
| Gum Drop (048-65) | +15% to get a Time Candy | 0 to 20, bare: 20 more, where the text says 15 | 0 to 15, bare |
| Trapezoidburg (049-45) | +20% Critters/Trap | 1041 to 1043 (1.002x), bare: 1.00192 times, where the text says 1.2 | 1041 to 1250 (1.201x), bare |
| Merciless Units (050-47) | Increases the DMG of all summoned units in competition by a brand new multiplier of +{% | 3 to 3.8 (1.267x), bare: 1.26667 times, where the text says 1.8 | 3 to 5.4 (1.8x), bare |
| Unit Blood (051-05) | Increases the HP of all summoned units in competition by a brand new multiplier of +{% | 3.8 to 4.8 (1.263x), bare: 1.26316 times, where the text says 2 | 3.8 to 7.6 (2x), bare |
| <x Winner Bonuses (051-43) | <x Winner Bonuses: 50 points | 13.12 to 13.12 (1x), bare: 1 times, where the text says 1.5 | 13.12 to 19.69 (1.5x), bare |
| Fuel Capacity I (052-59) | +{ max Fuel Capacity | 200 to 300 (1.5x), bare: 100 more, where the text says 50 | 200 to 250 (1.25x), bare |
| Fuel Capacity II (052-60) | +{ max Fuel Capacity (without the text's own x bonus) | 200 to 600 (3x), bare: 400 more, where the text says 200 | 200 to 400 (2x), bare |
| Fuel Capacity III (052-61) | +{ max Fuel Capacity (without the text's own x bonus) | 200 to 3200 (16x), bare: 3000 more, where the text says 1500 | 200 to 1700 (8.5x), bare |
| Fuel Capacity IV (052-62) | +{ max Fuel Capacity (without the text's own x bonus) | 200 to 2.02e+04 (101x), bare: 20000 more, where the text says 10000 | 200 to 1.02e+04 (51x), bare |
| Fuel Capacity V (052-63) | +{ max Fuel Capacity (without the text's own x bonus) | 200 to 1.002e+05 (501x), bare: 100000 more, where the text says 50000 | 200 to 5.02e+04 (251x), bare |
| Blind Adrenaline (053-26) | +}% Damage (Blind Adrenaline) | 1364 to 1401 (1.027x), bare: 37.3737 more, where the text says 14.9495 | 1364 to 1379 (1.011x), bare |
| Spelunking Specialty (054-31) | +{% Max Stamina | 3234 to 3291 (1.018x), bare: 1.01763 times, where the text says 1.57143 | 3234 to 5082 (1.571x), bare |
| Smart Efficiency (055-59) | Increases the total efficiency of all specialized skills by {% | 0 to 1.015e+04, full: 10145.6 more, where the text says 1014.56 | 0 to 368.5, bare |
| Cardiovascular! (057-16) | +{% additional card drop chance. It's multiplicative | 1.483 to 1.589 (1.072x), bare: 1.07151 times, where the text says 1.375 | 1.539 to 2.117 (1.375x), bare |
| Mega Crit (057-27) | can Mega Crit for +}% more dmg (200% is there without it) | 6 to 6 (1x), bare: 0 more, where the text says 2 | 11.44 to 13.44 (1.175x), bare |
| Active Learning (059-30) | }x more Class EXP gained from defeating monsters | 1.353 to 3.353 (2.478x), bare: 2.47823 times, where the text says 3 | 1.353 to 4.059 (3x), bare |
| Vial Overtune (060-43) | All vials give }x higher bonuses. | 184.1 to 207.5 (1.127x), full: 1.12712 times, where the text says 1.3 | 39 to 50.7 (1.3x), bare |
| Weapon Craft (060-44) | All crafted weapons give +{% more damage. | 0 to 20, bare: 20 more, where the text says 50 | 0 to 50, bare |
| Too Cute To Live (002-45) | 5% Total Multikill on all monsters | 0 to 1, bare: 1 more, where the text says 5 | 0 to 5, bare |
| MAGE IS BEST (003-07) | All purple passive bonuses give {x more to mages: Tachyon Bubble | 88.67 to 88.67 (1x), bare: 1 times, where the text says 4.96533 | 88.67 to 440.3 (4.965x), bare |
| SEVERAPURPLE (003-17) | The following purple bubbles give {x higher bonus: the 5th | 62.5 to 62.5 (1x), bare: 1 times, where the text says 4.41969 | 62.5 to 276.2 (4.42x), bare |
| WARRIORS RULE (004-20) | All orange passive bubbles give {x more to warriors: Royal Riches | 14.29 to 14.29 (1x), bare: 1 times, where the text says 4.96533 | 14.29 to 70.93 (4.965x), bare |
| ARCHER OR BUST (004-24) | All green passive bonuses give {x more to archers: Dust Bubble | 33.33 to 33.33 (1x), bare: 1 times, where the text says 4.96533 | 33.33 to 165.5 (4.965x), bare |
| Parchment of Enchantment (007-61) | Verminous Rats now have a 1 in 1000 chance to drop Parchments: none before | 0.001 to 0.001 (1x), bare: 0 more, where the text says 0.001 | 0 to 0.001, bare |
| Royal Marble (008-01) | Mobs have a 1 in $ chance to drop Marble: the odds of the map one stands on | 909.1 to 909.1 (1x), bare: 1 times, where the text says 11.8 | 909.1 to 1.073e+04 (11.8x), bare |
| No Upgrade Selected (010-33) | upgrading this 'nothing' bonus actually boosts breeding exp gain 1% per LV, level 100 | 27.93 to 29.93 (1.072x), bare: 2 more, where the text says 1 | 46 to 47 (1.022x), bare |
| Rarity of the Egg (010-37) | }x Chance to increase the rarity of another egg, level 10, an egg of rarity 1 | 0.0841 to 0.4046 (4.811x), bare: 4.81094 times, where the text says 3.5 | 0.0841 to 0.2944 (3.5x), bare |
| Insider Trading (010-52) | All stamps cost 5% less coins to upgrade. | 1 to 0.92 (0.92x), bare: 0.92 times, where the text says 0.95 | 1 to 0.95 (0.95x), bare |
| 2X Smoke (010-66) | You now get double Smoked Meat when curing! At most two portions, level 999 | 1 to 20.98 (20.98x), bare: 19.98 more, where the text says 1 | 1 to 2 (2x), bare |
| Litterfish Card (012-62) | +35% Spelunk Amber (Passive), card level 7 | 1 to 2.05 (2.05x), bare: 2.05 times, where the text says 1.35 | 1 to 1.35 (1.35x), bare |
| Mr Pig (014-04) | Mr Pig upgraded still gives Storage Quickref Usage | 1 to 0 (0x), bare: changes by -1, which the text does not say | 1 to 1 (1x), bare |
| Rift Spooker (014-41) | Rift Spooker upgraded: 7 PTS for Cooking Mastery | 479 to 487 (1.017x), bare: 8 more, where the text says 7 | 479 to 486 (1.015x), bare |
| Rift Jocund (014-42) | 2x Kills for Opening Portals and Deathnote (Rift Jocund) | 1 to 2.5 (2.5x), bare: 2.5 times, where the text says 3 | 1 to 3 (3x), bare |
| Samurai Guardian (014-68) | Samurai Guardian upgraded: 4x Villager EXP | 1 to 3.68 (3.68x), bare: 3.68 times, where the text says 4 | 1 to 4 (4x), bare |
| Dreadnaught Captain (015-09) | Glimbo's Swap Meet's prices are 15.00x cheaper (Dreadnaught Captain, upgraded) | 4.488e+06 to 8.977e+05 (0.2x), bare: 0.2 times, where the text says 0.0666 | 4.488e+06 to 2.989e+05 (0.0666x), bare |
| Whallamus (015-21) | 15x Class EXP (Whallamus, upgraded) | 1 to 14.5 (14.5x), bare: 14.5 times, where the text says 15 | 1 to 15 (15x), bare |
| Profoun-tain (018-62) | Each level gives 1.25x all coins value: four levels, 2.44x | 1 to 2 (2x), bare: 2 times, where the text says 2.44141 | 1 to 2.441 (2.441x), bare |
| PRODUCT DOUBLER (024-70) | +{% chance for crops to be worth 2x when collected: at most 2x, level 500 | 1 to 16 (16x), bare: 16 times, where the text says 2 | 1 to 2 (2x), bare |
| +{% Resources from Caverns (026-24) | +{% Resources from Caverns: The Fountain | 1.7 to 1.7 (1x), bare: 1 times, where the text says 3.04158 | 1.7 to 5.171 (3.042x), bare |
| Autumn Squirrel (027-13) | +{% acorns found | 50.12 to 229.8 (4.586x), bare: 4.58594 times, where the text says 6 | 50.12 to 300.7 (6x), bare |
| Dirty Shovel (027-19) | +{% big nugget luck, level 1 to level 100 | 2.355 to 297.2 (126.2x), bare: 126.2 times, where the text says 2.2396 | 2.378 to 5.326 (2.24x), bare |
| Classy Discoveries (027-49) | 1.01x Class EXP per Spelunk Discovery | 0 to 11.29, bare: 11.2889 more, where the text says 2.26127 | 0 to 2.261, bare |
| Coin Supercharger (029-50) | +{% Cash for each world you've reached: standing in the first world, seven reached | 7 to 1 (0.1429x), bare: changes by -6, which the text does not say | 7 to 7 (1x), bare |
| Cavern Resource Stamp (034-47) | +{% more Resources from all Caverns: The Fountain | 1.7 to 1.7 (1x), bare: 1 times, where the text says 1.66667 | 1.7 to 2.833 (1.667x), bare |
| Shrine World Tour (037-42) | A shrine placed within town acts in EVERY map of that world: this one stands on another monster map | 0 to 50.7, bare: changes by 50.7, which the text does not say | 0 to 0, bare |
| Spelunker Obol (037-45) | 1.50x higher effects from all active Jewels: the Pure Opal Navette | 10 to 10 (1x), bare: 1 times, where the text says 1.5 | 10 to 15 (1.5x), bare |
| Grounded Processor (037-62) | +60% Drop Rate if total is less than 5.00x: from 4.75x | 4.75 to 5 (1.053x), bare: 0.25 more, where the text says 0.6 | 4.75 to 5.35 (1.126x), bare |
| Amethyst Rhinestone (038-01) | Meal cooking is 1.5x faster, applied TWICE if all 3 purple jewels are active | 1.5 to 3 (2x), bare: 2 times, where the text says 1.5 | 1.5 to 2.25 (1.5x), bare |
| Sapphire Rhinestone (038-23) | Construction slot 1 has }x building Speed: 4.5x with Spelunker Obol | 3 to 3 (1x), bare: 1 times, where the text says 1.5 | 3 to 4.5 (1.5x), bare |
| Multiplies your chance to get Double Snail Mail each day by }x (039-45) | Multiplies your chance to get Double Snail Mail each day by }x: a day with no double | 5 to 14 (2.8x), bare: changes by 9, which the text does not say | 5 to 5 (1x), bare |
| Multiplies Class EXP gain by }x (039-52) | Multiplies Class EXP gain by }x | 69.06 to 69.06 (1x), bare: 1 times, where the text says 2.725 | 69.48 to 189.3 (2.725x), bare |
| WORSHIP 200 (044-58) | +10% WORSHIP EFFICIENCY | 0 to 0, bare: 0 more, where the text says 10 | 0 to 10, bare |
| Charming Symbols (046-43) | }x chance to find rarer symbols! | 1 to 1.667 (1.667x), bare: 1.66667 times, where the text says 2 | 1 to 2 (2x), bare |
| Kelp Primeval (047-07) | }x Total Spelunking POW, chapter level 100 | 2261 to 2261 (1x), bare: 1 times, where the text says 1.27778 | 2279 to 2912 (1.278x), bare |
| Amber Mitosis (047-44) | Objects now have a {% chance to drop DOUBLE amber: 1% at level 1, 40% at level 40 | 0.06 to 0.45 (7.5x), bare: 7.5 times, where the text says 40 | 0.01 to 0.4 (40x), bare |
| Doublethink Memory (047-58) | There's a {% chance to get TWO elixir usages | 1 to 1 (1x), bare: 0 more, where the text says 0.6 | 1 to 1.6 (1.6x), bare |
| Luck of the Draw (050-42) | All special units are >x more likely to be drawn: the one of upgrade 71 | 0.06 to 0.06 (1x), bare: 1 times, where the text says 1.2 | 0.06 to 0.072 (1.2x), bare |
| Curse Of Mr Looty Booty (054-37) | -}% Total Damage (Curse Of Mr Looty Booty) | 1 to 0.5011 (0.5011x), bare: 0.501149 times, where the text says 0.144828 | 1 to 0.1448 (0.1448x), bare |
| Get 1 Anvil Production Point, and also gain +{ extra pts every 10 Smithing Lvs (054-55) | Get 1 Anvil Production Point, talent level 100 | 143 to 243 (1.699x), bare: 100 more, where the text says 1 | 143 to 144 (1.007x), bare |
| Some Commandments (055-43) | }% faster Whale cooldown, level 200 | 1e+06 to 2.813e+05 (0.2813x), bare: 0.281299 times, where the text says 0.546784 | 1e+06 to 5.468e+05 (0.5468x), bare |
| Generational Gemstones (055-55) | boosts all gemstone bonuses by {x | 153 to 153 (1x), bare: 1 times, where the text says 2.35766 | 153 to 360.7 (2.358x), bare |
| Active Afk'Er (055-64) | AFK Gains Rate for all Specialized Skills is increased by {% | 2.665 to 2.665 (1x), bare: adds nothing | 2.677 to 2.836 (1.06x), bare |
| Primo Prisma (056-66) | Arcane mobs have a {x higher chance of dropping Prisma bubbles (sixth world) | 1 to 24.54 (24.54x), bare: 24.5366 times, where the text says 3.23116 | 1 to 3.231 (3.231x), bare |
| +{% EXP Gain for the lowest leveled character in your family. (058-01) | +48% EXP Gain for the lowest leveled character in your family, level 12 (4% each) | 0 to 36, bare: 36 more, where the text says 48 | 0 to 48, bare |
| +{% EXP for Sailing, Divinity, and Gaming skills. Experience POINTS!!! (058-18) | +25% EXP for Sailing, Divinity, and Gaming skills, level 5 (5% each) | 0 to 50, bare: 50 more, where the text says 25 | 0 to 25, bare |
| +{% Palette Luck (059-25) | +{% Palette Luck, the epilogue's sixth bonus | 10.23 to 10.23 (1x), bare: adds nothing | 10.23 to 15.25 (1.491x), bare |
| Major Discount (060-05) | All upgrades in the Vault are $% cheaper | 6e+04 to 6e+04 (1x), bare: 1 times, where the text says 0.238095 | 450 to 107.1 (0.2381x), bare |
| Shiny Snitch (060-69) | Shiny Critters drop in bundles of { instead of 1. | 1 to 119 (119x), bare: 119 times, where the text says 118 | 1 to 118 (118x), bare |
| Arena rank 25: 35% RESEARCH EXP GAINS (X-25) | 35% RESEARCH EXP GAINS | 7.215 to 7.215 (1x), bare: does not rise | 112.6 to 137.6 (1.222x), bare |

## Confirmed; the text is to change (6)

| Finding | Text of the case | Now | With the fix |
| --- | --- | --- | --- |
| Revival of the Undead Battalion (042-69) | Boats at LV 400+ find 3x more Treasure, are 3x faster, and have 3x Artifact Find Chance: nothing about Captain EXP | 3.838 to 11.51 (3x), bare: changes by 7.6755, which the text does not say | 3.838 to 11.51 (3x), bare |
| Coralcave Crab Card (012-49) | +7% Gallery Bonus (Passive), and nothing about Research EXP | 4.966 to 5.154 (1.038x), bare: changes by 0.187415, which the text does not say | 94.72 to 98.29 (1.038x), bare |
| Stone Drops II (016-62) | +{% drop chance for Tempest Rings that give element damage, level 100 | 0.1 to 0.1 (1x), bare: 1 times, where the text says 4 | 0.1 to 0.1 (1x), bare |
| Mana Is Life (056-13) | {% dmg taken is dealt to MP. Also, +}% Multikill per Damage Tier: the mana regenerated | 1 to 1.239 (1.239x), bare: changes by 0.23871, which the text does not say | 1 to 1.239 (1.239x), bare |
| PETTING THE RIFT (003-53) | +{% Shiny Mob Chance for every new Rift level you reach: the chance of a new pet | 1 to 6 (6x), bare: changes by 5, which the text does not say | 1 to 6 (6x), bare |
| Permanently boosts something... Current bonus is {x (037-32) | Permanently boosts something... Current bonus is {x, 1000 purchases | 1.042e+13 to 1.042e+13 (1x), bare: adds nothing | 1.462e+13 to 1.462e+13 (1x), bare |

## Not a fault: the game does what the text says (1)

| Finding | Text of the case | Now | With the fix |
| --- | --- | --- | --- |
| Trading Rank (008-18) | Each Trading Rank of an Outpost gives +1 PTS: every 5 ranks at level 6 | 239 to 286 (1.197x), bare | 239 to 286 (1.197x), bare |
