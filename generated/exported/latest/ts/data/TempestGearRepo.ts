import { GameText } from '../model/gameText';
import { RollModel } from '../model/rollModel';
import { StatRangeModel } from '../model/statRangeModel';
import { TempestGearModel } from '../model/tempestGearModel';
import { TempestMapModel } from '../model/tempestMapModel';

export class TempestGearBase { constructor(public index: number, public data: TempestGearModel) { } }



export const initTempestGearRepo = () => {
    return [    
        new TempestGearBase(0, <TempestGearModel>{
            "item": "EquipmentBowsTempest0",
            "name": new GameText("Tempest Bow of Dust"),
            "kind": "weapon",
            "misc": "20% Extra Dust",
            "maps": {
                "least": 8,
                "most": 321
            },
            "slots": 5,
            "weaponPower": {
                "least": 15,
                "most": 87
            },
            "miscBonus": {
                "least": 15,
                "most": 50
            },
            "stone": "StoneTempestB2",
            "stonedWeaponPower": {
                "least": 75,
                "most": 147
            },
            "stonedMiscBonus": {
                "least": 265,
                "most": 300
            },
            "powerRoll": {
                "stat": "Weapon_Power",
                "low": -5,
                "high": 25,
                "top": 1,
                "power": 15,
                "times": 7,
                "per": 50
            },
            "miscRoll": {
                "stat": "UQ1val",
                "low": -5,
                "high": 30,
                "top": 1,
                "power": 15,
                "times": 0,
                "per": 1
            },
            "basePower": 20,
            "baseMisc": 20,
            "stoneName": new GameText("Tempest Bow Stone 10 PCT"),
            "stonePower": 12,
            "stoneMisc": 50,
            "onMaps": [
                {
                    "number": 8,
                    "name": new GameText("Ploppy_Sewers"),
                    "world": "Blunder Hills"
                },
                {
                    "number": 27,
                    "name": new GameText("Encroaching_Forest_Villas"),
                    "world": "Blunder Hills"
                },
                {
                    "number": 38,
                    "name": new GameText("Meel's_Crypt"),
                    "world": "Blunder Hills"
                },
                {
                    "number": 103,
                    "name": new GameText("Snowfield_Outskirts"),
                    "world": "Frostbite Tundra"
                },
                {
                    "number": 106,
                    "name": new GameText("Mamooooth_Mountain"),
                    "world": "Frostbite Tundra"
                },
                {
                    "number": 166,
                    "name": new GameText("The_Rift"),
                    "world": "Hyperion Nebula"
                },
                {
                    "number": 201,
                    "name": new GameText("Naut_Sake_Perimeter"),
                    "world": "Smolderin' Plateau"
                },
                {
                    "number": 212,
                    "name": new GameText("Crawly_Catacombs"),
                    "world": "Smolderin' Plateau"
                },
                {
                    "number": 252,
                    "name": new GameText("Picnic_Bridgeways"),
                    "world": "Spirited Valley"
                },
                {
                    "number": 319,
                    "name": new GameText("Jellofish_Fields"),
                    "world": "Shimmerfin Deep"
                },
                {
                    "number": 321,
                    "name": new GameText("Trench_Precipice"),
                    "world": "Shimmerfin Deep"
                }
            ]
        }),
        new TempestGearBase(1, <TempestGearModel>{
            "item": "EquipmentBowsTempest1",
            "name": new GameText("Tempest Bow of Ice"),
            "kind": "weapon",
            "misc": "25% Ice Element Dmg",
            "maps": {
                "least": 1,
                "most": 255
            },
            "slots": 5,
            "weaponPower": {
                "least": 15,
                "most": 80
            },
            "miscBonus": {
                "least": 20,
                "most": 55
            },
            "stone": "StoneTempestB2",
            "stonedWeaponPower": {
                "least": 75,
                "most": 140
            },
            "stonedMiscBonus": {
                "least": 270,
                "most": 305
            },
            "powerRoll": {
                "stat": "Weapon_Power",
                "low": -5,
                "high": 25,
                "top": 1,
                "power": 15,
                "times": 7,
                "per": 50
            },
            "miscRoll": {
                "stat": "UQ1val",
                "low": -5,
                "high": 30,
                "top": 1,
                "power": 15,
                "times": 0,
                "per": 1
            },
            "basePower": 20,
            "baseMisc": 25,
            "stoneName": new GameText("Tempest Bow Stone 10 PCT"),
            "stonePower": 12,
            "stoneMisc": 50,
            "onMaps": [
                {
                    "number": 1,
                    "name": new GameText("Spore_Meadows"),
                    "world": "Blunder Hills"
                },
                {
                    "number": 117,
                    "name": new GameText("Hell_Hath_Frozen_Over"),
                    "world": "Frostbite Tundra"
                },
                {
                    "number": 158,
                    "name": new GameText("Cocoa_Tunnel"),
                    "world": "Hyperion Nebula"
                },
                {
                    "number": 203,
                    "name": new GameText("The_Killer_Roundabout"),
                    "world": "Smolderin' Plateau"
                },
                {
                    "number": 255,
                    "name": new GameText("Edge_of_the_Valley"),
                    "world": "Spirited Valley"
                }
            ]
        }),
        new TempestGearBase(2, <TempestGearModel>{
            "item": "EquipmentBowsTempest2",
            "name": new GameText("Tempest Bow of Fire"),
            "kind": "weapon",
            "misc": "25% Fire Element Dmg",
            "maps": {
                "least": 19,
                "most": 254
            },
            "slots": 5,
            "weaponPower": {
                "least": 15,
                "most": 80
            },
            "miscBonus": {
                "least": 20,
                "most": 55
            },
            "stone": "StoneTempestB2",
            "stonedWeaponPower": {
                "least": 75,
                "most": 140
            },
            "stonedMiscBonus": {
                "least": 270,
                "most": 305
            },
            "powerRoll": {
                "stat": "Weapon_Power",
                "low": -5,
                "high": 25,
                "top": 1,
                "power": 15,
                "times": 7,
                "per": 50
            },
            "miscRoll": {
                "stat": "UQ1val",
                "low": -5,
                "high": 30,
                "top": 1,
                "power": 15,
                "times": 0,
                "per": 1
            },
            "basePower": 20,
            "baseMisc": 25,
            "stoneName": new GameText("Tempest Bow Stone 10 PCT"),
            "stonePower": 12,
            "stoneMisc": 50,
            "onMaps": [
                {
                    "number": 19,
                    "name": new GameText("Winding_Willows"),
                    "world": "Blunder Hills"
                },
                {
                    "number": 24,
                    "name": new GameText("Vegetable_Patch"),
                    "world": "Blunder Hills"
                },
                {
                    "number": 31,
                    "name": new GameText("Where_the_Branches_End"),
                    "world": "Blunder Hills"
                },
                {
                    "number": 107,
                    "name": new GameText("Rollin'_Tundra"),
                    "world": "Frostbite Tundra"
                },
                {
                    "number": 109,
                    "name": new GameText("Thermonuclear_Climb"),
                    "world": "Frostbite Tundra"
                },
                {
                    "number": 163,
                    "name": new GameText("Enclave_of_Eyes"),
                    "world": "Hyperion Nebula"
                },
                {
                    "number": 207,
                    "name": new GameText("Mount_Doomish"),
                    "world": "Smolderin' Plateau"
                },
                {
                    "number": 211,
                    "name": new GameText("Miner_Mole_Outskirts"),
                    "world": "Smolderin' Plateau"
                },
                {
                    "number": 251,
                    "name": new GameText("Gooble_Goop_Creek"),
                    "world": "Spirited Valley"
                },
                {
                    "number": 254,
                    "name": new GameText("Troll_Playground"),
                    "world": "Spirited Valley"
                }
            ]
        }),
        new TempestGearBase(3, <TempestGearModel>{
            "item": "EquipmentBowsTempest3",
            "name": new GameText("Tempest Bow of Wind"),
            "kind": "weapon",
            "misc": "25% Wind Element Dmg",
            "maps": {
                "least": 26,
                "most": 258
            },
            "slots": 5,
            "weaponPower": {
                "least": 15,
                "most": 80
            },
            "miscBonus": {
                "least": 20,
                "most": 55
            },
            "stone": "StoneTempestB2",
            "stonedWeaponPower": {
                "least": 75,
                "most": 140
            },
            "stonedMiscBonus": {
                "least": 270,
                "most": 305
            },
            "powerRoll": {
                "stat": "Weapon_Power",
                "low": -5,
                "high": 25,
                "top": 1,
                "power": 15,
                "times": 7,
                "per": 50
            },
            "miscRoll": {
                "stat": "UQ1val",
                "low": -5,
                "high": 30,
                "top": 1,
                "power": 15,
                "times": 0,
                "per": 1
            },
            "basePower": 20,
            "baseMisc": 25,
            "stoneName": new GameText("Tempest Bow Stone 10 PCT"),
            "stonePower": 12,
            "stoneMisc": 50,
            "onMaps": [
                {
                    "number": 26,
                    "name": new GameText("Forest_Outskirts"),
                    "world": "Blunder Hills"
                },
                {
                    "number": 60,
                    "name": new GameText("Slamabam_Straightaway"),
                    "world": "Yum-Yum Desert"
                },
                {
                    "number": 101,
                    "name": new GameText("Steep_Sheep_Ledge"),
                    "world": "Frostbite Tundra"
                },
                {
                    "number": 155,
                    "name": new GameText("Mountainous_Deugh"),
                    "world": "Hyperion Nebula"
                },
                {
                    "number": 202,
                    "name": new GameText("Niagrilled_Falls"),
                    "world": "Smolderin' Plateau"
                },
                {
                    "number": 208,
                    "name": new GameText("OJ_Bay"),
                    "world": "Smolderin' Plateau"
                },
                {
                    "number": 258,
                    "name": new GameText("Troll_Broodnest"),
                    "world": "Spirited Valley"
                }
            ]
        }),
        new TempestGearBase(4, <TempestGearModel>{
            "item": "EquipmentBowsTempest4",
            "name": new GameText("Tempest Bow of Grass"),
            "kind": "weapon",
            "misc": "25% Grass Element Dmg",
            "maps": {
                "least": 16,
                "most": 256
            },
            "slots": 5,
            "weaponPower": {
                "least": 15,
                "most": 80
            },
            "miscBonus": {
                "least": 20,
                "most": 55
            },
            "stone": "StoneTempestB2",
            "stonedWeaponPower": {
                "least": 75,
                "most": 140
            },
            "stonedMiscBonus": {
                "least": 270,
                "most": 305
            },
            "powerRoll": {
                "stat": "Weapon_Power",
                "low": -5,
                "high": 25,
                "top": 1,
                "power": 15,
                "times": 7,
                "per": 50
            },
            "miscRoll": {
                "stat": "UQ1val",
                "low": -5,
                "high": 30,
                "top": 1,
                "power": 15,
                "times": 0,
                "per": 1
            },
            "basePower": 20,
            "baseMisc": 25,
            "stoneName": new GameText("Tempest Bow Stone 10 PCT"),
            "stonePower": 12,
            "stoneMisc": 50,
            "onMaps": [
                {
                    "number": 16,
                    "name": new GameText("Jungle_Perimeter"),
                    "world": "Blunder Hills"
                },
                {
                    "number": 18,
                    "name": new GameText("Hollowed_Trunk"),
                    "world": "Blunder Hills"
                },
                {
                    "number": 28,
                    "name": new GameText("Tucked_Away"),
                    "world": "Blunder Hills"
                },
                {
                    "number": 52,
                    "name": new GameText("The_Mimic_Hole"),
                    "world": "Yum-Yum Desert"
                },
                {
                    "number": 65,
                    "name": new GameText("Djonnuttown"),
                    "world": "Yum-Yum Desert"
                },
                {
                    "number": 105,
                    "name": new GameText("Refrigeration_Station"),
                    "world": "Frostbite Tundra"
                },
                {
                    "number": 112,
                    "name": new GameText("Overpass_of_Sound"),
                    "world": "Frostbite Tundra"
                },
                {
                    "number": 116,
                    "name": new GameText("Wam_Wonderland"),
                    "world": "Frostbite Tundra"
                },
                {
                    "number": 152,
                    "name": new GameText("TV_Outpost"),
                    "world": "Hyperion Nebula"
                },
                {
                    "number": 159,
                    "name": new GameText("Standstill_Plains"),
                    "world": "Hyperion Nebula"
                },
                {
                    "number": 256,
                    "name": new GameText("Bamboo_Laboredge"),
                    "world": "Spirited Valley"
                }
            ]
        }),
        new TempestGearBase(5, <TempestGearModel>{
            "item": "EquipmentRingsTempest0",
            "name": new GameText("Tempest Ring of Leef"),
            "kind": "ring",
            "misc": "20% Grass Element Dmg",
            "maps": {
                "least": 38,
                "most": 156
            },
            "slots": 3,
            "weaponPower": {
                "least": 0,
                "most": 0
            },
            "miscBonus": {
                "least": 15,
                "most": 45
            },
            "stone": "StoneTempestR2",
            "stonedWeaponPower": {
                "least": 9,
                "most": 9
            },
            "stonedMiscBonus": {
                "least": 90,
                "most": 120
            },
            "powerRoll": undefined,
            "miscRoll": {
                "stat": "UQ1val",
                "low": -5,
                "high": 25,
                "top": 0.999,
                "power": 15,
                "times": 0,
                "per": 1
            },
            "basePower": 0,
            "baseMisc": 20,
            "stoneName": new GameText("Tempest Ring Stone 10 PCT"),
            "stonePower": 3,
            "stoneMisc": 25,
            "onMaps": [
                {
                    "number": 38,
                    "name": new GameText("Meel's_Crypt"),
                    "world": "Blunder Hills"
                },
                {
                    "number": 152,
                    "name": new GameText("TV_Outpost"),
                    "world": "Hyperion Nebula"
                },
                {
                    "number": 156,
                    "name": new GameText("Wurm_Highway"),
                    "world": "Hyperion Nebula"
                }
            ]
        }),
        new TempestGearBase(6, <TempestGearModel>{
            "item": "EquipmentRingsTempest1",
            "name": new GameText("Tempest Ring of Ice"),
            "kind": "ring",
            "misc": "20% Ice Element Dmg",
            "maps": {
                "least": 153,
                "most": 155
            },
            "slots": 3,
            "weaponPower": {
                "least": 0,
                "most": 0
            },
            "miscBonus": {
                "least": 15,
                "most": 45
            },
            "stone": "StoneTempestR2",
            "stonedWeaponPower": {
                "least": 9,
                "most": 9
            },
            "stonedMiscBonus": {
                "least": 90,
                "most": 120
            },
            "powerRoll": undefined,
            "miscRoll": {
                "stat": "UQ1val",
                "low": -5,
                "high": 25,
                "top": 0.999,
                "power": 15,
                "times": 0,
                "per": 1
            },
            "basePower": 0,
            "baseMisc": 20,
            "stoneName": new GameText("Tempest Ring Stone 10 PCT"),
            "stonePower": 3,
            "stoneMisc": 25,
            "onMaps": [
                {
                    "number": 153,
                    "name": new GameText("Donut_Drive-In"),
                    "world": "Hyperion Nebula"
                },
                {
                    "number": 155,
                    "name": new GameText("Mountainous_Deugh"),
                    "world": "Hyperion Nebula"
                }
            ]
        }),
        new TempestGearBase(7, <TempestGearModel>{
            "item": "EquipmentRingsTempest2",
            "name": new GameText("Tempest Ring of Lava"),
            "kind": "ring",
            "misc": "20% Fire Element Dmg",
            "maps": {
                "least": 1,
                "most": 204
            },
            "slots": 3,
            "weaponPower": {
                "least": 0,
                "most": 0
            },
            "miscBonus": {
                "least": 15,
                "most": 45
            },
            "stone": "StoneTempestR2",
            "stonedWeaponPower": {
                "least": 9,
                "most": 9
            },
            "stonedMiscBonus": {
                "least": 90,
                "most": 120
            },
            "powerRoll": undefined,
            "miscRoll": {
                "stat": "UQ1val",
                "low": -5,
                "high": 25,
                "top": 0.999,
                "power": 15,
                "times": 0,
                "per": 1
            },
            "basePower": 0,
            "baseMisc": 20,
            "stoneName": new GameText("Tempest Ring Stone 10 PCT"),
            "stonePower": 3,
            "stoneMisc": 25,
            "onMaps": [
                {
                    "number": 1,
                    "name": new GameText("Spore_Meadows"),
                    "world": "Blunder Hills"
                },
                {
                    "number": 204,
                    "name": new GameText("Cracker_Jack_Lake"),
                    "world": "Smolderin' Plateau"
                }
            ]
        }),
        new TempestGearBase(8, <TempestGearModel>{
            "item": "EquipmentRingsTempest3",
            "name": new GameText("Tempest Ring of Carbon"),
            "kind": "ring",
            "misc": "20% Wind Element Dmg",
            "maps": {
                "least": 59,
                "most": 253
            },
            "slots": 3,
            "weaponPower": {
                "least": 0,
                "most": 0
            },
            "miscBonus": {
                "least": 15,
                "most": 45
            },
            "stone": "StoneTempestR2",
            "stonedWeaponPower": {
                "least": 9,
                "most": 9
            },
            "stonedMiscBonus": {
                "least": 90,
                "most": 120
            },
            "powerRoll": undefined,
            "miscRoll": {
                "stat": "UQ1val",
                "low": -5,
                "high": 25,
                "top": 0.999,
                "power": 15,
                "times": 0,
                "per": 1
            },
            "basePower": 0,
            "baseMisc": 20,
            "stoneName": new GameText("Tempest Ring Stone 10 PCT"),
            "stonePower": 3,
            "stoneMisc": 25,
            "onMaps": [
                {
                    "number": 59,
                    "name": new GameText("Pincer_Plateau"),
                    "world": "Yum-Yum Desert"
                },
                {
                    "number": 157,
                    "name": new GameText("Jelly_Cube_Bridge"),
                    "world": "Hyperion Nebula"
                },
                {
                    "number": 253,
                    "name": new GameText("Irrigation_Station"),
                    "world": "Spirited Valley"
                }
            ]
        }),
        new TempestGearBase(9, <TempestGearModel>{
            "item": "EquipmentRingsTempest4",
            "name": new GameText("Tempest Ring of Power"),
            "kind": "ring",
            "misc": "20% Tempest Damage",
            "maps": {
                "least": 151,
                "most": 317
            },
            "slots": 3,
            "weaponPower": {
                "least": 5,
                "most": 5
            },
            "miscBonus": {
                "least": 15,
                "most": 45
            },
            "stone": "StoneTempestR2",
            "stonedWeaponPower": {
                "least": 14,
                "most": 14
            },
            "stonedMiscBonus": {
                "least": 90,
                "most": 120
            },
            "powerRoll": undefined,
            "miscRoll": {
                "stat": "UQ1val",
                "low": -5,
                "high": 25,
                "top": 0.999,
                "power": 15,
                "times": 0,
                "per": 1
            },
            "basePower": 5,
            "baseMisc": 20,
            "stoneName": new GameText("Tempest Ring Stone 10 PCT"),
            "stonePower": 3,
            "stoneMisc": 25,
            "onMaps": [
                {
                    "number": 151,
                    "name": new GameText("Spaceway_Raceway"),
                    "world": "Hyperion Nebula"
                },
                {
                    "number": 261,
                    "name": new GameText("Dozey_Dogpark"),
                    "world": "Spirited Valley"
                },
                {
                    "number": 312,
                    "name": new GameText("Coralcave_Perimeter"),
                    "world": "Shimmerfin Deep"
                },
                {
                    "number": 317,
                    "name": new GameText("Pirate_Upper_Deck"),
                    "world": "Shimmerfin Deep"
                }
            ]
        }),
        new TempestGearBase(10, <TempestGearModel>{
            "item": "EquipmentRingsTempest5",
            "name": new GameText("Tempest Ring of Defense"),
            "kind": "ring",
            "misc": "25% Tempest Defence",
            "maps": {
                "least": 58,
                "most": 58
            },
            "slots": 3,
            "weaponPower": {
                "least": 0,
                "most": 0
            },
            "miscBonus": {
                "least": 20,
                "most": 50
            },
            "stone": "StoneTempestR2",
            "stonedWeaponPower": {
                "least": 9,
                "most": 9
            },
            "stonedMiscBonus": {
                "least": 95,
                "most": 125
            },
            "powerRoll": undefined,
            "miscRoll": {
                "stat": "UQ1val",
                "low": -5,
                "high": 25,
                "top": 0.999,
                "power": 15,
                "times": 0,
                "per": 1
            },
            "basePower": 0,
            "baseMisc": 25,
            "stoneName": new GameText("Tempest Ring Stone 10 PCT"),
            "stonePower": 3,
            "stoneMisc": 25,
            "onMaps": [
                {
                    "number": 58,
                    "name": new GameText("Shifty_Sandbox"),
                    "world": "Yum-Yum Desert"
                }
            ]
        }),
        new TempestGearBase(11, <TempestGearModel>{
            "item": "EquipmentRingsTempest6",
            "name": new GameText("Tempest Ring of Gold"),
            "kind": "ring",
            "misc": "25% Extra Dust",
            "maps": {
                "least": 112,
                "most": 321
            },
            "slots": 3,
            "weaponPower": {
                "least": 0,
                "most": 0
            },
            "miscBonus": {
                "least": 20,
                "most": 50
            },
            "stone": "StoneTempestR2",
            "stonedWeaponPower": {
                "least": 9,
                "most": 9
            },
            "stonedMiscBonus": {
                "least": 95,
                "most": 125
            },
            "powerRoll": undefined,
            "miscRoll": {
                "stat": "UQ1val",
                "low": -5,
                "high": 25,
                "top": 0.999,
                "power": 15,
                "times": 0,
                "per": 1
            },
            "basePower": 0,
            "baseMisc": 25,
            "stoneName": new GameText("Tempest Ring Stone 10 PCT"),
            "stonePower": 3,
            "stoneMisc": 25,
            "onMaps": [
                {
                    "number": 112,
                    "name": new GameText("Overpass_of_Sound"),
                    "world": "Frostbite Tundra"
                },
                {
                    "number": 159,
                    "name": new GameText("Standstill_Plains"),
                    "world": "Hyperion Nebula"
                },
                {
                    "number": 252,
                    "name": new GameText("Picnic_Bridgeways"),
                    "world": "Spirited Valley"
                },
                {
                    "number": 321,
                    "name": new GameText("Trench_Precipice"),
                    "world": "Shimmerfin Deep"
                }
            ]
        }),
        new TempestGearBase(12, <TempestGearModel>{
            "item": "EquipmentRingsTempest7",
            "name": new GameText("Tempest Ring of Death"),
            "kind": "ring",
            "misc": "30% Tempest Crit Dmg",
            "maps": {
                "least": 17,
                "most": 103
            },
            "slots": 3,
            "weaponPower": {
                "least": 1,
                "most": 1
            },
            "miscBonus": {
                "least": 25,
                "most": 55
            },
            "stone": "StoneTempestR2",
            "stonedWeaponPower": {
                "least": 10,
                "most": 10
            },
            "stonedMiscBonus": {
                "least": 100,
                "most": 130
            },
            "powerRoll": undefined,
            "miscRoll": {
                "stat": "UQ1val",
                "low": -5,
                "high": 25,
                "top": 0.999,
                "power": 15,
                "times": 0,
                "per": 1
            },
            "basePower": 1,
            "baseMisc": 30,
            "stoneName": new GameText("Tempest Ring Stone 10 PCT"),
            "stonePower": 3,
            "stoneMisc": 25,
            "onMaps": [
                {
                    "number": 17,
                    "name": new GameText("Birch_Enclave"),
                    "world": "Blunder Hills"
                },
                {
                    "number": 28,
                    "name": new GameText("Tucked_Away"),
                    "world": "Blunder Hills"
                },
                {
                    "number": 52,
                    "name": new GameText("The_Mimic_Hole"),
                    "world": "Yum-Yum Desert"
                },
                {
                    "number": 103,
                    "name": new GameText("Snowfield_Outskirts"),
                    "world": "Frostbite Tundra"
                }
            ]
        }),
        new TempestGearBase(13, <TempestGearModel>{
            "item": "EquipmentRingsTempest8",
            "name": new GameText("Tempest Ring of Punchies"),
            "kind": "ring",
            "misc": "5% Tempest Atk Spd",
            "maps": {
                "least": 62,
                "most": 257
            },
            "slots": 1,
            "weaponPower": {
                "least": 0,
                "most": 0
            },
            "miscBonus": {
                "least": 0,
                "most": 30
            },
            "stone": "StoneTempestR2",
            "stonedWeaponPower": {
                "least": 3,
                "most": 3
            },
            "stonedMiscBonus": {
                "least": 25,
                "most": 55
            },
            "powerRoll": undefined,
            "miscRoll": {
                "stat": "UQ1val",
                "low": -5,
                "high": 25,
                "top": 0.999,
                "power": 15,
                "times": 0,
                "per": 1
            },
            "basePower": 0,
            "baseMisc": 5,
            "stoneName": new GameText("Tempest Ring Stone 10 PCT"),
            "stonePower": 3,
            "stoneMisc": 25,
            "onMaps": [
                {
                    "number": 62,
                    "name": new GameText("The_Ring"),
                    "world": "Yum-Yum Desert"
                },
                {
                    "number": 203,
                    "name": new GameText("The_Killer_Roundabout"),
                    "world": "Smolderin' Plateau"
                },
                {
                    "number": 208,
                    "name": new GameText("OJ_Bay"),
                    "world": "Smolderin' Plateau"
                },
                {
                    "number": 257,
                    "name": new GameText("Lightway_Path"),
                    "world": "Spirited Valley"
                }
            ]
        })    
]
}
