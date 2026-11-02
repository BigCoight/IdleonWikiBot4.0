import { BonusReadingEnum } from '../enum/bonusReadingEnum';
import { GameText } from '../model/gameText';
import { KillroyShopBonusModel } from '../model/killroyShopBonusModel';
import { KillroyShopRewardModel } from '../model/killroyShopRewardModel';
import { KillroySkullShopOfferModel } from '../model/killroySkullShopOfferModel';

export class KillroySkullShopOfferBase { constructor(public index: number, public data: KillroySkullShopOfferModel) { } }



export const initKillroySkullShopRepo = () => {
    return [    
        new KillroySkullShopOfferBase(0, <KillroySkullShopOfferModel>{
            "offer": 0,
            "description": new GameText("Get_a_random_time_candy!_Pick_it|up_off_the_floor."),
            "price": 5,
            "dropsItem": true,
            "rewardId": "Timecandy#",
            "quantity": 1,
            "rewards": [
                {
                    "item": "Timecandy1",
                    "share": 0.45
                },
                {
                    "item": "Timecandy2",
                    "share": 0.5
                },
                {
                    "item": "Timecandy3",
                    "share": 0.05
                }
            ],
            "tier": 1,
            "unlockedBy": undefined,
            "unlockedAt": undefined,
            "bonus": undefined
        }),
        new KillroySkullShopOfferBase(1, <KillroySkullShopOfferModel>{
            "offer": 1,
            "description": new GameText("Get_a_black_pearl,_gives_Skill|EXP!_Pick_it_up_off_the_floor."),
            "price": 9,
            "dropsItem": true,
            "rewardId": "Pearl4",
            "quantity": 1,
            "rewards": [
                {
                    "item": "Pearl4",
                    "share": 1
                }
            ],
            "tier": 1,
            "unlockedBy": undefined,
            "unlockedAt": undefined,
            "bonus": undefined
        }),
        new KillroySkullShopOfferBase(2, <KillroySkullShopOfferModel>{
            "offer": 2,
            "description": new GameText("Get_a_white_pearl,_gives_Class|EXP!_Pick_it_up_off_the_floor."),
            "price": 10,
            "dropsItem": true,
            "rewardId": "Pearl5",
            "quantity": 1,
            "rewards": [
                {
                    "item": "Pearl5",
                    "share": 1
                }
            ],
            "tier": 1,
            "unlockedBy": undefined,
            "unlockedAt": undefined,
            "bonus": undefined
        }),
        new KillroySkullShopOfferBase(3, <KillroySkullShopOfferModel>{
            "offer": 3,
            "description": new GameText("Your_next_kill_spawns_1_Crystal|Mob!_Expires_at_end_of_day!"),
            "price": 3,
            "dropsItem": false,
            "rewardId": undefined,
            "quantity": undefined,
            "rewards": [],
            "tier": 1,
            "unlockedBy": undefined,
            "unlockedAt": undefined,
            "bonus": undefined
        }),
        new KillroySkullShopOfferBase(4, <KillroySkullShopOfferModel>{
            "offer": 4,
            "description": new GameText("Get_a_Dungeon_Loot_Dice!_Pick_it|up_off_the_floor."),
            "price": 6,
            "dropsItem": true,
            "rewardId": "LootDice",
            "quantity": 1,
            "rewards": [
                {
                    "item": "LootDice",
                    "share": 1
                }
            ],
            "tier": 1,
            "unlockedBy": undefined,
            "unlockedAt": undefined,
            "bonus": undefined
        }),
        new KillroySkullShopOfferBase(5, <KillroySkullShopOfferModel>{
            "offer": 5,
            "description": new GameText("Get_10_Balls!_They're_put_right|into_the_arcade!"),
            "price": 4,
            "dropsItem": false,
            "rewardId": undefined,
            "quantity": undefined,
            "rewards": [],
            "tier": 1,
            "unlockedBy": undefined,
            "unlockedAt": undefined,
            "bonus": undefined
        }),
        new KillroySkullShopOfferBase(6, <KillroySkullShopOfferModel>{
            "offer": 6,
            "description": new GameText("Get_2_Library_Checkouts!_It's_put|right_into_the_library!"),
            "price": 8,
            "dropsItem": false,
            "rewardId": undefined,
            "quantity": undefined,
            "rewards": [],
            "tier": 1,
            "unlockedBy": undefined,
            "unlockedAt": undefined,
            "bonus": undefined
        }),
        new KillroySkullShopOfferBase(7, <KillroySkullShopOfferModel>{
            "offer": 7,
            "description": new GameText("Complete_1_Refinery_Cycle_auto-|matically,_right_here_right_now!"),
            "price": 1,
            "dropsItem": false,
            "rewardId": undefined,
            "quantity": undefined,
            "rewards": [],
            "tier": 1,
            "unlockedBy": undefined,
            "unlockedAt": undefined,
            "bonus": undefined
        }),
        new KillroySkullShopOfferBase(8, <KillroySkullShopOfferModel>{
            "offer": 8,
            "description": new GameText("Get_2_Mob_Eggs!_Pick_them_up_off|the_floor."),
            "price": 8,
            "dropsItem": true,
            "rewardId": "PetEgg",
            "quantity": 2,
            "rewards": [
                {
                    "item": "PetEgg",
                    "share": 1
                }
            ],
            "tier": 1,
            "unlockedBy": undefined,
            "unlockedAt": undefined,
            "bonus": undefined
        }),
        new KillroySkullShopOfferBase(9, <KillroySkullShopOfferModel>{
            "offer": 9,
            "description": new GameText("Get_3_Kitchen_Ladles!_Pick_them|up_off_the_floor."),
            "price": 5,
            "dropsItem": true,
            "rewardId": "Ladle",
            "quantity": 3,
            "rewards": [
                {
                    "item": "Ladle",
                    "share": 1
                }
            ],
            "tier": 1,
            "unlockedBy": undefined,
            "unlockedAt": undefined,
            "bonus": undefined
        }),
        new KillroySkullShopOfferBase(10, <KillroySkullShopOfferModel>{
            "offer": 10,
            "description": new GameText("1%_Chance_to_permanently_unlock|the_3rd_Killroy_Weekly_Fight!"),
            "price": 4,
            "dropsItem": false,
            "rewardId": undefined,
            "quantity": undefined,
            "rewards": [],
            "tier": 2,
            "unlockedBy": "KillroyXtra",
            "unlockedAt": 50,
            "bonus": undefined
        }),
        new KillroySkullShopOfferBase(11, <KillroySkullShopOfferModel>{
            "offer": 11,
            "description": new GameText("Permanently_boosts_Artifact_Find|Chance!_Current_bonus_is_{x"),
            "price": 9,
            "dropsItem": false,
            "rewardId": undefined,
            "quantity": undefined,
            "rewards": [],
            "tier": 2,
            "unlockedBy": "KillroyXtra",
            "unlockedAt": 50,
            "bonus": {
                "index": 0,
                "slot": 228,
                "base": 1,
                "gain": 1,
                "half": 300,
                "cap": 2,
                "bonusCurve": {
                    "kind": "decay",
                    "per": 0,
                    "base": 1,
                    "every": 0,
                    "x1": 1,
                    "x2": 300,
                    "round": "",
                    "formula": ""
                },
                "mark": "{",
                "unit": "x",
                "divisor": 1,
                "rounding": "floor",
                "text": undefined,
                "firstLine": undefined,
                "textFrom": undefined,
                "purchaseChance": 1,
                "rollWhileBelow": undefined,
                "readers": [
                    {
                        "place": "Sailing.BoatArtiMulti",
                        "term": "max(1, v)",
                        "sum": "none",
                        "reading": BonusReadingEnum.Agrees,
                        "exampleApplied": 1.25,
                        "capApplied": 2
                    }
                ],
                "disagrees": false,
                "examplePurchases": 100,
                "exampleShown": 1.25
            }
        }),
        new KillroySkullShopOfferBase(12, <KillroySkullShopOfferModel>{
            "offer": 12,
            "description": new GameText("Adds_1_nugget_to_your_Shovel|in_Gaming,_go_dig_it_up!"),
            "price": 5,
            "dropsItem": false,
            "rewardId": undefined,
            "quantity": undefined,
            "rewards": [],
            "tier": 2,
            "unlockedBy": "KillroyXtra",
            "unlockedAt": 50,
            "bonus": undefined
        }),
        new KillroySkullShopOfferBase(13, <KillroySkullShopOfferModel>{
            "offer": 13,
            "description": new GameText("Permanently_boosts_Crop_Evolution|Chance!_Current_bonus_is_{x"),
            "price": 6,
            "dropsItem": false,
            "rewardId": undefined,
            "quantity": undefined,
            "rewards": [],
            "tier": 2,
            "unlockedBy": "KillroyXtra",
            "unlockedAt": 50,
            "bonus": {
                "index": 1,
                "slot": 229,
                "base": 1,
                "gain": 9,
                "half": 300,
                "cap": 10,
                "bonusCurve": {
                    "kind": "decay",
                    "per": 0,
                    "base": 1,
                    "every": 0,
                    "x1": 9,
                    "x2": 300,
                    "round": "",
                    "formula": ""
                },
                "mark": "{",
                "unit": "x",
                "divisor": 1,
                "rounding": "floor",
                "text": undefined,
                "firstLine": undefined,
                "textFrom": undefined,
                "purchaseChance": 1,
                "rollWhileBelow": undefined,
                "readers": [
                    {
                        "place": "FarmingStuffs.NextCropChance",
                        "term": "max(1, v)",
                        "sum": "none",
                        "reading": BonusReadingEnum.Agrees,
                        "exampleApplied": 3.25,
                        "capApplied": 10
                    }
                ],
                "disagrees": false,
                "examplePurchases": 100,
                "exampleShown": 3.25
            }
        }),
        new KillroySkullShopOfferBase(14, <KillroySkullShopOfferModel>{
            "offer": 14,
            "description": new GameText("Permanently_boosts_Jade_Gain!|Current_bonus_is_{x"),
            "price": 7,
            "dropsItem": false,
            "rewardId": undefined,
            "quantity": undefined,
            "rewards": [],
            "tier": 2,
            "unlockedBy": "KillroyXtra",
            "unlockedAt": 50,
            "bonus": {
                "index": 2,
                "slot": 230,
                "base": 1,
                "gain": 2,
                "half": 300,
                "cap": 3,
                "bonusCurve": {
                    "kind": "decay",
                    "per": 0,
                    "base": 1,
                    "every": 0,
                    "x1": 2,
                    "x2": 300,
                    "round": "",
                    "formula": ""
                },
                "mark": "{",
                "unit": "x",
                "divisor": 1,
                "rounding": "floor",
                "text": undefined,
                "firstLine": undefined,
                "textFrom": undefined,
                "purchaseChance": 1,
                "rollWhileBelow": undefined,
                "readers": [
                    {
                        "place": "Ninja.coin",
                        "term": "max(1, v)",
                        "sum": "none",
                        "reading": BonusReadingEnum.Agrees,
                        "exampleApplied": 1.5,
                        "capApplied": 3
                    }
                ],
                "disagrees": false,
                "examplePurchases": 100,
                "exampleShown": 1.5
            }
        }),
        new KillroySkullShopOfferBase(15, <KillroySkullShopOfferModel>{
            "offer": 15,
            "description": new GameText("5%_Chance_for_+1_Grade_for|your_Gallery_in_World_7!"),
            "price": 15,
            "dropsItem": false,
            "rewardId": undefined,
            "quantity": undefined,
            "rewards": [],
            "tier": 3,
            "unlockedBy": "KillroyXtra2",
            "unlockedAt": 3,
            "bonus": {
                "index": 3,
                "slot": 467,
                "base": 0,
                "gain": 10,
                "half": 200,
                "cap": 10,
                "bonusCurve": {
                    "kind": "decay",
                    "per": 0,
                    "base": 0,
                    "every": 0,
                    "x1": 10,
                    "x2": 200,
                    "round": "",
                    "formula": ""
                },
                "mark": "}",
                "unit": "x",
                "divisor": 100,
                "rounding": "floor",
                "text": new GameText("Multiplier_by_+}x"),
                "firstLine": new GameText("Permanently_boosts_your_Gallery"),
                "textFrom": 2,
                "purchaseChance": 0.05,
                "rollWhileBelow": 2,
                "readers": [
                    {
                        "place": "Gallery.GalleryBonusMulti",
                        "term": "v",
                        "sum": "percent",
                        "reading": BonusReadingEnum.Agrees,
                        "exampleApplied": 0.03333333333333333,
                        "capApplied": 0.1
                    },
                    {
                        "place": "Gallery.PodiumsOwned_Lv2",
                        "term": "min(2, v)",
                        "sum": "plain",
                        "reading": BonusReadingEnum.Unstated,
                        "exampleApplied": 2,
                        "capApplied": 2
                    }
                ],
                "disagrees": false,
                "examplePurchases": 100,
                "exampleShown": 0.03
            }
        }),
        new KillroySkullShopOfferBase(16, <KillroySkullShopOfferModel>{
            "offer": 16,
            "description": new GameText("Permanently_boosts_the_drops|of_Masterclasses_by_{x"),
            "price": 7,
            "dropsItem": false,
            "rewardId": undefined,
            "quantity": undefined,
            "rewards": [],
            "tier": 3,
            "unlockedBy": "KillroyXtra2",
            "unlockedAt": 3,
            "bonus": {
                "index": 4,
                "slot": 468,
                "base": 1,
                "gain": 1.3,
                "half": 200,
                "cap": 2.3,
                "bonusCurve": {
                    "kind": "decay",
                    "per": 0,
                    "base": 1,
                    "every": 0,
                    "x1": 1.3,
                    "x2": 200,
                    "round": "",
                    "formula": ""
                },
                "mark": "{",
                "unit": "x",
                "divisor": 1,
                "rounding": "ceil",
                "text": undefined,
                "firstLine": undefined,
                "textFrom": undefined,
                "purchaseChance": 1,
                "rollWhileBelow": undefined,
                "readers": [
                    {
                        "place": "Summoning.AllMasterclassDropz",
                        "term": "max(1, v)",
                        "sum": "none",
                        "reading": BonusReadingEnum.Agrees,
                        "exampleApplied": 1.4333333333333333,
                        "capApplied": 2.3
                    }
                ],
                "disagrees": false,
                "examplePurchases": 100,
                "exampleShown": 1.44
            }
        }),
        new KillroySkullShopOfferBase(17, <KillroySkullShopOfferModel>{
            "offer": 17,
            "description": new GameText("Permanently_boosts_EXP_gain|for_all_World_7_skills_by_{x"),
            "price": 6,
            "dropsItem": false,
            "rewardId": undefined,
            "quantity": undefined,
            "rewards": [],
            "tier": 3,
            "unlockedBy": "KillroyXtra2",
            "unlockedAt": 3,
            "bonus": {
                "index": 5,
                "slot": 469,
                "base": 1,
                "gain": 0.8,
                "half": 150,
                "cap": 1.8,
                "bonusCurve": {
                    "kind": "decay",
                    "per": 0,
                    "base": 1,
                    "every": 0,
                    "x1": 0.8,
                    "x2": 150,
                    "round": "",
                    "formula": ""
                },
                "mark": "{",
                "unit": "x",
                "divisor": 1,
                "rounding": "ceil",
                "text": undefined,
                "firstLine": undefined,
                "textFrom": undefined,
                "purchaseChance": 1,
                "rollWhileBelow": undefined,
                "readers": [
                    {
                        "place": "ResearchStuff.ResearchEXPmulti",
                        "term": "max(1, v)",
                        "sum": "none",
                        "reading": BonusReadingEnum.Agrees,
                        "exampleApplied": 1.32,
                        "capApplied": 1.8
                    },
                    {
                        "place": "Spelunk.SpelunkingExpMulti",
                        "term": "max(1, v)",
                        "sum": "none",
                        "reading": BonusReadingEnum.Agrees,
                        "exampleApplied": 1.32,
                        "capApplied": 1.8
                    }
                ],
                "disagrees": false,
                "examplePurchases": 100,
                "exampleShown": 1.32
            }
        }),
        new KillroySkullShopOfferBase(18, <KillroySkullShopOfferModel>{
            "offer": 18,
            "description": new GameText("Permanently_boosts_daily_coral|gain_by_+{%"),
            "price": 10,
            "dropsItem": false,
            "rewardId": undefined,
            "quantity": undefined,
            "rewards": [],
            "tier": 3,
            "unlockedBy": "KillroyXtra2",
            "unlockedAt": 3,
            "bonus": {
                "index": 6,
                "slot": 470,
                "base": 0,
                "gain": 25,
                "half": 250,
                "cap": 25,
                "bonusCurve": {
                    "kind": "decay",
                    "per": 0,
                    "base": 0,
                    "every": 0,
                    "x1": 25,
                    "x2": 250,
                    "round": "",
                    "formula": ""
                },
                "mark": "{",
                "unit": "%",
                "divisor": 1,
                "rounding": "ceil",
                "text": undefined,
                "firstLine": undefined,
                "textFrom": undefined,
                "purchaseChance": 1,
                "rollWhileBelow": undefined,
                "readers": [
                    {
                        "place": "Thingies.ReefDayGains",
                        "term": "v",
                        "sum": "percent",
                        "reading": BonusReadingEnum.Agrees,
                        "exampleApplied": 0.07142857142857142,
                        "capApplied": 0.25
                    }
                ],
                "disagrees": false,
                "examplePurchases": 100,
                "exampleShown": 7.15
            }
        }),
        new KillroySkullShopOfferBase(19, <KillroySkullShopOfferModel>{
            "offer": 19,
            "description": new GameText("Permanently_boosts_something...|Current_bonus_is_{x"),
            "price": 12,
            "dropsItem": false,
            "rewardId": undefined,
            "quantity": undefined,
            "rewards": [],
            "tier": 3,
            "unlockedBy": "KillroyXtra2",
            "unlockedAt": 3,
            "bonus": {
                "index": 7,
                "slot": 471,
                "base": 1,
                "gain": 2,
                "half": 200,
                "cap": 3,
                "bonusCurve": {
                    "kind": "decay",
                    "per": 0,
                    "base": 1,
                    "every": 0,
                    "x1": 2,
                    "x2": 200,
                    "round": "",
                    "formula": ""
                },
                "mark": "{",
                "unit": "x",
                "divisor": 1,
                "rounding": "ceil",
                "text": undefined,
                "firstLine": undefined,
                "textFrom": undefined,
                "purchaseChance": 1,
                "rollWhileBelow": undefined,
                "readers": [],
                "disagrees": false,
                "examplePurchases": 100,
                "exampleShown": 1.67
            }
        })    
]
}
