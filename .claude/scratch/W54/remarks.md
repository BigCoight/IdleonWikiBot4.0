# Rule remarks traced (2026-10-14, 1.22)

Verdict per note: **drawn** (now a field: the note goes), **repeats** (the data held it: the note goes),
**wrong** (contradicts the game: the note goes, the data shows the game's), **kept** (with the place
searched or why it is the wiki's).

## Talents (Data:Talent notes)

| Talent | Field | Verdict | Where |
|---|---|---|---|
| Daggerang, Shockwave Slash, Lightning Barrage, Radiant Chainbolt, Homing Arrows, Floor Is Lava, Refinery Throttle, Auspicious Aura, Tornado (duration) | note: step | repeats | the talent's `intervalAdd` scaling (x1 + floor(L / x2)) |
| Meteor Shower | note: "+1 meteor every 10 levels" | wrong | bonus 2 is `intervalAdd 10, 7`: every 7 levels |
| Chaotic Force | note: 45/40/15% | wrong | `if(499==e)`: 45% Mini Fireball, 33% Floor Is Lava, 22% Tornado (`casts`) |
| Tenteyecle | note: step, cap 4 s | repeats, drawn | `Math.min(4, GetTalentNumber(2,483))` (`bounds`) |
| Printer Go Brrr | note: +1 hour/40, 70% cap | repeats, drawn | `Math.min(GetTalentNumber(2,32),70)` |
| Blood Marrow | note: cap at level 294, formula | drawn | `Math.min(1.012, 1+b/100)`: bonus at most 1.2 (`bounds`) |
| Pirate Flag | note: 6 minutes | drawn | `AddBuffType(318,360)` (`buff`) |
| Uwu Rawrrr | note: 30 seconds | drawn | `AddBuffType(302, ceil(30*(1+Some Commandments/100)))` |
| Copper Collector, Leaf Thief, Meat Shank, Overclocked Energy, King Of The Remembered | note: log10 | drawn | the talent screen's total (`screenTotal`) |
| Wired In Power | note: floor(lab level / 10) | drawn | `screenTotal` steps of 10 |
| Crystal Countdown | note: skills counted | drawn | `KMexpreq = randomInt(1,9)`, Lv0 slots (`skills`) |
| Polytheism | note: second god by last digit | drawn | `SkillLevels[505] mod 10` (`godByLevelModulo`) |
| Toilet Paper Postage | note, max | drawn | `SkillLevelsMAX[625]` (`capFrom`) |
| Book of the Wise, Fist of Rage, Quickness Boots | max 200 | drawn | 100 + three boosters' levels, no top (`capBase`, `capRaisedBy`) |
| Tick Tock | source | drawn | the Liquid Shop's draw (`books`, `dream`) |
| Knightly Disciple | note: shockwave levels | kept | found: a shockwave at 0.2 + 4.3 s each, ceil((bonus + 20 enh) / 4) of them; no anchor isolates the actor from a second written the same way |
| Speedna | note: thresholds, display bugged | kept | stat: `floor(min(speed-1,10)/.15)`; the screen's total divides by 15 without a floor (`screenTotal` linear 15): the note describes the game's display |
| Tornado | note: 6 tics a second | kept | the tick is in the tornado's actor; not found as an expression |
| 360 Noscope, Acme Anvil, Action Frenzy, Big Pick, Blocky Bottles, Bored To Death, Boss Battle Spillover, Bubble Breakthrough, Coin Toss, Colloquial Containers, Cranium Cooking, Crazy Concoctions, Dimensional Wormhole, Divine Intervention, Dungeonic Damage, Energy Bolt, Firebomb, Flatulent Spirit, Flax Instastring, Godly Creation, Happy Dude, Imbued Shockwaves, Log On Logs, Maestro Transfusion, Magic Shortbow, Mega Mongorang, Monster Decimator, One Step Ahead, Orb Of Remembrance, Plunder Ye Deceased, Precision Power, Raise Dead, Robbinghood, Skillage Damage, Smeltin' Erryday, Species Epoch, Teleport, Unending Loot Search, Void Trial Rerun, Worming Undercover, Yea I Already Know, You're Next, Idle Skilling, Its Your Birthday, Arcane Crystals, Mini Fireball, Piercing Arrow, Whirl | note | kept | behaviour in each attack's actor, controls, strategy, presets or links (W43's survey) |

## Other systems

| Page | Row | Verdict | Where |
|---|---|---|---|
| NPC Woodsman | note: Lv. 5 Choppin | wrong | actor check: first character's class level 11 (`appears`) |
| NPC Nebulyte | note: level 100 Maestro | wrong | actor check: Maestro, Voidwalker, Infinilyte; talks from level 150 (`appears`) |
| Killroy shop 5 | caps at 500 balls a week | drawn | 50 purchases a week, "Come back next week!" (`weeklyLimit`) |
| Card Pack 4 | 50%, 10k credits, Silver | repeats | the card's `states` (Dungeon XP > 10,000, card level < 3), drawn by Module:CardPack |
| Laboratory No Bubble Left Behind | levels 2-10000, 10 a day | drawn | `NBLB_bubbleQTY`, the pick loop (`lab_bubble_levels`) |
| Laboratory Omega chips | passive not doubled | kept | the doubling adds into `CardBonusS` for slots 0 and 7; where passive bonuses are read was not found |
| Caverns Bell 0 | ring bonuses | drawn | `HolesInfo[59]` (`bellBonuses`) |
| Caverns Bell 2 | base chances | drawn | `BellMethodsNewODDS` (`bellOdds`) |
| Caverns harp strings 2, 4, 6 | opal odds, 1/4, 1/16 | drawn | `HarpOpalOdds`, `HarpNoteProduced / 4^t` (harp `rules`) |
| Caverns lamp wishes (5) | multiplicative/additive | kept | the bonus data's `stacks` holds it; the Caverns table does not draw it |
| Caverns schematics 6, studies 4, majiks2 1 | caps, ranges | kept | the notes page's row keys do not match the tables' rows; not traced |
| Guilds tasks | rotates (20) | kept | the server draws guild tasks (`GuildTasks`); no draw in the bundle; the fixed ones are the first three of each list |
| Guilds tasks | what counts (5) | kept | 37 `TaskProgress(w,t,"Guild",n)` calls in their events |
| Tasks Merit Shop | 4-40% key drop | repeats | merit row 5: 4% a purchase, 10 purchases |
| Equinox upgrades | Dreams, Liquidvestment, Laboratory Fuse, Voter Rights, Slow Roast Wiz, Food Lust, Hmm... | repeats | the upgrade's own text, per level and max level |
| Equinox upgrades | Matching Scims, Shades of K, Equinox Resources, Metal Detector, Equinox Symbols | kept | explanations and links |
| Sneaking emporium | Level Exemption, Crop Depot Scientist, Deal Sweetening, New Bribes | kept | explanations, places, links |
| Sneaking emporium | Gold Food Beanstalk, Revenge of the Pickle, Supersized, New Critter | kept | not traced |
| Alchemy, Star Signs, Quests, Tasks, Dungeon jobs, Classes masters | hints | kept | not traced |
