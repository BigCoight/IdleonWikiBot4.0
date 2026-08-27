import { ComponentKindEnum } from '../enum/componentKindEnum';
import { ComponentModel } from '../model/componentModel';
import { JewelModel } from '../model/jewelModel';

export class JewelBase { constructor(public index: number, public data: JewelModel) { } }



export const initJewelRepo = () => {
    return [    
        new JewelBase(0, <JewelModel>{
            "name": "Amethyst Rhinestone",
            "x": 76,
            "y": 134,
            "reach": 90,
            "effect": "Meal cooking is }x faster. This bonus is applied TWICE if all 3 purple jewels are active.",
            "description": "Boosts Meal Cooking speed",
            "bonusGiven": 1.5,
            "requirements": [
                {
                    "item": "Quest66",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "1",
                    "quantity": 2000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "0",
                    "quantity": 200,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new JewelBase(1, <JewelModel>{
            "name": "Purple Navette",
            "x": 164,
            "y": 412,
            "reach": 90,
            "effect": "'Animal Farm' mainframe bonus gives an additional +}% per species. If Animal Farm is not active, then this does nothing.",
            "description": "Bolsters 'Animal Farm'",
            "bonusGiven": 0.5,
            "requirements": [
                {
                    "item": "Quest35",
                    "quantity": 5,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "3",
                    "quantity": 2000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "1",
                    "quantity": 200,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new JewelBase(2, <JewelModel>{
            "name": "Purple Rhombol",
            "x": 163,
            "y": 218,
            "reach": 90,
            "effect": "All players get +}% Lab EXP gain.",
            "description": "Boosts Lab EXP gain",
            "bonusGiven": 40,
            "requirements": [
                {
                    "item": "Timecandy1",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "5",
                    "quantity": 2000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "2",
                    "quantity": 200,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new JewelBase(3, <JewelModel>{
            "name": "Sapphire Rhinestone",
            "x": 246,
            "y": 110,
            "reach": 90,
            "effect": "Construction slot 1 is now trimmed up, and has }x building Speed. Also trims slot 2 if all 4 blue jewels are active.",
            "description": "Trims up a construction slot",
            "bonusGiven": 3,
            "requirements": [
                {
                    "item": "Quest15",
                    "quantity": 10,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "7",
                    "quantity": 5000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "3",
                    "quantity": 400,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new JewelBase(4, <JewelModel>{
            "name": "Sapphire Navette",
            "x": 277,
            "y": 394,
            "reach": 90,
            "effect": "All players get +}% All Stat. STR, AGI, WIS, and LUCK to boot.",
            "description": "Boosts all stats",
            "bonusGiven": 3,
            "requirements": [
                {
                    "item": "TreeInterior1b",
                    "quantity": 25,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "9",
                    "quantity": 5000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "4",
                    "quantity": 400,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new JewelBase(5, <JewelModel>{
            "name": "Sapphire Rhombol",
            "x": 470,
            "y": 294,
            "reach": 90,
            "effect": "Even if this jewel is off, all players within a 150px radius of this jewel, shown by the circle, have +25% Line Width. @ Also gives +}% Breeding EXP, but only when active.",
            "description": "Emits a 'Line Width' Aura",
            "bonusGiven": 25,
            "requirements": [
                {
                    "item": "Sewers1b",
                    "quantity": 30,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "11",
                    "quantity": 5000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "5",
                    "quantity": 400,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new JewelBase(6, <JewelModel>{
            "name": "Sapphire Pyramite",
            "x": 490,
            "y": 112,
            "reach": 90,
            "effect": "Every 24 hours, the } lowest level Kitchen Upgrades across all owned kitchens gain +1 Lv.",
            "description": "Automatically levels up kitchens",
            "bonusGiven": 2,
            "requirements": [
                {
                    "item": "Quest38",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "13",
                    "quantity": 5000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "6",
                    "quantity": 400,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new JewelBase(7, <JewelModel>{
            "name": "Pyrite Rhinestone",
            "x": 552,
            "y": 163,
            "reach": 90,
            "effect": "'No Bubble Left Behind' mainframe bonus gives +} levels instead of +1, and does so for the lowest 4 bubbles instead of 3.",
            "description": "Bolsters 'No Bubble Left Behind'",
            "bonusGiven": 2,
            "requirements": [
                {
                    "item": "DesertA1b",
                    "quantity": 50,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "15",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "7",
                    "quantity": 1500,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new JewelBase(8, <JewelModel>{
            "name": "Pyrite Navette",
            "x": 646,
            "y": 407,
            "reach": 90,
            "effect": "All players get }x 'non-consume' chance, and raises the max chance from 90% to 98%, allowing for longer AFK with food.",
            "description": "Boosts 'non-consume' chance",
            "bonusGiven": 3,
            "requirements": [
                {
                    "item": "EquipmentPants19",
                    "quantity": 2,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "17",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "8",
                    "quantity": 1500,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new JewelBase(9, <JewelModel>{
            "name": "Pyrite Rhombol",
            "x": 680,
            "y": 319,
            "reach": 90,
            "effect": "All mainframe bonuses and jewels have a }% larger connection range, except for this jewel. This jewel has an 80px connection range no matter what!",
            "description": "Boosts mainframe connection range",
            "bonusGiven": 30,
            "requirements": [
                {
                    "item": "DesertA3b",
                    "quantity": 50,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "19",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "9",
                    "quantity": 1500,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new JewelBase(10, <JewelModel>{
            "name": "Pyrite Pyramite",
            "x": 847,
            "y": 105,
            "reach": 90,
            "effect": "All players deal 1.}x more damage. This bonus is applied TWICE if all 4 Orange Jewels are active.",
            "description": "Boosts player damage",
            "bonusGiven": 10,
            "requirements": [
                {
                    "item": "DesertC2b",
                    "quantity": 50,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "21",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "10",
                    "quantity": 1500,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new JewelBase(11, <JewelModel>{
            "name": "Emerald Rhinestone",
            "x": 998,
            "y": 404,
            "reach": 90,
            "effect": "}% reduced incubation egg time. Mo eggs mo problems tho, fo sho.",
            "description": "Reduces egg incubation time",
            "bonusGiven": 28,
            "requirements": [
                {
                    "item": "BabaYagaETC",
                    "quantity": 1,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "23",
                    "quantity": 25000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "11",
                    "quantity": 5000,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new JewelBase(12, <JewelModel>{
            "name": "Emerald Navette",
            "x": 1079,
            "y": 233,
            "reach": 90,
            "effect": "All players have } higher base efficiency in all skills, and +10% skill action speed. This bonus is applied TWICE if all 5 Green Jewels are active.",
            "description": "Boosts player efficiency",
            "bonusGiven": 200,
            "requirements": [
                {
                    "item": "SnowA2a",
                    "quantity": 80,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "25",
                    "quantity": 25000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "12",
                    "quantity": 5000,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new JewelBase(13, <JewelModel>{
            "name": "Emerald Rhombol",
            "x": 1085,
            "y": 121,
            "reach": 90,
            "effect": "'Fungi Finger Pocketer' mainframe bonus gives an additional +}% cash bonus per million mushroom kills",
            "description": "Bolsters 'Fungi Finger Pocketer'",
            "bonusGiven": 1,
            "requirements": [
                {
                    "item": "SnowB2a",
                    "quantity": 120,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "27",
                    "quantity": 25000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "13",
                    "quantity": 5000,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new JewelBase(14, <JewelModel>{
            "name": "Emerald Pyramite",
            "x": 1167,
            "y": 390,
            "reach": 90,
            "effect": "Meal cooking is }% faster for every 25 total upgrade levels across all kitchens. @ Total Bonus: {% speed",
            "description": "Boosts Meal Cooking speed",
            "bonusGiven": 1,
            "requirements": [
                {
                    "item": "SnowC4a",
                    "quantity": 150,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "29",
                    "quantity": 25000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "14",
                    "quantity": 5000,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new JewelBase(15, <JewelModel>{
            "name": "Emerald Ulthurite",
            "x": 1300,
            "y": 208,
            "reach": 90,
            "effect": "Shiny Mobs in the Fenceyard level up their Passive Bonuses +}% faster",
            "description": "Boosts Shiny Mob level up rate",
            "bonusGiven": 30,
            "requirements": [
                {
                    "item": "GalaxyA2b",
                    "quantity": 200,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "31",
                    "quantity": 25000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "15",
                    "quantity": 5000,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new JewelBase(16, <JewelModel>{
            "name": "Black Diamond Rhinestone",
            "x": 1365,
            "y": 100,
            "reach": 90,
            "effect": "All meals now give a 1.}x higher bonus! Go ahead and check it out at the Dinner Menu! @ Doesn't apply to the meal that gives Line Width bonus.",
            "description": "Bolsters meals",
            "bonusGiven": 16,
            "requirements": [
                {
                    "item": "GalaxyC1b",
                    "quantity": 300,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "33",
                    "quantity": 100000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "15",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new JewelBase(17, <JewelModel>{
            "name": "Black Diamond Ulthurite",
            "x": 1389,
            "y": 408,
            "reach": 90,
            "effect": "'Unadulterated Banking Fury' gives an additional +}% Total Damage per greened stack.",
            "description": "Bolsters 'Unadulterated Banking Fury'",
            "bonusGiven": 1,
            "requirements": [
                {
                    "item": "Critter10A",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "35",
                    "quantity": 100000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "16",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new JewelBase(18, <JewelModel>{
            "name": "Pure Opal Rhinestone",
            "x": 1619,
            "y": 203,
            "reach": 90,
            "effect": "'Slab Sovereignty' gives an additional }% boost to all Slab Bonuses!",
            "description": "Bolsters 'Slab Sovereignty'",
            "bonusGiven": 20,
            "requirements": [
                {
                    "item": "SpiA1",
                    "quantity": 3000000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "53",
                    "quantity": 1000000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "20",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new JewelBase(19, <JewelModel>{
            "name": "Pure Opal Navette",
            "x": 1846,
            "y": 410,
            "reach": 80,
            "effect": "+}% higher effects from all active bonuses and jewels within the Mainframe, except for Spelunker Obol. @ This is a multiplier, so +10% would be 1.10x, ya feel me? @ This bonus always has a 80px connection range no matter what!",
            "description": "Boosts entire Lab",
            "bonusGiven": 10,
            "requirements": [
                {
                    "item": "SpiB2b",
                    "quantity": 1000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "58",
                    "quantity": 10000000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "21",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new JewelBase(20, <JewelModel>{
            "name": "Pure Opal Rhombol",
            "x": 2040,
            "y": 96,
            "reach": 90,
            "effect": "'Depot Studies PhD' gives an additional }% boost to all Crop Depot bonuses!",
            "description": "Bolsters 'Depot Studies PhD'",
            "bonusGiven": 10,
            "requirements": [
                {
                    "item": "Critter11A",
                    "quantity": 5000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "62",
                    "quantity": 100000000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "22",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new JewelBase(21, <JewelModel>{
            "name": "Deadly Wrath Jewel",
            "x": 1815,
            "y": 96,
            "reach": 100,
            "effect": "+}% extra Deathbringer Bones. @ This bonus always has a 100px connection range no matter what!",
            "description": "Boosts entire Lab",
            "bonusGiven": 50,
            "requirements": [
                {
                    "item": "SpiB2b",
                    "quantity": 1000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "58",
                    "quantity": 10000000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "21",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new JewelBase(22, <JewelModel>{
            "name": "North Winds Jewel",
            "x": 1728,
            "y": 421,
            "reach": 100,
            "effect": "+}% extra Windwalker Dust. @ This bonus always has a 100px connection range no matter what!",
            "description": "Boosts entire Lab",
            "bonusGiven": 50,
            "requirements": [
                {
                    "item": "SpiB2b",
                    "quantity": 1000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "58",
                    "quantity": 10000000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "21",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        }),
        new JewelBase(23, <JewelModel>{
            "name": "Eternal Energy Jewel",
            "x": 2042,
            "y": 410,
            "reach": 100,
            "effect": "+}% extra Arcane Cultist Tachyons. @ This bonus always has a 100px connection range no matter what!",
            "description": "Boosts entire Lab",
            "bonusGiven": 50,
            "requirements": [
                {
                    "item": "SpiB2b",
                    "quantity": 1000,
                    "kind": ComponentKindEnum.Item
                },
                {
                    "item": "58",
                    "quantity": 10000000,
                    "kind": ComponentKindEnum.Meal
                },
                {
                    "item": "21",
                    "quantity": 10000,
                    "kind": ComponentKindEnum.Spice
                }
            ]
        })    
]
}
