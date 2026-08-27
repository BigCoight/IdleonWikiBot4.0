import { ComponentKindEnum } from '../enum/componentKindEnum';
import { BubbleModel } from '../model/bubbleModel';
import { ComponentModel } from '../model/componentModel';

export class BubbleBase { constructor(public index: number, public data: BubbleModel) { } }



export const initBubbleRepo = () => {
    return [    
        new BubbleBase(0, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 0,
            "name": "ROID RAGIN",
            "x1": 1,
            "x2": 0,
            "scaling": "addDECAY",
            "description": "+{ Total STR for all players, always.",
            "bonusKey": "TotalSTR",
            "requirements": [
                {
                    "item": "Copper",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(1, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 1,
            "name": "WARRIORS RULE",
            "x1": 2,
            "x2": 50,
            "scaling": "decayMulti",
            "description": "All Orange Passive Bubbles, which are the smaller sized ones, give a {x higher bonus to your warrior-based classes.",
            "bonusKey": "Opassz",
            "requirements": [
                {
                    "item": "Grasslands1",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(2, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 2,
            "name": "HEARTY DIGGY",
            "x1": 50,
            "x2": 100,
            "scaling": "decay",
            "description": "+{% mining efficiency per power of 10 max HP that your character has. The perfect bonus for miners with infinite HP!",
            "bonusKey": "MinEff",
            "requirements": [
                {
                    "item": "JungleTree",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(3, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 3,
            "name": "WYOMING BLOOD",
            "x1": 23.5,
            "x2": 1.5,
            "scaling": "bigBase",
            "description": "+{% chance for Multiple Ores while Mining, and the max is now 300%, not 100%. Big bubbles like this must be equipped to give bonus.",
            "bonusKey": "MiningACTIVE",
            "requirements": [
                {
                    "item": "Bug1",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(4, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 4,
            "name": "REELY SMART",
            "x1": 100,
            "x2": 80,
            "scaling": "decay",
            "description": "+{% Mining and Fishing EXP gain. Y'know what, I'll even DOUBLE that bonus for whichever skill has the lower level!",
            "bonusKey": "MinFishEXP",
            "requirements": [
                {
                    "item": "CraftMat6",
                    "quantity": 20,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(5, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 5,
            "name": "BIG MEATY CLAWS",
            "x1": 4,
            "x2": 0,
            "scaling": "addDECAY",
            "description": "Increases base damage by +$. This bonus increases based on how much Max HP you have above 250.",
            "bonusKey": "bdmgHP",
            "requirements": [
                {
                    "item": "DesertB2",
                    "quantity": 200,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(6, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 6,
            "name": "SPLOOSH SPLOOSH",
            "x1": 23.5,
            "x2": 1.5,
            "scaling": "bigBase",
            "description": "Multi-Fish fishing chance is increased by +{%, and your max Multi-Fish chance is 300% instead of 100%.",
            "bonusKey": "FishingACTIVE",
            "requirements": [
                {
                    "item": "Fish2",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(7, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 7,
            "name": "STRONK TOOLS",
            "x1": 65,
            "x2": 70,
            "scaling": "decay",
            "description": "The following tools give +{% more skilling Power than normal: $",
            "bonusKey": "ToolW",
            "requirements": [
                {
                    "item": "Plat",
                    "quantity": 60,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(8, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 8,
            "name": "FMJ",
            "x1": 0.5,
            "x2": 0,
            "scaling": "addDECAY",
            "description": "+{% more defence from Equipment. Also, +1 base Def per Class LV, up to +{.",
            "bonusKey": "DefPct",
            "requirements": [
                {
                    "item": "Bug4",
                    "quantity": 50,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(9, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 9,
            "name": "BAPPITY BOOPITY",
            "x1": 35,
            "x2": 100,
            "scaling": "decay",
            "description": "+{% critical Damage. Badabing, badaboom! Or in Italian, Babadabinga, babadaboomahh!",
            "bonusKey": "critDMG",
            "requirements": [
                {
                    "item": "CraftMat8",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(10, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 10,
            "name": "BRITTLEY SPEARS",
            "x1": 40,
            "x2": 50,
            "scaling": "decay",
            "description": "+{% Total damage. This multiplies with other damage bonuses, but adds with the other '+% Total Damage' bubbles.",
            "bonusKey": "pctDmg1",
            "requirements": [
                {
                    "item": "Critter1",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(11, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 11,
            "name": "CALL ME BOB",
            "x1": 25,
            "x2": 2.5,
            "scaling": "bigBase",
            "description": "+{% Construction EXP Gain. Also gives +50% Bug-Fixing speed if your username is LavaFlame2.",
            "bonusKey": "conEXPACTIVE",
            "requirements": [
                {
                    "item": "SnowA3",
                    "quantity": 120,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(12, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 12,
            "name": "CARPENTER",
            "x1": 5,
            "x2": 50,
            "scaling": "decay",
            "description": "+{% Build Speed per Construction Level. Not affected by 'Warriors Rule' bubble.",
            "bonusKey": "Construction",
            "requirements": [
                {
                    "item": "Refinery2",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(13, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 13,
            "name": "BUFF BOI TALENT",
            "x1": 5,
            "x2": 1,
            "scaling": "bigBase",
            "description": "+{ Talent Points for EACH tab! But it's just for warriors, don't tell the other classes!! NOTE: Doesn't affect Master Class",
            "bonusKey": "TalWarrior",
            "requirements": [
                {
                    "item": "Critter4",
                    "quantity": 50,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(14, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 14,
            "name": "ORANGE BARGAIN",
            "x1": 40,
            "x2": 12,
            "scaling": "decay",
            "description": "The material costs of ALL orange bubbles are {% lower",
            "bonusKey": "BubbleCostOr",
            "requirements": [
                {
                    "item": "Soul4",
                    "quantity": 30,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(15, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 15,
            "name": "PENNY OF STRENGTH",
            "x1": 18,
            "x2": 30,
            "scaling": "decay",
            "description": "+{% Cash from Monsters for every 250 STR. The pennies reflect your strength in themselves, thus making them more valuable!",
            "bonusKey": "CashSTR",
            "requirements": [
                {
                    "item": "Fish5",
                    "quantity": 200,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(16, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 16,
            "name": "MULTORANGE",
            "x1": 1.4,
            "x2": 30,
            "scaling": "decayMulti",
            "description": "The following orange bubbles give {x higher bonus than displayed: 1st, 3rd, 5th, 8th, 15th",
            "bonusKey": "MultiOr",
            "requirements": [
                {
                    "item": "GalaxyA3",
                    "quantity": 250,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(17, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 17,
            "name": "DREAM OF IRONFISH",
            "x1": 12,
            "x2": 30,
            "scaling": "decay",
            "description": "+{% Mining and Fishing AFK GAINS rate. Wow, how bias can you get... giving the warrior's bubble TWO afk gain bonuses.",
            "bonusKey": "MinFshAFK",
            "requirements": [
                {
                    "item": "CraftMat13",
                    "quantity": 200,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(18, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 18,
            "name": "SHIMMERON",
            "x1": 80,
            "x2": 40,
            "scaling": "decay",
            "description": "+{% Gold Food Effect. Go on, its ok, I won't be offended. No seriously, go upgrade something else, I know I'm not a good upgrade...",
            "bonusKey": "GFoodz",
            "requirements": [
                {
                    "item": "CraftMat14",
                    "quantity": 300,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(19, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 19,
            "name": "BITE BUT NOT CHEW",
            "x1": 50,
            "x2": 40,
            "scaling": "decay",
            "description": "+{% Food Non-Consume chance. Also, if your capped Non-Consume chance happens to be 98%, this changes it to 99%!",
            "bonusKey": "nonFoodACTIVE",
            "requirements": [
                {
                    "item": "GalaxyC4",
                    "quantity": 200,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(20, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 20,
            "name": "SPEAR POWAH",
            "x1": 40,
            "x2": 60,
            "scaling": "decay",
            "description": "+{% more Weapon Power from your weapon, but only if its a Spear!",
            "bonusKey": "W1",
            "requirements": [
                {
                    "item": "Bits",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(21, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 21,
            "name": "SLABI OREFISH",
            "x1": 3,
            "x2": 60,
            "scaling": "decay",
            "description": "+{ Mining and Fishing Power per 100 items found, shown on The Slab!",
            "bonusKey": "W2",
            "requirements": [
                {
                    "item": "Soul6",
                    "quantity": 150,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(22, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 22,
            "name": "GAMER AT HEART",
            "x1": 20,
            "x2": 60,
            "scaling": "decay",
            "description": "When claiming AFK Gains, +{% chance to gain an equal amount of time for Gaming progress!",
            "bonusKey": "W3ACTIVE",
            "requirements": [
                {
                    "item": "9",
                    "quantity": 100,
                    "kind": ComponentKindEnum.SailTreasure
                },
                {
                    "item": "3",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(23, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 23,
            "name": "SLABI STRENGTH",
            "x1": 25,
            "x2": 60,
            "scaling": "decay",
            "description": "+{ Base STR per 100 items found, shown on The Slab!",
            "bonusKey": "W4",
            "requirements": [
                {
                    "item": "LavaB3b",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(24, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 24,
            "name": "POWER TRIONE",
            "x1": 23,
            "x2": 50,
            "scaling": "decay",
            "description": "+{% Total Damage per 250 STR, but only for warriors! No triple dipping into AGI and WIS! Also this, but for beginners with LUK!",
            "bonusKey": "W5",
            "requirements": [
                {
                    "item": "20",
                    "quantity": 150,
                    "kind": ComponentKindEnum.SailTreasure
                },
                {
                    "item": "3",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(25, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 25,
            "name": "FARQUAD FORCE",
            "x1": 30,
            "x2": 60,
            "scaling": "decay",
            "description": "The effect STR has on Damage is increased by +{%",
            "bonusKey": "W6",
            "requirements": [
                {
                    "item": "4",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Crop
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(26, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 26,
            "name": "ENDGAME EFF I",
            "x1": 3,
            "x2": 60,
            "scaling": "decay",
            "description": "+{ Mining and Fishing Power. This bonus increases based on every 10 Class LVs you are above 500.",
            "bonusKey": "W7",
            "requirements": [
                {
                    "item": "SpiA2b",
                    "quantity": 150,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(27, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 27,
            "name": "TOME STRENGTH",
            "x1": 2.5,
            "x2": 60,
            "scaling": "decay",
            "description": "+{% STR for every 2000 Tome Completion Points over 5000. So you'd get one stack of this at 7000 pts, two at 9000, etc",
            "bonusKey": "W8",
            "requirements": [
                {
                    "item": "2",
                    "quantity": 500,
                    "kind": ComponentKindEnum.Summon
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(28, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 28,
            "name": "ESSENCE BOOST",
            "x1": 50,
            "x2": 60,
            "scaling": "decay",
            "description": "+{% Red Essence Gain, this bonus increases based on the total level of ALL your warriors!",
            "bonusKey": "W9AllCharz",
            "requirements": [
                {
                    "item": "Tree13",
                    "quantity": 200,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(29, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 29,
            "name": "CROP CHAPTER",
            "x1": 12,
            "x2": 50,
            "scaling": "decay",
            "description": "+{% Crop Evolution chance for every 2000 Tome Completion Points above 5000.",
            "bonusKey": "W10AllCharz",
            "requirements": [
                {
                    "item": "4",
                    "quantity": 1500,
                    "kind": ComponentKindEnum.Summon
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(30, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 30,
            "name": "DOUBLE PAGEY",
            "x1": 30,
            "x2": 130,
            "scaling": "decay",
            "description": "+{% Multi Page chance for active Spelunking! Now you can not read things TWICE as much!! Who am I even talking to!!!",
            "bonusKey": "W11",
            "requirements": [
                {
                    "item": "w7A1",
                    "quantity": 4000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 7,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(31, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 31,
            "name": "DMG OF THE SUN",
            "x1": 4000,
            "x2": 300,
            "scaling": "decay",
            "description": "+{% Total Damage. This is additive, so the better you are the less you'll even notice this bonus.",
            "bonusKey": "W12",
            "requirements": [
                {
                    "item": "W7item0",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 8,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(32, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 32,
            "name": "BONE BUBBLE",
            "x1": 200,
            "x2": 500,
            "scaling": "decay",
            "description": "+{% Extra Dust for Deathbringers. Wait I meant Bones, since Dust is for Arcane Cultists. Wait I meant Windwalkers.",
            "bonusKey": "W13",
            "requirements": [
                {
                    "item": "Bug15",
                    "quantity": 1000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 9,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(33, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 33,
            "name": "ROYAL RICHES",
            "x1": 20,
            "x2": 40,
            "scaling": "decay",
            "description": "+{% Resource Collection Rate for all of your Royal Guardian's Outposts",
            "bonusKey": "W14",
            "requirements": [
                {
                    "item": "w7B2",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 20,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(34, <BubbleModel>{
            "cauldron": "Power Cauldron",
            "index": 34,
            "name": "BUBBLE",
            "x1": 99,
            "x2": 40,
            "scaling": "decay",
            "description": "It's just a normal bubble. It doesn't have a bonus yet, it just floats and is round.",
            "bonusKey": "W15",
            "requirements": [
                {
                    "item": "FillerMaterial",
                    "quantity": 50000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 50,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(35, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 0,
            "name": "SWIFT STEPPIN",
            "x1": 1,
            "x2": 0,
            "scaling": "addDECAY",
            "description": "+{ Total AGI for all players, always.",
            "bonusKey": "TotalAGI",
            "requirements": [
                {
                    "item": "DesertA1",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(36, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 1,
            "name": "ARCHER OR BUST",
            "x1": 2,
            "x2": 50,
            "scaling": "decayMulti",
            "description": "All Green Passive Bonuses, which are the smaller sized ones, give {x more bonuses to your archer-based characters.",
            "bonusKey": "Gpassz",
            "requirements": [
                {
                    "item": "Grasslands1",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(37, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 2,
            "name": "HAMMER HAMMER",
            "x1": 23,
            "x2": 2,
            "scaling": "bigBase",
            "description": "Lets you produce two items at once in the anvil, and gives +{% production speed. Big bubbles like this must be equipped to give bonus.",
            "bonusKey": "AnvilACTIVE",
            "requirements": [
                {
                    "item": "Iron",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(38, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 3,
            "name": "LIL BIG DAMAGE",
            "x1": 20,
            "x2": 100,
            "scaling": "decay",
            "description": "+{% Mastery. Mastery is your stat that boosts minimum damage. Just like in Maplest... err, just like how I thought it up myself!",
            "bonusKey": "Mastery",
            "requirements": [
                {
                    "item": "Fish1",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(39, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 4,
            "name": "ANVILNOMICS",
            "x1": 40,
            "x2": 100,
            "scaling": "decay",
            "description": "Costs for buying Anvil Production Points is reduced by {%. This is just like a tax cut, so remember me as a hero!",
            "bonusKey": "AnvilProdCost",
            "requirements": [
                {
                    "item": "ForestTree",
                    "quantity": 20,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(40, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 5,
            "name": "QUICK SLAP",
            "x1": 4,
            "x2": 0,
            "scaling": "addDECAY",
            "description": "Increases base damage by +$. This bonus increases based on how much Movement Speed you have above 110%.",
            "bonusKey": "bdmgSPD",
            "requirements": [
                {
                    "item": "DesertB1",
                    "quantity": 90,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(41, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 6,
            "name": "SANIC TOOLS",
            "x1": 65,
            "x2": 70,
            "scaling": "decay",
            "description": "The following tools give +{% more skilling Power than normal: $",
            "bonusKey": "ToolA",
            "requirements": [
                {
                    "item": "Jungle1",
                    "quantity": 130,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(42, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 7,
            "name": "BUG]",
            "x1": 23.5,
            "x2": 1.5,
            "scaling": "bigBase",
            "description": "Multi-Bug catching chance is increased by +{%, and your max Multi-Bug chance is 300% instead of 100%.",
            "bonusKey": "CatchingACTIVE",
            "requirements": [
                {
                    "item": "Bug3",
                    "quantity": 70,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(43, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 8,
            "name": "SHAQURACY",
            "x1": 1,
            "x2": 0,
            "scaling": "addDECAY",
            "description": "Your secondary stat (WIS for warrior, STR for archer, AGI for mage) gives +{% more Accuracy than normal.",
            "bonusKey": "AccPct",
            "requirements": [
                {
                    "item": "Fish4",
                    "quantity": 65,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(44, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 9,
            "name": "CHEAP SHOT",
            "x1": 7,
            "x2": 100,
            "scaling": "decay",
            "description": "+{% critical Chance, as it increases the chance for your attack to hit the monster's privates, and for the monster to be male.",
            "bonusKey": "CritChance",
            "requirements": [
                {
                    "item": "Bug5",
                    "quantity": 35,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(45, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 10,
            "name": "BOW JACK",
            "x1": 40,
            "x2": 50,
            "scaling": "decay",
            "description": "+{% Total damage. This multiplies with other damage bonuses, but adds with the other '+% Total Damage' bubbles.",
            "bonusKey": "pctDmg2",
            "requirements": [
                {
                    "item": "Soul1",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(46, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 11,
            "name": "CALL ME ASH",
            "x1": 25,
            "x2": 2,
            "scaling": "bigBase",
            "description": "+{% Trapping Efficiency when this bubble is equipped. Also, +1 Placeable Trap ALWAYS, even when this isn't equipped!",
            "bonusKey": "TrapACTIVE",
            "requirements": [
                {
                    "item": "SaharanFoal",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(47, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 12,
            "name": "CUZ I CATCH EM ALL",
            "x1": 3,
            "x2": 100,
            "scaling": "decayMulti",
            "description": "{x more likely to catch shiny critters when opening a trap.",
            "bonusKey": "CritShiny",
            "requirements": [
                {
                    "item": "Soul3",
                    "quantity": 25,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(48, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 13,
            "name": "FAST BOI TALENT",
            "x1": 5,
            "x2": 1,
            "scaling": "bigBase",
            "description": "+{ Talent Points for EACH tab, but just for Archers! Oh, and also for the SECRET class... NOTE: Doesn't affect Master Class",
            "bonusKey": "TalArchers",
            "requirements": [
                {
                    "item": "Bug6",
                    "quantity": 120,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(49, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 14,
            "name": "GREEN BARGAIN",
            "x1": 40,
            "x2": 12,
            "scaling": "decay",
            "description": "The material costs of ALL green bubbles are {% lower",
            "bonusKey": "BubbleCostGr",
            "requirements": [
                {
                    "item": "Critter5",
                    "quantity": 200,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(50, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 15,
            "name": "DOLLAR OF AGILITY",
            "x1": 18,
            "x2": 30,
            "scaling": "decay",
            "description": "+{% Cash from Monsters for every 250 AGI. The extra agility allows the dollars to stretch in size and increase in value!",
            "bonusKey": "CashAGI",
            "requirements": [
                {
                    "item": "CraftMat11",
                    "quantity": 250,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(51, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 16,
            "name": "PREMIGREEN",
            "x1": 1.4,
            "x2": 30,
            "scaling": "decayMulti",
            "description": "The following green bubbles give {x higher bonus than displayed: 1st, 7th, 10th, 13th, 15th",
            "bonusKey": "MultiGr",
            "requirements": [
                {
                    "item": "Critter8",
                    "quantity": 150,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(52, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 17,
            "name": "FLY IN MIND",
            "x1": 12,
            "x2": 40,
            "scaling": "decay",
            "description": "+{% Catching AFK Gains Rate. Now you too can dream about bugs in your sleep, just like I do all the time!!!!",
            "bonusKey": "CatchinAFK",
            "requirements": [
                {
                    "item": "Bug7",
                    "quantity": 350,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(53, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 18,
            "name": "KILL PER KILL",
            "x1": 70,
            "x2": 40,
            "scaling": "decay",
            "description": "+{% extra Kills for Deathnote and opening portals to new maps. Shoutout to my Idle Skilling players who remember 'Kill Per Kill'!",
            "bonusKey": "kpkACTIVE",
            "requirements": [
                {
                    "item": "Refinery4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(54, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 19,
            "name": "AFK EXPEXP",
            "x1": 40,
            "x2": 40,
            "scaling": "decay",
            "description": "+{% chance for Double EXP when claiming AFK gains. You'll know this happens because it literally tells you it happened!",
            "bonusKey": "DubEXP",
            "requirements": [
                {
                    "item": "Bug8",
                    "quantity": 300,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(55, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 20,
            "name": "BOW POWER",
            "x1": 40,
            "x2": 60,
            "scaling": "decay",
            "description": "+{% more Weapon Power from your weapon, but only if its a Bow!",
            "bonusKey": "A1",
            "requirements": [
                {
                    "item": "Bits",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(56, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 21,
            "name": "SLABO CRITTERBUG",
            "x1": 3,
            "x2": 60,
            "scaling": "decay",
            "description": "+{ Catching and Trapping Power per 100 items found, shown on The Slab!",
            "bonusKey": "A2",
            "requirements": [
                {
                    "item": "Tree9",
                    "quantity": 500,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(57, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 22,
            "name": "SAILOR AT HEART",
            "x1": 16,
            "x2": 60,
            "scaling": "decay",
            "description": "When claiming AFK Gains, +{% chance to gain an equal amount of time for Sailing progress!",
            "bonusKey": "A3ACTIVE",
            "requirements": [
                {
                    "item": "11",
                    "quantity": 100,
                    "kind": ComponentKindEnum.SailTreasure
                },
                {
                    "item": "3",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(58, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 23,
            "name": "SLABO AGILITY",
            "x1": 25,
            "x2": 60,
            "scaling": "decay",
            "description": "+{ Base AGI and LUK per 100 items found, shown on The Slab! Woah cool this is like a Archer Beginner crossover bubble!",
            "bonusKey": "A4",
            "requirements": [
                {
                    "item": "LavaB6",
                    "quantity": 250,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(59, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 24,
            "name": "POWER TRITWO",
            "x1": 23,
            "x2": 50,
            "scaling": "decay",
            "description": "+{% Total Damage per 250 AGI, but only for archers! No triple dipping into STR and WIS!",
            "bonusKey": "A5",
            "requirements": [
                {
                    "item": "24",
                    "quantity": 150,
                    "kind": ComponentKindEnum.SailTreasure
                },
                {
                    "item": "3",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(60, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 25,
            "name": "QUICKDRAW QUIVER",
            "x1": 40,
            "x2": 60,
            "scaling": "decay",
            "description": "The effect AGI has on Damage is increased by +{%",
            "bonusKey": "A6",
            "requirements": [
                {
                    "item": "",
                    "quantity": 25000,
                    "kind": ComponentKindEnum.Jade
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(61, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 26,
            "name": "ESSENCE BOOST",
            "x1": 50,
            "x2": 60,
            "scaling": "decay",
            "description": "+{% Green Essence Gain, this bonus increases based on the total level of ALL your archers!",
            "bonusKey": "A7AllCharz",
            "requirements": [
                {
                    "item": "Tree12",
                    "quantity": 500,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(62, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 27,
            "name": "ENDGAME EFF II",
            "x1": 3,
            "x2": 60,
            "scaling": "decay",
            "description": "+{ Catching and Trapping Power. This bonus increases based on every 10 Class LVs you are above 500.",
            "bonusKey": "A8",
            "requirements": [
                {
                    "item": "46",
                    "quantity": 150,
                    "kind": ComponentKindEnum.Crop
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(63, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 28,
            "name": "TOME AGILITY",
            "x1": 2.5,
            "x2": 60,
            "scaling": "decay",
            "description": "+{% AGI for every 2000 Tome Completion Points over 5000. So you'd get one stack of this at 7000 pts, two at 9000, etc",
            "bonusKey": "A9",
            "requirements": [
                {
                    "item": "Bug13",
                    "quantity": 750,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(64, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 29,
            "name": "STEALTH CHAPTER",
            "x1": 10,
            "x2": 50,
            "scaling": "decay",
            "description": "+{% Stealth (the stat that lowers detection rate in Sneaking) for every 2000 Tome Completion Points above 5000.",
            "bonusKey": "A10AllCharz",
            "requirements": [
                {
                    "item": "99",
                    "quantity": 250,
                    "kind": ComponentKindEnum.Crop
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(65, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 30,
            "name": "SPAPUNKIE",
            "x1": 400,
            "x2": 150,
            "scaling": "decay",
            "description": "+{% Spelunking Efficiency. You yearn that much more for the tiny gaps in caverns that man was not meant to venture...",
            "bonusKey": "A11",
            "requirements": [
                {
                    "item": "w7A2",
                    "quantity": 4000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 7,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(66, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 31,
            "name": "DMG OF THE MOON",
            "x1": 4000,
            "x2": 300,
            "scaling": "decay",
            "description": "+{% Total Damage. This is additive, so the better you are the less you'll even notice this bonus.",
            "bonusKey": "A12",
            "requirements": [
                {
                    "item": "Spelunking1",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 8,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(67, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 32,
            "name": "DUST BUBBLE",
            "x1": 200,
            "x2": 500,
            "scaling": "decay",
            "description": "+{% Extra Dust for Windwalkers.",
            "bonusKey": "A13",
            "requirements": [
                {
                    "item": "Soul8",
                    "quantity": 300,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 9,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(68, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 33,
            "name": "BUBBLE",
            "x1": 99,
            "x2": 40,
            "scaling": "decay",
            "description": "It's just a normal bubble. It doesn't have a bonus yet, it just floats and is round.",
            "bonusKey": "A14",
            "requirements": [
                {
                    "item": "FillerMaterial",
                    "quantity": 2500,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(69, <BubbleModel>{
            "cauldron": "Quicc Cauldron",
            "index": 34,
            "name": "BUBBLE",
            "x1": 99,
            "x2": 40,
            "scaling": "decay",
            "description": "It's just a normal bubble. It doesn't have a bonus yet, it just floats and is round.",
            "bonusKey": "A15",
            "requirements": [
                {
                    "item": "FillerMaterial",
                    "quantity": 2500,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(70, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 0,
            "name": "STABLE JENIUS",
            "x1": 1,
            "x2": 0,
            "scaling": "addDECAY",
            "description": "+{ Total WIS for all players, always.",
            "bonusKey": "TotalWIS",
            "requirements": [
                {
                    "item": "OakTree",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(71, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 1,
            "name": "MAGE IS BEST",
            "x1": 2,
            "x2": 50,
            "scaling": "decayMulti",
            "description": "All Purple Passive Bonuses, which are the smaller sized ones, give {x more bonuses to your mage-based characters.",
            "bonusKey": "Ppassz",
            "requirements": [
                {
                    "item": "Grasslands1",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(72, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 2,
            "name": "HOCUS CHOPPUS",
            "x1": 50,
            "x2": 100,
            "scaling": "decay",
            "description": "+{% choppin efficiency per power of 10 max MP that your character has. Super diaper! Err, duper.",
            "bonusKey": "ChopEff",
            "requirements": [
                {
                    "item": "CraftMat5",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(73, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 3,
            "name": "MOLTO LOGGO",
            "x1": 23.5,
            "x2": 1.5,
            "scaling": "bigBase",
            "description": "+{% chance for Multiple Logs while Choppin, and the max is now 300%, not 100%. Big bubbles like this must be equipped to give bonus.",
            "bonusKey": "MultiLogACTIVE",
            "requirements": [
                {
                    "item": "IronBar",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(74, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 4,
            "name": "NOODUBBLE",
            "x1": 100,
            "x2": 60,
            "scaling": "decay",
            "description": "+{% Choppin' and Alchemy EXP gain. Y'know what, I'll even... actually, never mind.",
            "bonusKey": "ChopAlchEXP",
            "requirements": [
                {
                    "item": "CraftMat7",
                    "quantity": 20,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(75, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 5,
            "name": "NAME I GUESS",
            "x1": 4,
            "x2": 0,
            "scaling": "addDECAY",
            "description": "Increases base damage by +$. This bonus increases based on how much Max MP you have above 150.",
            "bonusKey": "bdmgMP",
            "requirements": [
                {
                    "item": "Gold",
                    "quantity": 40,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(76, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 6,
            "name": "LE BRAIN TOOLS",
            "x1": 65,
            "x2": 70,
            "scaling": "decay",
            "description": "The following tools give +{% more skilling Power than normal: $",
            "bonusKey": "ToolM",
            "requirements": [
                {
                    "item": "Bug3",
                    "quantity": 55,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(77, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 7,
            "name": "COOKIN ROADKILL",
            "x1": 120,
            "x2": 70,
            "scaling": "decay",
            "description": "Cranium Cooking lasts {% longer, gives {% more progress per kill, and has a {% lower cooldown. Also +{% Alchemy EXP!",
            "bonusKey": "AlchemyACTIVE",
            "requirements": [
                {
                    "item": "ToiletTree",
                    "quantity": 75,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(78, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 8,
            "name": "BREWSTACHIO",
            "x1": 50,
            "x2": 100,
            "scaling": "decay",
            "description": "+{% Brew Speed. This a multiplicative bonus, which means its ultra powerful, all the time! Even on Mondays, the worst day!",
            "bonusKey": "BrewSpd",
            "requirements": [
                {
                    "item": "DesertC1",
                    "quantity": 150,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(79, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 9,
            "name": "ALL FOR KILL",
            "x1": 40,
            "x2": 100,
            "scaling": "decay",
            "description": "Attack Talents give +{% higher bonuses to Offline Gains than they normally do. So you might as well just AFK forever, bye!",
            "bonusKey": "AttackAfk",
            "requirements": [
                {
                    "item": "StumpTree",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(80, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 10,
            "name": "MATTY STAFFORD",
            "x1": 40,
            "x2": 50,
            "scaling": "decay",
            "description": "+{% Total damage. This multiplies with other damage bonuses, but adds with the other '+% Total Damage' bubbles.",
            "bonusKey": "pctDmg3",
            "requirements": [
                {
                    "item": "Refinery1",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(81, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 11,
            "name": "CALL ME POPE",
            "x1": 2.4,
            "x2": 70,
            "scaling": "decayMulti",
            "description": "{x Worship Charge rate per hour. Also, {x Max Worship Charge! You bouta go super with all that charge... just sayin'",
            "bonusKey": "worshipACTIVE",
            "requirements": [
                {
                    "item": "Critter2",
                    "quantity": 25,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(82, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 12,
            "name": "GOSPEL LEADER",
            "x1": 60,
            "x2": 30,
            "scaling": "decay",
            "description": "+{% Max Charge per 10 Worship levels. I guess you could say this upgrade doesn't come Free of Charge!",
            "bonusKey": "maxCharge",
            "requirements": [
                {
                    "item": "Bug5",
                    "quantity": 150,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(83, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 13,
            "name": "SMART BOI TALENT",
            "x1": 5,
            "x2": 1,
            "scaling": "bigBase",
            "description": "Sorry, mages don't get anything... Ok fine, you can have +{ Talent Points for each tab. NOTE: Doesn't affect Master Class",
            "bonusKey": "TalWiz",
            "requirements": [
                {
                    "item": "SnowC1",
                    "quantity": 150,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(84, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 14,
            "name": "PURPLE BARGAIN",
            "x1": 40,
            "x2": 12,
            "scaling": "decay",
            "description": "The material costs of ALL purple bubbles are {% lower",
            "bonusKey": "BubbleCostPu",
            "requirements": [
                {
                    "item": "Soul1",
                    "quantity": 500,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(85, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 15,
            "name": "NICKEL OF WISDOM",
            "x1": 18,
            "x2": 30,
            "scaling": "decay",
            "description": "+{% Cash from Monsters for every 250 WIS. Wisdom allows the nickel to trick others into thinking its a Dime, increasing its value!",
            "bonusKey": "CashWIS",
            "requirements": [
                {
                    "item": "AlienTree",
                    "quantity": 150,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(86, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 16,
            "name": "SEVERAPURPLE",
            "x1": 1.4,
            "x2": 30,
            "scaling": "decayMulti",
            "description": "The following purple bubbles give {x higher bonus than displayed: 1st, 3rd, 5th, 13th, 15th",
            "bonusKey": "MultiPu",
            "requirements": [
                {
                    "item": "Void",
                    "quantity": 175,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(87, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 17,
            "name": "TREE SLEEPER",
            "x1": 12,
            "x2": 40,
            "scaling": "decay",
            "description": "+{% Choppin' AFK Gains Rate. Ain't nothin' like sittin' down at the ol' tree and havin' a snooze n' a sleep!",
            "bonusKey": "ChoppinAFK",
            "requirements": [
                {
                    "item": "Soul5",
                    "quantity": 60,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(88, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 18,
            "name": "HYPERSWIFT",
            "x1": 30,
            "x2": 30,
            "scaling": "decay",
            "description": "+{% Basic Attack Speed. Just like all other Basic Attack Speed bonuses, this boosts AFK kills/hr if you do enough dmg!",
            "bonusKey": "BAspd",
            "requirements": [
                {
                    "item": "Fish7",
                    "quantity": 250,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(89, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 19,
            "name": "MATRIX EVOLVED",
            "x1": 60,
            "x2": 40,
            "scaling": "decay",
            "description": "+{% Lab EXP Gain. Also +{% ineptitude to face the reality of what's REALLY going on behind the scenes...",
            "bonusKey": "LabXpACTIVE",
            "requirements": [
                {
                    "item": "Tree8",
                    "quantity": 250,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(90, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 20,
            "name": "WAND PAWUR",
            "x1": 40,
            "x2": 60,
            "scaling": "decay",
            "description": "+{% more Weapon Power from your weapon, but only if its a Wand! Or a fisticuff I guess...",
            "bonusKey": "M1",
            "requirements": [
                {
                    "item": "Bits",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(91, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 21,
            "name": "SLABE LOGSOUL",
            "x1": 3,
            "x2": 60,
            "scaling": "decay",
            "description": "+{ Choppin and Worship Power per 100 items found, shown on The Slab!",
            "bonusKey": "M2",
            "requirements": [
                {
                    "item": "Bug9",
                    "quantity": 250,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(92, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 22,
            "name": "PIOUS AT HEART",
            "x1": 300,
            "x2": 100,
            "scaling": "decay",
            "description": "+{% Divinity EXP Gain",
            "bonusKey": "M3ACTIVE",
            "requirements": [
                {
                    "item": "13",
                    "quantity": 15,
                    "kind": ComponentKindEnum.SailTreasure
                },
                {
                    "item": "3",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(93, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 23,
            "name": "SLABE WISDOM",
            "x1": 25,
            "x2": 60,
            "scaling": "decay",
            "description": "+{ Base WIS per 100 items found, shown on The Slab!",
            "bonusKey": "M4",
            "requirements": [
                {
                    "item": "LavaC1",
                    "quantity": 200,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(94, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 24,
            "name": "POWER TRITHREE",
            "x1": 23,
            "x2": 50,
            "scaling": "decay",
            "description": "+{% Total Damage per 250 WIS, but only for mages! No triple dipping into STR and AGI!",
            "bonusKey": "M5",
            "requirements": [
                {
                    "item": "28",
                    "quantity": 200,
                    "kind": ComponentKindEnum.SailTreasure
                },
                {
                    "item": "3",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(95, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 25,
            "name": "SMARTER SPELLS",
            "x1": 25,
            "x2": 60,
            "scaling": "decay",
            "description": "The effect WIS has on Damage is increased by +{%",
            "bonusKey": "M6",
            "requirements": [
                {
                    "item": "0",
                    "quantity": 500,
                    "kind": ComponentKindEnum.Summon
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(96, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 26,
            "name": "ENDGAME EFF III",
            "x1": 3,
            "x2": 60,
            "scaling": "decay",
            "description": "+{ Choppin and Worship Power. This bonus increases based on every 10 Class LVs you are above 500.",
            "bonusKey": "M7",
            "requirements": [
                {
                    "item": "1",
                    "quantity": 950,
                    "kind": ComponentKindEnum.Summon
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(97, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 27,
            "name": "ESSENCE BOOST",
            "x1": 50,
            "x2": 100,
            "scaling": "decay",
            "description": "+{% Purple Essence Gain, this bonus increases based on the total level of ALL your mages!",
            "bonusKey": "M8AllCharz",
            "requirements": [
                {
                    "item": "Soul7",
                    "quantity": 250,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(98, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 28,
            "name": "TOME WISDOM",
            "x1": 2.5,
            "x2": 60,
            "scaling": "decay",
            "description": "+{% WIS for every 2000 Tome Completion Points over 5000. So you'd get one stack of this at 7000 pts, two at 9000, etc",
            "bonusKey": "M9",
            "requirements": [
                {
                    "item": "72",
                    "quantity": 150,
                    "kind": ComponentKindEnum.Crop
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(99, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 29,
            "name": "ESSENCE CHAPTER",
            "x1": 15,
            "x2": 50,
            "scaling": "decay",
            "description": "+{% All Essence Gain for every 2000 Tome Completion Points above 5000.",
            "bonusKey": "M10AllCharz",
            "requirements": [
                {
                    "item": "",
                    "quantity": 250000,
                    "kind": ComponentKindEnum.Jade
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(100, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 30,
            "name": "DEEP DEPTH",
            "x1": 8,
            "x2": 200,
            "scaling": "decay",
            "description": "+{% chance to find the rope 'n hole to the next Depth in Speluking Delves.",
            "bonusKey": "M11",
            "requirements": [
                {
                    "item": "Prehistrium",
                    "quantity": 1000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 7,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(101, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 31,
            "name": "DMG OF THE SOUL",
            "x1": 4000,
            "x2": 300,
            "scaling": "decay",
            "description": "+{% Total Damage. This is additive, so the better you are the less you'll even notice this bonus.",
            "bonusKey": "M12",
            "requirements": [
                {
                    "item": "w7A4",
                    "quantity": 4000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 8,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(102, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 32,
            "name": "TACHYON BUBBLE",
            "x1": 250,
            "x2": 500,
            "scaling": "decay",
            "description": "+{% Extra Tachyons for Arcane Cultist.",
            "bonusKey": "M13",
            "requirements": [
                {
                    "item": "w7A8",
                    "quantity": 4000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 9,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(103, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 33,
            "name": "BUBBLE",
            "x1": 99,
            "x2": 40,
            "scaling": "decay",
            "description": "It's just a normal bubble. It doesn't have a bonus yet, it just floats and is round.",
            "bonusKey": "M14",
            "requirements": [
                {
                    "item": "FillerMaterial",
                    "quantity": 2500,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(104, <BubbleModel>{
            "cauldron": "High-IQ Cauldron",
            "index": 34,
            "name": "BUBBLE",
            "x1": 99,
            "x2": 40,
            "scaling": "decay",
            "description": "It's just a normal bubble. It doesn't have a bonus yet, it just floats and is round.",
            "bonusKey": "M14",
            "requirements": [
                {
                    "item": "FillerMaterial",
                    "quantity": 2500,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(105, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 0,
            "name": "LOTTO SKILLS",
            "x1": 1,
            "x2": 0,
            "scaling": "addDECAY",
            "description": "+{ LUK for all players, always.",
            "bonusKey": "TotalLUK",
            "requirements": [
                {
                    "item": "CraftMat1",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(106, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 1,
            "name": "DROPPIN LOADS",
            "x1": 40,
            "x2": 70,
            "scaling": "decay",
            "description": "+{% Drop Rate. Thanks to this upgrade, you can get even MORE angry when you keep not getting that rare item you're grinding for!",
            "bonusKey": "DropRate",
            "requirements": [
                {
                    "item": "Fish1",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(107, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 2,
            "name": "STARTUE EXP",
            "x1": 25,
            "x2": 60,
            "scaling": "decay",
            "description": "Leveling up a statue resets it's exp bar down to {%, instead of 0%. Staturrific! Yea... the jokes are only gonna go downhill from here lol",
            "bonusKey": "StatueStartEXP",
            "requirements": [
                {
                    "item": "BirchTree",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(108, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 3,
            "name": "LEVEL UP GIFT",
            "x1": 100,
            "x2": 30,
            "scaling": "decay",
            "description": "{% chance for a gift to drop when leveling up, like a gem or an EXP Balloon! Big bubbles like this must be equipped to give bonus.",
            "bonusKey": "LevelUpACTIVE",
            "requirements": [
                {
                    "item": "DesertA3",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(109, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 4,
            "name": "PROWESESSARY",
            "x1": 1.5,
            "x2": 60,
            "scaling": "decayMulti",
            "description": "The Prowess Bonus for every skill is multiplied by {. Prowess lowers the Efficiency needed to get multiple QTY per drop from resources.",
            "bonusKey": "ProwessMulti",
            "requirements": [
                {
                    "item": "ToiletTree",
                    "quantity": 20,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(110, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 5,
            "name": "STAMP TRAMP",
            "x1": 1,
            "x2": 0,
            "scaling": "addDECAY",
            "description": "Increases the Max Lv of the 'Toilet Paper Postage' Talent to {. You unlock this talent by typing 'More like Poopy Pete' near Pete.",
            "bonusKey": "TPpostage",
            "requirements": [
                {
                    "item": "Bug2",
                    "quantity": 45,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(111, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 6,
            "name": "UNDEVELOPED COSTS",
            "x1": 40,
            "x2": 70,
            "scaling": "decay",
            "description": "Reduces the material costs of all Alchemy Bubbles by {%. They are just bubbles though, how much could they even cost? 10 dollars?",
            "bonusKey": "BubbleCost",
            "requirements": [
                {
                    "item": "Fish3",
                    "quantity": 65,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(112, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 7,
            "name": "DA DAILY DRIP",
            "x1": 30,
            "x2": 100,
            "scaling": "decay",
            "description": "Increases the Max Cap for every liquid by +$. This bonus increases based on the combined Alchemy LV of all your characters!",
            "bonusKey": "LqdCap",
            "requirements": [
                {
                    "item": "CraftMat9",
                    "quantity": 125,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 8,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(113, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 8,
            "name": "GRIND TIME",
            "x1": 9.7,
            "x2": 0.3,
            "scaling": "bigBase",
            "description": "+{% Class EXP. The go-to active bubble for anyone who wants to reach max level faster and finally start playing the game!",
            "bonusKey": "expACTIVE",
            "requirements": [
                {
                    "item": "1",
                    "quantity": 50,
                    "kind": ComponentKindEnum.Liquid
                },
                {
                    "item": "2",
                    "quantity": 25,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(114, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 9,
            "name": "LAAARRRRYYYY",
            "x1": 120,
            "x2": 100,
            "scaling": "decay",
            "description": "Every time you upgrade an Alchemy bubble, there's a {% chance it'll upgrade 2 times, for no extra cost! Two fer one, getter dun!",
            "bonusKey": "DoubleBubbleUpg",
            "requirements": [
                {
                    "item": "Dementia",
                    "quantity": 50,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(115, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 10,
            "name": "COGS FOR HANDS",
            "x1": 4,
            "x2": 0,
            "scaling": "addDECAY",
            "description": "+{% Cog Production speed. Cogs are great. I really really like cogs. I guess you could say I think they're pretty Coggers...",
            "bonusKey": "CogMakeSpd",
            "requirements": [
                {
                    "item": "SnowA2",
                    "quantity": 50,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(116, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 11,
            "name": "SAMPLE IT",
            "x1": 12,
            "x2": 40,
            "scaling": "decay",
            "description": "+{% Sample Size when taking samples for the 3d printer. Finally, your statisitcal analysis will be accurate!",
            "bonusKey": "SampleSize",
            "requirements": [
                {
                    "item": "Soul2",
                    "quantity": 15,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(117, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 12,
            "name": "BIG GAME HUNTER",
            "x1": 60,
            "x2": 30,
            "scaling": "decay",
            "description": "Killing a Giant Monster has a {% chance to not decrease the Giant Mob Spawn Odds, which reset at the end of each week.",
            "bonusKey": "GiantsACTIVE",
            "requirements": [
                {
                    "item": "Critter3",
                    "quantity": 40,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(118, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 13,
            "name": "IGNORE OVERDUES",
            "x1": 100,
            "x2": 60,
            "scaling": "decay",
            "description": "+{% Book Checkout speed, all thanks to this one little bubble that librarians do NOT want you to know about!",
            "bonusKey": "booksSpeed",
            "requirements": [
                {
                    "item": "Tree7",
                    "quantity": 120,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(119, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 14,
            "name": "YELLOW BARGAIN",
            "x1": 40,
            "x2": 12,
            "scaling": "decay",
            "description": "The material costs of ALL yellow bubbles are {% lower.",
            "bonusKey": "BubbleCostYe",
            "requirements": [
                {
                    "item": "Critter6",
                    "quantity": 250,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(120, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 15,
            "name": "MR MASSACRE",
            "x1": 90,
            "x2": 50,
            "scaling": "decay",
            "description": "+{% Multikill per damage tier. Remember, damage tier is shown by the Purple Bar in AFK info, and multikill is bigtime for resources",
            "bonusKey": "MKtierACTIVE",
            "requirements": [
                {
                    "item": "Refinery3",
                    "quantity": 8,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(121, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 16,
            "name": "EGG INK",
            "x1": 40,
            "x2": 40,
            "scaling": "decay",
            "description": "+{% faster Egg Incubation Time in the Mob Nest. This will be an absolutely VITAL upgrade once you unlock mob egg rarity!",
            "bonusKey": "EggInc",
            "requirements": [
                {
                    "item": "0",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                },
                {
                    "item": "3",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(122, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 17,
            "name": "DIAMOND CHEF",
            "x1": 0.3,
            "x2": 13,
            "scaling": "decayMulti",
            "description": "{x faster Meal and Fire Kitchen Speeds for every Meal at Lv 11+. This is when the meal plate becomes Diamond Blue, just so you know!",
            "bonusKey": "MealSpdz",
            "requirements": [
                {
                    "item": "6",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                },
                {
                    "item": "3",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(123, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 18,
            "name": "CARD CHAMP",
            "x1": 100,
            "x2": 40,
            "scaling": "decay",
            "description": "+{% Card Drop Chance for all card types, even Party Dungeon cards!",
            "bonusKey": "CardDropz",
            "requirements": [
                {
                    "item": "9",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Spice
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(124, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 19,
            "name": "PETTING THE RIFT",
            "x1": 15,
            "x2": 50,
            "scaling": "decay",
            "description": "+{% Shiny Mob Chance for every new Rift level you reach. Go find the Rift Ripper, above the Octodars in World 4.",
            "bonusKey": "NewPetRift",
            "requirements": [
                {
                    "item": "Critter10",
                    "quantity": 100,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(125, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 20,
            "name": "BOATY BUBBLE",
            "x1": 135,
            "x2": 70,
            "scaling": "decay",
            "description": "+{% Sailing Speed for all boats",
            "bonusKey": "Y1",
            "requirements": [
                {
                    "item": "Bits",
                    "quantity": 5000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(126, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 21,
            "name": "BIG P",
            "x1": 0.5,
            "x2": 60,
            "scaling": "decayMulti",
            "description": "{x higher bonus than displayed from the Minor Link bonus of the deity you're linked to in Divinity. AKA bigger god passive!",
            "bonusKey": "Y2ACTIVE",
            "requirements": [
                {
                    "item": "1",
                    "quantity": 50,
                    "kind": ComponentKindEnum.SailTreasure
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(127, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 22,
            "name": "BIT BY BIT",
            "x1": 50,
            "x2": 70,
            "scaling": "decay",
            "description": "+{% more bits earned in gaming per plant found, as shown in the Log Book found in the top right of the gaming garden!",
            "bonusKey": "Y3",
            "requirements": [
                {
                    "item": "Tree10",
                    "quantity": 200,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(128, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 23,
            "name": "GIFTS ABOUND",
            "x1": 40,
            "x2": 60,
            "scaling": "decay",
            "description": "+{% chance to not use up Divinity points when offering a gift!",
            "bonusKey": "Y4",
            "requirements": [
                {
                    "item": "Bug10",
                    "quantity": 200,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(129, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 24,
            "name": "ATOM SPLIT",
            "x1": 14,
            "x2": 40,
            "scaling": "decay",
            "description": "+{% lower particle cost for upgrading all atoms",
            "bonusKey": "Y5",
            "requirements": [
                {
                    "item": "LavaC2",
                    "quantity": 250,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(130, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 25,
            "name": "CROPIUS MAPPER",
            "x1": 5,
            "x2": 70,
            "scaling": "decay",
            "description": "+{% Crop Evolution chance for EVERY map you unlock in world 6, across all characters! Total bonus: $",
            "bonusKey": "Y6",
            "requirements": [
                {
                    "item": "SpiA5",
                    "quantity": 1000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(131, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 26,
            "name": "ESSENCE BOOST",
            "x1": 50,
            "x2": 60,
            "scaling": "decay",
            "description": "+{% Yellow Essence Gain. This bonus doesn't increase based on anything!",
            "bonusKey": "Y7",
            "requirements": [
                {
                    "item": "Bug12",
                    "quantity": 1500,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(132, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 27,
            "name": "HINGE BUSTER",
            "x1": 100,
            "x2": 70,
            "scaling": "decay",
            "description": "Your ninja twins do +{% more damage to doors! Knock knock, let 'em in, let 'em in!",
            "bonusKey": "Y8",
            "requirements": [
                {
                    "item": "30",
                    "quantity": 120,
                    "kind": ComponentKindEnum.Crop
                },
                {
                    "item": "4",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(133, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 28,
            "name": "NINJA LOOTER",
            "x1": 0.3,
            "x2": 60,
            "scaling": "decayMulti",
            "description": "{x Item Find chance for your ninja twin while sneaking!",
            "bonusKey": "Y9ACTIVE",
            "requirements": [
                {
                    "item": "3",
                    "quantity": 1200,
                    "kind": ComponentKindEnum.Summon
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(134, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 29,
            "name": "LO COST MO JADE",
            "x1": 99,
            "x2": 40,
            "scaling": "decay",
            "description": "The Jade Cost of 'Currency Conduit' scales {% slower, making it cheaper, allowing you to buy it more and get more JADE!",
            "bonusKey": "Y10",
            "requirements": [
                {
                    "item": "SpiD1",
                    "quantity": 2500,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(135, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 30,
            "name": "FASTER NRG",
            "x1": 20,
            "x2": 100,
            "scaling": "decay",
            "description": "+{% faster Stamina Regeneration for Spelunking. Delve fast, delve often.",
            "bonusKey": "Y11",
            "requirements": [
                {
                    "item": "Tree14",
                    "quantity": 1000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 7,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(136, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 31,
            "name": "KATTLE DA GOAT",
            "x1": 40,
            "x2": 300,
            "scaling": "decay",
            "description": "Kattlekruk, who took literally 2.5yrs after being released to let you have his bonus, now gives +{% more Bubble LVs per day.",
            "bonusKey": "Y12",
            "requirements": [
                {
                    "item": "W7item1",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 8,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(137, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 32,
            "name": "CODFREY RULZ OK",
            "x1": 5,
            "x2": 500,
            "scaling": "decay",
            "description": "+{% higher Gallery Bonus Multi. This boosts the bonuses from both Trophies and Nametags, incase you didn't know.",
            "bonusKey": "Y13",
            "requirements": [
                {
                    "item": "W7item2",
                    "quantity": 20,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 9,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(138, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 33,
            "name": "BUBBLE",
            "x1": 99,
            "x2": 40,
            "scaling": "decay",
            "description": "It's just a normal bubble. It doesn't have a bonus yet, it just floats and is round.",
            "bonusKey": "Y14",
            "requirements": [
                {
                    "item": "FillerMaterial",
                    "quantity": 2500,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(139, <BubbleModel>{
            "cauldron": "Kazam Cauldron",
            "index": 34,
            "name": "BUBBLE",
            "x1": 99,
            "x2": 40,
            "scaling": "decay",
            "description": "It's just a normal bubble. It doesn't have a bonus yet, it just floats and is round.",
            "bonusKey": "Y15",
            "requirements": [
                {
                    "item": "FillerMaterial",
                    "quantity": 2500,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(140, <BubbleModel>{
            "cauldron": "Vials",
            "index": 0,
            "name": "COPPER CORONA",
            "x1": 3,
            "x2": 0,
            "scaling": "add",
            "description": "Orange bubble cauldron brew speed is increased by +{%",
            "bonusKey": "OrangeBrew",
            "requirements": [
                {
                    "item": "Copper",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(141, <BubbleModel>{
            "cauldron": "Vials",
            "index": 1,
            "name": "SIPPY SPLINTERS",
            "x1": 3,
            "x2": 0,
            "scaling": "add",
            "description": "Green bubble cauldron brew speed is increased by +{%",
            "bonusKey": "GreenBrew",
            "requirements": [
                {
                    "item": "OakTree",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(142, <BubbleModel>{
            "cauldron": "Vials",
            "index": 2,
            "name": "MUSHROOM SOUP",
            "x1": 3,
            "x2": 0,
            "scaling": "add",
            "description": "Yellow cauldron brew speed is increased by +{%",
            "bonusKey": "YellowBrew",
            "requirements": [
                {
                    "item": "Grasslands1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(143, <BubbleModel>{
            "cauldron": "Vials",
            "index": 3,
            "name": "SPOOL SPRITE",
            "x1": 3,
            "x2": 0,
            "scaling": "add",
            "description": "Purple cauldron brew speed is increased by +{%",
            "bonusKey": "PurpleBrew",
            "requirements": [
                {
                    "item": "CraftMat1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(144, <BubbleModel>{
            "cauldron": "Vials",
            "index": 4,
            "name": "BARIUM MIXTURE",
            "x1": 3,
            "x2": 0,
            "scaling": "add",
            "description": "+{ Water Droplet max capacity. Thats the 1st liquid type in Alchemy, btw.",
            "bonusKey": "Liquid1Cap",
            "requirements": [
                {
                    "item": "CopperBar",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(145, <BubbleModel>{
            "cauldron": "Vials",
            "index": 5,
            "name": "DIETER DRINK",
            "x1": 1,
            "x2": 0,
            "scaling": "add",
            "description": "Monsters drop +{% more money.",
            "bonusKey": "MonsterCash",
            "requirements": [
                {
                    "item": "Grasslands3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(146, <BubbleModel>{
            "cauldron": "Vials",
            "index": 6,
            "name": "SKINNY 0 CAL",
            "x1": 2.5,
            "x2": 0,
            "scaling": "add",
            "description": "+{% chance to get double points when depositing statues. So like... if you deposit one statue, it might count as one! Or two.",
            "bonusKey": "StatueDouble",
            "requirements": [
                {
                    "item": "Jungle2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(147, <BubbleModel>{
            "cauldron": "Vials",
            "index": 7,
            "name": "THUMB POW",
            "x1": 1,
            "x2": 0,
            "scaling": "add",
            "description": "When converting Skill EXP into Class EXP using the 'EXP CONVERTER' star talent, you'll get {% more Class EXP than you usually do.",
            "bonusKey": "ClassEXPconvert",
            "requirements": [
                {
                    "item": "CraftMat5",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(148, <BubbleModel>{
            "cauldron": "Vials",
            "index": 8,
            "name": "JUNGLE JUICE",
            "x1": 1,
            "x2": 0,
            "scaling": "add",
            "description": "+{% liquid regen rate for all liquid cauldrons. Yes, even the secret one!",
            "bonusKey": "LiquidRegen",
            "requirements": [
                {
                    "item": "JungleTree",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(149, <BubbleModel>{
            "cauldron": "Vials",
            "index": 9,
            "name": "BARLEY BREW",
            "x1": 1,
            "x2": 0,
            "scaling": "add",
            "description": "Alchemy bubble upgrade costs are {% lower for all bubbles! Even the giraffe bubbles that look strangely like elephants!",
            "bonusKey": "AlchBubbleCost",
            "requirements": [
                {
                    "item": "IronBar",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(150, <BubbleModel>{
            "cauldron": "Vials",
            "index": 10,
            "name": "ANEARFUL",
            "x1": 2,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Card drop rate. Even works offline, just like it always has! What do you mean this used to say something different...?",
            "bonusKey": "CardDrop",
            "requirements": [
                {
                    "item": "Forest1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(151, <BubbleModel>{
            "cauldron": "Vials",
            "index": 11,
            "name": "TEA WITH PEA",
            "x1": 3,
            "x2": 0,
            "scaling": "add",
            "description": "+{ Liquid Nitrogen max capacity. Thats the 2nd liquid type in Alchemy, btw.",
            "bonusKey": "Liquid2Cap",
            "requirements": [
                {
                    "item": "ToiletTree",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(152, <BubbleModel>{
            "cauldron": "Vials",
            "index": 12,
            "name": "GOLD GUZZLE",
            "x1": 1,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Shop sell price.",
            "bonusKey": "ShopSell",
            "requirements": [
                {
                    "item": "Gold",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(153, <BubbleModel>{
            "cauldron": "Vials",
            "index": 13,
            "name": "RAMIFICOCTION",
            "x1": 1,
            "x2": 0,
            "scaling": "add",
            "description": "+{ Talent Points for Tab 1. Shout out to that 1 person who'll make it this far without knowing what talents are, you're my hero!",
            "bonusKey": "Tab1Pts",
            "requirements": [
                {
                    "item": "Forest3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(154, <BubbleModel>{
            "cauldron": "Vials",
            "index": 14,
            "name": "SEAWATER",
            "x1": 1,
            "x2": 0,
            "scaling": "add",
            "description": "+{% chance for 1 kill to count for 2 when trying to open new portals, but only while actively playing. One, two, buckle my shoe.",
            "bonusKey": "MultiKillPlay",
            "requirements": [
                {
                    "item": "Fish1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(155, <BubbleModel>{
            "cauldron": "Vials",
            "index": 15,
            "name": "TAIL TIME",
            "x1": 0.5,
            "x2": 0,
            "scaling": "add",
            "description": "+{ Weapon Power. This is gonna be OP in later worlds I can already tell.",
            "bonusKey": "WeaponPOW",
            "requirements": [
                {
                    "item": "Sewers2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(156, <BubbleModel>{
            "cauldron": "Vials",
            "index": 16,
            "name": "FLY IN MY DRINK",
            "x1": 3,
            "x2": 0,
            "scaling": "add",
            "description": "Eww go get me another one, I can't drink this! ...what, why are you looking at me like that? OH right, uh, this gives +{ base Accuracy.",
            "bonusKey": "baseACC",
            "requirements": [
                {
                    "item": "Bug1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(157, <BubbleModel>{
            "cauldron": "Vials",
            "index": 17,
            "name": "MIMICRAUGHT",
            "x1": 1,
            "x2": 0,
            "scaling": "add",
            "description": "+{% EXP from monsters. Sorry, I know this is a lame bonus. Send me an email if you want me change it to +{% NPC dialogue talking speed.",
            "bonusKey": "MonsterEXP",
            "requirements": [
                {
                    "item": "DesertA2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(158, <BubbleModel>{
            "cauldron": "Vials",
            "index": 18,
            "name": "BLUE FLAV",
            "x1": 30,
            "x2": 7,
            "scaling": "decay",
            "description": "-{% material cost for stamps. You know how it's hard to increase stamps max levels? Well this kinda makes that a bit less factual!",
            "bonusKey": "MatCostStamp",
            "requirements": [
                {
                    "item": "Plat",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(159, <BubbleModel>{
            "cauldron": "Vials",
            "index": 19,
            "name": "SLUG SLURP",
            "x1": 2,
            "x2": 0,
            "scaling": "add",
            "description": "+{ Post Office Box Points for every character, and easily the best bonus in the game. A box will never abandon you!",
            "bonusKey": "BoxPoints",
            "requirements": [
                {
                    "item": "Fish2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(160, <BubbleModel>{
            "cauldron": "Vials",
            "index": 20,
            "name": "PICKLE JAR",
            "x1": 50,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Nothing. Absolutely nothing, now and forever. It's a darn pickle, what were you expecting?",
            "bonusKey": "Nothing",
            "requirements": [
                {
                    "item": "BobJoePickle",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(161, <BubbleModel>{
            "cauldron": "Vials",
            "index": 21,
            "name": "FUR REFRESHER",
            "x1": 2,
            "x2": 0,
            "scaling": "add",
            "description": "+{% higher Shiny Critter chance. This is a multiplier, so +1% from this vial means 1.01x, so 5% shiny chance would go to 5.05%.",
            "bonusKey": "Shiny1",
            "requirements": [
                {
                    "item": "SnowA1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(162, <BubbleModel>{
            "cauldron": "Vials",
            "index": 22,
            "name": "SIPPY SOUL",
            "x1": 1,
            "x2": 0,
            "scaling": "add",
            "description": "+{ Talent Points for Tab 2.",
            "bonusKey": "Tab2Pts",
            "requirements": [
                {
                    "item": "Soul1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(163, <BubbleModel>{
            "cauldron": "Vials",
            "index": 23,
            "name": "CRAB JUICE",
            "x1": 4,
            "x2": 0,
            "scaling": "add",
            "description": "+{ Starting points in Worship Tower Defence. Of course, a true balloon monkey wouldn't accept handouts like this.",
            "bonusKey": "TDpts",
            "requirements": [
                {
                    "item": "Critter2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(164, <BubbleModel>{
            "cauldron": "Vials",
            "index": 24,
            "name": "VOID VIAL",
            "x1": 1,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Mining Efficiency.",
            "bonusKey": "MinEff",
            "requirements": [
                {
                    "item": "Void",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(165, <BubbleModel>{
            "cauldron": "Vials",
            "index": 25,
            "name": "RED MALT",
            "x1": 1,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Refinery Cycle Speed. I just want to see you squirm a bit more as you decide where to spend your precious salts hahahaha!!",
            "bonusKey": "RefSpd",
            "requirements": [
                {
                    "item": "Refinery1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(166, <BubbleModel>{
            "cauldron": "Vials",
            "index": 26,
            "name": "EW GROSS GROSS",
            "x1": 1,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Catching Efficiency.",
            "bonusKey": "CatchEff",
            "requirements": [
                {
                    "item": "Bug5",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(167, <BubbleModel>{
            "cauldron": "Vials",
            "index": 27,
            "name": "THE SPANISH SAHARA",
            "x1": 1,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Choppin Efficiency.",
            "bonusKey": "ChopEff",
            "requirements": [
                {
                    "item": "SaharanFoal",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(168, <BubbleModel>{
            "cauldron": "Vials",
            "index": 28,
            "name": "POISON TINCTURE",
            "x1": 3,
            "x2": 0,
            "scaling": "add",
            "description": "Eagle Eye Trap-O-Vision gives +{% more critters.",
            "bonusKey": "TrapOvision",
            "requirements": [
                {
                    "item": "Critter1A",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(169, <BubbleModel>{
            "cauldron": "Vials",
            "index": 29,
            "name": "ETRUSCAN LAGER",
            "x1": 1,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Fishing Efficiency.",
            "bonusKey": "FishEff",
            "requirements": [
                {
                    "item": "SnowB2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(170, <BubbleModel>{
            "cauldron": "Vials",
            "index": 30,
            "name": "CHONKER CHUG",
            "x1": 1,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Talent Book Library checkout speed.",
            "bonusKey": "TalBookSpd",
            "requirements": [
                {
                    "item": "Soul2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(171, <BubbleModel>{
            "cauldron": "Vials",
            "index": 31,
            "name": "BUBONIC BURP",
            "x1": 1,
            "x2": 0,
            "scaling": "add",
            "description": "+{ Cog Inventory spaces. DONT PANIC!!! I KNOW ITS ALARMING THAT A VIAL FINALLY GIVES A USEFUL BONUS, BUT STAY CALM!",
            "bonusKey": "CogInv",
            "requirements": [
                {
                    "item": "Critter4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(172, <BubbleModel>{
            "cauldron": "Vials",
            "index": 32,
            "name": "VISIBLE INK",
            "x1": 1,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Construction Exp gain.",
            "bonusKey": "ConsExp",
            "requirements": [
                {
                    "item": "SnowB3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(173, <BubbleModel>{
            "cauldron": "Vials",
            "index": 33,
            "name": "ORANGE MALT",
            "x1": 5,
            "x2": 0,
            "scaling": "add",
            "description": "+{% higher Shiny Critter chance. This stacks with the shiny chance from the Fur Refresher vial. You see, they have the same shaped vial.",
            "bonusKey": "Shiny2",
            "requirements": [
                {
                    "item": "Refinery2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(174, <BubbleModel>{
            "cauldron": "Vials",
            "index": 34,
            "name": "SNOW SLURRY",
            "x1": 0.5,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Printer sample size. My my there are a lot of these 'sample size' bonuses in the game... too many...",
            "bonusKey": "SampleSize",
            "requirements": [
                {
                    "item": "SnowB5",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(175, <BubbleModel>{
            "cauldron": "Vials",
            "index": 35,
            "name": "SLOWERGY DRINK",
            "x1": 1,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Base Multikill per Multikill Tier for all worlds. Stack them skulls!",
            "bonusKey": "Overkill",
            "requirements": [
                {
                    "item": "Soul4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(176, <BubbleModel>{
            "cauldron": "Vials",
            "index": 36,
            "name": "SIPPY CUP",
            "x1": 1,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Cog production speed.",
            "bonusKey": "CogSpd",
            "requirements": [
                {
                    "item": "SnowC1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(177, <BubbleModel>{
            "cauldron": "Vials",
            "index": 37,
            "name": "BUNNY BREW",
            "x1": 1,
            "x2": 0,
            "scaling": "add",
            "description": "+{ Talent Points for Tab 3.",
            "bonusKey": "Tab3Pts",
            "requirements": [
                {
                    "item": "Critter7",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(178, <BubbleModel>{
            "cauldron": "Vials",
            "index": 38,
            "name": "40-40 PURITY",
            "x1": 1,
            "x2": 0,
            "scaling": "add",
            "description": "+{ Trench Seawater max capacity. Thats the 3rd liquid type in Alchemy, btw.",
            "bonusKey": "Liquid3Cap",
            "requirements": [
                {
                    "item": "SnowC4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(179, <BubbleModel>{
            "cauldron": "Vials",
            "index": 39,
            "name": "SHAVED ICE",
            "x1": 1,
            "x2": 0,
            "scaling": "add",
            "description": "+{% base Giant Monster spawn rate.",
            "bonusKey": "GiantMob",
            "requirements": [
                {
                    "item": "Refinery5",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(180, <BubbleModel>{
            "cauldron": "Vials",
            "index": 40,
            "name": "GOOSEY GLUG",
            "x1": 1,
            "x2": 0,
            "scaling": "add",
            "description": "+{ base critter per trap. This is a sHONKingly good bonus, the aren't many others of its kind!",
            "bonusKey": "CritterBASED",
            "requirements": [
                {
                    "item": "Critter9",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(181, <BubbleModel>{
            "cauldron": "Vials",
            "index": 41,
            "name": "BALL PICKLE JAR",
            "x1": 25,
            "x2": 0,
            "scaling": "add",
            "description": "+{% arcade ball gain rate, and those are balls blessed by Balljoepickle himself, so you know they're extra lucky!",
            "bonusKey": "arcadeBALLZ",
            "requirements": [
                {
                    "item": "BallJoePickle",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(182, <BubbleModel>{
            "cauldron": "Vials",
            "index": 42,
            "name": "CAPACHINO",
            "x1": 4,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Breeding EXP gain",
            "bonusKey": "BreedXP",
            "requirements": [
                {
                    "item": "GalaxyA1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(183, <BubbleModel>{
            "cauldron": "Vials",
            "index": 43,
            "name": "DONUT DRINK",
            "x1": 5,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Chance to breed a new pet. Multiplicative, so +5% here would change a 1 in 100 to 1 in 95 chance.",
            "bonusKey": "NewPet",
            "requirements": [
                {
                    "item": "GalaxyA3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(184, <BubbleModel>{
            "cauldron": "Vials",
            "index": 44,
            "name": "LONG ISLAND TEA",
            "x1": 6,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Meal Cooking Speed",
            "bonusKey": "MealCook",
            "requirements": [
                {
                    "item": "Fish6",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(185, <BubbleModel>{
            "cauldron": "Vials",
            "index": 45,
            "name": "SPOOK PINT",
            "x1": 5,
            "x2": 0,
            "scaling": "add",
            "description": "+{% New Recipe Cooking Speed",
            "bonusKey": "RecCook",
            "requirements": [
                {
                    "item": "Soul5",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(186, <BubbleModel>{
            "cauldron": "Vials",
            "index": 46,
            "name": "CALCIUM CARBONATE",
            "x1": 11,
            "x2": 0,
            "scaling": "add",
            "description": "+{ Starting Worship Pts.",
            "bonusKey": "TDpts",
            "requirements": [
                {
                    "item": "GalaxyB3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(187, <BubbleModel>{
            "cauldron": "Vials",
            "index": 47,
            "name": "BLOAT DRAFT",
            "x1": 3,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Lab EXP gain. Strange, you'd think someone dumb enough to drink a bloated blobfish drink wouldn't get bonus lab exp at all...",
            "bonusKey": "LabXP",
            "requirements": [
                {
                    "item": "Critter10",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(188, <BubbleModel>{
            "cauldron": "Vials",
            "index": 48,
            "name": "CHOCO MILKSHAKE",
            "x1": 50,
            "x2": 7,
            "scaling": "decay",
            "description": "-{% Kitchen Upgrading Cost.",
            "bonusKey": "Kcosts",
            "requirements": [
                {
                    "item": "GalaxyB4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(189, <BubbleModel>{
            "cauldron": "Vials",
            "index": 49,
            "name": "PEARL SELTZER",
            "x1": 0.5,
            "x2": 0,
            "scaling": "add",
            "description": "+{% All Stats. If you don't know what all stats means by now, you've prolly got bigger problems than not knowing what all stats means.",
            "bonusKey": "AllStatPCT",
            "requirements": [
                {
                    "item": "GalaxyC1b",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(190, <BubbleModel>{
            "cauldron": "Vials",
            "index": 50,
            "name": "KRAKENADE",
            "x1": 1,
            "x2": 0,
            "scaling": "add",
            "description": "+{ Weapon Power. Unleash the kraken...",
            "bonusKey": "WeaponPOW",
            "requirements": [
                {
                    "item": "Fish8",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(191, <BubbleModel>{
            "cauldron": "Vials",
            "index": 51,
            "name": "ELECTROLYTE",
            "x1": 2,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Mob Team Damage",
            "bonusKey": "PetDmg",
            "requirements": [
                {
                    "item": "GalaxyC4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(192, <BubbleModel>{
            "cauldron": "Vials",
            "index": 52,
            "name": "ASH AGUA",
            "x1": 2,
            "x2": 0,
            "scaling": "add",
            "description": "+{ Talent Points for Tab 4",
            "bonusKey": "Tab4Pts",
            "requirements": [
                {
                    "item": "LavaA1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(193, <BubbleModel>{
            "cauldron": "Vials",
            "index": 53,
            "name": "MAPLE SYRUP",
            "x1": 2,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Divinity EXP. Maple syrup helps you keep calm and meditate with the divine... No wonder those Canadians are so nice!",
            "bonusKey": "DivXP",
            "requirements": [
                {
                    "item": "Tree9",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(194, <BubbleModel>{
            "cauldron": "Vials",
            "index": 54,
            "name": "HAMPTER DRIPPY",
            "x1": 2,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Sailing EXP gain. Doesn't help level up captains, only yourself. So yea, I'm basically saying you're a crappy captain lol",
            "bonusKey": "SailXP",
            "requirements": [
                {
                    "item": "LavaA5b",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(195, <BubbleModel>{
            "cauldron": "Vials",
            "index": 55,
            "name": "DREADNOG",
            "x1": 2,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Cooking Speed for meals. No, MEALS, not meel, dont cook him!! Stop!! STOP!!!!",
            "bonusKey": "MealCook",
            "requirements": [
                {
                    "item": "DreadloBar",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(196, <BubbleModel>{
            "cauldron": "Vials",
            "index": 56,
            "name": "DUSTED DRINK",
            "x1": 2,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Gaming EXP. Cool.",
            "bonusKey": "GameXP",
            "requirements": [
                {
                    "item": "Bug10",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(197, <BubbleModel>{
            "cauldron": "Vials",
            "index": 57,
            "name": "OJ JOOCE",
            "x1": 2,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Sailing Speed. If only there was a way to also lower the minimum sailing time... I'm sure you'll find it eventually...",
            "bonusKey": "SailSpd",
            "requirements": [
                {
                    "item": "LavaB3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(198, <BubbleModel>{
            "cauldron": "Vials",
            "index": 58,
            "name": "OOZIE OOBLEK",
            "x1": 2,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Bits gained in Gaming. Cool.",
            "bonusKey": "GameBits",
            "requirements": [
                {
                    "item": "Soul6",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(199, <BubbleModel>{
            "cauldron": "Vials",
            "index": 59,
            "name": "VENISON MALT",
            "x1": 2,
            "x2": 0,
            "scaling": "add",
            "description": "-{% material cost for stamps. Have at it endgamers!",
            "bonusKey": "MatCostStamp",
            "requirements": [
                {
                    "item": "LavaC2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(200, <BubbleModel>{
            "cauldron": "Vials",
            "index": 60,
            "name": "MARBLE MOCHA",
            "x1": 5,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Faster Equinox Bar Fill Rate",
            "bonusKey": "EqBar",
            "requirements": [
                {
                    "item": "Marble",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(201, <BubbleModel>{
            "cauldron": "Vials",
            "index": 61,
            "name": "WILLOW SIPPY",
            "x1": 4,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Faster Sigil Charge Rate",
            "bonusKey": "SigSpd",
            "requirements": [
                {
                    "item": "Tree11",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(202, <BubbleModel>{
            "cauldron": "Vials",
            "index": 62,
            "name": "SHINYFIN STEW",
            "x1": 7,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Construction Build Rate, so you can hit all those boosted max levels you keep unlocking",
            "bonusKey": "Contspd",
            "requirements": [
                {
                    "item": "Fish13",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(203, <BubbleModel>{
            "cauldron": "Vials",
            "index": 63,
            "name": "DREAMY DRINK",
            "x1": 3.5,
            "x2": 0,
            "scaling": "add",
            "description": "Shrines charge +{% faster, so this way they charge faster, compared to like if bonus this wasn't oven you of out hot eat the food.",
            "bonusKey": "ShrineSpd",
            "requirements": [
                {
                    "item": "Bug11",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(204, <BubbleModel>{
            "cauldron": "Vials",
            "index": 64,
            "name": "RICECAKORADE",
            "x1": 2,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Farming Speed, so the plants grow faster. Makes sense, plants do get energy from the dumbest things...",
            "bonusKey": "6FarmSpd",
            "requirements": [
                {
                    "item": "SpiA2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(205, <BubbleModel>{
            "cauldron": "Vials",
            "index": 65,
            "name": "LADYBUG SERUM",
            "x1": 4,
            "x2": 0,
            "scaling": "add",
            "description": "+{% White Essence gain, and before you make an angry rant, male ladybugs were also used to flavor this vial!",
            "bonusKey": "6WhiteEss",
            "requirements": [
                {
                    "item": "Bug12",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(206, <BubbleModel>{
            "cauldron": "Vials",
            "index": 66,
            "name": "FLAVORGIL",
            "x1": 7,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Farming Crop Evolution chance. I guess like, the fishbits mutate with the crops? Idk I'm not a planterman.",
            "bonusKey": "6FarmEvo",
            "requirements": [
                {
                    "item": "Fish12",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(207, <BubbleModel>{
            "cauldron": "Vials",
            "index": 67,
            "name": "GREENLEAF TEA",
            "x1": 1.5,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Ninja Untying rate. I wonder if bomb diffusers drink tea before going to work?",
            "bonusKey": "6Untie",
            "requirements": [
                {
                    "item": "SpiB1",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(208, <BubbleModel>{
            "cauldron": "Vials",
            "index": 68,
            "name": "FIREFLY GROG",
            "x1": 5,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Cooking Speed, but multiplicative so it stacks big time with the other 892,314 cooking bonuses you have!",
            "bonusKey": "6CookSpd",
            "requirements": [
                {
                    "item": "Bug13",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(209, <BubbleModel>{
            "cauldron": "Vials",
            "index": 69,
            "name": "DABAR SPECIAL",
            "x1": 4,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Total Skill efficiency, but not multiplicative so that it drowns in the sea of bonuses you already have.",
            "bonusKey": "6SkillEff",
            "requirements": [
                {
                    "item": "GodshardBar",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(210, <BubbleModel>{
            "cauldron": "Vials",
            "index": 70,
            "name": "REFRESHMENT",
            "x1": 2,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Sneaking EXP gain. Something about it makes you feel light on your feet, as if u just wanna fly...",
            "bonusKey": "6SneakEXP",
            "requirements": [
                {
                    "item": "Soul7",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(211, <BubbleModel>{
            "cauldron": "Vials",
            "index": 71,
            "name": "GIBBED DRINK",
            "x1": 3.5,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Summoning EXP gain. No, the horn doesn't contribute to the flavor, just the fleshy bits inside.",
            "bonusKey": "6SummEXP",
            "requirements": [
                {
                    "item": "SpiC2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(212, <BubbleModel>{
            "cauldron": "Vials",
            "index": 72,
            "name": "DED SAP",
            "x1": 3.5,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Farming EXP gain, but dont drink too much since Eucalyptus oil is toxic IRL no joke fr fr search it or just take my word.",
            "bonusKey": "6FarmEXP",
            "requirements": [
                {
                    "item": "Tree13",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(213, <BubbleModel>{
            "cauldron": "Vials",
            "index": 73,
            "name": "ROYALE COLA",
            "x1": 3.5,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Jade Gain in Sneaking. Congratulations btw on trekking through World 6 like that, what a journey!",
            "bonusKey": "6Jade",
            "requirements": [
                {
                    "item": "SpiD3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(214, <BubbleModel>{
            "cauldron": "Vials",
            "index": 74,
            "name": "TURTLE TISANE",
            "x1": 4,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Artifact find chance, Sigil SPD, Cooking SPD, and Construction Build rate. All MULTIPLICATIVE! A very special vial indeed...",
            "bonusKey": "6turtle",
            "requirements": [
                {
                    "item": "Critter11",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(215, <BubbleModel>{
            "cauldron": "Vials",
            "index": 75,
            "name": "CHAPTER CHUG",
            "x1": 1,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Total Damage MULTIPLIER! Yesss multi yeeeesss I know how it is I'm chill with it",
            "bonusKey": "7dmg",
            "requirements": [
                {
                    "item": "Spelunking0",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(216, <BubbleModel>{
            "cauldron": "Vials",
            "index": 76,
            "name": "SIPPY SEAWEED",
            "x1": 0.5,
            "x2": 0,
            "scaling": "add",
            "description": "+{% faster Spelunking Speed... like, for finding chapter pages and leveling up!",
            "bonusKey": "7spelunkspd",
            "requirements": [
                {
                    "item": "Tree14",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(217, <BubbleModel>{
            "cauldron": "Vials",
            "index": 77,
            "name": "WRIGGLE WATER",
            "x1": 1,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Spelunking Amber gain",
            "bonusKey": "7amber",
            "requirements": [
                {
                    "item": "w7A3",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(218, <BubbleModel>{
            "cauldron": "Vials",
            "index": 78,
            "name": "ROCKY BOBA",
            "x1": 10,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Gaming Bits multiplier! Wait, bits? Gaming?? That's not very World 7 of you mister Prehistrium, not very W7 of you at all...",
            "bonusKey": "7bits",
            "requirements": [
                {
                    "item": "Prehistrium",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(219, <BubbleModel>{
            "cauldron": "Vials",
            "index": 79,
            "name": "OCTOSODA",
            "x1": 0.2,
            "x2": 0,
            "scaling": "add",
            "description": "+{% AFK Gains rate for Spelunking",
            "bonusKey": "7skillw7afk",
            "requirements": [
                {
                    "item": "Soul8",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(220, <BubbleModel>{
            "cauldron": "Vials",
            "index": 80,
            "name": "PAPER PINT",
            "x1": 1,
            "x2": 0,
            "scaling": "add",
            "description": "+{% extra Masterclass drops, specifically DB's Bones, WW's Dust, and AC's Tachyons! We love our acronyms don't we!",
            "bonusKey": "7masta",
            "requirements": [
                {
                    "item": "Spelunking2",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(221, <BubbleModel>{
            "cauldron": "Vials",
            "index": 81,
            "name": "SCALE ON ICE",
            "x1": 0.1,
            "x2": 0,
            "scaling": "add",
            "description": "+{% daily Coral for the Coral Reef! I'm a bit of a miserly vial, so you'll be lucky to get even a few percent from me!",
            "bonusKey": "7corale",
            "requirements": [
                {
                    "item": "w7A5",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(222, <BubbleModel>{
            "cauldron": "Vials",
            "index": 82,
            "name": "TRASH DRANK",
            "x1": 2,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Spelunking Efficiency, so you can find more chapter pages and help solve the illiteracy problem that plagues our community!",
            "bonusKey": "7spelunkeff",
            "requirements": [
                {
                    "item": "Bug15",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(223, <BubbleModel>{
            "cauldron": "Vials",
            "index": 83,
            "name": "CRABOMAYSE",
            "x1": 0.5,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Class EXP gain MULTIPLIER! What? No, don't thank Lava, thank ME!!! I'm the one giving you my bonus!",
            "bonusKey": "7classexp",
            "requirements": [
                {
                    "item": "w7A12",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(224, <BubbleModel>{
            "cauldron": "Vials",
            "index": 84,
            "name": "SHIPINABOTTLE",
            "x1": 0.1,
            "x2": 0,
            "scaling": "add",
            "description": "+{% Drop Rate MULTIPLIER! It's golden and pirate themed, of course it gives DR!",
            "bonusKey": "7drMulto",
            "requirements": [
                {
                    "item": "w7B12b",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(225, <BubbleModel>{
            "cauldron": "Vials",
            "index": 85,
            "name": "CANTEEN READ",
            "x1": 0.2,
            "x2": 0,
            "scaling": "add",
            "description": "+{% extra Cooking Mastery EXP gain!",
            "bonusKey": "7cookmastery",
            "requirements": [
                {
                    "item": "Spelunking5",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "4",
                    "quantity": -1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(226, <BubbleModel>{
            "cauldron": "Liquid Shop",
            "index": 0,
            "name": "MEDIOCRE OBOLS",
            "x1": 1,
            "x2": 1,
            "scaling": "0",
            "description": "1 random low-quality Obol. Sure, it'll probably be a crappy bronze Obol, but that's not bad considering youre paying with water!",
            "bonusKey": "1",
            "requirements": [
                {
                    "item": "1",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(227, <BubbleModel>{
            "cauldron": "Liquid Shop",
            "index": 1,
            "name": "WEAK UPG STONE",
            "x1": 1,
            "x2": 1,
            "scaling": "0",
            "description": "`Slaps roof of car` This bad boy can upgrade so many equipm... wait, how'd a car get in here? Gives 1 random low-quality Upgrade Stone.",
            "bonusKey": "1",
            "requirements": [
                {
                    "item": "1",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(228, <BubbleModel>{
            "cauldron": "Liquid Shop",
            "index": 2,
            "name": "DISTILLED WATER",
            "x1": 1,
            "x2": 1,
            "scaling": "0",
            "description": "This distilled water was double-purified by running it through thousands of diamonds! So yea, it's just regular water, but more expensive.",
            "bonusKey": "1",
            "requirements": [
                {
                    "item": "1",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(229, <BubbleModel>{
            "cauldron": "Liquid Shop",
            "index": 3,
            "name": "ONE MEASLY GEM",
            "x1": 1,
            "x2": 1,
            "scaling": "0",
            "description": "1 Gem. Perfect for buying things in the Gem Shop! Sponsored by LavaFlame2's Gem Shop!'",
            "bonusKey": "1",
            "requirements": [
                {
                    "item": "1",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(230, <BubbleModel>{
            "cauldron": "Liquid Shop",
            "index": 4,
            "name": "STAR BOOK",
            "x1": 1,
            "x2": 1,
            "scaling": "0",
            "description": "Gives you a Star-Book! It's always the same one, but it comes with a random Max Lv, so keep buying it until you get one with a 100 Lv Max!",
            "bonusKey": "1",
            "requirements": [
                {
                    "item": "1",
                    "quantity": 50,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(231, <BubbleModel>{
            "cauldron": "Liquid Shop",
            "index": 5,
            "name": "EXP BALLOON",
            "x1": 1,
            "x2": 1,
            "scaling": "0",
            "description": "A small exp balloon. They give you exp in whatever skill you're currently training! Using them in town will give EXP in the town skill!",
            "bonusKey": "1",
            "requirements": [
                {
                    "item": "1",
                    "quantity": 15,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(232, <BubbleModel>{
            "cauldron": "Liquid Shop",
            "index": 6,
            "name": "SMALL DONATION",
            "x1": 1,
            "x2": 0,
            "scaling": "1",
            "description": "Your donation helps starving orphan monsters. They asked for food, but beggars can't be choosers! You wont get anything for doing this.",
            "bonusKey": "0",
            "requirements": [
                {
                    "item": "1",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(233, <BubbleModel>{
            "cauldron": "Liquid Shop",
            "index": 7,
            "name": "DECENT OBOLS",
            "x1": 1,
            "x2": 1,
            "scaling": "0",
            "description": "1 random low-quality Obol, except this time the 'low' was rated by someone with higher standards, so it's more like medium quality!",
            "bonusKey": "1",
            "requirements": [
                {
                    "item": "1",
                    "quantity": 20,
                    "kind": ComponentKindEnum.Liquid
                },
                {
                    "item": "2",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(234, <BubbleModel>{
            "cauldron": "Liquid Shop",
            "index": 8,
            "name": "TALENT POINT",
            "x1": 1,
            "x2": 1,
            "scaling": "1",
            "description": "Gives a redeemable talent point for the 2nd Talent Tab. Applies to all characters. Also, this item's cost will never reset, never ever ever!",
            "bonusKey": "0",
            "requirements": [
                {
                    "item": "1",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                },
                {
                    "item": "2",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(235, <BubbleModel>{
            "cauldron": "Liquid Shop",
            "index": 9,
            "name": "GRAND OBOLS",
            "x1": 1,
            "x2": 1,
            "scaling": "0",
            "description": "1 random Obol. It could be a super rare gold obol, but it's most likely gonna be a bronze obol.",
            "bonusKey": "1",
            "requirements": [
                {
                    "item": "2",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                },
                {
                    "item": "3",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(236, <BubbleModel>{
            "cauldron": "Liquid Shop",
            "index": 10,
            "name": "BARGAIN TAG",
            "x1": 1,
            "x2": 1,
            "scaling": "0",
            "description": "Lowers the cost of the next bubble you upgrade by 25%! Can stack multiple times, but max is 90% off.",
            "bonusKey": "1",
            "requirements": [
                {
                    "item": "2",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Liquid
                },
                {
                    "item": "3",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(237, <BubbleModel>{
            "cauldron": "Liquid Shop",
            "index": 11,
            "name": "DENSE WATER",
            "x1": 1,
            "x2": 1,
            "scaling": "0",
            "description": "Sourced from the bottom of the Great Trench, dont drink this or you'll become dummy thicc or whatever!",
            "bonusKey": "1",
            "requirements": [
                {
                    "item": "3",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(238, <BubbleModel>{
            "cauldron": "Liquid Shop",
            "index": 12,
            "name": "A PAIR OF GEMS",
            "x1": 1,
            "x2": 2,
            "scaling": "0",
            "description": "2 Gems. Thats two steps closer to buying everything in Gem Shop! Sure are a lot of steps for that one though...",
            "bonusKey": "1",
            "requirements": [
                {
                    "item": "3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(239, <BubbleModel>{
            "cauldron": "Liquid Shop",
            "index": 13,
            "name": "EMPTY SPACE",
            "x1": 1,
            "x2": 0,
            "scaling": "0",
            "description": "There's nothing here buddy, but that ain't gon stop me from selling it to ya!",
            "bonusKey": "1",
            "requirements": [
                {
                    "item": "3",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(240, <BubbleModel>{
            "cauldron": "Liquid Shop",
            "index": 14,
            "name": "EMPTY SPACE",
            "x1": 1,
            "x2": 0,
            "scaling": "0",
            "description": "This is EXTRA rare nothing, sure ain't going for cheap!",
            "bonusKey": "1",
            "requirements": [
                {
                    "item": "3",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(241, <BubbleModel>{
            "cauldron": "Liquid Shop",
            "index": 15,
            "name": "EMPTY SPACE",
            "x1": 1,
            "x2": 0,
            "scaling": "0",
            "description": "There's nothing here buddy, but that ain't gon stop me from selling it to ya!",
            "bonusKey": "1",
            "requirements": [
                {
                    "item": "3",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(242, <BubbleModel>{
            "cauldron": "Liquid Shop",
            "index": 16,
            "name": "EMPTY SPACE",
            "x1": 1,
            "x2": 0,
            "scaling": "0",
            "description": "There's nothing here buddy, but that ain't gon stop me from selling it to ya!",
            "bonusKey": "1",
            "requirements": [
                {
                    "item": "3",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        }),
        new BubbleBase(243, <BubbleModel>{
            "cauldron": "Liquid Shop",
            "index": 17,
            "name": "TALENT POINT",
            "x1": 1,
            "x2": 1,
            "scaling": "1",
            "description": "Gives a redeemable talent point for the 3rd Talent Tab. Applies to all characters. This item's cost will reset every 50,000,000 years.",
            "bonusKey": "0",
            "requirements": [
                {
                    "item": "3",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Liquid
                }
            ]
        })    
]
}
