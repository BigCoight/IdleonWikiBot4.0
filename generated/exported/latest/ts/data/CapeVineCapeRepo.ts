import { StandBonusModel } from '../model/standBonusModel';
import { StandItemModel } from '../model/standItemModel';

export class StandItemBase { constructor(public index: number, public data: StandItemModel) { } }



export const initCapeVineCapeRepo = () => {
    return [    
        new StandItemBase(0, <StandItemModel>{
            "item": "EquipmentCape0",
            "displayName": "Angel Wings",
            "bonuses": [
                {
                    "bonus": "%_ALL_AFK_GAIN",
                    "value": 11,
                    "words": "% All Afk Gain"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(1, <StandItemModel>{
            "item": "EquipmentCape1",
            "displayName": "Lava Wings",
            "bonuses": [
                {
                    "bonus": "%_AWESOME",
                    "value": 100,
                    "words": "% Awesome"
                },
                {
                    "bonus": "%_EPIC",
                    "value": 100,
                    "words": "% Epic"
                }
            ],
            "autoDeposit": false
        }),
        new StandItemBase(2, <StandItemModel>{
            "item": "EquipmentCape2",
            "displayName": "Easter Egg Backpack",
            "bonuses": [
                {
                    "bonus": "%_TOTAL_DAMAGE",
                    "value": 10,
                    "words": "% Total Damage"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(3, <StandItemModel>{
            "item": "EquipmentCape3",
            "displayName": "Radiant Amarok Backstabber",
            "bonuses": [
                {
                    "bonus": "%_DEFENCE",
                    "value": 10,
                    "words": "% Defence"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(4, <StandItemModel>{
            "item": "EquipmentCape4",
            "displayName": "Gilded Efaunt Dislodged Tusks",
            "bonuses": [
                {
                    "bonus": "%_SKILL_EFFICIENCY",
                    "value": 10,
                    "words": "% Skill Efficiency"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(5, <StandItemModel>{
            "item": "EquipmentCape5",
            "displayName": "Blighted Chizoar Shard Cape",
            "bonuses": [
                {
                    "bonus": "%_TOTAL_DAMAGE",
                    "value": 8,
                    "words": "% Total Damage"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(6, <StandItemModel>{
            "item": "EquipmentCape6",
            "displayName": "Cascading Scaled Cape of Krieg",
            "bonuses": [
                {
                    "bonus": "%_ALL_STATS",
                    "value": 6,
                    "words": "% All Stats"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(7, <StandItemModel>{
            "item": "EquipmentCape7",
            "displayName": "Molten Cloak",
            "bonuses": [
                {
                    "bonus": "%_DROP_RATE",
                    "value": 30,
                    "words": "% Drop Rate"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(8, <StandItemModel>{
            "item": "EquipmentCape8",
            "displayName": "Giant Rose",
            "bonuses": [
                {
                    "bonus": "%_ALL_AFK_GAIN",
                    "value": 7,
                    "words": "% All Afk Gain"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(9, <StandItemModel>{
            "item": "EquipmentCape9",
            "displayName": "Giant Violet",
            "bonuses": [
                {
                    "bonus": "%_ALL_STATS",
                    "value": 10,
                    "words": "% All Stats"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(10, <StandItemModel>{
            "item": "EquipmentCape10",
            "displayName": "Giant Starflower",
            "bonuses": [
                {
                    "bonus": "%_ALL_AFK_GAIN",
                    "value": 13,
                    "words": "% All Afk Gain"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(11, <StandItemModel>{
            "item": "EquipmentCape11",
            "displayName": "Riftwalker Wings",
            "bonuses": [
                {
                    "bonus": "%_TOTAL_DAMAGE",
                    "value": 20,
                    "words": "% Total Damage"
                },
                {
                    "bonus": "%_ALL_AFK_GAIN",
                    "value": 4,
                    "words": "% All Afk Gain"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(12, <StandItemModel>{
            "item": "EquipmentCape12",
            "displayName": "Blooming Vine",
            "bonuses": [
                {
                    "bonus": "%_XP_FROM_MONSTERS",
                    "value": 50,
                    "words": "% XP From Monsters"
                },
                {
                    "bonus": "%_SKILL_EXP",
                    "value": 50,
                    "words": "% Skill Exp"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(13, <StandItemModel>{
            "item": "EquipmentCape13",
            "displayName": "Eternal Flames of The Divine",
            "bonuses": [
                {
                    "bonus": "%_SKILL_EXP",
                    "value": 40,
                    "words": "% Skill Exp"
                },
                {
                    "bonus": "%_ALL_AFK_GAIN",
                    "value": 3,
                    "words": "% All Afk Gain"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(14, <StandItemModel>{
            "item": "EquipmentCape14",
            "displayName": "Phoenix Wings",
            "bonuses": [
                {
                    "bonus": "%_DAMAGE_MULTI",
                    "value": 50,
                    "words": "% Damage Multi"
                },
                {
                    "bonus": "%_MONEY",
                    "value": 60,
                    "words": "% Money"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(15, <StandItemModel>{
            "item": "EquipmentCape15",
            "displayName": "Giant Nightshade",
            "bonuses": [
                {
                    "bonus": "%_XP_FROM_MONSTERS",
                    "value": 15,
                    "words": "% XP From Monsters"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(16, <StandItemModel>{
            "item": "EquipmentCape16",
            "displayName": "Timeless Watch",
            "bonuses": [
                {
                    "bonus": "%_ALL_AFK_GAIN",
                    "value": 40,
                    "words": "% All Afk Gain"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(17, <StandItemModel>{
            "item": "EquipmentCape17",
            "displayName": "Gilded Emperor Wings",
            "bonuses": [
                {
                    "bonus": "%_CLASS_EXP_MULTI",
                    "value": 25,
                    "words": "% Class Exp Multi"
                },
                {
                    "bonus": "%_DROP_RATE",
                    "value": 10,
                    "words": "% Drop Rate"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(18, <StandItemModel>{
            "item": "EquipmentCape18",
            "displayName": "Chains of the Gilded Vaultguard",
            "bonuses": [
                {
                    "bonus": "%_CLASS_EXP_MULTI",
                    "value": 100,
                    "words": "% Class Exp Multi"
                },
                {
                    "bonus": "%_DROP_RATE_MULTI",
                    "value": 40,
                    "words": "% Drop Rate Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(19, <StandItemModel>{
            "item": "EquipmentCape19",
            "displayName": "Dragonroll Mantlepiece",
            "bonuses": [
                {
                    "bonus": "%_MORE_KILLS",
                    "value": 100,
                    "words": "% More Kills"
                },
                {
                    "bonus": "%_BIGGER_DAMAGE",
                    "value": 100,
                    "words": "% Bigger Damage"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(20, <StandItemModel>{
            "item": "EquipmentCape20",
            "displayName": "Beeg Egg",
            "bonuses": [
                {
                    "bonus": "%_BIGGER_DAMAGE",
                    "value": 300,
                    "words": "% Bigger Damage"
                },
                {
                    "bonus": "%_AFK_GAINS_MULTI",
                    "value": 10,
                    "words": "% Afk Gains Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(21, <StandItemModel>{
            "item": "EquipmentCape21",
            "displayName": "Crystal Crescent",
            "bonuses": [
                {
                    "bonus": "%_CLASS_EXP_MULTI",
                    "value": 200,
                    "words": "% Class Exp Multi"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(22, <StandItemModel>{
            "item": "EquipmentCape22",
            "displayName": "Bladed Rucksack",
            "bonuses": [
                {
                    "bonus": "%_BIGGER_DAMAGE",
                    "value": 500,
                    "words": "% Bigger Damage"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(23, <StandItemModel>{
            "item": "EquipmentCape23",
            "displayName": "Lovely Balloon",
            "bonuses": [
                {
                    "bonus": "%_DROP_RATE",
                    "value": 250,
                    "words": "% Drop Rate"
                }
            ],
            "autoDeposit": true
        }),
        new StandItemBase(24, <StandItemModel>{
            "item": "EquipmentCape24",
            "displayName": "Haven Pickaxe",
            "bonuses": [
                {
                    "bonus": "%_MINING_XP_MULTI",
                    "value": 300,
                    "words": "% Mining XP Multi"
                }
            ],
            "autoDeposit": true
        })    
]
}
