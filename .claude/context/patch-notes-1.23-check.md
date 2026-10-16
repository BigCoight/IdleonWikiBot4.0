# Patch notes 1.23 check (1.22 -> 1.23)

Sources: generated/exported/latest/changelog.md and its data/ and logic/ pages, generated/sections/1.22 vs 1.23. The archive folder for 1.23 (archive/a2657944c1f9) holds only data/rules JSON, no bundle JS, so code was checked through the logic changelog only. The 1.23 section RANDOlist[61] carries the game's own patch-notes text, which matches these notes. That is the same source as the notes, so it is not counted as evidence.

| # | Note (short) | Verdict | Evidence |
| --- | --- | --- | --- |
| 1 | Luminous Menagerie: 25 missions, 25 unlocks, 25 bonuses | Partly | Research[56] has 25 unlocks and Research[57] has 25 bonuses (Research EXP, forge speed x, Minehead/Sushi/Jelly Op Doublers). Mission rows 52-55 have 33 columns, not 25. Verisimilitude artifact tier (ArtifactInfo +[15][16] "seventupled"), Nightmariner boats, Coral Kid Singularity and the Spelunk shortcut are in the unlock text. No auto Cooking Ladle or page-reading unlock text found. The Palette and Exotic Market bonuses are Black Stars and Organic Labels, not "Doublers". New logic MenagerieStuff, 50 rules; new save key Menagerie |
| 2 | New monster and map: Magni Pufferfin, Molten Edge | Partly | w7b10 already existed in 1.22 with map "fillername". 1.23 names map 324 "Molten Edge" (MapDispName, MonsterMapRepo), raises HP and EXP, and links 323 -> new scene uAquaB10. The only new monsters are Burned Tunnel (Spelunking6 / SpelunkingCard6) |
| 3 | Magni Pufferfin card: passive Lumi gains | Confirmed | CardRepo J22: effect "+{% Drop Rate Multi" -> "+{% Lumi Hourly Gains (Passive)", bonus 1 -> 5 |
| 4 | New Coral Reef fish, new map 15 away | Partly | _scenes +1 (uAquaB10), MapLayout uAquaB10 new, SceneTransitions 323 -> uAquaB10. The Research text says "15 maps away". CoralReefFishRepo shows 5 rows as "added whole", so new fish cannot be told from old |
| 5 | Arcade Omega tier, 3x on top of Super 2x, 2 Omega Balls | Confirmed | ArcadeBonus logic: upgrade level 101 -> x2, new 102 -> x6. New item ArcBallOmega (Omega Arcade Ball). Research unlock "Mobs drop Omega Arcade Balls". The 2-ball cost was not checked |
| 6 | 5 new coins, each 100x the previous | Confirmed | CoinStrings 25 -> 30. organizeCoinTXT divides by 100 per type |
| 7 | Enigma Fragment -> Bloodclot, Jelly Operator bonus | Confirmed | SailingArtifactRepo: Enigma Fragment gone, Bloodclot new, "All damage dealt during Jelly Operations is 1.10x bigger", qty bonus 25 -> 10 |
| 8 | 1 new Alchemy Liquid Shop purchase | Confirmed | AlchemyDescription[5][16] "EMPTY_SPACE" -> "LUMINOUS_SHELL" (+1 Menagerie Shell, Liquid4, cost 3.7) |
| 9 | 1 new Zenith Market upgrade | Confirmed | ZenithMarket 11 -> 12: LUMILICIOUS (+% Lumi/hr gains) |
| 10 | Dancing Coral, Gilded Coral from Magni, Lumi by Crescent Shrine | Confirmed | DancingCoral entry 6 "+{% Lumi Gains", Crescent Shrine (Spelunky[23][6] "who knows" -> "Lumi Gains"). MonsterDrops w7b10 gains Coral6 (Gilded Coral) |
| 11 | 1 new Jade Emporium purchase | Confirmed | JadeUpg[47] UNDER_CONSTRUCTION -> Menagerie Maxxing; JadeEmporiumUpgradeRepo +1 |
| 12 | 1 new Zuperbit in Gaming | Confirmed | GamingSuperbitRepo +1: "1.25x hourly Lumi Gains for the Menagerie" (Lumi Gainz) replacing "Not Happening" |
| 13 | Research Grid E4 and F4; F4 Baby Menagerie unlocked by default | Partly | ResGridSquares[164] "Menagerie Missionary" and [165] "Lil' Baby Menagerie", both previously "Name" placeholders. The E4/F4 labels and the unlocked-by-default rule were not verified |
| 14 | Top 0.01% Tome nametag, no stats, not in gallery | Partly | New item EquipmentNametagReplica43 "Tome Immortal Nametag" (Replica Nametag, stats all 0; UQ1 "%_BEST_EVER" 100). Tome +2 rows (Menagerie rank and boosts). Deposit of 12 Top 0.1% nametags and the gallery rule not checked |
| 15 | New Gem Shop bundles; Omega Balls and Doublers from Menagerie | Partly | GemPopupBundleMessages +3 (ban_k/l/m, one mentions research minigame doublers and a red outfit). GemShopItem 111 added / 110 removed. MTXinfo changed. Menagerie bonuses include Doublers; Omega via the unlock |
| 16 | Player Stats: Crystal Mob chance instead of Giant Mob | Display-only | GiantMonsterChanceRepo shows no change beyond being new to the capture; not checked in code |
| 17 | Arcade shop shows if a bonus is multiplicative | Confirmed | ArcadeShopInfo: 15 rows changed "+{% X" -> "}x X" (Cook SPD, Souls, XP multi, ...); 80 rows (+7) |
| 18 | Hold-down to buy/use fast (many UIs) | Display-only | Not checked in code |
| 19 | OG multiplier display uses Million notation | Display-only | CommaNotation logic changed (1) but not isolated; not checked in code |
| 20 | Vanity Ninja Hat deposited leaves drop table | Display-only | MonsterDropRepo 31 changed (W6 hat drops listed); the Hat Rack rule is not in the logic diff; not checked in code |
| 21 | Spelunking caves show Depth and Manic Depth | Display-only | Stuff2 has new rules AllDepthTOT and ManicDepthTOT (used by Research missions); the display is not checked in code |
| 22 | Mousewheel scroll on Swap Players and Patch Notes UI | Display-only | Not checked in code |
| 23 | Free What's Under The Log chance max 75% | Not found | No 75 cap in any changed logic; no related section changed (BogLogGuess unchanged). Bundle JS not in archive |
| 24 | Max Crit chance displayed capped at 200% | Display-only | CreateDmgPixel changed only in save.dummyCritDmgMulti naming; 200 not seen. Not checked in code |
| 25 | Royal Armory late-W3 cost types changed (Wool Ball) | Confirmed | ArmoryUpg cost-type field changed on 4 rows: Royal Reverence 23 -> 22, Royal Talent Points II 22 -> 23, IV 23 -> 24, Global Decree - OL 23 -> 24. The Wool Ball id was not checked |
| 26 | No Meal Left Behind caps at Lv.150 | Not found | JadeUpg description unchanged. CookingMealMaxLVlol only gained +10 per Menagerie unlock 20 (Research text "+10 Max Cooking LV"). No 150 cap in the logic diff |
| 27 | Sailing loot: captains' LOOT bonus its own multiplier | Partly | Sailing has new rule LootMulti, used as a separate factor; SkillDescriptions[12] gains "Loot Value Multi:" and "Captain EXP Multi:". The diff still shows CaptBonusCalc inside the additive bracket, so the split was not confirmed |
| 28 | Bubba's Chromatic Megaflesh count display | Display-only | Bubbastuff changed (4); not checked in code |
| 29 | More than 30 Summoning Doublers usable | Display-only | Summoning and Summoning2 changed (6 each), no 30 constant isolated; not checked in code |
| 30 | AFK INFO Resource Multiplier formatted (829Bx) | Display-only | AFKgains / AFKgainrates changed; not checked in code |
| 31 | Magic beans reset growth rate immediately | Display-only | FarmingStuffs 5 changed, not isolated; not checked in code |
| 32 | W6 town crystal shows in Slab | Confirmed | SlabItemSort +5 including "Crystal6" (also Spelunking6, CKsing, EquipmentGown9, EquipmentNametagReplica43) |
| 33 | Stonkroid lasts 5 s not 3 s | Display-only | JellyOperation changed (8), no Stonkroid constant isolated; not checked in code |
| 34 | Coral Kid 1st bonus shown as multiplier | Display-only | Not checked in code |
| 35 | Royal Guardian "Tip-Top sources" display | Confirmed | ArmoryUpg[53] description "Total Bonus:+{%" -> "+$%" |

## In the changelog but in no note

- New vial SPIKED DRINK (w7B10, +hourly Lumi gains); Atom "Chlorine - Lumi Gainer"; Arcade bonus "}x hourly Lumi Gain" plus 6 "who knows" placeholders.
- New Spelunking cave Burned Tunnel (Spelunking6, SpelunkingCard6, card F51 +Spelunking EXP); Chapter Seven "Burning Crusade" named; SpelunkChapters[6] filled in.
- LabMainBonusDESC +16 lab bonuses; 3 new Ninja upgrades (Successful Symbols, Grievance Garlands, Omnijade Usable) and a Supra Symbol slot; 2 more Jade slots still UNDER_CONSTRUCTION.
- New items Singularity Spiral (CKsing) and Celebration Gown; MTXinfo gem shop slots changed; LegendTalents 40/41 filled in.
- Companion changes (CompanionDB 55, 56, 148); Research Grid companion now 1.25x (was 1.20x); Ninja upgrade renamed "Respectful Minded".
- The game's own text also lists an Emulsion chance fix (Lil Orblet Shop) that is not among the 35.
