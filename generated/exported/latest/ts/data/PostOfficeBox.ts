import { GameText } from '../model/gameText';
import { PostOfficeBoxRowModel } from '../model/postOfficeBoxRowModel';
import { PostOfficeUpgradeModel } from '../model/postOfficeUpgradeModel';

export class PostOfficeBoxRowBase { constructor(public index: number, public data: PostOfficeBoxRowModel) { } }



export const initPostOfficeBox = () => {
    return [    
        new PostOfficeBoxRowBase(0, <PostOfficeBoxRowModel>{
            "name": new GameText("Civil_War_Memory_Box"),
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 1,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("_Base_Damage"),
                    "scaling": {
                        "func": "add",
                        "x1": 1,
                        "x2": 0
                    },
                    "bonusKey": "basedmg",
                    "investmentReq": 0
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 13,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Fight_AFK_Gains"),
                    "scaling": {
                        "func": "decay",
                        "x1": 13,
                        "x2": 200
                    },
                    "bonusKey": "fightAFK",
                    "investmentReq": 24.9
                },
                {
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
                    "bonus": new GameText("%_Critical_Chance"),
                    "scaling": {
                        "func": "decay",
                        "x1": 10,
                        "x2": 200
                    },
                    "bonusKey": "critchance",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1,
            "mostBoxes": 400,
            "atMost": [
                400,
                8.478260869565217,
                6
            ]
        }),
        new PostOfficeBoxRowBase(1, <PostOfficeBoxRowModel>{
            "name": new GameText("Locally_Sourced_Organs"),
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "intervalAdd",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 1,
                        "x2": 2,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("_Base_Max_HP"),
                    "scaling": {
                        "func": "intervalAdd",
                        "x1": 1,
                        "x2": 2
                    },
                    "bonusKey": "baseHP",
                    "investmentReq": 0
                },
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 0.1,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Max_HP"),
                    "scaling": {
                        "func": "add",
                        "x1": 0.1,
                        "x2": 0
                    },
                    "bonusKey": "pctHP",
                    "investmentReq": 24.9
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 30,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Faster_Respawns"),
                    "scaling": {
                        "func": "decay",
                        "x1": 30,
                        "x2": 200
                    },
                    "bonusKey": "SelfHeal",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1,
            "mostBoxes": 400,
            "atMost": [
                201,
                37.5,
                18
            ]
        }),
        new PostOfficeBoxRowBase(2, <PostOfficeBoxRowModel>{
            "name": new GameText("Magician_Starterpack"),
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "intervalAdd",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 1,
                        "x2": 3,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("_Base_Max_MP"),
                    "scaling": {
                        "func": "intervalAdd",
                        "x1": 1,
                        "x2": 3
                    },
                    "bonusKey": "baseMP",
                    "investmentReq": 0
                },
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 0.1,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Max_MP"),
                    "scaling": {
                        "func": "add",
                        "x1": 0.1,
                        "x2": 0
                    },
                    "bonusKey": "pctMP",
                    "investmentReq": 24.9
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 17,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Faster_Cooldowns"),
                    "scaling": {
                        "func": "decay",
                        "x1": 17,
                        "x2": 200
                    },
                    "bonusKey": "cooldown",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1,
            "mostBoxes": 400,
            "atMost": [
                134,
                37.5,
                10.2
            ]
        }),
        new PostOfficeBoxRowBase(3, <PostOfficeBoxRowModel>{
            "name": new GameText("Box_of_Unwanted_Stats"),
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 0.25,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("_Base_Accuracy"),
                    "scaling": {
                        "func": "add",
                        "x1": 0.25,
                        "x2": 0
                    },
                    "bonusKey": "acc",
                    "investmentReq": 0
                },
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 0.3,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("_Base_Defence"),
                    "scaling": {
                        "func": "add",
                        "x1": 0.3,
                        "x2": 0
                    },
                    "bonusKey": "def",
                    "investmentReq": 24.9
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 29,
                        "x2": 170,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Monster_EXP"),
                    "scaling": {
                        "func": "decay",
                        "x1": 29,
                        "x2": 170
                    },
                    "bonusKey": "monsterExp",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1,
            "mostBoxes": 400,
            "atMost": [
                100,
                112.5,
                18.51063829787234
            ]
        }),
        new PostOfficeBoxRowBase(4, <PostOfficeBoxRowModel>{
            "name": new GameText("Dwarven_Supplies"),
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 50,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Mining_Efficiency"),
                    "scaling": {
                        "func": "decay",
                        "x1": 50,
                        "x2": 200
                    },
                    "bonusKey": "MinEffPct",
                    "investmentReq": 0
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 40,
                        "x2": 150,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Prowess_Effect"),
                    "scaling": {
                        "func": "decay",
                        "x1": 40,
                        "x2": 150
                    },
                    "bonusKey": "MinProw",
                    "investmentReq": 24.9
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 15,
                        "x2": 175,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Mining_AFK_Gain"),
                    "scaling": {
                        "func": "decay",
                        "x1": 15,
                        "x2": 175
                    },
                    "bonusKey": "MinAFK",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1,
            "mostBoxes": 400,
            "atMost": [
                33.333333333333336,
                28.571428571428573,
                9.473684210526315
            ]
        }),
        new PostOfficeBoxRowBase(5, <PostOfficeBoxRowModel>{
            "name": new GameText("Blacksmith_Box"),
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 50,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Smithing_EXP"),
                    "scaling": {
                        "func": "decay",
                        "x1": 50,
                        "x2": 200
                    },
                    "bonusKey": "SmithExp",
                    "investmentReq": 0
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 75,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Production_Speed"),
                    "scaling": {
                        "func": "decay",
                        "x1": 75,
                        "x2": 200
                    },
                    "bonusKey": "ProdSpd",
                    "investmentReq": 24.9
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 30,
                        "x2": 150,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_to_Craft_+1_Slot"),
                    "scaling": {
                        "func": "decay",
                        "x1": 30,
                        "x2": 150
                    },
                    "bonusKey": "OneSlot",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1,
            "mostBoxes": 400,
            "atMost": [
                33.333333333333336,
                48.91304347826087,
                20
            ]
        }),
        new PostOfficeBoxRowBase(6, <PostOfficeBoxRowModel>{
            "name": new GameText("Taped_Up_Timber"),
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 50,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Choppin_Efficiency"),
                    "scaling": {
                        "func": "decay",
                        "x1": 50,
                        "x2": 200
                    },
                    "bonusKey": "ChopEffPct",
                    "investmentReq": 0
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 40,
                        "x2": 150,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Prowess_Effect"),
                    "scaling": {
                        "func": "decay",
                        "x1": 40,
                        "x2": 150
                    },
                    "bonusKey": "ChopProw",
                    "investmentReq": 24.9
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 15,
                        "x2": 175,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Choppin_AFK_Gain"),
                    "scaling": {
                        "func": "decay",
                        "x1": 15,
                        "x2": 175
                    },
                    "bonusKey": "ChopAFK",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1,
            "mostBoxes": 400,
            "atMost": [
                33.333333333333336,
                28.571428571428573,
                9.473684210526315
            ]
        }),
        new PostOfficeBoxRowBase(7, <PostOfficeBoxRowModel>{
            "name": new GameText("Carepack_From_Mum"),
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 23,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Not_Consume_Food"),
                    "scaling": {
                        "func": "decay",
                        "x1": 23,
                        "x2": 200
                    },
                    "bonusKey": "NonConsume",
                    "investmentReq": 0
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 30,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Health_Food_Effect"),
                    "scaling": {
                        "func": "decay",
                        "x1": 30,
                        "x2": 200
                    },
                    "bonusKey": "HealthFoodEffect",
                    "investmentReq": 24.9
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 30,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Boost_Food_Effect"),
                    "scaling": {
                        "func": "decay",
                        "x1": 30,
                        "x2": 200
                    },
                    "bonusKey": "PowerFoodEffect",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1,
            "mostBoxes": 400,
            "atMost": [
                15.333333333333334,
                19.565217391304348,
                18
            ]
        }),
        new PostOfficeBoxRowBase(8, <PostOfficeBoxRowModel>{
            "name": new GameText("Sealed_Fishheads"),
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 50,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Fishin_Efficiency"),
                    "scaling": {
                        "func": "decay",
                        "x1": 50,
                        "x2": 200
                    },
                    "bonusKey": "FishEffPct",
                    "investmentReq": 0
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 40,
                        "x2": 150,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Prowess_Effect"),
                    "scaling": {
                        "func": "decay",
                        "x1": 40,
                        "x2": 150
                    },
                    "bonusKey": "FishProw",
                    "investmentReq": 24.9
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 15,
                        "x2": 175,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Fishin_AFK_Gain"),
                    "scaling": {
                        "func": "decay",
                        "x1": 15,
                        "x2": 175
                    },
                    "bonusKey": "FishAFK",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1,
            "mostBoxes": 400,
            "atMost": [
                33.333333333333336,
                28.571428571428573,
                9.473684210526315
            ]
        }),
        new PostOfficeBoxRowBase(9, <PostOfficeBoxRowModel>{
            "name": new GameText("Potion_Package"),
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 70,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Brewing_Speed"),
                    "scaling": {
                        "func": "decay",
                        "x1": 70,
                        "x2": 200
                    },
                    "bonusKey": "BrewSpeed",
                    "investmentReq": 0
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 60,
                        "x2": 150,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Alchemy_EXP"),
                    "scaling": {
                        "func": "decay",
                        "x1": 60,
                        "x2": 150
                    },
                    "bonusKey": "AlchEXP",
                    "investmentReq": 24.9
                },
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 0.1,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("_Cranium_Cook_Time"),
                    "scaling": {
                        "func": "add",
                        "x1": 0.1,
                        "x2": 0
                    },
                    "bonusKey": "CookTime",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1,
            "mostBoxes": 400,
            "atMost": [
                46.666666666666664,
                42.857142857142854,
                30
            ]
        }),
        new PostOfficeBoxRowBase(10, <PostOfficeBoxRowModel>{
            "name": new GameText("Bug_Hunting_Supplies"),
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 50,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Catchin_Efficiency"),
                    "scaling": {
                        "func": "decay",
                        "x1": 50,
                        "x2": 200
                    },
                    "bonusKey": "CatchEffPct",
                    "investmentReq": 0
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 40,
                        "x2": 150,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Prowess_Effect"),
                    "scaling": {
                        "func": "decay",
                        "x1": 40,
                        "x2": 150
                    },
                    "bonusKey": "CatchProw",
                    "investmentReq": 24.9
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 15,
                        "x2": 175,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Catchin_AFK_Gain"),
                    "scaling": {
                        "func": "decay",
                        "x1": 15,
                        "x2": 175
                    },
                    "bonusKey": "CatchAFK",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1,
            "mostBoxes": 400,
            "atMost": [
                33.333333333333336,
                28.571428571428573,
                9.473684210526315
            ]
        }),
        new PostOfficeBoxRowBase(11, <PostOfficeBoxRowModel>{
            "name": new GameText("Non_Predatory_Loot_Box"),
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 50,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Drop_Rate"),
                    "scaling": {
                        "func": "decay",
                        "x1": 50,
                        "x2": 200
                    },
                    "bonusKey": "DropRate",
                    "investmentReq": 0
                },
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 0.25,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("_LUK"),
                    "scaling": {
                        "func": "add",
                        "x1": 0.25,
                        "x2": 0
                    },
                    "bonusKey": "LUK",
                    "investmentReq": 24.9
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 65,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Crystal_Mob_Spawn"),
                    "scaling": {
                        "func": "decay",
                        "x1": 65,
                        "x2": 200
                    },
                    "bonusKey": "CrystalSpawn",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1,
            "mostBoxes": 400,
            "atMost": [
                33.333333333333336,
                93.75,
                39
            ]
        }),
        new PostOfficeBoxRowBase(12, <PostOfficeBoxRowModel>{
            "name": new GameText("Deaths_Storage_Unit"),
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 22,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("_Weapon_Power"),
                    "scaling": {
                        "func": "decay",
                        "x1": 22,
                        "x2": 200
                    },
                    "bonusKey": "12a",
                    "investmentReq": 0
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 15,
                        "x2": 150,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Basic_Atk_Speed"),
                    "scaling": {
                        "func": "decay",
                        "x1": 15,
                        "x2": 150
                    },
                    "bonusKey": "12b",
                    "investmentReq": 24.9
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 15,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Total_Damage"),
                    "scaling": {
                        "func": "decay",
                        "x1": 15,
                        "x2": 200
                    },
                    "bonusKey": "12c",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1,
            "mostBoxes": 400,
            "atMost": [
                14.666666666666666,
                10.714285714285714,
                9
            ]
        }),
        new PostOfficeBoxRowBase(13, <PostOfficeBoxRowModel>{
            "name": new GameText("Utilitarian_Capsule"),
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 5,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Printer_Sample_Size"),
                    "scaling": {
                        "func": "decay",
                        "x1": 5,
                        "x2": 200
                    },
                    "bonusKey": "13a",
                    "investmentReq": 0
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 15,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Multikill_per_Tier"),
                    "scaling": {
                        "func": "decay",
                        "x1": 15,
                        "x2": 200
                    },
                    "bonusKey": "13b",
                    "investmentReq": 24.9
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 39,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Cash_from_Mobs"),
                    "scaling": {
                        "func": "decay",
                        "x1": 39,
                        "x2": 200
                    },
                    "bonusKey": "13c",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1,
            "mostBoxes": 400,
            "atMost": [
                3.3333333333333335,
                9.782608695652174,
                23.4
            ]
        }),
        new PostOfficeBoxRowBase(14, <PostOfficeBoxRowModel>{
            "name": new GameText("Lazzzy_Lootcrate"),
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 30,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_2X_AFK_XP_chance"),
                    "scaling": {
                        "func": "decay",
                        "x1": 30,
                        "x2": 200
                    },
                    "bonusKey": "14a",
                    "investmentReq": 0
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 35,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_AFK_exp_if_36hr+"),
                    "scaling": {
                        "func": "decay",
                        "x1": 35,
                        "x2": 200
                    },
                    "bonusKey": "14b",
                    "investmentReq": 24.9
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 35,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_AFK_Cash_if_36hr+"),
                    "scaling": {
                        "func": "decay",
                        "x1": 35,
                        "x2": 200
                    },
                    "bonusKey": "14c",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1,
            "mostBoxes": 400,
            "atMost": [
                20,
                22.82608695652174,
                21
            ]
        }),
        new PostOfficeBoxRowBase(15, <PostOfficeBoxRowModel>{
            "name": new GameText("Science_Spare_Parts"),
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 4,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("_Lab_Efficiency"),
                    "scaling": {
                        "func": "add",
                        "x1": 4,
                        "x2": 0
                    },
                    "bonusKey": "15a",
                    "investmentReq": 0
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 40,
                        "x2": 150,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Lab_EXP_gain"),
                    "scaling": {
                        "func": "decay",
                        "x1": 40,
                        "x2": 150
                    },
                    "bonusKey": "15b",
                    "investmentReq": 24.9
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 30,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("_Base_LUK"),
                    "scaling": {
                        "func": "decay",
                        "x1": 30,
                        "x2": 200
                    },
                    "bonusKey": "15c",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1,
            "mostBoxes": 400,
            "atMost": [
                1600,
                28.571428571428573,
                18
            ]
        }),
        new PostOfficeBoxRowBase(16, <PostOfficeBoxRowModel>{
            "name": new GameText("Trapping_Lockbox"),
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 50,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Trapping_Efficiency"),
                    "scaling": {
                        "func": "decay",
                        "x1": 50,
                        "x2": 200
                    },
                    "bonusKey": "16a",
                    "investmentReq": 0
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 50,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Trapping_EXP"),
                    "scaling": {
                        "func": "decay",
                        "x1": 50,
                        "x2": 200
                    },
                    "bonusKey": "16b",
                    "investmentReq": 24.9
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 45,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Critters_Trapped"),
                    "scaling": {
                        "func": "decay",
                        "x1": 45,
                        "x2": 200
                    },
                    "bonusKey": "16c",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1,
            "mostBoxes": 400,
            "atMost": [
                33.333333333333336,
                32.608695652173914,
                27
            ]
        }),
        new PostOfficeBoxRowBase(17, <PostOfficeBoxRowModel>{
            "name": new GameText("Construction_Container"),
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 0.25,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Base_Build_Rate"),
                    "scaling": {
                        "func": "add",
                        "x1": 0.25,
                        "x2": 0
                    },
                    "bonusKey": "17a",
                    "investmentReq": 0
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 75,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Shrine_Charge_Rate"),
                    "scaling": {
                        "func": "decay",
                        "x1": 75,
                        "x2": 200
                    },
                    "bonusKey": "17b",
                    "investmentReq": 24.9
                },
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 0.5,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Construction_EXP"),
                    "scaling": {
                        "func": "add",
                        "x1": 0.5,
                        "x2": 0
                    },
                    "bonusKey": "17c",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1,
            "mostBoxes": 400,
            "atMost": [
                100,
                48.91304347826087,
                150
            ]
        }),
        new PostOfficeBoxRowBase(18, <PostOfficeBoxRowModel>{
            "name": new GameText("Crate_of_the_Creator"),
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 50,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Worship_Efficiency"),
                    "scaling": {
                        "func": "decay",
                        "x1": 50,
                        "x2": 200
                    },
                    "bonusKey": "18a",
                    "investmentReq": 0
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 200,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Max_Charge"),
                    "scaling": {
                        "func": "decay",
                        "x1": 200,
                        "x2": 200
                    },
                    "bonusKey": "18b",
                    "investmentReq": 24.9
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 90,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("_Starting_Worship_Pts"),
                    "scaling": {
                        "func": "decay",
                        "x1": 90,
                        "x2": 200
                    },
                    "bonusKey": "18c",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1,
            "mostBoxes": 400,
            "atMost": [
                33.333333333333336,
                130.43478260869566,
                54
            ]
        }),
        new PostOfficeBoxRowBase(19, <PostOfficeBoxRowModel>{
            "name": new GameText("Chefs_Essentials"),
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 4,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("_Cooking_Efficiency"),
                    "scaling": {
                        "func": "add",
                        "x1": 4,
                        "x2": 0
                    },
                    "bonusKey": "19a",
                    "investmentReq": 0
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 60,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Cooking_EXP_gain"),
                    "scaling": {
                        "func": "decay",
                        "x1": 60,
                        "x2": 200
                    },
                    "bonusKey": "19b",
                    "investmentReq": 24.9
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 88,
                        "x2": 200,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_for_2x_Ladle_Drop"),
                    "scaling": {
                        "func": "decay",
                        "x1": 88,
                        "x2": 200
                    },
                    "bonusKey": "19c",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1,
            "mostBoxes": 400,
            "atMost": [
                1600,
                39.130434782608695,
                52.8
            ]
        }),
        new PostOfficeBoxRowBase(20, <PostOfficeBoxRowModel>{
            "name": new GameText("Myriad_Crate"),
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 400,
                        "x2": 20000,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("_Base_All_Stat"),
                    "scaling": {
                        "func": "decay",
                        "x1": 400,
                        "x2": 20000
                    },
                    "bonusKey": "20a",
                    "investmentReq": 0
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 1000,
                        "x2": 20000,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("_Base_All_Efficiency"),
                    "scaling": {
                        "func": "decay",
                        "x1": 1000,
                        "x2": 20000
                    },
                    "bonusKey": "20b",
                    "investmentReq": 99.9
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 100,
                        "x2": 20000,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_All_Skills_exp"),
                    "scaling": {
                        "func": "decay",
                        "x1": 100,
                        "x2": 20000
                    },
                    "bonusKey": "20c",
                    "investmentReq": 299.9
                }
            ],
            "maxLevel": 100000.1,
            "mostBoxes": 100000,
            "atMost": [
                333.3333333333333,
                833.1943286071727,
                83.29156223893067
            ]
        }),
        new PostOfficeBoxRowBase(21, <PostOfficeBoxRowModel>{
            "name": new GameText("Scurvy_C'arr'ate"),
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 8,
                        "x2": 400,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_afk_counts_for_sailing"),
                    "scaling": {
                        "func": "decay",
                        "x1": 8,
                        "x2": 400
                    },
                    "bonusKey": "21a",
                    "investmentReq": 0
                },
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 0.2,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("_AGI"),
                    "scaling": {
                        "func": "add",
                        "x1": 0.2,
                        "x2": 0
                    },
                    "bonusKey": "21b",
                    "investmentReq": 49.9
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 25,
                        "x2": 400,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Total_Damage"),
                    "scaling": {
                        "func": "decay",
                        "x1": 25,
                        "x2": 400
                    },
                    "bonusKey": "21c",
                    "investmentReq": 199.9
                }
            ],
            "maxLevel": 800.1,
            "mostBoxes": 800,
            "atMost": [
                5.333333333333333,
                150,
                15
            ]
        }),
        new PostOfficeBoxRowBase(22, <PostOfficeBoxRowModel>{
            "name": new GameText("Box_of_Gosh"),
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 75,
                        "x2": 400,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Divinity_EXP"),
                    "scaling": {
                        "func": "decay",
                        "x1": 75,
                        "x2": 400
                    },
                    "bonusKey": "22a",
                    "investmentReq": 0
                },
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 0.2,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("_WIS"),
                    "scaling": {
                        "func": "add",
                        "x1": 0.2,
                        "x2": 0
                    },
                    "bonusKey": "22b",
                    "investmentReq": 49.9
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 30,
                        "x2": 400,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Divinity_Gain"),
                    "scaling": {
                        "func": "decay",
                        "x1": 30,
                        "x2": 400
                    },
                    "bonusKey": "22c",
                    "investmentReq": 199.9
                }
            ],
            "maxLevel": 800.1,
            "mostBoxes": 800,
            "atMost": [
                50,
                150,
                18
            ]
        }),
        new PostOfficeBoxRowBase(23, <PostOfficeBoxRowModel>{
            "name": new GameText("Gaming_Lootcrate"),
            "bonuses": [
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 14,
                        "x2": 400,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_afk_counts_for_gaming"),
                    "scaling": {
                        "func": "decay",
                        "x1": 14,
                        "x2": 400
                    },
                    "bonusKey": "23a",
                    "investmentReq": 0
                },
                {
                    "bonusCurve": {
                        "kind": "add",
                        "per": 0.2,
                        "base": 0,
                        "every": 0,
                        "x1": 0,
                        "x2": 0,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("_STR"),
                    "scaling": {
                        "func": "add",
                        "x1": 0.2,
                        "x2": 0
                    },
                    "bonusKey": "23b",
                    "investmentReq": 49.9
                },
                {
                    "bonusCurve": {
                        "kind": "decay",
                        "per": 0,
                        "base": 0,
                        "every": 0,
                        "x1": 25,
                        "x2": 400,
                        "round": "",
                        "formula": ""
                    },
                    "bonus": new GameText("%_Total_Damage"),
                    "scaling": {
                        "func": "decay",
                        "x1": 25,
                        "x2": 400
                    },
                    "bonusKey": "23c",
                    "investmentReq": 199.9
                }
            ],
            "maxLevel": 800.1,
            "mostBoxes": 800,
            "atMost": [
                9.333333333333334,
                150,
                15
            ]
        })    
]
}
