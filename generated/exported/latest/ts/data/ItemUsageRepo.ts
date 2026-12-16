import { UseKindEnum } from '../enum/useKindEnum';
import { ItemUsageModel } from '../model/itemUsageModel';
import { ItemUsesModel } from '../model/itemUsesModel';

export class ItemUsesBase { constructor(public index: number, public data: ItemUsesModel) { } }



export const initItemUsageRepo = () => {
    return [    
        new ItemUsesBase(0, <ItemUsesModel>{
            "item": "AlienTree",
            "displayName": "Alien Hive Chunk",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword4",
                    "quantity": 90000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet6",
                    "quantity": 110000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagT7",
                    "quantity": 110000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "InvBag111",
                    "quantity": 20000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: NICKEL OF WISDOM",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 300
                }
            ]
        }),
        new ItemUsesBase(1, <ItemUsesModel>{
            "item": "BabaYagaETC",
            "displayName": "Baba Yaga Baby Eggs",
            "uses": [
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "LabJewelRepo",
                    "key": "Emerald Rhinestone",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(2, <ItemUsesModel>{
            "item": "BadgeD1",
            "displayName": "Yumyum Desert NPC Completion Token",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Cowbo Jones: The New Sheriff",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(3, <ItemUsesModel>{
            "item": "BadgeD2",
            "displayName": "Yumyum Skills Completion Token",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Cowbo Jones: The New Sheriff",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(4, <ItemUsesModel>{
            "item": "BadgeD3",
            "displayName": "Yumyum Misc Completion Token",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Cowbo Jones: The New Sheriff",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(5, <ItemUsesModel>{
            "item": "BadgeG1",
            "displayName": "Blunderhills NPC Completion Token",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Scripticus: Champion of the Grasslands",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(6, <ItemUsesModel>{
            "item": "BadgeG2",
            "displayName": "Blunder Skills Completion Token",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Scripticus: Champion of the Grasslands",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(7, <ItemUsesModel>{
            "item": "BadgeG3",
            "displayName": "Blunderhills Misc Completion Token",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Scripticus: Champion of the Grasslands",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(8, <ItemUsesModel>{
            "item": "BadgeI1",
            "displayName": "Tundra NPC Completion Token",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Hoggindaz: The Fresh Prince of the Tundra",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(9, <ItemUsesModel>{
            "item": "BadgeI2",
            "displayName": "Tundra Skills Completion Token",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Hoggindaz: The Fresh Prince of the Tundra",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(10, <ItemUsesModel>{
            "item": "BadgeI3",
            "displayName": "Tundra Misc Completion Token",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Hoggindaz: The Fresh Prince of the Tundra",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(11, <ItemUsesModel>{
            "item": "BallJoePickle",
            "displayName": "BallJoePickle",
            "uses": [
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "BALL PICKLE JAR",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(12, <ItemUsesModel>{
            "item": "BirchTree",
            "displayName": "Bleach Logs",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats16",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows3",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBag9",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats8",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts20",
                    "quantity": 325
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants15",
                    "quantity": 700
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "Peanut",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts25",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: STARTUE EXP",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Simple Shippin",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Krunk: King of the Cavern",
                    "quantity": 1200
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: Brunchin' with the Blobs",
                    "quantity": 1500
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Stiltzcho: Investigator by Day, Prankster by Night",
                    "quantity": 3
                }
            ]
        }),
        new ItemUsesBase(13, <ItemUsesModel>{
            "item": "Bits",
            "displayName": "Bits",
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: SPEAR POWAH",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: BOW POWER",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: WAND PAWUR",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: BOATY BUBBLE",
                    "quantity": 5000
                }
            ]
        }),
        new ItemUsesBase(14, <ItemUsesModel>{
            "item": "BobJoePickle",
            "displayName": "BobJoePickle",
            "uses": [
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "PICKLE JAR",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Obol Altar: Bad Kitty, get off that altar!",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Omar Da Ogar: Helping Omar A 3rd Time",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Omar Da Ogar: Helping Omar Some More",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Omar Da Ogar: Helping Omar Yet Again Deja Vu",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(15, <ItemUsesModel>{
            "item": "Bug1",
            "displayName": "Fly",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants23",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet2",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagB1",
                    "quantity": 180
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats28",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "Bullet",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes19",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes29",
                    "quantity": 300000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: WYOMING BLOOD",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "FLY IN MY DRINK",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "LabChipRepo",
                    "key": "Potato Chip",
                    "quantity": 20000
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery3",
                    "quantity": 40
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Simple Shippin",
                    "quantity": 120
                }
            ]
        }),
        new ItemUsesBase(16, <ItemUsesModel>{
            "item": "Bug10",
            "displayName": "Dust Mote",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats77",
                    "quantity": 80000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "Bullet3",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSmithingTabs6",
                    "quantity": 1000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: GIFTS ABOUND",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "DUSTED DRINK",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(17, <ItemUsesModel>{
            "item": "Bug11",
            "displayName": "Dream Particulate",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching10",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet11",
                    "quantity": 2000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagB10",
                    "quantity": 2000000
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "DREAMY DRINK",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(18, <ItemUsesModel>{
            "item": "Bug12",
            "displayName": "Ladybug",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword8",
                    "quantity": 1000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows13",
                    "quantity": 1000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands12",
                    "quantity": 1000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: ESSENCE BOOST",
                    "quantity": 1500
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "LADYBUG SERUM",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(19, <ItemUsesModel>{
            "item": "Bug13",
            "displayName": "Firefly",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes38",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet12",
                    "quantity": 5000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagB11",
                    "quantity": 5000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSmithingTabs7",
                    "quantity": 25000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: TOME AGILITY",
                    "quantity": 750
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "FIREFLY GROG",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(20, <ItemUsesModel>{
            "item": "Bug15",
            "displayName": "Litterbug",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts41",
                    "quantity": 2000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet13",
                    "quantity": 20000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagB12",
                    "quantity": 50000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts42",
                    "quantity": 2000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet14",
                    "quantity": 20000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagB13",
                    "quantity": 50000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: BONE BUBBLE",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "TRASH DRANK",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery8",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(21, <ItemUsesModel>{
            "item": "Bug2",
            "displayName": "Butterfly",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet3",
                    "quantity": 850
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagB2",
                    "quantity": 425
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet4",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagB3",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes19",
                    "quantity": 1250
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FoodCatch1",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant36",
                    "quantity": 600
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: STAMP TRAMP",
                    "quantity": 45
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Simple Shippin",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Fishpaste97: 'Accidental' Exploit",
                    "quantity": 1500
                }
            ]
        }),
        new ItemUsesBase(22, <ItemUsesModel>{
            "item": "Bug3",
            "displayName": "Sentient Cereal",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants5",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: BUG]",
                    "quantity": 70
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: LE BRAIN TOOLS",
                    "quantity": 55
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery5",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Simple Shippin",
                    "quantity": 90
                }
            ]
        }),
        new ItemUsesBase(23, <ItemUsesModel>{
            "item": "Bug4",
            "displayName": "Fruitfly",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands6",
                    "quantity": 4000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet5",
                    "quantity": 7000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagB4",
                    "quantity": 7500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSmithingTabs3",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeD2",
                    "quantity": 8000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings38",
                    "quantity": 300
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: FMJ",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Simple Shippin",
                    "quantity": 65
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Omar Da Ogar: Helping Omar Yet Again Deja Vu",
                    "quantity": 250000
                }
            ]
        }),
        new ItemUsesBase(24, <ItemUsesModel>{
            "item": "Bug5",
            "displayName": "Mosquisnow",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet6",
                    "quantity": 15000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagB5",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: CHEAP SHOT",
                    "quantity": 35
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: GOSPEL LEADER",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "EW GROSS GROSS",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "LabChipRepo",
                    "key": "Conductive Processor",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Shuvelle: Mayoral Skill",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(25, <ItemUsesModel>{
            "item": "Bug6",
            "displayName": "Flycicle",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes22",
                    "quantity": 60000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet7",
                    "quantity": 50000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagB6",
                    "quantity": 30000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: FAST BOI TALENT",
                    "quantity": 120
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery6",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(26, <ItemUsesModel>{
            "item": "Bug7",
            "displayName": "Worker Bee",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet8",
                    "quantity": 130000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagB7",
                    "quantity": 110000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "InvBag111",
                    "quantity": 20000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: FLY IN MIND",
                    "quantity": 350
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 300
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Omar Da Ogar: Helping Omar Yet Again Deja Vu",
                    "quantity": 75000
                }
            ]
        }),
        new ItemUsesBase(27, <ItemUsesModel>{
            "item": "Bug8",
            "displayName": "Fairy",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants25",
                    "quantity": 450000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet9",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagB8",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSmithingTabs5",
                    "quantity": 150000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: AFK EXPEXP",
                    "quantity": 300
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "LabChipRepo",
                    "key": "Silkrode Software",
                    "quantity": 2000000
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "LabChipRepo",
                    "key": "Omega Nanochip",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 300
                }
            ]
        }),
        new ItemUsesBase(28, <ItemUsesModel>{
            "item": "Bug9",
            "displayName": "Scarab",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet10",
                    "quantity": 250000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagB9",
                    "quantity": 900000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: SLABE LOGSOUL",
                    "quantity": 250
                }
            ]
        }),
        new ItemUsesBase(29, <ItemUsesModel>{
            "item": "Bullet",
            "displayName": "Bullet",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BulletB",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Bandit Bob: Bullets for Bandit Bob!",
                    "quantity": 300
                }
            ]
        }),
        new ItemUsesBase(30, <ItemUsesModel>{
            "item": "CatchingNet10",
            "displayName": "Dreadlo Matted Netting",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet11",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(31, <ItemUsesModel>{
            "item": "CatchingNet11",
            "displayName": "Marbiglass Netting",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet12",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(32, <ItemUsesModel>{
            "item": "CatchingNet12",
            "displayName": "Wrangler of the Qoxzul",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet13",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet14",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(33, <ItemUsesModel>{
            "item": "CatchingNet3",
            "displayName": "Reinforced Net",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet4",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(34, <ItemUsesModel>{
            "item": "CatchingNet4",
            "displayName": "Golden Net",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet5",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(35, <ItemUsesModel>{
            "item": "CatchingNet5",
            "displayName": "Platinet",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet6",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(36, <ItemUsesModel>{
            "item": "CatchingNet6",
            "displayName": "Dementia Net",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet7",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(37, <ItemUsesModel>{
            "item": "CatchingNet7",
            "displayName": "Void Imperium Net",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet8",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(38, <ItemUsesModel>{
            "item": "CatchingNet8",
            "displayName": "Lustre Netting",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(39, <ItemUsesModel>{
            "item": "CatchingNet9",
            "displayName": "Starfire Trim Netting",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(40, <ItemUsesModel>{
            "item": "Chiz0",
            "displayName": "Chizoar Spike",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant25",
                    "quantity": 30
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats68",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts6",
                    "quantity": 18
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants9",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes23",
                    "quantity": 6
                }
            ]
        }),
        new ItemUsesBase(41, <ItemUsesModel>{
            "item": "Chiz1",
            "displayName": "Chizoar Stalagmite",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant25",
                    "quantity": 15
                }
            ]
        }),
        new ItemUsesBase(42, <ItemUsesModel>{
            "item": "Copper",
            "displayName": "Copper Ore",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools2",
                    "quantity": 8
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBag1",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching2",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBag8",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats17",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts11",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats20",
                    "quantity": 80
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "Peanut",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes16",
                    "quantity": 1500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes26",
                    "quantity": 300000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: ROID RAGIN",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "COPPER CORONA",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "LabChipRepo",
                    "key": "Grounded Nanochip",
                    "quantity": 20000
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery1",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Simple Shippin",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Glumlee: Learning to Swing",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(43, <ItemUsesModel>{
            "item": "CopperBar",
            "displayName": "Copper Bar",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants2",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes1",
                    "quantity": 30
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands2",
                    "quantity": 30
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings2",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant34",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod2",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "BARIUM MIXTURE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Simple Shippin",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Glumlee: Learning to Smelt",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(44, <ItemUsesModel>{
            "item": "Coral3",
            "displayName": "Char Coral",
            "uses": [
                {
                    "kind": UseKindEnum.Glimbo,
                    "repository": "MineheadGlimboTradeRepo",
                    "key": "0",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(45, <ItemUsesModel>{
            "item": "Coral4",
            "displayName": "Neon Coral",
            "uses": [
                {
                    "kind": UseKindEnum.Glimbo,
                    "repository": "MineheadGlimboTradeRepo",
                    "key": "7",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(46, <ItemUsesModel>{
            "item": "CraftMat1",
            "displayName": "Thread",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts1",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes9",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM2",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats3",
                    "quantity": 40
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant10",
                    "quantity": 300
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts24",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: LOTTO SKILLS",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "SPOOL SPRITE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Simple Shippin",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Krunk: King of the Cavern",
                    "quantity": 600
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Omar Da Ogar: Helping Omar",
                    "quantity": 20000
                }
            ]
        }),
        new ItemUsesBase(47, <ItemUsesModel>{
            "item": "CraftMat10",
            "displayName": "Lugi Bracket",
            "uses": [
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "LabChipRepo",
                    "key": "Silkrode Nanochip",
                    "quantity": 2000000
                }
            ]
        }),
        new ItemUsesBase(48, <ItemUsesModel>{
            "item": "CraftMat11",
            "displayName": "Purple Screw",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants24",
                    "quantity": 60000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: DOLLAR OF AGILITY",
                    "quantity": 250
                }
            ]
        }),
        new ItemUsesBase(49, <ItemUsesModel>{
            "item": "CraftMat12",
            "displayName": "Thingymabob",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching6",
                    "quantity": 50000
                }
            ]
        }),
        new ItemUsesBase(50, <ItemUsesModel>{
            "item": "CraftMat13",
            "displayName": "Tangled Cords",
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: DREAM OF IRONFISH",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(51, <ItemUsesModel>{
            "item": "CraftMat14",
            "displayName": "PVC Pipe",
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: SHIMMERON",
                    "quantity": 300
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "LabChipRepo",
                    "key": "Poker Chip",
                    "quantity": 2000000
                }
            ]
        }),
        new ItemUsesBase(52, <ItemUsesModel>{
            "item": "CraftMat2",
            "displayName": "Crimson String",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(53, <ItemUsesModel>{
            "item": "CraftMat3",
            "displayName": "Cue Tape",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching1",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching3",
                    "quantity": 5000
                }
            ]
        }),
        new ItemUsesBase(54, <ItemUsesModel>{
            "item": "CraftMat5",
            "displayName": "Trusty Nails",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching2",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts11",
                    "quantity": 120
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TestObj7",
                    "quantity": 125
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes15",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: HOCUS CHOPPUS",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "THUMB POW",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Simple Shippin",
                    "quantity": 40
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Krunk: King of the Cavern",
                    "quantity": 300
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Tiki Chief: Brochure Building",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Cowbo Jones: A Hat in Crime",
                    "quantity": 750
                }
            ]
        }),
        new ItemUsesBase(55, <ItemUsesModel>{
            "item": "CraftMat6",
            "displayName": "Boring Brick",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants3",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: REELY SMART",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Simple Shippin",
                    "quantity": 25
                }
            ]
        }),
        new ItemUsesBase(56, <ItemUsesModel>{
            "item": "CraftMat7",
            "displayName": "Chain Link",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSmithingTabs2",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants17",
                    "quantity": 300
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands5",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM4",
                    "quantity": 1700
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet4",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: NOODUBBLE",
                    "quantity": 20
                }
            ]
        }),
        new ItemUsesBase(57, <ItemUsesModel>{
            "item": "CraftMat8",
            "displayName": "Pinion Spur",
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: BAPPITY BOOPITY",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "LabChipRepo",
                    "key": "Chocolatey Chip",
                    "quantity": 200000
                }
            ]
        }),
        new ItemUsesBase(58, <ItemUsesModel>{
            "item": "CraftMat9",
            "displayName": "Leather Hide",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod4",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword1",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts22",
                    "quantity": 1500
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: DA DAILY DRIP",
                    "quantity": 125
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Cowbo Jones: A Hat in Crime",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(59, <ItemUsesModel>{
            "item": "Critter1",
            "displayName": "Froge",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagTr1",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats53",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: BRITTLEY SPEARS",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Frogecoin to the MOON!",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(60, <ItemUsesModel>{
            "item": "Critter10",
            "displayName": "Blobfish",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats71",
                    "quantity": 600000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet7",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagTr7",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagTr8",
                    "quantity": 900000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: PETTING THE RIFT",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "BLOAT DRAFT",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "LabChipRepo",
                    "key": "Silkrode Processor",
                    "quantity": 2000000
                }
            ]
        }),
        new ItemUsesBase(61, <ItemUsesModel>{
            "item": "Critter10A",
            "displayName": "Voodofish",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows10",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet8",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet11",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet12",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "LabJewelRepo",
                    "key": "Black Diamond Ulthurite",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Glimbo,
                    "repository": "MineheadGlimboTradeRepo",
                    "key": "16",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(62, <ItemUsesModel>{
            "item": "Critter11",
            "displayName": "Tuttle",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagTr11",
                    "quantity": 1500000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagTr12",
                    "quantity": 1500000
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "TURTLE TISANE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery7",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Glimbo,
                    "repository": "MineheadGlimboTradeRepo",
                    "key": "18",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(63, <ItemUsesModel>{
            "item": "Critter11A",
            "displayName": "Tottoise",
            "uses": [
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "LabJewelRepo",
                    "key": "Pure Opal Rhombol",
                    "quantity": 5000
                }
            ]
        }),
        new ItemUsesBase(64, <ItemUsesModel>{
            "item": "Critter1A",
            "displayName": "Poison Froge",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet2",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes5",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "POISON TINCTURE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Frogecoin to the MOON!",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(65, <ItemUsesModel>{
            "item": "Critter2",
            "displayName": "Crabbo",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagTr3",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FoodTrapping1",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: CALL ME POPE",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "CRAB JUICE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "LabChipRepo",
                    "key": "Conductive Software",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Yet another Cartoon Reference",
                    "quantity": 250
                }
            ]
        }),
        new ItemUsesBase(66, <ItemUsesModel>{
            "item": "Critter2A",
            "displayName": "Mutant Crabbo",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet3",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet10",
                    "quantity": 25000
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Yet another Cartoon Reference",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(67, <ItemUsesModel>{
            "item": "Critter3",
            "displayName": "Scorpie",
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: BIG GAME HUNTER",
                    "quantity": 40
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery4",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Small Stingers, Big Owie",
                    "quantity": 500
                }
            ]
        }),
        new ItemUsesBase(68, <ItemUsesModel>{
            "item": "Critter3A",
            "displayName": "Crescent Scorpie",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagFi5",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Small Stingers, Big Owie",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: To Trap or not to Trap",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Blobbo: Glitter Critter",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(69, <ItemUsesModel>{
            "item": "Critter4",
            "displayName": "Mousey",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagTr4",
                    "quantity": 15000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: BUFF BOI TALENT",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "BUBONIC BURP",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery5",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: The Mouse n the Molerat",
                    "quantity": 1000
                }
            ]
        }),
        new ItemUsesBase(70, <ItemUsesModel>{
            "item": "Critter4A",
            "displayName": "Nakeo Moleo",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet4",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: The Mouse n the Molerat",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(71, <ItemUsesModel>{
            "item": "Critter5",
            "displayName": "Owlio",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagTr10",
                    "quantity": 5555555
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: GREEN BARGAIN",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Happy Tree Friend",
                    "quantity": 1500
                }
            ]
        }),
        new ItemUsesBase(72, <ItemUsesModel>{
            "item": "Critter5A",
            "displayName": "Minervowl",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching5",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod7",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet9",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Happy Tree Friend",
                    "quantity": 3
                }
            ]
        }),
        new ItemUsesBase(73, <ItemUsesModel>{
            "item": "Critter6",
            "displayName": "Pingy",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagTr5",
                    "quantity": 30000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: YELLOW BARGAIN",
                    "quantity": 250
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Noot Noot!",
                    "quantity": 2500
                }
            ]
        }),
        new ItemUsesBase(74, <ItemUsesModel>{
            "item": "Critter6A",
            "displayName": "Eternal Lord of The Undying Ember",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword3",
                    "quantity": 15
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet5",
                    "quantity": 6
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSmithingTabs4",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Noot Noot!",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: To Trap or not to Trap",
                    "quantity": 250
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Blobbo: Glitter Critter",
                    "quantity": 60
                }
            ]
        }),
        new ItemUsesBase(75, <ItemUsesModel>{
            "item": "Critter7",
            "displayName": "Bunny",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands8",
                    "quantity": 50000
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "BUNNY BREW",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Bunny you Should Say That!",
                    "quantity": 4000
                }
            ]
        }),
        new ItemUsesBase(76, <ItemUsesModel>{
            "item": "Critter7A",
            "displayName": "Purbunni",
            "uses": [
                {
                    "kind": UseKindEnum.Glimbo,
                    "repository": "MineheadGlimboTradeRepo",
                    "key": "5",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Bunny you Should Say That!",
                    "quantity": 6
                }
            ]
        }),
        new ItemUsesBase(77, <ItemUsesModel>{
            "item": "Critter8",
            "displayName": "Dung Beat",
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: PREMIGREEN",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Rollin' Thunder!",
                    "quantity": 8000
                }
            ]
        }),
        new ItemUsesBase(78, <ItemUsesModel>{
            "item": "Critter8A",
            "displayName": "Jade Scarab",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeI2",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet6",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Rollin' Thunder!",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Blobbo: Glitter Critter",
                    "quantity": 30
                }
            ]
        }),
        new ItemUsesBase(79, <ItemUsesModel>{
            "item": "Critter9",
            "displayName": "Honker",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats66",
                    "quantity": 1000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagTr6",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagTr9",
                    "quantity": 1500000
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "GOOSEY GLUG",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Untitled Quest",
                    "quantity": 65000
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Blobbo: A Honker Took mah Baby!",
                    "quantity": 10000
                }
            ]
        }),
        new ItemUsesBase(80, <ItemUsesModel>{
            "item": "Critter9A",
            "displayName": "Diamond Duck",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats66",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Glimbo,
                    "repository": "MineheadGlimboTradeRepo",
                    "key": "9",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Untitled Quest",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: To Trap or not to Trap",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(81, <ItemUsesModel>{
            "item": "Crystal1",
            "displayName": "Desert Topaz",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Builder Bird: Restoring Power to the Portal",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(82, <ItemUsesModel>{
            "item": "Crystal2",
            "displayName": "Glacier Quartz",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Constructor Crow: Restoring Power to another Portal",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(83, <ItemUsesModel>{
            "item": "Crystal3",
            "displayName": "Galaxial Amethyst",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Carpenter Cardinal: Restoring Power, once again, to a Portal",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(84, <ItemUsesModel>{
            "item": "Crystal5",
            "displayName": "Spirit Diamond",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings35",
                    "quantity": 25
                }
            ]
        }),
        new ItemUsesBase(85, <ItemUsesModel>{
            "item": "Cutter",
            "displayName": "Bolt Cutters",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeG3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(86, <ItemUsesModel>{
            "item": "DNAgun0",
            "displayName": "Sappy DNA Splicer",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "DNAgun1",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(87, <ItemUsesModel>{
            "item": "DNAgun1",
            "displayName": "Bolstered DNA Splicer",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "DNAgun2",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(88, <ItemUsesModel>{
            "item": "DNAgun2",
            "displayName": "Double Barreled DNA Splicer",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "DNAgun3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(89, <ItemUsesModel>{
            "item": "Dementia",
            "displayName": "Dementia Ore",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBag5",
                    "quantity": 15000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: LAAARRRRYYYY",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "LabChipRepo",
                    "key": "Galvanic Software",
                    "quantity": 300000
                }
            ]
        }),
        new ItemUsesBase(90, <ItemUsesModel>{
            "item": "DementiaBar",
            "displayName": "Dementia Bar",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats53",
                    "quantity": 300
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts15",
                    "quantity": 350
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants6",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes5",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools7",
                    "quantity": 275
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod6",
                    "quantity": 300
                }
            ]
        }),
        new ItemUsesBase(91, <ItemUsesModel>{
            "item": "DesertA1",
            "displayName": "Pocket Sand",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts13",
                    "quantity": 1500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "InvBag103",
                    "quantity": 777
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: SWIFT STEPPIN",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "LabChipRepo",
                    "key": "Grounded Processor",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery3",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.AnvilPoint,
                    "repository": "AnvilPointCostFacts",
                    "key": "86-100",
                    "quantity": 14844
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Dudes Next Door",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(92, <ItemUsesModel>{
            "item": "DesertA1b",
            "displayName": "Glass Shard",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant16",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM4",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TestObj13",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats41",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats26",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "LabJewelRepo",
                    "key": "Pyrite Rhinestone",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Down Undelivery",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Giftmas Blobulyte: You Shouldn't Have! No, really.",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(93, <ItemUsesModel>{
            "item": "DesertA2",
            "displayName": "Megalodon Tooth",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools5",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "Quest13",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts5",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "MIMICRAUGHT",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Dudes Next Door",
                    "quantity": 95
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Snake Jar: Lookin' Like a Snack",
                    "quantity": 4200
                }
            ]
        }),
        new ItemUsesBase(94, <ItemUsesModel>{
            "item": "DesertA3",
            "displayName": "Crabby Cakey",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet2",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: LEVEL UP GIFT",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.AnvilPoint,
                    "repository": "AnvilPointCostFacts",
                    "key": "101-115",
                    "quantity": 18449
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Dudes Next Door",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Speccius: More like 'Sleepius' lmao",
                    "quantity": 50
                }
            ]
        }),
        new ItemUsesBase(95, <ItemUsesModel>{
            "item": "DesertA3b",
            "displayName": "Nuget Cake",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword1",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagF4",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats64",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts40",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts5",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts23",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts22",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes21",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "LabJewelRepo",
                    "key": "Pyrite Rhombol",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Down Undelivery",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: Don't Desert the Dessert",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(96, <ItemUsesModel>{
            "item": "DesertB1",
            "displayName": "Coconotnotto",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes14",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: QUICK SLAP",
                    "quantity": 90
                },
                {
                    "kind": UseKindEnum.AnvilPoint,
                    "repository": "AnvilPointCostFacts",
                    "key": "116-130",
                    "quantity": 22302
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Dudes Next Door",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Centurion: Which one of yous is the Mafia?",
                    "quantity": 2500
                }
            ]
        }),
        new ItemUsesBase(97, <ItemUsesModel>{
            "item": "DesertB2",
            "displayName": "Furled Flag",
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: BIG MEATY CLAWS",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Dudes Next Door",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(98, <ItemUsesModel>{
            "item": "DesertB3",
            "displayName": "Pincer Arm",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools6",
                    "quantity": 10500
                },
                {
                    "kind": UseKindEnum.AnvilPoint,
                    "repository": "AnvilPointCostFacts",
                    "key": "131-150",
                    "quantity": 36119
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Dudes Next Door",
                    "quantity": 80
                }
            ]
        }),
        new ItemUsesBase(99, <ItemUsesModel>{
            "item": "DesertB4",
            "displayName": "Potato Remains",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts14",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Dudes Next Door",
                    "quantity": 80
                }
            ]
        }),
        new ItemUsesBase(100, <ItemUsesModel>{
            "item": "DesertC1",
            "displayName": "High Steaks",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSmithingTabs3",
                    "quantity": 1500
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: BREWSTACHIO",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.AnvilPoint,
                    "repository": "AnvilPointCostFacts",
                    "key": "151-175",
                    "quantity": 56115
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Dudes Next Door",
                    "quantity": 80
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Wellington: Findin' Fingerprints",
                    "quantity": 2500
                }
            ]
        }),
        new ItemUsesBase(101, <ItemUsesModel>{
            "item": "DesertC2",
            "displayName": "Wakka Cherry",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings38",
                    "quantity": 1500
                },
                {
                    "kind": UseKindEnum.AnvilPoint,
                    "repository": "AnvilPointCostFacts",
                    "key": "176-200",
                    "quantity": 69153
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Dudes Next Door",
                    "quantity": 80
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Wellington: Findin' Fingerprints",
                    "quantity": 2500
                }
            ]
        }),
        new ItemUsesBase(102, <ItemUsesModel>{
            "item": "DesertC2b",
            "displayName": "Ghost",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "Quest36",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeD3",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "DNAgun1",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FoodG13",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "LabJewelRepo",
                    "key": "Pyrite Pyramite",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Down Undelivery",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(103, <ItemUsesModel>{
            "item": "DesertC3",
            "displayName": "Singlecle",
            "uses": [
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Dudes Next Door",
                    "quantity": 80
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Wellington: Findin' Fingerprints",
                    "quantity": 2500
                }
            ]
        }),
        new ItemUsesBase(104, <ItemUsesModel>{
            "item": "DesertC4",
            "displayName": "Shrapshell",
            "uses": [
                {
                    "kind": UseKindEnum.AnvilPoint,
                    "repository": "AnvilPointCostFacts",
                    "key": "201-225",
                    "quantity": 83052
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Dudes Next Door",
                    "quantity": 80
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Djonnut: Genie Dieting",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Pelt for the Pelt God",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(105, <ItemUsesModel>{
            "item": "DreadloBar",
            "displayName": "Dreadlo Bar",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats77",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts35",
                    "quantity": 1200
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants26",
                    "quantity": 1600
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes35",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools9",
                    "quantity": 600
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSmithingTabs6",
                    "quantity": 8500
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "DREADNOG",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(106, <ItemUsesModel>{
            "item": "EfauntDrop1",
            "displayName": "Ripped Tunic",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats52",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts26",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants20",
                    "quantity": 7
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes21",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings16",
                    "quantity": 15
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Dudes Next Door",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(107, <ItemUsesModel>{
            "item": "EfauntDrop2",
            "displayName": "Ribbed Tunic",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings16",
                    "quantity": 4
                }
            ]
        }),
        new ItemUsesBase(108, <ItemUsesModel>{
            "item": "EmpPart",
            "displayName": "Emperor Ribbon",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSmithingTabs7",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats119",
                    "quantity": 40
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts39",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants31",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes40",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(109, <ItemUsesModel>{
            "item": "EquipmentBows1",
            "displayName": "Wooden Bow",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(110, <ItemUsesModel>{
            "item": "EquipmentBows10",
            "displayName": "Diabolical Continuit",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows11",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(111, <ItemUsesModel>{
            "item": "EquipmentBows11",
            "displayName": "Sediment Core Grunkler",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows12",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(112, <ItemUsesModel>{
            "item": "EquipmentBows12",
            "displayName": "Spine Tingler Sniper",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows13",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(113, <ItemUsesModel>{
            "item": "EquipmentBows13",
            "displayName": "Pristine Longbow",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows14",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(114, <ItemUsesModel>{
            "item": "EquipmentBows14",
            "displayName": "Doublestring Godshooter",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows15",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows16",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(115, <ItemUsesModel>{
            "item": "EquipmentBows3",
            "displayName": "Birch Longbow",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows5",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Desert Davey: U Cool?",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(116, <ItemUsesModel>{
            "item": "EquipmentBows4",
            "displayName": "Carrot Launcher",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeG3",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(117, <ItemUsesModel>{
            "item": "EquipmentBows5",
            "displayName": "Spiked Menace",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows6",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(118, <ItemUsesModel>{
            "item": "EquipmentBows6",
            "displayName": "Pharaoh Bow",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings16",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows7",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(119, <ItemUsesModel>{
            "item": "EquipmentBows7",
            "displayName": "Blizzard Bow",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows8",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(120, <ItemUsesModel>{
            "item": "EquipmentBows8",
            "displayName": "Blackhole Bow",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(121, <ItemUsesModel>{
            "item": "EquipmentBows9",
            "displayName": "Shardsure Leif",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(122, <ItemUsesModel>{
            "item": "EquipmentHats1",
            "displayName": "Farmer Brim",
            "uses": [
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(123, <ItemUsesModel>{
            "item": "EquipmentHats105",
            "displayName": "Marbiglass Headdress",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats106",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(124, <ItemUsesModel>{
            "item": "EquipmentHats106",
            "displayName": "Crown of the Gods",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats119",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(125, <ItemUsesModel>{
            "item": "EquipmentHats119",
            "displayName": "Emperor Kabuto",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats123",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats151",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(126, <ItemUsesModel>{
            "item": "EquipmentHats15",
            "displayName": "Leather Cap",
            "uses": [
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(127, <ItemUsesModel>{
            "item": "EquipmentHats16",
            "displayName": "Top Hat",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats26",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(128, <ItemUsesModel>{
            "item": "EquipmentHats17",
            "displayName": "Copper Helmet",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats20",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats3",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats16",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats21",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats28",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(129, <ItemUsesModel>{
            "item": "EquipmentHats18",
            "displayName": "Iron Helmet",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats19",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: Early Evening Eating Endeavor",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(130, <ItemUsesModel>{
            "item": "EquipmentHats20",
            "displayName": "Militia Helm",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TestObj13",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(131, <ItemUsesModel>{
            "item": "EquipmentHats22",
            "displayName": "Amarok Helmet",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeG2",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(132, <ItemUsesModel>{
            "item": "EquipmentHats25",
            "displayName": "Bored Beanie",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats107",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(133, <ItemUsesModel>{
            "item": "EquipmentHats28",
            "displayName": "Gold Helmet",
            "uses": [
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(134, <ItemUsesModel>{
            "item": "EquipmentHats3",
            "displayName": "Thief Hood",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats41",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(135, <ItemUsesModel>{
            "item": "EquipmentHats39",
            "displayName": "Grandma Disguise",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats61",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(136, <ItemUsesModel>{
            "item": "EquipmentHats5",
            "displayName": "White Headband",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Mutton: Beatboxing Starterpack",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(137, <ItemUsesModel>{
            "item": "EquipmentHats52",
            "displayName": "Efaunt Helmet",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeD3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(138, <ItemUsesModel>{
            "item": "EquipmentHats53",
            "displayName": "Dementia Helmet",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats54",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(139, <ItemUsesModel>{
            "item": "EquipmentHats54",
            "displayName": "Void Imperium Helmet",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats61",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats58",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats59",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats60",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats68",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats70",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(140, <ItemUsesModel>{
            "item": "EquipmentHats6",
            "displayName": "Green Headband",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "InvBag102",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(141, <ItemUsesModel>{
            "item": "EquipmentHats68",
            "displayName": "Chizoar Helmet",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeI3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(142, <ItemUsesModel>{
            "item": "EquipmentHats70",
            "displayName": "Lustre Veil",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats71",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(143, <ItemUsesModel>{
            "item": "EquipmentHats74",
            "displayName": "Thin Veil of The Troll",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats77",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(144, <ItemUsesModel>{
            "item": "EquipmentHats77",
            "displayName": "Magma Core Headdress",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats83",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(145, <ItemUsesModel>{
            "item": "EquipmentHats8",
            "displayName": "Purple Tupacband",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Hamish: Should We Tell Him?",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(146, <ItemUsesModel>{
            "item": "EquipmentHats83",
            "displayName": "Skulled Helmet of the Divine",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats105",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(147, <ItemUsesModel>{
            "item": "EquipmentHats9",
            "displayName": "Yellow Headband",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Bandit Bob: Bob's Brand New Bandana",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(148, <ItemUsesModel>{
            "item": "EquipmentKeychain24",
            "displayName": "BobGoldPickle Chain",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings29",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(149, <ItemUsesModel>{
            "item": "EquipmentKeychain29",
            "displayName": "Spiritlord Horn Chain",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant35",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant35",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSmithingTabs8",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(150, <ItemUsesModel>{
            "item": "EquipmentPants1",
            "displayName": "Torn Jeans",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants15",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants18",
                    "quantity": 3
                }
            ]
        }),
        new ItemUsesBase(151, <ItemUsesModel>{
            "item": "EquipmentPants10",
            "displayName": "Give Up On Life Pants",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Mutton: Beatboxing Starterpack",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(152, <ItemUsesModel>{
            "item": "EquipmentPants15",
            "displayName": "Bleached Designer Wode Patch Pants",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants22",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(153, <ItemUsesModel>{
            "item": "EquipmentPants18",
            "displayName": "Dirty Coal Miner Baggy Soot Pants",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants23",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(154, <ItemUsesModel>{
            "item": "EquipmentPants19",
            "displayName": "Trimmed Rune Platelegs",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats52",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings27",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "LabJewelRepo",
                    "key": "Pyrite Navette",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(155, <ItemUsesModel>{
            "item": "EquipmentPants2",
            "displayName": "Copper Platelegs",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants4",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(156, <ItemUsesModel>{
            "item": "EquipmentPants21",
            "displayName": "Void Imperium Shardshins",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants9",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants24",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(157, <ItemUsesModel>{
            "item": "EquipmentPants24",
            "displayName": "Lustre Scales",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants25",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(158, <ItemUsesModel>{
            "item": "EquipmentPants26",
            "displayName": "Magma Core Battleskirt",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants27",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(159, <ItemUsesModel>{
            "item": "EquipmentPants27",
            "displayName": "Spiked Leggings of the Divine",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants29",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(160, <ItemUsesModel>{
            "item": "EquipmentPants29",
            "displayName": "Marbiglass Legplates",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants30",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(161, <ItemUsesModel>{
            "item": "EquipmentPants3",
            "displayName": "Iron Platelegs",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants5",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(162, <ItemUsesModel>{
            "item": "EquipmentPants30",
            "displayName": "Tatters of the Gods",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants31",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(163, <ItemUsesModel>{
            "item": "EquipmentPants31",
            "displayName": "Emperor Zubon",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants32",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants33",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(164, <ItemUsesModel>{
            "item": "EquipmentPants5",
            "displayName": "Platinum Shins",
            "uses": [
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(165, <ItemUsesModel>{
            "item": "EquipmentPants6",
            "displayName": "Dementia Shins",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants21",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(166, <ItemUsesModel>{
            "item": "EquipmentPants8",
            "displayName": "Twisted Scales",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants26",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(167, <ItemUsesModel>{
            "item": "EquipmentPendant10",
            "displayName": "Sleek Shank",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant16",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(168, <ItemUsesModel>{
            "item": "EquipmentPendant14",
            "displayName": "Fuscismatia",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeD3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(169, <ItemUsesModel>{
            "item": "EquipmentPendant16",
            "displayName": "Strung Bludgeon",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant26",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(170, <ItemUsesModel>{
            "item": "EquipmentPendant19",
            "displayName": "Cedar Pendant",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant34",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(171, <ItemUsesModel>{
            "item": "EquipmentPendant20",
            "displayName": "Fishhead Pendant",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant27",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(172, <ItemUsesModel>{
            "item": "EquipmentPendant23",
            "displayName": "Persephones Bouquet",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant35",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant35",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSmithingTabs8",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(173, <ItemUsesModel>{
            "item": "EquipmentPendant24",
            "displayName": "Chizoars Blankie",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant25",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(174, <ItemUsesModel>{
            "item": "EquipmentPendant25",
            "displayName": "Chizoars Caustic Scarf",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant30",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(175, <ItemUsesModel>{
            "item": "EquipmentPendant29",
            "displayName": "Strung Tooth of the Divine",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant30",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(176, <ItemUsesModel>{
            "item": "EquipmentPunching10",
            "displayName": "Pentastud Slapper",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching11",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(177, <ItemUsesModel>{
            "item": "EquipmentPunching11",
            "displayName": "Mittens of the Gods",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching12",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching13",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(178, <ItemUsesModel>{
            "item": "EquipmentPunching2",
            "displayName": "The Stingers",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching3",
                    "quantity": 3
                }
            ]
        }),
        new ItemUsesBase(179, <ItemUsesModel>{
            "item": "EquipmentPunching3",
            "displayName": "Bandage Wraps",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings16",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching4",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(180, <ItemUsesModel>{
            "item": "EquipmentPunching4",
            "displayName": "Uninflated Glove",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts31",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(181, <ItemUsesModel>{
            "item": "EquipmentPunching5",
            "displayName": "Eclectic Ordeal",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching6",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(182, <ItemUsesModel>{
            "item": "EquipmentPunching6",
            "displayName": "Knuckle Sabers",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching7",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(183, <ItemUsesModel>{
            "item": "EquipmentPunching7",
            "displayName": "Diabolical Gauntlet",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching8",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(184, <ItemUsesModel>{
            "item": "EquipmentPunching8",
            "displayName": "Molten Core Knucklers",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(185, <ItemUsesModel>{
            "item": "EquipmentPunching9",
            "displayName": "Crackled Skull Destroyer",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(186, <ItemUsesModel>{
            "item": "EquipmentRings11",
            "displayName": "Defenders Dignity",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings27",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(187, <ItemUsesModel>{
            "item": "EquipmentRings13",
            "displayName": "Silver Stopwatch",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings28",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings29",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(188, <ItemUsesModel>{
            "item": "EquipmentRings18",
            "displayName": "The Emperor's Opal",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings36",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings36",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings36",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(189, <ItemUsesModel>{
            "item": "EquipmentRings19",
            "displayName": "Bejeweled Ring",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings38",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(190, <ItemUsesModel>{
            "item": "EquipmentRings2",
            "displayName": "Copper Band",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings14",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(191, <ItemUsesModel>{
            "item": "EquipmentRings20",
            "displayName": "Rex Ring",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings26",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(192, <ItemUsesModel>{
            "item": "EquipmentRings23",
            "displayName": "Neutron Ice Ring",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeI3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(193, <ItemUsesModel>{
            "item": "EquipmentRings24",
            "displayName": "Lab Ring",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings30",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(194, <ItemUsesModel>{
            "item": "EquipmentRings25",
            "displayName": "Chef Ring",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings30",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(195, <ItemUsesModel>{
            "item": "EquipmentRings28",
            "displayName": "Midnight Stopwatch",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings35",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(196, <ItemUsesModel>{
            "item": "EquipmentRings29",
            "displayName": "Dawn Stopwatch",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings35",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(197, <ItemUsesModel>{
            "item": "EquipmentRings3",
            "displayName": "Steel Band",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings14",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(198, <ItemUsesModel>{
            "item": "EquipmentShirts1",
            "displayName": "Orange Tee",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts2",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts25",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts24",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts3",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts40",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: The Hungry Stowaway",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(199, <ItemUsesModel>{
            "item": "EquipmentShirts10",
            "displayName": "Fur Shirt",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts23",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(200, <ItemUsesModel>{
            "item": "EquipmentShirts11",
            "displayName": "Copper Platebody",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts20",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts13",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(201, <ItemUsesModel>{
            "item": "EquipmentShirts12",
            "displayName": "Iron Platebody",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts14",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(202, <ItemUsesModel>{
            "item": "EquipmentShirts15",
            "displayName": "Dementia Body",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts27",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(203, <ItemUsesModel>{
            "item": "EquipmentShirts16",
            "displayName": "Spore Tee",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "InvBag102",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts24",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(204, <ItemUsesModel>{
            "item": "EquipmentShirts2",
            "displayName": "Blue Tee",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts3",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(205, <ItemUsesModel>{
            "item": "EquipmentShirts20",
            "displayName": "Hide Shirt",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts5",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(206, <ItemUsesModel>{
            "item": "EquipmentShirts21",
            "displayName": "Tattered Cloth",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts22",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(207, <ItemUsesModel>{
            "item": "EquipmentShirts24",
            "displayName": "Green Tee",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts3",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(208, <ItemUsesModel>{
            "item": "EquipmentShirts25",
            "displayName": "Purple Tee",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts3",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(209, <ItemUsesModel>{
            "item": "EquipmentShirts27",
            "displayName": "Void Imperium Platebody",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts31",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts28",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts29",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts30",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts6",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts32",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(210, <ItemUsesModel>{
            "item": "EquipmentShirts3",
            "displayName": "Black Tee",
            "uses": [
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(211, <ItemUsesModel>{
            "item": "EquipmentShirts32",
            "displayName": "Lustre Chestplate",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts33",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(212, <ItemUsesModel>{
            "item": "EquipmentShirts34",
            "displayName": "Trollish Garb",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts35",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(213, <ItemUsesModel>{
            "item": "EquipmentShirts35",
            "displayName": "Magma Core Wavemaille",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts36",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(214, <ItemUsesModel>{
            "item": "EquipmentShirts36",
            "displayName": "Serrated Chest of the Divine",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts37",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(215, <ItemUsesModel>{
            "item": "EquipmentShirts37",
            "displayName": "Marbiglass Tunic",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts38",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(216, <ItemUsesModel>{
            "item": "EquipmentShirts38",
            "displayName": "Robe of the Gods",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts39",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(217, <ItemUsesModel>{
            "item": "EquipmentShirts39",
            "displayName": "Emperor Sokutai Ho",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts41",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts42",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(218, <ItemUsesModel>{
            "item": "EquipmentShoes1",
            "displayName": "Copper Boots",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes15",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes7",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(219, <ItemUsesModel>{
            "item": "EquipmentShoes15",
            "displayName": "Iron Boots",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes20",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes3",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Sprout: Shoe Shopping with Sprout",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(220, <ItemUsesModel>{
            "item": "EquipmentShoes16",
            "displayName": "Cavern Trekkers",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes26",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(221, <ItemUsesModel>{
            "item": "EquipmentShoes17",
            "displayName": "Logger Heels",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes27",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(222, <ItemUsesModel>{
            "item": "EquipmentShoes18",
            "displayName": "Angler Boots",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes28",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(223, <ItemUsesModel>{
            "item": "EquipmentShoes19",
            "displayName": "Bandito Boots",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes29",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(224, <ItemUsesModel>{
            "item": "EquipmentShoes22",
            "displayName": "Void Imperium Kicks",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes23",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes24",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(225, <ItemUsesModel>{
            "item": "EquipmentShoes24",
            "displayName": "Lustre Shieldshoe",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes26",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes27",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes28",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes29",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes31",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes33",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes25",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(226, <ItemUsesModel>{
            "item": "EquipmentShoes3",
            "displayName": "Gold Boots",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes4",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes16",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes18",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes19",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes17",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(227, <ItemUsesModel>{
            "item": "EquipmentShoes30",
            "displayName": "Cooking Clogs",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes31",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes34",
                    "quantity": 8
                }
            ]
        }),
        new ItemUsesBase(228, <ItemUsesModel>{
            "item": "EquipmentShoes31",
            "displayName": "Chef Hat Shoes",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes39",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(229, <ItemUsesModel>{
            "item": "EquipmentShoes32",
            "displayName": "Laboratory Scrubs",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes33",
                    "quantity": 4
                }
            ]
        }),
        new ItemUsesBase(230, <ItemUsesModel>{
            "item": "EquipmentShoes33",
            "displayName": "Sheek Scrubs",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes39",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(231, <ItemUsesModel>{
            "item": "EquipmentShoes34",
            "displayName": "Soles of the Troll",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes35",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(232, <ItemUsesModel>{
            "item": "EquipmentShoes35",
            "displayName": "Magma Core Lavarunners",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes36",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(233, <ItemUsesModel>{
            "item": "EquipmentShoes36",
            "displayName": "Devious Slippers of the Divine",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes37",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(234, <ItemUsesModel>{
            "item": "EquipmentShoes37",
            "displayName": "Marbiglass Soles",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes38",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(235, <ItemUsesModel>{
            "item": "EquipmentShoes38",
            "displayName": "Drip of the Gods",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes40",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(236, <ItemUsesModel>{
            "item": "EquipmentShoes4",
            "displayName": "Platinum Boots",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes21",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(237, <ItemUsesModel>{
            "item": "EquipmentShoes40",
            "displayName": "Emperor Geta",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes41",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes42",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(238, <ItemUsesModel>{
            "item": "EquipmentShoes5",
            "displayName": "Dementia Boots",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes22",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(239, <ItemUsesModel>{
            "item": "EquipmentShoes7",
            "displayName": "Goo Galoshes",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes14",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Sprout: Shoe Shopping with Sprout",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(240, <ItemUsesModel>{
            "item": "EquipmentShoes9",
            "displayName": "Flip Flops",
            "uses": [
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Sprout: Shoe Shopping with Sprout",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Mutton: Beatboxing Starterpack",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(241, <ItemUsesModel>{
            "item": "EquipmentStatues1",
            "displayName": "Power Statue",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Krunk: The Scientific Method, According to a Rock",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Monolith: Onyx Statue Crafting",
                    "quantity": 20000
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Zenelith: 1 Million Statues",
                    "quantity": 1000000
                }
            ]
        }),
        new ItemUsesBase(242, <ItemUsesModel>{
            "item": "EquipmentSword1",
            "displayName": "Enforced Slasher",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword2",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(243, <ItemUsesModel>{
            "item": "EquipmentSword2",
            "displayName": "The Ice Breaker",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(244, <ItemUsesModel>{
            "item": "EquipmentSword3",
            "displayName": "Deuscythe",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword4",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(245, <ItemUsesModel>{
            "item": "EquipmentSword4",
            "displayName": "Slimsharp Fin",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword5",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(246, <ItemUsesModel>{
            "item": "EquipmentSword5",
            "displayName": "Diabolical Flesh Ripper",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword6",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(247, <ItemUsesModel>{
            "item": "EquipmentSword6",
            "displayName": "Magma Maul",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword7",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(248, <ItemUsesModel>{
            "item": "EquipmentSword7",
            "displayName": "Skull Lance",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword8",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(249, <ItemUsesModel>{
            "item": "EquipmentSword8",
            "displayName": "Elegant Spear",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(250, <ItemUsesModel>{
            "item": "EquipmentSword9",
            "displayName": "Massive Godbreaker",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword10",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword11",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(251, <ItemUsesModel>{
            "item": "EquipmentTools11",
            "displayName": "Void Imperium Pik",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools8",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(252, <ItemUsesModel>{
            "item": "EquipmentTools12",
            "displayName": "Starfire Pickaxe",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(253, <ItemUsesModel>{
            "item": "EquipmentTools14",
            "displayName": "Marbiglass Pickaxe",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools15",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(254, <ItemUsesModel>{
            "item": "EquipmentTools15",
            "displayName": "Destroyer of the Mollo Gomme",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools16",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools17",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(255, <ItemUsesModel>{
            "item": "EquipmentTools3",
            "displayName": "Iron Pickaxe",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools5",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(256, <ItemUsesModel>{
            "item": "EquipmentTools5",
            "displayName": "Gold Pickaxe",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools6",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(257, <ItemUsesModel>{
            "item": "EquipmentTools6",
            "displayName": "Platinum Pickaxe",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools7",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(258, <ItemUsesModel>{
            "item": "EquipmentTools7",
            "displayName": "Dementia Pickaxe",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools11",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(259, <ItemUsesModel>{
            "item": "EquipmentTools8",
            "displayName": "Lustre Pickaxe",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools12",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(260, <ItemUsesModel>{
            "item": "EquipmentTools9",
            "displayName": "Dreadlo Pickolo",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools14",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(261, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet1",
            "displayName": "Iron Hatchet",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet2",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(262, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet10",
            "displayName": "Annihilator of the Yggdrasil",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet13",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet14",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(263, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet12",
            "displayName": "Marbiglass Hatchet",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(264, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet2",
            "displayName": "Golden Axe",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet4",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(265, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet3",
            "displayName": "Copper Chopper",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Hamish: The Hamazing Plot Twist",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(266, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet4",
            "displayName": "Plat Hatchet",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet5",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(267, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet5",
            "displayName": "Dementia Dicer",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet7",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(268, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet6",
            "displayName": "Lustre Logger",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet8",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(269, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet7",
            "displayName": "Void Imperium Axe",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet6",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(270, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet8",
            "displayName": "Starfire Hatchet",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(271, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet9",
            "displayName": "Dreadlo Hatchet",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet12",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(272, <ItemUsesModel>{
            "item": "EquipmentWands1",
            "displayName": "Gnarled Wand",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(273, <ItemUsesModel>{
            "item": "EquipmentWands10",
            "displayName": "Cattle Core Soothsayer Staff",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands11",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(274, <ItemUsesModel>{
            "item": "EquipmentWands11",
            "displayName": "Staff of the Undead Plague",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands12",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(275, <ItemUsesModel>{
            "item": "EquipmentWands12",
            "displayName": "Sparky Marble Staff",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands13",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(276, <ItemUsesModel>{
            "item": "EquipmentWands13",
            "displayName": "Magnifique Godcaster",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands14",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands15",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(277, <ItemUsesModel>{
            "item": "EquipmentWands2",
            "displayName": "Quarterstaff",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands5",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Desert Davey: U Cool?",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(278, <ItemUsesModel>{
            "item": "EquipmentWands3",
            "displayName": "Spriggly Storm",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands7",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(279, <ItemUsesModel>{
            "item": "EquipmentWands5",
            "displayName": "Starlight",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands6",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(280, <ItemUsesModel>{
            "item": "EquipmentWands6",
            "displayName": "Crows Nest",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(281, <ItemUsesModel>{
            "item": "EquipmentWands7",
            "displayName": "Grey Gatsby",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands8",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(282, <ItemUsesModel>{
            "item": "EquipmentWands8",
            "displayName": "Skullslip Hallow",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(283, <ItemUsesModel>{
            "item": "EquipmentWands9",
            "displayName": "Diabolical Opticule",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(284, <ItemUsesModel>{
            "item": "FillerMaterial",
            "displayName": "Not Yet",
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: BUBBLE",
                    "quantity": 50000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: BUBBLE",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: BUBBLE",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: BUBBLE",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: BUBBLE",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: BUBBLE",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: BUBBLE",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery9",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery9",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery9",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(285, <ItemUsesModel>{
            "item": "Fish1",
            "displayName": "Goldfish",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants22",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod2",
                    "quantity": 180
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagFi1",
                    "quantity": 180
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants4",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings11",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagFi4",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes18",
                    "quantity": 1250
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes28",
                    "quantity": 300000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: LIL BIG DAMAGE",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: DROPPIN LOADS",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "SEAWATER",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "LabChipRepo",
                    "key": "Grounded Software",
                    "quantity": 20000
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery3",
                    "quantity": 30
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Simple Shippin",
                    "quantity": 120
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Scubidew: Don't Step to Me, Bro!",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Scubidew: A Normal Quest.",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Whattso: Mopey Dick",
                    "quantity": 20
                }
            ]
        }),
        new ItemUsesBase(286, <ItemUsesModel>{
            "item": "Fish10",
            "displayName": "Shellfish",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts37",
                    "quantity": 2000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagFi10",
                    "quantity": 2000000
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Omar Da Ogar: Helping Omar For the Final Time",
                    "quantity": 1000
                }
            ]
        }),
        new ItemUsesBase(287, <ItemUsesModel>{
            "item": "Fish11",
            "displayName": "Jumbo Shrimp",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod12",
                    "quantity": 5000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagFi12",
                    "quantity": 50000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagFi13",
                    "quantity": 50000000
                }
            ]
        }),
        new ItemUsesBase(288, <ItemUsesModel>{
            "item": "Fish12",
            "displayName": "Caulifish",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats106",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagFi11",
                    "quantity": 5000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod13",
                    "quantity": 100000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod14",
                    "quantity": 100000000
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "FLAVORGIL",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery8",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(289, <ItemUsesModel>{
            "item": "Fish13",
            "displayName": "Equinox Fish",
            "uses": [
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "SHINYFIN STEW",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(290, <ItemUsesModel>{
            "item": "Fish2",
            "displayName": "Hermit Can",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod3",
                    "quantity": 650
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagFi2",
                    "quantity": 425
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod4",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagFi3",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "Quest13",
                    "quantity": 250
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes18",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FoodFish1",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: SPLOOSH SPLOOSH",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "SLUG SLURP",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Simple Shippin",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Scubidew: Don't Step to Me, Bro!",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(291, <ItemUsesModel>{
            "item": "Fish3",
            "displayName": "Jellyfish",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats19",
                    "quantity": 2250
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes4",
                    "quantity": 3000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: UNDEVELOPED COSTS",
                    "quantity": 65
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Simple Shippin",
                    "quantity": 70
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Scubidew: Don't Step to Me, Bro!",
                    "quantity": 25
                }
            ]
        }),
        new ItemUsesBase(292, <ItemUsesModel>{
            "item": "Fish4",
            "displayName": "Bloach",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows6",
                    "quantity": 1400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod5",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagFi4",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSmithingTabs3",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeD2",
                    "quantity": 4000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagFi6",
                    "quantity": 40000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: SHAQURACY",
                    "quantity": 65
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery5",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Simple Shippin",
                    "quantity": 40
                }
            ]
        }),
        new ItemUsesBase(293, <ItemUsesModel>{
            "item": "Fish5",
            "displayName": "Skelefish",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats70",
                    "quantity": 80000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows9",
                    "quantity": 110000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod8",
                    "quantity": 90000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagFi7",
                    "quantity": 120000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: PENNY OF STRENGTH",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "LabChipRepo",
                    "key": "Galvanic Motherboard",
                    "quantity": 250000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 250
                }
            ]
        }),
        new ItemUsesBase(294, <ItemUsesModel>{
            "item": "Fish6",
            "displayName": "Sand Shark",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "InvBag111",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "LONG ISLAND TEA",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Omar Da Ogar: Helping Omar A 3rd Time",
                    "quantity": 40000
                }
            ]
        }),
        new ItemUsesBase(295, <ItemUsesModel>{
            "item": "Fish7",
            "displayName": "Manta Ray",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes25",
                    "quantity": 500000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod9",
                    "quantity": 40000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagFi8",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: HYPERSWIFT",
                    "quantity": 250
                }
            ]
        }),
        new ItemUsesBase(296, <ItemUsesModel>{
            "item": "Fish8",
            "displayName": "Kraken",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword5",
                    "quantity": 200000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod10",
                    "quantity": 250000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagFi9",
                    "quantity": 900000
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "KRAKENADE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "LabChipRepo",
                    "key": "Omega Motherboard",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Omar Da Ogar: Helping Omar Some More",
                    "quantity": 250000
                }
            ]
        }),
        new ItemUsesBase(297, <ItemUsesModel>{
            "item": "Fish9",
            "displayName": "Icefish",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod11",
                    "quantity": 2000000
                }
            ]
        }),
        new ItemUsesBase(298, <ItemUsesModel>{
            "item": "FishingRod10",
            "displayName": "Dreadlo Rod",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod11",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(299, <ItemUsesModel>{
            "item": "FishingRod11",
            "displayName": "Marbiglass Rod",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod12",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(300, <ItemUsesModel>{
            "item": "FishingRod12",
            "displayName": "Angler of the Iliunne",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod13",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod14",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(301, <ItemUsesModel>{
            "item": "FishingRod3",
            "displayName": "Iron Fishing Rod",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod4",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(302, <ItemUsesModel>{
            "item": "FishingRod4",
            "displayName": "Gold Fishing Rod",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod5",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(303, <ItemUsesModel>{
            "item": "FishingRod5",
            "displayName": "Plat Fishing Rod",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod6",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(304, <ItemUsesModel>{
            "item": "FishingRod6",
            "displayName": "Dementia Rod for Fishing",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod7",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(305, <ItemUsesModel>{
            "item": "FishingRod7",
            "displayName": "Void Imperium Rod",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod8",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(306, <ItemUsesModel>{
            "item": "FishingRod8",
            "displayName": "Lustre Rod",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(307, <ItemUsesModel>{
            "item": "FishingRod9",
            "displayName": "Starfire Rod",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(308, <ItemUsesModel>{
            "item": "FoodCatch1",
            "displayName": "Buttered Toasted Butter",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagF5",
                    "quantity": 1500
                }
            ]
        }),
        new ItemUsesBase(309, <ItemUsesModel>{
            "item": "FoodChoppin1",
            "displayName": "Saucy Logfries",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagF3",
                    "quantity": 700
                }
            ]
        }),
        new ItemUsesBase(310, <ItemUsesModel>{
            "item": "FoodFish1",
            "displayName": "Slurpin Herm",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagF5",
                    "quantity": 1500
                }
            ]
        }),
        new ItemUsesBase(311, <ItemUsesModel>{
            "item": "FoodG10",
            "displayName": "Golden Hampter Gummy Candy",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching8",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagF9",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FoodG13",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(312, <ItemUsesModel>{
            "item": "FoodG11",
            "displayName": "Golden Nigiri",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagF11",
                    "quantity": 30000
                }
            ]
        }),
        new ItemUsesBase(313, <ItemUsesModel>{
            "item": "FoodG12",
            "displayName": "Golden Dumpling",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagF10",
                    "quantity": 500
                }
            ]
        }),
        new ItemUsesBase(314, <ItemUsesModel>{
            "item": "FoodG14",
            "displayName": "Golden Saltwater Taffy",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagF12",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagF13",
                    "quantity": 5000
                }
            ]
        }),
        new ItemUsesBase(315, <ItemUsesModel>{
            "item": "FoodG3",
            "displayName": "Golden Meat Pie",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagF4",
                    "quantity": 9
                }
            ]
        }),
        new ItemUsesBase(316, <ItemUsesModel>{
            "item": "FoodG4",
            "displayName": "Golden Nomwich",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FoodG13",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(317, <ItemUsesModel>{
            "item": "FoodG5",
            "displayName": "Golden Ham",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagF6",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(318, <ItemUsesModel>{
            "item": "FoodG9",
            "displayName": "Golden Grilled Cheese Nomwich",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagF9",
                    "quantity": 50
                }
            ]
        }),
        new ItemUsesBase(319, <ItemUsesModel>{
            "item": "FoodHealth1",
            "displayName": "Nomwich",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBag8",
                    "quantity": 30
                }
            ]
        }),
        new ItemUsesBase(320, <ItemUsesModel>{
            "item": "FoodHealth11",
            "displayName": "Sheepie Dairy",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagF7",
                    "quantity": 175000
                }
            ]
        }),
        new ItemUsesBase(321, <ItemUsesModel>{
            "item": "FoodHealth12",
            "displayName": "Spicy Space Ribs",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagF8",
                    "quantity": 500000
                }
            ]
        }),
        new ItemUsesBase(322, <ItemUsesModel>{
            "item": "FoodHealth15",
            "displayName": "Grilled Cheese Nomwich",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagF9",
                    "quantity": 2500000
                }
            ]
        }),
        new ItemUsesBase(323, <ItemUsesModel>{
            "item": "FoodHealth16",
            "displayName": "Raw Nigiri",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagF11",
                    "quantity": 10000000
                }
            ]
        }),
        new ItemUsesBase(324, <ItemUsesModel>{
            "item": "FoodHealth17",
            "displayName": "Dumpling",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagF10",
                    "quantity": 2000000
                }
            ]
        }),
        new ItemUsesBase(325, <ItemUsesModel>{
            "item": "FoodHealth19",
            "displayName": "Sugar Cookie",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagF12",
                    "quantity": 2000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagF13",
                    "quantity": 2000000
                }
            ]
        }),
        new ItemUsesBase(326, <ItemUsesModel>{
            "item": "FoodHealth3",
            "displayName": "Hot Dog",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBag8",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "Peanut",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(327, <ItemUsesModel>{
            "item": "FoodHealth6",
            "displayName": "Kebab Sticks",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FoodCatch1",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: Early Evening Eating Endeavor",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Speccius: More like 'Sleepius' lmao",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Djonnut: Genie Dieting",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(328, <ItemUsesModel>{
            "item": "FoodHealth7",
            "displayName": "Meat Pie",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagF3",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Djonnut: Genie Dieting",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(329, <ItemUsesModel>{
            "item": "FoodHealth9",
            "displayName": "Yeti Ham",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagF5",
                    "quantity": 10000
                }
            ]
        }),
        new ItemUsesBase(330, <ItemUsesModel>{
            "item": "FoodMining1",
            "displayName": "Icing Ironbite",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagF3",
                    "quantity": 700
                }
            ]
        }),
        new ItemUsesBase(331, <ItemUsesModel>{
            "item": "FoodPotMana1",
            "displayName": "Small Mana Potion",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FoodMining1",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Krunk: A Plot to be Perfect",
                    "quantity": 50
                }
            ]
        }),
        new ItemUsesBase(332, <ItemUsesModel>{
            "item": "FoodPotMana3",
            "displayName": "Decent Mana Potion",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Snouts: Mana Plox",
                    "quantity": 250
                }
            ]
        }),
        new ItemUsesBase(333, <ItemUsesModel>{
            "item": "FoodPotOr2",
            "displayName": "Average Strength Potion",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FoodFish1",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(334, <ItemUsesModel>{
            "item": "FoodPotRe1",
            "displayName": "Small Life Potion",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FoodChoppin1",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Snake Jar: Red Stuff Bad!",
                    "quantity": 8500
                }
            ]
        }),
        new ItemUsesBase(335, <ItemUsesModel>{
            "item": "FoodTrapping1",
            "displayName": "Critter Numnums",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagF6",
                    "quantity": 30
                }
            ]
        }),
        new ItemUsesBase(336, <ItemUsesModel>{
            "item": "FoodWorship1",
            "displayName": "Soulble Gum",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagF6",
                    "quantity": 30
                }
            ]
        }),
        new ItemUsesBase(337, <ItemUsesModel>{
            "item": "Forest1",
            "displayName": "Glublin Ear",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats18",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts10",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "ANEARFUL",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.AnvilPoint,
                    "repository": "AnvilPointCostFacts",
                    "key": "56-70",
                    "quantity": 8443
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Dudes Next Door",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(338, <ItemUsesModel>{
            "item": "Forest2",
            "displayName": "Plank",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants15",
                    "quantity": 275
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Dudes Next Door",
                    "quantity": 90
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Tiki Chief: Brochure Building",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(339, <ItemUsesModel>{
            "item": "Forest3",
            "displayName": "Bullfrog Horn",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSmithingTabs2",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants17",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "RAMIFICOCTION",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery2",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.AnvilPoint,
                    "repository": "AnvilPointCostFacts",
                    "key": "71-85",
                    "quantity": 11503
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Dudes Next Door",
                    "quantity": 90
                }
            ]
        }),
        new ItemUsesBase(340, <ItemUsesModel>{
            "item": "ForestTree",
            "displayName": "Forest Fibres",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats22",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet3",
                    "quantity": 800
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TestObj3",
                    "quantity": 1250
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagT3",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "Bullet",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes17",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: ANVILNOMICS",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery2",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Woodsman: Exotic Pranks... I mean Logs!",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Dazey: Dressing like a Dork",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Dazey: Literally Physics",
                    "quantity": 1000
                }
            ]
        }),
        new ItemUsesBase(341, <ItemUsesModel>{
            "item": "GalaxyA1",
            "displayName": "Purple Mush Cap",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts32",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings30",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "CAPACHINO",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.AnvilPoint,
                    "repository": "AnvilPointCostFacts",
                    "key": "376-410",
                    "quantity": 286469
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Nebula Neddy: Task Requirement Affirmative",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Rift Ripper: Entering The Rift...",
                    "quantity": 878
                }
            ]
        }),
        new ItemUsesBase(342, <ItemUsesModel>{
            "item": "GalaxyA2",
            "displayName": "TV Remote",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes24",
                    "quantity": 120000
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Nebula Neddy: Task Requirement Affirmative",
                    "quantity": 400
                }
            ]
        }),
        new ItemUsesBase(343, <ItemUsesModel>{
            "item": "GalaxyA2b",
            "displayName": "Lost Batteries",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagF7",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM8",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "DNAgun3",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "LabJewelRepo",
                    "key": "Emerald Ulthurite",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Rift Ripper: Entering The Rift...",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(344, <ItemUsesModel>{
            "item": "GalaxyA3",
            "displayName": "Half Eaten Donut",
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: MULTORANGE",
                    "quantity": 250
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "DONUT DRINK",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.AnvilPoint,
                    "repository": "AnvilPointCostFacts",
                    "key": "411-440",
                    "quantity": 276091
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Nebula Neddy: Task Requirement Affirmative",
                    "quantity": 750
                }
            ]
        }),
        new ItemUsesBase(345, <ItemUsesModel>{
            "item": "GalaxyA4",
            "displayName": "Genie Lamp",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM8",
                    "quantity": 130000
                },
                {
                    "kind": UseKindEnum.AnvilPoint,
                    "repository": "AnvilPointCostFacts",
                    "key": "441-470",
                    "quantity": 305321
                }
            ]
        }),
        new ItemUsesBase(346, <ItemUsesModel>{
            "item": "GalaxyB1",
            "displayName": "Bottle Cap",
            "uses": [
                {
                    "kind": UseKindEnum.AnvilPoint,
                    "repository": "AnvilPointCostFacts",
                    "key": "471-500",
                    "quantity": 335497
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 1000
                }
            ]
        }),
        new ItemUsesBase(347, <ItemUsesModel>{
            "item": "GalaxyB2",
            "displayName": "Wurm Tail",
            "uses": [
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "LabChipRepo",
                    "key": "Galvanic Processor",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Rift Ripper: Entering The Rift...",
                    "quantity": 592
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Royal Worm: A Royal Gift",
                    "quantity": 10000000
                }
            ]
        }),
        new ItemUsesBase(348, <ItemUsesModel>{
            "item": "GalaxyB3",
            "displayName": "Tongue Bone",
            "uses": [
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "CALCIUM CARBONATE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.AnvilPoint,
                    "repository": "AnvilPointCostFacts",
                    "key": "501-540",
                    "quantity": 495864
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 300
                }
            ]
        }),
        new ItemUsesBase(349, <ItemUsesModel>{
            "item": "GalaxyB4",
            "displayName": "Crumpled Wrapper",
            "uses": [
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "CHOCO MILKSHAKE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 300
                }
            ]
        }),
        new ItemUsesBase(350, <ItemUsesModel>{
            "item": "GalaxyC1",
            "displayName": "Empty Oyster Shell",
            "uses": [
                {
                    "kind": UseKindEnum.AnvilPoint,
                    "repository": "AnvilPointCostFacts",
                    "key": "541-600",
                    "quantity": 852041
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 300
                }
            ]
        }),
        new ItemUsesBase(351, <ItemUsesModel>{
            "item": "GalaxyC1b",
            "displayName": "Pearler Shell",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools12",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagMi8",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet8",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagT8",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod9",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet9",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagF8",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM9",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts34",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FoodG13",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "PEARL SELTZER",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "LabJewelRepo",
                    "key": "Black Diamond Rhinestone",
                    "quantity": 300
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(352, <ItemUsesModel>{
            "item": "GalaxyC4",
            "displayName": "Condensed Zap",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM9",
                    "quantity": 500000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants8",
                    "quantity": 333333
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: BITE BUT NOT CHEW",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "ELECTROLYTE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.AnvilPoint,
                    "repository": "AnvilPointCostFacts",
                    "key": "601-700",
                    "quantity": 1725270
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 300
                }
            ]
        }),
        new ItemUsesBase(353, <ItemUsesModel>{
            "item": "Godshard",
            "displayName": "Godshard Ore",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagMi11",
                    "quantity": 5000000
                }
            ]
        }),
        new ItemUsesBase(354, <ItemUsesModel>{
            "item": "GodshardBar",
            "displayName": "Godshard Bar",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats106",
                    "quantity": 50000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts38",
                    "quantity": 40000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants30",
                    "quantity": 30000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes38",
                    "quantity": 30000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching11",
                    "quantity": 1000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword9",
                    "quantity": 150000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows14",
                    "quantity": 150000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands13",
                    "quantity": 150000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools15",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet10",
                    "quantity": 30000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod12",
                    "quantity": 30000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet12",
                    "quantity": 40000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet10",
                    "quantity": 50000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull11",
                    "quantity": 50000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSmithingTabs7",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "DABAR SPECIAL",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(355, <ItemUsesModel>{
            "item": "Gold",
            "displayName": "Gold Ore",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBag3",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BulletB",
                    "quantity": 15
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts40",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: NAME I GUESS",
                    "quantity": 40
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "GOLD GUZZLE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "LabChipRepo",
                    "key": "Conductive Motherboard",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Simple Shippin",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Krunk: The Scientific Method, According to a Rock",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(356, <ItemUsesModel>{
            "item": "GoldBar",
            "displayName": "Gold Bar",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "PeanutG",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats28",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts13",
                    "quantity": 250
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants4",
                    "quantity": 300
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes3",
                    "quantity": 600
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows5",
                    "quantity": 250
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools5",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TestObj13",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "Quest36",
                    "quantity": 80
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Simple Shippin",
                    "quantity": 25
                }
            ]
        }),
        new ItemUsesBase(357, <ItemUsesModel>{
            "item": "GoldricP1",
            "displayName": "Casual Confidante",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Goldric: Only Winners have Portraits",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(358, <ItemUsesModel>{
            "item": "GoldricP2",
            "displayName": "Triumphant Treason",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Goldric: Only Winners have Portraits",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(359, <ItemUsesModel>{
            "item": "GoldricP3",
            "displayName": "Claiming Cashe",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Goldric: Only Winners have Portraits",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(360, <ItemUsesModel>{
            "item": "Grasslands1",
            "displayName": "Spore Cap",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats1",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts2",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "InvBag102",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: WARRIORS RULE",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: ARCHER OR BUST",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: MAGE IS BEST",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "MUSHROOM SOUP",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery1",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.AnvilPoint,
                    "repository": "AnvilPointCostFacts",
                    "key": "1-5",
                    "quantity": 38
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Dudes Next Door",
                    "quantity": 125
                }
            ]
        }),
        new ItemUsesBase(361, <ItemUsesModel>{
            "item": "Grasslands2",
            "displayName": "Frog Leg",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants1",
                    "quantity": 6
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats15",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM2",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.AnvilPoint,
                    "repository": "AnvilPointCostFacts",
                    "key": "6-15",
                    "quantity": 446
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Dudes Next Door",
                    "quantity": 120
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: The Most Important Meal of the Day",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(362, <ItemUsesModel>{
            "item": "Grasslands3",
            "displayName": "Bean Slices",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TestObj1",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows1",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands1",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes9",
                    "quantity": 12
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats17",
                    "quantity": 40
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "DIETER DRINK",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.AnvilPoint,
                    "repository": "AnvilPointCostFacts",
                    "key": "16-25",
                    "quantity": 1129
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Dudes Next Door",
                    "quantity": 115
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: The Most Important Meal of the Day",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Funguy: Mushroom Munchies",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(363, <ItemUsesModel>{
            "item": "Grasslands4",
            "displayName": "Red Spore Cap",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts25",
                    "quantity": 40
                }
            ]
        }),
        new ItemUsesBase(364, <ItemUsesModel>{
            "item": "Hgg",
            "displayName": "Minuteglass",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants20",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeD3",
                    "quantity": 13
                }
            ]
        }),
        new ItemUsesBase(365, <ItemUsesModel>{
            "item": "InvBag100",
            "displayName": "Snakeskinventory Bag",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "InvBag103",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(366, <ItemUsesModel>{
            "item": "InvBag105",
            "displayName": "Capitalist Case",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "Quest35",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(367, <ItemUsesModel>{
            "item": "InvBag110",
            "displayName": "Mamooth Hide Bag",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "InvBag109",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(368, <ItemUsesModel>{
            "item": "Iron",
            "displayName": "Iron Ore",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools3",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBag2",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats8",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FoodMining1",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants18",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes16",
                    "quantity": 1200
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: HAMMER HAMMER",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Simple Shippin",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Sprout: Sticks and Stone Something Something Bones...",
                    "quantity": 1500
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Krunk: A Plot to be Perfect",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(369, <ItemUsesModel>{
            "item": "IronBar",
            "displayName": "Iron Bar",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats20",
                    "quantity": 15
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats3",
                    "quantity": 15
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats16",
                    "quantity": 15
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats21",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats18",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts12",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants3",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSmithingTabs2",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes15",
                    "quantity": 125
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings3",
                    "quantity": 600
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts10",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings26",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts18",
                    "quantity": 300
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod3",
                    "quantity": 300
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes14",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "Quest68",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: MOLTO LOGGO",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "BARLEY BREW",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Simple Shippin",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Krunk: The Scientific Method, According to a Rock",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: Luncheon with the Inlaws",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(370, <ItemUsesModel>{
            "item": "JobApplication",
            "displayName": "Job Application",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "TP Pete: Fired for BS Reasons!",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(371, <ItemUsesModel>{
            "item": "Jungle1",
            "displayName": "Slime Sludge",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TestObj7",
                    "quantity": 125
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows3",
                    "quantity": 125
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands2",
                    "quantity": 125
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes7",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings14",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: SANIC TOOLS",
                    "quantity": 130
                },
                {
                    "kind": UseKindEnum.AnvilPoint,
                    "repository": "AnvilPointCostFacts",
                    "key": "26-40",
                    "quantity": 3342
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Dudes Next Door",
                    "quantity": 110
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Hamish: Slime for Storage",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Funguy: Mushroom Munchies",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(372, <ItemUsesModel>{
            "item": "Jungle2",
            "displayName": "Snake Skin",
            "uses": [
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "SKINNY 0 CAL",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Dudes Next Door",
                    "quantity": 105
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Funguy: Mushroom Munchies",
                    "quantity": 15
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Pelt for the Pelt God",
                    "quantity": 12
                }
            ]
        }),
        new ItemUsesBase(373, <ItemUsesModel>{
            "item": "Jungle3",
            "displayName": "Carrot Cube",
            "uses": [
                {
                    "kind": UseKindEnum.AnvilPoint,
                    "repository": "AnvilPointCostFacts",
                    "key": "41-55",
                    "quantity": 5710
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Dudes Next Door",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Stiltzcho: Investigator by Day, Prankster by Night",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(374, <ItemUsesModel>{
            "item": "JungleTree",
            "displayName": "Jungle Logs",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet1",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts12",
                    "quantity": 60
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSmithingTabs2",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FoodChoppin1",
                    "quantity": 6
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes7",
                    "quantity": 40
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet2",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes17",
                    "quantity": 1600
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: HEARTY DIGGY",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "JUNGLE JUICE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Simple Shippin",
                    "quantity": 80
                }
            ]
        }),
        new ItemUsesBase(375, <ItemUsesModel>{
            "item": "KrukPart",
            "displayName": "Kruk Tooth",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats83",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts36",
                    "quantity": 30
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants27",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes36",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching9",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword7",
                    "quantity": 30
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows12",
                    "quantity": 30
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands11",
                    "quantity": 30
                }
            ]
        }),
        new ItemUsesBase(376, <ItemUsesModel>{
            "item": "KrukPart2",
            "displayName": "Kruk Cavity Tooth",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSmithingTabs6",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats83",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching9",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword7",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows12",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands11",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant30",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings35",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(377, <ItemUsesModel>{
            "item": "Ladle",
            "displayName": "Cooking Ladle",
            "uses": [
                {
                    "kind": UseKindEnum.Glimbo,
                    "repository": "MineheadGlimboTradeRepo",
                    "key": "17",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(378, <ItemUsesModel>{
            "item": "LavaA1",
            "displayName": "Suggma Ashes",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM10",
                    "quantity": 2000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats107",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "ASH AGUA",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lava Larry: W5 Task Req Check",
                    "quantity": 2500
                }
            ]
        }),
        new ItemUsesBase(379, <ItemUsesModel>{
            "item": "LavaA1b",
            "displayName": "Royal Suggma Urn",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats107",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(380, <ItemUsesModel>{
            "item": "LavaA2",
            "displayName": "Plated Crumbs",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lava Larry: W5 Task Req Check",
                    "quantity": 1000
                }
            ]
        }),
        new ItemUsesBase(381, <ItemUsesModel>{
            "item": "LavaA3",
            "displayName": "Sundried Glass",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts35",
                    "quantity": 900000
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lava Larry: W5 Task Req Check",
                    "quantity": 500
                }
            ]
        }),
        new ItemUsesBase(382, <ItemUsesModel>{
            "item": "LavaA4",
            "displayName": "Cheesy Crumbs",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants26",
                    "quantity": 1000000
                }
            ]
        }),
        new ItemUsesBase(383, <ItemUsesModel>{
            "item": "LavaA5b",
            "displayName": "Hampter",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching8",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword6",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows11",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands10",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM10",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "HAMPTER DRIPPY",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(384, <ItemUsesModel>{
            "item": "LavaB1",
            "displayName": "Meteorite",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM10",
                    "quantity": 600000
                }
            ]
        }),
        new ItemUsesBase(385, <ItemUsesModel>{
            "item": "LavaB3",
            "displayName": "Orange Slice",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes35",
                    "quantity": 1200000
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "OJ JOOCE",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(386, <ItemUsesModel>{
            "item": "LavaB3b",
            "displayName": "OJ Juice",
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: SLABI STRENGTH",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(387, <ItemUsesModel>{
            "item": "LavaB4",
            "displayName": "Molten Lamp",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands11",
                    "quantity": 5000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes39",
                    "quantity": 50000
                }
            ]
        }),
        new ItemUsesBase(388, <ItemUsesModel>{
            "item": "LavaB5",
            "displayName": "Spitfire",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "Bullet3",
                    "quantity": 500
                }
            ]
        }),
        new ItemUsesBase(389, <ItemUsesModel>{
            "item": "LavaB6",
            "displayName": "Hard Hat",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows12",
                    "quantity": 4000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: SLABO AGILITY",
                    "quantity": 250
                }
            ]
        }),
        new ItemUsesBase(390, <ItemUsesModel>{
            "item": "LavaC1",
            "displayName": "Wormie Slices",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword7",
                    "quantity": 3000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: SLABE WISDOM",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(391, <ItemUsesModel>{
            "item": "LavaC2",
            "displayName": "Mongo Worm Slices",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching9",
                    "quantity": 20000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: ATOM SPLIT",
                    "quantity": 250
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "VENISON MALT",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(392, <ItemUsesModel>{
            "item": "Leaf1",
            "displayName": "Grass Leaf",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "OilBarrel5",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes20",
                    "quantity": 125
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: Brunchin' with the Blobs",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lonely Hunter: Leaf Him Alone!",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(393, <ItemUsesModel>{
            "item": "Leaf2",
            "displayName": "Twisty Leaf",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lonely Hunter: Leaf Him Alone!",
                    "quantity": 50
                }
            ]
        }),
        new ItemUsesBase(394, <ItemUsesModel>{
            "item": "Line3",
            "displayName": "Gold Twine",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats74",
                    "quantity": 3
                }
            ]
        }),
        new ItemUsesBase(395, <ItemUsesModel>{
            "item": "Lustre",
            "displayName": "Lustre Ore",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagMi7",
                    "quantity": 110000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 300
                }
            ]
        }),
        new ItemUsesBase(396, <ItemUsesModel>{
            "item": "LustreBar",
            "displayName": "Lustre Bar",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats70",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts32",
                    "quantity": 1200
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants24",
                    "quantity": 1600
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes24",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools8",
                    "quantity": 250
                }
            ]
        }),
        new ItemUsesBase(397, <ItemUsesModel>{
            "item": "Marble",
            "displayName": "Marble Ore",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagMi10",
                    "quantity": 2000000
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "MARBLE MOCHA",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(398, <ItemUsesModel>{
            "item": "MarbleBar",
            "displayName": "Marble Bar",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats105",
                    "quantity": 15000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts37",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants29",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes37",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools14",
                    "quantity": 7500
                }
            ]
        }),
        new ItemUsesBase(399, <ItemUsesModel>{
            "item": "Meatloaf",
            "displayName": "Magic Meatloaf",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagF7",
                    "quantity": 30
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: The Last Supper, at Least for Today!",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(400, <ItemUsesModel>{
            "item": "MidnightCookie",
            "displayName": "Midnight Cookie",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts26",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings28",
                    "quantity": 30
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: A Midnight Snack",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(401, <ItemUsesModel>{
            "item": "NPCtoken1",
            "displayName": "Easy Blunderhills NPC Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeG1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(402, <ItemUsesModel>{
            "item": "NPCtoken10",
            "displayName": "Krunk Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken2",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(403, <ItemUsesModel>{
            "item": "NPCtoken11",
            "displayName": "Tiki Chief Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken2",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(404, <ItemUsesModel>{
            "item": "NPCtoken12",
            "displayName": "Sproutinald Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(405, <ItemUsesModel>{
            "item": "NPCtoken13",
            "displayName": "Dog Bone Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken2",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(406, <ItemUsesModel>{
            "item": "NPCtoken14",
            "displayName": "Dazey Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(407, <ItemUsesModel>{
            "item": "NPCtoken15",
            "displayName": "TP Pete Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(408, <ItemUsesModel>{
            "item": "NPCtoken16",
            "displayName": "Bandit Bob Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken28",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(409, <ItemUsesModel>{
            "item": "NPCtoken17",
            "displayName": "Snake Jar Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken28",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(410, <ItemUsesModel>{
            "item": "NPCtoken18",
            "displayName": "Whattso Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken28",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(411, <ItemUsesModel>{
            "item": "NPCtoken19",
            "displayName": "Cowbo Jones Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken28",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(412, <ItemUsesModel>{
            "item": "NPCtoken2",
            "displayName": "Med Blunderhills NPC Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeG1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(413, <ItemUsesModel>{
            "item": "NPCtoken20",
            "displayName": "Carpetiem Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken29",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(414, <ItemUsesModel>{
            "item": "NPCtoken21",
            "displayName": "Goldric Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken29",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(415, <ItemUsesModel>{
            "item": "NPCtoken22",
            "displayName": "Fishpaste Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken29",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(416, <ItemUsesModel>{
            "item": "NPCtoken23",
            "displayName": "Wellington Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken30",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(417, <ItemUsesModel>{
            "item": "NPCtoken24",
            "displayName": "Loominadi Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken30",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(418, <ItemUsesModel>{
            "item": "NPCtoken25",
            "displayName": "Djonnut Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken30",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(419, <ItemUsesModel>{
            "item": "NPCtoken26",
            "displayName": "Scubidew Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken30",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(420, <ItemUsesModel>{
            "item": "NPCtoken27",
            "displayName": "Cattleprod Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken29",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(421, <ItemUsesModel>{
            "item": "NPCtoken28",
            "displayName": "Easy Yumyum Dez NPC Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeD1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(422, <ItemUsesModel>{
            "item": "NPCtoken29",
            "displayName": "Med Yumyum Dez NPC Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeD1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(423, <ItemUsesModel>{
            "item": "NPCtoken3",
            "displayName": "Hard Blunderhills NPC Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeG1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(424, <ItemUsesModel>{
            "item": "NPCtoken30",
            "displayName": "Hard Yumyum Dez NPC Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeD1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(425, <ItemUsesModel>{
            "item": "NPCtoken31",
            "displayName": "Lonely Hunter Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken39",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(426, <ItemUsesModel>{
            "item": "NPCtoken32",
            "displayName": "Hoggi Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken39",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(427, <ItemUsesModel>{
            "item": "NPCtoken33",
            "displayName": "Bellows Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken41",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(428, <ItemUsesModel>{
            "item": "NPCtoken34",
            "displayName": "Snouts Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken39",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(429, <ItemUsesModel>{
            "item": "NPCtoken35",
            "displayName": "Shuvelle Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken40",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(430, <ItemUsesModel>{
            "item": "NPCtoken36",
            "displayName": "Yondergreen Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken40",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(431, <ItemUsesModel>{
            "item": "NPCtoken37",
            "displayName": "Bill Brr Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken41",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(432, <ItemUsesModel>{
            "item": "NPCtoken38",
            "displayName": "Crystalswine Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken40",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(433, <ItemUsesModel>{
            "item": "NPCtoken39",
            "displayName": "Easy FB Tundra NPC Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeI1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(434, <ItemUsesModel>{
            "item": "NPCtoken4",
            "displayName": "Stiltzcho Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(435, <ItemUsesModel>{
            "item": "NPCtoken40",
            "displayName": "Med FB Tundra NPC Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeI1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(436, <ItemUsesModel>{
            "item": "NPCtoken41",
            "displayName": "Hard FB Tundra NPC Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeI1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(437, <ItemUsesModel>{
            "item": "NPCtoken5",
            "displayName": "Woodsman Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(438, <ItemUsesModel>{
            "item": "NPCtoken6",
            "displayName": "Glumlee Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(439, <ItemUsesModel>{
            "item": "NPCtoken7",
            "displayName": "Papua Piggea Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken2",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(440, <ItemUsesModel>{
            "item": "NPCtoken9",
            "displayName": "Funguy Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(441, <ItemUsesModel>{
            "item": "OakTree",
            "displayName": "Oak Logs",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet3",
                    "quantity": 6
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBag7",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants2",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts2",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes27",
                    "quantity": 300000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: STABLE JENIUS",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "SIPPY SPLINTERS",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "LabChipRepo",
                    "key": "Grounded Motherboard",
                    "quantity": 30000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Simple Shippin",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Woodsman: A noob's first swing",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Woodsman: A noob's 2nd first swing",
                    "quantity": 30
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Woodsman: It's Just a Plank, Bro!",
                    "quantity": 1000
                }
            ]
        }),
        new ItemUsesBase(442, <ItemUsesModel>{
            "item": "OilBarrel1",
            "displayName": "Crude Oil",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats8",
                    "quantity": 60
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "OilBarrel5",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: Luncheon with the Inlaws",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(443, <ItemUsesModel>{
            "item": "PalmTree",
            "displayName": "Tropilogs",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes4",
                    "quantity": 7000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet4",
                    "quantity": 6500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagT4",
                    "quantity": 7500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats41",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Simple Shippin",
                    "quantity": 110
                }
            ]
        }),
        new ItemUsesBase(444, <ItemUsesModel>{
            "item": "Peanut",
            "displayName": "Peanut",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "PeanutG",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: Brunchin' with the Blobs",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Bushlyte: A Peanut for your Thoughts",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Bushlyte: Honk if you Love Peanuts!",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Bushlyte: A Peanut Saved is a Peanut not Eaten!",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Rocklyte: How It's Made, Episode 7. The Super Peanut",
                    "quantity": 500
                }
            ]
        }),
        new ItemUsesBase(445, <ItemUsesModel>{
            "item": "PeanutG",
            "displayName": "Golden Peanut",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeG3",
                    "quantity": 30
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Rocklyte: If Life Gives you Peanuts, make Shiny Peanuts!",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(446, <ItemUsesModel>{
            "item": "Pearl6",
            "displayName": "Divinity Pearl",
            "uses": [
                {
                    "kind": UseKindEnum.Glimbo,
                    "repository": "MineheadGlimboTradeRepo",
                    "key": "1",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(447, <ItemUsesModel>{
            "item": "Plat",
            "displayName": "Platinum Ore",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBag4",
                    "quantity": 7500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet5",
                    "quantity": 3000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: STRONK TOOLS",
                    "quantity": 60
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "BLUE FLAV",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(448, <ItemUsesModel>{
            "item": "PlatBar",
            "displayName": "Platinum Bar",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeG2",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats19",
                    "quantity": 750
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts14",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants5",
                    "quantity": 1250
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools6",
                    "quantity": 800
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod5",
                    "quantity": 800
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSmithingTabs3",
                    "quantity": 2000
                }
            ]
        }),
        new ItemUsesBase(449, <ItemUsesModel>{
            "item": "Prehistrium",
            "displayName": "Prehistrium Ore",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagMi12",
                    "quantity": 50000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagMi13",
                    "quantity": 50000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: DEEP DEPTH",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "ROCKY BOBA",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(450, <ItemUsesModel>{
            "item": "PrehistriumBar",
            "displayName": "Prehistrium Bar",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats123",
                    "quantity": 150000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts41",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants32",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes41",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools16",
                    "quantity": 50000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats151",
                    "quantity": 150000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts42",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants33",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes42",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools17",
                    "quantity": 50000
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery8",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(451, <ItemUsesModel>{
            "item": "PureWater",
            "displayName": "Distilled Water",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant17",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod3",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagFi2",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet3",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagB2",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes3",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TestObj3",
                    "quantity": 8
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows5",
                    "quantity": 8
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands5",
                    "quantity": 8
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings11",
                    "quantity": 15
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant16",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant26",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "Quest13",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "Quest35",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats64",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes16",
                    "quantity": 9
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes18",
                    "quantity": 9
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes19",
                    "quantity": 9
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes17",
                    "quantity": 9
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts26",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants20",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings27",
                    "quantity": 35
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant27",
                    "quantity": 30
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant36",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "ResetCompletedS",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings38",
                    "quantity": 40
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FoodTrapping1",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FoodWorship1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(452, <ItemUsesModel>{
            "item": "PureWater2",
            "displayName": "Dense Water",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeD2",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings28",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings29",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats54",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts27",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants21",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes22",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching5",
                    "quantity": 15
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword3",
                    "quantity": 7
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows8",
                    "quantity": 7
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands7",
                    "quantity": 7
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools11",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet7",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod7",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet7",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet5",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull5",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats66",
                    "quantity": 25
                }
            ]
        }),
        new ItemUsesBase(453, <ItemUsesModel>{
            "item": "Quest1",
            "displayName": "Mining Certificate",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Scripticus: Certified Swinger, of Pickaxes of course!",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(454, <ItemUsesModel>{
            "item": "Quest110",
            "displayName": "Zenith Cluster",
            "uses": [
                {
                    "kind": UseKindEnum.Glimbo,
                    "repository": "MineheadGlimboTradeRepo",
                    "key": "14",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(455, <ItemUsesModel>{
            "item": "Quest12",
            "displayName": "Wood Board Bone",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Dog Bone: Why he Die???",
                    "quantity": 3
                }
            ]
        }),
        new ItemUsesBase(456, <ItemUsesModel>{
            "item": "Quest13",
            "displayName": "Empty Box",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Postboy Pablob: Signed, Sealed and Lost in the Post",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(457, <ItemUsesModel>{
            "item": "Quest14",
            "displayName": "Employment Statistics",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "TP Pete: The Rats are to Blame!",
                    "quantity": 50
                }
            ]
        }),
        new ItemUsesBase(458, <ItemUsesModel>{
            "item": "Quest15",
            "displayName": "Red Frisbee",
            "uses": [
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "LabJewelRepo",
                    "key": "Sapphire Rhinestone",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Sprout: Frisbee Fanatic",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(459, <ItemUsesModel>{
            "item": "Quest16",
            "displayName": "Broken Mic",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Glumlee: The Impossible Task",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Glumlee: He's Havin' a Bad Day",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(460, <ItemUsesModel>{
            "item": "Quest17",
            "displayName": "Amarok Slab",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats22",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts18",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants17",
                    "quantity": 6
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes20",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant17",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Dudes Next Door",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Dog Bone: Bow Wow going Dow..n!",
                    "quantity": 25
                }
            ]
        }),
        new ItemUsesBase(461, <ItemUsesModel>{
            "item": "Quest18",
            "displayName": "Loomi's Room Key",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Loominadi: Rhyming is Key!",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(462, <ItemUsesModel>{
            "item": "Quest19",
            "displayName": "Golden Dubloon",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet2",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet4",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Cowbo Jones: Say Goodbye to your Dubloon!",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Giftmas Blobulyte: You Shouldn't Have! No, really.",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(463, <ItemUsesModel>{
            "item": "Quest20",
            "displayName": "Signed Arrest Warrant",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Cowbo Jones: Bake Him Away, Toys",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(464, <ItemUsesModel>{
            "item": "Quest21",
            "displayName": "Time Thingy",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Funguy: Partycrastination",
                    "quantity": 50
                }
            ]
        }),
        new ItemUsesBase(465, <ItemUsesModel>{
            "item": "Quest22",
            "displayName": "Corporatube Sub",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Mutton: Clout Chasin'",
                    "quantity": 300
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Mutton: Cross Platform Promotion",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Mutton: 7 Figure Followers",
                    "quantity": 200000
                }
            ]
        }),
        new ItemUsesBase(466, <ItemUsesModel>{
            "item": "Quest23",
            "displayName": "Instablab Follower",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Mutton: Cross Platform Promotion",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Mutton: 7 Figure Followers",
                    "quantity": 300000
                }
            ]
        }),
        new ItemUsesBase(467, <ItemUsesModel>{
            "item": "Quest24",
            "displayName": "Cloudsound Follower",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Mutton: 7 Figure Followers",
                    "quantity": 500000
                }
            ]
        }),
        new ItemUsesBase(468, <ItemUsesModel>{
            "item": "Quest29",
            "displayName": "Chaotic Amarok Slab",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant17",
                    "quantity": 4
                }
            ]
        }),
        new ItemUsesBase(469, <ItemUsesModel>{
            "item": "Quest3",
            "displayName": "Ketchup Bottle",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: Beating Up Frogs for some Sauce",
                    "quantity": 3
                }
            ]
        }),
        new ItemUsesBase(470, <ItemUsesModel>{
            "item": "Quest32",
            "displayName": "Monster Rating",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "XxX Cattleprod XxX: Ok, NOW it's Peak Gaming!",
                    "quantity": 1000
                }
            ]
        }),
        new ItemUsesBase(471, <ItemUsesModel>{
            "item": "Quest33",
            "displayName": "Player Rating With Letter P",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "XxX Cattleprod XxX: Ok, NOW it's Peak Gaming!",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(472, <ItemUsesModel>{
            "item": "Quest34",
            "displayName": "Player Rating With Letter S",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "XxX Cattleprod XxX: Ok, NOW it's Peak Gaming!",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(473, <ItemUsesModel>{
            "item": "Quest35",
            "displayName": "Googley Eyes",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats64",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "LabJewelRepo",
                    "key": "Purple Navette",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(474, <ItemUsesModel>{
            "item": "Quest36",
            "displayName": "Dootjat Eye",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats52",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching5",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(475, <ItemUsesModel>{
            "item": "Quest37",
            "displayName": "Silver Antique",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "Quest36",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(476, <ItemUsesModel>{
            "item": "Quest38",
            "displayName": "Guild Giftbox",
            "uses": [
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "LabJewelRepo",
                    "key": "Sapphire Pyramite",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(477, <ItemUsesModel>{
            "item": "Quest39",
            "displayName": "Lovey Dovey Letter",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Loveulyte: Heart Hogger",
                    "quantity": 3
                }
            ]
        }),
        new ItemUsesBase(478, <ItemUsesModel>{
            "item": "Quest4",
            "displayName": "Mustard Bottle",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: Beating Up Frogs for some Sauce",
                    "quantity": 3
                }
            ]
        }),
        new ItemUsesBase(479, <ItemUsesModel>{
            "item": "Quest41",
            "displayName": "Flowies",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Dazey: Dressing like a Dork",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Dazey: Literally Physics",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(480, <ItemUsesModel>{
            "item": "Quest45",
            "displayName": "Sesame Seed",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Bandit Bob: The Desert Dungeon Prequest",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(481, <ItemUsesModel>{
            "item": "Quest48",
            "displayName": "Pete the Peanut",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Cactolyte: Peanut De-Aging",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(482, <ItemUsesModel>{
            "item": "Quest58",
            "displayName": "Refurbished Cog",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeI2",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(483, <ItemUsesModel>{
            "item": "Quest59",
            "displayName": "Shuvelle's Vote",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Hoggindaz: Voter Recognition",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(484, <ItemUsesModel>{
            "item": "Quest6",
            "displayName": "Scouting Report",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Scripticus: Stiltzcho, the Leaf Scout",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(485, <ItemUsesModel>{
            "item": "Quest60",
            "displayName": "Yondergreens Vote",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Hoggindaz: Voter Appeasement",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(486, <ItemUsesModel>{
            "item": "Quest61",
            "displayName": "Bill Brr's Vote",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Hoggindaz: Voter Apathy",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(487, <ItemUsesModel>{
            "item": "Quest62",
            "displayName": "Signed Contract",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Yondergreen: Legislative Action",
                    "quantity": 4
                }
            ]
        }),
        new ItemUsesBase(488, <ItemUsesModel>{
            "item": "Quest66",
            "displayName": "Strung Jewels",
            "uses": [
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "LabJewelRepo",
                    "key": "Amethyst Rhinestone",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(489, <ItemUsesModel>{
            "item": "Quest7",
            "displayName": "Strange Rock",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Stiltzcho: No Stone Unturned",
                    "quantity": 4
                }
            ]
        }),
        new ItemUsesBase(490, <ItemUsesModel>{
            "item": "Quest9",
            "displayName": "Picnic Token",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "NPCtoken3",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: King of Food",
                    "quantity": 30
                }
            ]
        }),
        new ItemUsesBase(491, <ItemUsesModel>{
            "item": "Refinery1",
            "displayName": "Redox Salts",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet2",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagTr1",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull2",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagS1",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet3",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagTr3",
                    "quantity": 15
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull3",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagS3",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword2",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows7",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands3",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet5",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod6",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagFi5",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet6",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet4",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull4",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: MATTY STAFFORD",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "RED MALT",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery2",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.SaltLick,
                    "repository": "SaltLickRepo",
                    "key": "Samples taken for the 3D printer are +{% bigger!",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.SaltLick,
                    "repository": "SaltLickRepo",
                    "key": "+4 Obol storage slots per upgrade! Circle, Square, Hexagon, then Sparkle, in that order.",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "ConstructionBuildingRepo",
                    "key": "3D Printer",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "ConstructionBuildingRepo",
                    "key": "Talent Book Library",
                    "quantity": 6
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "ConstructionBuildingRepo",
                    "key": "Pulse Mage",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "ConstructionBuildingRepo",
                    "key": "Fireball Lobber",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "ConstructionBuildingRepo",
                    "key": "Woodular Shrine",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "ConstructionBuildingRepo",
                    "key": "Isaccian Shrine",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Snouts: A Salty Fall",
                    "quantity": 30
                }
            ]
        }),
        new ItemUsesBase(492, <ItemUsesModel>{
            "item": "Refinery2",
            "displayName": "Explosive Salts",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet9",
                    "quantity": 250000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagTr9",
                    "quantity": 300000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: CARPENTER",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "ORANGE MALT",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery3",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.SaltLick,
                    "repository": "SaltLickRepo",
                    "key": "+{% Refinery Speed for all cycle types. In other words, cycles take less time.",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.SaltLick,
                    "repository": "SaltLickRepo",
                    "key": "+{% Class EXP and Skill EXP. Not really sure what those blobulytes do with these souls...",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "ConstructionBuildingRepo",
                    "key": "Death Note",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "ConstructionBuildingRepo",
                    "key": "Salt Lick",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "ConstructionBuildingRepo",
                    "key": "Chest Space",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "ConstructionBuildingRepo",
                    "key": "Boulder Roller",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "ConstructionBuildingRepo",
                    "key": "Frozone Malone",
                    "quantity": 7
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "ConstructionBuildingRepo",
                    "key": "Crystal Shrine",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "ConstructionBuildingRepo",
                    "key": "Pantheon Shrine",
                    "quantity": 7
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Snouts: Gravity VS Salt",
                    "quantity": 50
                }
            ]
        }),
        new ItemUsesBase(493, <ItemUsesModel>{
            "item": "Refinery3",
            "displayName": "Spontaneity Salts",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings28",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings29",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats54",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows8",
                    "quantity": 350
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod7",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSmithingTabs4",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull10",
                    "quantity": 125000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagS9",
                    "quantity": 125000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching11",
                    "quantity": 1000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: MR MASSACRE",
                    "quantity": 8
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery4",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.SaltLick,
                    "repository": "SaltLickRepo",
                    "key": "+{ Max level for talent books from the library. RNG be with you!",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.SaltLick,
                    "repository": "SaltLickRepo",
                    "key": "+{% Liquid rate and Capacity for all liquids in Alchemy.",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Glimbo,
                    "repository": "MineheadGlimboTradeRepo",
                    "key": "2",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "ConstructionBuildingRepo",
                    "key": "Cost Cruncher",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "ConstructionBuildingRepo",
                    "key": "Trapper Drone",
                    "quantity": 30
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "ConstructionBuildingRepo",
                    "key": "Automation Arm",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "ConstructionBuildingRepo",
                    "key": "Stormcaller",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "ConstructionBuildingRepo",
                    "key": "Party Starter",
                    "quantity": 9
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "ConstructionBuildingRepo",
                    "key": "Clover Shrine",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "ConstructionBuildingRepo",
                    "key": "Summereading Shrine",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(494, <ItemUsesModel>{
            "item": "Refinery4",
            "displayName": "Dioxide Synthesis",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats61",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats58",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats59",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats60",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts31",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts28",
                    "quantity": 250
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts29",
                    "quantity": 250
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts30",
                    "quantity": 250
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants9",
                    "quantity": 250
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes23",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching6",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword4",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows9",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands8",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools8",
                    "quantity": 600
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagMi7",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet6",
                    "quantity": 600
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagT7",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FishingRod8",
                    "quantity": 750
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagFi7",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "CatchingNet8",
                    "quantity": 750
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagB7",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet6",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagTr6",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull6",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagS6",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagF7",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM8",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagTr8",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagS8",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: KILL PER KILL",
                    "quantity": 6
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery5",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.SaltLick,
                    "repository": "SaltLickRepo",
                    "key": "+{% Points Earned during Worship Tower Defense from killing monsters.",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.SaltLick,
                    "repository": "SaltLickRepo",
                    "key": "+{% Movement Speed. Doesn't work if you're above 170% move speed already.",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Glimbo,
                    "repository": "MineheadGlimboTradeRepo",
                    "key": "3",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "ConstructionBuildingRepo",
                    "key": "Kraken Cosplayer",
                    "quantity": 7
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "ConstructionBuildingRepo",
                    "key": "Crescent Shrine",
                    "quantity": 12
                }
            ]
        }),
        new ItemUsesBase(495, <ItemUsesModel>{
            "item": "Refinery5",
            "displayName": "Purple Salt",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats68",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts6",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagMi8",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagT8",
                    "quantity": 300
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet11",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagTr11",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet12",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagTr12",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "SHAVED ICE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery6",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.SaltLick,
                    "repository": "SaltLickRepo",
                    "key": "+{% Multikill Rate for all worlds. All of them!",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.SaltLick,
                    "repository": "SaltLickRepo",
                    "key": "+{% Total Damage dealt.",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Glimbo,
                    "repository": "MineheadGlimboTradeRepo",
                    "key": "6",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "ConstructionBuildingRepo",
                    "key": "Poisonic Elder",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "ConstructionBuildingRepo",
                    "key": "Undead Shrine",
                    "quantity": 14
                }
            ]
        }),
        new ItemUsesBase(496, <ItemUsesModel>{
            "item": "Refinery6",
            "displayName": "Nullo Salt",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeI3",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats71",
                    "quantity": 800
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts33",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants25",
                    "quantity": 600
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes25",
                    "quantity": 700
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching7",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword5",
                    "quantity": 750
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows10",
                    "quantity": 750
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands9",
                    "quantity": 800
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagFi8",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagB8",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagTr7",
                    "quantity": 800
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagS7",
                    "quantity": 800
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagF8",
                    "quantity": 800
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM9",
                    "quantity": 800
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSmithingTabs5",
                    "quantity": 600
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats74",
                    "quantity": 4000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts34",
                    "quantity": 2800
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants8",
                    "quantity": 1600
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes34",
                    "quantity": 750
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet8",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull9",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull12",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagS11",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull13",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagS12",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery7",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.SaltLick,
                    "repository": "SaltLickRepo",
                    "key": "+{% Cooking Mastery EXP gain, a feature unlocked via Rift 61 deep in World 4.",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Glimbo,
                    "repository": "MineheadGlimboTradeRepo",
                    "key": "8",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "ConstructionBuildingRepo",
                    "key": "Atom Collider",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "ConstructionBuildingRepo",
                    "key": "Voidinator",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "ConstructionBuildingRepo",
                    "key": "Primordial Shrine",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(497, <ItemUsesModel>{
            "item": "Refinery7",
            "displayName": "Crosslink Salt",
            "uses": [
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery8",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Glimbo,
                    "repository": "MineheadGlimboTradeRepo",
                    "key": "11",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(498, <ItemUsesModel>{
            "item": "Refinery8",
            "displayName": "Propagated Salt",
            "uses": [
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery9",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Glimbo,
                    "repository": "MineheadGlimboTradeRepo",
                    "key": "12",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(499, <ItemUsesModel>{
            "item": "Refinery9",
            "displayName": "Anionic Salt",
            "uses": [
                {
                    "kind": UseKindEnum.Glimbo,
                    "repository": "MineheadGlimboTradeRepo",
                    "key": "21",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(500, <ItemUsesModel>{
            "item": "ResetFrag",
            "displayName": "Talent Point Reset Fragment",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "ResetCompletedS",
                    "quantity": 25
                }
            ]
        }),
        new ItemUsesBase(501, <ItemUsesModel>{
            "item": "SaharanFoal",
            "displayName": "Tundra Logs",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands3",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet5",
                    "quantity": 15000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagT5",
                    "quantity": 20000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: CALL ME ASH",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "THE SPANISH SAHARA",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(502, <ItemUsesModel>{
            "item": "Secretstone",
            "displayName": "Secretstone",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Secretkeeper: The Few, the Proud",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(503, <ItemUsesModel>{
            "item": "Sewers1",
            "displayName": "Corn Kernels",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts18",
                    "quantity": 600
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats26",
                    "quantity": 4000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Dudes Next Door",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(504, <ItemUsesModel>{
            "item": "Sewers1b",
            "displayName": "Golden Plop",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeG3",
                    "quantity": 12
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings11",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands6",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM5",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "InvBag103",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "LabJewelRepo",
                    "key": "Sapphire Rhombol",
                    "quantity": 30
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Down Undelivery",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Goldric: Criminal Code of Conduct",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(505, <ItemUsesModel>{
            "item": "Sewers2",
            "displayName": "Rats Tail",
            "uses": [
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "TAIL TIME",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Dudes Next Door",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(506, <ItemUsesModel>{
            "item": "Sewers3",
            "displayName": "Bonemeal",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Meel: Waitin' for the Cards to Drop",
                    "quantity": 777
                }
            ]
        }),
        new ItemUsesBase(507, <ItemUsesModel>{
            "item": "SilverPen",
            "displayName": "Silver Pen",
            "uses": [
                {
                    "kind": UseKindEnum.Glimbo,
                    "repository": "MineheadGlimboTradeRepo",
                    "key": "20",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(508, <ItemUsesModel>{
            "item": "SmithingHammerChisel",
            "displayName": "Sculpting Tools",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Town Marble: Visualizing the Sculpture Within...",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: Luncheon with the Inlaws",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(509, <ItemUsesModel>{
            "item": "SnowA1",
            "displayName": "Floof Ploof",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants6",
                    "quantity": 8000
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "FUR REFRESHER",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery4",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 250
                }
            ]
        }),
        new ItemUsesBase(510, <ItemUsesModel>{
            "item": "SnowA2",
            "displayName": "Melty Cube",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching4",
                    "quantity": 70000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword2",
                    "quantity": 25000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "InvBag109",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "Quest68",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: COGS FOR HANDS",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.AnvilPoint,
                    "repository": "AnvilPointCostFacts",
                    "key": "226-250",
                    "quantity": 97751
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 230
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Djonnut: The Blue New World",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Iceland Irwin: Crikey, it's cold out!",
                    "quantity": 250
                }
            ]
        }),
        new ItemUsesBase(511, <ItemUsesModel>{
            "item": "SnowA2a",
            "displayName": "Yellow Snowflake",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching5",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "InvBag109",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "LabJewelRepo",
                    "key": "Emerald Navette",
                    "quantity": 80
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Down Undelivery",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(512, <ItemUsesModel>{
            "item": "SnowA3",
            "displayName": "Moustache Comb",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools7",
                    "quantity": 15000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: CALL ME BOB",
                    "quantity": 120
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 220
                }
            ]
        }),
        new ItemUsesBase(513, <ItemUsesModel>{
            "item": "SnowA4",
            "displayName": "Ram Wool",
            "uses": [
                {
                    "kind": UseKindEnum.AnvilPoint,
                    "repository": "AnvilPointCostFacts",
                    "key": "351-375",
                    "quantity": 181978
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(514, <ItemUsesModel>{
            "item": "SnowB1",
            "displayName": "Sticky Stick",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM6",
                    "quantity": 15000
                },
                {
                    "kind": UseKindEnum.AnvilPoint,
                    "repository": "AnvilPointCostFacts",
                    "key": "251-280",
                    "quantity": 137768
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 210
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Djonnut: The Blue New World",
                    "quantity": 2500
                }
            ]
        }),
        new ItemUsesBase(515, <ItemUsesModel>{
            "item": "SnowB2",
            "displayName": "Mamooth Tusk",
            "uses": [
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "ETRUSCAN LAGER",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Djonnut: The Blue New World",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Shuvelle: Mayoral Sack Size",
                    "quantity": 8000
                }
            ]
        }),
        new ItemUsesBase(516, <ItemUsesModel>{
            "item": "SnowB2a",
            "displayName": "Ice Age 3",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM6",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes23",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "DNAgun2",
                    "quantity": 30
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "LabJewelRepo",
                    "key": "Emerald Rhombol",
                    "quantity": 120
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Down Undelivery",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Shuvelle: Mayoral Movie Taste",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(517, <ItemUsesModel>{
            "item": "SnowB3",
            "displayName": "Pen",
            "uses": [
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "VISIBLE INK",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.AnvilPoint,
                    "repository": "AnvilPointCostFacts",
                    "key": "281-310",
                    "quantity": 161274
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 170
                }
            ]
        }),
        new ItemUsesBase(518, <ItemUsesModel>{
            "item": "SnowB4",
            "displayName": "Cracked Glass",
            "uses": [
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery5",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 160
                }
            ]
        }),
        new ItemUsesBase(519, <ItemUsesModel>{
            "item": "SnowB5",
            "displayName": "Snow Ball",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "Quest68",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "SNOW SLURRY",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 180
                }
            ]
        }),
        new ItemUsesBase(520, <ItemUsesModel>{
            "item": "SnowC1",
            "displayName": "Sippy Straw",
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: SMART BOI TALENT",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "SIPPY CUP",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "LabChipRepo",
                    "key": "Galvanic Nanochip",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.AnvilPoint,
                    "repository": "AnvilPointCostFacts",
                    "key": "311-350",
                    "quantity": 253626
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 150
                }
            ]
        }),
        new ItemUsesBase(521, <ItemUsesModel>{
            "item": "SnowC2",
            "displayName": "Cryosnake Skin",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts6",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 145
                }
            ]
        }),
        new ItemUsesBase(522, <ItemUsesModel>{
            "item": "SnowC3",
            "displayName": "Audio Cord",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts27",
                    "quantity": 75000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM7",
                    "quantity": 20000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 140
                }
            ]
        }),
        new ItemUsesBase(523, <ItemUsesModel>{
            "item": "SnowC4",
            "displayName": "Contact Lense",
            "uses": [
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "40-40 PURITY",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery6",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 135
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Bellows: Optometric Hoarder",
                    "quantity": 14000
                }
            ]
        }),
        new ItemUsesBase(524, <ItemUsesModel>{
            "item": "SnowC4a",
            "displayName": "Black Lense",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword3",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows8",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands7",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM7",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeI3",
                    "quantity": 60
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants9",
                    "quantity": 8
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "LabJewelRepo",
                    "key": "Emerald Pyramite",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Down Undelivery",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Bellows: Optometric Hoarder",
                    "quantity": 4
                }
            ]
        }),
        new ItemUsesBase(525, <ItemUsesModel>{
            "item": "SnowC5",
            "displayName": "Blood Bone",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats68",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 50
                }
            ]
        }),
        new ItemUsesBase(526, <ItemUsesModel>{
            "item": "Soul1",
            "displayName": "Forest Soul",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull2",
                    "quantity": 250
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagS1",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts15",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows7",
                    "quantity": 7000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: BOW JACK",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: PURPLE BARGAIN",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "SIPPY SOUL",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Prayer,
                    "repository": "WorshipPrayerRepo",
                    "key": "Big Brain Time",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Prayer,
                    "repository": "WorshipPrayerRepo",
                    "key": "Skilled Dimwit",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Prayer,
                    "repository": "WorshipPrayerRepo",
                    "key": "Unending Energy",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Prayer,
                    "repository": "WorshipPrayerRepo",
                    "key": "Shiny Snitch",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Prayer,
                    "repository": "WorshipPrayerRepo",
                    "key": "Zerg Rushogen",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Prayer,
                    "repository": "WorshipPrayerRepo",
                    "key": "Some Prayer Name0",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Prayer,
                    "repository": "WorshipPrayerRepo",
                    "key": "Some Prayer Name0",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Prayer,
                    "repository": "WorshipPrayerRepo",
                    "key": "Some Prayer Name0",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Prayer,
                    "repository": "WorshipPrayerRepo",
                    "key": "Some Prayer Name0",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Prayer,
                    "repository": "WorshipPrayerRepo",
                    "key": "Some Prayer Name0",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Prayer,
                    "repository": "WorshipPrayerRepo",
                    "key": "Some Prayer Name0",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(527, <ItemUsesModel>{
            "item": "Soul2",
            "displayName": "Dune Soul",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull3",
                    "quantity": 1200
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagS3",
                    "quantity": 1500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "FoodWorship1",
                    "quantity": 70
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: SAMPLE IT",
                    "quantity": 15
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "CHONKER CHUG",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery4",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Prayer,
                    "repository": "WorshipPrayerRepo",
                    "key": "Tachion of the Titans",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Prayer,
                    "repository": "WorshipPrayerRepo",
                    "key": "Balance of Precision",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Prayer,
                    "repository": "WorshipPrayerRepo",
                    "key": "Midas Minded",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Prayer,
                    "repository": "WorshipPrayerRepo",
                    "key": "Jawbreaker",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(528, <ItemUsesModel>{
            "item": "Soul3",
            "displayName": "Rooted Soul",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull4",
                    "quantity": 7000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagS4",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagS5",
                    "quantity": 30000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: CUZ I CATCH EM ALL",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Prayer,
                    "repository": "WorshipPrayerRepo",
                    "key": "The Royal Sampler",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Prayer,
                    "repository": "WorshipPrayerRepo",
                    "key": "Antifun Spirit",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Prayer,
                    "repository": "WorshipPrayerRepo",
                    "key": "Circular Criticals",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Prayer,
                    "repository": "WorshipPrayerRepo",
                    "key": "Ruck Sack",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(529, <ItemUsesModel>{
            "item": "Soul4",
            "displayName": "Frigid Soul",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands7",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull5",
                    "quantity": 8000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSmithingTabs4",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeI2",
                    "quantity": 12500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull6",
                    "quantity": 40000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagS6",
                    "quantity": 90000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: ORANGE BARGAIN",
                    "quantity": 30
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "SLOWERGY DRINK",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery6",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Prayer,
                    "repository": "WorshipPrayerRepo",
                    "key": "Fibers of Absence",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Prayer,
                    "repository": "WorshipPrayerRepo",
                    "key": "Vacuous Tissue",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Prayer,
                    "repository": "WorshipPrayerRepo",
                    "key": "Beefy For Real",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(530, <ItemUsesModel>{
            "item": "Soul5",
            "displayName": "Squishy Soul",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands9",
                    "quantity": 15000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull7",
                    "quantity": 60000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagS7",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "InvBag111",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: TREE SLEEPER",
                    "quantity": 60
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "SPOOK PINT",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "LabChipRepo",
                    "key": "Silkrode Motherboard",
                    "quantity": 2000000
                },
                {
                    "kind": UseKindEnum.Prayer,
                    "repository": "WorshipPrayerRepo",
                    "key": "Balance of Pain",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Prayer,
                    "repository": "WorshipPrayerRepo",
                    "key": "Balance of Proficiency",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Prayer,
                    "repository": "WorshipPrayerRepo",
                    "key": "Glitterbug",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(531, <ItemUsesModel>{
            "item": "Soul6",
            "displayName": "Oozie Soul",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull9",
                    "quantity": 125000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagS8",
                    "quantity": 800000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull10",
                    "quantity": 3000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagS9",
                    "quantity": 2000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: SLABI OREFISH",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "OOZIE OOBLEK",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(532, <ItemUsesModel>{
            "item": "Soul7",
            "displayName": "Breezy Soul",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants30",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull11",
                    "quantity": 5000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagS10",
                    "quantity": 5000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: ESSENCE BOOST",
                    "quantity": 250
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "REFRESHMENT",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery7",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(533, <ItemUsesModel>{
            "item": "Soul8",
            "displayName": "Deepsea Soul",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword10",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows15",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands14",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull12",
                    "quantity": 50000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagS11",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword11",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows16",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands15",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull13",
                    "quantity": 50000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagS12",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: DUST BUBBLE",
                    "quantity": 300
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "OCTOSODA",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery9",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Glimbo,
                    "repository": "MineheadGlimboTradeRepo",
                    "key": "13",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(534, <ItemUsesModel>{
            "item": "Spelunking0",
            "displayName": "Chapter One 'The Fear Within'",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes41",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes42",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "CHAPTER CHUG",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(535, <ItemUsesModel>{
            "item": "Spelunking1",
            "displayName": "Chapter Two 'Decay Surrounds'",
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: DMG OF THE MOON",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(536, <ItemUsesModel>{
            "item": "Spelunking2",
            "displayName": "Chapter Three 'This is Gospel'",
            "uses": [
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "PAPER PINT",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(537, <ItemUsesModel>{
            "item": "Spelunking4",
            "displayName": "Chapter Five 'Sunken Plunder'",
            "uses": [
                {
                    "kind": UseKindEnum.Glimbo,
                    "repository": "MineheadGlimboTradeRepo",
                    "key": "19",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(538, <ItemUsesModel>{
            "item": "Spelunking5",
            "displayName": "Chapter Six 'Kelp Primeval'",
            "uses": [
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "CANTEEN READ",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(539, <ItemUsesModel>{
            "item": "SpiA1",
            "displayName": "Leafy Droplet",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants29",
                    "quantity": 5000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM11",
                    "quantity": 3000000
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "LabJewelRepo",
                    "key": "Pure Opal Rhinestone",
                    "quantity": 3000000
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Spirit Sungmin: Mind, Body, Soul, Tasks",
                    "quantity": 2500
                }
            ]
        }),
        new ItemUsesBase(540, <ItemUsesModel>{
            "item": "SpiA2",
            "displayName": "Rice Cake",
            "uses": [
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "RICECAKORADE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Spirit Sungmin: Mind, Body, Soul, Tasks",
                    "quantity": 1000
                }
            ]
        }),
        new ItemUsesBase(541, <ItemUsesModel>{
            "item": "SpiA2b",
            "displayName": "Stacked Rice Cake",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching10",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM11",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: ENDGAME EFF I",
                    "quantity": 150
                }
            ]
        }),
        new ItemUsesBase(542, <ItemUsesModel>{
            "item": "SpiA3",
            "displayName": "Bamboo",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword8",
                    "quantity": 4000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM11",
                    "quantity": 1200000
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Spirit Sungmin: Mind, Body, Soul, Tasks",
                    "quantity": 500
                }
            ]
        }),
        new ItemUsesBase(543, <ItemUsesModel>{
            "item": "SpiA4",
            "displayName": "Leafy Horn",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows13",
                    "quantity": 4000000
                }
            ]
        }),
        new ItemUsesBase(544, <ItemUsesModel>{
            "item": "SpiA5",
            "displayName": "Wooden Aortic Mass",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands12",
                    "quantity": 4000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: CROPIUS MAPPER",
                    "quantity": 1000
                }
            ]
        }),
        new ItemUsesBase(545, <ItemUsesModel>{
            "item": "SpiB1",
            "displayName": "Leafy Branch",
            "uses": [
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "GREENLEAF TEA",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(546, <ItemUsesModel>{
            "item": "SpiB2",
            "displayName": "Light Lantern",
            "uses": [
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery7",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(547, <ItemUsesModel>{
            "item": "SpiB2b",
            "displayName": "Dark Lantern",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant35",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching11",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM12",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant35",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSmithingTabs8",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "LabJewelRepo",
                    "key": "Pure Opal Navette",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "LabJewelRepo",
                    "key": "Deadly Wrath Jewel",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "LabJewelRepo",
                    "key": "North Winds Jewel",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "LabJewelRepo",
                    "key": "Eternal Energy Jewel",
                    "quantity": 1000
                }
            ]
        }),
        new ItemUsesBase(548, <ItemUsesModel>{
            "item": "SpiB3",
            "displayName": "Troll Flower",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes38",
                    "quantity": 10000000
                }
            ]
        }),
        new ItemUsesBase(549, <ItemUsesModel>{
            "item": "SpiB4",
            "displayName": "Chopped Leek",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants30",
                    "quantity": 10000000
                }
            ]
        }),
        new ItemUsesBase(550, <ItemUsesModel>{
            "item": "SpiC1",
            "displayName": "Shattered Ceramic",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts38",
                    "quantity": 10000000
                }
            ]
        }),
        new ItemUsesBase(551, <ItemUsesModel>{
            "item": "SpiC2",
            "displayName": "Eviscerated Chunk",
            "uses": [
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "GIBBED DRINK",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(552, <ItemUsesModel>{
            "item": "SpiD1",
            "displayName": "Royal Yolk",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools15",
                    "quantity": 5000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM12",
                    "quantity": 1000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: LO COST MO JADE",
                    "quantity": 2500
                }
            ]
        }),
        new ItemUsesBase(553, <ItemUsesModel>{
            "item": "SpiD2",
            "displayName": "Royal Fabric",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant35",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats106",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet10",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM12",
                    "quantity": 3000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant35",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSmithingTabs8",
                    "quantity": 10000000
                }
            ]
        }),
        new ItemUsesBase(554, <ItemUsesModel>{
            "item": "SpiD3",
            "displayName": "Royal Headpiece",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings36",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings36",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentRings36",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "ROYALE COLA",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(555, <ItemUsesModel>{
            "item": "StampA12",
            "displayName": "Vitality Stamp",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Papua Piggea: Stamp Collecting",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(556, <ItemUsesModel>{
            "item": "StampA3",
            "displayName": "Mana Stamp",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Papua Piggea: Stamp Collecting",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(557, <ItemUsesModel>{
            "item": "StampA5",
            "displayName": "Target Stamp",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Papua Piggea: Stamp Collecting",
                    "quantity": 3
                }
            ]
        }),
        new ItemUsesBase(558, <ItemUsesModel>{
            "item": "StampA8",
            "displayName": "Kapow Stamp",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Papua Piggea: Oinko Boinko",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(559, <ItemUsesModel>{
            "item": "StampC3",
            "displayName": "Crystallin",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Papua Piggea: Crystal Crime Stopper",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(560, <ItemUsesModel>{
            "item": "Starfire",
            "displayName": "Starfire Ore",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagMi8",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagMi9",
                    "quantity": 900000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(561, <ItemUsesModel>{
            "item": "StarfireBar",
            "displayName": "Starfire Bar",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats71",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts33",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants25",
                    "quantity": 4000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes25",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching7",
                    "quantity": 50000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword5",
                    "quantity": 3000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows10",
                    "quantity": 3000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands9",
                    "quantity": 3000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools12",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSmithingTabs5",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats74",
                    "quantity": 20000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts34",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants8",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes34",
                    "quantity": 3000
                }
            ]
        }),
        new ItemUsesBase(562, <ItemUsesModel>{
            "item": "StoneA3b",
            "displayName": "Armor Upgrade Stone C",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats52",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(563, <ItemUsesModel>{
            "item": "StumpTree",
            "displayName": "Veiny Logs",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "BadgeG2",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: ALL FOR KILL",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "LabChipRepo",
                    "key": "Conductive Nanochip",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Simple Shippin",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(564, <ItemUsesModel>{
            "item": "TestObj1",
            "displayName": "Wooden Spear",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant10",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(565, <ItemUsesModel>{
            "item": "TestObj3",
            "displayName": "Royal Bayonet",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword1",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(566, <ItemUsesModel>{
            "item": "TestObj7",
            "displayName": "Steel Axe",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts20",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TestObj3",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Desert Davey: U Cool?",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(567, <ItemUsesModel>{
            "item": "Timecandy1",
            "displayName": "1 HR Time Candy",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "Timecandy2",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "LabJewelRepo",
                    "key": "Purple Rhombol",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Omar Da Ogar: Helping Omar Again",
                    "quantity": 24
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Bill Brr: Have a Candy",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(568, <ItemUsesModel>{
            "item": "Timecandy2",
            "displayName": "2 HR Time Candy",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "Timecandy3",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Omar Da Ogar: Helping Omar Again",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Bill Brr: Have a Candy",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(569, <ItemUsesModel>{
            "item": "Timecandy3",
            "displayName": "4 HR Time Candy",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "Timecandy4",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Omar Da Ogar: Helping Omar Again",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(570, <ItemUsesModel>{
            "item": "Timecandy4",
            "displayName": "12 HR Time Candy",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "Timecandy5",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(571, <ItemUsesModel>{
            "item": "Timecandy5",
            "displayName": "24 HR Time Candy",
            "uses": [
                {
                    "kind": UseKindEnum.Glimbo,
                    "repository": "MineheadGlimboTradeRepo",
                    "key": "10",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(572, <ItemUsesModel>{
            "item": "ToiletTree",
            "displayName": "Potty Rolls",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching3",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: COOKIN ROADKILL",
                    "quantity": 75
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: PROWESESSARY",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "TEA WITH PEA",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Simple Shippin",
                    "quantity": 125
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Funguy: Wicked Party Cleanup",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(573, <ItemUsesModel>{
            "item": "TrapBoxSet1",
            "displayName": "Cardboard Traps",
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Pelt for the Pelt God",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(574, <ItemUsesModel>{
            "item": "TrapBoxSet10",
            "displayName": "Containment of the Zrgyios",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet11",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet12",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(575, <ItemUsesModel>{
            "item": "TrapBoxSet3",
            "displayName": "Wooden Traps",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet4",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(576, <ItemUsesModel>{
            "item": "TrapBoxSet4",
            "displayName": "Natural Traps",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet5",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(577, <ItemUsesModel>{
            "item": "TrapBoxSet5",
            "displayName": "Steel Traps",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet6",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(578, <ItemUsesModel>{
            "item": "TrapBoxSet6",
            "displayName": "Meaty Traps",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet7",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(579, <ItemUsesModel>{
            "item": "TrapBoxSet7",
            "displayName": "Royal Traps",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet8",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(580, <ItemUsesModel>{
            "item": "TrapBoxSet8",
            "displayName": "Egalitarian Traps",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(581, <ItemUsesModel>{
            "item": "TrapBoxSet9",
            "displayName": "Forbidden Traps",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "TrapBoxSet10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(582, <ItemUsesModel>{
            "item": "Tree10",
            "displayName": "Dandielogs",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword6",
                    "quantity": 500000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows11",
                    "quantity": 500000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands10",
                    "quantity": 500000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "Bullet3",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSmithingTabs6",
                    "quantity": 2000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: BIT BY BIT",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(583, <ItemUsesModel>{
            "item": "Tree11",
            "displayName": "Willow Logs",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats105",
                    "quantity": 3000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet12",
                    "quantity": 3000000
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "WILLOW SIPPY",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(584, <ItemUsesModel>{
            "item": "Tree12",
            "displayName": "Bamboo Logs",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes37",
                    "quantity": 2500000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagT10",
                    "quantity": 2000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: ESSENCE BOOST",
                    "quantity": 500
                }
            ]
        }),
        new ItemUsesBase(585, <ItemUsesModel>{
            "item": "Tree13",
            "displayName": "Effervescent Logs",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts38",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword9",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows14",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands13",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet10",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagT11",
                    "quantity": 5000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSmithingTabs7",
                    "quantity": 25000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: ESSENCE BOOST",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "DED SAP",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(586, <ItemUsesModel>{
            "item": "Tree14",
            "displayName": "Seaweed Logs",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants32",
                    "quantity": 5000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet13",
                    "quantity": 3000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagT12",
                    "quantity": 50000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants33",
                    "quantity": 5000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet14",
                    "quantity": 3000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagT13",
                    "quantity": 50000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: FASTER NRG",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "SIPPY SEAWEED",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(587, <ItemUsesModel>{
            "item": "Tree7",
            "displayName": "Wispy Lumber",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants21",
                    "quantity": 75000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet7",
                    "quantity": 50000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagT6",
                    "quantity": 30000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: IGNORE OVERDUES",
                    "quantity": 120
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery6",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(588, <ItemUsesModel>{
            "item": "Tree8",
            "displayName": "Cubed Logs",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts33",
                    "quantity": 400000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet8",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagT8",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSmithingTabs5",
                    "quantity": 200000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: MATRIX EVOLVED",
                    "quantity": 250
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "LabChipRepo",
                    "key": "Wood Chip",
                    "quantity": 250000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 300
                }
            ]
        }),
        new ItemUsesBase(589, <ItemUsesModel>{
            "item": "Tree9",
            "displayName": "Maple Logs",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentToolsHatchet9",
                    "quantity": 250000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagT9",
                    "quantity": 900000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: SLABO CRITTERBUG",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "MAPLE SYRUP",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(590, <ItemUsesModel>{
            "item": "TreeInterior1",
            "displayName": "Stick",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts23",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Dudes Next Door",
                    "quantity": 80
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Sprout: Sticks and Stone Something Something Bones...",
                    "quantity": 500
                }
            ]
        }),
        new ItemUsesBase(591, <ItemUsesModel>{
            "item": "TreeInterior1b",
            "displayName": "Woodular Circle",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats67",
                    "quantity": 15
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats22",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows6",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM5",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "Quest35",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "LabJewelRepo",
                    "key": "Sapphire Navette",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Down Undelivery",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Dazey: Literally Physics",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(592, <ItemUsesModel>{
            "item": "TreeInterior2",
            "displayName": "Acorn",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats67",
                    "quantity": 25000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeOrderRepo",
                    "key": "Dudes Next Door",
                    "quantity": 70
                }
            ]
        }),
        new ItemUsesBase(593, <ItemUsesModel>{
            "item": "TrollPart",
            "displayName": "Troll Scales",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats74",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts34",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants8",
                    "quantity": 15
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes34",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(594, <ItemUsesModel>{
            "item": "Trophy2",
            "displayName": "Lucky Lad",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "Trophy20",
                    "quantity": 75
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPendant30",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(595, <ItemUsesModel>{
            "item": "Void",
            "displayName": "Void Ore",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagMi6",
                    "quantity": 40000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: SEVERAPURPLE",
                    "quantity": 175
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "VOID VIAL",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(596, <ItemUsesModel>{
            "item": "VoidBar",
            "displayName": "Void Bar",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentHats54",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShirts27",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPants21",
                    "quantity": 650
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentShoes22",
                    "quantity": 725
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentTools11",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSmithingTabs4",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery6",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(597, <ItemUsesModel>{
            "item": "W7item0",
            "displayName": "Rockenstone",
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: DMG OF THE SUN",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(598, <ItemUsesModel>{
            "item": "W7item1",
            "displayName": "Sheetmetal",
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: KATTLE DA GOAT",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(599, <ItemUsesModel>{
            "item": "W7item2",
            "displayName": "Popcorn",
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Kazam Cauldron: CODFREY RULZ OK",
                    "quantity": 20
                }
            ]
        }),
        new ItemUsesBase(600, <ItemUsesModel>{
            "item": "WorshipSkull10",
            "displayName": "Cultist Skull",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull11",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(601, <ItemUsesModel>{
            "item": "WorshipSkull11",
            "displayName": "Crystal Skull of Esquire Vnoze",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull12",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull13",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(602, <ItemUsesModel>{
            "item": "WorshipSkull3",
            "displayName": "Horned Skull",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull4",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(603, <ItemUsesModel>{
            "item": "WorshipSkull4",
            "displayName": "Prickle Skull",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull5",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(604, <ItemUsesModel>{
            "item": "WorshipSkull5",
            "displayName": "Manifested Skull",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull6",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(605, <ItemUsesModel>{
            "item": "WorshipSkull6",
            "displayName": "Glauss Skull",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull7",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(606, <ItemUsesModel>{
            "item": "WorshipSkull7",
            "displayName": "Luciferian Skull",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(607, <ItemUsesModel>{
            "item": "WorshipSkull8",
            "displayName": "Slush Skull",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(608, <ItemUsesModel>{
            "item": "WorshipSkull9",
            "displayName": "Dreadnaught Skull",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "WorshipSkull10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(609, <ItemUsesModel>{
            "item": "w7A1",
            "displayName": "Equinox Flesh",
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: DOUBLE PAGEY",
                    "quantity": 4000
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery8",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Wavey Wayne: Briny Tasks",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(610, <ItemUsesModel>{
            "item": "w7A11",
            "displayName": "Crabclaw",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM13",
                    "quantity": 1000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM14",
                    "quantity": 1000000
                }
            ]
        }),
        new ItemUsesBase(611, <ItemUsesModel>{
            "item": "w7A12",
            "displayName": "Guardian Mace",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching12",
                    "quantity": 500000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentPunching13",
                    "quantity": 500000000
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "CRABOMAYSE",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(612, <ItemUsesModel>{
            "item": "w7A2",
            "displayName": "Doodlefins",
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Quicc Cauldron: SPAPUNKIE",
                    "quantity": 4000
                }
            ]
        }),
        new ItemUsesBase(613, <ItemUsesModel>{
            "item": "w7A3",
            "displayName": "Earl Tail",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword10",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentSword11",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "WRIGGLE WATER",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Wavey Wayne: Briny Tasks",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(614, <ItemUsesModel>{
            "item": "w7A4",
            "displayName": "Cracked Shell",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows15",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentBows16",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: DMG OF THE SOUL",
                    "quantity": 4000
                }
            ]
        }),
        new ItemUsesBase(615, <ItemUsesModel>{
            "item": "w7A5",
            "displayName": "Scaled Fragment",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands14",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "EquipmentWands15",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "SCALE ON ICE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Wavey Wayne: Briny Tasks",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(616, <ItemUsesModel>{
            "item": "w7A6",
            "displayName": "Clammy Chunk",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM13",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM14",
                    "quantity": 1000
                }
            ]
        }),
        new ItemUsesBase(617, <ItemUsesModel>{
            "item": "w7A8",
            "displayName": "Pufferflesh",
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "High-IQ Cauldron: TACHYON BUBBLE",
                    "quantity": 4000
                }
            ]
        }),
        new ItemUsesBase(618, <ItemUsesModel>{
            "item": "w7A9",
            "displayName": "Demonflesh",
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM13",
                    "quantity": 200000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "AnvilRecipeRepo",
                    "key": "MaxCapBagM14",
                    "quantity": 200000
                }
            ]
        }),
        new ItemUsesBase(619, <ItemUsesModel>{
            "item": "w7B10",
            "displayName": "Magmaspike",
            "uses": [
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "SPIKED DRINK",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery9",
                    "quantity": 50
                }
            ]
        }),
        new ItemUsesBase(620, <ItemUsesModel>{
            "item": "w7B11b",
            "displayName": "Pirate Anchor",
            "uses": [
                {
                    "kind": UseKindEnum.Glimbo,
                    "repository": "MineheadGlimboTradeRepo",
                    "key": "15",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(621, <ItemUsesModel>{
            "item": "w7B12b",
            "displayName": "Pirate Ship Figurine",
            "uses": [
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "AlchemyVialRepo",
                    "key": "SHIPINABOTTLE",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(622, <ItemUsesModel>{
            "item": "w7B1b",
            "displayName": "Immaculate Eye",
            "uses": [
                {
                    "kind": UseKindEnum.Glimbo,
                    "repository": "MineheadGlimboTradeRepo",
                    "key": "4",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(623, <ItemUsesModel>{
            "item": "w7B2",
            "displayName": "Bubble N Chains",
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "AlchemyBubbleRepo",
                    "key": "Power Cauldron: ROYAL RICHES",
                    "quantity": 10000
                }
            ]
        })    
]
}
