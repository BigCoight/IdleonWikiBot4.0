import { StandBonusModel } from '../model/standBonusModel';
import { StandItemModel } from '../model/standItemModel';

export class StandItemBase { constructor(public index: number, public data: StandItemModel) { } }



export const initCapeVineCapeRepo = () => {
    return [    
        new StandItemBase(0, <StandItemModel>{
            "item": "EquipmentCape0",
            "displayName": "Angel Wings",
            "weaponPower": 5,
            "strength": 0,
            "agility": 0,
            "wisdom": 0,
            "luck": 5,
            "defence": 10,
            "bonus1Value": 11,
            "bonus1Words": "% All Afk Gain",
            "bonus2Value": undefined,
            "bonus2Words": undefined,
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
            "weaponPower": 50,
            "strength": 0,
            "agility": 0,
            "wisdom": 0,
            "luck": 0,
            "defence": 11,
            "bonus1Value": 100,
            "bonus1Words": "% Awesome",
            "bonus2Value": 100,
            "bonus2Words": "% Epic",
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
            "weaponPower": 0,
            "strength": 5,
            "agility": 5,
            "wisdom": 5,
            "luck": 0,
            "defence": 10,
            "bonus1Value": 10,
            "bonus1Words": "% Total Damage",
            "bonus2Value": undefined,
            "bonus2Words": undefined,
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
            "weaponPower": 0,
            "strength": 0,
            "agility": 0,
            "wisdom": 0,
            "luck": 0,
            "defence": 50,
            "bonus1Value": 10,
            "bonus1Words": "% Defence",
            "bonus2Value": undefined,
            "bonus2Words": undefined,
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
            "weaponPower": 0,
            "strength": 15,
            "agility": 15,
            "wisdom": 15,
            "luck": 0,
            "defence": 0,
            "bonus1Value": 10,
            "bonus1Words": "% Skill Efficiency",
            "bonus2Value": undefined,
            "bonus2Words": undefined,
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
            "weaponPower": 3,
            "strength": 0,
            "agility": 0,
            "wisdom": 0,
            "luck": 0,
            "defence": 0,
            "bonus1Value": 8,
            "bonus1Words": "% Total Damage",
            "bonus2Value": undefined,
            "bonus2Words": undefined,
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
            "weaponPower": 1,
            "strength": 10,
            "agility": 10,
            "wisdom": 10,
            "luck": 10,
            "defence": 0,
            "bonus1Value": 6,
            "bonus1Words": "% All Stats",
            "bonus2Value": undefined,
            "bonus2Words": undefined,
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
            "weaponPower": 6,
            "strength": 0,
            "agility": 0,
            "wisdom": 0,
            "luck": 0,
            "defence": 5,
            "bonus1Value": 30,
            "bonus1Words": "% Drop Rate",
            "bonus2Value": undefined,
            "bonus2Words": undefined,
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
            "weaponPower": 2,
            "strength": 0,
            "agility": 0,
            "wisdom": 0,
            "luck": 0,
            "defence": 10,
            "bonus1Value": 7,
            "bonus1Words": "% All Afk Gain",
            "bonus2Value": undefined,
            "bonus2Words": undefined,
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
            "weaponPower": 4,
            "strength": 0,
            "agility": 0,
            "wisdom": 0,
            "luck": 0,
            "defence": 10,
            "bonus1Value": 10,
            "bonus1Words": "% All Stats",
            "bonus2Value": undefined,
            "bonus2Words": undefined,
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
            "weaponPower": 6,
            "strength": 0,
            "agility": 0,
            "wisdom": 0,
            "luck": 0,
            "defence": 10,
            "bonus1Value": 13,
            "bonus1Words": "% All Afk Gain",
            "bonus2Value": undefined,
            "bonus2Words": undefined,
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
            "weaponPower": 25,
            "strength": 30,
            "agility": 30,
            "wisdom": 30,
            "luck": 30,
            "defence": 60,
            "bonus1Value": 20,
            "bonus1Words": "% Total Damage",
            "bonus2Value": 4,
            "bonus2Words": "% All Afk Gain",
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
            "weaponPower": 15,
            "strength": 12,
            "agility": 12,
            "wisdom": 12,
            "luck": 12,
            "defence": 30,
            "bonus1Value": 50,
            "bonus1Words": "% XP From Monsters",
            "bonus2Value": 50,
            "bonus2Words": "% Skill Exp",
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
            "weaponPower": 5,
            "strength": 11,
            "agility": 11,
            "wisdom": 11,
            "luck": 11,
            "defence": 25,
            "bonus1Value": 40,
            "bonus1Words": "% Skill Exp",
            "bonus2Value": 3,
            "bonus2Words": "% All Afk Gain",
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
            "weaponPower": 30,
            "strength": 40,
            "agility": 40,
            "wisdom": 40,
            "luck": 40,
            "defence": 0,
            "bonus1Value": 50,
            "bonus1Words": "% Damage Multi",
            "bonus2Value": 60,
            "bonus2Words": "% Money",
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
            "weaponPower": 5,
            "strength": 2,
            "agility": 2,
            "wisdom": 2,
            "luck": 0,
            "defence": 0,
            "bonus1Value": 15,
            "bonus1Words": "% XP From Monsters",
            "bonus2Value": undefined,
            "bonus2Words": undefined,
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
            "weaponPower": 20,
            "strength": 50,
            "agility": 50,
            "wisdom": 50,
            "luck": 50,
            "defence": 0,
            "bonus1Value": 40,
            "bonus1Words": "% All Afk Gain",
            "bonus2Value": undefined,
            "bonus2Words": undefined,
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
            "weaponPower": 8,
            "strength": 15,
            "agility": 15,
            "wisdom": 15,
            "luck": 15,
            "defence": 0,
            "bonus1Value": 25,
            "bonus1Words": "% Class Exp Multi",
            "bonus2Value": 10,
            "bonus2Words": "% Drop Rate",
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
            "weaponPower": 30,
            "strength": 10,
            "agility": 10,
            "wisdom": 10,
            "luck": 30,
            "defence": 25,
            "bonus1Value": 100,
            "bonus1Words": "% Class Exp Multi",
            "bonus2Value": 40,
            "bonus2Words": "% Drop Rate Multi",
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
            "weaponPower": 30,
            "strength": 0,
            "agility": 0,
            "wisdom": 0,
            "luck": 50,
            "defence": 10,
            "bonus1Value": 100,
            "bonus1Words": "% More Kills",
            "bonus2Value": 100,
            "bonus2Words": "% Bigger Damage",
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
            "weaponPower": 30,
            "strength": 0,
            "agility": 0,
            "wisdom": 0,
            "luck": 0,
            "defence": 0,
            "bonus1Value": 300,
            "bonus1Words": "% Bigger Damage",
            "bonus2Value": 10,
            "bonus2Words": "% Afk Gains Multi",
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
            "weaponPower": 30,
            "strength": 0,
            "agility": 0,
            "wisdom": 0,
            "luck": 0,
            "defence": 0,
            "bonus1Value": 200,
            "bonus1Words": "% Class Exp Multi",
            "bonus2Value": undefined,
            "bonus2Words": undefined,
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
            "weaponPower": 50,
            "strength": 0,
            "agility": 0,
            "wisdom": 0,
            "luck": 0,
            "defence": 0,
            "bonus1Value": 500,
            "bonus1Words": "% Bigger Damage",
            "bonus2Value": undefined,
            "bonus2Words": undefined,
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
            "weaponPower": 20,
            "strength": 0,
            "agility": 0,
            "wisdom": 0,
            "luck": 0,
            "defence": 0,
            "bonus1Value": 250,
            "bonus1Words": "% Drop Rate",
            "bonus2Value": undefined,
            "bonus2Words": undefined,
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
            "weaponPower": 10,
            "strength": 0,
            "agility": 0,
            "wisdom": 0,
            "luck": 0,
            "defence": 0,
            "bonus1Value": 300,
            "bonus1Words": "% Mining XP Multi",
            "bonus2Value": undefined,
            "bonus2Words": undefined,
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
