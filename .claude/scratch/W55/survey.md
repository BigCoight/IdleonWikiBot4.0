# Bonus list hand rows and unread stacks: survey

Read-only, live 2026-10-14, data from 1.22. Scripts: `.claude/scratch/W55/`.

## Counts

- Hand rows (a TableNote naming a bonus its list does not draw): **167**: Data:Skilling Bonus Notes 163, Data:3D Printer Notes 2, Data:Coins Notes 1, Data:Crystal Monster Notes 1
- Lists carrying them: 69. Notes naming no list: 0.
- `?` stack pairs in `Module:Bonuses/data.json`: **631** in 124 stats.

| Group | Rows |
|---|---|
| A term read, no source | 34 |
| B save read skipped | 9 |
| C already drawn elsewhere | 27 |
| D list has no stat | 32 |
| E no stat formula reads it | 28 |
| F not found | 37 |

## A term read, no source

| List | Row | System | Code |
|---|---|---|---|
| % All Stats | BobGoldPickle Chain | Keychains | keychain roll; % All Stat is read per stat (EtcBonuses('46') in STR/AGI/WIS/LUK), not in AllStatPCT |
| % All Stats | Keychains | Keychains (Misc2) | as above |
| Artifact Chance | Ender Captain | Sailing | CaptBonusCalc(3, ·) in Sailing.BoatArtiMulti, no source (SailingCaptainBonusRepo exists) |
| Artifact Chance | Skull Shop | Killroy | RandomEvent('KillroyBonuses', 0, 0) = 1 + OLA[228]/(300+OLA[228]), no source (KillroySkullShopRepo exists) |
| Breedability & Fenceyard Slots | Breedabilli | Star Signs | DNSM.StarSigns['57a'] 'no row' in BreedabilitySpdMulti |
| Bubble Cauldrons | Ivory Bubble Cauldrons | Gem Shop Purchase | cauldronp2wbonuses('CauldronBonus', 0, n, '0') no source |
| Bucket Fill Rate | Infinite Resources | The Lamp | Holes('LampBonuses', 99, 0) 'no row' |
| Crop EVO | Skull Shop | Killroy | RandomEvent('KillroyBonuses', 1, 0) no source |
| Fishing EXP Gain | Keychains | Keychains (Misc2) | keychain roll |
| Fishing EXP Gain | Whatamelon Chain | Keychains | keychain roll |
| General AGI | Dumbphone Chain | Keychains | keychain roll: EtcBonuses('51'/'52'/'53') 'no row' |
| General AGI | Keychains | Keychains (Misc2) | keychain roll: EtcBonuses('51'/'52'/'53') 'no row' |
| General STR | Dumbphone Chain | Keychains | keychain roll: EtcBonuses('51'/'52'/'53') 'no row' |
| General STR | Keychains | Keychains (Misc2) | keychain roll: EtcBonuses('51'/'52'/'53') 'no row' |
| General WIS | Horn Chain | Keychains | keychain roll: EtcBonuses('51'/'52'/'53') 'no row' |
| General WIS | Keychains | Keychains (Misc2) | keychain roll: EtcBonuses('51'/'52'/'53') 'no row' |
| Liquid Cauldrons | Bleach Liquid Cauldrons | Gem Shop Purchase | cauldronp2wbonuses('CauldronBonus', 1, n, ·) no source; save.GemItemsPurchased[106] skipped |
| Liquid Cauldrons | Salt Lick | Construction | SaltLick(5) 'no row' |
| Mining EXP Gain | Keychains | Keychains (MISC2) | keychain roll |
| Mining EXP Gain | Taco Chain | Keychains | keychain roll |
| Percentage AGI | Keychains | Keychains (Misc2) | keychain roll: EtcBonuses('51'/'52'/'53') 'no row' |
| Percentage AGI | Sushi Chain | Keychains | keychain roll: EtcBonuses('51'/'52'/'53') 'no row' |
| Percentage STR | Keychains | Keychains (Misc2) | keychain roll: EtcBonuses('51'/'52'/'53') 'no row' |
| Percentage STR | Sushi Chain | Keychains | keychain roll: EtcBonuses('51'/'52'/'53') 'no row' |
| Percentage WIS | Keychains | Keychains (Misc2) | keychain roll: EtcBonuses('51'/'52'/'53') 'no row' |
| Percentage WIS | Mmm Donut Chain | Keychains | keychain roll: EtcBonuses('51'/'52'/'53') 'no row' |
| Printer and Samples | Skill Mastery | The Rift | RiftStuff('RiftSkillETC', 3) no source |
| Sample Output | Skill Mastery | The Rift | RiftStuff('RiftSkillETC', 3) no source |
| Shiny Chance/Speed | Breedabilli | Star Signs | DNSM.StarSigns['57b'] 'no row' |
| Skilling EXP Gain | Salt Lick (Bonus 4) | Construction | SaltLick(3) 'no row' |
| Skilling EXP Gain | Salt Lick Bonus | Salt Lick | SaltLick(3) 'no row' (the same row twice) |
| Skilling Efficiency | Skill Mastery | The Rift | RiftStuff('RiftSkillETC', 2) no source |
| Skilling Speed (Tool swing speed) | Diamond Honker Chain | Keychains | keychain roll: EtcBonuses('61') 'no row' in Mining Speed |
| Skilling Speed (Tool swing speed) | Keychains | Keychains (Misc2) | keychain roll |

## B save read skipped

| List | Row | System | Code |
|---|---|---|---|
| Breeding XP | Breeding Upgrade | Breeding Upgrade | save.Breeding[2, 0] skipped in skillstats2.BreedingEXPmulti |
| Divinity EXP | Divinity Sparkie | Gem Shop | save.GemItemsPurchased[130] skipped (gem source limited to 120-121) |
| Divinity Gain | Divinity Sparkie | Gem Shop | save.GemItemsPurchased[130] skipped |
| Forge Cap and Speed | Forge Upgrades | Forge upgrades | save.FurnaceLevels[0..5] skipped in ForgeStats |
| Laboratory Connection Range | Dream_Upgrade_7 | Equinox | save.Dream[8] skipped in Labb.Dist |
| Library | Talent Book Library | Construction | save.TowerInfo[1] skipped in BookReqTime |
| New Pet Odds | Royal Egg Cap | Gem Shop | save.GemItemsPurchased[119] skipped in TotalBreedChance |
| Shiny Critters | Come 'ere Critters! | W3 Tasks | save.Tasks[1, 2, 5] skipped |
| Sigil Speed | Sigil Supercharge | Gem Shop | save.GemItemsPurchased[110] skipped |

## C already drawn elsewhere

| List | Row | System | Code |
|---|---|---|---|
| % All Stats | Dreadnaught Skull | Smithing | EtcBonuses('46') in STR, AGI, WIS, LUK lists |
| % All Stats | Magma Core Lavarunners | Smithing | EtcBonuses('46') in STR, AGI, WIS, LUK lists |
| % All Stats | Magma Core Wavemaille | Smithing | EtcBonuses('46') in STR, AGI, WIS, LUK lists |
| % All Stats | Slush Skull | Dilapidated Slush | EtcBonuses('46') in STR, AGI, WIS, LUK lists |
| % All Stats | Strung Tooth of the Divine | Kattlecruk | EtcBonuses('46') in STR, AGI, WIS, LUK lists |
| Alchemy EXP Gain | Sharing Some Smarts | Shaman Talent | TalentCalc(493) in ExpMulti (Class EXP list); no Alchemy EXP rule |
| Bubble Cauldrons | Ch-13 (Bob Build Guy) | Chronus Galaxy | StarSigns['TownSkillSpd'] in Town Skill Production |
| Choppin Prowess, Multi-Log Chance | Log On Logs | Mage Talent | GetBuffBonuses(460, 2) in AFKgains.CHOPPIN, ChoppinOreValue; not multi-log |
| Coins | Flurbo Shop Upgrade | Dungeons | FlurboShop term in MonsterCash, named 'Flurbo' |
| Construction EXP Gain | Hy-9 (Sawsaw Salala) | Hydron Galaxy | named 'Sawsaw Salala' |
| Cooking Speed | Cook SPD multi | Arcade Shop | ArcadeBonus term in CookingSPEED, named 'Bonus N' |
| Crafting | Godly Creation | Archer Talent | GetTalentNumber(1, 283) in SkillStats.SmithingSpecCraftPCT (unnamed) |
| Critter Percentage, Utility | Eagle Eye | Hunter Talent | GetTalentNumber(1, 310) in TrappingStuffs.CollectAllPCT (unnamed) |
| Fishing EXP Gain | Fishing EXP | Arcade Shop | ArcadeBonus term in FishingEXPmulti, named 'Bonus N' |
| Laboratory Line Width | Wild Boar | Cooking | MealBonus('PxLine') in Labb.Dist (Laboratory Connection Range) |
| Library | Superbit Upgrade | Gaming | GamingStatType term in BookReqTime |
| Mining EXP Gain | Mining EXP | Arcade Shop | ArcadeBonus term in MiningEXPmulti, named 'Bonus N' |
| Multi-Fish Chance & Prowess | Sealed Fishheads (Bonus 2) | Post Office | BoxRewards['FishProw'] in ArbitraryCode.FishProwess |
| Pet Damage | Curviture of the Paw | Beast Master | getbonus2(1, 373, -1) in Breeding.PetQTYonBreed; not PetBonusDMG |
| Printer and Samples | Harriep | Divinity | Divinity('Bonus_MAJOR', ·, 3) in WorkbenchStuff.ExtraPrinting (unnamed) |
| Skill AFK | Amarok Card | Cards | drawn in every <Skill> AFK Gains list |
| Skill AFK | Blunder Hero | Trophies | drawn in every <Skill> AFK Gains list |
| Skill AFK | Bunny Card | Cards | drawn in every <Skill> AFK Gains list |
| Skill AFK | Persephones Bouquet | Pendants | drawn in every <Skill> AFK Gains list |
| Skill AFK | Sleepy Skiller | Guild Bonuses | drawn in every <Skill> AFK Gains list |
| Skill AFK | Zerg Rushogen | Prayers | drawn in every <Skill> AFK Gains list |
| Skilling EXP Gain | Flurbo Shop Stats | Dungeons | FlurboShop term, named 'Flurbo' |

## D list has no stat

| List | Row | System | Code |
|---|---|---|---|
| Bonuses Multipliers | Emperor Bonuses | Emperor | Summoning.WinBonus reads Thingies('EmperorBon', 8, 0) (named '8') |
| Bonuses Multipliers | W6 Merit | W6 Merit Shop | Summoning.WinBonus reads save.Tasks[2,5,4] (named '5:4') |
| Breedability & Fenceyard Slots | Fenceyard Extension | Breeding Upgrade | Breeding.FenceYardSlots has no source term |
| Breedability & Fenceyard Slots | Fenceyard Space | Gem Shop | Breeding.FenceYardSlots has no source term |
| DNA Gains | DNA Stamp | Stamps | StampBonusOfTypeX('DNAsplice') in Labb.GeneSpiralQTY (unnamed) |
| DNA Gains | Genetic Splicing | Breeding Upgrade | no DNA rule named |
| Egg Cap & Incubator Time | Egg Capacity | Breeding Upgrades | Breeding.TotalEggCapacity reads Breeding('PetUpgBONUS','0',2,0) |
| Egg Cap & Incubator Time | Royal Egg Cap | Gem Shop | Breeding.TotalEggCapacity (unnamed); the gem purchase is not among its terms |
| Egg Cap & Incubator Time | W4 Merit Shop Upgrade | Nebula Neddy | Breeding.TotalEggCapacity reads save.Tasks[2,3,2] |
| Forging | Brimstone Forge Slot | Gem Shop | no forge speed / extra bar stat named |
| Forging | Crude Oil | Oil Barrels | no forge speed / extra bar stat named |
| Forging | Eco Friendly Oil | Oil Barrels | no forge speed / extra bar stat named |
| Forging | Forge Conveyor Belt | Automation Arm | no forge speed / extra bar stat named |
| Forging | Forge Upgrades | Forge | no forge speed / extra bar stat named |
| Forging | Fossil Fuel Legislation Bribe | Bribes | no forge speed / extra bar stat named |
| Forging | Glumlee's Special Tutorial Oil | Oil Barrels | no forge speed / extra bar stat named |
| Forging | Magma Barrel | Oil Barrels | no forge speed / extra bar stat named |
| Forging | Plasma Barrel | Oil Barrels | no forge speed / extra bar stat named |
| Forging | Radioactive Waste | Oil Barrels | no forge speed / extra bar stat named |
| Forging | Smeltin' Erryday | Archer Talent | no forge speed / extra bar stat named |
| Forging | Toxic Sludge | Oil Barrels | no forge speed / extra bar stat named |
| Laboratory Line Width | Console Jewel Sapphire Rhombol | Jewel | Labb.BonusLineWidth (unnamed; one grant) |
| Laboratory Line Width | Lab - Conductive Motherboard | Nanochip | Labb.BonusLineWidth (unnamed; one grant) |
| Laboratory Line Width | Laboratory | Laboratory Level | Labb.BonusLineWidth (unnamed; one grant) |
| Meal Bonuses | Summoning_Skill_Icon | Summoning | CookingR.CookingMealBonusMultioo reads Summoning('WinBonus', 26, 0) |
| Prowess | Leek | Cooking | MealBonus('Sprow') in ArbitraryCode.*Prowess (unnamed) |
| Prowess | Prowesessary | Alchemy Bubbles | AlchBubbles['ProwessMulti'] in ArbitraryCode.*Prowess (unnamed) |
| Skill AFK | AFKeylogging Bribe | Bribes | no all-skill AFK stat; each skill's AFKgainrates |
| Skill AFK | Comatose Major (Hy-16) | Star Signs | no all-skill AFK stat; each skill's AFKgainrates |
| Skill AFK | Flurbo Shop Stats | Dungeons | no all-skill AFK stat; each skill's AFKgainrates |
| Skill AFK | Keychains | Keychains (Misc2) | keychain roll; each skill's AFKgainrates |
| Skill AFK | Time Candy Chain | Keychains | keychain roll; each skill's AFKgainrates |

## E no stat formula reads it

| List | Row | System | Code |
|---|---|---|---|
| Anvil Production | Anvil Production Pipeline | Automation Arm | automation |
| Anvil Production | Infinity Hammer | Gem Shop | anvil slots, not ProdSpdBonus |
| Bubble Cauldrons | Cranium Cooking | Shaman Talent | active skill |
| Buildings | Tower Building Slots | Gem Shop Purchase | slots |
| Catching EXP Gain | Yea I Already Know | Archer | level-up start EXP, not an EXP multiplier |
| Choppin AFK Gain and Capacity | Choppin' Bag Stamp | Stamps | carry capacity, not AFKgainrates |
| Cogs | Cog Inventory Space | Gem Shop Purchase | slots |
| Cogs | Zen Cogs | Gem Shop Purchase | items |
| Critter Percentage, Utility | Trapper Drone | Construction | remote trap collection |
| Library | Skull Shop Purchase | Killroy | instant checkouts |
| Liquid Cauldrons | Cranium Cooking | Shaman Talent | active skill |
| Mining AFK Gain and Capacity | Lil' Mining Baggy Stamp | Stamps | carry capacity |
| Mining Power & Efficiency | Big Pick | Warrior Talent | active skill |
| OverGrowth | Overgrowth | Farming | unlock |
| Printer and Samples | More Sample Spaces | Gem Shop Purchase | slots |
| Printer and Samples | Printer Go Brrr | Maestro Talent | active skill |
| Refinery | Frostbite Merit | Merit Shops | salt cost |
| Refinery | Skull Shop Purchase | Killroy | instant cycle |
| Sample Size Bonuses | More Sample Spaces | Gem Shop Purchase | slots |
| Skilling EXP Gain | Black Pearl | Many Sources | item use |
| Skilling EXP Gain | Crystal Countdown | Maestro Talent | EXP requirement |
| Skilling EXP Gain | Double EXP Scheme | Bribes | claim chance |
| Smithing EXP | Yea I Already Know | Archer | level-up start EXP |
| Trapping EXP Gain | Yea I Already Know | Archer | level-up start EXP |
| Utility | Miniature Soul Apparatus | Construction | automation |
| Utility | Prayer Slots | Gem Shop | slots |
| Worship Tower Defense | Carbon | Atom Collider | tower damage |
| Worship Tower Defense | Dream_Upgrade_6 | Equinox | tower damage |

## F not found

| List | Row | System | Code |
|---|---|---|---|
| % All Stats | Hyper Pyre Obol | Limited Specials (Gem Shop) | obol: not in AllStatPCT; obols feed TotStatMAP |
| Anvil Production | Acme Anvil | Archer Talent | talent; not in ProdSpdBonus |
| Breedability & Fenceyard Slots | Breedability Pulse | Breeding Upgrade | breeding upgrade; BreedabilitySpdMulti's Breeding term |
| Buildings | Redox Rates | Squire Talent | talent; not in PlayerBuildSpd |
| Cogs | Fluorescent Flaggies | Gem Shop Purchase | flaggy rate, not CogBuildSpdBonus |
| Construction EXP Gain | Geared for Success | W3 Achievement | no AchieveStatus term in PlayerConExp |
| Crafting | Blacksmith Box (Bonus 3) | Post Office | box's 3rd bonus; not in CraftedStatRoll |
| Crop EVO | Evolution GMO | Farming | exotic market; FarmingStuffs terms |
| Crop Value | Value GMO | Farming | exotic market; FarmingStuffs terms |
| Farming Speed | Speed GMO | Farming | exotic market; FarmingStuffs terms |
| Gallery Bonus Multi | Paragorgia Coral | Coral Reef |  |
| General All Stat | Will Of The Eldest | Special Talents |  |
| Guaranteed Crystal Spawns | Skull Shop | Skull Shop | no Killroy term in Thingies.GuaranteedCrystalMobs |
| Library | Burning Bad Books | Gem Shop Purchase | minimum book level; no rule |
| Library | Burning Bad Books (2) | Gem Shop | minimum book level; no rule |
| OverGrowth | OG Fertilizer | Farming | FarmingStuffs terms |
| Percentage AGI | Garb Of Un'Agi'Ng Quality | Archer Talent | talent '% from Equipment': TalentCalc over TotStatMAP (working) |
| Percentage AGI | Shoeful Of Obol | Bowman Talent | talent '% from Obols': obols feed TotStatMAP (working) |
| Percentage AGI | Shoeful Of Obol (2) | Hunter Talent | talent '% from Obols': obols feed TotStatMAP (working) |
| Percentage STR | 'Str'Ess Tested Garb | Warrior Talent | talent '% from Equipment': TalentCalc over TotStatMAP (working) |
| Percentage STR | Fistful Of Obol | Barbarian Talent | talent '% from Obols': obols feed TotStatMAP (working) |
| Percentage STR | Fistful Of Obol (2) | Squire Talent | talent '% from Obols': obols feed TotStatMAP (working) |
| Percentage WIS | Occult Obols | Shaman Talent | talent '% from Obols': obols feed TotStatMAP (working) |
| Percentage WIS | Occult Obols (2) | Wizard Talent | talent '% from Obols': obols feed TotStatMAP (working) |
| Percentage WIS | Unt'Wis'Ted Robes | Mage Talent | talent '% from Equipment': TalentCalc over TotStatMAP (working) |
| Refinery | Consturction Mastery | Rift | not in CycleInitialTime |
| Shiny Chance/Speed | Giant's Eye | Sailing | artifact; no Sailing term in ShinySpdMulti |
| Shiny Chance/Speed | Paint Bucket | Breeding | breeding upgrade; ShinySpdMulti's Breeding terms |
| Shiny Critters | Shiny Chance | Arcade Shop | no ArcadeBonus term in TotalRareChance |
| Shiny Critters | Shiny Snitch | Prayers | no prayer term in TotalRareChance |
| Trapping Power & Efficiency | Arcade Bonus | Golden Ball Shop | no ArcadeBonus term in TrappingEfficiency |
| Trapping Power & Efficiency | Trapping Obols | Obols | obols feed TotStatMAP (working) |
| Utility & Minigame | Fuscismatia | Pendants | no EtcBonuses term in FishingMinigame |
| Worship Power & Efficiency | Worship Obols | Obols | obols feed TotStatMAP (working) |
| Worship Tower Defense | Cannoli | Cooking Meal | no MealBonus term in WorshipStartPoints |
| Worship Tower Defense | Fat Souls | W3 Achievements | no AchieveStatus term in WorshipStartPoints |
| Worship Tower Defense | Salt Lick (Bonus 7) | Construction | no SaltLick term in WorshipStartPoints |

## `?` stacks by cause

Counted per grant (a bonus with two unclassified terms counts twice), so the sum exceeds the pair count.

| Cause | Grants | Stats | Example |
|---|---|---|---|
| map read `X.h[key]`: the `.h` step is not looked through | 420 | 122 | Fighting AFK Gains: `DNSM.FamBonusQTYs[8]` in `a.engine.getGameAttribute("DNSM").h.FamBonusQTYs.h` |
| held in a local no later line of the rule reads | 140 | 18 | Damage: `GoldFoodBonuses('BaseDamage')` in `(Math.pow((x._customBlock_TotalStats("Weapon_Power")*(1+(k._customBlock_GetTalentNumber(1,97)+(k._customBlock_GetTalentN` |
| value stored to a DNSM field, read back in a test or sequence | 70 | 4 | Kill Per Kill: `SaltLick(8)` in `e=a.engine.getGameAttribute("DNSM"),s=c.asNumber(a.engine.getGameAttribute("DNSM").h.StarSigns.h.MultiKill)+p._customBlo` |
