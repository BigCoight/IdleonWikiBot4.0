import { PostOfficeBoxModel } from '../model/postOfficeBoxModel';
import { PostOfficeUpgradeModel } from '../model/postOfficeUpgradeModel';

export class PostOfficeBoxBase { constructor(public index: number, public data: PostOfficeBoxModel) { } }



export const initPostOfficeUpgradesRepo = () => {
    return [    
        new PostOfficeBoxBase(0, <PostOfficeBoxModel>{
            "name": "Civil War Memory Box",
            "bonuses": [
                {
                    "bonus": "Base Damage",
                    "x1": 1,
                    "x2": 0,
                    "func": "add",
                    "bonusKey": "basedmg",
                    "investmentReq": 0
                },
                {
                    "bonus": "% Fight AFK Gains",
                    "x1": 13,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "fightAFK",
                    "investmentReq": 24.9
                },
                {
                    "bonus": "% Critical Chance",
                    "x1": 10,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "critchance",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1
        }),
        new PostOfficeBoxBase(1, <PostOfficeBoxModel>{
            "name": "Locally Sourced Organs",
            "bonuses": [
                {
                    "bonus": "Base Max HP",
                    "x1": 1,
                    "x2": 2,
                    "func": "intervalAdd",
                    "bonusKey": "baseHP",
                    "investmentReq": 0
                },
                {
                    "bonus": "% Max HP",
                    "x1": 0.1,
                    "x2": 0,
                    "func": "add",
                    "bonusKey": "pctHP",
                    "investmentReq": 24.9
                },
                {
                    "bonus": "% Faster Respawns",
                    "x1": 30,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "SelfHeal",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1
        }),
        new PostOfficeBoxBase(2, <PostOfficeBoxModel>{
            "name": "Magician Starterpack",
            "bonuses": [
                {
                    "bonus": "Base Max MP",
                    "x1": 1,
                    "x2": 3,
                    "func": "intervalAdd",
                    "bonusKey": "baseMP",
                    "investmentReq": 0
                },
                {
                    "bonus": "% Max MP",
                    "x1": 0.1,
                    "x2": 0,
                    "func": "add",
                    "bonusKey": "pctMP",
                    "investmentReq": 24.9
                },
                {
                    "bonus": "% Faster Cooldowns",
                    "x1": 17,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "cooldown",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1
        }),
        new PostOfficeBoxBase(3, <PostOfficeBoxModel>{
            "name": "Box of Unwanted Stats",
            "bonuses": [
                {
                    "bonus": "Base Accuracy",
                    "x1": 0.25,
                    "x2": 0,
                    "func": "add",
                    "bonusKey": "acc",
                    "investmentReq": 0
                },
                {
                    "bonus": "Base Defence",
                    "x1": 0.3,
                    "x2": 0,
                    "func": "add",
                    "bonusKey": "def",
                    "investmentReq": 24.9
                },
                {
                    "bonus": "% Monster EXP",
                    "x1": 29,
                    "x2": 170,
                    "func": "decay",
                    "bonusKey": "monsterExp",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1
        }),
        new PostOfficeBoxBase(4, <PostOfficeBoxModel>{
            "name": "Dwarven Supplies",
            "bonuses": [
                {
                    "bonus": "% Mining Efficiency",
                    "x1": 50,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "MinEffPct",
                    "investmentReq": 0
                },
                {
                    "bonus": "% Prowess Effect",
                    "x1": 40,
                    "x2": 150,
                    "func": "decay",
                    "bonusKey": "MinProw",
                    "investmentReq": 24.9
                },
                {
                    "bonus": "% Mining AFK Gain",
                    "x1": 15,
                    "x2": 175,
                    "func": "decay",
                    "bonusKey": "MinAFK",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1
        }),
        new PostOfficeBoxBase(5, <PostOfficeBoxModel>{
            "name": "Blacksmith Box",
            "bonuses": [
                {
                    "bonus": "% Smithing EXP",
                    "x1": 50,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "SmithExp",
                    "investmentReq": 0
                },
                {
                    "bonus": "% Production Speed",
                    "x1": 75,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "ProdSpd",
                    "investmentReq": 24.9
                },
                {
                    "bonus": "% to Craft +1 Slot",
                    "x1": 30,
                    "x2": 150,
                    "func": "decay",
                    "bonusKey": "OneSlot",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1
        }),
        new PostOfficeBoxBase(6, <PostOfficeBoxModel>{
            "name": "Taped Up Timber",
            "bonuses": [
                {
                    "bonus": "% Choppin Efficiency",
                    "x1": 50,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "ChopEffPct",
                    "investmentReq": 0
                },
                {
                    "bonus": "% Prowess Effect",
                    "x1": 40,
                    "x2": 150,
                    "func": "decay",
                    "bonusKey": "ChopProw",
                    "investmentReq": 24.9
                },
                {
                    "bonus": "% Choppin AFK Gain",
                    "x1": 15,
                    "x2": 175,
                    "func": "decay",
                    "bonusKey": "ChopAFK",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1
        }),
        new PostOfficeBoxBase(7, <PostOfficeBoxModel>{
            "name": "Carepack From Mum",
            "bonuses": [
                {
                    "bonus": "% Not Consume Food",
                    "x1": 23,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "NonConsume",
                    "investmentReq": 0
                },
                {
                    "bonus": "% Health Food Effect",
                    "x1": 30,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "HealthFoodEffect",
                    "investmentReq": 24.9
                },
                {
                    "bonus": "% Boost Food Effect",
                    "x1": 30,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "PowerFoodEffect",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1
        }),
        new PostOfficeBoxBase(8, <PostOfficeBoxModel>{
            "name": "Sealed Fishheads",
            "bonuses": [
                {
                    "bonus": "% Fishin Efficiency",
                    "x1": 50,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "FishEffPct",
                    "investmentReq": 0
                },
                {
                    "bonus": "% Prowess Effect",
                    "x1": 40,
                    "x2": 150,
                    "func": "decay",
                    "bonusKey": "FishProw",
                    "investmentReq": 24.9
                },
                {
                    "bonus": "% Fishin AFK Gain",
                    "x1": 15,
                    "x2": 175,
                    "func": "decay",
                    "bonusKey": "FishAFK",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1
        }),
        new PostOfficeBoxBase(9, <PostOfficeBoxModel>{
            "name": "Potion Package",
            "bonuses": [
                {
                    "bonus": "% Brewing Speed",
                    "x1": 70,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "BrewSpeed",
                    "investmentReq": 0
                },
                {
                    "bonus": "% Alchemy EXP",
                    "x1": 60,
                    "x2": 150,
                    "func": "decay",
                    "bonusKey": "AlchEXP",
                    "investmentReq": 24.9
                },
                {
                    "bonus": "Cranium Cook Time",
                    "x1": 0.1,
                    "x2": 0,
                    "func": "add",
                    "bonusKey": "CookTime",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1
        }),
        new PostOfficeBoxBase(10, <PostOfficeBoxModel>{
            "name": "Bug Hunting Supplies",
            "bonuses": [
                {
                    "bonus": "% Catchin Efficiency",
                    "x1": 50,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "CatchEffPct",
                    "investmentReq": 0
                },
                {
                    "bonus": "% Prowess Effect",
                    "x1": 40,
                    "x2": 150,
                    "func": "decay",
                    "bonusKey": "CatchProw",
                    "investmentReq": 24.9
                },
                {
                    "bonus": "% Catchin AFK Gain",
                    "x1": 15,
                    "x2": 175,
                    "func": "decay",
                    "bonusKey": "CatchAFK",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1
        }),
        new PostOfficeBoxBase(11, <PostOfficeBoxModel>{
            "name": "Non Predatory Loot Box",
            "bonuses": [
                {
                    "bonus": "% Drop Rate",
                    "x1": 50,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "DropRate",
                    "investmentReq": 0
                },
                {
                    "bonus": "LUK",
                    "x1": 0.25,
                    "x2": 0,
                    "func": "add",
                    "bonusKey": "LUK",
                    "investmentReq": 24.9
                },
                {
                    "bonus": "% Crystal Mob Spawn",
                    "x1": 65,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "CrystalSpawn",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1
        }),
        new PostOfficeBoxBase(12, <PostOfficeBoxModel>{
            "name": "Deaths Storage Unit",
            "bonuses": [
                {
                    "bonus": "Weapon Power",
                    "x1": 22,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "12a",
                    "investmentReq": 0
                },
                {
                    "bonus": "% Basic Atk Speed",
                    "x1": 15,
                    "x2": 150,
                    "func": "decay",
                    "bonusKey": "12b",
                    "investmentReq": 24.9
                },
                {
                    "bonus": "% Total Damage",
                    "x1": 15,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "12c",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1
        }),
        new PostOfficeBoxBase(13, <PostOfficeBoxModel>{
            "name": "Utilitarian Capsule",
            "bonuses": [
                {
                    "bonus": "% Printer Sample Size",
                    "x1": 5,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "13a",
                    "investmentReq": 0
                },
                {
                    "bonus": "% Multikill per Tier",
                    "x1": 15,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "13b",
                    "investmentReq": 24.9
                },
                {
                    "bonus": "% Cash from Mobs",
                    "x1": 39,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "13c",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1
        }),
        new PostOfficeBoxBase(14, <PostOfficeBoxModel>{
            "name": "Lazzzy Lootcrate",
            "bonuses": [
                {
                    "bonus": "% 2X AFK XP chance",
                    "x1": 30,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "14a",
                    "investmentReq": 0
                },
                {
                    "bonus": "% AFK exp if 36hr+",
                    "x1": 35,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "14b",
                    "investmentReq": 24.9
                },
                {
                    "bonus": "% AFK Cash if 36hr+",
                    "x1": 35,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "14c",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1
        }),
        new PostOfficeBoxBase(15, <PostOfficeBoxModel>{
            "name": "Science Spare Parts",
            "bonuses": [
                {
                    "bonus": "Lab Efficiency",
                    "x1": 4,
                    "x2": 0,
                    "func": "add",
                    "bonusKey": "15a",
                    "investmentReq": 0
                },
                {
                    "bonus": "% Lab EXP gain",
                    "x1": 40,
                    "x2": 150,
                    "func": "decay",
                    "bonusKey": "15b",
                    "investmentReq": 24.9
                },
                {
                    "bonus": "Base LUK",
                    "x1": 30,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "15c",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1
        }),
        new PostOfficeBoxBase(16, <PostOfficeBoxModel>{
            "name": "Trapping Lockbox",
            "bonuses": [
                {
                    "bonus": "% Trapping Efficiency",
                    "x1": 50,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "16a",
                    "investmentReq": 0
                },
                {
                    "bonus": "% Trapping EXP",
                    "x1": 50,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "16b",
                    "investmentReq": 24.9
                },
                {
                    "bonus": "% Critters Trapped",
                    "x1": 45,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "16c",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1
        }),
        new PostOfficeBoxBase(17, <PostOfficeBoxModel>{
            "name": "Construction Container",
            "bonuses": [
                {
                    "bonus": "% Base Build Rate",
                    "x1": 0.25,
                    "x2": 0,
                    "func": "add",
                    "bonusKey": "17a",
                    "investmentReq": 0
                },
                {
                    "bonus": "% Shrine Charge Rate",
                    "x1": 75,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "17b",
                    "investmentReq": 24.9
                },
                {
                    "bonus": "% Construction EXP",
                    "x1": 0.5,
                    "x2": 0,
                    "func": "add",
                    "bonusKey": "17c",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1
        }),
        new PostOfficeBoxBase(18, <PostOfficeBoxModel>{
            "name": "Crate of the Creator",
            "bonuses": [
                {
                    "bonus": "% Worship Efficiency",
                    "x1": 50,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "18a",
                    "investmentReq": 0
                },
                {
                    "bonus": "% Max Charge",
                    "x1": 200,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "18b",
                    "investmentReq": 24.9
                },
                {
                    "bonus": "Starting Worship Pts",
                    "x1": 90,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "18c",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1
        }),
        new PostOfficeBoxBase(19, <PostOfficeBoxModel>{
            "name": "Chefs Essentials",
            "bonuses": [
                {
                    "bonus": "Cooking Efficiency",
                    "x1": 4,
                    "x2": 0,
                    "func": "add",
                    "bonusKey": "19a",
                    "investmentReq": 0
                },
                {
                    "bonus": "% Cooking EXP gain",
                    "x1": 60,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "19b",
                    "investmentReq": 24.9
                },
                {
                    "bonus": "% for 2x Ladle Drop",
                    "x1": 88,
                    "x2": 200,
                    "func": "decay",
                    "bonusKey": "19c",
                    "investmentReq": 99.9
                }
            ],
            "maxLevel": 400.1
        }),
        new PostOfficeBoxBase(20, <PostOfficeBoxModel>{
            "name": "Myriad Crate",
            "bonuses": [
                {
                    "bonus": "Base All Stat",
                    "x1": 400,
                    "x2": 20000,
                    "func": "decay",
                    "bonusKey": "20a",
                    "investmentReq": 0
                },
                {
                    "bonus": "Base All Efficiency",
                    "x1": 1000,
                    "x2": 20000,
                    "func": "decay",
                    "bonusKey": "20b",
                    "investmentReq": 99.9
                },
                {
                    "bonus": "% All Skills exp",
                    "x1": 100,
                    "x2": 20000,
                    "func": "decay",
                    "bonusKey": "20c",
                    "investmentReq": 299.9
                }
            ],
            "maxLevel": 100000.1
        }),
        new PostOfficeBoxBase(21, <PostOfficeBoxModel>{
            "name": "Scurvy C'arr'ate",
            "bonuses": [
                {
                    "bonus": "% afk counts for sailing",
                    "x1": 8,
                    "x2": 400,
                    "func": "decay",
                    "bonusKey": "21a",
                    "investmentReq": 0
                },
                {
                    "bonus": "AGI",
                    "x1": 0.2,
                    "x2": 0,
                    "func": "add",
                    "bonusKey": "21b",
                    "investmentReq": 49.9
                },
                {
                    "bonus": "% Total Damage",
                    "x1": 25,
                    "x2": 400,
                    "func": "decay",
                    "bonusKey": "21c",
                    "investmentReq": 199.9
                }
            ],
            "maxLevel": 800.1
        }),
        new PostOfficeBoxBase(22, <PostOfficeBoxModel>{
            "name": "Box of Gosh",
            "bonuses": [
                {
                    "bonus": "% Divinity EXP",
                    "x1": 75,
                    "x2": 400,
                    "func": "decay",
                    "bonusKey": "22a",
                    "investmentReq": 0
                },
                {
                    "bonus": "WIS",
                    "x1": 0.2,
                    "x2": 0,
                    "func": "add",
                    "bonusKey": "22b",
                    "investmentReq": 49.9
                },
                {
                    "bonus": "% Divinity Gain",
                    "x1": 30,
                    "x2": 400,
                    "func": "decay",
                    "bonusKey": "22c",
                    "investmentReq": 199.9
                }
            ],
            "maxLevel": 800.1
        }),
        new PostOfficeBoxBase(23, <PostOfficeBoxModel>{
            "name": "Gaming Lootcrate",
            "bonuses": [
                {
                    "bonus": "% afk counts for gaming",
                    "x1": 14,
                    "x2": 400,
                    "func": "decay",
                    "bonusKey": "23a",
                    "investmentReq": 0
                },
                {
                    "bonus": "STR",
                    "x1": 0.2,
                    "x2": 0,
                    "func": "add",
                    "bonusKey": "23b",
                    "investmentReq": 49.9
                },
                {
                    "bonus": "% Total Damage",
                    "x1": 25,
                    "x2": 400,
                    "func": "decay",
                    "bonusKey": "23c",
                    "investmentReq": 199.9
                }
            ],
            "maxLevel": 800.1
        })    
]
}
