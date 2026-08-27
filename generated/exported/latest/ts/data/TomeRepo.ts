import { TomeModel } from '../model/tomeModel';

export class TomeBase { constructor(public index: number, public data: TomeModel) { } }



export const initTomeRepo = () => {
    return [    
        new TomeBase(0, <TomeModel>{
            "name": "Stamp Total LV",
            "keyQuantity": 10000,
            "scaling": "decay",
            "totalValue": 1000,
            "decimalDisplay": undefined,
            "description": "Your Tome Score of # PTS is in the Top $ of all players in IdleOn! @   @ If you can reach ~ PTS, you'll be in the Top ` of all players!",
            "uiPosition": 5
        }),
        new TomeBase(1, <TomeModel>{
            "name": "Statue Total LV",
            "keyQuantity": 2300,
            "scaling": "decay",
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 7
        }),
        new TomeBase(2, <TomeModel>{
            "name": "Cards Total LV",
            "keyQuantity": 1344,
            "scaling": "linearToMax",
            "totalValue": 1000,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 6
        }),
        new TomeBase(3, <TomeModel>{
            "name": "Total Talent Max LV 膛 (Tap for more info)",
            "keyQuantity": 12000,
            "scaling": "decay",
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": "For each talent, the tome counts the highest Max LV out of all your players.",
            "uiPosition": 2
        }),
        new TomeBase(4, <TomeModel>{
            "name": "Unique Quests Completed 膛",
            "keyQuantity": 323,
            "scaling": "linearToMax",
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": "Doing the same quest on multiple players doesn't count for this.",
            "uiPosition": 9
        }),
        new TomeBase(5, <TomeModel>{
            "name": "Account LV",
            "keyQuantity": 7000,
            "scaling": "decay",
            "totalValue": 1500,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 0
        }),
        new TomeBase(6, <TomeModel>{
            "name": "Total Tasks Completed",
            "keyQuantity": 470,
            "scaling": "linearToMax",
            "totalValue": 470,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 10
        }),
        new TomeBase(7, <TomeModel>{
            "name": "Total Achievements Completed",
            "keyQuantity": 266,
            "scaling": "linearToMax",
            "totalValue": 850,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 8
        }),
        new TomeBase(8, <TomeModel>{
            "name": "Most Money held in Storage",
            "keyQuantity": 25,
            "scaling": "decayLog",
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 12
        }),
        new TomeBase(9, <TomeModel>{
            "name": "Most Spore Caps held in Inventory at once",
            "keyQuantity": 9,
            "scaling": "decayLog",
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 13
        }),
        new TomeBase(10, <TomeModel>{
            "name": "Trophies Found",
            "keyQuantity": 22,
            "scaling": "linearToMax",
            "totalValue": 700,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 15
        }),
        new TomeBase(11, <TomeModel>{
            "name": "Account Skills LV",
            "keyQuantity": 18000,
            "scaling": "decay",
            "totalValue": 1200,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 1
        }),
        new TomeBase(12, <TomeModel>{
            "name": "Best Spiketrap Surprise round",
            "keyQuantity": 13,
            "scaling": "linearToMax",
            "totalValue": 100,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 18
        }),
        new TomeBase(13, <TomeModel>{
            "name": "Total AFK Hours claimed",
            "keyQuantity": 2000000,
            "scaling": "decay",
            "totalValue": 350,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 22
        }),
        new TomeBase(14, <TomeModel>{
            "name": "DPS Record on Shimmer Island",
            "keyQuantity": 20,
            "scaling": "decayLog",
            "totalValue": 350,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 23
        }),
        new TomeBase(15, <TomeModel>{
            "name": "Star Talent Points Owned",
            "keyQuantity": 2500,
            "scaling": "decay",
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 27
        }),
        new TomeBase(16, <TomeModel>{
            "name": "Average kills for a Crystal Spawn 膛",
            "keyQuantity": 30,
            "scaling": "inverseDecay",
            "totalValue": 350,
            "decimalDisplay": undefined,
            "description": "This tracks your Crystal Mob spawn chance! While this is capped at 1 in 100, you get BONUS Exp and Drops if your Crystal Spawn is better! For example, if your average kills is 20, you're getting 5x Exp and Drops from Crystals!",
            "uiPosition": 28
        }),
        new TomeBase(17, <TomeModel>{
            "name": "Dungeon Rank",
            "keyQuantity": 30,
            "scaling": "decay",
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 29
        }),
        new TomeBase(18, <TomeModel>{
            "name": "Highest Drop Rate Multi",
            "keyQuantity": 40,
            "scaling": "decay",
            "totalValue": 350,
            "decimalDisplay": 1,
            "description": "filler",
            "uiPosition": 30
        }),
        new TomeBase(19, <TomeModel>{
            "name": "Constellations Completed",
            "keyQuantity": 49,
            "scaling": "linearToMax",
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 31
        }),
        new TomeBase(20, <TomeModel>{
            "name": "Most DMG Dealt to Gravestone in a Weekly Battle 膛",
            "keyQuantity": 300000,
            "scaling": "decay",
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": "Gravestone appears when you defeat all weekly bosses. This is the negative number shown after.",
            "uiPosition": 101
        }),
        new TomeBase(21, <TomeModel>{
            "name": "Unique Obols Found",
            "keyQuantity": 107,
            "scaling": "linearToMax",
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 32
        }),
        new TomeBase(22, <TomeModel>{
            "name": "Total Bubble LV",
            "keyQuantity": 1000000,
            "scaling": "boundedDecay",
            "totalValue": 1750,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 4
        }),
        new TomeBase(23, <TomeModel>{
            "name": "Total Vial LV",
            "keyQuantity": 962,
            "scaling": "linearToMax",
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 33
        }),
        new TomeBase(24, <TomeModel>{
            "name": "Total Sigil LV",
            "keyQuantity": 120,
            "scaling": "linearToMax",
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 34
        }),
        new TomeBase(25, <TomeModel>{
            "name": "Jackpots Hit in Arcade",
            "keyQuantity": 4,
            "scaling": "linearToMax",
            "totalValue": 80,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 26
        }),
        new TomeBase(26, <TomeModel>{
            "name": "Post Office PO Boxes Earned",
            "keyQuantity": 20000,
            "scaling": "decay",
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 35
        }),
        new TomeBase(27, <TomeModel>{
            "name": "Highest Killroy Score on a Warrior",
            "keyQuantity": 3000,
            "scaling": "decay",
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 36
        }),
        new TomeBase(28, <TomeModel>{
            "name": "Highest Killroy Score on an Archer",
            "keyQuantity": 3000,
            "scaling": "decay",
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 37
        }),
        new TomeBase(29, <TomeModel>{
            "name": "Highest Killroy Score on a Mage",
            "keyQuantity": 3000,
            "scaling": "decay",
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 38
        }),
        new TomeBase(30, <TomeModel>{
            "name": "Fastest Time to kill Chaotic Efaunt (in Seconds)",
            "keyQuantity": 10,
            "scaling": "inverseDecay",
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 42
        }),
        new TomeBase(31, <TomeModel>{
            "name": "Largest Oak Log Printer Sample",
            "keyQuantity": 9,
            "scaling": "decayLog",
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 43
        }),
        new TomeBase(32, <TomeModel>{
            "name": "Largest Copper Ore Printer Sample",
            "keyQuantity": 9,
            "scaling": "decayLog",
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 44
        }),
        new TomeBase(33, <TomeModel>{
            "name": "Largest Spore Cap Printer Sample",
            "keyQuantity": 9,
            "scaling": "decayLog",
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 45
        }),
        new TomeBase(34, <TomeModel>{
            "name": "Largest Goldfish Printer Sample",
            "keyQuantity": 9,
            "scaling": "decayLog",
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 46
        }),
        new TomeBase(35, <TomeModel>{
            "name": "Largest Fly Printer Sample",
            "keyQuantity": 9,
            "scaling": "decayLog",
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 47
        }),
        new TomeBase(36, <TomeModel>{
            "name": "Best Non Duplicate Goblin Gorefest Wave 膛",
            "keyQuantity": 120,
            "scaling": "decay",
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": "Non Duplicate means you can only place 1 of each Wizard Type, 2 or more invalidates the attempt.",
            "uiPosition": 49
        }),
        new TomeBase(37, <TomeModel>{
            "name": "Total Best Wave in Worship",
            "keyQuantity": 1000,
            "scaling": "decay",
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 48
        }),
        new TomeBase(38, <TomeModel>{
            "name": "Total Digits of all Deathnote Kills 膛",
            "keyQuantity": 700,
            "scaling": "decay",
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": "For example, 1,520 kills would be 4 digits, and this is for all monster types.",
            "uiPosition": 51
        }),
        new TomeBase(39, <TomeModel>{
            "name": "Equinox Clouds Completed",
            "keyQuantity": 31,
            "scaling": "linearToMax",
            "totalValue": 750,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 56
        }),
        new TomeBase(40, <TomeModel>{
            "name": "Total Refinery Rank",
            "keyQuantity": 120,
            "scaling": "decay",
            "totalValue": 450,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 53
        }),
        new TomeBase(41, <TomeModel>{
            "name": "Total Atom Upgrade LV",
            "keyQuantity": 150,
            "scaling": "decay",
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 54
        }),
        new TomeBase(42, <TomeModel>{
            "name": "Total Construct Buildings LV",
            "keyQuantity": 4000,
            "scaling": "decay",
            "totalValue": 900,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 55
        }),
        new TomeBase(43, <TomeModel>{
            "name": "Most Tottoise in Storage 膛",
            "keyQuantity": 5,
            "scaling": "decayLog",
            "totalValue": 150,
            "decimalDisplay": undefined,
            "description": "Tottoise is the 11th Shiny Critter unlocked from the Jade Emporium in World 6",
            "uiPosition": 102
        }),
        new TomeBase(44, <TomeModel>{
            "name": "Most Greenstacks in Storage 膛",
            "keyQuantity": 150,
            "scaling": "decay",
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": "Greenstack is when you have 10,000,000 or more of a single item in your Storage Chest.",
            "uiPosition": 57
        }),
        new TomeBase(45, <TomeModel>{
            "name": "Rift Levels Completed",
            "keyQuantity": 49,
            "scaling": "linearToMax",
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 65
        }),
        new TomeBase(46, <TomeModel>{
            "name": "Highest Power Mob",
            "keyQuantity": 5,
            "scaling": "decayLog",
            "totalValue": 150,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 60
        }),
        new TomeBase(47, <TomeModel>{
            "name": "Fastest Time reaching Round 100 Arena (in Seconds)",
            "keyQuantity": 50,
            "scaling": "inverseDecay",
            "totalValue": 180,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 61
        }),
        new TomeBase(48, <TomeModel>{
            "name": "Total Kitchen Upgrade LV",
            "keyQuantity": 8000,
            "scaling": "decay",
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 59
        }),
        new TomeBase(49, <TomeModel>{
            "name": "Total Shiny Mob LV",
            "keyQuantity": 750,
            "scaling": "decay",
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 62
        }),
        new TomeBase(50, <TomeModel>{
            "name": "Total Cooking Meals LV",
            "keyQuantity": 5400,
            "scaling": "decay",
            "totalValue": 750,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 58
        }),
        new TomeBase(51, <TomeModel>{
            "name": "Total Mob Breedability LV",
            "keyQuantity": 500,
            "scaling": "linearToMax",
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 63
        }),
        new TomeBase(52, <TomeModel>{
            "name": "Total Lab Chips Owned",
            "keyQuantity": 100,
            "scaling": "decay",
            "totalValue": 150,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 64
        }),
        new TomeBase(53, <TomeModel>{
            "name": "Total Colosseum Score",
            "keyQuantity": 10,
            "scaling": "decayLog",
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 14
        }),
        new TomeBase(54, <TomeModel>{
            "name": "Most Giants Killed in a Single Week",
            "keyQuantity": 25,
            "scaling": "decay",
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 52
        }),
        new TomeBase(55, <TomeModel>{
            "name": "Total Onyx Statues",
            "keyQuantity": 28,
            "scaling": "linearToMax",
            "totalValue": 450,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 66
        }),
        new TomeBase(56, <TomeModel>{
            "name": "Fastest Time to Kill 200 Tremor Wurms (in Seconds)",
            "keyQuantity": 30,
            "scaling": "inverseDecay",
            "totalValue": 150,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 77
        }),
        new TomeBase(57, <TomeModel>{
            "name": "Total Boat Upgrade LV",
            "keyQuantity": 10000,
            "scaling": "decay",
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 68
        }),
        new TomeBase(58, <TomeModel>{
            "name": "God Rank in Divinity",
            "keyQuantity": 10,
            "scaling": "decay",
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 76
        }),
        new TomeBase(59, <TomeModel>{
            "name": "Total Gaming Plants Evolved",
            "keyQuantity": 100000,
            "scaling": "decay",
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 72
        }),
        new TomeBase(60, <TomeModel>{
            "name": "Total Artifacts Found 膛",
            "keyQuantity": 185,
            "scaling": "linearToMax",
            "totalValue": 1000,
            "decimalDisplay": undefined,
            "description": "Rarer versions of an artifact count for more, so an Ancient Form Artifact counts as +2, Eldritch Form counts as +3, and so on...",
            "uiPosition": 67
        }),
        new TomeBase(61, <TomeModel>{
            "name": "Gold Bar Sailing Treasure Owned",
            "keyQuantity": 14,
            "scaling": "decayLog",
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 69
        }),
        new TomeBase(62, <TomeModel>{
            "name": "Highest Captain LV",
            "keyQuantity": 25,
            "scaling": "decay",
            "totalValue": 150,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 70
        }),
        new TomeBase(63, <TomeModel>{
            "name": "Highest Immortal Snail LV",
            "keyQuantity": 50,
            "scaling": "linearToMax",
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 74
        }),
        new TomeBase(64, <TomeModel>{
            "name": "Best Gold Nugget",
            "keyQuantity": 9,
            "scaling": "decayLog",
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 73
        }),
        new TomeBase(65, <TomeModel>{
            "name": "Items Found",
            "keyQuantity": 1800,
            "scaling": "linearToMax",
            "totalValue": 1300,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 3
        }),
        new TomeBase(66, <TomeModel>{
            "name": "Most Gaming Bits Owned",
            "keyQuantity": 80,
            "scaling": "decayLog",
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 71
        }),
        new TomeBase(67, <TomeModel>{
            "name": "Highest Crop OG",
            "keyQuantity": 6,
            "scaling": "decayLog",
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 90
        }),
        new TomeBase(68, <TomeModel>{
            "name": "Total Crops Discovered",
            "keyQuantity": 120,
            "scaling": "linearToMax",
            "totalValue": 350,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 88
        }),
        new TomeBase(69, <TomeModel>{
            "name": "Total Golden Food Beanstacks 膛",
            "keyQuantity": 30,
            "scaling": "linearToMax",
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": "Supersized Gold Food Beanstacks count as 2 Beanstacks!",
            "uiPosition": 89
        }),
        new TomeBase(70, <TomeModel>{
            "name": "Total Summoning Upgrades LV",
            "keyQuantity": 10000,
            "scaling": "decay",
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 98
        }),
        new TomeBase(71, <TomeModel>{
            "name": "Total Career Summoning Wins 膛",
            "keyQuantity": 160,
            "scaling": "decay",
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": "Rack up those wins! Endless Summoning wins count for this too, of course!",
            "uiPosition": 97
        }),
        new TomeBase(72, <TomeModel>{
            "name": "Ninja Floors Unlocked",
            "keyQuantity": 12,
            "scaling": "linearToMax",
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 94
        }),
        new TomeBase(73, <TomeModel>{
            "name": "Familiars Owned in Summoning 膛",
            "keyQuantity": 600,
            "scaling": "decay",
            "totalValue": 150,
            "decimalDisplay": undefined,
            "description": "Measured in terms of Grey Slime, so a Vrumbi would count as 3, Bloomy as 12, and so on.",
            "uiPosition": 99
        }),
        new TomeBase(74, <TomeModel>{
            "name": "Jade Emporium Upgrades Purchased",
            "keyQuantity": 50,
            "scaling": "linearToMax",
            "totalValue": 700,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 95
        }),
        new TomeBase(75, <TomeModel>{
            "name": "Total Minigame Highscore 膛",
            "keyQuantity": 450,
            "scaling": "linearToMax",
            "totalValue": 100,
            "decimalDisplay": undefined,
            "description": "This is Choppin game, Mining Cart game, Fishing game, Catching Hoops game, and Trapping game",
            "uiPosition": 21
        }),
        new TomeBase(76, <TomeModel>{
            "name": "Total Prayer Upgrade LV",
            "keyQuantity": 673,
            "scaling": "linearToMax",
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 50
        }),
        new TomeBase(77, <TomeModel>{
            "name": "Total Land Rank 膛",
            "keyQuantity": 5000,
            "scaling": "decay",
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": "Land Ranks are from the Farming skill, in World 6. Unlocked from the Night Market!",
            "uiPosition": 91
        }),
        new TomeBase(78, <TomeModel>{
            "name": "Largest Magic Bean Trade",
            "keyQuantity": 1000,
            "scaling": "decay",
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 92
        }),
        new TomeBase(79, <TomeModel>{
            "name": "Most Balls earned from LBoFaF 膛",
            "keyQuantity": 1000,
            "scaling": "decay",
            "totalValue": 150,
            "decimalDisplay": undefined,
            "description": "LBoFaF means Lava's Ballpit of Fire and Fury, the bonus round in Arcade",
            "uiPosition": 25
        }),
        new TomeBase(80, <TomeModel>{
            "name": "Total Arcade Gold Ball Shop Upgrade LV",
            "keyQuantity": 6800,
            "scaling": "linearToMax",
            "totalValue": 1200,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 24
        }),
        new TomeBase(81, <TomeModel>{
            "name": "Vault Upgrade bonus LV",
            "keyQuantity": 1200,
            "scaling": "linearToMax",
            "totalValue": 1200,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 11
        }),
        new TomeBase(82, <TomeModel>{
            "name": "Total Gambit Time (in Seconds) 膛",
            "keyQuantity": 3600,
            "scaling": "decay",
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": "Gambit is the 14th Cavern in The Hole.",
            "uiPosition": 86
        }),
        new TomeBase(83, <TomeModel>{
            "name": "Total Digits of all Cavern Resources 膛",
            "keyQuantity": 500,
            "scaling": "decay",
            "totalValue": 750,
            "decimalDisplay": undefined,
            "description": "For example, if you had 1273 gravel and 422 gold dust, thats 7 Digits. If you then got 23 quaver notes from harp, thats another 2 digits, making your total 9 Digits.",
            "uiPosition": 80
        }),
        new TomeBase(84, <TomeModel>{
            "name": "Total LV of Cavern Villagers",
            "keyQuantity": 200,
            "scaling": "decay",
            "totalValue": 350,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 79
        }),
        new TomeBase(85, <TomeModel>{
            "name": "Megafeathers Earned from Orion",
            "keyQuantity": 12,
            "scaling": "decay",
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 39
        }),
        new TomeBase(86, <TomeModel>{
            "name": "Megafish Earned from Poppy",
            "keyQuantity": 12,
            "scaling": "decay",
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 40
        }),
        new TomeBase(87, <TomeModel>{
            "name": "Best Bravery Monument Round 膛",
            "keyQuantity": 50,
            "scaling": "decay",
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": "Bravery Monument is the 4th Cavern in The Hole. The Hole is found in World 5.",
            "uiPosition": 83
        }),
        new TomeBase(88, <TomeModel>{
            "name": "Best Justice Monument Round 膛",
            "keyQuantity": 200,
            "scaling": "decay",
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": "Justice Monument is the 10th Cavern in The Hole. 'Best Round' here means your highest Court Case reached in a run.",
            "uiPosition": 84
        }),
        new TomeBase(89, <TomeModel>{
            "name": "Best Wisdom Monument Round 膛",
            "keyQuantity": 18,
            "scaling": "linearToMax",
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": "Wisdom Monument is the 13th Cavern in The Hole.",
            "uiPosition": 85
        }),
        new TomeBase(90, <TomeModel>{
            "name": "Best Deathbringer Max Damage in Wraith Mode 膛",
            "keyQuantity": 10,
            "scaling": "decayLog",
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": "Deathbringer is the Blood Berserker's Master Class, given by Masterius NPC in World 6. You need to open your grimoire to register damage.",
            "uiPosition": 103
        }),
        new TomeBase(91, <TomeModel>{
            "name": "Best Dawg Den score 膛",
            "keyQuantity": 7,
            "scaling": "decayLog",
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": "The Dawg Den is the 3rd Cavern in The Hole. The Hole is found in World 5.",
            "uiPosition": 82
        }),
        new TomeBase(92, <TomeModel>{
            "name": "Total Resource Layers Destroyed 膛",
            "keyQuantity": 150,
            "scaling": "decay",
            "totalValue": 350,
            "decimalDisplay": undefined,
            "description": "Destroying Layers includes the following caverns... Motherlode, Eternal Hive, and Evertree Cavern, with more added later!",
            "uiPosition": 81
        }),
        new TomeBase(93, <TomeModel>{
            "name": "Total Opals Found",
            "keyQuantity": 500,
            "scaling": "decay",
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 78
        }),
        new TomeBase(94, <TomeModel>{
            "name": "Best Pure Memory Round Reached 膛",
            "keyQuantity": 13,
            "scaling": "linearToMax",
            "totalValue": 50,
            "decimalDisplay": undefined,
            "description": "Yea nah, I aint snitchin'. This is a SECRET mode.",
            "uiPosition": 87
        }),
        new TomeBase(95, <TomeModel>{
            "name": "Spirited Valley Emperor Boss Kills 膛",
            "keyQuantity": 100,
            "scaling": "linearToMax",
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": "This counts your current Showdown for the Emperor boss in World 6, not the total amount of kills.",
            "uiPosition": 109
        }),
        new TomeBase(96, <TomeModel>{
            "name": "Total Summoning Boss Stone victories 膛",
            "keyQuantity": 28,
            "scaling": "decay",
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": "This is the TOTAL wins you have against all Summoning Bosses combined. These are the bossfights from the stones, like the one next to Tribal Shaman NPC!",
            "uiPosition": 100
        }),
        new TomeBase(97, <TomeModel>{
            "name": "Total Coral Reef upgrades 膛",
            "keyQuantity": 37,
            "scaling": "linearToMax",
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": "The Coral Reef is a feature in World 7 town, unlocked by rescuing Humble Hugh's missing Fishies!",
            "uiPosition": 110
        }),
        new TomeBase(98, <TomeModel>{
            "name": "Deepest Depth reached in a single Delve 膛",
            "keyQuantity": 100,
            "scaling": "decay",
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": "This is for the Spelunking skill, it's just the deepest you've gone in a single attempt.",
            "uiPosition": 113
        }),
        new TomeBase(99, <TomeModel>{
            "name": "Total Ninja Knowledge Upgrades LV 膛",
            "keyQuantity": 5000,
            "scaling": "decay",
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": "Ninja Knowledge is the upgrade tree accessed within Sneaking. This includes mini knowledge upgrades, but you'll unlock those later...",
            "uiPosition": 96
        }),
        new TomeBase(100, <TomeModel>{
            "name": "Best Windwalker Max Damage in Tempest Mode 膛",
            "keyQuantity": 10,
            "scaling": "decayLog",
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": "Windwalker is the Beast Masters's Master Class, given by Masterius NPC in World 6. You need to open your Compass to register damage.",
            "uiPosition": 104
        }),
        new TomeBase(101, <TomeModel>{
            "name": "Best Arcane Cultist Max Damage in Arcanist Mode 膛",
            "keyQuantity": 10,
            "scaling": "decayLog",
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": "Arcane Cultist is the Bubonic Conjuror's Master Class, given by Masterius NPC in World 6. You need to open your Tesseract to register damage.",
            "uiPosition": 105
        }),
        new TomeBase(102, <TomeModel>{
            "name": "Biggest Haul in a single Delve 膛",
            "keyQuantity": 25,
            "scaling": "decayLog",
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": "This is for the Spelunking skill, it's just the most amount of Amber you've gotten in a single attempt.",
            "uiPosition": 114
        }),
        new TomeBase(103, <TomeModel>{
            "name": "Total Spelunk Shop Upgrades LV",
            "keyQuantity": 2000,
            "scaling": "decay",
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 111
        }),
        new TomeBase(104, <TomeModel>{
            "name": "Total Spelunk Discoveries made 膛",
            "keyQuantity": 90,
            "scaling": "linearToMax",
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": "A Discovery is when you destroy a rock for the first time in a cave. It's basically how many unique 'things' you've encountered while spelunking!",
            "uiPosition": 112
        }),
        new TomeBase(105, <TomeModel>{
            "name": "Highest leveled Spelunker 膛",
            "keyQuantity": 200,
            "scaling": "decay",
            "totalValue": 200,
            "decimalDisplay": undefined,
            "description": "In other words, this is the Spelunking LV of the highest leveled spelunker in your account.",
            "uiPosition": 115
        }),
        new TomeBase(106, <TomeModel>{
            "name": "Lava Dev Streams watched 膛",
            "keyQuantity": 20,
            "scaling": "linearToMax",
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": "To get +1 Stream Watched, you need to tune in at Twitch.tv/ Lava贫Flame2 and keep an eye out for when I enable +1 TOME mode! It'll happen multiple times per stream.",
            "uiPosition": 20
        }),
        new TomeBase(107, <TomeModel>{
            "name": "Nametags Found 膛",
            "keyQuantity": 20,
            "scaling": "linearToMax",
            "totalValue": 700,
            "decimalDisplay": undefined,
            "description": "This only counts the amount of unique nametags you found... but don't throw away your duplicate nametags! You'll need them for The Gallery in World 7!",
            "uiPosition": 16
        }),
        new TomeBase(108, <TomeModel>{
            "name": "Megaflesh Earned from Bubba",
            "keyQuantity": 12,
            "scaling": "decay",
            "totalValue": 250,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 41
        }),
        new TomeBase(109, <TomeModel>{
            "name": "Premium Hats Found 膛",
            "keyQuantity": 75,
            "scaling": "linearToMax",
            "totalValue": 700,
            "decimalDisplay": undefined,
            "description": "This metric is based on the total hats you've deposited to the Hat Rack in World 3!",
            "uiPosition": 17
        }),
        new TomeBase(110, <TomeModel>{
            "name": "Minehead Opponents Defeated 膛",
            "keyQuantity": 40,
            "scaling": "linearToMax",
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": "Haven't heard of Mr Minehead's Depth Charge game yet? It's great, you'll find it deep in World 7!",
            "uiPosition": 116
        }),
        new TomeBase(111, <TomeModel>{
            "name": "Rat King Crowns Reclaimed 膛",
            "keyQuantity": 100,
            "scaling": "linearToMax",
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": "The Rat King is one of the last Import Items you buy in Gaming, and he unlocks the ROYALE sprout mutation, which, when harvested, has a chance to reclaim Crowns!",
            "uiPosition": 75
        }),
        new TomeBase(112, <TomeModel>{
            "name": "Farming Stickers Found 膛",
            "keyQuantity": 150,
            "scaling": "decay",
            "totalValue": 300,
            "decimalDisplay": undefined,
            "description": "You need to unlock the Sticker Depot from Research in World 7, and grow some Megacrops to find Stickers!",
            "uiPosition": 93
        }),
        new TomeBase(113, <TomeModel>{
            "name": "Tournaments Registrations 膛",
            "keyQuantity": 365,
            "scaling": "linearToMax",
            "totalValue": 365,
            "decimalDisplay": undefined,
            "description": "This metric tracks how many days you've registered for a Tournament! It currently caps at 365, so you aren't permanently behind if you miss a day!",
            "uiPosition": 19
        }),
        new TomeBase(114, <TomeModel>{
            "name": "Total Research Grid Upgrades 膛",
            "keyQuantity": 109,
            "scaling": "linearToMax",
            "totalValue": 750,
            "decimalDisplay": undefined,
            "description": "Research is a World 7 skill, you need to progress past the Ballonfish Map to unlock it!",
            "uiPosition": 117
        }),
        new TomeBase(115, <TomeModel>{
            "name": "Total Glimbo Trades 膛",
            "keyQuantity": 1500,
            "scaling": "decay",
            "totalValue": 400,
            "decimalDisplay": undefined,
            "description": "Glimbo can be found deep in World 7, he increases your Upgrade Vault max LV's in exchange for valuable items!",
            "uiPosition": 118
        }),
        new TomeBase(116, <TomeModel>{
            "name": "Unique Sushi Created 膛",
            "keyQuantity": 63,
            "scaling": "linearToMax",
            "totalValue": 800,
            "decimalDisplay": undefined,
            "description": "Basically, the highest Tier of Sushi you've created over at the Sushi Station in World 7!",
            "uiPosition": 119
        }),
        new TomeBase(117, <TomeModel>{
            "name": "Button Presses 膛",
            "keyQuantity": 300,
            "scaling": "decay",
            "totalValue": 500,
            "decimalDisplay": undefined,
            "description": "This is referring to THE BUTTON, found in the Mantaray map in World 7! This map is the 12th map away from town, to give you an idea of where this map is.",
            "uiPosition": 120
        }),
        new TomeBase(118, <TomeModel>{
            "name": "Total Royal Statue LV",
            "keyQuantity": 100,
            "scaling": "decay",
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 106
        }),
        new TomeBase(119, <TomeModel>{
            "name": "Royal Guardian Outposts Built",
            "keyQuantity": 65,
            "scaling": "linearToMax",
            "totalValue": 650,
            "decimalDisplay": undefined,
            "description": "filler",
            "uiPosition": 107
        }),
        new TomeBase(120, <TomeModel>{
            "name": "Total Resource Grade 膛",
            "keyQuantity": 1000,
            "scaling": "decay",
            "totalValue": 600,
            "decimalDisplay": undefined,
            "description": "Resource Grade refers to the Royal Guardian resource system, where you increase each resource node's Grade by collecting all its resources.",
            "uiPosition": 108
        })    
]
}
