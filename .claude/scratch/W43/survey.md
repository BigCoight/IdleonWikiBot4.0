# W43 survey: every note on the wiki, classified

Read-only, measured 2026-10-12 on the live wiki (api.php) and the 1.22 bundle.

## Counts

- 68 `Data:` notes pages; 140 pages holding note calls (73 NPC articles, 48 quest articles).
- 2,480 note calls: TableNote 1,891, QuestNote 119, TalentNote 121, TasksNote 112, TomeNote 110,
  NPCNote 73, CompanionNote 51, one each GemShopNote, SpelunkingNote, EnemyNote; plus CavernsNote 54,
  SkillMasteryNote 8, SailingNote 2. 3,480 filled named arguments.
- Written sources (`ItemWrittenSourceStore`): 157 calls on 133 item pages.
- Notes in article calls: 14 flagged over 2918 articles of 88 GameTable modules; the notes among them are 10, all Caverns: 6 `noteN=`, 4 `{{Tooltip}}` in `headN=`.
- Bonus lists' notes family: 244 rows (Skilling Bonus 213, Drop Rate 23, 3D Printer 5, Crystal Monster 2, Coins 1),
  plus Coral Reef's Daily Coral list, 3 rows.
- Card titles from a note (GameTable takes the first plain column): Bonus Ballot (`type`), Breeding
  territories, Gallery grades (note first); Classes masters to check; and every table whose `name` is a
  note (Farming crops, Cooking plates, Arcade, Minigames, Worship ranks).

Classes: **G** game fact, code located; **G?** game fact, code to locate; **L** game text with the wiki's
links; **W** the wiki's own; **R** free-text remarks (read per note); **B** bonus-list row; **O** another
task's.

| Class | Values |
|---|---|
| W | 1449 |
| B | 711 |
| R | 633 |
| G? | 459 |
| L | 116 |
| O | 67 |
| G | 45 |

## By page

| Page | B | G | G? | L | O | R | W |
|---|---|---|---|---|---|---|---|
| Skilling Bonus | 639 |  |  |  |  |  |  |
| Worlds |  |  |  |  |  |  | 379 |
| Farming |  |  |  |  |  | 1 | 330 |
| (articles) |  |  | 2 |  |  | 191 |  |
| Cooking |  |  |  | 9 |  |  | 160 |
| Area |  |  |  |  |  |  | 155 |
| Star Signs |  |  |  |  |  | 18 | 130 |
| Talent |  |  | 45 |  |  | 96 | 1 |
| Tome |  |  |  | 94 |  | 44 |  |
| Caverns |  | 4 | 44 |  | 33 | 30 | 1 |
| Tasks |  |  |  |  |  | 112 |  |
| Companion |  |  | 98 |  |  | 1 | 1 |
| Dungeon |  |  | 79 |  |  | 16 | 2 |
| Dungeon Items |  |  | 80 |  |  |  |  |
| Breeding |  |  | 4 |  |  |  | 45 |
| Guilds |  |  | 20 | 13 |  | 15 | 1 |
| Drop Rate | 39 |  |  |  |  |  |  |
| Killroy |  | 4 | 8 |  |  | 8 | 18 |
| Tome Bonus |  |  | 21 |  |  |  | 15 |
| Bonus Ballot |  |  |  |  | 34 |  |  |
| Worship |  |  |  |  |  | 4 | 29 |
| Skilling |  |  | 3 |  |  |  | 29 |
| Upgrade Vault |  |  |  |  |  | 29 | 1 |
| Alchemy |  |  |  |  |  | 16 | 13 |
| Post Office |  |  |  |  |  |  | 26 |
| Equinox |  | 9 | 14 |  |  |  |  |
| Arcade |  |  | 3 |  |  |  | 18 |
| Boss |  |  | 21 |  |  |  |  |
| Dungeons |  | 15 |  |  |  |  | 4 |
| Sneaking |  |  |  |  |  | 18 |  |
| The Rift |  |  |  |  |  | 1 | 16 |
| 3D Printer | 15 |  |  |  |  |  |  |
| Coral Reef | 9 | 1 |  |  |  |  | 5 |
| Gaming |  |  | 10 |  |  | 1 | 1 |
| Minigames |  |  |  |  |  |  | 12 |
| Card Pack |  |  |  |  |  | 7 | 4 |
| Portal Requirements |  |  |  |  |  |  | 11 |
| Random Events |  |  |  |  |  |  | 10 |
| Button |  |  |  |  |  |  | 8 |
| Laboratory |  |  |  |  |  | 5 | 3 |
| Skill Mastery |  |  |  |  |  | 1 | 7 |
| Weekly Battles |  | 5 |  |  |  |  | 3 |
| Classes |  |  | 4 |  |  | 3 |  |
| Crystal Monster | 6 |  |  |  |  |  |  |
| Construction |  |  |  |  |  | 5 |  |
| Tesseract |  | 4 |  |  |  |  | 1 |
| Colosseum |  |  | 3 |  |  |  | 1 |
| Event Shop |  |  |  |  |  | 2 | 2 |
| Atom Collider |  |  |  |  |  |  | 3 |
| Coins | 3 |  |  |  |  |  |  |
| Gallery |  | 3 |  |  |  |  |  |
| Grimoire |  |  |  |  |  | 3 |  |
| Bubba |  |  |  |  |  | 1 | 1 |
| Sailing |  |  |  |  |  | 2 |  |
| Gem shop |  |  |  |  |  |  | 1 |
| Minehead |  |  |  |  |  |  | 1 |
| Multi Meritocracy |  |  |  |  |  | 1 |  |
| Orion |  |  |  |  |  | 1 |  |
| Poppy |  |  |  |  |  | 1 |  |
| Summoning |  |  |  |  |  |  | 1 |

## Every group

| Page | Table | Field | Notes | Class | Evidence | First note |
|---|---|---|---|---|---|---|
| (articles) | EnemyNote | area | 1 | G? |  | `` = The Royal Castle |
| (articles) | EnemyNote | world | 1 | G? |  | `` = Blunder Hills |
| (articles) | NPCNote | note | 73 | R | NPC and quest page remarks | `` = [[Bandit Bob]] is found in [[Worlds#D3 - Bandit Bob's Hideout|Bandit B |
| (articles) | QuestNote | note | 118 | R | NPC and quest page remarks | `3` = You must equip the [[Prayers#Tachion_of_the_Titans|Tachion of the Tita |
| 3D Printer | Sample Output | name | 2 | B | a bonus-list row | `Harriep` = [[File:Divinity_Skill_Icon.png|32px]] [[Divinity|Harriep]] |
| 3D Printer | Sample Output | system | 2 | B | a bonus-list row | `Harriep` = [[Divinity]] |
| 3D Printer | Sample Output | text | 2 | B | a bonus-list row | `Harriep` = x3 Printer Output when linked. |
| 3D Printer | Sample Size Bonuses | name | 3 | B | a bonus-list row | `Arcade's Golden Ball Bonuses` = [[File:Gold Arcade Ball.png|32px|link=]] [[Arcade#The_Golden_Ball_Shop |
| 3D Printer | Sample Size Bonuses | system | 3 | B | a bonus-list row | `Arcade's Golden Ball Bonuses` = [[Arcade#The_Golden_Ball_Shop!!!|Golden Ball Shop]] |
| 3D Printer | Sample Size Bonuses | text | 3 | B | a bonus-list row | `Arcade's Golden Ball Bonuses` = Sample Size |
| Alchemy | Kazam Cauldron | notes | 5 | R |  | `STARTUE EXP` = Capped at 50% |
| Alchemy | gift | note | 3 | R |  | `StampA23` = Only source for this stamp |
| Alchemy | shop1 | note | 4 | R |  | `5` = Tick Tock [[Special Talents|Special Talent]], Level 4-204 |
| Alchemy | shop2 | note | 2 | R |  | `11` = 25 + (25* (0,75* stack))<br />8 purchases to reach 90%<br />First 8 ea |
| Alchemy | vialLevels | colorName | 13 | W | colour labels | `1` = Red |
| Alchemy | vials | note | 2 | R |  | `Skinny 0 Cal` = (Note: Applies to whole stack at time (a stack of 6 will count for 12  |
| Arcade | bucket0 | amount | 1 | W | footnote mark | `a8` = Lvl<sup>1</sup> |
| Arcade | bucket2 | reward | 1 | G? | dice range | `a4` = [[File:Arcade Reward 5.png]] Red Dice<sup>2</sup> (1~6) |
| Arcade | bucket3 | reward | 1 | G? | dice range | `a4` = [[File:Arcade Reward 5.png]] Red Dice<sup>2</sup> (2~6) |
| Arcade | bucket4 | reward | 1 | G? | dice range | `a4` = [[File:Arcade Reward 5.png]] Red Dice<sup>2</sup> (4~6) |
| Arcade | buckets | name | 7 | W | labels for ball colours | `0` = White |
| Arcade | rewards | name | 10 | W | labels | `a0` = Copper Portal |
| Area | areas | id | 140 | W | the wiki's map labels (BT, D23) | `Blunder Hills` = BT |
| Area | areas | link | 5 | W | picture, link, position or mark | `Pet Park` = Companions |
| Area | areas | name | 6 | W | the wiki's names for maps (game: End_Of_The_Road) | `End Of The Road` = Amarok Arena |
| Area | areas | x | 2 | W | picture, link, position or mark | `Spike Surprise` = 576 |
| Area | areas | y | 2 | W | picture, link, position or mark | `Spike Surprise` = 223 |
| Atom Collider | atoms | after | 2 | W | an embedded table | `Helium - Talent Power Stacker` = {{{!}}class='wikitable mw-collapsible mw-collapsed' {{!}}+Helium Works |
| Atom Collider | atoms | file | 1 | W | picture, link, position or mark | `Silicon - Minehead Currency Pr` = Silicon - Minehead Money Printer.png |
| Bonus Ballot | bonuses | type | 34 | O | buff type: W40 (with W44) | `1` = Multiplicative |
| Boss | attacks | name | 21 | G? | attack names; not found as game strings | `Amarok 1` = Fireball |
| Breeding | eggs | egg | 11 | W | the wiki's egg names | `1` = Normal Egg |
| Breeding | mobs | from | 4 | G? | pet unlock requirement | `Green Mushroom` = Initially Unlocked |
| Breeding | mobs | name | 2 | W | rename | `Mr Pig` = Piggo |
| Breeding | mobs | normal | 3 | W | picture, link, position or mark | `Mr Pig` = [[File:Piggo Walking.gif|48px]] |
| Breeding | mobs | shiny | 3 | W | picture, link, position or mark | `Mr Pig` = [[File:Piggo Shiny.gif|48px]] |
| Breeding | territories | territory | 26 | W | the wiki's names; game names in na.TerritoryInfo (The_Grass_Gang); card title | `The Grass Gang` = Grasslands |
| Bubba | bonuses | image | 1 | W | picture, link, position or mark | `3` = [[File:Bubba Bonus 2.png|link=]] |
| Bubba | upgrades | effect | 1 | R | game description reworded | `More Sides` = Increase the number of sides of each Dice by +{1 per level}, so your h |
| Button | bonuses | name | 7 | W | W34 decision 29 | `0` = Research XP |
| Button | tasks | text | 1 | W | W34 decision 29 | `7` = Have { of the 4th type of Arcane Cultist Tachyon in your Tesseract |
| Card Pack | CardPack1:0 | note | 1 | R |  | `Radiant Amarok Card` = Guaranteed if the following conditions are met:* You don't have Gold N |
| Card Pack | CardPack2:0 | note | 1 | R |  | `Gilded Efaunt Card` = Guaranteed if the following conditions are met:* You don't have Gold N |
| Card Pack | CardPack3:0 | note | 1 | R |  | `Blighted Chizoar Card` = Guaranteed if the following conditions are met:* You don't have Gold N |
| Card Pack | CardPack3:3 | note | 1 | R |  | `Blighted Chizoar Card` = Guaranteed if the following conditions are met:* You don't have Gold N |
| Card Pack | CardPack4:0 | note | 1 | R |  | `Eldritch Croaker Card` = 50% chance (otherwise the following card),if you have collected at lea |
| Card Pack | CardPack4:2 | note | 2 | R |  | `Vengeful Grandfrogger Card` = 50% chance (otherwise the following card),if you have collected at lea |
| Card Pack | bosses | card | 3 | W | footnote mark | `Radiant Amarok Card` = {{ItemDisplay|Radiant Amarok Card}}* |
| Card Pack | sets | set | 1 | W | footnote mark | `Yum Yum Desert` = Yum Yum Desert Cards* |
| Caverns | CavernsNote | approve | 26 | G? | case outcomes: na.HolesInfo / na.HolesBuildings | `Justice|53` = -1 [[File:Monument_Chest.png|link= |32px]] Chest<br>+2 [[File:Justice_ |
| Caverns | CavernsNote | challenge | 6 | G? | monument challenge text | `Gambit|King's Gambit` = Survive for as long as you can |
| Caverns | CavernsNote | description | 6 | G? | monument description | `Gambit|King's Gambit` = Survive as long as you can... |
| Caverns | CavernsNote | display | 5 | R | rewritten bonus text | `Bell|0` = Ring the bell to get +1 LV of a random bonus!{{Tooltip|Bonuses scale l |
| Caverns | CavernsNote | note | 20 | R |  | `Justice|48` = Can approve without the necessary coins |
| Caverns | CavernsNote | reject | 4 | G? | case outcomes: na.HolesInfo | `Justice|69` = -5x [[File:Justice_Popularity.png|link=]] |
| Caverns | CavernsNote | text | 4 | G | case dialogue: na.HolesInfo | `Justice|4` = Hewwo OwO can u tell everyone they are stinky heads? Also ummmmmmmm... |
| Caverns | braveryRewards | type | 11 | O | buff type: W40 (with W44) | `Opal` = Self-Explanatory |
| Caverns | collectibles | raw | 1 | W | picture, link, position or mark | `before Rosemerald` = !The second page is unlocked from [[The Caverns#Kaipu,_Engineer_of_Sch |
| Caverns | justiceRewards | type | 11 | O | buff type: W40 (with W44) | `Opal` = Self-Explanatory |
| Caverns | lampWishes | buff | 2 | G? | wish effects | `More Wishes` = Unlocks New Wish Types |
| Caverns | lampWishes | notes | 5 | R |  | `More Wishes` = First Wish counts as an Unlocked Wish for cost purposes |
| Caverns | wisdomRewards | type | 11 | O | buff type: W40 (with W44) | `Opal` = Self-Explanatory |
| Classes | masters | notes | 3 | R |  | `Death Bringer` = Everything you can kill counts as a mob, including "special" Mobs: Col |
| Classes | masters | task | 4 | G? | master class unlock tasks (screen text) | `Death Bringer` = Kill 25 Unique Mobs |
| Coins | Coins | name | 1 | B | a bonus-list row | `Flurbo Shop Upgrade` = [[File:Dungeon Credits Flurbo Edition.png|32px]] [[Dungeons|Flurbo Sho |
| Coins | Coins | system | 1 | B | a bonus-list row | `Flurbo Shop Upgrade` = [[Dungeons]] |
| Coins | Coins | text | 1 | B | a bonus-list row | `Flurbo Shop Upgrade` = +% More Money |
| Colosseum | chests | mark | 1 | W | picture, link, position or mark | `ChestC` = * |
| Colosseum | chests | name | 3 | G? | chest names | `ChestA` = Bronze Chest |
| Companion | CompanionNote | colour | 1 | W | colour label | `Glunko Supreme` = Blue |
| Companion | CompanionNote | hasUpgrade | 26 | G? | companion upgrade flag | `Abacus Frog` = y |
| Companion | CompanionNote | inPetMart | 36 | G? | Pet Mart stock; W42's (with W46) | `Ancient Golem` = y |
| Companion | CompanionNote | note | 1 | R |  | `Glunko Supreme` = Despite the in-game description, far more than 100 exist now. |
| Companion | CompanionNote | petMartPrice | 36 | G? | Pet Mart price; Pet Mart is W42's (with W46) | `Ancient Golem` = 3800 |
| Construction | boostBonuses | type | 5 | R | explanations | `% Build Rate` = '''+% Build Rate:''' Increases the Build Rate stat of characters or co |
| Cooking | meals | name | 9 | L | game meal names with Icons | `Turkey of Thank` = {{Icons|Turkey a la Thank|text=Turkey a la Thank}} |
| Cooking | plates | name | 160 | W | the wiki's plate labels (White, Void 4) | `0` = White |
| Coral Reef | Daily Coral | name | 3 | B | a bonus list row | `More coral` = [[File:Daily Coral.png|36px]] More coral |
| Coral Reef | Daily Coral | system | 3 | B |  | `More coral` = [[Gem Shop]] |
| Coral Reef | Daily Coral | text | 3 | B |  | `More coral` = Boosts the amount of coral you get for the [[Coral Reef]] every day by |
| Coral Reef | dancing | coral | 1 | W | link | `1` = {{Icons|Daily Coral|text=Reef Coral|link=Coral Reef}} |
| Coral Reef | fish | coralName | 4 | W | W34 decision 29 | `0` = Brain Coral |
| Coral Reef | kid | after | 1 | G | King Doot swap; left to this task by W34 decision 29 | `1` = If player has the [[companions|King Doot Companion]], this upgrade ins |
| Crystal Monster | Guaranteed Crystal Spawns | name | 2 | B | a bonus-list row | `W4 Merit` = [[File:Hyperion_Merit_Shop_1.png|32px]][[Tasks/Hyperion_Nebula#Merit_S |
| Crystal Monster | Guaranteed Crystal Spawns | system | 2 | B | a bonus-list row | `W4 Merit` = [[Tasks/Hyperion_Nebula#Merit_Shop|W4 Merit Shop]] |
| Crystal Monster | Guaranteed Crystal Spawns | text | 2 | B | a bonus-list row | `W4 Merit` = The first +1 kills each day guarantee a crystal monster spawn(max 3) |
| Drop Rate | Drop Rate: Equipment | name | 1 | B | a bonus-list row | `Relic Chain` = {{ItemDisplay|Relic Chain}} |
| Drop Rate | Drop Rate: Equipment | note | 7 | B | a bonus-list row | `Strung Steamy` = Limited Time Pendant for Steam release. Good luck getting this now. |
| Drop Rate | Drop Rate: Equipment | text | 1 | B | a bonus-list row | `Relic Chain` = +3/5/8% Drop Rate |
| Drop Rate | Drop Rate: Laboratory | name | 2 | B | a bonus-list row | `Silkrode Nanochip` = [[File:Lab - Silkrode Nanochip.png|32px]] Silkrode Nanochip |
| Drop Rate | Drop Rate: Laboratory | text | 2 | B | a bonus-list row | `Silkrode Nanochip` = Doubles active [[Star Signs]] (Pirate Booty) |
| Drop Rate | Drop Rate: Misc | name | 11 | B | a bonus-list row | `Crystal Custard Pet` = [[File:Crystal Custard Walking.gif|32px]] Crystal Custard Pet |
| Drop Rate | Drop Rate: Misc | text | 11 | B | a bonus-list row | `Crystal Custard Pet` = +100% Drop Rate and EXP |
| Drop Rate | Drop Rate: Talents | name | 2 | B | a bonus-list row | `Rares Everywhere!` = [[File:Rares_Everywhere!.png|32px]] [[Rares Everywhere!]] |
| Drop Rate | Drop Rate: Talents | text | 2 | B | a bonus-list row | `Rares Everywhere!` = Items in all Rare Drop Tables are % more likely to drop! |
| Dungeon Items | items | achievement | 32 | G? | achievement names in db.RegAchieves; the item link to find | `Unbalanced Scale` = 5 'hunned Copper |
| Dungeon Items | items | world | 48 | G? | world names; the item link to find | `Helping Heart` = Blunder Hills |
| Dungeon | enemies | name | 2 | W | the wiki's enemy names | `Frog` = Dungeon Frog |
| Dungeon | grandfroggers | boss | 4 | G? | boss names (Grandfrogger dialogue) | `0` = Grandfrogger |
| Dungeon | jobs | note | 16 | R |  | `0` = Must be underneath the falling goldfish to "catch" it. |
| Dungeon | rooms | pass | 39 | G? | room pass thresholds | `1` = Collect 20+ coins (Each gold coin is score +1, each skull coin is scor |
| Dungeon | rooms | wazam | 36 | G? | room thresholds | `1` = Collect 100+ coins (Each gold coin is score +1, each skull coin is sco |
| Dungeons | enhancerTypes | name | 3 | G | item names: fd.ItemNamesLANG (Weapon_Enhancer) | `0` = Weapon Enhancer |
| Dungeons | gear | unlock | 8 | G | na.DungFlurboShop | `11` = Buy Cedar |
| Dungeons | keychains | item | 4 | W | link formatting | `1` = [[File:Wartooth Chain.png{{!}}36px{{!}}link=]] Tier 1 [[Keychains{{!}} |
| Dungeons | talents | unlock | 4 | G | na.DungFlurboShop (Supersource_Talent) | `6` = Buy Supersource of Level 70+ and use it. |
| Equinox | dreams | dream | 7 | G | na.DreamChallenge | `13` = Get 100,000 sec of instant progress from a single use of {{Icons|Crani |
| Equinox | dreams | reward | 2 | G | na.DreamChallenge reward column | `5` = Unlocks [[File:Dreamer Damage.png|link=Special Talents#Dreamer Damage| |
| Equinox | upgrades | unlocks | 14 | G? | upgrade unlocks | `Equinox Dreams` = '''Total Levels: 5'''<br>Unlocks Clouds #1, #2, #3, #4 and #5. Unlocki |
| Event Shop | shop | also | 2 | R | comparison | `Stamp Stack` = Works like Sacred Methods Pack from [[Gem Shop]] |
| Event Shop | shop | image | 2 | W | picture, link, position or mark | `Storage Chest` = Event Shop Storage Chest.png |
| Farming | crops | crop | 330 | W | the wiki's crop names (game has none found); card title | `0` = Apple |
| Farming | seeds | note | 1 | R |  | `Medal Seed` = Requires Farming Lv. 120 and defeating [[Spelunking#Lore Bosses|Greg L |
| Gallery | grades | type | 3 | G | grade names in screen text (this._DT: Featured, World_Class); card title | `2` = Featured |
| Gaming | fertilizer | note | 1 | R |  | `Sprout Speed` = This value is without any other sources of speed increase. |
| Gaming | mutations | plant | 9 | G? | plant names | `1` = Fungi |
| Gaming | mutations | raw | 1 | W | picture, link, position or mark | `before 1` = {{!}}[[File:Gaming Plant 0.gif{{!}}link=]]<br/>Sprout{{!}}{{!}}The bas |
| Gaming | paletteTips | tip | 1 | G? | game tip text | `1` = YOU HAVE NO COLOURS ON YOUR PALETTE!!! Double click a colour to start  |
| Gem shop | GemShopNote | image | 1 | W | picture, link, position or mark | `Exalted Stamps` = Exalted Stamp.png |
| Grimoire | upgrades | note | 3 | R |  | `Wraith Damage` = Enter Wraith Form using the other Talent. It lets you get bones from k |
| Guilds | bonuses | form | 1 | W | picture, link, position or mark | `Bonus GP for small guilds` = special1 |
| Guilds | giftbox | note | 1 | R |  | `1` = Only source for this item |
| Guilds | tasks | notes | 14 | R |  | `Defeat Monsters` = Must be done actively. |
| Guilds | tasks | rotates | 20 | G? | ja.GuildGPtasks | `Defeat Monsters` = No |
| Guilds | tasks | task | 13 | L | ja.GuildGPtasks with links | `W1 Daily Task` = [[Tasks/Blunder_Hills#Daily_Task|W1 Daily Task]] |
| Killroy | Prime | text | 2 | G? |  | `caption` = Damage Multiplier For Total Kills |
| Killroy | Readers | name | 4 | G | game text (extra Masterclass drops) | `Summoning.AllMasterclassDropz` = Masterclass drops |
| Killroy | Rooms | name | 6 | G? | room upgrade names | `106` = +1 Second Timer |
| Killroy | Rooms | note | 6 | R |  | `106` = Increases your maximum time in room. Base time is 100 seconds. |
| Killroy | Shop | header | 3 | W | picture, link, position or mark | `tier 1` = Unlocked at the beginning |
| Killroy | Shop | link | 15 | W | picture, link, position or mark | `0` = Time Candies |
| Killroy | Shop | note | 2 | R |  | `5` = '''(caps at 500 balls per week)''' |
| Laboratory | chips | after | 2 | R |  | `Omega Nanochip` = Passive cards bonus can't be doubled. |
| Laboratory | jewels | raw | 2 | W | picture, link, position or mark | `before Pure Opal Rhinestone` = {{!}} colspan="5" style="text-align:center;" {{!}}'''The following are |
| Laboratory | nodes | after | 3 | R |  | `No Bubble Left Behind` = It works only on bubbles that have a level between 2 and 10000, despit |
| Laboratory | nodes | raw | 1 | W | picture, link, position or mark | `before Artifact Attraction` = {{!}} colspan="3" style="text-align:center;" {{!}}'''The following are |
| Minehead | opponents | image | 1 | W | picture, link, position or mark | `22` = minehead_Brainhead 2.png |
| Minigames | darts | name | 4 | W | labels | `1` = DMG |
| Minigames | hoops | name | 4 | W | labels | `1` = DMG |
| Minigames | rings | name | 4 | W | labels | `1` = Gray |
| Multi Meritocracy | bonuses | buff | 1 | R | game text reworded | `15` = You're guaranteed 2x more [[Crystal Monster|Crystal Mobs]] than normal |
| Orion | megas | effect | 1 | R | game text reworded | `Fractal Megafeather` = Orion's bonuses are now 6x Higher than they were at first.{{refn|+0.5x |
| Poppy | megas | effect | 1 | R | game text reworded | `Eclectic Megafish` = Poppy's bonuses are now 3.5x higher than they were at first{{refn|+0.2 |
| Portal Requirements | targets | name | 11 | W | the wiki's target names (Copper Node); some game mob names | `Copper` = Copper Node |
| Post Office | boxes | picture | 24 | W | picture, link, position or mark | `Civil War Memory Box` = Fight Shipment |
| Post Office | boxes | raw | 2 | W | picture, link, position or mark | `before Crate of the Creator` = <td colspan=5>'''The following Crates are unlocked via the [[Breeding# |
| Random Events | events | event | 5 | W | the wiki's event names | `1` = Meteorite |
| Random Events | events | task | 5 | W | the wiki's descriptions | `1` = Beat up a rock. |
| Sailing | SailingNote | display | 2 | R | rewritten bonus text | `Captains|after` = The Endercaptain has account-wide +25% Loot Multi and Artifact Find Ch |
| Skill Mastery | SkillMasteryNote | display | 1 | R | rewritten bonus text | `Sneak|5` = +10% Daily [[Coral Reef|Coral]] |
| Skill Mastery | SkillMasteryNote | note | 7 | W | marks | `Mining|300` = (''P'') |
| Skilling Bonus | % All Stats | name | 8 | B | a bonus-list row | `BobGoldPickle Chain` = {{ItemDisplay|BobGoldPickle Chain}} |
| Skilling Bonus | % All Stats | system | 8 | B | a bonus-list row | `BobGoldPickle Chain` = [[Keychains]] |
| Skilling Bonus | % All Stats | text | 8 | B | a bonus-list row | `BobGoldPickle Chain` = % All Stats |
| Skilling Bonus | Alchemy EXP Gain | name | 1 | B | a bonus-list row | `Sharing Some Smarts` = {{TalentIcon|Sharing Some Smarts|Shaman|y}} |
| Skilling Bonus | Alchemy EXP Gain | system | 1 | B | a bonus-list row | `Sharing Some Smarts` = [[Shaman#Sharing Some Smarts|Shaman Talent]] |
| Skilling Bonus | Alchemy EXP Gain | text | 1 | B | a bonus-list row | `Sharing Some Smarts` = Alchemy EXP |
| Skilling Bonus | Anvil Production | name | 3 | B | a bonus-list row | `Infinity Hammer` = {{Icons|Infinity Hammer}} [[Gem Shop|Infinity Hammer]] |
| Skilling Bonus | Anvil Production | system | 3 | B | a bonus-list row | `Infinity Hammer` = [[Gem Shop]] |
| Skilling Bonus | Anvil Production | text | 3 | B | a bonus-list row | `Infinity Hammer` = Produce +1 more item |
| Skilling Bonus | Artifact Chance | name | 4 | B | a bonus-list row | `Ender Captain` = [[File:The Endercaptain Idle.gif]][[Sailing#Captains|Ender Captain]] |
| Skilling Bonus | Artifact Chance | system | 4 | B | a bonus-list row | `Ender Captain` = [[Sailing]] |
| Skilling Bonus | Artifact Chance | text | 4 | B | a bonus-list row | `Ender Captain` = +25% Artifact Find Chance (Multiplicative){{Tooltip|Hidden passive|*}} |
| Skilling Bonus | Bonuses Multipliers | name | 2 | B | a bonus-list row | `W6 Merit` = [[File:Spirited_Merit_Shop_5.png|36px]] [[Tasks/Spirited_Valley#Merit_ |
| Skilling Bonus | Bonuses Multipliers | system | 2 | B | a bonus-list row | `W6 Merit` = [[Tasks/Spirited_Valley#Merit_Shop|W6 Merit Shop]] |
| Skilling Bonus | Bonuses Multipliers | text | 2 | B | a bonus-list row | `W6 Merit` = +1% Larger bonuses to all your Winner's Bonuses from Summoning (max 10 |
| Skilling Bonus | Breedability & Fenceyard Slots | name | 5 | B | a bonus-list row | `Breedability Pulse` = [[File:Breedability Pulse Icon.png|32px|link=]] [[Breeding|Breedabilit |
| Skilling Bonus | Breedability & Fenceyard Slots | system | 5 | B | a bonus-list row | `Breedability Pulse` = [[Breeding|Breeding Upgrade]] |
| Skilling Bonus | Breedability & Fenceyard Slots | text | 5 | B | a bonus-list row | `Breedability Pulse` = +25% Breedability Speed/lvl |
| Skilling Bonus | Breeding XP | name | 1 | B | a bonus-list row | `Breeding Upgrade` = [[File:PetDeadCell.png|32px|link=]] [[Breeding|Breeding Upgrade]] |
| Skilling Bonus | Breeding XP | system | 1 | B | a bonus-list row | `Breeding Upgrade` = [[Breeding|Breeding Upgrade]] |
| Skilling Bonus | Breeding XP | text | 1 | B | a bonus-list row | `Breeding Upgrade` = +2%/level Breeding XP. Appears when an upgrade on the upgrades page is |
| Skilling Bonus | Bubble Cauldrons | name | 4 | B | a bonus-list row | `Cranium Cooking` = {{TalentIcon|Cranium Cooking|Shaman|y}} |
| Skilling Bonus | Bubble Cauldrons | system | 4 | B | a bonus-list row | `Cranium Cooking` = [[Shaman#Cranium Cooking|Shaman Talent]] |
| Skilling Bonus | Bubble Cauldrons | text | 4 | B | a bonus-list row | `Cranium Cooking` = Instant Alchemy Progress (Active) |
| Skilling Bonus | Bucket Fill Rate | name | 2 | B | a bonus-list row | `Monument Buff` = [[File:Monument_Chest.png|link=|32px]][[The Caverns/Shallow Caverns#Mo |
| Skilling Bonus | Bucket Fill Rate | system | 2 | B | a bonus-list row | `Monument Buff` = [[The Caverns/Shallow Caverns#Monument_Of_Bravery|Monument Of Bravery] |
| Skilling Bonus | Bucket Fill Rate | text | 2 | B | a bonus-list row | `Monument Buff` = x Bucket Fill Rate |
| Skilling Bonus | Buildings | name | 2 | B | a bonus-list row | `Redox Rates` = {{TalentIcon|Redox Rates|Squire|y}} |
| Skilling Bonus | Buildings | system | 2 | B | a bonus-list row | `Redox Rates` = [[Squire#Redox Rates|Squire Talent]] |
| Skilling Bonus | Buildings | text | 2 | B | a bonus-list row | `Redox Rates` = Build Speed |
| Skilling Bonus | Catching EXP Gain | name | 2 | B | a bonus-list row | `Yea I Already Know` = {{TalentIcon|Yea I Already Know|Archer|y}} |
| Skilling Bonus | Catching EXP Gain | system | 2 | B | a bonus-list row | `Yea I Already Know` = [[Archer#Yea I Already Know|Archer]] |
| Skilling Bonus | Catching EXP Gain | text | 2 | B | a bonus-list row | `Yea I Already Know` = Start with % EXP filled when you level up an Archer Skill (Smithing, C |
| Skilling Bonus | Catching Power & Efficiency | name | 1 | B | a bonus-list row | `Ch-4c (Shoe Fly)` = [[File:Chronus Twinkling Star Sign.gif|32px|link=]] [[Star Signs#Chron |
| Skilling Bonus | Catching Power & Efficiency | system | 1 | B | a bonus-list row | `Ch-4c (Shoe Fly)` = [[Star Signs#Chronus-0|Chronus Galaxy]] |
| Skilling Bonus | Catching Power & Efficiency | text | 1 | B | a bonus-list row | `Ch-4c (Shoe Fly)` = 5% Catch Efficiency, 20% Multi-Bug Chance |
| Skilling Bonus | Catching Prowess, Multi-Bug Chance | name | 1 | B | a bonus-list row | `Ch-4c (Shoe Fly)` = [[File:Chronus Twinkling Star Sign.gif|32px|link=]] [[Star Signs#Chron |
| Skilling Bonus | Catching Prowess, Multi-Bug Chance | system | 1 | B | a bonus-list row | `Ch-4c (Shoe Fly)` = [[Star Signs#Chronus-0|Chronus Galaxy]] |
| Skilling Bonus | Catching Prowess, Multi-Bug Chance | text | 1 | B | a bonus-list row | `Ch-4c (Shoe Fly)` = 5% Catch Efficiency, 20% Multi-Bug Chance |
| Skilling Bonus | Choppin AFK Gain and Capacity | name | 1 | B | a bonus-list row | `Choppin' Bag Stamp` = {{ItemDisplay|Choppin' Bag Stamp}} |
| Skilling Bonus | Choppin AFK Gain and Capacity | system | 1 | B | a bonus-list row | `Choppin' Bag Stamp` = [[Stamps]] |
| Skilling Bonus | Choppin AFK Gain and Capacity | text | 1 | B | a bonus-list row | `Choppin' Bag Stamp` = Choppin Carry Cap |
| Skilling Bonus | Choppin Prowess, Multi-Log Chance | name | 2 | B | a bonus-list row | `Log On Logs` = {{TalentIcon|Log On Logs|Mage|y}} |
| Skilling Bonus | Choppin Prowess, Multi-Log Chance | system | 2 | B | a bonus-list row | `Log On Logs` = [[Mage#Log On Logs|Mage Talent]] |
| Skilling Bonus | Choppin Prowess, Multi-Log Chance | text | 2 | B | a bonus-list row | `Log On Logs` = Bonus Logs from Choppin (Active) |
| Skilling Bonus | Cogs | name | 4 | B | a bonus-list row | `Zen Cogs` = [[File:Zen Cogs.png|32px|link=]] [[Gem Shop|Zen Cogs]] |
| Skilling Bonus | Cogs | system | 4 | B | a bonus-list row | `Zen Cogs` = [[Gem Shop|Gem Shop Purchase]] |
| Skilling Bonus | Cogs | text | 4 | B | a bonus-list row | `Zen Cogs` = Yin and Yang Cogs. One each for each purchase. |
| Skilling Bonus | Construction EXP Gain | name | 2 | B | a bonus-list row | `Hy-9 (Sawsaw Salala)` = [[File:Hydron Twinkling Star Sign.gif|32px|link=]] [[Star Signs#Hydron |
| Skilling Bonus | Construction EXP Gain | system | 2 | B | a bonus-list row | `Hy-9 (Sawsaw Salala)` = [[Star Signs#Hydron-0|Hydron Galaxy]] |
| Skilling Bonus | Construction EXP Gain | text | 2 | B | a bonus-list row | `Hy-9 (Sawsaw Salala)` = 25% Construct Exp. Note: Currently Non-functional |
| Skilling Bonus | Cooking New Recipe Speed | name | 1 | B | a bonus-list row | `Richelin Kitchen` = [[File:Richelin Kitchen.png|32px|link=]] [[Gem Shop#World 4|Richelin K |
| Skilling Bonus | Cooking New Recipe Speed | system | 1 | B | a bonus-list row | `Richelin Kitchen` = [[Gem Shop|Gem Shop]] |
| Skilling Bonus | Cooking New Recipe Speed | text | 1 | B | a bonus-list row | `Richelin Kitchen` = Upgrades 1 kitchen, in order from first to last, to a Richelin Kitchen |
| Skilling Bonus | Cooking Speed | name | 3 | B | a bonus-list row | `Cook SPD multi` = [[File:Gold Arcade Ball.png|32px|link=]] [[Arcade#The_Golden_Ball_Shop |
| Skilling Bonus | Cooking Speed | system | 3 | B | a bonus-list row | `Cook SPD multi` = [[Arcade#The_Golden_Ball_Shop!!!|Arcade Shop]] |
| Skilling Bonus | Cooking Speed | text | 3 | B | a bonus-list row | `Cook SPD multi` = % Cook SPD multi |
| Skilling Bonus | Crafting | name | 3 | B | a bonus-list row | `Godly Creation` = {{TalentIcon|Godly Creation|Archer|y}} |
| Skilling Bonus | Crafting | system | 3 | B | a bonus-list row | `Godly Creation` = [[Archer#Godly Creation|Archer Talent]] |
| Skilling Bonus | Crafting | text | 3 | B | a bonus-list row | `Godly Creation` = % Chance for 1-3 additional STR, AGI, WIS, or LUK on crafted items |
| Skilling Bonus | Critter Percentage, Utility | name | 2 | B | a bonus-list row | `Eagle Eye` = {{TalentIcon|Eagle Eye|Hunter|y}} |
| Skilling Bonus | Critter Percentage, Utility | system | 2 | B | a bonus-list row | `Eagle Eye` = [[Hunter#Eagle Eye|Hunter Talent]] |
| Skilling Bonus | Critter Percentage, Utility | text | 2 | B | a bonus-list row | `Eagle Eye` = Collect, reset or remove traps for all characters remotely |
| Skilling Bonus | Crop EVO | name | 2 | B | a bonus-list row | `Evolution GMO` = [[File:FarmCropBean.png|32px]] [[Farming|Evolution GMO]] |
| Skilling Bonus | Crop EVO | system | 2 | B | a bonus-list row | `Evolution GMO` = [[Farming]] |
| Skilling Bonus | Crop EVO | text | 2 | B | a bonus-list row | `Evolution GMO` = x Crop Evolution Chance per crop you have 200 of |
| Skilling Bonus | Crop Value | name | 1 | B | a bonus-list row | `Value GMO` = [[File:FarmCropBean.png|32px]] [[Farming|Value GMO]] |
| Skilling Bonus | Crop Value | system | 1 | B | a bonus-list row | `Value GMO` = [[Farming]] |
| Skilling Bonus | Crop Value | text | 1 | B | a bonus-list row | `Value GMO` = +% Crop Value per crop you have 10000 of |
| Skilling Bonus | DNA Gains | name | 2 | B | a bonus-list row | `Genetic Splicing` = [[File:Genetic Splicing Icon.png|32px|link=]] [[Breeding|Genetic Splic |
| Skilling Bonus | DNA Gains | system | 2 | B | a bonus-list row | `Genetic Splicing` = [[Breeding|Breeding Upgrade]] |
| Skilling Bonus | DNA Gains | text | 2 | B | a bonus-list row | `Genetic Splicing` = +4%/lvl more DNA |
| Skilling Bonus | Divinity EXP | name | 2 | B | a bonus-list row | `W5 Merit` = [[File:Smoulderin_Merit_Shop_5.png|32px]][[Tasks/Smolderin%27_Plateau# |
| Skilling Bonus | Divinity EXP | system | 2 | B | a bonus-list row | `W5 Merit` = [[Tasks/Smolderin%27_Plateau#Merit_Shop|W5 Merit Shop]] |
| Skilling Bonus | Divinity EXP | text | 2 | B | a bonus-list row | `W5 Merit` = +5% EXP for Divinity per level |
| Skilling Bonus | Divinity Gain | name | 1 | B | a bonus-list row | `Divinity Sparkie` = [[File:GemP22.png|32px]][[Gem Shop|Divinity Sparkie]] |
| Skilling Bonus | Divinity Gain | system | 1 | B | a bonus-list row | `Divinity Sparkie` = [[Gem Shop|Gem Shop]] |
| Skilling Bonus | Divinity Gain | text | 1 | B | a bonus-list row | `Divinity Sparkie` = +25% Divinity Gain |
| Skilling Bonus | Egg Cap & Incubator Time | name | 4 | B | a bonus-list row | `Royal Egg Cap` = [[File:Royal Egg Cap.png|32px]] [[Gem Shop|Royal Egg Cap]] |
| Skilling Bonus | Egg Cap & Incubator Time | system | 4 | B | a bonus-list row | `Royal Egg Cap` = [[Gem Shop]] |
| Skilling Bonus | Egg Cap & Incubator Time | text | 4 | B | a bonus-list row | `Royal Egg Cap` = +1 Egg Cap/Level Max: 5 |
| Skilling Bonus | Farming Speed | name | 1 | B | a bonus-list row | `Speed GMO` = [[File:FarmCropBean.png|32px]] [[Farming|Speed GMO]] |
| Skilling Bonus | Farming Speed | system | 1 | B | a bonus-list row | `Speed GMO` = [[Farming]] |
| Skilling Bonus | Farming Speed | text | 1 | B | a bonus-list row | `Speed GMO` = +% Growth Speed per crop you have 1000 of |
| Skilling Bonus | Fishing EXP Gain | name | 3 | B | a bonus-list row | `Whatamelon Chain` = {{ItemDisplay|Whatamelon Chain}} |
| Skilling Bonus | Fishing EXP Gain | system | 3 | B | a bonus-list row | `Whatamelon Chain` = [[Keychains]] |
| Skilling Bonus | Fishing EXP Gain | text | 3 | B | a bonus-list row | `Whatamelon Chain` = % Fishing Xp Gain |
| Skilling Bonus | Forge Cap and Speed | name | 1 | B | a bonus-list row | `Forge Upgrades` = [[File:Smithing_Upgrade_Tab.png|32px]] [[Forging|Forge Upgrades]] |
| Skilling Bonus | Forge Cap and Speed | system | 1 | B | a bonus-list row | `Forge Upgrades` = [[Forging|Forge upgrades]] |
| Skilling Bonus | Forge Cap and Speed | text | 1 | B | a bonus-list row | `Forge Upgrades` = + Base Forge Cap |
| Skilling Bonus | Forging | name | 12 | B | a bonus-list row | `Smeltin' Erryday` = {{TalentIcon|Smeltin' Erryday|Archer|y}} |
| Skilling Bonus | Forging | system | 12 | B | a bonus-list row | `Smeltin' Erryday` = [[Archer#Smeltin' Erryday|Archer Talent]] |
| Skilling Bonus | Forging | text | 12 | B | a bonus-list row | `Smeltin' Erryday` = Instant Forge Progress on monster kill (Works both Active/AFK, multiki |
| Skilling Bonus | Gallery Bonus Multi | name | 3 | B | a bonus-list row | `Paragorgia Coral` = [[File:Paragorgia Coral.png|36px]] [[Coral Reef#Paragorgia|Paragorgia  |
| Skilling Bonus | Gallery Bonus Multi | system | 3 | B | a bonus-list row | `Paragorgia Coral` = [[Coral Reef]] |
| Skilling Bonus | Gallery Bonus Multi | text | 3 | B | a bonus-list row | `Paragorgia Coral` = the Gallery gives +3% (per level) higher bonuses, and has +1,2,3 more  |
| Skilling Bonus | Gaming Bits | name | 1 | B | a bonus-list row | `Monument of Bravery` = [[File:Monument Chest.png|32px|link=The Caverns]] [[The Caverns|Monume |
| Skilling Bonus | Gaming Bits | system | 1 | B | a bonus-list row | `Monument of Bravery` = [[The Caverns|Monument of Bravery]] |
| Skilling Bonus | Gaming Bits | text | 1 | B | a bonus-list row | `Monument of Bravery` = x Gaming Bits Gain |
| Skilling Bonus | Gaming EXP | name | 1 | B | a bonus-list row | `W5 Merit` = [[File:Smoulderin_Merit_Shop_5.png|32px]][[Tasks/Smolderin%27_Plateau# |
| Skilling Bonus | Gaming EXP | system | 1 | B | a bonus-list row | `W5 Merit` = [[Tasks/Smolderin%27_Plateau#Merit_Shop|W5 Merit Shop]] |
| Skilling Bonus | Gaming EXP | text | 1 | B | a bonus-list row | `W5 Merit` = +5% EXP for Gaming per level |
| Skilling Bonus | General AGI | name | 2 | B | a bonus-list row | `Dumbphone Chain` = {{ItemDisplay|Dumbphone Chain}} |
| Skilling Bonus | General AGI | system | 2 | B | a bonus-list row | `Dumbphone Chain` = [[Keychains]] |
| Skilling Bonus | General AGI | text | 2 | B | a bonus-list row | `Dumbphone Chain` = AGI |
| Skilling Bonus | General All Stat | name | 1 | B | a bonus-list row | `Will Of The Eldest` = {{TalentIcon|Will Of The Eldest|Special Talents|y}} |
| Skilling Bonus | General All Stat | system | 1 | B | a bonus-list row | `Will Of The Eldest` = [[Special Talents#Will Of The Eldest|Special Talents]] |
| Skilling Bonus | General All Stat | text | 1 | B | a bonus-list row | `Will Of The Eldest` = All Stats |
| Skilling Bonus | General STR | name | 2 | B | a bonus-list row | `Dumbphone Chain` = {{ItemDisplay|Dumbphone Chain}} |
| Skilling Bonus | General STR | system | 2 | B | a bonus-list row | `Dumbphone Chain` = [[Keychains]] |
| Skilling Bonus | General STR | text | 2 | B | a bonus-list row | `Dumbphone Chain` = STR |
| Skilling Bonus | General WIS | name | 2 | B | a bonus-list row | `Horn Chain` = {{ItemDisplay|Horn Chain}} |
| Skilling Bonus | General WIS | system | 2 | B | a bonus-list row | `Horn Chain` = [[Keychains]] |
| Skilling Bonus | General WIS | text | 2 | B | a bonus-list row | `Horn Chain` = WIS |
| Skilling Bonus | Laboratory Connection Range | name | 4 | B | a bonus-list row | `Viral Connection Lab Bonus` = {{Icons|Viral Connection Lab Bonus|36|Laboratory#Skills|text=Viral Con |
| Skilling Bonus | Laboratory Connection Range | system | 4 | B | a bonus-list row | `Viral Connection Lab Bonus` = [[Laboratory#Skills|Lab Skill]] |
| Skilling Bonus | Laboratory Connection Range | text | 4 | B | a bonus-list row | `Viral Connection Lab Bonus` = All mainframe bonuses and jewels have a 60% larger connection range, u |
| Skilling Bonus | Laboratory EXP | name | 2 | B | a bonus-list row | `Lab - Conductive Nanochip` = {{Icons|Lab - Conductive Nanochip|36|Laboratory#Nanochips|text=Conduct |
| Skilling Bonus | Laboratory EXP | system | 2 | B | a bonus-list row | `Lab - Conductive Nanochip` = [[Laboratory#Nanochips|Nanochips]] |
| Skilling Bonus | Laboratory EXP | text | 2 | B | a bonus-list row | `Lab - Conductive Nanochip` = +30% Lab EXP |
| Skilling Bonus | Laboratory Line Width | name | 4 | B | a bonus-list row | `Console Jewel Sapphire Rhombol` = {{Icons|Console Jewel Sapphire Rhombol|36|Laboratory#Jewels|text=Sapph |
| Skilling Bonus | Laboratory Line Width | system | 4 | B | a bonus-list row | `Console Jewel Sapphire Rhombol` = [[Laboratory#Jewels|Jewel]] |
| Skilling Bonus | Laboratory Line Width | text | 4 | B | a bonus-list row | `Console Jewel Sapphire Rhombol` = All players within a 150px radius of this jewel, shown by the circle,  |
| Skilling Bonus | Library | name | 7 | B | a bonus-list row | `Talent Book Library` = [[File:Talent Book Library.png|32px]] Talent Book Library |
| Skilling Bonus | Library | system | 7 | B | a bonus-list row | `Talent Book Library` = [[Construction]] |
| Skilling Bonus | Library | text | 7 | B | a bonus-list row | `Talent Book Library` = +5% Checkout Speed/Level |
| Skilling Bonus | Liquid Cauldrons | name | 4 | B | a bonus-list row | `Cranium Cooking` = {{TalentIcon|Cranium Cooking|Shaman|y}} |
| Skilling Bonus | Liquid Cauldrons | system | 4 | B | a bonus-list row | `Cranium Cooking` = [[Shaman#Cranium Cooking|Shaman Talent]] |
| Skilling Bonus | Liquid Cauldrons | text | 4 | B | a bonus-list row | `Cranium Cooking` = Instant Alchemy Progress (Active) |
| Skilling Bonus | Meal Bonuses | name | 1 | B | a bonus-list row | `Summoning_Skill_Icon` = {{Icons|Summoning_Skill_Icon|36|summoning|text=Summoning}} |
| Skilling Bonus | Meal Bonuses | system | 1 | B | a bonus-list row | `Summoning_Skill_Icon` = [[Summoning]] |
| Skilling Bonus | Meal Bonuses | text | 1 | B | a bonus-list row | `Summoning_Skill_Icon` = x Meal Bonuses |
| Skilling Bonus | Minimum Sailing Time | name | 1 | B | a bonus-list row | `Siege Breaker` = {{ItemDisplay|Siege Breaker}}'s Family bonus |
| Skilling Bonus | Minimum Sailing Time | system | 1 | B | a bonus-list row | `Siege Breaker` = [[Siege Breaker]] |
| Skilling Bonus | Minimum Sailing Time | text | 1 | B | a bonus-list row | `Siege Breaker` = +% Faster Minimum Boat Travel Time |
| Skilling Bonus | Mining AFK Gain and Capacity | name | 1 | B | a bonus-list row | `Lil' Mining Baggy Stamp` = {{ItemDisplay|Lil' Mining Baggy Stamp}} |
| Skilling Bonus | Mining AFK Gain and Capacity | system | 1 | B | a bonus-list row | `Lil' Mining Baggy Stamp` = [[Stamps]] |
| Skilling Bonus | Mining AFK Gain and Capacity | text | 1 | B | a bonus-list row | `Lil' Mining Baggy Stamp` = Mining Carry Cap |
| Skilling Bonus | Mining EXP Gain | name | 3 | B | a bonus-list row | `Taco Chain` = {{ItemDisplay|Taco Chain}} |
| Skilling Bonus | Mining EXP Gain | system | 3 | B | a bonus-list row | `Taco Chain` = [[Keychains]] |
| Skilling Bonus | Mining EXP Gain | text | 3 | B | a bonus-list row | `Taco Chain` = % Mining Xp Gain |
| Skilling Bonus | Mining Power & Efficiency | name | 1 | B | a bonus-list row | `Big Pick` = {{TalentIcon|Big Pick|Warrior|y}} |
| Skilling Bonus | Mining Power & Efficiency | system | 1 | B | a bonus-list row | `Big Pick` = [[Warrior#Big Pick|Warrior Talent]] |
| Skilling Bonus | Mining Power & Efficiency | text | 1 | B | a bonus-list row | `Big Pick` = A single hit with multiplied Mining Efficiency (Active) |
| Skilling Bonus | Mining Prowess, Multi-Ore Chance | name | 1 | B | a bonus-list row | `Dwarven Supplies (Bonus 2)` = {{Icons|Mine Shipment}} [[Post Office#Upgrade Tab 1|Dwarven Supplies ( |
| Skilling Bonus | Mining Prowess, Multi-Ore Chance | system | 1 | B | a bonus-list row | `Dwarven Supplies (Bonus 2)` = [[Post Office#Upgrade Tab 1|Post Office]] |
| Skilling Bonus | Mining Prowess, Multi-Ore Chance | text | 1 | B | a bonus-list row | `Dwarven Supplies (Bonus 2)` = % Prowess Effect |
| Skilling Bonus | Multi-Fish Chance & Prowess | name | 1 | B | a bonus-list row | `Sealed Fishheads (Bonus 2)` = [[File:Fish Shipment.png|36px|link=]] [[Post Office#Upgrade Tab 1|Seal |
| Skilling Bonus | Multi-Fish Chance & Prowess | system | 1 | B | a bonus-list row | `Sealed Fishheads (Bonus 2)` = [[Post Office#Upgrade Tab 1|Post Office]] |
| Skilling Bonus | Multi-Fish Chance & Prowess | text | 1 | B | a bonus-list row | `Sealed Fishheads (Bonus 2)` = % Fishing Prowess Effect |
| Skilling Bonus | New Pet Odds | name | 1 | B | a bonus-list row | `Royal Egg Cap` = [[File:Royal Egg Cap.png|32px|link=]] [[Gem Shop|Royal Egg Cap]] |
| Skilling Bonus | New Pet Odds | system | 1 | B | a bonus-list row | `Royal Egg Cap` = [[Gem Shop]] |
| Skilling Bonus | New Pet Odds | text | 1 | B | a bonus-list row | `Royal Egg Cap` = +1 Egg Cap & x1.10 New Pet Chance/lvl |
| Skilling Bonus | OverGrowth | name | 3 | B | a bonus-list row | `Overgrowth` = [[File:FarmCropBean.png|32px]] [[Farming|Overgrowth]] |
| Skilling Bonus | OverGrowth | system | 3 | B | a bonus-list row | `Overgrowth` = [[Farming]] |
| Skilling Bonus | OverGrowth | text | 3 | B | a bonus-list row | `Overgrowth` = Unlocks Overgrowth |
| Skilling Bonus | Percentage AGI | name | 5 | B | a bonus-list row | `Garb Of Un'Agi'Ng Quality` = {{TalentIcon|Garb Of Un'Agi'Ng Quality|Archer|y}} |
| Skilling Bonus | Percentage AGI | system | 5 | B | a bonus-list row | `Garb Of Un'Agi'Ng Quality` = [[Archer#Garb Of Un'Agi'Ng Quality|Archer Talent]] |
| Skilling Bonus | Percentage AGI | text | 5 | B | a bonus-list row | `Garb Of Un'Agi'Ng Quality` = % AGI from Equipment |
| Skilling Bonus | Percentage STR | name | 5 | B | a bonus-list row | `'Str'Ess Tested Garb` = {{TalentIcon|'Str'Ess Tested Garb|Warrior|y}} |
| Skilling Bonus | Percentage STR | system | 5 | B | a bonus-list row | `'Str'Ess Tested Garb` = [[Warrior#'Str'Ess Tested Garb|Warrior Talent]] |
| Skilling Bonus | Percentage STR | text | 5 | B | a bonus-list row | `'Str'Ess Tested Garb` = % STR from Equipment |
| Skilling Bonus | Percentage WIS | name | 5 | B | a bonus-list row | `Unt'Wis'Ted Robes` = {{TalentIcon|Unt'Wis'Ted Robes|Mage|y}} |
| Skilling Bonus | Percentage WIS | system | 5 | B | a bonus-list row | `Unt'Wis'Ted Robes` = [[Mage#Unt'Wis'Ted Robes|Mage Talent]] |
| Skilling Bonus | Percentage WIS | text | 5 | B | a bonus-list row | `Unt'Wis'Ted Robes` = % WIS from Equipment |
| Skilling Bonus | Pet Damage | name | 1 | B | a bonus-list row | `Curviture of the Paw` = [[File:Curviture Of The Paw.png|32px|link=]] [[Beast Master|Curviture  |
| Skilling Bonus | Pet Damage | system | 1 | B | a bonus-list row | `Curviture of the Paw` = [[Beast Master]] |
| Skilling Bonus | Pet Damage | text | 1 | B | a bonus-list row | `Curviture of the Paw` = Boosts Pet Power by {1 + 1.2 × level ÷ (100 + level)}x. Pet Power incr |
| Skilling Bonus | Printer and Samples | name | 6 | B | a bonus-list row | `Arcade's Golden Ball Bonuses` = [[File:Gold Arcade Ball.png|32px|link=]] [[Arcade#The_Golden_Ball_Shop |
| Skilling Bonus | Printer and Samples | system | 6 | B | a bonus-list row | `Arcade's Golden Ball Bonuses` = [[Arcade#The_Golden_Ball_Shop!!!|Golden Ball Shop]] |
| Skilling Bonus | Printer and Samples | text | 6 | B | a bonus-list row | `Arcade's Golden Ball Bonuses` = Sample Size |
| Skilling Bonus | Prowess | name | 2 | B | a bonus-list row | `Prowesessary` = {{AlchemyIcon|yellow|Prowesessary|5}} |
| Skilling Bonus | Prowess | system | 2 | B | a bonus-list row | `Prowesessary` = [[Alchemy/Kazam Cauldron|Alchemy Bubbles]] |
| Skilling Bonus | Prowess | text | 2 | B | a bonus-list row | `Prowesessary` = Prowess Bonus multiplier for every skill |
| Skilling Bonus | Refinery | name | 3 | B | a bonus-list row | `Frostbite Merit` = [[File:Frostbite Merit Shop 6.png|32px|link=]] Frostbite Merit |
| Skilling Bonus | Refinery | system | 3 | B | a bonus-list row | `Frostbite Merit` = [[Tasks|Merit Shops]] |
| Skilling Bonus | Refinery | text | 3 | B | a bonus-list row | `Frostbite Merit` = Refinery Salt Costs don't scale beyond power output. +1 Salt Per Purch |
| Skilling Bonus | Shiny Chance/Speed | name | 3 | B | a bonus-list row | `Paint Bucket` = [[File:Paint Bucket Icon.png|32px|link=]] [[Breeding|Paint Bucket]] |
| Skilling Bonus | Shiny Chance/Speed | system | 3 | B | a bonus-list row | `Paint Bucket` = [[Breeding]] |
| Skilling Bonus | Shiny Chance/Speed | text | 3 | B | a bonus-list row | `Paint Bucket` = +2%/level Base Shiny Chance. Also unlocks shiny pets at 1st level. |
| Skilling Bonus | Shiny Critters | name | 3 | B | a bonus-list row | `Shiny Chance` = {{Icons|Gold Arcade Ball}} [[Arcade#The_Golden_Ball_Shop!!!|Shiny Chan |
| Skilling Bonus | Shiny Critters | system | 3 | B | a bonus-list row | `Shiny Chance` = [[Arcade#The_Golden_Ball_Shop!!!|Arcade Shop]] |
| Skilling Bonus | Shiny Critters | text | 3 | B | a bonus-list row | `Shiny Chance` = Shiny Chance |
| Skilling Bonus | Shrines | name | 3 | B | a bonus-list row | `Shrine Collective Bargaining A` = [[File:Emporium_Shrine_Collective_Bargaining_Agreement.png|32px]] Shri |
| Skilling Bonus | Shrines | system | 3 | B | a bonus-list row | `Shrine Collective Bargaining A` = [[Jade Emporium]] |
| Skilling Bonus | Shrines | text | 3 | B | a bonus-list row | `Shrine Collective Bargaining A` = Shrines no longer lose EXP when moved around, so you can finally bring |
| Skilling Bonus | Sigil Speed | name | 1 | B | a bonus-list row | `Sigil Supercharge` = [[File:GemP17.png|36px]] [[Gem Shop|Sigil Supercharge]] |
| Skilling Bonus | Sigil Speed | system | 1 | B | a bonus-list row | `Sigil Supercharge` = [[Gem Shop]] |
| Skilling Bonus | Sigil Speed | text | 1 | B | a bonus-list row | `Sigil Supercharge` = +20% Sigil EXP gain per purchase |
| Skilling Bonus | Skill AFK | name | 14 | B | a bonus-list row | `Amarok Card` = {{ItemDisplay|Amarok Card}} |
| Skilling Bonus | Skill AFK | system | 14 | B | a bonus-list row | `Amarok Card` = [[Cards#Bosses|Cards]] |
| Skilling Bonus | Skill AFK | text | 14 | B | a bonus-list row | `Amarok Card` = % Skill AFK gain rate |
| Skilling Bonus | Skilling EXP Gain | name | 6 | B | a bonus-list row | `Crystal Countdown` = {{TalentIcon|Crystal Countdown|Maestro|y}} |
| Skilling Bonus | Skilling EXP Gain | system | 6 | B | a bonus-list row | `Crystal Countdown` = [[Maestro#Crystal Countdown|Maestro Talent]] |
| Skilling Bonus | Skilling EXP Gain | text | 6 | B | a bonus-list row | `Crystal Countdown` = Lowers Skill EXP Req on Crystal/Giant kill |
| Skilling Bonus | Skilling Efficiency | name | 1 | B | a bonus-list row | `Skill Mastery` = [[File:Rift Bonus 3.png|32px]] [[Rift|Skill Mastery]] |
| Skilling Bonus | Skilling Efficiency | system | 1 | B | a bonus-list row | `Skill Mastery` = [[The Rift]] |
| Skilling Bonus | Skilling Efficiency | text | 1 | B | a bonus-list row | `Skill Mastery` = +5% Skill Efficiency for every Skill above 500 |
| Skilling Bonus | Skilling Speed (Tool swing speed) | name | 2 | B | a bonus-list row | `Diamond Honker Chain` = {{ItemDisplay|Diamond Honker Chain}} |
| Skilling Bonus | Skilling Speed (Tool swing speed) | system | 2 | B | a bonus-list row | `Diamond Honker Chain` = [[Keychains]] |
| Skilling Bonus | Skilling Speed (Tool swing speed) | text | 2 | B | a bonus-list row | `Diamond Honker Chain` = % All Skill Speed |
| Skilling Bonus | Smithing EXP | name | 1 | B | a bonus-list row | `Yea I Already Know` = {{TalentIcon|Yea I Already Know|Archer|y}} |
| Skilling Bonus | Smithing EXP | system | 1 | B | a bonus-list row | `Yea I Already Know` = [[Archer#Yea I Already Know|Archer]] |
| Skilling Bonus | Smithing EXP | text | 1 | B | a bonus-list row | `Yea I Already Know` = Start with % EXP filled when you level up an Archer Skill (Smithing, C |
| Skilling Bonus | Trapping EXP Gain | name | 1 | B | a bonus-list row | `Yea I Already Know` = {{TalentIcon|Yea I Already Know|Archer|y}} |
| Skilling Bonus | Trapping EXP Gain | system | 1 | B | a bonus-list row | `Yea I Already Know` = [[Archer#Yea I Already Know|Archer]] |
| Skilling Bonus | Trapping EXP Gain | text | 1 | B | a bonus-list row | `Yea I Already Know` = Start with % EXP filled when you level up an Archer Skill (Smithing, C |
| Skilling Bonus | Trapping Power & Efficiency | name | 3 | B | a bonus-list row | `Trapping Obols` = {{Icons|Silver Obol of Trapping}} [[Obols#Obols|Trapping Obols]] |
| Skilling Bonus | Trapping Power & Efficiency | system | 3 | B | a bonus-list row | `Trapping Obols` = [[Obols#Obols|Obols]] |
| Skilling Bonus | Trapping Power & Efficiency | text | 3 | B | a bonus-list row | `Trapping Obols` = Trapping Power and AGI |
| Skilling Bonus | Utility | name | 2 | B | a bonus-list row | `Miniature Soul Apparatus` = [[Construction#Utilities|Miniature Soul Apparatus]] |
| Skilling Bonus | Utility | system | 2 | B | a bonus-list row | `Miniature Soul Apparatus` = [[Construction]] |
| Skilling Bonus | Utility | text | 2 | B | a bonus-list row | `Miniature Soul Apparatus` = Automation Station upgrade. Gives remote access to all Worship Totems  |
| Skilling Bonus | Utility & Minigame | name | 1 | B | a bonus-list row | `Fuscismatia` = {{ItemDisplay|Fuscismatia}} |
| Skilling Bonus | Utility & Minigame | system | 1 | B | a bonus-list row | `Fuscismatia` = [[Pendants]] |
| Skilling Bonus | Utility & Minigame | text | 1 | B | a bonus-list row | `Fuscismatia` = 30 Purple Depth |
| Skilling Bonus | Worship Power & Efficiency | name | 2 | B | a bonus-list row | `Worship Obols` = {{Icons|Silver Obol of Worship}} [[Obols#Obols|Worship Obols]] |
| Skilling Bonus | Worship Power & Efficiency | system | 2 | B | a bonus-list row | `Worship Obols` = [[Obols#Obols|Obols]] |
| Skilling Bonus | Worship Power & Efficiency | text | 2 | B | a bonus-list row | `Worship Obols` = Worship Power and WIS |
| Skilling Bonus | Worship Tower Defense | name | 14 | B | a bonus-list row | `Dream_Upgrade_6` = {{Icons|Dream_Upgrade_6|64|Equinox|text=Slow Roast Wiz}} |
| Skilling Bonus | Worship Tower Defense | system | 14 | B | a bonus-list row | `Dream_Upgrade_6` = [[Equinox]] |
| Skilling Bonus | Worship Tower Defense | text | 14 | B | a bonus-list row | `Dream_Upgrade_6` = +% tower dmg every second for all towers in worship, resets when a new |
| Skilling | catching | area | 1 | G? | resource area | `Bug11` = {{Area|Equinox Valley}} |
| Skilling | catching | wikiName | 13 | W | article names | `Bug1` = Fly Nest |
| Skilling | choppin | area | 1 | G? | resource area | `Tree11` = {{Area|Equinox Valley}} |
| Skilling | choppin | wikiName | 4 | W | article names | `Tree11` = Equinox Willow Tree |
| Skilling | mining | area | 1 | G? | resource area | `Marble` = {{Area|Equinox Valley}} |
| Skilling | mining | wikiName | 12 | W | article names | `Copper` = Copper Vein |
| Sneaking | emporium | description | 1 | R |  | `Deal Sweetening` = Earn +25% more [[File:FarmCropBean.png|20px|link=]] Magic Beans from t |
| Sneaking | emporium | note | 17 | R |  | `MSA Expander I` = [[Automation Arm|MSA]] now gives +1% [[Farming]] EXP bonus per 10 tota |
| Star Signs | constellations | notes | 49 | W | map positions | `A1` = Top Right, in the tree. This one is sometimes covered by buffs/the que |
| Star Signs | signs | 1 | 81 | W | the wiki's numbering (1a, 10B) | `The Book Worm` = 1 |
| Star Signs | signs | 5 | 18 | R | remarks | `The Book Worm` = Intially unlocked. |
| Summoning | whiteBattles | Enemy | 1 | W | rename | `Pablo and his Plump Piggies` = Piggo |
| Talent | TalentNote | max | 18 | G? | level caps; template: 'the talent's own data does not carry' | `American Tipper` = 396 |
| Talent | TalentNote | note | 96 | R |  | `360 Noscope` = '''Note, not actually a 360 degree shot. It is a long range (450) forw |
| Talent | TalentNote | page | 1 | W |  | `Happy Dude` = Journeyman |
| Talent | TalentNote | source | 27 | G? | per row: Library, merit shop, quest, chat code | `American Tipper` = VIP [[Talent Book Library|Talent Library]] for 5 Library Books. |
| Tasks | TasksNote | note | 112 | R | requirements, merit amounts, hints | `Blunder Hills|Faceless Deathma` = Kill 2,000 Monsters |
| Tesseract | upgrades | bonus | 3 | G | na.ArcaneUpg text | `Wand Drops` = Mobs can drop Arcanist Weapons up to {{GameCalculator|id=bonus5|formul |
| Tesseract | upgrades | image | 1 | W | picture, link, position or mark | `Arcanist of All Trades III` = [[File:ArcaneUpg57.png|link=]] |
| Tesseract | upgrades | max | 1 | G | na.ArcaneUpg | `Arcanist of All Trades III` = 5 |
| The Rift | bonuses | after | 1 | R |  | `Sneak Mastery` = {{SkillMasteryTable|Sneak|collapsed=yes}} |
| The Rift | bonuses | description | 2 | W | W34 decision 29 | `Skill Mastery` = No in game description. Gain various account wide bonuses based on eac |
| The Rift | bonuses | link | 12 | W | picture, link, position or mark | `Trap Box Vacuum` = Trapping |
| The Rift | challenges | name | 1 | W | W34 | `41` = [[Ghost (Event)|Ghost]] |
| The Rift | challenges | picture | 1 | W | picture, link, position or mark | `41` = [[File:Ghost (Event) Idle.gif|40px]] |
| Tome Bonus | bonuses | bonus | 15 | W | icons | `page 0` = {{Icons|Tome Bonus Purple|24|text=Purple Tome Pages}} |
| Tome Bonus | bonuses | source | 21 | G? | unlock source | `page 0` = Unlocked by default |
| Tome | TomeNote | display | 94 | L | na.Tome names with links | `Best Bravery Monument Round` = Best [[Bravery Monument]] Round |
| Tome | TomeNote | note | 44 | R |  | `Average kills for a Crystal Sp` = This tracks your Crystal Mob spawn chance! While this is capped at 1 i |
| Upgrade Vault | upgrades | note | 29 | R |  | `Natural Talent` = These talent points are just for the 1st Tab. |
| Upgrade Vault | upgrades | upgrade | 1 | W | formatting | `Schoolin' the Fish$` = [[File:Upgrade_Vault_Schoolin%27_the_Fish.png|link=]]<br><h6>Schoolin' |
| Weekly Battles | items | also | 2 | W | W34 decision 29 | `Gold Food` = (in-game) |
| Weekly Battles | tasks | description | 5 | G | na.WeeklyTASK | `18` = Requires {{Numdisplay|100000}} [[Crabcake|Crabcakes]] Kills |
| Weekly Battles | ui | raw | 1 | W | picture, link, position or mark | `before Galaxy UI` = {{UI/row|Default UI|—}} |
| Worlds | features | anchor | 6 | W | picture, link, position or mark | `Froggy Fields/Colosseum` = Dewdrop Colosseum |
| Worlds | features | hide | 17 | W | picture, link, position or mark | `Forest Outskirts/Forest Soul` = 1 |
| Worlds | features | img | 130 | W | picture, link, position or mark | `Blunder Hills/Furnace` = [[File:Forge.gif|link=Forging]] |
| Worlds | features | info | 119 | W | the wiki's feature descriptions | `Blunder Hills/Furnace` = Convert Ore to Bars |
| Worlds | features | name | 107 | W | the wiki's feature names, some game NPC names | `Blunder Hills/Furnace` = [[Forge]] |
| Worship | ranks | name | 17 | W | labels | `0` = Normal |
| Worship | sizes | notes | 4 | R |  | `Zoomo` = Fast but fragile and spawn in large groups |
| Worship | sizes | speed | 4 | W | labels | `Zoomo` = High Speed |
| Worship | totems | totem | 8 | W | the wiki's totem names (game: none found) | `1` = Goblin Gorfest |

## Notes in article calls

- The Caverns: `Caverns` `note6=` '''Capped at 14'''
- The Caverns: `Caverns` `note1=` if you dont have [[Pets{{!}}King Doot pet]]<br>Get the link bonuses from these gods(can pi
- The Caverns: `Caverns` `note4=` starts at 12% and caps at 32% (lvl 7)
- The Caverns/Glowshroom Tunnels: `Caverns` `note2=` This decreases each time an opal is found.
- The Caverns/Glowshroom Tunnels: `Caverns` `note4=` (1/4 of C)
- The Caverns/Glowshroom Tunnels: `Caverns` `note6=` (1/16 of C)
- The Caverns/Glowshroom Tunnels: `Caverns` `head5=` Cap{{Tooltip|Bonuses that multiply the bonuses from monuments such as Cosmo or the bonuses
- The Caverns/Shallow Caverns: `Caverns` `head5=` Cap{{Tooltip|Bonuses that multiply the bonuses from monuments such as Cosmo or the bonuses
- The Caverns/Underground Overgrowth: `Caverns` `head3=` Req{{Tooltip|In order to obtain the listed rupie, this amount must be held|*}}
- The Caverns/Underground Overgrowth: `Caverns` `head5=` Cap{{Tooltip|Bonuses that multiply the bonuses from monuments such as Cosmo or the bonuses

## Free-text remarks, read note by note (decision 1: values and rules)

Classes: **V** a value the code holds; **Rl** a rule the code applies, readable
as a number, step, cap, chance or list; **T** the game's own text; **W** the
wiki's own (strategy, places, controls, explanations of names). A behaviour
that emerges from play and is no code expression (a preset quirk, a hitbox)
is W.

| Group | Notes | Split | Where the code holds it |
|---|---|---|---|
| Talent `note` | 96 | W 16, V 3, Rl 77 | level-cap boosters (Bliss N Chips, merit shops, bubbles): the talent max formula beside `TalentCalc`; class skill lists ("Archer Specialized Skills"); skills counted; per-N-levels steps (Meteor Shower +1 per 10, Daggerang +1 per 30); formula shape (log10, breakpoints, hidden caps); attack data (`ActiveTalentRepo`); Upgrade Vault links; enhancement unlocks (`TalentEnhancementRepo`) |
| Talent `max` | 18 | V 18 | talent max levels (`TalentRepo`, `TalentCalc`) |
| Talent `source` | 27 | V 27 | Library VIP shelf (`TalentLibraryVipRepo`), merit shops (`TaskShopUpgradeRepo`), quests, chat codes |
| Tasks `note` | 112 | V 49, W 63 | 30 tier thresholds already drawn by the task table (`TaskRepo`); merit effects and unlocks (`TaskShopUpgradeRepo`); achievement counts (`db.RegAchieves`); the rest hints |
| Quest `note` | 118 | V 14, W 104 | level and class requirements (`MainQuestRepo`); the rest hints, places, videos |
| NPC `note` | 73 | V 6, W 67 | NPC prices and level requirements; the rest places and introductions |
| Tome `note` | 44 | T 35, W 9 | `na.Tome`'s explanation column (`TomeLineRepo`, a new field) |
| Upgrade Vault `note` | 29 | T 26, W 3 | the screen's hint, `this._DT1` by `this._GenINFO[166]` (a new code fact) |
| Caverns justice `note` | 20 | Rl 18, W 2 | case conditions in `na.HolesInfo` and the case code |
| Caverns `approve`/`reject` | 30 | V 30 | case outcomes, `na.HolesInfo`, `na.HolesBuildings` |
| Caverns `text`/`description`/`challenge` | 16 | T 4, W 12 | case text in `na.HolesInfo` (`JusticeCaseRepo` draws it; the notes replace it); the Gambit lines are in no part of the bundle |
| Star Signs `5` | 18 | V 5, Rl 7, W 6 | initial unlocks, level conditions (Major signs), Gum Drop's candy chances |
| Sneaking emporium `note` | 17 | Rl 17 | emporium upgrade effects (`NinjaUpg` and its callers) |
| Guilds tasks `notes` | 14 | Rl 5, W 9 | boss lists, what counts (`GuildTaskRepo`'s callers) |
| Alchemy (Kazam, shops, vials, gift) | 16 | Rl 5, W 11 | bubble caps in the bubble formulas |
| Card Pack `note` | 7 | Rl 7 | guaranteed-card conditions in the card-pack code |
| Laboratory `after` | 5 | Rl 4, W 1 | node and chip rules |
| Killroy Rooms and Shop `note` | 8 | Rl 8 | `KillroyRoomUpgradeFacts` formulas; shop caps |
| Drop Rate equipment `note` | 7 | V 7 | item sources (`ItemSource`) |
| Coral Reef kid `after` | 1 | Rl 1 | the King Doot swap |
| Orion, Poppy, Bubba, Multi Meritocracy text | 4 | Rl 4 | the mega multipliers and the doubled crystal mobs |
| Sailing, Skill Mastery `display` | 3 | Rl 3 | account-wide captain, trophy slots, coral |
| Dungeon jobs, Classes masters, Construction, Grimoire, Worship sizes, Event Shop, Gaming, Rift, Weekly items, Skill Mastery marks, Atom | 51 | W 51 | |

## Plan of new fields, facts and repositories

Each batch: repositories and facts with their tests, then the subject
publishing the field, then the module drawing it and the note deleted, page
set by page set with the maintainer's go. Every note converted carries its own
code line in its batch, in the declaration's `at=` anchor.

1. **The game's own text** (T, 81): `TomeLineRepo` gains the explanation
   column; a new fact for the Upgrade Vault hints. Done and published
   2026-10-12: 43 Tome and 29 Upgrade Vault notes removed. The 4 Caverns case
   texts go with the case outcomes (batch 3).
2. **Values the tables already draw**: done and published 2026-10-12, notes
   only: 41 Tasks notes (tier thresholds, merit amounts per purchase) and 8
   Dungeons gear unlocks removed; 2 Tasks notes reduced to the rule they add.
   Measured on the data and the render: the master class tasks, Equinox total
   levels, Flurbo talent level requirements, Tesseract maxes, Gallery grade
   names and the Avast tier costs (a price typed on the article) are not in
   the data, and move to batch 3. Equinox dreams' notes are the game's text
   with the wiki's links (L).
3. **Values needing a new field or fact**: done and published 2026-10-12:
   Dungeon Items' unlocking achievement and its world (80 notes removed;
   `DungeonItemRepo` held the achievement, its world added). The Gallery's
   grade names are the wiki's own: the game names grades only inside artifact
   texts, and ties only Featured to a multiplier. Equinox upgrades' most
   levels (new fact `equinox_upgrade_max`): 13 notes lose their Total Levels
   line, 2 removed. Talents (decision 5, facts `talent_max_routes` and
   `library_book_max`): 14 talents take their route and most level from the
   game (5 merit shop, Dream Cloud #5, Upgrade Vault, 7 VIP shelf at 230 +x);
   28 note arguments removed, 1 cut. Quest level gates (the `LevelReq` line
   leading to a quest): 27 quests on 1.22, published in their requirements;
   9 quest notes removed, 1 cut. Merit recipes (new fact
   `merit_recipe_unlocks`): the six boss merits list each purchase's recipe;
   6 Tasks notes removed. The Tesseract note removed (no most in the game).
   Star signs (new fact `starting_star_signs`; the screen's font 75 draws `&`
   as `>`): 10 notes removed. Gum Drop's candy odds and Blue Hedgehog's ring
   are still to read. The master class tasks are four rule
   traces and move to batch 4. The Tesseract's All Trades III `max=5` is its
   cost type misread (its max is 999999, none). The Flurbo shop's own unlock lines (new fact
   `flurbo_shop_locks`): 4 talent notes removed, the composed "Buy ..." and
   "None" replaced. The Avast tier costs need a town shop repository
   (`ShopNames`, `ShopQTY`; the buy price is a rule of the shop code: 14,000
   for a 3,500 sell price) and wait for it. Still to do: quest and NPC requirements, star
   sign conditions and Gum Drop's chances, Caverns case outcomes, Dungeon
   Items' achievement and world, Breeding unlocks, Arcade dice ranges, guild
   task rotation, resource areas, Tome Bonus sources.
4. **Rules** (Rl): talents first (level-cap boosters, skill lists, per-N-level
   steps, formula shapes, attack data), then Caverns justice conditions,
   Sneaking emporium, card packs, Kazam caps, Killroy, Laboratory, megas.
5. **Card titles** (decisions 2, 3): done and published 2026-10-12: Bonus
   Ballot untitled, Territory Fights titled by the game's group names; the
   Classes masters table draws no titled cards and is left. Was: Bonus Ballot `title = false`; Breeding
   territories from `na.TerritoryInfo`'s names; Gallery grades from the
   screen's grade names; every note-titled table checked by render.
6. **Article calls** (decision 4): done and published 2026-10-12: the 10
   notes on Data:Caverns Notes (6 row notes, 4 footers), Module:Caverns reads
   them there, the four articles' calls carry none. Was: the 10 Caverns notes moved to
   `Data:Caverns Notes`, drawn as lines under their tables; the module stops
   taking `noteN=` and `headN=` tooltips.
7. **Bonus lists** (B): after W40 merges, each notes row traced into
   `StatBonusRepo` and drawn in its family; what stays is headed "Not yet read
   from the game".
8. **The check**: `notes_audit.py` rebuilt on the declared subjects
   (`core/wiki/notes.audit`): it fails on a note whose group this survey
   classes G, V, T or Rl, and runs over every notes page at the end.

Left as they are: the wiki's own (W, 1,449 plus 349 remarks); game text with
the wiki's links (L, 116: a link is the wiki's, by the notes rule); buff types
(W40's); Pet Mart (W42's).

## Published together on 2026-10-13, with one go (was: pending wiki changes)

Each is built on the live page when the upload is prepared.

- Avast, Bankruptcy Ho! (new fact `shop_task_purchases`, the shop's price
  rule): `Module:Tasks/data.json` (`tier_cost`, `total_cost`);
  `Module:Tasks` task layout draws them under the description; `Data:Tasks
  Notes` loses the 10 Avast notes; `Tasks/Yum Yum Desert` loses its
  `{{#vardefine:price|14000}}` line.
- Achievement Hunter / Cowboy / Inuit and the later worlds' achievement
  tasks (new fact `achievement_tasks`: task 7 of world `t // 70` counts the
  completed achievements among the first 420, filler rows left out):
  `Module:Tasks/data.json` (`achievements` on that task's tiers);
  `Module:Tasks` task layout draws "There are N <world> achievements." under
  the description; `Data:Tasks Notes` loses the 3 "There are currently N"
  notes (Frostbite Tundra's said 49; the game counts 50).
- Gum Drop, Gum Drop Major and Blue Hedgehog (new fact `star_sign_drops`:
  a claim of 7.9+ hours rolls the sign's chance, then 80 / 17 / 2.5 / 0.5% for
  the 1 / 2 / 4 / 12 HR candy; Major 39.8+ hours, 60 / 22 / 18% for 2 / 4 / 12
  HR; the ring one kill in 1,000,000): `Module:StarSigns/data.json`
  (`candyHours`, `candy`, `drop`, `dropOneIn`); `Module:StarSigns` draws them
  under the bonus; `Data:Star Signs Notes` loses Gum Drop's note (its
  97 / 2.5 / 0.45 / 0.05% is not the game's) and Blue Hedgehog's is cut to
  "The ring cannot drop from AFK kills."
- `Data:Talent notes` loses the Source of Exp Converter and Beginner Best
  Class: the card's Source already lists the game's book for each (quest The
  Impossible Task from Glumlee; quest Becoming the Best Beginner from
  Rocklyte), and the quests' level requirements are published.
- Level caps raised by other talents (new fact `talent_cap_boosters`, the
  `SkillLevelsMAX[t] = 100 + ...` assignments): `Module:Talent/data.json`
  (`capRaisedBy`, 12 talents); `Module:Talent` draws "Max level raised by"
  and the talents' icons on the card; `Data:Talent notes` loses the "Level
  cap boosted by" text of those 12 talents' notes (13 notes: Happy Dude has
  two), each note going where nothing else is left.
- Bonus lists (`.claude/scratch/W43/bonus_rows.json`): 26 rows the notes add
  are bonuses the list already draws from the game under the game's name
  (Orion Bonuses = Orion Bonus (Drop Rate), Monument of Bravery = Bravery
  Monument (Cooking Speed), Land Ranks = Seed of Loot, ...): the notes pages lose them (Drop Rate 7,
  Skilling Bonus 18, 3D Printer 1). `Module:Bonuses` heads the family the
  notes add "Not yet read from the game" (was "From the notes"). The other
  208 rows are bonuses `StatBonusRepo` does not trace yet; 59 of them sit
  in lists that name no stat (Skill AFK, Forging, Worship Tower Defense,
  Crafting, DNA Gains, ...), which no stat of the bot covers.
- Talent books the code hands over (new fact `talent_book_conditions`): the
  miniboss books (the monsters, the merit row, 5% each, +30% per purchase),
  the island shops' books (Trash, Rando, Shimmer at 1.1%) and the chat
  phrase: `Module:Talent/data.json` (a book's `monsters`, `meritWorld`,
  `meritRow`, `perPurchase`, `island`, `phrase`); `Module:Talent` draws them
  in the card's Source line; `Data:Talent notes` loses the Source of Frothy
  Malk, Just Exp, Cardiovascular!, Pulsation, Filthy Damage, Rando Event
  Looty, Dummy Thicc Stats and Toilet Paper Postage (8).
- Tick Tock's Liquid Shop book (the shop's own row 4, Star Book): the book
  carries its first price and its liquid (`cost` 50, `liquid` 1, the Alchemy
  data's numbering); `Data:Talent notes` loses the price from Tick Tock's
  Source and keeps the Dream Cloud sentence (the code's 101-204 roll reads
  `WeeklyBoss.d_8`, not yet tied to a cloud). Roll Da Dice and Attacks On
  Simmer lose their Source: the card lists the game's drops (every Blunder
  Hills monster, ore and tree, and Amarok).
- Justice cases (new fact `justice_rules`, rules as structured fields, decision
  6): `Module:Caverns/data.json`'s `justiceCases` rows gain `appears` (each
  pick that can bring the case, its tests as atoms), `redrawn` (the tests
  under which a draw of it is drawn again; empty: never drawn at random) and
  `changes` (what a verdict on it changes beyond its effects: currencies by
  letter, marks by name, with chances); a new `justiceChanges` table holds the
  changes no one case makes (a speaker's arrival under a mark, each case's
  turn). `Module:Caverns` words the atoms (currencies by `justiceCurrency`,
  a mark by the cases that set it) and says "can be approved without the
  coins" where a case costs coins and checks none. `Data:Caverns Notes`
  loses 19 of the 20 Justice notes (12, 13, 14, 15, 23, 24, 25, 26, 29, 48,
  55, 58, 59, 60, 61, 62, 63, 72, 86); 28's riddle answer is the wiki's.
- Jade Emporium (new fact `emporium_unlocks`, and `MsaBonusFacts`):
  `Module:Sneaking/data.json`'s emporium rows gain `labBonus` (the four
  Matrix upgrades), `island` and `artifacts` (Brighter Lighthouse Bulb: The
  Edge's four), `jewels` (Laboratory Bling: the three Pure Opal jewels) and
  `msaPerTenWaves` (MSA Expander I-III: 1.75, 2 and 1.5 per ten waves; the
  notes said 1). `Module:Sneaking` draws them under the description;
  `Data:Sneaking Notes` loses those 9 notes and Sovereign Artifacts' (the
  artifacts table holds each form's amount). Sailing's islands read The
  Edge's raised count from the same fact in place of a constant.
- Left on `Data:Sneaking Notes` (7): Revenge of the Pickle (the miniboss HP
  rule, x1.1 per BoneJoePickle in the inventory, is read in the monster's
  init for every `NinjaInfo[30]` miniboss with no emporium test: it belongs
  with the minibosses' data, not this row), Level Exemption and the two Gold
  Food Beanstalk upgrades (rules of the stamp and golden food formulas), New
  Critter (`OptionsListAccount[47] = 11`, not yet tied to the critters), New
  Bribes, and Crop Depot Scientist (the NPC's place: the wiki's).
- Killroy: `Data:Killroy Notes` loses the 6 room notes and shop offer 15's:
  the rows already carry each upgrade's formula with its terms (run time
  `100 + L`, Talent Point drops on the points already had, the skull chance's
  `min(0.25, ...)`, the drop rooms' chances) and offer 15's curve
  `0.1 L / (200 + L)` to +0.1x. Left: offer 5's weekly cap of 500 balls
  (not yet read).
- Card packs: `Module:CardPack/data.json`'s odds rows gain `states`, a card's
  chance under each player state its outcomes test (a card's level by the
  card's name, an account slot with its confirmed save-index name), read from
  `CardPackFacts`' outcome states; `Module:CardPack` draws them under the
  card. `Data:Card Pack Notes` loses the 4 notes of packs 1-3. Left: pack 4's
  2 notes, whose test reads `OptionsListAccount[71]`, labelled "Dungeon XP"
  only as a proposal (the notes say Dungeon Credits, which is slot 72).
- Bubble caps (new fact `bubble_caps`: a bubble's total capped where it is
  read, `Math.min(N, ...)` or `Math.max(M, 1 - .../100)`): `Module:Alchemy/
  data.json`'s bubble rows gain `cap` (10 bubbles: the four Bargains 95,
  Royal Riches 50, Anvilnomics 90, Startue EXP 50, Undeveloped Costs 95
  shared with its vial, Gifts Abound 35, Codfrey Rulz Ok 20) and
  `capSharedWithVial`; `Module:Alchemy` draws "Counts up to N%". `Data:Alchemy
  Notes` loses 4 of the 5 Kazam notes; Prowessessary's (a prowess rule with
  the Post Office's exception) is left.
- Megas: `Module:Orion/data.json` and `Module:Poppy/data.json` publish the
  last mega's `repeat_step` beside `repeat_first` (`MegaRewardFacts`: 6x then
  +0.5x per further Great Mega Reset; 3.5x then +0.25x); the modules draw the
  step. `Data:Orion Notes` and `Data:Poppy Notes` lose their one note each.
- Coral Kid (new fact `coral_kid_swaps`): `Module:CoralReef/data.json`'s
  kid row 0 gains `withCompanion` (King Doot) and `textWithCompanion` (the
  text the screen shows that companion's owner: "unlocking Ballthezar who
  increases Gold Ball gain by 50%!"); `Module:CoralReef` draws it under the
  text; `Data:Coral Reef Notes` loses the kid's after-note.
- Talents' stats (from `StatBonusRepo`, the formulas W40 traced): every
  talent row of `Module:Talent/data.json` that a stat's formula reads gains
  `feeds` (each stat once per bonus; 220 talents); `Module:Talent` draws
  "Adds to:" on the card. `Data:Talent notes` loses the skill lists of Active
  Afk'Er, Brute Efficiency, Elusive Efficiency, Focused Soul, Idle Skilling,
  Inner Peace, Smart Efficiency, Tempestuous Emotions, Right Hand of Action,
  Left Hand of Learning and Happy Dude's second note (11); where a note and
  the formulas differ the data follows the formulas (Active Afk'Er feeds
  Choppin AFK only; Tempestuous Emotions also feeds Construction EXP).
  Idle Skilling's pointer to the crossover event stays (the wiki's).
- Talent enhancements (new fact `talent_enhancement_thresholds`, `TalentEnh`'s
  `N <= getbonus2(1, 49, -1)` tests): the 10 enhanced talents' rows gain
  `enhancedAt` (Enhancement Eclipse's first bonus, 25 to 250, the best across
  the account's characters); `Module:Talent` draws it beside the
  enhancement. `Data:Talent notes` loses Enhancement Eclipse's table note.

## Left after the tracing (rules each held in their own actor or event code)

- Talents (about 40): attack behaviour, the "+1 target/meteor/bounce every N
  levels" steps (each in its attack's own script; `ActiveTalentRepo`'s
  unnamed `K`, `D`, `s` are not the steps), durations, log10 and breakpoint
  shapes, the Upgrade Vault links (Mini Fireball, Piercing Arrow, Whirl), the
  preset rules (Blocky Bottles, Colloquial Containers), Crystal Countdown's
  and Skillage Damage's skill counts, Polytheism, Speedna, Godly Creation's
  bribe, Printer Go Brrr, Tenteyecle. The wiki's own among them stay
  (Coin Toss, Crazy Concoctions, Cranium Cooking, Bubble Breakthrough,
  Bored To Death, Dungeonic Damage, Robbinghood, Void Trial Rerun's warning,
  Arcane Crystals' and It's Your Birthday's links).
- Guild tasks (5): what counts is in 37 `TaskProgress(w, t, "Guild", n)`
  calls inside different event handlers; reading them needs a label per
  handler.
- Laboratory (5): the chips' "cannot be doubled" and the nodes' rules.
- Megas, Meritocracy, Bubba (2): Multi Meritocracy 15's doubled crystal mobs,
  More Sides' `$` (the highest roll).
- NPCs (3): appearance conditions in each NPC's scene code.
- Sailing (2), Skill Mastery (1): The Endercaptain's account-wide line, the
  Deathskull's gallery slot, Sneak 5's coral.
- Emporium (7), Killroy offer 5 (1), card pack 4 (2), Kazam Prowessessary
  (1), Tick Tock's Dream Cloud sentence, Toilet Paper Postage's cap (as above).
- The wiki's own: Justice 28's riddle, the master class how-tos (3), the
  Skill Mastery `(P)` marks (7).

Published 2026-10-13 with the maintainer's go: the Changes page
(`User:BigCoight/sandbox/Notes From The Game/Changes`), 10 data pages, 11
modules, 14 notes pages and `Tasks/Yum Yum Desert`, each on the live revision
its draft was built on; every page using a changed module purged; the
changed articles render with no error and no stray note.
