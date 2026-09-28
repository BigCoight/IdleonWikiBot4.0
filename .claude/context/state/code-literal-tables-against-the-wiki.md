# The code-literal repositories against the wiki's hand-kept tables

Each table the W6 inventory (`wiki-tables.json`, measured 2026-09-28 on 1.22)
lists for a code-literal family, read from the inventory's own copy of the
article and compared row by row with the repository. The wiki's rows are the
page's wikitext; the game's are the repository's on the build named. A row is
**equal**, **equal but for wording** (the numbers match and the text is the
wiki's own phrasing, capitals or markup), or **differs**; every row that is not
equal is listed.

The comparison scripts are read-only and not part of the bot; the counts below
are theirs.

## Totals

| Family | Repository | Wiki rows compared | Equal | Wording only | Differ |
| --- | --- | ---: | ---: | ---: | ---: |
| Anvil points | `AnvilPointCostRepo` | 26 | 26 | 0 | 0 |
| Skill mastery (skill pages, the Rift, Construction) | `SkillMasteryRepo`, `ConstructMasteryRepo` | 287 | 261 | 11 | 15 |
| Sneak Mastery ranks (Sneaking page) | `SneakMasteryRepo` | 8 | 8 | 0 | 0 |
| Boss dialogue | `DialogueLineRepo` | 83 | 80 | 2 | 1 |
| Coral Reef unlock levels | `NinjaUpgradeRepo.coral_level_required` | 12 | 11 | 1 | 0 |
| Card packs, boss cards per pack | `CardPackRepo` | 76 cells | 64 | 0 | 12 |
| Card packs, sets per pack | `CardPackRepo` | 9 rows | see below | | |
| Dungeon card pack | `CardPackRepo` | 24 | 11 | 0 | 13 |
| Minigame odds, the edition's own table | `EventMinigamePrizeRepo` | 24 | 24 | 0 | 0 |
| Minigame odds, older editions' tables | `EventMinigamePrizeRepo` | 18 | 0 | 0 | 18 (no archived build) |
| Event box loot | `EventBoxRepo` | 188 items in 8 tables | 105 | 0 | 83, listed below |
| Event shop, per edition | `EventShopRepo`, `EventShopLineupRepo` | 68 | 64 | 0 | 4 |
| Event shop, every upgrade | `EventShopRepo` | 45 | 38 | 0 | 7 |
| Idle Skilling Crossover | `CrossoverRewardRepo` | 10 | 10 | 0 | 0 |

## Anvil points

All 26 steps equal on 1.22: the points range (`bought_from + 1` to
`bought_below`, 700 for the last) and the monster drop's name. The wiki's
*Quantity* column is a total the code computes from the price rule; the
repository does not carry it.

## Skill mastery

The game offers skills 0 to 18 at the Rift (`Math.min(18, …)` on the selection).
Every difference:

| Page | Line | Wiki | Game (1.22) |
| --- | --- | --- | --- |
| Smithing | 200 | +10% Forge Ore Capacity | +25% FORGE ORE CAPACITY (the Rift page agrees with the game) |
| Research (page table) | all 7 | +25% Research EXP gain, … | no line: Research is none of the skills the Rift offers in 1.22 |
| The Rift | Research, all 7 | +25% Research Exp Gain, … | the same: no such skill at the Rift |

Wording only: Construct Mastery 250, 750, 1000, 1250 (`Dmg per 10 total lvl`
against `DMG PER 10 TOT LV`; `+100 Max lv for talent library` against `… IN
CONSTRUCTION`), Alchemy 200 (`Capacity` against `CAP`), Construction 200
(`Level Up Rate` against `LV UP RATE`), Spelunking 150 (`Exp Gain` against `EXP`)
and 1000 (`1.5x` against `1.50X`), on the skill pages and the Rift page alike.

The Sneaking page's table headed *Skill Mastery* is the Sneak Mastery ranks
(`RANDOlist[101]`, `SneakMasteryRepo`): all 8 equal to the skill half of each
line (before `{`); the page does not show the account half.

## Boss dialogue

80 of 83 lines equal to a line in the code. Every other:

| Page | Wiki | Game |
| --- | --- | --- |
| Massive Troll | Ew, the noob is back. Haha just kidding you're still a cutie. | `Ew,_the_noob_is_back_\|_@_Haha_…`: the same line, split by the dialogue box's break mark |
| Massive Troll | … I dropped 351 new players off at world 1. | the same line, ending `world_1_#` |
| Massive Troll | … Ya got **25** seconds... | … Ya got **35** seconds... |

## Coral Reef unlock levels

All 12 levels name the same upgrade; level 11 is spelt *True Batteering* on the
wiki and `True_Battering` in the game.

## Card packs

Read on 1.22 for a new account (no card levelled, no account value set), each
pass evaluated with its own pass number.

**Boss cards, as a share of the pack's boss roll** (the Gem Shop's second
table). Equal where the wiki's figure is the game's rounded; every other cell:

| Card | Pack | Wiki | Game |
| --- | --- | ---: | ---: |
| Amarok | Newbie | 25% | 26.0% |
| Radiant Amarok | Newbie | 10%* | 9.0% |
| Baba Yaga | Ancient | 15% | 15.79% |
| Dr Defecaus | Ancient | 22% | 23.16% |
| Amarok | Ancient | 19% | 20.0% |
| Efaunt | Ancient | 8.67% | 9.82% |
| Gilded Efaunt | Ancient | 5%* | 4.21% |
| Chaotic Efaunt | Eternal | 19% | 12.12% |
| Dilapidated Slush | Eternal | Not Available | 7.07% |
| Chaotic Chizoar | Eternal | 6% | 7.07% |
| Chaotic Troll | Galaxy | 12.86% | 7.14% |
| Blitzkrieg Troll | Galaxy | ? | 5.71% (with Chaotic Troll, 12.85%: the wiki's figure is the two together) |

**Sets per pack** (the first table), a normal pass:

| Pack | Set | Wiki | Game |
| --- | --- | ---: | ---: |
| Newbie | Blunder Hills | 55% | 56.05% |
| Newbie | Easy Resource | 37% (3% Fire Forge) | 38.95% (Fire Forge 3.8%) |
| Newbie | Boss | 5% | 5.0% |
| Ancient | Yum-Yum Desert | 29%* | 35.67% |
| Ancient | Medium Resource | 50% | 51.33% |
| Ancient | Boss | 13% | 12.35% |
| Eternal | Frostbite Tundra | 52% | 54.9% |
| Eternal | Hard Resource | 32% | 29.7% |
| Eternal | Boss | 10% (1 guaranteed) | 9.8%; the last pass is a boss card at 98.02% |

The Galaxy pack's column is empty on the wiki; the game's normal pass is
Hyperion Nebula 67.5%, Hard Resource 19.8%, Medium Resource 2.7%, Boss 10%, and
the last pass a boss card.

**Dungeon card pack.** The dungeon cards on passes 1 and 2: equal for 9 of 12;
Chromatium Frog 8% (game 7%), Target 9% (8%), Beefie 9% (8%), and the game's
Eldritch Croaker 3% is not on the wiki. The roll table: passes 1 and 2 are 100%
dungeon cards in both; pass 3 is 27% dungeon card and 73% boss card on the wiki,
and 57% and 43% in the game (`57<c.randomInt(1,100)&&2==s` rolls the boss card).
The boss cards, as a share of the boss roll and of the pass:

| Card | Wiki odds | Wiki overall | Game, of the boss roll | Game, of the pass |
| --- | ---: | ---: | ---: | ---: |
| Grandfrogger | 20.01% | 14.6% | 17.05% | 7.33% |
| Rotting Grandfrogger | 13.8% | 10.07% | 12.07% | 5.19% |
| Forlorn Grandfrogger | 6.9% | 5.04% | 8.51% | 3.66% |
| Vengeful Grandfrogger | not on the wiki | | 6.40% | 2.75% |
| Snakenhotep | 15.18% | 11.08% | 12.07% | 5.19% |
| Enraged Snakenhotep | 8.28% | 6.04% | 9.23% | 3.97% |
| Inevitable Snakenhotep | 4.83% | 3.53% | 5.67% | 2.44% |
| Glaciaxus | 13.64% | 9.95% | 12.77% | 5.49% |
| Golden Glaciaxus | 9.92% | 7.24% | 9.28% | 3.99% |
| Caustic Glaciaxus | 7.44% | 5.43% | 6.95% | 2.99% |

The boss card's draw (`DummyNumber = c.randomInt(1,100)`) is followed by a
second roll (`71<c.randomInt(1,100)`) before its thresholds; the roll reader
takes the thresholds under either arm of such a roll as the draw's.

## Events

Each wiki table is matched to the archived edition build whose repository
agrees with the most rows (the builds are 1.00, 1.02, 1.04c, 1.07, 1.09a,
1.14a, 1.19b, 1.22).

**Minigame odds.** The four tables of an edition in the archive are equal, 6 of
6 each: Anniversary 2026 (1.14a), Giftmas 2025 (1.04c), Goldrush 2026 (1.09a),
Valenslimes Day 2026 (1.07). The three older tables (Anniversary 2025, Giftmas
2024, Valenslimes Day 2025, under *Dig Locations*) match no archived build: no
build in the archive shows those editions' odds (W3 part 1, §3).

**Box loot**, for an account that has opened one box (the milestone prizes at
the 500th, 700th and 800th box are conditions on `OptionsListAccount[25]`, and
hold later). A family the code rolls as one (golden foods, pearls, event cards)
is compared member by member at an even split; an item the wiki lists once per
quantity is compared as the sum.

| Table | Box (build) | Items | Equal | Every other item: wiki / game |
| --- | --- | ---: | ---: | --- |
| Giftmas | Giftmas Gift `Quest113` (1.04c) | 21 | 19 | Nightshade and Snowflake Nametag 0.1% each: in the code (items 11, 14), the wiki's names resolve to other ids; the code's Frostyman Nametag is not on the wiki |
| Giftmas, Dig Locations | Giftmas Present `Quest92` (1.00) | 31 | 20 | Gem 20% / 19%; Golden Ham 3.96% / not in the box; Snowflake Nametag 0.2% / not in the box; 8 rows written with underscores or `(Event)` that name no item (Giftybread Man, Chogg Nog, Candy Canes, Critter Numnums, two upgrade stones, Mystery Upgrade Stone IV, Ghost Card); the code's Frostyman Nametag, event food and three stones are not on the wiki |
| Giftmas, Dig Locations; Summer Break (two) | Golden Gift `Quest91` (1.00) | 16 | 2 | Event Point 65% / 64.65%; 24 HR Time Candy 2% / 8.08%; Cosmic Time Candy 5% / 15.15%; 12 HR Time Candy, six rings, three nametags, Apple Launch Hat: not in the box in any archived build; the code's 72 HR Time Candy is not on the wiki |
| Summer Break | Summer Cooler `Quest49` (1.00) | 34 | 27 | Aqua, Stained, Shiny Pearl 3.37% / 4.04% each; Black and Holy Pearl 1.01% / not in the box; Golden Oyster 2% / 1.01%; Summer Shovel Nametag 0.1% / not in the box |
| Summer Break (second cooler table) | Summer Cooler `Quest49` (1.00) | 30 | 12 | rounded chances (Gem 20% / 19.19%, Golden Cake 10% / 10.10%, 1 HR Time Candy 15% / 15.15%); Summer Shell, Hat Premiumifier, Yellow Beanie 1%, 2%, 1% / 0.10%, 0.20%, 0.10%; the three stones 2% each / 3.03%, 2.53%, 1.01%; pearls as above; Silver Pocketwatch, Star Talent Reset Potion, Dairy Dunk, Summer Shovel Nametag: not in the box |
| Valenslimes Day, Dig Locations | Choco Box `Quest40` (1.00) | 24 | 21 | Chocco Box Card 2.97% / 3.96%; Loveulyte Card 3.96% / 1.98% (the two are swapped); *Valentslime Card* names no item |

The second cooler table and the Golden Gift tables are editions older than the
archive where their rows are not in any build; W3 part 2 decides how an edition
the archive does not hold is kept.

**Event shop.** Each edition's table equals the edition's lineup and prices,
except: Valenslimes Day 2026 Higgs Boson 200 (game 150 in 1.07); Summer Break
2024's Stamp Stack 20 and Bubble Broth 15 (30 and 20 in every archived build);
a *More Storage* upgrade, 10, that no build's `NinjaInfo[39]` names. The page
listing every upgrade gives the older price where the price changed (Storage
Vault 32, Ribbon Connoisseur 35, Smiley Statue 30; the page notes the new one),
and Higgs Boson 200 against 150.

**Idle Skilling Crossover.** All 10 tiers equal: each tier's reward names the
items the tier drops.

**Not compared.** The Daily Dig's day-by-day tables (the treasure's date, map
and prize are the server's, not a build's); the event quest tables
(`NpcRepo`); the dig kinds (`DailyDigRepo`), which no table lists as such.
