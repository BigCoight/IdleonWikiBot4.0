import { ComponentKindEnum } from '../enum/componentKindEnum';
import { BuildingModel } from '../model/buildingModel';
import { ComponentModel } from '../model/componentModel';

export class BuildingBase { constructor(public index: number, public data: BuildingModel) { } }



export const initBuildingRepo = () => {
    return [    
        new BuildingBase(0, <BuildingModel>{
            "name": "3D Printer",
            "description": "Using the new Star Talent (on the 2nd tab of Star Talents), you can collect samples to start printing resources! @ Current Bonuses: @ $ Player Slots Unlocked",
            "bonus": "",
            "levelUpReq": [
                {
                    "item": "Refinery1",
                    "quantity": 3,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 11,
            "costIncrement": 1,
            "bonusIncrement": [
                1,
                30
            ],
            "misc": 10
        }),
        new BuildingBase(1, <BuildingModel>{
            "name": "Talent Book Library",
            "description": "Relive your youth by checking out books, and further relive your youth by never returning them! Instead, use them to boost your talent max levels. @ Current Bonuses: @ +{% Checkout Refresh Speed",
            "bonus": "",
            "levelUpReq": [
                {
                    "item": "Refinery1",
                    "quantity": 6,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 101,
            "costIncrement": 1.18,
            "bonusIncrement": [
                5,
                30
            ],
            "misc": 201
        }),
        new BuildingBase(2, <BuildingModel>{
            "name": "Death Note",
            "description": "Defeat TONS of monsters to boost your Multikill Rate for each world. Upgrading this tower also boosts your base Multikill Bonus in all worlds. @ Current Bonuses: @ +{% Multikill Bonus",
            "bonus": "",
            "levelUpReq": [
                {
                    "item": "Refinery2",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 51,
            "costIncrement": 1.23,
            "bonusIncrement": [
                2,
                50
            ],
            "misc": 51
        }),
        new BuildingBase(3, <BuildingModel>{
            "name": "Salt Lick",
            "description": "Spend refinery salts and other World 3 Resources in return for bonuses from the hungry blobulytes! @ Current Bonuses: @ $ Available Upgrades",
            "bonus": "",
            "levelUpReq": [
                {
                    "item": "Refinery2",
                    "quantity": 20,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 11,
            "costIncrement": 2,
            "bonusIncrement": [
                1,
                30
            ],
            "misc": 10
        }),
        new BuildingBase(4, <BuildingModel>{
            "name": "Chest Space",
            "description": "Just gives more Storage Chest slots, straight up. I gotchu dawg, yeh. (Passive Upgrade) @ Current Bonuses: @ +2 Storage Chest Slots @ +{ more Storage Chest Slots",
            "bonus": "",
            "levelUpReq": [
                {
                    "item": "Refinery2",
                    "quantity": 25,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 25,
            "costIncrement": 1.27,
            "bonusIncrement": [
                2,
                30
            ],
            "misc": 25
        }),
        new BuildingBase(5, <BuildingModel>{
            "name": "Cost Cruncher",
            "description": "Reduces the resource costs of upgrading buildings. Doesn't affect 'building' phase cost (Passive Upgrade) @ Current Bonuses: @ -10% Resource Cost @ -{% more Resource Cost",
            "bonus": "",
            "levelUpReq": [
                {
                    "item": "Refinery3",
                    "quantity": 20,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 60,
            "costIncrement": 1.106,
            "bonusIncrement": [
                1,
                30
            ],
            "misc": 60
        }),
        new BuildingBase(6, <BuildingModel>{
            "name": "Trapper Drone",
            "description": "Remotely deploy AND collect traps to and from any discovered critter location! Collect-all is based on Hunter's Eagle Eye Talent. @ Current Bonuses: @ +{% Extra critters from all traps",
            "bonus": "",
            "levelUpReq": [
                {
                    "item": "Refinery3",
                    "quantity": 30,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 15,
            "costIncrement": 1.95,
            "bonusIncrement": [
                10,
                1
            ],
            "misc": 50
        }),
        new BuildingBase(7, <BuildingModel>{
            "name": "Automation Arm",
            "description": "Automate some of the more tedious actions with the flip of a switch! Let the robots do the dirty work! @ Current Bonuses: @ +{ Automated System, controlled via @ the Robotic Arm.",
            "bonus": "",
            "levelUpReq": [
                {
                    "item": "Refinery3",
                    "quantity": 50,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 5,
            "costIncrement": 4,
            "bonusIncrement": [
                1,
                1
            ],
            "misc": 5
        }),
        new BuildingBase(8, <BuildingModel>{
            "name": "Atom Collider",
            "description": "Accelerate enough material to high speeds, and you can create the first physical atoms in this pixellated world! @ Current Bonuses: @ Upgrade costs for atoms are {% cheaper (Increases every 10 lvs).",
            "bonus": "",
            "levelUpReq": [
                {
                    "item": "Refinery6",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 200,
            "costIncrement": 1.14,
            "bonusIncrement": [
                0.1,
                0.1
            ],
            "misc": 200
        }),
        new BuildingBase(9, <BuildingModel>{
            "name": "Pulse Mage",
            "description": "Zaps a single nearby monster. @ Has fast speed, and low damage. @ Current Bonuses: @ +{% Damage @ +}% Lower Upgrade Costs in Worship",
            "bonus": "",
            "levelUpReq": [
                {
                    "item": "Refinery1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 50,
            "costIncrement": 1.365,
            "bonusIncrement": [
                15,
                1.4
            ],
            "misc": 130
        }),
        new BuildingBase(10, <BuildingModel>{
            "name": "Fireball Lobber",
            "description": "Lobs exploding fireballs. @ Has medium speed, and medium damage. @ Current Bonuses: @ +{% Damage @ +}% Lower Upgrade Costs in Worship",
            "bonus": "",
            "levelUpReq": [
                {
                    "item": "Refinery1",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 50,
            "costIncrement": 1.33,
            "bonusIncrement": [
                20,
                1.5
            ],
            "misc": 130
        }),
        new BuildingBase(11, <BuildingModel>{
            "name": "Boulder Roller",
            "description": "Rolls a boulder forward. @ Has slow speed, and medium damage, but reliably hits multiple enemies. @ Current Bonuses: @ +{% Damage @ +}% Lower Upgrade Costs in Worship",
            "bonus": "",
            "levelUpReq": [
                {
                    "item": "Refinery2",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 50,
            "costIncrement": 1.276,
            "bonusIncrement": [
                25,
                1.6
            ],
            "misc": 130
        }),
        new BuildingBase(12, <BuildingModel>{
            "name": "Frozone Malone",
            "description": "Casts a wave of freezing snow. @ Has slow speed, but can stack it's effect with other Freeze Towers. @ Current Bonuses: @ +{% Range @ +}% Lower Upgrade Costs in Worship",
            "bonus": "",
            "levelUpReq": [
                {
                    "item": "Refinery2",
                    "quantity": 7,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 50,
            "costIncrement": 1.246,
            "bonusIncrement": [
                1.5,
                1.6
            ],
            "misc": 130
        }),
        new BuildingBase(13, <BuildingModel>{
            "name": "Stormcaller",
            "description": "Smites enemies with lightning @ Has super slow speed, but high damage. @ Current Bonuses: @ +{% Damage @ +}% Lower Upgrade Costs in Worship",
            "bonus": "",
            "levelUpReq": [
                {
                    "item": "Refinery3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 50,
            "costIncrement": 1.23,
            "bonusIncrement": [
                30,
                1.7
            ],
            "misc": 130
        }),
        new BuildingBase(14, <BuildingModel>{
            "name": "Party Starter",
            "description": "Confetti! @ Has no function other than its Trait Boosts. @ Current Bonuses: @ +{% Range @ +}% Lower Upgrade Costs in Worship",
            "bonus": "",
            "levelUpReq": [
                {
                    "item": "Refinery3",
                    "quantity": 9,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 50,
            "costIncrement": 1.222,
            "bonusIncrement": [
                4,
                1.7
            ],
            "misc": 130
        }),
        new BuildingBase(15, <BuildingModel>{
            "name": "Kraken Cosplayer",
            "description": "Summons eyeball defenders. @ Has slow speed, and just keeps monsters away. @ Current Bonuses: @ +{% Spawn Rate @ +}% Lower Upgrade Costs in Worship",
            "bonus": "",
            "levelUpReq": [
                {
                    "item": "Refinery4",
                    "quantity": 7,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 50,
            "costIncrement": 1.22,
            "bonusIncrement": [
                3,
                1.6
            ],
            "misc": 130
        }),
        new BuildingBase(16, <BuildingModel>{
            "name": "Poisonic Elder",
            "description": "Poisons enemies. @ Has slow speed, but great AoE for hitting large crowds of mobs. @ Current Bonuses: @ +{% Damage @ +}% Lower Upgrade Costs in Worship",
            "bonus": "",
            "levelUpReq": [
                {
                    "item": "Refinery5",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 50,
            "costIncrement": 1.21,
            "bonusIncrement": [
                15,
                1.6
            ],
            "misc": 130
        }),
        new BuildingBase(17, <BuildingModel>{
            "name": "Voidinator",
            "description": "Casts a wave of null and void, removing enemy colours. @ Current Bonuses: @ +{% Range @ +}% Lower Upgrade Costs in Worship",
            "bonus": "",
            "levelUpReq": [
                {
                    "item": "Refinery6",
                    "quantity": 20,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 50,
            "costIncrement": 1.4,
            "bonusIncrement": [
                0.7,
                0.8
            ],
            "misc": 130
        }),
        new BuildingBase(18, <BuildingModel>{
            "name": "Woodular Shrine",
            "description": "This shrine increases the Total Damage of all characters on the same map. Level it up by claiming AFK Gains on the same map. @ Current Bonuses: @ +{% Level Up Rate",
            "bonus": "",
            "levelUpReq": [
                {
                    "item": "Refinery1",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 100,
            "costIncrement": 1.16,
            "bonusIncrement": [
                10,
                30
            ],
            "misc": 200
        }),
        new BuildingBase(19, <BuildingModel>{
            "name": "Isaccian Shrine",
            "description": "This shrine increases the Max HP and Total Defence of characters on the same map. Level it up by claiming AFK Gains on the same map. @ Current Bonuses: @ +{% Level Up Rate",
            "bonus": "",
            "levelUpReq": [
                {
                    "item": "Refinery1",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 100,
            "costIncrement": 1.15,
            "bonusIncrement": [
                10,
                30
            ],
            "misc": 200
        }),
        new BuildingBase(20, <BuildingModel>{
            "name": "Crystal Shrine",
            "description": "This shrine increases Shrine Level Up Rate for all other shrines on the same map. Level it up by claiming AFK Gains on the same map. @ Current Bonuses: @ +{% Level Up Rate",
            "bonus": "",
            "levelUpReq": [
                {
                    "item": "Refinery2",
                    "quantity": 4,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 100,
            "costIncrement": 1.13,
            "bonusIncrement": [
                10,
                30
            ],
            "misc": 200
        }),
        new BuildingBase(21, <BuildingModel>{
            "name": "Pantheon Shrine",
            "description": "This shrine increases the Carry Capacity of all characters on the same map. Level it up by claiming AFK Gains on the same map. @ Current Bonuses: @ +{% Level Up Rate",
            "bonus": "",
            "levelUpReq": [
                {
                    "item": "Refinery2",
                    "quantity": 7,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 100,
            "costIncrement": 1.115,
            "bonusIncrement": [
                10,
                30
            ],
            "misc": 200
        }),
        new BuildingBase(22, <BuildingModel>{
            "name": "Clover Shrine",
            "description": "This shrine increases the Drop Rate of all characters on the same map. Level it up by claiming AFK Gains on the same map. @ Current Bonuses: @ +{% Level Up Rate",
            "bonus": "",
            "levelUpReq": [
                {
                    "item": "Refinery3",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 100,
            "costIncrement": 1.11,
            "bonusIncrement": [
                10,
                30
            ],
            "misc": 200
        }),
        new BuildingBase(23, <BuildingModel>{
            "name": "Summereading Shrine",
            "description": "This shrine increases all EXP gain for all characters on the same map. Level it up by claiming AFK Gains on the same map. @ Current Bonuses: @ +{% Level Up Rate",
            "bonus": "",
            "levelUpReq": [
                {
                    "item": "Refinery3",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 100,
            "costIncrement": 1.106,
            "bonusIncrement": [
                10,
                30
            ],
            "misc": 200
        }),
        new BuildingBase(24, <BuildingModel>{
            "name": "Crescent Shrine",
            "description": "This shrine increases Crystal and Giant Spawn chance, and Active EXP gain, of all characters on the same map. @ Current Bonuses: @ +{% Level Up Rate",
            "bonus": "",
            "levelUpReq": [
                {
                    "item": "Refinery4",
                    "quantity": 12,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 100,
            "costIncrement": 1.106,
            "bonusIncrement": [
                10,
                30
            ],
            "misc": 200
        }),
        new BuildingBase(25, <BuildingModel>{
            "name": "Undead Shrine",
            "description": "This shrine increases the Respawn rate of all monsters on the same map. @ Current Bonuses: @ +{% Level Up Rate",
            "bonus": "",
            "levelUpReq": [
                {
                    "item": "Refinery5",
                    "quantity": 14,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 100,
            "costIncrement": 1.1,
            "bonusIncrement": [
                10,
                30
            ],
            "misc": 200
        }),
        new BuildingBase(26, <BuildingModel>{
            "name": "Primordial Shrine",
            "description": "This shrine increases the AFK Gain Rate of all characters on the same map. @ Current Bonuses: @ +{% Level Up Rate",
            "bonus": "",
            "levelUpReq": [
                {
                    "item": "Refinery6",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                }
            ],
            "maxLevel": 100,
            "costIncrement": 1.09,
            "bonusIncrement": [
                10,
                30
            ],
            "misc": 200
        })    
]
}
