import { TalentModel } from '../model/talentModel';

export class TalentBase { constructor(public index: number, public data: TalentModel) { } }



export const initTalentRepo = () => {
    return [    
        new TalentBase(0, <TalentModel>{
            "id": 0,
            "name": "Health Booster",
            "description": "Increases Max HP by {",
            "bonus": "+{ HP"
        }),
        new TalentBase(1, <TalentModel>{
            "id": 1,
            "name": "Mana Booster",
            "description": "Increases Max MP by {, which is used to cast Class Attacks",
            "bonus": "+{ MP"
        }),
        new TalentBase(2, <TalentModel>{
            "id": 2,
            "name": "Experience Booster",
            "description": "Boosts EXP gain by {% (Only affects exp gained from defeating monsters)",
            "bonus": "+{% Exp"
        }),
        new TalentBase(3, <TalentModel>{
            "id": 3,
            "name": "Spare Change",
            "description": "All Regular Monsters drop {% more money",
            "bonus": "+{% Money"
        }),
        new TalentBase(4, <TalentModel>{
            "id": 4,
            "name": "Beginners Luck",
            "description": "Boosts Rare Drop Chance by {%",
            "bonus": "+{% Rare Drop Chance"
        }),
        new TalentBase(5, <TalentModel>{
            "id": 5,
            "name": "Sharpened Axe",
            "description": "Increases Base Weapon Power by {. This increases damage!!",
            "bonus": "+{ Base Weapon Power"
        }),
        new TalentBase(6, <TalentModel>{
            "id": 6,
            "name": "Gilded Sword",
            "description": "Boosts Damage dealt to all monsters by {%",
            "bonus": "+{% Damage"
        }),
        new TalentBase(7, <TalentModel>{
            "id": 7,
            "name": "Kapow!",
            "description": "Increases Crit Damage by {%",
            "bonus": "+{% Crit Dmg"
        }),
        new TalentBase(8, <TalentModel>{
            "id": 8,
            "name": "Star Player",
            "description": "Gives { Star Talent Points. Star Talents are found later in the game",
            "bonus": "+1 Star Talent Point"
        }),
        new TalentBase(9, <TalentModel>{
            "id": 9,
            "name": "Bucklered Up",
            "description": "Increases Total Defense by +{%",
            "bonus": "+{% Total DEF"
        }),
        new TalentBase(10, <TalentModel>{
            "id": 10,
            "name": "Fist Of Rage",
            "description": "Increases your Base STR by {",
            "bonus": "+{ STR"
        }),
        new TalentBase(11, <TalentModel>{
            "id": 11,
            "name": "Quickness Boots",
            "description": "Increases your Base AGI by {",
            "bonus": "+{ AGI"
        }),
        new TalentBase(12, <TalentModel>{
            "id": 12,
            "name": "Book Of The Wise",
            "description": "Increases your Base WIS by {",
            "bonus": "+{ WIS"
        }),
        new TalentBase(13, <TalentModel>{
            "id": 13,
            "name": "Lucky Clover",
            "description": "Increases your Base LUK by {",
            "bonus": "+{ LUK"
        }),
        new TalentBase(14, <TalentModel>{
            "id": 14,
            "name": "Blah",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(15, <TalentModel>{
            "id": 15,
            "name": "Indiana Attack",
            "description": "Whip forward, dealing {% dmg and pulling in up to } monsters.",
            "bonus": "+{% Dmg & +} Mobs"
        }),
        new TalentBase(16, <TalentModel>{
            "id": 16,
            "name": "Breakin' The Bank",
            "description": "Multiplies value of all coins on ground by {x.",
            "bonus": "+{x Multi"
        }),
        new TalentBase(17, <TalentModel>{
            "id": 17,
            "name": "Supernova Player",
            "description": "Gives { Star Talent Points.",
            "bonus": "+1 Star Talent Point"
        }),
        new TalentBase(18, <TalentModel>{
            "id": 18,
            "name": "Two Punch Man",
            "description": "Regular punches do +{% more damage and also hit a 2nd time for }% damage",
            "bonus": "+{% Dmg & +}% 2nd Dmg"
        }),
        new TalentBase(19, <TalentModel>{
            "id": 19,
            "name": "Gimme Gimme",
            "description": "Monsters have a {% chance to drop 2x loot for } Minutes",
            "bonus": "+{% Chance & +} Minutes"
        }),
        new TalentBase(20, <TalentModel>{
            "id": 20,
            "name": "Lucky Hit",
            "description": "LUK's effect on Damage is increased by {%",
            "bonus": "+{% Effect"
        }),
        new TalentBase(21, <TalentModel>{
            "id": 21,
            "name": "F'luk'ey Fabrics",
            "description": "All Equipment gives {% more LUK than what's listed",
            "bonus": "+{% more LUK from equips"
        }),
        new TalentBase(22, <TalentModel>{
            "id": 22,
            "name": "Chaching!",
            "description": "Straight up cash, yo. +{% more to be exact.",
            "bonus": "+{% Mo Money"
        }),
        new TalentBase(23, <TalentModel>{
            "id": 23,
            "name": "Lucky Horseshoe",
            "description": "+{ base LUK",
            "bonus": "+{ LUK"
        }),
        new TalentBase(24, <TalentModel>{
            "id": 24,
            "name": "Curse Of Mr Looty Booty",
            "description": "+{% Drop rate, and -}% Total Damage. Cmon, do it! Or are u too scared?",
            "bonus": "+{% Drop & -}% Dmg"
        }),
        new TalentBase(25, <TalentModel>{
            "id": 25,
            "name": "Its Your Birthday!",
            "description": "Drops some random reward. Has a {% chance to have no cooldown!",
            "bonus": "+{% chance"
        }),
        new TalentBase(26, <TalentModel>{
            "id": 26,
            "name": "Cmon Out Crystals",
            "description": "+{% Crystal Mob spawn chance",
            "bonus": "+{% Spawn Chance"
        }),
        new TalentBase(27, <TalentModel>{
            "id": 27,
            "name": "Reroll Pls",
            "description": "{% Chance to get a reroll on AFK rewards. Can trigger multiple times!",
            "bonus": "+{% Chance"
        }),
        new TalentBase(28, <TalentModel>{
            "id": 28,
            "name": "Cards Galore",
            "description": "+{% Card Drop Chance. As with all card drop bonuses, this affects AFK too.",
            "bonus": "+{% Card Drop Chance"
        }),
        new TalentBase(29, <TalentModel>{
            "id": 29,
            "name": "Rares Everywhere!",
            "description": "Items in all Rare Drop Tables are {% more likely to drop!",
            "bonus": "+{% Rare Drop Table Items"
        }),
        new TalentBase(30, <TalentModel>{
            "id": 30,
            "name": "Coin Toss",
            "description": "Throws a coin which deals {% Dmg. Damage also increases the more money you have",
            "bonus": "+{% Dmg"
        }),
        new TalentBase(31, <TalentModel>{
            "id": 31,
            "name": "Skillage Damage",
            "description": "+{% DMG for every 5 levels of your lowest LV Skill",
            "bonus": "+{% DMG"
        }),
        new TalentBase(32, <TalentModel>{
            "id": 32,
            "name": "Printer Go Brrr",
            "description": "Print { Hours of printer samples instantly. }% chance to have no cooldown!",
            "bonus": "{ Hours & +}% No CD chance"
        }),
        new TalentBase(33, <TalentModel>{
            "id": 33,
            "name": "Triple Jab",
            "description": "Punches now hit a 3rd time for {% dmg. The other hits do +}% more Dmg",
            "bonus": "+{% 3rd Dmg & +} other Dmg"
        }),
        new TalentBase(34, <TalentModel>{
            "id": 34,
            "name": "One Step Ahead",
            "description": "Check-Mate! +{ Points for the Vee Man!",
            "bonus": "Pawn to B{"
        }),
        new TalentBase(35, <TalentModel>{
            "id": 35,
            "name": "Lucky Charms",
            "description": "LUK's effect on Class EXP Gain is increased by {%",
            "bonus": "+{% Effect"
        }),
        new TalentBase(36, <TalentModel>{
            "id": 36,
            "name": "Clever Clover Obols",
            "description": "Obols give +{% more LUK than what's listed",
            "bonus": "+{% more LUK from Obols"
        }),
        new TalentBase(37, <TalentModel>{
            "id": 37,
            "name": "Skilliest Statue",
            "description": "'EhExPee', 'Kachow', and 'Feasty' statues give {% higher bonuses",
            "bonus": "+{% higher bonuses"
        }),
        new TalentBase(38, <TalentModel>{
            "id": 38,
            "name": "Bliss N Chips",
            "description": "+{ Max LV to 'Happy Dude', and +} Max LV to Lucky Horseshoe",
            "bonus": "+{ Max LV & +} Max LV"
        }),
        new TalentBase(39, <TalentModel>{
            "id": 39,
            "name": "Colloquial Containers",
            "description": "Each Lv of 'Lotto Skills' Bubble raises max Lv of 'Sleepin On The Job' Talent, up to +{",
            "bonus": "+{ Max LV for Sleep On Job"
        }),
        new TalentBase(40, <TalentModel>{
            "id": 40,
            "name": "Maestro Transfusion",
            "description": "+{% Skill EXP Gain, and -}% Skill Efficiency. Affects all Skills.",
            "bonus": "+{% EXP gain & -}% Efficiency"
        }),
        new TalentBase(41, <TalentModel>{
            "id": 41,
            "name": "Crystal Countdown",
            "description": "Killing a Crystal or Giant lowers REQ Exp of a random skill by 2%. Stacks up to {%.",
            "bonus": "+{% max exp reduction"
        }),
        new TalentBase(42, <TalentModel>{
            "id": 42,
            "name": "Left Hand Of Learning",
            "description": "+{% Skill EXP Gain for your other characters, if their Skill LV is lower than Maestro's.",
            "bonus": "+{% Skill EXP to family"
        }),
        new TalentBase(43, <TalentModel>{
            "id": 43,
            "name": "Right Hand Of Action",
            "description": "+{% Skill Efficiency for your other characters, if their Skill LV is lower than Maestro's.",
            "bonus": "+{% Skill Eff to family"
        }),
        new TalentBase(44, <TalentModel>{
            "id": 44,
            "name": "Jman Was Better",
            "description": "+{ Talent Points for the 'Journeyman' tab. Maestro not worth the wait, eh?",
            "bonus": "+1 Journeyman Point"
        }),
        new TalentBase(45, <TalentModel>{
            "id": 45,
            "name": "Void Trial Rerun",
            "description": "Begin a Speedrun, lasts for {s. Gives } Void Talent Pts per portal unlocked from kills.",
            "bonus": "+{s Speedrun Total Time"
        }),
        new TalentBase(46, <TalentModel>{
            "id": 46,
            "name": "Void Radius",
            "description": "Hits every mob within {px. Also gives +}% Multikill Per Tier for 20 sec if speedrunning.",
            "bonus": "+{px hit range"
        }),
        new TalentBase(47, <TalentModel>{
            "id": 47,
            "name": "Bossing Vain",
            "description": "Boss kills count as portals. Also, each unique boss kill during the speedrun makes mobs respawn +}% faster",
            "bonus": "+}% Bonus per Boss Kill"
        }),
        new TalentBase(48, <TalentModel>{
            "id": 48,
            "name": "Quad Jab",
            "description": "Punches now hit a 4th time for {% dmg. The other hits do +}% more Dmg",
            "bonus": "+{% 4th Dmg & +} other Dmg"
        }),
        new TalentBase(49, <TalentModel>{
            "id": 49,
            "name": "Enhancement Eclipse",
            "description": "Enhances a new Talent for another class every 25 points invested, up to 250.",
            "bonus": "New Enhancement every 25 Pts"
        }),
        new TalentBase(50, <TalentModel>{
            "id": 50,
            "name": "Power Orb",
            "description": "+{% DMG for all characters, for every 50 Class LV they are over 200.",
            "bonus": "+{% DMG per 50 Class LV"
        }),
        new TalentBase(51, <TalentModel>{
            "id": 51,
            "name": "Eternal Str",
            "description": "+{ base STR for all characters. Also +} max LV to 'Fist of Rage'",
            "bonus": "+{ base STR and Max LV"
        }),
        new TalentBase(52, <TalentModel>{
            "id": 52,
            "name": "Eternal Agi",
            "description": "+{ base AGI for all characters. Also +} max LV to 'Quickness Boots'",
            "bonus": "+{ base AGI and Max LV"
        }),
        new TalentBase(53, <TalentModel>{
            "id": 53,
            "name": "Eternal Wis",
            "description": "+{ base WIS for all characters. Also +} max LV to 'Book of the Wise'",
            "bonus": "+{ base WIS and Max LV"
        }),
        new TalentBase(54, <TalentModel>{
            "id": 54,
            "name": "Eternal Luk",
            "description": "+{ base LUK for all characters. Also +} max LV to 'Lucky Horseshoe'",
            "bonus": "+{ base LUK and Max LV"
        }),
        new TalentBase(55, <TalentModel>{
            "id": 55,
            "name": "Exp Cultivation",
            "description": "+{% Class EXP for all characters.",
            "bonus": "+{% Class EXP"
        }),
        new TalentBase(56, <TalentModel>{
            "id": 56,
            "name": "Voodoo Statufication",
            "description": "All statues give {% higher Bonuses to all characters",
            "bonus": "+{% higher bonuses"
        }),
        new TalentBase(57, <TalentModel>{
            "id": 57,
            "name": "Species Epoch",
            "description": "+{% Critters and Souls per combined Trapping and Worship LV above 100",
            "bonus": "+{% Critters and Souls"
        }),
        new TalentBase(58, <TalentModel>{
            "id": 58,
            "name": "Master Of The System",
            "description": "+{% Multikill per tier per 5 maps of Speedrun highscore. Applies to all characters.",
            "bonus": "+{% Multikill per Tier"
        }),
        new TalentBase(59, <TalentModel>{
            "id": 59,
            "name": "Blood Marrow",
            "description": "+{% Multiplicative Meal Cooking Spd per total LV of all Meals upgraded on the Dinner Table Menu",
            "bonus": "+{% Meal Spd per Upg LV"
        }),
        new TalentBase(60, <TalentModel>{
            "id": 60,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(61, <TalentModel>{
            "id": 61,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(62, <TalentModel>{
            "id": 62,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(63, <TalentModel>{
            "id": 63,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(64, <TalentModel>{
            "id": 64,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(65, <TalentModel>{
            "id": 65,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(66, <TalentModel>{
            "id": 66,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(67, <TalentModel>{
            "id": 67,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(68, <TalentModel>{
            "id": 68,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(69, <TalentModel>{
            "id": 69,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(70, <TalentModel>{
            "id": 70,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(71, <TalentModel>{
            "id": 71,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(72, <TalentModel>{
            "id": 72,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(73, <TalentModel>{
            "id": 73,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(74, <TalentModel>{
            "id": 74,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(75, <TalentModel>{
            "id": 75,
            "name": "Happy Dude",
            "description": "Increases Exp Gain for all Skills by {%",
            "bonus": "+{% Exp Gain"
        }),
        new TalentBase(76, <TalentModel>{
            "id": 76,
            "name": "Knucklebuster",
            "description": "Increases Critical Hit Damage by {%",
            "bonus": "+{% Critical Damage"
        }),
        new TalentBase(77, <TalentModel>{
            "id": 77,
            "name": "Feather Flight",
            "description": "Increases Movement Speed by {%",
            "bonus": "+{% Move Speed"
        }),
        new TalentBase(78, <TalentModel>{
            "id": 78,
            "name": "Extra Bags",
            "description": "Carry Capacity for materials is increased by {%",
            "bonus": "+{% Mat Carry Cap"
        }),
        new TalentBase(79, <TalentModel>{
            "id": 79,
            "name": "Sleepin' On The Job",
            "description": "AFK Gains Rate for Fighting is increased by {%",
            "bonus": "+{% AFK Gains Rate"
        }),
        new TalentBase(80, <TalentModel>{
            "id": 80,
            "name": "Bullseye",
            "description": "Increases base Accuracy when attacking all monsters by {",
            "bonus": "+{ Accuracy"
        }),
        new TalentBase(81, <TalentModel>{
            "id": 81,
            "name": "Str Summore",
            "description": "+{ Max Talent Level for 'Fist of Rage'",
            "bonus": "+{ Max Lv"
        }),
        new TalentBase(82, <TalentModel>{
            "id": 82,
            "name": "Kapow!",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(83, <TalentModel>{
            "id": 83,
            "name": "Bullseye",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(84, <TalentModel>{
            "id": 84,
            "name": "Filler",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(85, <TalentModel>{
            "id": 85,
            "name": "Brute Efficiency",
            "description": "Increases the total efficiency of all specialized skills by {%",
            "bonus": "+{% Efficiency"
        }),
        new TalentBase(86, <TalentModel>{
            "id": 86,
            "name": "Meat Shank",
            "description": "Damage dealt is increased by {% for every power of 10 Max HP you have",
            "bonus": "+{% Damage"
        }),
        new TalentBase(87, <TalentModel>{
            "id": 87,
            "name": "Critikill",
            "description": "Increases Critical Hit Damage by {%",
            "bonus": "+{% Critical Damage"
        }),
        new TalentBase(88, <TalentModel>{
            "id": 88,
            "name": "Idle Brawling",
            "description": "AFK Gains Rate for Fighting is increased by {%",
            "bonus": "+{% AFK Gains Rate"
        }),
        new TalentBase(89, <TalentModel>{
            "id": 89,
            "name": "Idle Skilling",
            "description": "AFK Gains Rate for all Specialized Skills is increased by {%",
            "bonus": "+{% AFK Gains Rate"
        }),
        new TalentBase(90, <TalentModel>{
            "id": 90,
            "name": "Power Strike",
            "description": "Slash forward dealing {% damage to up to 2 monsters",
            "bonus": "+{% Damage"
        }),
        new TalentBase(91, <TalentModel>{
            "id": 91,
            "name": "Whirl",
            "description": "Swing your weapon around you dealing {% damage to up to } monsters",
            "bonus": "+{% Damage & +} Mobs Hit"
        }),
        new TalentBase(92, <TalentModel>{
            "id": 92,
            "name": "Health Overdrive",
            "description": "Increase max HP by {%",
            "bonus": "+{% HP"
        }),
        new TalentBase(93, <TalentModel>{
            "id": 93,
            "name": "Double Strike",
            "description": "Basic Attacks with Warrior Weapons have a {% chance to hit twice",
            "bonus": "{% Double Hit Chance"
        }),
        new TalentBase(94, <TalentModel>{
            "id": 94,
            "name": "Firmly Grasp It",
            "description": "Temporarily boosts base STR by { for } minutes",
            "bonus": "+{ STR & +} Mins"
        }),
        new TalentBase(95, <TalentModel>{
            "id": 95,
            "name": "Strength In Numbers",
            "description": "STR's effect on both Damage and HP is increased by {%",
            "bonus": "+{% Effect"
        }),
        new TalentBase(96, <TalentModel>{
            "id": 96,
            "name": "'str'ess Tested Garb",
            "description": "All Equipment gives {% more STR than what's listed",
            "bonus": "+{% more STR from equips"
        }),
        new TalentBase(97, <TalentModel>{
            "id": 97,
            "name": "Carry A Big Stick",
            "description": "The effect Weapon Power has on Damage Dealt is increased by {%",
            "bonus": "+{% Weapon Power Effect"
        }),
        new TalentBase(98, <TalentModel>{
            "id": 98,
            "name": "Absolute Unit",
            "description": "+{ base STR",
            "bonus": "+{ STR"
        }),
        new TalentBase(99, <TalentModel>{
            "id": 99,
            "name": "Haungry For Gold",
            "description": "Golden Food bonuses are increased by {%",
            "bonus": "+{% Bonus"
        }),
        new TalentBase(100, <TalentModel>{
            "id": 100,
            "name": "Big Pick",
            "description": "Swings forward and mines the rock with +{% bonus Mining Efficiency",
            "bonus": "+{% Efficiency"
        }),
        new TalentBase(101, <TalentModel>{
            "id": 101,
            "name": "Copper Collector",
            "description": "Mining Efficiency is increased by +{% for every power of 10 Copper Ore in Storage Chest.",
            "bonus": "+{% efficiency"
        }),
        new TalentBase(102, <TalentModel>{
            "id": 102,
            "name": "Motherlode Miner",
            "description": "+{% base multi-ore drop chance. This can trigger up to 4 times in a row per swing.",
            "bonus": "+{% Multi-Ore Base Chance"
        }),
        new TalentBase(103, <TalentModel>{
            "id": 103,
            "name": "Tool Proficiency",
            "description": "Pickaxes give +{% more Mining Power than whats listed for every 10 Mining Lv you have",
            "bonus": "+{% POW per 10 Mining Lv"
        }),
        new TalentBase(104, <TalentModel>{
            "id": 104,
            "name": "Tempestuous Emotions",
            "description": "Increases Exp Gain for all Specialized Skills by {%",
            "bonus": "+{% Exp Gain"
        }),
        new TalentBase(105, <TalentModel>{
            "id": 105,
            "name": "Bear Swipe",
            "description": "A big ol' bear claw swipes up to 5 monsters in front of you, dealing }% damage",
            "bonus": "+}% dmg"
        }),
        new TalentBase(106, <TalentModel>{
            "id": 106,
            "name": "Axe Hurl",
            "description": "Throws axe in a downward arc, which deals {% dmg to up to } monsters.",
            "bonus": "+{% dmg & +} mobs"
        }),
        new TalentBase(107, <TalentModel>{
            "id": 107,
            "name": "Mocking Shout",
            "description": "Every 0.5 sec, monsters move toward you and heal for {% HP. Lasts for } seconds",
            "bonus": "+1% heal, +} sec"
        }),
        new TalentBase(108, <TalentModel>{
            "id": 108,
            "name": "No Pain No Gain",
            "description": "Reduces max HP by {%, increases damage by }%. Also, you take double damage.",
            "bonus": "-{% HP & +}% damage"
        }),
        new TalentBase(109, <TalentModel>{
            "id": 109,
            "name": "Monster Decimator",
            "description": "There is a {% chance for a monster kill to be counted as double for opening portals and killcount.",
            "bonus": "+{% double count chance"
        }),
        new TalentBase(110, <TalentModel>{
            "id": 110,
            "name": "Apocalypse Zow",
            "description": "+{% Dmg for every monster you kill over 100,000 times. Counts } monster types",
            "bonus": "+{% Dmg & +1 mob type"
        }),
        new TalentBase(111, <TalentModel>{
            "id": 111,
            "name": "Fistful Of Obol",
            "description": "Obols give +{% more STR than what's listed",
            "bonus": "+{% more STR from Obols"
        }),
        new TalentBase(112, <TalentModel>{
            "id": 112,
            "name": "Strongest Statues",
            "description": "'Power', 'Mining', and 'Oceanman' statues give {% higher bonuses",
            "bonus": "+{% higher bonuses"
        }),
        new TalentBase(113, <TalentModel>{
            "id": 113,
            "name": "Blind Adrenaline",
            "description": "+}% Damage. -}% Mastery. Mastery is how big your min damage is compared to max.",
            "bonus": "+{% Dmg & -}% Mastery"
        }),
        new TalentBase(114, <TalentModel>{
            "id": 114,
            "name": "Beefy Bottles",
            "description": "Each Lv of 'Warriors Rule' Bubble raises max Lv of 'CritiKill' Talent, up to +{",
            "bonus": "+{ Max LV for Critikill Talent"
        }),
        new TalentBase(115, <TalentModel>{
            "id": 115,
            "name": "Worming Undercover",
            "description": "{% chance to wake the sleeper agent worm within the fish, letting you instantly catch",
            "bonus": "+1% Chance"
        }),
        new TalentBase(116, <TalentModel>{
            "id": 116,
            "name": "Bobbin' Bobbers",
            "description": "+{% Minigame reward, and +1 Fishing Power per pt of your Highscore, up to +}",
            "bonus": "+{% reward & +} Cap"
        }),
        new TalentBase(117, <TalentModel>{
            "id": 117,
            "name": "All Fish Diet",
            "description": "+{% Fishing EXP, since like, fish is brain food and so it makes sense that... eh forget it.",
            "bonus": "+1.5% Fishing EXP"
        }),
        new TalentBase(118, <TalentModel>{
            "id": 118,
            "name": "Catching Some Zzz's",
            "description": "+{% Away Gains for Fishing only. Just fishing. It totally doesn't boost anything else!",
            "bonus": "+{% Fishing Away Gains"
        }),
        new TalentBase(119, <TalentModel>{
            "id": 119,
            "name": "Back To Basics",
            "description": "+{ Talent Points for the 'Warrior' talent tab, and +10 dmg to these Talents' feelings!",
            "bonus": "+1 Talent Pt"
        }),
        new TalentBase(120, <TalentModel>{
            "id": 120,
            "name": "Shockwave Slash",
            "description": "Slash forward, causing a shockwave which deals {% dmg to up to } enemies",
            "bonus": "+{% DMG & +} Mobs hit"
        }),
        new TalentBase(121, <TalentModel>{
            "id": 121,
            "name": "Daggerang",
            "description": "Throw a dagger which comes right back to you, dealing {% Dmg to up to } mobs",
            "bonus": "+{% DMG & +} Mobs hit"
        }),
        new TalentBase(122, <TalentModel>{
            "id": 122,
            "name": "Bricky Skin",
            "description": "Block {% of all damage. Also, passively gives +} base DEF at all times, even when not in use!",
            "bonus": "+{% Block, +} Base DEF"
        }),
        new TalentBase(123, <TalentModel>{
            "id": 123,
            "name": "Mastery Up",
            "description": "+{% Mastery. This affects how big your minimum damage is compared to max damage!",
            "bonus": "+{% Mastery"
        }),
        new TalentBase(124, <TalentModel>{
            "id": 124,
            "name": "Balanced Spirit",
            "description": "Boosts Accuracy and DEF by +{%, but lowers damage by -}%",
            "bonus": "+{% Acc/DEF, -}% Dmg"
        }),
        new TalentBase(125, <TalentModel>{
            "id": 125,
            "name": "Precision Power",
            "description": "+{% Dmg per Refinery Rank if accuracy is 1.5x higher than needed for 100% hit chance",
            "bonus": "+{% Dmg if ACC big"
        }),
        new TalentBase(126, <TalentModel>{
            "id": 126,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(127, <TalentModel>{
            "id": 127,
            "name": "Shieldiest Statues",
            "description": "'Power', 'Mining', and 'Defence' statues give {% higher bonuses",
            "bonus": "+{% higher bonuses"
        }),
        new TalentBase(128, <TalentModel>{
            "id": 128,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(129, <TalentModel>{
            "id": 129,
            "name": "Blocky Bottles",
            "description": "Each Lv of 'Warriors Rule' Bubble raises max Lv of 'Meat Shank' Talent, up to +{",
            "bonus": "+{ Max LV for Meat Shank"
        }),
        new TalentBase(130, <TalentModel>{
            "id": 130,
            "name": "Refinery Throttle",
            "description": "Automatically trigger { Refinery Cycles. Still costs materials, though.",
            "bonus": "+1 Cycle Every 8 Lvs"
        }),
        new TalentBase(131, <TalentModel>{
            "id": 131,
            "name": "Redox Rates",
            "description": "+{% Build Speed per power of 10 Redox Salts in your Storage Chest",
            "bonus": "+{% Build Spd"
        }),
        new TalentBase(132, <TalentModel>{
            "id": 132,
            "name": "Sharper Saws",
            "description": "+{% Construction EXP gain. More like Cogstruction am I right fellas?",
            "bonus": "+{% Construction EXP"
        }),
        new TalentBase(133, <TalentModel>{
            "id": 133,
            "name": "Super Samples",
            "description": "+{% Sample Size when taking Samples for the 3d printer.",
            "bonus": "+{% Sample Size"
        }),
        new TalentBase(134, <TalentModel>{
            "id": 134,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(135, <TalentModel>{
            "id": 135,
            "name": "Fired Up",
            "description": "Inflame yourself for {s, boosting attack spd. Basic attacks refresh time you are inflamed.",
            "bonus": "+{s Inflame Timer"
        }),
        new TalentBase(136, <TalentModel>{
            "id": 136,
            "name": "Combustion",
            "description": "If inflamed, set off a combustion explosion which deals {% dmg to up to } mobs near you",
            "bonus": "+{% DMG & +} Mobs hit"
        }),
        new TalentBase(137, <TalentModel>{
            "id": 137,
            "name": "Serrated Swipe",
            "description": "Slashes repeatedly if you're inflamed, dealing {% dmg to a max of } mobs",
            "bonus": "+{% dmg & +} Mob"
        }),
        new TalentBase(138, <TalentModel>{
            "id": 138,
            "name": "Ember Bear",
            "description": "Ignites the bear claw, boosting max mobs hit to 12 and multihit by {%",
            "bonus": "+{% Claw Multihit chance"
        }),
        new TalentBase(139, <TalentModel>{
            "id": 139,
            "name": "Ferocity Strike",
            "description": "Basic Attacks with Warrior Weapons have a {% chance to hit again",
            "bonus": "{% Chance"
        }),
        new TalentBase(140, <TalentModel>{
            "id": 140,
            "name": "Tough Steaks",
            "description": "+{ Weapon Power for every 10 Cooking Lvs of this character.",
            "bonus": "+{ Wep Power per 10 Lv"
        }),
        new TalentBase(141, <TalentModel>{
            "id": 141,
            "name": "Charred Skulls",
            "description": "+{% Kill per Kill per 1000 STR. Each kill is worth more for opening portals and Deathnote!",
            "bonus": "+{% Kill Per Kill Per 1000"
        }),
        new TalentBase(142, <TalentModel>{
            "id": 142,
            "name": "Skill Strengthen",
            "description": "STR has a {% larger impact on Skill Efficiency. Also, +} STR.",
            "bonus": "+{% impact & } STR"
        }),
        new TalentBase(143, <TalentModel>{
            "id": 143,
            "name": "Overblown Testosterone",
            "description": "+{% STR, and +} Max Talent Lv for 'Fist of Rage'",
            "bonus": "+{% STR & +} Max LV"
        }),
        new TalentBase(144, <TalentModel>{
            "id": 144,
            "name": "The Family Guy",
            "description": "+{% larger Family Bonuses than what is displayed from bonuses given by this player",
            "bonus": "+{% Bonus"
        }),
        new TalentBase(145, <TalentModel>{
            "id": 145,
            "name": "Taste Test",
            "description": "Finishes all recipes, but the kitchens keep {% of the fire.",
            "bonus": "+{% of the Fire Kept"
        }),
        new TalentBase(146, <TalentModel>{
            "id": 146,
            "name": "Apocalypse Chow",
            "description": "+{% Cooking EXP and Eff for every mob you kill over 1m times up to } mobs",
            "bonus": "+{% Bonus & +} Mob"
        }),
        new TalentBase(147, <TalentModel>{
            "id": 147,
            "name": "Waiting To Cool",
            "description": "+{% Cooking AFK Gains rate. Gotta wait for things to cool by the window sill!",
            "bonus": "+{% AFK Gains rate"
        }),
        new TalentBase(148, <TalentModel>{
            "id": 148,
            "name": "Overflowing Ladle",
            "description": "Ladles used on this character give +{% more AFK time than normal",
            "bonus": "+{% Better Ladles"
        }),
        new TalentBase(149, <TalentModel>{
            "id": 149,
            "name": "Symbols Of Beyond ~r",
            "description": "+{ Lv for all talents higher than Lv 1. This bonus goes up every 20 lvs",
            "bonus": "+1 all LVs every 20 LVs"
        }),
        new TalentBase(150, <TalentModel>{
            "id": 150,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(151, <TalentModel>{
            "id": 151,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(152, <TalentModel>{
            "id": 152,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(153, <TalentModel>{
            "id": 153,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(154, <TalentModel>{
            "id": 154,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(155, <TalentModel>{
            "id": 155,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(156, <TalentModel>{
            "id": 156,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(157, <TalentModel>{
            "id": 157,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(158, <TalentModel>{
            "id": 158,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(159, <TalentModel>{
            "id": 159,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(160, <TalentModel>{
            "id": 160,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(161, <TalentModel>{
            "id": 161,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(162, <TalentModel>{
            "id": 162,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(163, <TalentModel>{
            "id": 163,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(164, <TalentModel>{
            "id": 164,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(165, <TalentModel>{
            "id": 165,
            "name": "Knightly Disciple",
            "description": "Spawn a knight disciple who generates shockwaves for { sec.",
            "bonus": "+0.15 sec duration"
        }),
        new TalentBase(166, <TalentModel>{
            "id": 166,
            "name": "Mega Mongorang",
            "description": "Your daggerang is now +{% larger in size, and hits up to } more mobs.",
            "bonus": "+{% Size & +} Mobs"
        }),
        new TalentBase(167, <TalentModel>{
            "id": 167,
            "name": "Divine Intervention",
            "description": "While active if all mobs on screen are dead, instantly revive all. Also +{% crit dmg",
            "bonus": "+{% crit dmg"
        }),
        new TalentBase(168, <TalentModel>{
            "id": 168,
            "name": "Orb Of Remembrance",
            "description": "+1% active EXP and Drop Rate per mob kill shown above Orb. Orb lasts for { sec",
            "bonus": "+0.4 sec Duration"
        }),
        new TalentBase(169, <TalentModel>{
            "id": 169,
            "name": "Imbued Shockwaves",
            "description": "Every basic attack with a spear has a {% chance of sending out a shockwave.",
            "bonus": "+{% shockwave chance"
        }),
        new TalentBase(170, <TalentModel>{
            "id": 170,
            "name": "Gamer Strength",
            "description": "+{ Weapon Power for every 10 Gaming Lvs of this character.",
            "bonus": "+{ Wep Power per 10 Lv"
        }),
        new TalentBase(171, <TalentModel>{
            "id": 171,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(172, <TalentModel>{
            "id": 172,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(173, <TalentModel>{
            "id": 173,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(174, <TalentModel>{
            "id": 174,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(175, <TalentModel>{
            "id": 175,
            "name": "Undying Passion",
            "description": "+{% Chance to get Gaming AFK progress when claiming AFK gains, but not from candy.",
            "bonus": "+{% chance"
        }),
        new TalentBase(176, <TalentModel>{
            "id": 176,
            "name": "1000 Hours Played",
            "description": "+{% Gaming EXP gain for all characters!",
            "bonus": "+{% Gaming EXP"
        }),
        new TalentBase(177, <TalentModel>{
            "id": 177,
            "name": "Bitty Litty",
            "description": "+{% Bits gained per Gaming LV, no matter which character you're on!",
            "bonus": "+{% bits per gaming lv"
        }),
        new TalentBase(178, <TalentModel>{
            "id": 178,
            "name": "King Of The Remembered",
            "description": "+{% printer output for every POW 10 kills ever done with the rememberance orb.",
            "bonus": "+{% printer output"
        }),
        new TalentBase(179, <TalentModel>{
            "id": 179,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(180, <TalentModel>{
            "id": 180,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(181, <TalentModel>{
            "id": 181,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(182, <TalentModel>{
            "id": 182,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(183, <TalentModel>{
            "id": 183,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(184, <TalentModel>{
            "id": 184,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(185, <TalentModel>{
            "id": 185,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(186, <TalentModel>{
            "id": 186,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(187, <TalentModel>{
            "id": 187,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(188, <TalentModel>{
            "id": 188,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(189, <TalentModel>{
            "id": 189,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(190, <TalentModel>{
            "id": 190,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(191, <TalentModel>{
            "id": 191,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(192, <TalentModel>{
            "id": 192,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(193, <TalentModel>{
            "id": 193,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(194, <TalentModel>{
            "id": 194,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(195, <TalentModel>{
            "id": 195,
            "name": "Wraith Form",
            "description": "Enter/Exit Wraith Form to collect Bones from mobs, while coping with new combat stats. Also gives +{% Wraith DMG",
            "bonus": "+{% Wraith Form DMG"
        }),
        new TalentBase(196, <TalentModel>{
            "id": 196,
            "name": "Grimoire",
            "description": "Opens the Grimoire, which upgrades Wraith Form and much more. Also gives a passive +{% boost to Bones found.",
            "bonus": "+{% Bones Found"
        }),
        new TalentBase(197, <TalentModel>{
            "id": 197,
            "name": "Sentinel Axes",
            "description": "All axes are now +{% bigger and hits } more mobs. You also throw axes every basic attack.",
            "bonus": "+{% Size & +} Mobs"
        }),
        new TalentBase(198, <TalentModel>{
            "id": 198,
            "name": "Graveyard Shift",
            "description": "Spawns a Horde. When killed, respawns and boosts Bones found by +{%. Also normal mobs respawn +}% faster.",
            "bonus": "+{% Bones +}% Respawn"
        }),
        new TalentBase(199, <TalentModel>{
            "id": 199,
            "name": "Detonation",
            "description": "{% chance to trigger a combustion explosion when defeating a horde. Also, +}% larger combustion range",
            "bonus": "+{% chance & +}% range"
        }),
        new TalentBase(200, <TalentModel>{
            "id": 200,
            "name": "Marauder Style",
            "description": "+{% Wraith DMG and Accuracy per 100 Grimoire Upgrades total",
            "bonus": "+{% DMG & Acc"
        }),
        new TalentBase(201, <TalentModel>{
            "id": 201,
            "name": "Bulwark Style",
            "description": "+{% Wraith Defence and HP per 100 Grimoire Upgrades total",
            "bonus": "+{% Defence and HP"
        }),
        new TalentBase(202, <TalentModel>{
            "id": 202,
            "name": "Famine O' Fish",
            "description": "+{% Wraith Crit Chance, and +}% Wraith Crit DMG, per POW 10 Fishing Efficiency",
            "bonus": "+{% crit, +}% dmg"
        }),
        new TalentBase(203, <TalentModel>{
            "id": 203,
            "name": "Built Different",
            "description": "+{ base STR",
            "bonus": "+{ STR"
        }),
        new TalentBase(204, <TalentModel>{
            "id": 204,
            "name": "Ribbon Winning",
            "description": "There's a {% chance to get an extra ribbon every day! Works for all players of course.",
            "bonus": "+{% Xtra Ribbon Chance"
        }),
        new TalentBase(205, <TalentModel>{
            "id": 205,
            "name": "Mass Irrigation",
            "description": "{x Crop Evo chance. Also, instagrows give 2x more growth for selected crop, and also grow all crops above and below!",
            "bonus": "+{x Crop Evo Chance"
        }),
        new TalentBase(206, <TalentModel>{
            "id": 206,
            "name": "Agricultural 'preciation",
            "description": "+{% Farming EXP and +{% Land Rank EXP gain. Works on all characters!",
            "bonus": "+{% Farming & Rank EXP"
        }),
        new TalentBase(207, <TalentModel>{
            "id": 207,
            "name": "Dank Ranks",
            "description": "All bonuses in Land Rank Database gives a {x higher bonus!",
            "bonus": "+{x bonus"
        }),
        new TalentBase(208, <TalentModel>{
            "id": 208,
            "name": "Wraith Overlord",
            "description": "+{% DMG MULTI for all characters per POW 10 wraith bones ever collected.",
            "bonus": "+{% DMG per POW 10"
        }),
        new TalentBase(209, <TalentModel>{
            "id": 209,
            "name": "Apocalypse Wow",
            "description": "+{% Gold Food Effect for every monster you kill 1 billion times on this class. Bonus works for all players!",
            "bonus": "+{% Gold Food effect"
        }),
        new TalentBase(210, <TalentModel>{
            "id": 210,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(211, <TalentModel>{
            "id": 211,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(212, <TalentModel>{
            "id": 212,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(213, <TalentModel>{
            "id": 213,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(214, <TalentModel>{
            "id": 214,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(215, <TalentModel>{
            "id": 215,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(216, <TalentModel>{
            "id": 216,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(217, <TalentModel>{
            "id": 217,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(218, <TalentModel>{
            "id": 218,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(219, <TalentModel>{
            "id": 219,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(220, <TalentModel>{
            "id": 220,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(221, <TalentModel>{
            "id": 221,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(222, <TalentModel>{
            "id": 222,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(223, <TalentModel>{
            "id": 223,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(224, <TalentModel>{
            "id": 224,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(225, <TalentModel>{
            "id": 225,
            "name": "Castle Convene",
            "description": "Teleports you to the Royal Castle. Also, +{% Resource Collection Rate for all outposts!",
            "bonus": "+{% Resource Collection"
        }),
        new TalentBase(226, <TalentModel>{
            "id": 226,
            "name": "Royal Armory",
            "description": "Opens the Royal Armory, letting you spend Royal Resources to expand your Kingdom. Also, +{% Resource Collection!",
            "bonus": "+{% Resource Collection"
        }),
        new TalentBase(227, <TalentModel>{
            "id": 227,
            "name": "Guardian Disciple",
            "description": "Spawn a Guardian Disciple for { sec, who throw daggerangs and make mobs who respawn nearby Regal Mobs.",
            "bonus": "+0.1 sec duration"
        }),
        new TalentBase(228, <TalentModel>{
            "id": 228,
            "name": "Orb Of Verisimilitude",
            "description": "The Orb lasts +{ seconds longer, and now gets +2 kills from Regal Mobs.",
            "bonus": "+{s Orb Duration"
        }),
        new TalentBase(229, <TalentModel>{
            "id": 229,
            "name": "Regal Intervention",
            "description": "When D.I. respawns all monsters, there's a {% chance that } Regal mobs are spawned too!",
            "bonus": "+{% chance & +} mobs"
        }),
        new TalentBase(230, <TalentModel>{
            "id": 230,
            "name": "Industrial Politics",
            "description": "All outposts get a {x boost to their Resource Collection Rate",
            "bonus": "+{x Resource Collection"
        }),
        new TalentBase(231, <TalentModel>{
            "id": 231,
            "name": "Warbound Politics",
            "description": "All forms of clearing mobs to build outposts, via Militia or Yourself, is {x more effective",
            "bonus": "+{x Mob Clearing"
        }),
        new TalentBase(232, <TalentModel>{
            "id": 232,
            "name": "Aesthetic Politics",
            "description": "Monsters in outposts drop Marble {x more often",
            "bonus": "+{x Marble Drop Rate"
        }),
        new TalentBase(233, <TalentModel>{
            "id": 233,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(234, <TalentModel>{
            "id": 234,
            "name": "Lil' Orblets",
            "description": "The Orb drops 1 orblet every 1000 kills, with a {% chance to drop two. Use this talent to open the Orblet shop!",
            "bonus": "+{% chance for 2x Orblets"
        }),
        new TalentBase(235, <TalentModel>{
            "id": 235,
            "name": "Amber Hoard",
            "description": "All Spelunking Shop upgrades are {% cheaper for every total Royal Statue LV you have.",
            "bonus": "{% Cheaper Upg"
        }),
        new TalentBase(236, <TalentModel>{
            "id": 236,
            "name": "Spelunking Specialty",
            "description": "+{% Max Stamina and }x Spelunking EXP gain. This works on all characters!",
            "bonus": "+{% Max & }x EXP"
        }),
        new TalentBase(237, <TalentModel>{
            "id": 237,
            "name": "Pit O' Pages",
            "description": "{x Spelunking Efficiency and +}% Spelunking Speed for finding Spelunky Pages! Works on all chars.",
            "bonus": "{x Eff & }% Speed"
        }),
        new TalentBase(238, <TalentModel>{
            "id": 238,
            "name": "Grand Vein",
            "description": "{x higher Grand Discovery Chance in Spelunking. Works on all characters!",
            "bonus": "{x G.D. chance"
        }),
        new TalentBase(239, <TalentModel>{
            "id": 239,
            "name": "Graded Rate",
            "description": "+{% Drop Rate per Resource Grade across all worlds.",
            "bonus": "+{% DR per Grade"
        }),
        new TalentBase(240, <TalentModel>{
            "id": 240,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(241, <TalentModel>{
            "id": 241,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(242, <TalentModel>{
            "id": 242,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(243, <TalentModel>{
            "id": 243,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(244, <TalentModel>{
            "id": 244,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(245, <TalentModel>{
            "id": 245,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(246, <TalentModel>{
            "id": 246,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(247, <TalentModel>{
            "id": 247,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(248, <TalentModel>{
            "id": 248,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(249, <TalentModel>{
            "id": 249,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(250, <TalentModel>{
            "id": 250,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(251, <TalentModel>{
            "id": 251,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(252, <TalentModel>{
            "id": 252,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(253, <TalentModel>{
            "id": 253,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(254, <TalentModel>{
            "id": 254,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(255, <TalentModel>{
            "id": 255,
            "name": "Health Booster",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(256, <TalentModel>{
            "id": 256,
            "name": "Mana Booster",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(257, <TalentModel>{
            "id": 257,
            "name": "Knowledge Booster",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(258, <TalentModel>{
            "id": 258,
            "name": "Spare Change",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(259, <TalentModel>{
            "id": 259,
            "name": "Beginners Luck",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(260, <TalentModel>{
            "id": 260,
            "name": "Sharpened Axe",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(261, <TalentModel>{
            "id": 261,
            "name": "Gilded Sword",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(262, <TalentModel>{
            "id": 262,
            "name": "Kapow!",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(263, <TalentModel>{
            "id": 263,
            "name": "Elusive Efficiency",
            "description": "Increases the total efficiency of all specialized skills by {%",
            "bonus": "+{% Efficiency"
        }),
        new TalentBase(264, <TalentModel>{
            "id": 264,
            "name": "Bucklered Up",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(265, <TalentModel>{
            "id": 265,
            "name": "Focused Soul",
            "description": "EXP Gain for all Specialized Skills is increased by {%",
            "bonus": "+{% EXP gain in Spec Skills"
        }),
        new TalentBase(266, <TalentModel>{
            "id": 266,
            "name": "Featherweight",
            "description": "Increases Movement Speed by {% so you can outrun those slowpoke Warriors and Mages",
            "bonus": "+{% Move Speed"
        }),
        new TalentBase(267, <TalentModel>{
            "id": 267,
            "name": "I See You",
            "description": "Increases Critical Hit Chance by {%",
            "bonus": "+{% Crit Chance"
        }),
        new TalentBase(268, <TalentModel>{
            "id": 268,
            "name": "Idle Shooting",
            "description": "AFK Gains Rate for Fighting is increased by {%",
            "bonus": "+{% AFK Gains Rate"
        }),
        new TalentBase(269, <TalentModel>{
            "id": 269,
            "name": "Broken Time",
            "description": "Production Speed in all Town Skills is increased by {%",
            "bonus": "+{% Production Speed"
        }),
        new TalentBase(270, <TalentModel>{
            "id": 270,
            "name": "Piercing Arrow",
            "description": "Shoots an arrow that deals {% damage to up to } monsters",
            "bonus": "+{% Damage & +} Mobs Hit"
        }),
        new TalentBase(271, <TalentModel>{
            "id": 271,
            "name": "Kung Fu Kick",
            "description": "Pushes back nearby monsters by { pixels while dealing }% damage",
            "bonus": "+{ pixels & +}% DMG"
        }),
        new TalentBase(272, <TalentModel>{
            "id": 272,
            "name": "Hema Overdrive",
            "description": "Increase max HP and max MP by {%",
            "bonus": "+{% HP and MP"
        }),
        new TalentBase(273, <TalentModel>{
            "id": 273,
            "name": "Strafe",
            "description": "Temporarily boosts Movement Speed by {% for } minutes",
            "bonus": "+{% Speed & +} Mins"
        }),
        new TalentBase(274, <TalentModel>{
            "id": 274,
            "name": "Have Another!",
            "description": "Basic Attacks have a {% chance to fire 1 additional arrow",
            "bonus": "+{% Chance"
        }),
        new TalentBase(275, <TalentModel>{
            "id": 275,
            "name": "Talented Reinvestor",
            "description": "Gives { extra Talent Point in the 'Calm Basics' Talent Tab",
            "bonus": "+{ more Pts per } AGI"
        }),
        new TalentBase(276, <TalentModel>{
            "id": 276,
            "name": "Garb Of Un'agi'ng Quality",
            "description": "All Equipment gives {% more AGI than what's listed",
            "bonus": "+{% more AGI from equips"
        }),
        new TalentBase(277, <TalentModel>{
            "id": 277,
            "name": "High Polymer Limbs",
            "description": "The effect Weapon Power has on Damage Dealt is increased by {%",
            "bonus": "+{% Weapon Power Effect"
        }),
        new TalentBase(278, <TalentModel>{
            "id": 278,
            "name": "Sanic Speed",
            "description": "+{ base AGI",
            "bonus": "+{ AGI"
        }),
        new TalentBase(279, <TalentModel>{
            "id": 279,
            "name": "Robbinghood",
            "description": "Monster drop rate increased by {%",
            "bonus": "+{% rarity"
        }),
        new TalentBase(280, <TalentModel>{
            "id": 280,
            "name": "Smeltin' Erryday",
            "description": "Every kill has a {% chance to give } seconds of instant forge progress",
            "bonus": "+{% for } forge secs"
        }),
        new TalentBase(281, <TalentModel>{
            "id": 281,
            "name": "Acme Anvil",
            "description": "Get 1 Anvil Production Point, and also gain +{ extra pts every 10 Smithing Lvs",
            "bonus": "+{ extra pts"
        }),
        new TalentBase(282, <TalentModel>{
            "id": 282,
            "name": "Yea I Already Know",
            "description": "Start with {% exp per 250 AGI when you lv up any Specialized Skill. Caps at }%.",
            "bonus": "+{% Exp, and +}% Cap"
        }),
        new TalentBase(283, <TalentModel>{
            "id": 283,
            "name": "Godly Creation",
            "description": "{% chance to apply a special bonus to any equip crafted at the anvil.",
            "bonus": "+{% Chance"
        }),
        new TalentBase(284, <TalentModel>{
            "id": 284,
            "name": "Veins Of The Infernal",
            "description": "Increases Damage Dealt by {% every 10 Smithing Levels (Capped at Smithing Lv 100)",
            "bonus": "+{% Damage"
        }),
        new TalentBase(285, <TalentModel>{
            "id": 285,
            "name": "Homing Arrows",
            "description": "Fires { arrows into the air, which seek out nearby monsters and deal }% damage",
            "bonus": "+{ arrow & +}% damage"
        }),
        new TalentBase(286, <TalentModel>{
            "id": 286,
            "name": "Magic Shortbow",
            "description": "Magic shortbows fire at your target, and up to { nearby monsters, for }% damage",
            "bonus": "+{ monsters & +}% dmg"
        }),
        new TalentBase(287, <TalentModel>{
            "id": 287,
            "name": "Flax Instastring",
            "description": "Basic attacks have a {% chance to spawn a Magic Shortbow.",
            "bonus": "+{% trigger chance"
        }),
        new TalentBase(288, <TalentModel>{
            "id": 288,
            "name": "Extendo Rangeo",
            "description": "Attack range is increased by +{ Pixels, and +}% accuracy, for a few minutes",
            "bonus": "+{px Range & +} mins"
        }),
        new TalentBase(289, <TalentModel>{
            "id": 289,
            "name": "Woah, That Was Fast!",
            "description": "All attack talent cooldowns are {% lower. No, not regular attacks lol",
            "bonus": "+{% lower cooldowns"
        }),
        new TalentBase(290, <TalentModel>{
            "id": 290,
            "name": "Speedna",
            "description": "+{% Damage for every 15% movement spd you have above 100% (Capped at 1000% Spd)",
            "bonus": "+{% damage"
        }),
        new TalentBase(291, <TalentModel>{
            "id": 291,
            "name": "Shoeful Of Obol",
            "description": "Obols give +{% more AGI than what is listed",
            "bonus": "+{% more AGI"
        }),
        new TalentBase(292, <TalentModel>{
            "id": 292,
            "name": "Shwifty Statues",
            "description": "'Speed', 'Anvil', and 'Ol Reliable' statues give +{% more bonus",
            "bonus": "+{% higher bonuses"
        }),
        new TalentBase(293, <TalentModel>{
            "id": 293,
            "name": "Agi Again",
            "description": "+{ Max Talent Level for 'Quickness Boots'",
            "bonus": "+{ Max Lv"
        }),
        new TalentBase(294, <TalentModel>{
            "id": 294,
            "name": "Velocity Vessels",
            "description": "Each Lv of 'Archer or Bust' Bubble raises max Lv of 'Featherweight', up to +{",
            "bonus": "+{ Max LV cap"
        }),
        new TalentBase(295, <TalentModel>{
            "id": 295,
            "name": "Teleki'net'ic Logs",
            "description": "+{% Catching Efficiency for every power of 10 Oak Logs in the storage chest",
            "bonus": "+{% Efficiency"
        }),
        new TalentBase(296, <TalentModel>{
            "id": 296,
            "name": "Briar Patch Runner",
            "description": "AGI has a +{% larger effect on Catching Efficiency than normal",
            "bonus": "+{% effect"
        }),
        new TalentBase(297, <TalentModel>{
            "id": 297,
            "name": "Bug Enthusiast",
            "description": "+{% Catching EXP. You're one step closer to figuring out how butter can fly!",
            "bonus": "+{% Catching EXP"
        }),
        new TalentBase(298, <TalentModel>{
            "id": 298,
            "name": "Sunset On The Hives",
            "description": "+{% Away Gain for Catching Hint:Useful for when you idle on catching!",
            "bonus": "+{% Away Gains"
        }),
        new TalentBase(299, <TalentModel>{
            "id": 299,
            "name": "Previous Points",
            "description": "+{ Talent Points for the 'Archer' talent tab. But,what's wrong with these talents?",
            "bonus": "+1 Talent Pt"
        }),
        new TalentBase(300, <TalentModel>{
            "id": 300,
            "name": "360 Noscope",
            "description": "Deal {% DMG split between all hit monsters. The more mobs hit, the less dmg done",
            "bonus": "+{% damage"
        }),
        new TalentBase(301, <TalentModel>{
            "id": 301,
            "name": "Bear Trap",
            "description": "Lay down { bear traps that deal }% dmg when a monster triggers it",
            "bonus": "+{ Traps & +}% Dmg"
        }),
        new TalentBase(302, <TalentModel>{
            "id": 302,
            "name": "Uwu Rawrrr",
            "description": "When mobs die, their respawn time is { seconds faster!",
            "bonus": "+{ seconds faster"
        }),
        new TalentBase(303, <TalentModel>{
            "id": 303,
            "name": "Stop Right There",
            "description": "Immobilizes monsters within a { pixel radius of you for } seconds.",
            "bonus": "+{ pixels & +} sec"
        }),
        new TalentBase(304, <TalentModel>{
            "id": 304,
            "name": "Have Another... Again!",
            "description": "Basic Attacks have a {% chance to fire 1 more arrow. Stacks with 'Have Another!'",
            "bonus": "+{% Chance"
        }),
        new TalentBase(305, <TalentModel>{
            "id": 305,
            "name": "Looty Mc Shooty",
            "description": "+{% Damage for every 50 items you've ever found on any of your players.",
            "bonus": "+{% damage"
        }),
        new TalentBase(306, <TalentModel>{
            "id": 306,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(307, <TalentModel>{
            "id": 307,
            "name": "Straightshot Statues",
            "description": "'Speed', 'Anvil', and 'Bullseye' statues give +{% more bonus",
            "bonus": "+{% higher bonuses"
        }),
        new TalentBase(308, <TalentModel>{
            "id": 308,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(309, <TalentModel>{
            "id": 309,
            "name": "Visibility Vessels",
            "description": "Each Lv of 'Archer or Bust' Bubble raises max Lv of 'I See You', up to +{",
            "bonus": "+{ Max LV for ICU"
        }),
        new TalentBase(310, <TalentModel>{
            "id": 310,
            "name": "Eagle Eye",
            "description": "Collect & set all traps, but only get {% critters. }% Exp is given to each player.",
            "bonus": "+{% Critters & +}% XP"
        }),
        new TalentBase(311, <TalentModel>{
            "id": 311,
            "name": "Invasive Species",
            "description": "+{% Trapping Efficiency per power of 10 Froge Critters in Storage",
            "bonus": "+{% Trap Efficiency"
        }),
        new TalentBase(312, <TalentModel>{
            "id": 312,
            "name": "Shroom Bait",
            "description": "+{% Trapping Exp Gain. Doesn't affect EXP given to other players when in Eagle Eye.",
            "bonus": "+{% Trapping EXP"
        }),
        new TalentBase(313, <TalentModel>{
            "id": 313,
            "name": "Reflective Eyesight",
            "description": "{x Shiny Critter chance. Triggers again every 10 Trapping LVs",
            "bonus": "+{x Shiny Chance"
        }),
        new TalentBase(314, <TalentModel>{
            "id": 314,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(315, <TalentModel>{
            "id": 315,
            "name": "Ballista",
            "description": "Summons a giant ballista, which fires arrows dealing {% dmg to up to } mobs",
            "bonus": "+{% Dmg & +} Mobs"
        }),
        new TalentBase(316, <TalentModel>{
            "id": 316,
            "name": "Suppressing Fire",
            "description": "Fire off a spread of } mini cannonballs that deal {% Damage each.",
            "bonus": "+{% dmg & +} balls fired"
        }),
        new TalentBase(317, <TalentModel>{
            "id": 317,
            "name": "Firebomb",
            "description": "Recklessly throw bombs around you, which explode and hit up to } mobs for {% dmg",
            "bonus": "+{% dmg & +} mobs hit"
        }),
        new TalentBase(318, <TalentModel>{
            "id": 318,
            "name": "Pirate Flag",
            "description": "Kills can spawn Plunderous mobs, with x{ HP and +}% EXP and Drop reward",
            "bonus": "+{% active EXP and Drop Rate"
        }),
        new TalentBase(319, <TalentModel>{
            "id": 319,
            "name": "Plunder Ye Deceased",
            "description": "Kill Plunderous mob to enable Coin drops for { sec, which respawn mobs and auto loot",
            "bonus": "+1 sec every 8 lvs"
        }),
        new TalentBase(320, <TalentModel>{
            "id": 320,
            "name": "Crew Rowing Strength",
            "description": "+{ Weapon Power for every 10 Sailing Lvs of this character.",
            "bonus": "+{ Wep Power per 10 Lv"
        }),
        new TalentBase(321, <TalentModel>{
            "id": 321,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(322, <TalentModel>{
            "id": 322,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(323, <TalentModel>{
            "id": 323,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(324, <TalentModel>{
            "id": 324,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(325, <TalentModel>{
            "id": 325,
            "name": "Unending Loot Search",
            "description": "When Loot Pile is almost full, ships can upgrade previous chests instead of filling Pile.",
            "bonus": "+{% chest loot (passive)"
        }),
        new TalentBase(326, <TalentModel>{
            "id": 326,
            "name": "Expertly Sailed",
            "description": "+{% Sailing EXP gain for all characters!",
            "bonus": "+{% Sailing EXP"
        }),
        new TalentBase(327, <TalentModel>{
            "id": 327,
            "name": "Captain Peptalk",
            "description": "All captains gain +{% more exp from their awesome sailing adventures!",
            "bonus": "+{% Captain EXP"
        }),
        new TalentBase(328, <TalentModel>{
            "id": 328,
            "name": "Archlord Of The Pirates",
            "description": "+{% EXP and Drop Rate per POW 10 kills of Plunderous Mobs. Applies to all characters!",
            "bonus": "+{% EXP and Drop Rate"
        }),
        new TalentBase(329, <TalentModel>{
            "id": 329,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(330, <TalentModel>{
            "id": 330,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(331, <TalentModel>{
            "id": 331,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(332, <TalentModel>{
            "id": 332,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(333, <TalentModel>{
            "id": 333,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(334, <TalentModel>{
            "id": 334,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(335, <TalentModel>{
            "id": 335,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(336, <TalentModel>{
            "id": 336,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(337, <TalentModel>{
            "id": 337,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(338, <TalentModel>{
            "id": 338,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(339, <TalentModel>{
            "id": 339,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(340, <TalentModel>{
            "id": 340,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(341, <TalentModel>{
            "id": 341,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(342, <TalentModel>{
            "id": 342,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(343, <TalentModel>{
            "id": 343,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(344, <TalentModel>{
            "id": 344,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(345, <TalentModel>{
            "id": 345,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(346, <TalentModel>{
            "id": 346,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(347, <TalentModel>{
            "id": 347,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(348, <TalentModel>{
            "id": 348,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(349, <TalentModel>{
            "id": 349,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(350, <TalentModel>{
            "id": 350,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(351, <TalentModel>{
            "id": 351,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(352, <TalentModel>{
            "id": 352,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(353, <TalentModel>{
            "id": 353,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(354, <TalentModel>{
            "id": 354,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(355, <TalentModel>{
            "id": 355,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(356, <TalentModel>{
            "id": 356,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(357, <TalentModel>{
            "id": 357,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(358, <TalentModel>{
            "id": 358,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(359, <TalentModel>{
            "id": 359,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(360, <TalentModel>{
            "id": 360,
            "name": "Cannonball",
            "description": "Fire a large cannonball forward, dealing {% damage. It also explodes for 100% dmg",
            "bonus": "+{% Damage"
        }),
        new TalentBase(361, <TalentModel>{
            "id": 361,
            "name": "Boar Rush",
            "description": "Summons a boar to run wildly on your platform. Has { HP and deals }% DMG",
            "bonus": "+{ HP & +}% DMG"
        }),
        new TalentBase(362, <TalentModel>{
            "id": 362,
            "name": "Whale Wallop",
            "description": "Summon up to { whales on nearby monsters, who mega splash for }% Dmg",
            "bonus": "+{ Mobs & +}% DMG"
        }),
        new TalentBase(363, <TalentModel>{
            "id": 363,
            "name": "Nacho Party",
            "description": "Summon a nacho box, who launches { cheesy chips per minute, dealing }% Dmg",
            "bonus": "+{ CPM & +}% Dmg"
        }),
        new TalentBase(364, <TalentModel>{
            "id": 364,
            "name": "Have Yet Anotha One",
            "description": "Basic Attacks have a {% chance to fire 1 more arrow. Stacks with others.",
            "bonus": "+{% Chance"
        }),
        new TalentBase(365, <TalentModel>{
            "id": 365,
            "name": "Animalistic Ferocity",
            "description": "+{ Weapon Power per power of 10 Mob Power of mob in 1st slot of Stored Mobs.",
            "bonus": "+{ Wep Pow Based on Mob Pow"
        }),
        new TalentBase(366, <TalentModel>{
            "id": 366,
            "name": "Stacked Skulls",
            "description": "+{% Kill per Kill per 1000 AGI. Each kill is worth more for opening portals and Deathnote!",
            "bonus": "+{% Kill Per Kill Per 1000"
        }),
        new TalentBase(367, <TalentModel>{
            "id": 367,
            "name": "Skill Ambidexterity",
            "description": "AGI has a {% larger impact on Skill Efficiency. Also, +} AGI.",
            "bonus": "+{% impact & } AGI"
        }),
        new TalentBase(368, <TalentModel>{
            "id": 368,
            "name": "Adaptation Revelation",
            "description": "+{% AGI, and +} Max Talent Lv for 'Quickness Boots'",
            "bonus": "+{% AGI & +} Max LV"
        }),
        new TalentBase(369, <TalentModel>{
            "id": 369,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(370, <TalentModel>{
            "id": 370,
            "name": "Arena Spirit",
            "description": "Get unlimited entries to the Mob Arena for { mins. PASSIVE: +}% Mob DMG",
            "bonus": "+{ Min & +}% Dmg"
        }),
        new TalentBase(371, <TalentModel>{
            "id": 371,
            "name": "I Dream Of Peace And Egg",
            "description": "{% Chance to get 3 eggs per 10 hrs of AFK claims, up to 100 hrs. Candy wont work here.",
            "bonus": "+{% Chance for Egg"
        }),
        new TalentBase(372, <TalentModel>{
            "id": 372,
            "name": "Shining Beacon Of Egg",
            "description": "+{% Breeding EXP gain, no matter which player you hatch eggs on!",
            "bonus": "+{% Breeding EXP"
        }),
        new TalentBase(373, <TalentModel>{
            "id": 373,
            "name": "Curviture Of The Paw",
            "description": "{x Higher Mob Power, no matter which player you hatch eggs on!",
            "bonus": "+{x Mob Power when hatched"
        }),
        new TalentBase(374, <TalentModel>{
            "id": 374,
            "name": "Symbols Of Beyond ~g",
            "description": "+{ Lv for all talents higher than Lv 1. This bonus goes up every 20 lvs",
            "bonus": "+1 all LVs every 20 LVs"
        }),
        new TalentBase(375, <TalentModel>{
            "id": 375,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(376, <TalentModel>{
            "id": 376,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(377, <TalentModel>{
            "id": 377,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(378, <TalentModel>{
            "id": 378,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(379, <TalentModel>{
            "id": 379,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(380, <TalentModel>{
            "id": 380,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(381, <TalentModel>{
            "id": 381,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(382, <TalentModel>{
            "id": 382,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(383, <TalentModel>{
            "id": 383,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(384, <TalentModel>{
            "id": 384,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(385, <TalentModel>{
            "id": 385,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(386, <TalentModel>{
            "id": 386,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(387, <TalentModel>{
            "id": 387,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(388, <TalentModel>{
            "id": 388,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(389, <TalentModel>{
            "id": 389,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(390, <TalentModel>{
            "id": 390,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(391, <TalentModel>{
            "id": 391,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(392, <TalentModel>{
            "id": 392,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(393, <TalentModel>{
            "id": 393,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(394, <TalentModel>{
            "id": 394,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(395, <TalentModel>{
            "id": 395,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(396, <TalentModel>{
            "id": 396,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(397, <TalentModel>{
            "id": 397,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(398, <TalentModel>{
            "id": 398,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(399, <TalentModel>{
            "id": 399,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(400, <TalentModel>{
            "id": 400,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(401, <TalentModel>{
            "id": 401,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(402, <TalentModel>{
            "id": 402,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(403, <TalentModel>{
            "id": 403,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(404, <TalentModel>{
            "id": 404,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(405, <TalentModel>{
            "id": 405,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(406, <TalentModel>{
            "id": 406,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(407, <TalentModel>{
            "id": 407,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(408, <TalentModel>{
            "id": 408,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(409, <TalentModel>{
            "id": 409,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(410, <TalentModel>{
            "id": 410,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(411, <TalentModel>{
            "id": 411,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(412, <TalentModel>{
            "id": 412,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(413, <TalentModel>{
            "id": 413,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(414, <TalentModel>{
            "id": 414,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(415, <TalentModel>{
            "id": 415,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(416, <TalentModel>{
            "id": 416,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(417, <TalentModel>{
            "id": 417,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(418, <TalentModel>{
            "id": 418,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(419, <TalentModel>{
            "id": 419,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(420, <TalentModel>{
            "id": 420,
            "name": "Tempest Form",
            "description": "Enter/Exit Tempest Form to defeat abominations, while coping with new combat stats. Also gives +{% Tempest DMG",
            "bonus": "+{% Tempest Form DMG"
        }),
        new TalentBase(421, <TalentModel>{
            "id": 421,
            "name": "Compass",
            "description": "Opens the Compass, which upgrades Tempest Form and much more. Also gives a passive +{% boost to Dust found.",
            "bonus": "+{% Dust Found"
        }),
        new TalentBase(422, <TalentModel>{
            "id": 422,
            "name": "Spirit Ballista",
            "description": "Ballista now shoots 3 arrows, and has a {% faster cooldown. You also shoot a ballista arrow every basic attack!",
            "bonus": "+{% Faster CD"
        }),
        new TalentBase(423, <TalentModel>{
            "id": 423,
            "name": "Eternal Hunt",
            "description": "Spawns a Spirit Reindeer, whose death brings life and temporarily boosts dust found by +{% per reindeer kill",
            "bonus": "+{% Dust"
        }),
        new TalentBase(424, <TalentModel>{
            "id": 424,
            "name": "Some Commandments",
            "description": "Uwu Rawrrr lasts {% longer, }% chance to double summon boars & nachos, and }% faster Whale cooldown",
            "bonus": "+{% UWU, +}% double"
        }),
        new TalentBase(425, <TalentModel>{
            "id": 425,
            "name": "Windborne",
            "description": "+{% Tempest Defence and Accuracy per 100 Compass Upgrades total",
            "bonus": "+{% DEF & Acc"
        }),
        new TalentBase(426, <TalentModel>{
            "id": 426,
            "name": "Elemental Mayhem",
            "description": "+{% Tempest Elemental Damage & +}% MultiShoot Chance per 100 Compass Upgrades total",
            "bonus": "+{% Dmg & +}% MS"
        }),
        new TalentBase(427, <TalentModel>{
            "id": 427,
            "name": "Pumpin' Power",
            "description": "+{% Tempest Critical Hit chance per 25 Breedability LVs across all Breeding Mobs",
            "bonus": "+{% Crit chance"
        }),
        new TalentBase(428, <TalentModel>{
            "id": 428,
            "name": "Unreal Agility",
            "description": "+{ base AGI",
            "bonus": "+{ AGI"
        }),
        new TalentBase(429, <TalentModel>{
            "id": 429,
            "name": "Shiny Medallions",
            "description": "Mobs now give {x Class EXP for ALL characters if you own their medallion! Use this talent to view collection!",
            "bonus": "+{x EXP"
        }),
        new TalentBase(430, <TalentModel>{
            "id": 430,
            "name": "Price Recession",
            "description": "All Ninja Knowledge Upgrades are {% cheaper per 10 total upgrades you have!",
            "bonus": "+{% cheapness"
        }),
        new TalentBase(431, <TalentModel>{
            "id": 431,
            "name": "Sneaky Skilling",
            "description": "For all ninjas, +{% Sneaking EXP! Oh, additive not good enough? Fine, also }x Sneaking EXP!",
            "bonus": "+{% and }x EXP"
        }),
        new TalentBase(432, <TalentModel>{
            "id": 432,
            "name": "Generational Gemstones",
            "description": "Adds 2 new Sneaking gemstones to find, and boosts all gemstone bonuses by {x",
            "bonus": "+{x bonuses"
        }),
        new TalentBase(433, <TalentModel>{
            "id": 433,
            "name": "Dustwalker",
            "description": "+{% Coins dropped by mobs for every POW 10 dust ever collected, for all characters!",
            "bonus": "+{% Coins"
        }),
        new TalentBase(434, <TalentModel>{
            "id": 434,
            "name": "Slayer Abominator",
            "description": "For every abomination you kill, all characters get a {x Class EXP bonus... this will get MASSIVE...",
            "bonus": "+{x EXP"
        }),
        new TalentBase(435, <TalentModel>{
            "id": 435,
            "name": "Health Booster",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(436, <TalentModel>{
            "id": 436,
            "name": "Mana Booster",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(437, <TalentModel>{
            "id": 437,
            "name": "Knowledge Booster",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(438, <TalentModel>{
            "id": 438,
            "name": "Spare Change",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(439, <TalentModel>{
            "id": 439,
            "name": "Beginners Luck",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(440, <TalentModel>{
            "id": 440,
            "name": "Sharpened Axe",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(441, <TalentModel>{
            "id": 441,
            "name": "Gilded Sword",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(442, <TalentModel>{
            "id": 442,
            "name": "Kapow!",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(443, <TalentModel>{
            "id": 443,
            "name": "Bullseye",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(444, <TalentModel>{
            "id": 444,
            "name": "Bucklered Up",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(445, <TalentModel>{
            "id": 445,
            "name": "Smart Efficiency",
            "description": "Increases the total efficiency of all specialized skills by {%",
            "bonus": "+{% Efficiency"
        }),
        new TalentBase(446, <TalentModel>{
            "id": 446,
            "name": "Overclocked Energy",
            "description": "Damage dealt is increased by {% for every power of 10 Max MP you have",
            "bonus": "+{% Damage"
        }),
        new TalentBase(447, <TalentModel>{
            "id": 447,
            "name": "Farsight",
            "description": "Increases Crit Chance by {% and Crit Dmg by }%",
            "bonus": "+{% Chance, +}% DMG"
        }),
        new TalentBase(448, <TalentModel>{
            "id": 448,
            "name": "Idle Casting",
            "description": "AFK Gains Rate for Fighting is increased by {%",
            "bonus": "+{% AFK Gains Rate"
        }),
        new TalentBase(449, <TalentModel>{
            "id": 449,
            "name": "Active Afk'er",
            "description": "AFK Gains Rate for all Specialized Skills is increased by {%",
            "bonus": "+{% AFK Gains Rate"
        }),
        new TalentBase(450, <TalentModel>{
            "id": 450,
            "name": "Energy Bolt",
            "description": "Your next basic attack strikes the Targeted Enemy for {% Damage. You MUST have a wand equipped to cast.",
            "bonus": "+{% Damage"
        }),
        new TalentBase(451, <TalentModel>{
            "id": 451,
            "name": "Mini Fireball",
            "description": "Shoots a fireball that explodes on impact, dealing {% damage",
            "bonus": "+{% Damage"
        }),
        new TalentBase(452, <TalentModel>{
            "id": 452,
            "name": "Mana Overdrive",
            "description": "Increase max MP by {%",
            "bonus": "+{% MP"
        }),
        new TalentBase(453, <TalentModel>{
            "id": 453,
            "name": "Teleport",
            "description": "Move forward instantly by a distance of { Pixels",
            "bonus": "+1 Pixel Moved"
        }),
        new TalentBase(454, <TalentModel>{
            "id": 454,
            "name": "You're Next",
            "description": "Basic attacks have a {% chance to Mark enemies, who then take }% more damage",
            "bonus": "+{% chance & +}% dmg"
        }),
        new TalentBase(455, <TalentModel>{
            "id": 455,
            "name": "Knowledge Is Power",
            "description": "The effect your WIS stat has on Damage is increased by {%",
            "bonus": "+{% Effect"
        }),
        new TalentBase(456, <TalentModel>{
            "id": 456,
            "name": "Unt'wis'ted Robes",
            "description": "All Equipment gives {% more WIS than what's listed",
            "bonus": "+{% more WIS from equips"
        }),
        new TalentBase(457, <TalentModel>{
            "id": 457,
            "name": "Power Overwhelming",
            "description": "The effect Weapon Power has on Damage Dealt is increased by {%",
            "bonus": "+{% Weapon Power Effect"
        }),
        new TalentBase(458, <TalentModel>{
            "id": 458,
            "name": "Free Meal",
            "description": "{% Chance for food to not be consumed when it otherwise would be",
            "bonus": "+{% Non-Consume Chance"
        }),
        new TalentBase(459, <TalentModel>{
            "id": 459,
            "name": "Individual Insight",
            "description": "+{ base WIS",
            "bonus": "+{ WIS"
        }),
        new TalentBase(460, <TalentModel>{
            "id": 460,
            "name": "Log On Logs",
            "description": "For { Minutes, trees drop }% more Logs than normal",
            "bonus": "+{ Mins & +}% more Logs"
        }),
        new TalentBase(461, <TalentModel>{
            "id": 461,
            "name": "Leaf Thief",
            "description": "{% Choppin Efficiency per power of 10 Grass Leaves in your Storage Chest.",
            "bonus": "+{% efficiency"
        }),
        new TalentBase(462, <TalentModel>{
            "id": 462,
            "name": "Deforesting All Doubt",
            "description": "The effect your WIS stat has on Choppin Efficiency is increased by {%",
            "bonus": "+{% Effect"
        }),
        new TalentBase(463, <TalentModel>{
            "id": 463,
            "name": "Choppin It Up Ez",
            "description": "+{% Minigame Rewards, and +}% Dmg per 25 Pts of your Minigame Highscore",
            "bonus": "+{% Rewards & +}% Dmg"
        }),
        new TalentBase(464, <TalentModel>{
            "id": 464,
            "name": "Inner Peace",
            "description": "Increases Exp Gain for all Specialized Skills by {%",
            "bonus": "+{% Exp Gain"
        }),
        new TalentBase(465, <TalentModel>{
            "id": 465,
            "name": "Ice Shards",
            "description": "Your next basic attack deals {% dmg 3 times, and freezes all nearby mobs",
            "bonus": "+{% Damage"
        }),
        new TalentBase(466, <TalentModel>{
            "id": 466,
            "name": "Floor Is Lava",
            "description": "Summon {x2 volcanos which erupt around you, dealing }% dmg",
            "bonus": "+{ Volcano & +}% Dmg"
        }),
        new TalentBase(467, <TalentModel>{
            "id": 467,
            "name": "Tornado",
            "description": "Summon a tornado, which deals {% dmg and disappears after } seconds",
            "bonus": "+{% Dmg & +} sec"
        }),
        new TalentBase(468, <TalentModel>{
            "id": 468,
            "name": "Speedy Book",
            "description": "Getting 4@kills in 4@sec activates 'Speedy Book' boosting attack rate by {% for } sec",
            "bonus": "+{% rate & } sec"
        }),
        new TalentBase(469, <TalentModel>{
            "id": 469,
            "name": "Mana Is Life",
            "description": "{% dmg taken is dealt to MP. Also, +}% Multikill per Damage Tier (World 3 feature)",
            "bonus": "+{% dmg & }% MK per Tier"
        }),
        new TalentBase(470, <TalentModel>{
            "id": 470,
            "name": "Paperwork, Great...",
            "description": "+{% Damage for every 10 Stamps in your collection. Oink Oink!",
            "bonus": "+{% damage"
        }),
        new TalentBase(471, <TalentModel>{
            "id": 471,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(472, <TalentModel>{
            "id": 472,
            "name": "Staring Statues",
            "description": "'Exp', 'Lumberbob', and 'Beholder' statues give +{% more bonus",
            "bonus": "+{% higher bonuses"
        }),
        new TalentBase(473, <TalentModel>{
            "id": 473,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(474, <TalentModel>{
            "id": 474,
            "name": "Fuscia Flasks",
            "description": "Each Lv of 'Mage is Best' Bubble raises max Lv of 'Overclocked Energy', up to +{",
            "bonus": "+{ Max LV cap"
        }),
        new TalentBase(475, <TalentModel>{
            "id": 475,
            "name": "Charge Syphon",
            "description": "Steal charge from all your players, giving you {% of it. +}% Max Charge for 1 Min",
            "bonus": "+{% Steal, +}% Temp Max"
        }),
        new TalentBase(476, <TalentModel>{
            "id": 476,
            "name": "Sooouls",
            "description": "+{% Worship Efficiency per power of 10 Forest Souls in your Storage Chest",
            "bonus": "+{% Worship Eff."
        }),
        new TalentBase(477, <TalentModel>{
            "id": 477,
            "name": "Bless Up",
            "description": "+{% Worship EXP gain. Access the other totems faster!",
            "bonus": "+{% Worship EXP"
        }),
        new TalentBase(478, <TalentModel>{
            "id": 478,
            "name": "Nearby Outlet",
            "description": "{x Charge rate. You know, for Worship... No, not for your phone.",
            "bonus": "+{x Charge Rate"
        }),
        new TalentBase(479, <TalentModel>{
            "id": 479,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(480, <TalentModel>{
            "id": 480,
            "name": "Crazy Concoctions",
            "description": "Throws 1 of 4 potions, with a potency of {%",
            "bonus": "+{% Potency"
        }),
        new TalentBase(481, <TalentModel>{
            "id": 481,
            "name": "Auspicious Aura",
            "description": "Casts } aura which heals you and damages monsters. The aura deals {% DMG",
            "bonus": "+{% Strength & +} Auras"
        }),
        new TalentBase(482, <TalentModel>{
            "id": 482,
            "name": "Sizzling Skull",
            "description": "Fire a skull which bounces around dealing {% dmg to up to } monsters",
            "bonus": "+{% dmg & +} more mobs"
        }),
        new TalentBase(483, <TalentModel>{
            "id": 483,
            "name": "Tenteyecle",
            "description": "Killing a monster has a {% chance to reduce attack cooldowns by } seconds",
            "bonus": "+{% chance"
        }),
        new TalentBase(484, <TalentModel>{
            "id": 484,
            "name": "Instant Invincibility",
            "description": "When damaged, you will stay invincible for an additional +{ more seconds",
            "bonus": "+{ More Seconds"
        }),
        new TalentBase(485, <TalentModel>{
            "id": 485,
            "name": "Virile Vials",
            "description": "+{% damage dealt for every alchemy vial upgraded to at least Green LV",
            "bonus": "+{% Damage"
        }),
        new TalentBase(486, <TalentModel>{
            "id": 486,
            "name": "Occult Obols",
            "description": "Obols give +{% more WIS than what is listed",
            "bonus": "+{% more WIS"
        }),
        new TalentBase(487, <TalentModel>{
            "id": 487,
            "name": "Stupendous Statues",
            "description": "'Exp', 'Lumberbob', and 'Cauldron' statues give +{% more bonus",
            "bonus": "+{% higher bonuses"
        }),
        new TalentBase(488, <TalentModel>{
            "id": 488,
            "name": "Wis Wumbo",
            "description": "+{ Max Talent Level for 'Book of the Wise'",
            "bonus": "+{ Max Lv"
        }),
        new TalentBase(489, <TalentModel>{
            "id": 489,
            "name": "Fantasia Flasks",
            "description": "Each Lv of 'Mage is Best' Bubble raises max Lv of 'Farsight', up to +{",
            "bonus": "+{ Max LV cap"
        }),
        new TalentBase(490, <TalentModel>{
            "id": 490,
            "name": "Cranium Cooking",
            "description": "Killing a monster gives { seconds of instant alchemy progress. Lasts for } seconds",
            "bonus": "+{ progress & +} time"
        }),
        new TalentBase(491, <TalentModel>{
            "id": 491,
            "name": "Busy Brewin'",
            "description": "Boosts brew speed by +{% for this character.",
            "bonus": "+{% brew effect"
        }),
        new TalentBase(492, <TalentModel>{
            "id": 492,
            "name": "Bubble Breakthrough",
            "description": "+{% Alchemy EXP. Also, +}% odds of New Bubble when brewing on this player",
            "bonus": "+{% EXP & +}% chance"
        }),
        new TalentBase(493, <TalentModel>{
            "id": 493,
            "name": "Sharing Some Smarts",
            "description": "All characters in the same cauldron as this one gain +{% more Alch EXP.",
            "bonus": "+{% Alch Exp"
        }),
        new TalentBase(494, <TalentModel>{
            "id": 494,
            "name": "Earlier Education",
            "description": "+{ Talent Points for the 'Mage' talent tab. What, these talent's aint good 'nuff for ya?",
            "bonus": "+1 Talent Pt"
        }),
        new TalentBase(495, <TalentModel>{
            "id": 495,
            "name": "Meteor Shower",
            "description": "Rains down } meteors onto nearby platforms, which deal {% damage",
            "bonus": "+{% dmg & +} meteors"
        }),
        new TalentBase(496, <TalentModel>{
            "id": 496,
            "name": "Lightning Barrage",
            "description": "Your next attack casts a lightning strike, dealing {% dmg to up to } mobs. You MUST have a wand equipped to cast.",
            "bonus": "+{% dmg & +} mobs"
        }),
        new TalentBase(497, <TalentModel>{
            "id": 497,
            "name": "Radiant Chainbolt",
            "description": "Cast a bolt with {% dmg and bounces up to } times, losing dmg each time",
            "bonus": "+{% dmg"
        }),
        new TalentBase(498, <TalentModel>{
            "id": 498,
            "name": "Dimensional Wormhole",
            "description": "Spawns Wormhole Mobs which give +{% XP & Drop per Wormhole kill. Also makes normal mobs respawn faster.",
            "bonus": "+{% Reward & +} sec"
        }),
        new TalentBase(499, <TalentModel>{
            "id": 499,
            "name": "Chaotic Force",
            "description": "Basic attacks have a {% chance to create either a Fireball, Tornado, or Volcano.",
            "bonus": "+{% Chance"
        }),
        new TalentBase(500, <TalentModel>{
            "id": 500,
            "name": "Believer Strength",
            "description": "+{ Weapon Power for every 10 Divinity Lvs of this character.",
            "bonus": "+{ Wep Power per 10 Lv"
        }),
        new TalentBase(501, <TalentModel>{
            "id": 501,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(502, <TalentModel>{
            "id": 502,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(503, <TalentModel>{
            "id": 503,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(504, <TalentModel>{
            "id": 504,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(505, <TalentModel>{
            "id": 505,
            "name": "Polytheism",
            "description": "Get power of a 2nd God! It's based on Talent LV. Stand under Omniphau God to De-Level.",
            "bonus": "+{% Div Pts Passive Bonus"
        }),
        new TalentBase(506, <TalentModel>{
            "id": 506,
            "name": "Shared Beliefs",
            "description": "+{% Divinity EXP Gain for all characters. Multiplicative too, divinilicious!",
            "bonus": "+{% Exp Gain for all"
        }),
        new TalentBase(507, <TalentModel>{
            "id": 507,
            "name": "Gods Chosen Children",
            "description": "+{% DMG for all chars per GOD Rank. Reach all 10 Gods first...",
            "bonus": "+{% DMG per GOD Rank"
        }),
        new TalentBase(508, <TalentModel>{
            "id": 508,
            "name": "Wormhole Emperor",
            "description": "+{% DMG per POW 10 kills of Wormhole Mobs. Applies to all characters!",
            "bonus": "+{% DMG per Power of 10 Kills"
        }),
        new TalentBase(509, <TalentModel>{
            "id": 509,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(510, <TalentModel>{
            "id": 510,
            "name": "C",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(511, <TalentModel>{
            "id": 511,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(512, <TalentModel>{
            "id": 512,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(513, <TalentModel>{
            "id": 513,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(514, <TalentModel>{
            "id": 514,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(515, <TalentModel>{
            "id": 515,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(516, <TalentModel>{
            "id": 516,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(517, <TalentModel>{
            "id": 517,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(518, <TalentModel>{
            "id": 518,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(519, <TalentModel>{
            "id": 519,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(520, <TalentModel>{
            "id": 520,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(521, <TalentModel>{
            "id": 521,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(522, <TalentModel>{
            "id": 522,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(523, <TalentModel>{
            "id": 523,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(524, <TalentModel>{
            "id": 524,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(525, <TalentModel>{
            "id": 525,
            "name": "Chemical Warfare",
            "description": "Drop poison canisters around you for { sec. Poison does }% Dmg.",
            "bonus": "+{ cans & +}% DMG"
        }),
        new TalentBase(526, <TalentModel>{
            "id": 526,
            "name": "Flatulent Spirit",
            "description": "Summons a fart cloud for { sec, who farts and does }% dmg to poisoned mobs",
            "bonus": "+{ sec & +}% dmg"
        }),
        new TalentBase(527, <TalentModel>{
            "id": 527,
            "name": "Tampered Injection",
            "description": "Deals {% Dmg several times, the number of times increasing from poisoning monsters.",
            "bonus": "+{% Dmg per Line"
        }),
        new TalentBase(528, <TalentModel>{
            "id": 528,
            "name": "Plague Stricken",
            "description": "Basic attacks have a {% chance to hit multiple times",
            "bonus": "+{% chance"
        }),
        new TalentBase(529, <TalentModel>{
            "id": 529,
            "name": "Raise Dead",
            "description": "Respawns all dead 'real' monsters within a {px radius of you",
            "bonus": "+{px radius"
        }),
        new TalentBase(530, <TalentModel>{
            "id": 530,
            "name": "Wired In Power",
            "description": "+{ Weapon Power for every 10 Lab Lvs of this character",
            "bonus": "+{ Wep Power per 10 Lv"
        }),
        new TalentBase(531, <TalentModel>{
            "id": 531,
            "name": "Memorial Skulls",
            "description": "+{% Kill per Kill per 1000 WIS. Each kill is worth more for opening portals and Deathnote!",
            "bonus": "+{% Kill Per Kill Per 1000"
        }),
        new TalentBase(532, <TalentModel>{
            "id": 532,
            "name": "Skill Wiz",
            "description": "WIS has a {% larger impact on Skill Efficiency. Also, +} WIS.",
            "bonus": "+{% impact & +} WIS"
        }),
        new TalentBase(533, <TalentModel>{
            "id": 533,
            "name": "Utmost Intellect",
            "description": "+{% WIS, and +} Max Talent Lv for 'Book of the Wise'",
            "bonus": "+{% WIS & +} Max LV"
        }),
        new TalentBase(534, <TalentModel>{
            "id": 534,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(535, <TalentModel>{
            "id": 535,
            "name": "Purple Tube",
            "description": "Players to the right of you in Lab get +{% Line Width, including you.",
            "bonus": "+{% Width for Righties"
        }),
        new TalentBase(536, <TalentModel>{
            "id": 536,
            "name": "Green Tube",
            "description": "Players to the left of you in Lab get +{% Lab EXP, including you.",
            "bonus": "+{% EXP for Lefties"
        }),
        new TalentBase(537, <TalentModel>{
            "id": 537,
            "name": "Essence Transferral",
            "description": "{% of Lab EXP earned by this character is also given to your lowest Lab Lv player",
            "bonus": "+{% more exp funneled"
        }),
        new TalentBase(538, <TalentModel>{
            "id": 538,
            "name": "Upload Squared",
            "description": "+{% Lab EXP and Efficiency for this character only",
            "bonus": "+{% XP and Eff"
        }),
        new TalentBase(539, <TalentModel>{
            "id": 539,
            "name": "Symbols Of Beyond ~p",
            "description": "+{ Lv for all talents higher than Lv 1. This bonus goes up every 20 lvs",
            "bonus": "+1 all LVs every 20 LVs"
        }),
        new TalentBase(540, <TalentModel>{
            "id": 540,
            "name": "A",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(541, <TalentModel>{
            "id": 541,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(542, <TalentModel>{
            "id": 542,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(543, <TalentModel>{
            "id": 543,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(544, <TalentModel>{
            "id": 544,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(545, <TalentModel>{
            "id": 545,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(546, <TalentModel>{
            "id": 546,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(547, <TalentModel>{
            "id": 547,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(548, <TalentModel>{
            "id": 548,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(549, <TalentModel>{
            "id": 549,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(550, <TalentModel>{
            "id": 550,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(551, <TalentModel>{
            "id": 551,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(552, <TalentModel>{
            "id": 552,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(553, <TalentModel>{
            "id": 553,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(554, <TalentModel>{
            "id": 554,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(555, <TalentModel>{
            "id": 555,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(556, <TalentModel>{
            "id": 556,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(557, <TalentModel>{
            "id": 557,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(558, <TalentModel>{
            "id": 558,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(559, <TalentModel>{
            "id": 559,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(560, <TalentModel>{
            "id": 560,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(561, <TalentModel>{
            "id": 561,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(562, <TalentModel>{
            "id": 562,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(563, <TalentModel>{
            "id": 563,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(564, <TalentModel>{
            "id": 564,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(565, <TalentModel>{
            "id": 565,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(566, <TalentModel>{
            "id": 566,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(567, <TalentModel>{
            "id": 567,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(568, <TalentModel>{
            "id": 568,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(569, <TalentModel>{
            "id": 569,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(570, <TalentModel>{
            "id": 570,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(571, <TalentModel>{
            "id": 571,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(572, <TalentModel>{
            "id": 572,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(573, <TalentModel>{
            "id": 573,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(574, <TalentModel>{
            "id": 574,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(575, <TalentModel>{
            "id": 575,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(576, <TalentModel>{
            "id": 576,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(577, <TalentModel>{
            "id": 577,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(578, <TalentModel>{
            "id": 578,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(579, <TalentModel>{
            "id": 579,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(580, <TalentModel>{
            "id": 580,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(581, <TalentModel>{
            "id": 581,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(582, <TalentModel>{
            "id": 582,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(583, <TalentModel>{
            "id": 583,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(584, <TalentModel>{
            "id": 584,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(585, <TalentModel>{
            "id": 585,
            "name": "Arcanist Form",
            "description": "Enter/Exit Arcanist Form to collect Tachyons, while coping with new combat stats. Also gives +{% Arcanist DMG",
            "bonus": "+{% Arcanist Form DMG"
        }),
        new TalentBase(586, <TalentModel>{
            "id": 586,
            "name": "Tesseract",
            "description": "Opens the Tesseract, which upgrades Arcanist Form and more. Also gives a +{% boost to Tachyons found.",
            "bonus": "+{% Tachyons Found"
        }),
        new TalentBase(587, <TalentModel>{
            "id": 587,
            "name": "Arcane Skulls",
            "description": "Sizzling skulls are now Arcane, can hit Arcane mobs, and last {% longer. You also cast skulls every basic attack.",
            "bonus": "+{% Skull duration"
        }),
        new TalentBase(588, <TalentModel>{
            "id": 588,
            "name": "Arcane Crystals",
            "description": "When fully charged by normal kills, spawns { Arcane mobs immune to non-arcane dmg. Use again to change colour!",
            "bonus": "+{ arcane mobs spawned"
        }),
        new TalentBase(589, <TalentModel>{
            "id": 589,
            "name": "Overwhelming Energy",
            "description": "During Arcanist Form, defeating arcane mobs perma-buffs DR, XP, or AFK for the current map up to {x, shown in AFK Info",
            "bonus": "+{x max bonus"
        }),
        new TalentBase(590, <TalentModel>{
            "id": 590,
            "name": "Ghastly Power",
            "description": "+{% Arcanist DMG and +}% Attack Speed per 100 Tesseract Upgrades total",
            "bonus": "+{% DMG & +}% Aspd"
        }),
        new TalentBase(591, <TalentModel>{
            "id": 591,
            "name": "Ghoulish Power",
            "description": "+{% Arcanist Accuracy and Defence per 100 Tesseract Upgrades total",
            "bonus": "+{% ACC and DEF"
        }),
        new TalentBase(592, <TalentModel>{
            "id": 592,
            "name": "Labotomizer",
            "description": "+{% Arcanist Critical Hit chance per 10 Laboratory LV",
            "bonus": "+{% Crit chance"
        }),
        new TalentBase(593, <TalentModel>{
            "id": 593,
            "name": "Individuality",
            "description": "+{ base WIS",
            "bonus": "+{ WIS"
        }),
        new TalentBase(594, <TalentModel>{
            "id": 594,
            "name": "Primo Prisma",
            "description": "Arcane mobs have a {x higher chance of dropping Prisma bubbles.",
            "bonus": "+{x higher chance"
        }),
        new TalentBase(595, <TalentModel>{
            "id": 595,
            "name": "Essential Essence",
            "description": "All Summoning Upgrades are {% cheaper per 100 total upgrades you have!",
            "bonus": "+{% cheapness"
        }),
        new TalentBase(596, <TalentModel>{
            "id": 596,
            "name": "Passion Of The Summon",
            "description": "{x Summoning EXP gain, and }% chance to get a DOUBLE Summoning Familiar! Works on all players.",
            "bonus": "{x EXP, +}% 2x odds"
        }),
        new TalentBase(597, <TalentModel>{
            "id": 597,
            "name": "Absolute Stardom",
            "description": "Summoning Doublers from Gambit Cavern give the upgrade +{% multi, instead of just +100% multi.",
            "bonus": "+{% better Doublers"
        }),
        new TalentBase(598, <TalentModel>{
            "id": 598,
            "name": "Tachyon Truth",
            "description": "No Bubble Left Behind has a +{% chance to give +3 LV per POW 10 Tachyons collected",
            "bonus": "+{% chance"
        }),
        new TalentBase(599, <TalentModel>{
            "id": 599,
            "name": "Backup Energy",
            "description": "Backup needed? How about {x Tachyon Gain and } less kills needed to charge Arcane Crystals",
            "bonus": "{x Tachyon & -} charge"
        }),
        new TalentBase(600, <TalentModel>{
            "id": 600,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(601, <TalentModel>{
            "id": 601,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(602, <TalentModel>{
            "id": 602,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(603, <TalentModel>{
            "id": 603,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(604, <TalentModel>{
            "id": 604,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(605, <TalentModel>{
            "id": 605,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(606, <TalentModel>{
            "id": 606,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(607, <TalentModel>{
            "id": 607,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(608, <TalentModel>{
            "id": 608,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(609, <TalentModel>{
            "id": 609,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(610, <TalentModel>{
            "id": 610,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(611, <TalentModel>{
            "id": 611,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(612, <TalentModel>{
            "id": 612,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(613, <TalentModel>{
            "id": 613,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(614, <TalentModel>{
            "id": 614,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(615, <TalentModel>{
            "id": 615,
            "name": "Bored To Death",
            "description": "Reduces the Respawn Timer to { sec. This will boost AFK Survival Percent!",
            "bonus": "{ sec Respawn"
        }),
        new TalentBase(616, <TalentModel>{
            "id": 616,
            "name": "Beginner Best Class",
            "description": "+1 Base Weapon Power every 10 Lvs of your best Beginner. Caps at +{.",
            "bonus": "+{ Weapon Pow Cap"
        }),
        new TalentBase(617, <TalentModel>{
            "id": 617,
            "name": "Studious Quester",
            "description": "Each Completed Quest on any character gives +0.10% All Skill efficiency. Total bonus caps at +{%",
            "bonus": "+{% Skill Eff"
        }),
        new TalentBase(618, <TalentModel>{
            "id": 618,
            "name": "Quest Chungus",
            "description": "Each Completed Quest on any character gives +1 LUK. Total bonus caps at +{ LUK",
            "bonus": "+{ LUK Cap"
        }),
        new TalentBase(619, <TalentModel>{
            "id": 619,
            "name": "Crystals 4 Dayys",
            "description": "Crystal Monsters have a +{% chance to spawn",
            "bonus": "+{% Spawn Rate"
        }),
        new TalentBase(620, <TalentModel>{
            "id": 620,
            "name": "Will Of The Eldest",
            "description": "+1 All Stats for every 10 Levels of your highest leveled character. Caps at +{.",
            "bonus": "+{ All Stat Cap"
        }),
        new TalentBase(621, <TalentModel>{
            "id": 621,
            "name": "Tick Tock",
            "description": "+{% AFK Gains Rate for both Fighting and Skills",
            "bonus": "+{% Away Gain Rate"
        }),
        new TalentBase(622, <TalentModel>{
            "id": 622,
            "name": "Stonks!",
            "description": "Gives { Special Talent Points.",
            "bonus": "Even Stonkier!"
        }),
        new TalentBase(623, <TalentModel>{
            "id": 623,
            "name": "Roll Da Dice",
            "description": "Rolls a { sided dice. If it lands on a 1, you win a special Trophy!",
            "bonus": "Dice only has { sides"
        }),
        new TalentBase(624, <TalentModel>{
            "id": 624,
            "name": "Attacks On Simmer",
            "description": "Attack moves boost your AFK gains +{% more than they normally do",
            "bonus": "+{% attack AFK effect"
        }),
        new TalentBase(625, <TalentModel>{
            "id": 625,
            "name": "Toilet Paper Postage",
            "description": "Stamps giving Skill Efficiency will give {x higher bonuses.",
            "bonus": "+{x higher bonus"
        }),
        new TalentBase(626, <TalentModel>{
            "id": 626,
            "name": "Exp Converter",
            "description": "{% of EXP earned in chosen Skill is turned to Class EXP. Assign to Attack to choose.",
            "bonus": "+{% Exp Converted"
        }),
        new TalentBase(627, <TalentModel>{
            "id": 627,
            "name": "Goblet Of Hemoglobin",
            "description": "Killing a monster heals you by {%. This also counts for AFK, helping Survivability!",
            "bonus": "+{% HP regen per kill"
        }),
        new TalentBase(628, <TalentModel>{
            "id": 628,
            "name": "Cardiovascular!",
            "description": "+{% additional card drop chance. It's multiplicative, so it always helps!",
            "bonus": "+{% card drop chance"
        }),
        new TalentBase(629, <TalentModel>{
            "id": 629,
            "name": "Pulsation",
            "description": "The rate at which you gain mana used to cast Attacks is boosted by +{%",
            "bonus": "+{% Mana Regen rate"
        }),
        new TalentBase(630, <TalentModel>{
            "id": 630,
            "name": "Convert Better, Darnit!",
            "description": "EXP Converter Talent gives {x more Class EXP every 5 LV of chosen skill",
            "bonus": "+{x more Class Exp"
        }),
        new TalentBase(631, <TalentModel>{
            "id": 631,
            "name": "Frothy Malk",
            "description": "Boost foods, like potions, give +{% higher bonuses than normal.",
            "bonus": "+{% Boost Food Effect"
        }),
        new TalentBase(632, <TalentModel>{
            "id": 632,
            "name": "Just Exp",
            "description": "+{% Class EXP",
            "bonus": "+{% Class Exp"
        }),
        new TalentBase(633, <TalentModel>{
            "id": 633,
            "name": "Milkyway Candies",
            "description": "{% chance to get a Time Candy if AFK 30+ hrs. Longer AFK boosts candy quality",
            "bonus": "+{% Candy drop"
        }),
        new TalentBase(634, <TalentModel>{
            "id": 634,
            "name": "Telekinetic Storage",
            "description": "Deposits your items to storage, and destroys items on ground. PASSIVE: +{% Carry Cap",
            "bonus": "+{% Carry Cap"
        }),
        new TalentBase(635, <TalentModel>{
            "id": 635,
            "name": "Printer Sampling",
            "description": "Use from the Attack Bar to sample {% of the resource you're AFKing, produced at the 3d Printer!",
            "bonus": "+{% AFK gains sampled"
        }),
        new TalentBase(636, <TalentModel>{
            "id": 636,
            "name": "Supersource",
            "description": "+{ Base Efficiency for Mining, Choppin, Fishing, and Catching!",
            "bonus": "+{ Base Efficiency"
        }),
        new TalentBase(637, <TalentModel>{
            "id": 637,
            "name": "Action Frenzy",
            "description": "+{% Speed for all Skills. Zoom zoom! Isn't that what you zoomers are all about?",
            "bonus": "+{% Skilling Speed"
        }),
        new TalentBase(638, <TalentModel>{
            "id": 638,
            "name": "Dungeonic Damage",
            "description": "+{% damage for every power of 10 Dungeon Credits you've earned",
            "bonus": "+{% dmg per POW 10 Creds"
        }),
        new TalentBase(639, <TalentModel>{
            "id": 639,
            "name": "Shrine Architect",
            "description": "Cast this talent to place shrines. You also charge them +{% faster",
            "bonus": "+{% Charge Rate"
        }),
        new TalentBase(640, <TalentModel>{
            "id": 640,
            "name": "Mega Crit",
            "description": "+{% Crit chance. If over 100% crit chance, can Mega Crit for +}% more dmg.",
            "bonus": "+{% chance &+}% Dmg"
        }),
        new TalentBase(641, <TalentModel>{
            "id": 641,
            "name": "Tiptoe Quickness",
            "description": "+{% Movement Speed, if you're under 200% Speed. Otherwise, +}% Accuracy.",
            "bonus": "+{% Spd or +}% Acc"
        }),
        new TalentBase(642, <TalentModel>{
            "id": 642,
            "name": "Ubercharged Health",
            "description": "Increases base HP by +{. Cardiovascularly impressive!",
            "bonus": "+{ Base HP"
        }),
        new TalentBase(643, <TalentModel>{
            "id": 643,
            "name": "Coins For Charon",
            "description": "+{% cash per Multikill Damage Tier, as shown by the purple multiplier in AFK Info",
            "bonus": "+{% Cash per tier"
        }),
        new TalentBase(644, <TalentModel>{
            "id": 644,
            "name": "American Tipper",
            "description": "+{% Cash per 10 Levels of your Cooking Skill.",
            "bonus": "+{% Cash"
        }),
        new TalentBase(645, <TalentModel>{
            "id": 645,
            "name": "Overaccurate Crit",
            "description": "+{% Crit Chance for every Power of 10 accuracy above 100% Hit Chance.",
            "bonus": "+{% Crit Chance"
        }),
        new TalentBase(646, <TalentModel>{
            "id": 646,
            "name": "Ancient Multitool",
            "description": "+{% Efficiency for all Skills",
            "bonus": "+{% Efficiency"
        }),
        new TalentBase(647, <TalentModel>{
            "id": 647,
            "name": "Statue Metallurgy",
            "description": "Monsters have a +{% chance of dropping twice as many Statues as normal",
            "bonus": "+{% 2x Statue chance"
        }),
        new TalentBase(648, <TalentModel>{
            "id": 648,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(649, <TalentModel>{
            "id": 649,
            "name": "Filthy Damage",
            "description": "+{% damage for every power of 10 Garbage you have",
            "bonus": "+{% dmg per POW 10 Garbo"
        }),
        new TalentBase(650, <TalentModel>{
            "id": 650,
            "name": "Rando Event Looty",
            "description": "+{% AFK Gains Rate per Random Event Rare Item found",
            "bonus": "+{% AFK per rare"
        }),
        new TalentBase(651, <TalentModel>{
            "id": 651,
            "name": "Spice Spillage",
            "description": "+{% chance to claim all Mob spices when claiming 1hr+ AFK gains.",
            "bonus": "+{% Chance"
        }),
        new TalentBase(652, <TalentModel>{
            "id": 652,
            "name": "Stat Overload",
            "description": "+{ total STR, AGI, WIS, and LUK. Total means this bonus is not affected by +% ALL STAT.",
            "bonus": "+{ All Stat"
        }),
        new TalentBase(653, <TalentModel>{
            "id": 653,
            "name": "Dummy Thicc Stats",
            "description": "+{% All Stat per POW 10 best DPS ever on the Target Dummy",
            "bonus": "+{% All Stat"
        }),
        new TalentBase(654, <TalentModel>{
            "id": 654,
            "name": "Monolithialism",
            "description": "+{% MultiKill per unique Onyx Statue you have",
            "bonus": "+{% Multikill per Onyx"
        }),
        new TalentBase(655, <TalentModel>{
            "id": 655,
            "name": "Boss Battle Spillover",
            "description": "+{% Drop Rate for each difficulty of weekly boss battle defeated this week.",
            "bonus": "+{% Drop Rate per diff"
        }),
        new TalentBase(656, <TalentModel>{
            "id": 656,
            "name": "Dreamer Damage",
            "description": "+{% Damage per Equinox Dream cloud completed",
            "bonus": "+{% DMG per dream complete"
        }),
        new TalentBase(657, <TalentModel>{
            "id": 657,
            "name": "Cash Money",
            "description": "All monsters drop +{% more coins. Use these coins to buy all sorts of things!",
            "bonus": "+{% Coins"
        }),
        new TalentBase(658, <TalentModel>{
            "id": 658,
            "name": "Quest Kapow!",
            "description": "Each Completed Quest on any character gives +1% Damage, up to a total of +{% Damage",
            "bonus": "+{% Damage cap"
        }),
        new TalentBase(659, <TalentModel>{
            "id": 659,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(660, <TalentModel>{
            "id": 660,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(661, <TalentModel>{
            "id": 661,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(662, <TalentModel>{
            "id": 662,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(663, <TalentModel>{
            "id": 663,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(664, <TalentModel>{
            "id": 664,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(665, <TalentModel>{
            "id": 665,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(666, <TalentModel>{
            "id": 666,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(667, <TalentModel>{
            "id": 667,
            "name": "Special53",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(668, <TalentModel>{
            "id": 668,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(669, <TalentModel>{
            "id": 669,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(670, <TalentModel>{
            "id": 670,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(671, <TalentModel>{
            "id": 671,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(672, <TalentModel>{
            "id": 672,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(673, <TalentModel>{
            "id": 673,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(674, <TalentModel>{
            "id": 674,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(675, <TalentModel>{
            "id": 675,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(676, <TalentModel>{
            "id": 676,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(677, <TalentModel>{
            "id": 677,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(678, <TalentModel>{
            "id": 678,
            "name": "",
            "description": "",
            "bonus": ""
        }),
        new TalentBase(679, <TalentModel>{
            "id": 679,
            "name": "",
            "description": "",
            "bonus": ""
        })    
]
}
