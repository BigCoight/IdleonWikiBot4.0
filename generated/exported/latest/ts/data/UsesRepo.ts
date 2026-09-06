import { UseKindEnum } from '../enum/useKindEnum';
import { GameText } from '../model/gameText';
import { ItemUsesModel } from '../model/itemUsesModel';
import { UseModel } from '../model/useModel';

export class ItemUsesBase { constructor(public index: number, public data: ItemUsesModel) { } }



export const initUsesRepo = () => {
    return [    
        new ItemUsesBase(0, <ItemUsesModel>{
            "item": "AlienTree",
            "displayName": new GameText("Alien_Hive_Chunk"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword4",
                    "quantity": 90000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet6",
                    "quantity": 110000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagT7",
                    "quantity": 110000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "InvBag111",
                    "quantity": 20000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: NICKEL OF WISDOM",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 300
                }
            ]
        }),
        new ItemUsesBase(1, <ItemUsesModel>{
            "item": "BabaYagaETC",
            "displayName": new GameText("Baba_Yaga_Baby|Eggs"),
            "uses": [
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "JewelRepo",
                    "key": "Emerald Rhinestone",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(2, <ItemUsesModel>{
            "item": "BadgeD1",
            "displayName": new GameText("Yumyum_Desert_NPC|Completion_Token"),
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
            "displayName": new GameText("Yumyum_Skills|Completion_Token"),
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
            "displayName": new GameText("Yumyum_Misc|Completion_Token"),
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
            "displayName": new GameText("Blunderhills_NPC|Completion_Token"),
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
            "displayName": new GameText("Blunder_Skills|Completion_Token"),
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
            "displayName": new GameText("Blunderhills_Misc|Completion_Token"),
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
            "displayName": new GameText("Tundra_NPC|Completion_Token"),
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
            "displayName": new GameText("Tundra_Skills|Completion_Token"),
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
            "displayName": new GameText("Tundra_Misc|Completion_Token"),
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
            "displayName": new GameText("BallJoePickle"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: BALL PICKLE JAR",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "BALL PICKLE JAR",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(12, <ItemUsesModel>{
            "item": "BirchTree",
            "displayName": new GameText("Bleach_Logs"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats16",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows3",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBag9",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats8",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts20",
                    "quantity": 325
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants15",
                    "quantity": 700
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "Peanut",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts25",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: STARTUE EXP",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
            "displayName": new GameText("Bits"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: SPEAR POWAH",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: BOW POWER",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: WAND PAWUR",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: BOATY BUBBLE",
                    "quantity": 5000
                }
            ]
        }),
        new ItemUsesBase(14, <ItemUsesModel>{
            "item": "BobJoePickle",
            "displayName": new GameText("BobJoePickle"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: PICKLE JAR",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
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
            "displayName": new GameText("Fly"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants23",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet2",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB1",
                    "quantity": 180
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats28",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "Bullet",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes19",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes29",
                    "quantity": 300000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: WYOMING BLOOD",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: FLY IN MY DRINK",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "FLY IN MY DRINK",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "ChipRepo",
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
                    "repository": "PostOfficeRepo",
                    "key": "Simple Shippin",
                    "quantity": 120
                }
            ]
        }),
        new ItemUsesBase(16, <ItemUsesModel>{
            "item": "Bug10",
            "displayName": new GameText("Dust_Mote"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats77",
                    "quantity": 80000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "Bullet3",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs6",
                    "quantity": 1000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: GIFTS ABOUND",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: DUSTED DRINK",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "DUSTED DRINK",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(17, <ItemUsesModel>{
            "item": "Bug11",
            "displayName": new GameText("Dream_Particulate"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching10",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet11",
                    "quantity": 2000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB10",
                    "quantity": 2000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: DREAMY DRINK",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "DREAMY DRINK",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(18, <ItemUsesModel>{
            "item": "Bug12",
            "displayName": new GameText("Ladybug"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword8",
                    "quantity": 1000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows13",
                    "quantity": 1000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands12",
                    "quantity": 1000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: ESSENCE BOOST",
                    "quantity": 1500
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: LADYBUG SERUM",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "LADYBUG SERUM",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(19, <ItemUsesModel>{
            "item": "Bug13",
            "displayName": new GameText("Firefly"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes38",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet12",
                    "quantity": 5000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB11",
                    "quantity": 5000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs7",
                    "quantity": 25000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: TOME AGILITY",
                    "quantity": 750
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: FIREFLY GROG",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "FIREFLY GROG",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(20, <ItemUsesModel>{
            "item": "Bug15",
            "displayName": new GameText("Litterbug"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts41",
                    "quantity": 2000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet13",
                    "quantity": 20000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB12",
                    "quantity": 50000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: BONE BUBBLE",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: TRASH DRANK",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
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
            "displayName": new GameText("Butterfly"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet3",
                    "quantity": 850
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB2",
                    "quantity": 425
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet4",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB3",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes19",
                    "quantity": 1250
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FoodCatch1",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant36",
                    "quantity": 600
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: STAMP TRAMP",
                    "quantity": 45
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
            "displayName": new GameText("Sentient_Cereal"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants5",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: BUG]",
                    "quantity": 70
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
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
                    "repository": "PostOfficeRepo",
                    "key": "Simple Shippin",
                    "quantity": 90
                }
            ]
        }),
        new ItemUsesBase(23, <ItemUsesModel>{
            "item": "Bug4",
            "displayName": new GameText("Fruitfly"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands6",
                    "quantity": 4000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet5",
                    "quantity": 7000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB4",
                    "quantity": 7500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs3",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BadgeD2",
                    "quantity": 8000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings38",
                    "quantity": 300
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: FMJ",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
            "displayName": new GameText("Mosquisnow"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet6",
                    "quantity": 15000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB5",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: CHEAP SHOT",
                    "quantity": 35
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: GOSPEL LEADER",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: EW GROSS GROSS",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "EW GROSS GROSS",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "ChipRepo",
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
            "displayName": new GameText("Flycicle"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes22",
                    "quantity": 60000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet7",
                    "quantity": 50000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB6",
                    "quantity": 30000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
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
            "displayName": new GameText("Worker_Bee"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet8",
                    "quantity": 130000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB7",
                    "quantity": 110000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "InvBag111",
                    "quantity": 20000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: FLY IN MIND",
                    "quantity": 350
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
            "displayName": new GameText("Fairy"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants25",
                    "quantity": 450000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet9",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB8",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs5",
                    "quantity": 150000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: AFK EXPEXP",
                    "quantity": 300
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "ChipRepo",
                    "key": "Silkrode Software",
                    "quantity": 2000000
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "ChipRepo",
                    "key": "Omega Nanochip",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 300
                }
            ]
        }),
        new ItemUsesBase(28, <ItemUsesModel>{
            "item": "Bug9",
            "displayName": new GameText("Scarab"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet10",
                    "quantity": 250000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB9",
                    "quantity": 900000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: SLABE LOGSOUL",
                    "quantity": 250
                }
            ]
        }),
        new ItemUsesBase(29, <ItemUsesModel>{
            "item": "Bullet",
            "displayName": new GameText("Bullet"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
            "displayName": new GameText("Dreadlo_Matted|Netting"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet11",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(31, <ItemUsesModel>{
            "item": "CatchingNet11",
            "displayName": new GameText("Marbiglass|Netting"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet12",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(32, <ItemUsesModel>{
            "item": "CatchingNet12",
            "displayName": new GameText("Wrangler_of_the|Qoxzul"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet13",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(33, <ItemUsesModel>{
            "item": "CatchingNet3",
            "displayName": new GameText("Reinforced_Net"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet4",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(34, <ItemUsesModel>{
            "item": "CatchingNet4",
            "displayName": new GameText("Golden_Net"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet5",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(35, <ItemUsesModel>{
            "item": "CatchingNet5",
            "displayName": new GameText("Platinet"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet6",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(36, <ItemUsesModel>{
            "item": "CatchingNet6",
            "displayName": new GameText("Dementia_Net"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet7",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(37, <ItemUsesModel>{
            "item": "CatchingNet7",
            "displayName": new GameText("Void_Imperium_Net"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet8",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(38, <ItemUsesModel>{
            "item": "CatchingNet8",
            "displayName": new GameText("Lustre_Netting"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(39, <ItemUsesModel>{
            "item": "CatchingNet9",
            "displayName": new GameText("Starfire_Trim|Netting"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(40, <ItemUsesModel>{
            "item": "Chiz0",
            "displayName": new GameText("Chizoar_Spike"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant25",
                    "quantity": 30
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats68",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts6",
                    "quantity": 18
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants9",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes23",
                    "quantity": 6
                }
            ]
        }),
        new ItemUsesBase(41, <ItemUsesModel>{
            "item": "Chiz1",
            "displayName": new GameText("Chizoar_Stalagmite"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant25",
                    "quantity": 15
                }
            ]
        }),
        new ItemUsesBase(42, <ItemUsesModel>{
            "item": "Copper",
            "displayName": new GameText("Copper_Ore"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools2",
                    "quantity": 8
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBag1",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching2",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBag8",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats17",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts11",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats20",
                    "quantity": 80
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "Peanut",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes16",
                    "quantity": 1500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes26",
                    "quantity": 300000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: ROID RAGIN",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: COPPER CORONA",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "COPPER CORONA",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "ChipRepo",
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
                    "repository": "PostOfficeRepo",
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
            "displayName": new GameText("Copper_Bar"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants2",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes1",
                    "quantity": 30
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands2",
                    "quantity": 30
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings2",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant34",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod2",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: BARIUM MIXTURE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "BARIUM MIXTURE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
            "item": "CraftMat1",
            "displayName": new GameText("Thread"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts1",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes9",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM2",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats3",
                    "quantity": 40
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant10",
                    "quantity": 300
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts24",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: LOTTO SKILLS",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: SPOOL SPRITE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "SPOOL SPRITE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(45, <ItemUsesModel>{
            "item": "CraftMat10",
            "displayName": new GameText("Lugi_Bracket"),
            "uses": [
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "ChipRepo",
                    "key": "Silkrode Nanochip",
                    "quantity": 2000000
                }
            ]
        }),
        new ItemUsesBase(46, <ItemUsesModel>{
            "item": "CraftMat11",
            "displayName": new GameText("Purple_Screw"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants24",
                    "quantity": 60000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: DOLLAR OF AGILITY",
                    "quantity": 250
                }
            ]
        }),
        new ItemUsesBase(47, <ItemUsesModel>{
            "item": "CraftMat12",
            "displayName": new GameText("Thingymabob"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching6",
                    "quantity": 50000
                }
            ]
        }),
        new ItemUsesBase(48, <ItemUsesModel>{
            "item": "CraftMat13",
            "displayName": new GameText("Tangled_Cords"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: DREAM OF IRONFISH",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(49, <ItemUsesModel>{
            "item": "CraftMat14",
            "displayName": new GameText("PVC_Pipe"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: SHIMMERON",
                    "quantity": 300
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "ChipRepo",
                    "key": "Poker Chip",
                    "quantity": 2000000
                }
            ]
        }),
        new ItemUsesBase(50, <ItemUsesModel>{
            "item": "CraftMat2",
            "displayName": new GameText("Crimson_String"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(51, <ItemUsesModel>{
            "item": "CraftMat3",
            "displayName": new GameText("Cue_Tape"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching1",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching3",
                    "quantity": 5000
                }
            ]
        }),
        new ItemUsesBase(52, <ItemUsesModel>{
            "item": "CraftMat5",
            "displayName": new GameText("Trusty_Nails"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching2",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts11",
                    "quantity": 120
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TestObj7",
                    "quantity": 125
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes15",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: HOCUS CHOPPUS",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: THUMB POW",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "THUMB POW",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(53, <ItemUsesModel>{
            "item": "CraftMat6",
            "displayName": new GameText("Boring_Brick"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants3",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: REELY SMART",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Simple Shippin",
                    "quantity": 25
                }
            ]
        }),
        new ItemUsesBase(54, <ItemUsesModel>{
            "item": "CraftMat7",
            "displayName": new GameText("Chain_Link"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs2",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants17",
                    "quantity": 300
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands5",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM4",
                    "quantity": 1700
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet4",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: NOODUBBLE",
                    "quantity": 20
                }
            ]
        }),
        new ItemUsesBase(55, <ItemUsesModel>{
            "item": "CraftMat8",
            "displayName": new GameText("Pinion_Spur"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: BAPPITY BOOPITY",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "ChipRepo",
                    "key": "Chocolatey Chip",
                    "quantity": 200000
                }
            ]
        }),
        new ItemUsesBase(56, <ItemUsesModel>{
            "item": "CraftMat9",
            "displayName": new GameText("Leather_Hide"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod4",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword1",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts22",
                    "quantity": 1500
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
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
        new ItemUsesBase(57, <ItemUsesModel>{
            "item": "Critter1",
            "displayName": new GameText("Froge"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr1",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats53",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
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
        new ItemUsesBase(58, <ItemUsesModel>{
            "item": "Critter10",
            "displayName": new GameText("Blobfish"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats71",
                    "quantity": 600000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet7",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr7",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr8",
                    "quantity": 900000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: PETTING THE RIFT",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: BLOAT DRAFT",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "BLOAT DRAFT",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "ChipRepo",
                    "key": "Silkrode Processor",
                    "quantity": 2000000
                }
            ]
        }),
        new ItemUsesBase(59, <ItemUsesModel>{
            "item": "Critter10A",
            "displayName": new GameText("Voodofish"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows10",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet8",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet11",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "JewelRepo",
                    "key": "Black Diamond Ulthurite",
                    "quantity": 10000
                }
            ]
        }),
        new ItemUsesBase(60, <ItemUsesModel>{
            "item": "Critter11",
            "displayName": new GameText("Tuttle"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr11",
                    "quantity": 1500000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: TURTLE TISANE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "TURTLE TISANE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery7",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(61, <ItemUsesModel>{
            "item": "Critter11A",
            "displayName": new GameText("Tottoise"),
            "uses": [
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "JewelRepo",
                    "key": "Pure Opal Rhombol",
                    "quantity": 5000
                }
            ]
        }),
        new ItemUsesBase(62, <ItemUsesModel>{
            "item": "Critter1A",
            "displayName": new GameText("Poison_Froge"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet2",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes5",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: POISON TINCTURE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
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
        new ItemUsesBase(63, <ItemUsesModel>{
            "item": "Critter2",
            "displayName": new GameText("Crabbo"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr3",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FoodTrapping1",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: CALL ME POPE",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: CRAB JUICE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "CRAB JUICE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "ChipRepo",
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
        new ItemUsesBase(64, <ItemUsesModel>{
            "item": "Critter2A",
            "displayName": new GameText("Mutant_Crabbo"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet3",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
        new ItemUsesBase(65, <ItemUsesModel>{
            "item": "Critter3",
            "displayName": new GameText("Scorpie"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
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
        new ItemUsesBase(66, <ItemUsesModel>{
            "item": "Critter3A",
            "displayName": new GameText("Crescent_Scorpie"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
        new ItemUsesBase(67, <ItemUsesModel>{
            "item": "Critter4",
            "displayName": new GameText("Mousey"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr4",
                    "quantity": 15000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: BUFF BOI TALENT",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: BUBONIC BURP",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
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
        new ItemUsesBase(68, <ItemUsesModel>{
            "item": "Critter4A",
            "displayName": new GameText("Nakeo_Moleo"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
        new ItemUsesBase(69, <ItemUsesModel>{
            "item": "Critter5",
            "displayName": new GameText("Owlio"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr10",
                    "quantity": 5555555
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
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
        new ItemUsesBase(70, <ItemUsesModel>{
            "item": "Critter5A",
            "displayName": new GameText("Minervowl"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching5",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod7",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
        new ItemUsesBase(71, <ItemUsesModel>{
            "item": "Critter6",
            "displayName": new GameText("Pingy"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr5",
                    "quantity": 30000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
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
        new ItemUsesBase(72, <ItemUsesModel>{
            "item": "Critter6A",
            "displayName": new GameText("Eternal_Lord_of|The_Undying_Ember"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword3",
                    "quantity": 15
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet5",
                    "quantity": 6
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
        new ItemUsesBase(73, <ItemUsesModel>{
            "item": "Critter7",
            "displayName": new GameText("Bunny"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands8",
                    "quantity": 50000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: BUNNY BREW",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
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
        new ItemUsesBase(74, <ItemUsesModel>{
            "item": "Critter7A",
            "displayName": new GameText("Purbunni"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Bunny you Should Say That!",
                    "quantity": 6
                }
            ]
        }),
        new ItemUsesBase(75, <ItemUsesModel>{
            "item": "Critter8",
            "displayName": new GameText("Dung_Beat"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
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
        new ItemUsesBase(76, <ItemUsesModel>{
            "item": "Critter8A",
            "displayName": new GameText("Jade_Scarab"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BadgeI2",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
        new ItemUsesBase(77, <ItemUsesModel>{
            "item": "Critter9",
            "displayName": new GameText("Honker"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats66",
                    "quantity": 1000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr6",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr9",
                    "quantity": 1500000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: GOOSEY GLUG",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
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
        new ItemUsesBase(78, <ItemUsesModel>{
            "item": "Critter9A",
            "displayName": new GameText("Diamond_Duck"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats66",
                    "quantity": 1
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
        new ItemUsesBase(79, <ItemUsesModel>{
            "item": "Crystal1",
            "displayName": new GameText("Desert_Topaz"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Builder Bird: Restoring Power to the Portal",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(80, <ItemUsesModel>{
            "item": "Crystal2",
            "displayName": new GameText("Glacier_Quartz"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Constructor Crow: Restoring Power to another Portal",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(81, <ItemUsesModel>{
            "item": "Crystal3",
            "displayName": new GameText("Galaxial_Amethyst"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Carpenter Cardinal: Restoring Power, once again, to a Portal",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(82, <ItemUsesModel>{
            "item": "Crystal5",
            "displayName": new GameText("Spirit_Diamond"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings35",
                    "quantity": 25
                }
            ]
        }),
        new ItemUsesBase(83, <ItemUsesModel>{
            "item": "Cutter",
            "displayName": new GameText("Bolt_Cutters"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BadgeG3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(84, <ItemUsesModel>{
            "item": "DNAgun0",
            "displayName": new GameText("Sappy_DNA_Splicer"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "DNAgun1",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(85, <ItemUsesModel>{
            "item": "DNAgun1",
            "displayName": new GameText("Bolstered_DNA|Splicer"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "DNAgun2",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(86, <ItemUsesModel>{
            "item": "DNAgun2",
            "displayName": new GameText("Double_Barreled|DNA_Splicer"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "DNAgun3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(87, <ItemUsesModel>{
            "item": "Dementia",
            "displayName": new GameText("Dementia_Ore"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBag5",
                    "quantity": 15000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: LAAARRRRYYYY",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "ChipRepo",
                    "key": "Galvanic Software",
                    "quantity": 300000
                }
            ]
        }),
        new ItemUsesBase(88, <ItemUsesModel>{
            "item": "DementiaBar",
            "displayName": new GameText("Dementia_Bar"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats53",
                    "quantity": 300
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts15",
                    "quantity": 350
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants6",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes5",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools7",
                    "quantity": 275
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod6",
                    "quantity": 300
                }
            ]
        }),
        new ItemUsesBase(89, <ItemUsesModel>{
            "item": "DesertA1",
            "displayName": new GameText("Pocket_Sand"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts13",
                    "quantity": 1500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "InvBag103",
                    "quantity": 777
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: SWIFT STEPPIN",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "ChipRepo",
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
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(90, <ItemUsesModel>{
            "item": "DesertA1b",
            "displayName": new GameText("Glass_Shard"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant16",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM4",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TestObj13",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats41",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats26",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "JewelRepo",
                    "key": "Pyrite Rhinestone",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(91, <ItemUsesModel>{
            "item": "DesertA2",
            "displayName": new GameText("Megalodon_Tooth"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools5",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "Quest13",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts5",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: MIMICRAUGHT",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "MIMICRAUGHT",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(92, <ItemUsesModel>{
            "item": "DesertA3",
            "displayName": new GameText("Crabby_Cakey"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet2",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: LEVEL UP GIFT",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(93, <ItemUsesModel>{
            "item": "DesertA3b",
            "displayName": new GameText("Nuget_Cake"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword1",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF4",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats64",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts40",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts5",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts23",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts22",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes21",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "JewelRepo",
                    "key": "Pyrite Rhombol",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(94, <ItemUsesModel>{
            "item": "DesertB1",
            "displayName": new GameText("Coconotnotto"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes14",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: QUICK SLAP",
                    "quantity": 90
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(95, <ItemUsesModel>{
            "item": "DesertB2",
            "displayName": new GameText("Furled_Flag"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: BIG MEATY CLAWS",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(96, <ItemUsesModel>{
            "item": "DesertB3",
            "displayName": new GameText("Pincer_Arm"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools6",
                    "quantity": 10500
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 80
                }
            ]
        }),
        new ItemUsesBase(97, <ItemUsesModel>{
            "item": "DesertB4",
            "displayName": new GameText("Potato_Remains"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts14",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 80
                }
            ]
        }),
        new ItemUsesBase(98, <ItemUsesModel>{
            "item": "DesertC1",
            "displayName": new GameText("High_Steaks"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs3",
                    "quantity": 1500
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: BREWSTACHIO",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(99, <ItemUsesModel>{
            "item": "DesertC2",
            "displayName": new GameText("Wakka_Cherry"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings38",
                    "quantity": 1500
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(100, <ItemUsesModel>{
            "item": "DesertC2b",
            "displayName": new GameText("Ghost"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "Quest36",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BadgeD3",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "DNAgun1",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FoodG13",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "JewelRepo",
                    "key": "Pyrite Pyramite",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Down Undelivery",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(101, <ItemUsesModel>{
            "item": "DesertC3",
            "displayName": new GameText("Singlecle"),
            "uses": [
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
            "item": "DesertC4",
            "displayName": new GameText("Shrapshell"),
            "uses": [
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(103, <ItemUsesModel>{
            "item": "DreadloBar",
            "displayName": new GameText("Dreadlo_Bar"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats77",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts35",
                    "quantity": 1200
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants26",
                    "quantity": 1600
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes35",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools9",
                    "quantity": 600
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs6",
                    "quantity": 8500
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: DREADNOG",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "DREADNOG",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(104, <ItemUsesModel>{
            "item": "EfauntDrop1",
            "displayName": new GameText("Ripped_Tunic"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats52",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts26",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants20",
                    "quantity": 7
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes21",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings16",
                    "quantity": 15
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(105, <ItemUsesModel>{
            "item": "EfauntDrop2",
            "displayName": new GameText("Ribbed_Tunic"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings16",
                    "quantity": 4
                }
            ]
        }),
        new ItemUsesBase(106, <ItemUsesModel>{
            "item": "EmpPart",
            "displayName": new GameText("Emperor_Ribbon"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs7",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats119",
                    "quantity": 40
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts39",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants31",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes40",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(107, <ItemUsesModel>{
            "item": "EquipmentBows1",
            "displayName": new GameText("Wooden_Bow"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(108, <ItemUsesModel>{
            "item": "EquipmentBows10",
            "displayName": new GameText("Diabolical|Continuit"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows11",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(109, <ItemUsesModel>{
            "item": "EquipmentBows11",
            "displayName": new GameText("Sediment_Core|Grunkler"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows12",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(110, <ItemUsesModel>{
            "item": "EquipmentBows12",
            "displayName": new GameText("Spine_Tingler|Sniper"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows13",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(111, <ItemUsesModel>{
            "item": "EquipmentBows13",
            "displayName": new GameText("Pristine_Longbow"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows14",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(112, <ItemUsesModel>{
            "item": "EquipmentBows14",
            "displayName": new GameText("Doublestring|Godshooter"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows15",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(113, <ItemUsesModel>{
            "item": "EquipmentBows3",
            "displayName": new GameText("Birch_Longbow"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows5",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(114, <ItemUsesModel>{
            "item": "EquipmentBows4",
            "displayName": new GameText("Carrot_Launcher"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BadgeG3",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(115, <ItemUsesModel>{
            "item": "EquipmentBows5",
            "displayName": new GameText("Spiked_Menace"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows6",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(116, <ItemUsesModel>{
            "item": "EquipmentBows6",
            "displayName": new GameText("Pharaoh_Bow"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings16",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows7",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(117, <ItemUsesModel>{
            "item": "EquipmentBows7",
            "displayName": new GameText("Blizzard_Bow"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows8",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(118, <ItemUsesModel>{
            "item": "EquipmentBows8",
            "displayName": new GameText("Blackhole_Bow"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(119, <ItemUsesModel>{
            "item": "EquipmentBows9",
            "displayName": new GameText("Shardsure_Leif"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(120, <ItemUsesModel>{
            "item": "EquipmentHats1",
            "displayName": new GameText("Farmer_Brim"),
            "uses": [
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(121, <ItemUsesModel>{
            "item": "EquipmentHats105",
            "displayName": new GameText("Marbiglass|Headdress"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats106",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(122, <ItemUsesModel>{
            "item": "EquipmentHats106",
            "displayName": new GameText("Crown_of_the_Gods"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats119",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(123, <ItemUsesModel>{
            "item": "EquipmentHats119",
            "displayName": new GameText("Emperor_Kabuto"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats123",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(124, <ItemUsesModel>{
            "item": "EquipmentHats15",
            "displayName": new GameText("Leather_Cap"),
            "uses": [
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(125, <ItemUsesModel>{
            "item": "EquipmentHats16",
            "displayName": new GameText("Top_Hat"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats26",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(126, <ItemUsesModel>{
            "item": "EquipmentHats17",
            "displayName": new GameText("Copper_Helmet"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats20",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats3",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats16",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats21",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats28",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(127, <ItemUsesModel>{
            "item": "EquipmentHats18",
            "displayName": new GameText("Iron_Helmet"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats19",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(128, <ItemUsesModel>{
            "item": "EquipmentHats20",
            "displayName": new GameText("Militia_Helm"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TestObj13",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(129, <ItemUsesModel>{
            "item": "EquipmentHats22",
            "displayName": new GameText("Amarok_Helmet"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BadgeG2",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(130, <ItemUsesModel>{
            "item": "EquipmentHats25",
            "displayName": new GameText("Bored_Beanie"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats107",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(131, <ItemUsesModel>{
            "item": "EquipmentHats28",
            "displayName": new GameText("Gold_Helmet"),
            "uses": [
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(132, <ItemUsesModel>{
            "item": "EquipmentHats3",
            "displayName": new GameText("Thief_Hood"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats41",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(133, <ItemUsesModel>{
            "item": "EquipmentHats39",
            "displayName": new GameText("Grandma_Disguise"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats61",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(134, <ItemUsesModel>{
            "item": "EquipmentHats5",
            "displayName": new GameText("White_Headband"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Mutton: Beatboxing Starterpack",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(135, <ItemUsesModel>{
            "item": "EquipmentHats52",
            "displayName": new GameText("Efaunt_Helmet"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BadgeD3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(136, <ItemUsesModel>{
            "item": "EquipmentHats53",
            "displayName": new GameText("Dementia_Helmet"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats54",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(137, <ItemUsesModel>{
            "item": "EquipmentHats54",
            "displayName": new GameText("Void_Imperium|Helmet"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats61",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats58",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats59",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats60",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats68",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats70",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(138, <ItemUsesModel>{
            "item": "EquipmentHats6",
            "displayName": new GameText("Green_Headband"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "InvBag102",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(139, <ItemUsesModel>{
            "item": "EquipmentHats68",
            "displayName": new GameText("Chizoar_Helmet"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BadgeI3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(140, <ItemUsesModel>{
            "item": "EquipmentHats70",
            "displayName": new GameText("Lustre_Veil"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats71",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(141, <ItemUsesModel>{
            "item": "EquipmentHats74",
            "displayName": new GameText("Thin_Veil_of|The_Troll"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats77",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(142, <ItemUsesModel>{
            "item": "EquipmentHats77",
            "displayName": new GameText("Magma_Core|Headdress"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats83",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(143, <ItemUsesModel>{
            "item": "EquipmentHats8",
            "displayName": new GameText("Purple_Tupacband"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Hamish: Should We Tell Him?",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(144, <ItemUsesModel>{
            "item": "EquipmentHats83",
            "displayName": new GameText("Skulled_Helmet|of_the_Divine"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats105",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(145, <ItemUsesModel>{
            "item": "EquipmentHats9",
            "displayName": new GameText("Yellow_Headband"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Bandit Bob: Bob's Brand New Bandana",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(146, <ItemUsesModel>{
            "item": "EquipmentKeychain24",
            "displayName": new GameText("BobGoldPickle|Chain"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings29",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(147, <ItemUsesModel>{
            "item": "EquipmentKeychain29",
            "displayName": new GameText("Spiritlord_Horn|Chain"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant35",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant35",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(148, <ItemUsesModel>{
            "item": "EquipmentPants1",
            "displayName": new GameText("Torn_Jeans"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants15",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants18",
                    "quantity": 3
                }
            ]
        }),
        new ItemUsesBase(149, <ItemUsesModel>{
            "item": "EquipmentPants10",
            "displayName": new GameText("Give_Up_On_Life|Pants"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Mutton: Beatboxing Starterpack",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(150, <ItemUsesModel>{
            "item": "EquipmentPants15",
            "displayName": new GameText("Bleached_Designer|Wode_Patch_Pants"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants22",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(151, <ItemUsesModel>{
            "item": "EquipmentPants18",
            "displayName": new GameText("Dirty_Coal_Miner|Baggy_Soot_Pants"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants23",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(152, <ItemUsesModel>{
            "item": "EquipmentPants19",
            "displayName": new GameText("Trimmed_Rune|Platelegs"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats52",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings27",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "JewelRepo",
                    "key": "Pyrite Navette",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(153, <ItemUsesModel>{
            "item": "EquipmentPants2",
            "displayName": new GameText("Copper_Platelegs"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants4",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(154, <ItemUsesModel>{
            "item": "EquipmentPants21",
            "displayName": new GameText("Void_Imperium|Shardshins"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants9",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants24",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(155, <ItemUsesModel>{
            "item": "EquipmentPants24",
            "displayName": new GameText("Lustre_Scales"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants25",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(156, <ItemUsesModel>{
            "item": "EquipmentPants26",
            "displayName": new GameText("Magma_Core|Battleskirt"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants27",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(157, <ItemUsesModel>{
            "item": "EquipmentPants27",
            "displayName": new GameText("Spiked_Leggings|of_the_Divine"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants29",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(158, <ItemUsesModel>{
            "item": "EquipmentPants29",
            "displayName": new GameText("Marbiglass_Legplates"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants30",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(159, <ItemUsesModel>{
            "item": "EquipmentPants3",
            "displayName": new GameText("Iron_Platelegs"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants5",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(160, <ItemUsesModel>{
            "item": "EquipmentPants30",
            "displayName": new GameText("Tatters_of_the_Gods"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants31",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(161, <ItemUsesModel>{
            "item": "EquipmentPants31",
            "displayName": new GameText("Emperor_Zubon"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants32",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(162, <ItemUsesModel>{
            "item": "EquipmentPants5",
            "displayName": new GameText("Platinum_Shins"),
            "uses": [
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(163, <ItemUsesModel>{
            "item": "EquipmentPants6",
            "displayName": new GameText("Dementia_Shins"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants21",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(164, <ItemUsesModel>{
            "item": "EquipmentPants8",
            "displayName": new GameText("Twisted_Scales"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants26",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(165, <ItemUsesModel>{
            "item": "EquipmentPendant10",
            "displayName": new GameText("Sleek_Shank"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant16",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(166, <ItemUsesModel>{
            "item": "EquipmentPendant14",
            "displayName": new GameText("Fuscismatia"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BadgeD3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(167, <ItemUsesModel>{
            "item": "EquipmentPendant16",
            "displayName": new GameText("Strung_Bludgeon"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant26",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(168, <ItemUsesModel>{
            "item": "EquipmentPendant19",
            "displayName": new GameText("Cedar_Pendant"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant34",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(169, <ItemUsesModel>{
            "item": "EquipmentPendant20",
            "displayName": new GameText("Fishhead_Pendant"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant27",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(170, <ItemUsesModel>{
            "item": "EquipmentPendant23",
            "displayName": new GameText("Persephones|Bouquet"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant35",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant35",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(171, <ItemUsesModel>{
            "item": "EquipmentPendant24",
            "displayName": new GameText("Chizoars_Blankie"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant25",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(172, <ItemUsesModel>{
            "item": "EquipmentPendant25",
            "displayName": new GameText("Chizoars_Caustic|Scarf"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant30",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(173, <ItemUsesModel>{
            "item": "EquipmentPendant29",
            "displayName": new GameText("Strung_Tooth|of_the_Divine"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant30",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(174, <ItemUsesModel>{
            "item": "EquipmentPunching10",
            "displayName": new GameText("Pentastud_Slapper"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching11",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(175, <ItemUsesModel>{
            "item": "EquipmentPunching11",
            "displayName": new GameText("Mittens_of_the|Gods"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching12",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(176, <ItemUsesModel>{
            "item": "EquipmentPunching2",
            "displayName": new GameText("The_Stingers"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching3",
                    "quantity": 3
                }
            ]
        }),
        new ItemUsesBase(177, <ItemUsesModel>{
            "item": "EquipmentPunching3",
            "displayName": new GameText("Bandage_Wraps"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings16",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching4",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(178, <ItemUsesModel>{
            "item": "EquipmentPunching4",
            "displayName": new GameText("Uninflated_Glove"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts31",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(179, <ItemUsesModel>{
            "item": "EquipmentPunching5",
            "displayName": new GameText("Eclectic_Ordeal"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching6",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(180, <ItemUsesModel>{
            "item": "EquipmentPunching6",
            "displayName": new GameText("Knuckle_Sabers"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching7",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(181, <ItemUsesModel>{
            "item": "EquipmentPunching7",
            "displayName": new GameText("Diabolical|Gauntlet"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching8",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(182, <ItemUsesModel>{
            "item": "EquipmentPunching8",
            "displayName": new GameText("Molten_Core|Knucklers"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(183, <ItemUsesModel>{
            "item": "EquipmentPunching9",
            "displayName": new GameText("Crackled_Skull|Destroyer"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(184, <ItemUsesModel>{
            "item": "EquipmentRings11",
            "displayName": new GameText("Defenders_Dignity"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings27",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(185, <ItemUsesModel>{
            "item": "EquipmentRings13",
            "displayName": new GameText("Silver_Stopwatch"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings28",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings29",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(186, <ItemUsesModel>{
            "item": "EquipmentRings18",
            "displayName": new GameText("The_Emperor's_Opal"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings36",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings36",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(187, <ItemUsesModel>{
            "item": "EquipmentRings19",
            "displayName": new GameText("Bejeweled_Ring"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings38",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(188, <ItemUsesModel>{
            "item": "EquipmentRings2",
            "displayName": new GameText("Copper_Band"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings14",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(189, <ItemUsesModel>{
            "item": "EquipmentRings20",
            "displayName": new GameText("Rex_Ring"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings26",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(190, <ItemUsesModel>{
            "item": "EquipmentRings23",
            "displayName": new GameText("Neutron_Ice_Ring"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BadgeI3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(191, <ItemUsesModel>{
            "item": "EquipmentRings24",
            "displayName": new GameText("Lab_Ring"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings30",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(192, <ItemUsesModel>{
            "item": "EquipmentRings25",
            "displayName": new GameText("Chef_Ring"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings30",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(193, <ItemUsesModel>{
            "item": "EquipmentRings28",
            "displayName": new GameText("Midnight|Stopwatch"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings35",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(194, <ItemUsesModel>{
            "item": "EquipmentRings29",
            "displayName": new GameText("Dawn_Stopwatch"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings35",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(195, <ItemUsesModel>{
            "item": "EquipmentRings3",
            "displayName": new GameText("Steel_Band"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings14",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(196, <ItemUsesModel>{
            "item": "EquipmentShirts1",
            "displayName": new GameText("Orange_Tee"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts2",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts25",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts24",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts3",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
        new ItemUsesBase(197, <ItemUsesModel>{
            "item": "EquipmentShirts10",
            "displayName": new GameText("Fur_Shirt"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts23",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(198, <ItemUsesModel>{
            "item": "EquipmentShirts11",
            "displayName": new GameText("Copper_Platebody"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts20",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts13",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(199, <ItemUsesModel>{
            "item": "EquipmentShirts12",
            "displayName": new GameText("Iron_Platebody"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts14",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(200, <ItemUsesModel>{
            "item": "EquipmentShirts15",
            "displayName": new GameText("Dementia_Body"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts27",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(201, <ItemUsesModel>{
            "item": "EquipmentShirts16",
            "displayName": new GameText("Spore_Tee"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "InvBag102",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts24",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(202, <ItemUsesModel>{
            "item": "EquipmentShirts2",
            "displayName": new GameText("Blue_Tee"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts3",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(203, <ItemUsesModel>{
            "item": "EquipmentShirts20",
            "displayName": new GameText("Hide_Shirt"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts5",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(204, <ItemUsesModel>{
            "item": "EquipmentShirts21",
            "displayName": new GameText("Tattered_Cloth"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts22",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(205, <ItemUsesModel>{
            "item": "EquipmentShirts24",
            "displayName": new GameText("Green_Tee"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts3",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(206, <ItemUsesModel>{
            "item": "EquipmentShirts25",
            "displayName": new GameText("Purple_Tee"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts3",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(207, <ItemUsesModel>{
            "item": "EquipmentShirts27",
            "displayName": new GameText("Void_Imperium|Platebody"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts31",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts28",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts29",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts30",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts6",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts32",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(208, <ItemUsesModel>{
            "item": "EquipmentShirts3",
            "displayName": new GameText("Black_Tee"),
            "uses": [
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(209, <ItemUsesModel>{
            "item": "EquipmentShirts32",
            "displayName": new GameText("Lustre_Chestplate"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts33",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(210, <ItemUsesModel>{
            "item": "EquipmentShirts34",
            "displayName": new GameText("Trollish_Garb"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts35",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(211, <ItemUsesModel>{
            "item": "EquipmentShirts35",
            "displayName": new GameText("Magma_Core|Wavemaille"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts36",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(212, <ItemUsesModel>{
            "item": "EquipmentShirts36",
            "displayName": new GameText("Serrated_Chest|of_the_Divine"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts37",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(213, <ItemUsesModel>{
            "item": "EquipmentShirts37",
            "displayName": new GameText("Marbiglass_Tunic"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts38",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(214, <ItemUsesModel>{
            "item": "EquipmentShirts38",
            "displayName": new GameText("Robe_of_the_Gods"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts39",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(215, <ItemUsesModel>{
            "item": "EquipmentShirts39",
            "displayName": new GameText("Emperor|Sokutai_Ho"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts41",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(216, <ItemUsesModel>{
            "item": "EquipmentShoes1",
            "displayName": new GameText("Copper_Boots"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes15",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes7",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(217, <ItemUsesModel>{
            "item": "EquipmentShoes15",
            "displayName": new GameText("Iron_Boots"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes20",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes3",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(218, <ItemUsesModel>{
            "item": "EquipmentShoes16",
            "displayName": new GameText("Cavern_Trekkers"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes26",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(219, <ItemUsesModel>{
            "item": "EquipmentShoes17",
            "displayName": new GameText("Logger_Heels"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes27",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(220, <ItemUsesModel>{
            "item": "EquipmentShoes18",
            "displayName": new GameText("Angler_Boots"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes28",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(221, <ItemUsesModel>{
            "item": "EquipmentShoes19",
            "displayName": new GameText("Bandito_Boots"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes29",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(222, <ItemUsesModel>{
            "item": "EquipmentShoes22",
            "displayName": new GameText("Void_Imperium|Kicks"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes23",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes24",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(223, <ItemUsesModel>{
            "item": "EquipmentShoes24",
            "displayName": new GameText("Lustre_Shieldshoe"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes26",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes27",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes28",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes29",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes31",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes33",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes25",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(224, <ItemUsesModel>{
            "item": "EquipmentShoes3",
            "displayName": new GameText("Gold_Boots"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes4",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes16",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes18",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes19",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes17",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(225, <ItemUsesModel>{
            "item": "EquipmentShoes30",
            "displayName": new GameText("Cooking_Clogs"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes31",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes34",
                    "quantity": 8
                }
            ]
        }),
        new ItemUsesBase(226, <ItemUsesModel>{
            "item": "EquipmentShoes31",
            "displayName": new GameText("Chef_Hat|Shoes"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes39",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(227, <ItemUsesModel>{
            "item": "EquipmentShoes32",
            "displayName": new GameText("Laboratory_Scrubs"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes33",
                    "quantity": 4
                }
            ]
        }),
        new ItemUsesBase(228, <ItemUsesModel>{
            "item": "EquipmentShoes33",
            "displayName": new GameText("Sheek_Scrubs"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes39",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(229, <ItemUsesModel>{
            "item": "EquipmentShoes34",
            "displayName": new GameText("Soles_of|the_Troll"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes35",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(230, <ItemUsesModel>{
            "item": "EquipmentShoes35",
            "displayName": new GameText("Magma_Core|Lavarunners"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes36",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(231, <ItemUsesModel>{
            "item": "EquipmentShoes36",
            "displayName": new GameText("Devious_Slippers|of_the_Divine"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes37",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(232, <ItemUsesModel>{
            "item": "EquipmentShoes37",
            "displayName": new GameText("Marbiglass_Soles"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes38",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(233, <ItemUsesModel>{
            "item": "EquipmentShoes38",
            "displayName": new GameText("Drip_of_the_Gods"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes40",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(234, <ItemUsesModel>{
            "item": "EquipmentShoes4",
            "displayName": new GameText("Platinum_Boots"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes21",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(235, <ItemUsesModel>{
            "item": "EquipmentShoes40",
            "displayName": new GameText("Emperor_Geta"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes41",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(236, <ItemUsesModel>{
            "item": "EquipmentShoes5",
            "displayName": new GameText("Dementia_Boots"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes22",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(237, <ItemUsesModel>{
            "item": "EquipmentShoes7",
            "displayName": new GameText("Goo_Galoshes"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
        new ItemUsesBase(238, <ItemUsesModel>{
            "item": "EquipmentShoes9",
            "displayName": new GameText("Flip_Flops"),
            "uses": [
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(239, <ItemUsesModel>{
            "item": "EquipmentStatues1",
            "displayName": new GameText("Power_Statue"),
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
        new ItemUsesBase(240, <ItemUsesModel>{
            "item": "EquipmentSword1",
            "displayName": new GameText("Enforced_Slasher"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword2",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(241, <ItemUsesModel>{
            "item": "EquipmentSword2",
            "displayName": new GameText("The_Ice_Breaker"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(242, <ItemUsesModel>{
            "item": "EquipmentSword3",
            "displayName": new GameText("Deuscythe"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword4",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(243, <ItemUsesModel>{
            "item": "EquipmentSword4",
            "displayName": new GameText("Slimsharp_Fin"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword5",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(244, <ItemUsesModel>{
            "item": "EquipmentSword5",
            "displayName": new GameText("Diabolical|Flesh_Ripper"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword6",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(245, <ItemUsesModel>{
            "item": "EquipmentSword6",
            "displayName": new GameText("Magma_Maul"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword7",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(246, <ItemUsesModel>{
            "item": "EquipmentSword7",
            "displayName": new GameText("Skull_Lance"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword8",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(247, <ItemUsesModel>{
            "item": "EquipmentSword8",
            "displayName": new GameText("Elegant_Spear"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(248, <ItemUsesModel>{
            "item": "EquipmentSword9",
            "displayName": new GameText("Massive|Godbreaker"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(249, <ItemUsesModel>{
            "item": "EquipmentTools11",
            "displayName": new GameText("Void_Imperium_Pik"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools8",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(250, <ItemUsesModel>{
            "item": "EquipmentTools12",
            "displayName": new GameText("Starfire_Pickaxe"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(251, <ItemUsesModel>{
            "item": "EquipmentTools14",
            "displayName": new GameText("Marbiglass|Pickaxe"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools15",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(252, <ItemUsesModel>{
            "item": "EquipmentTools15",
            "displayName": new GameText("Destroyer_of_the|Mollo_Gomme"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools16",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(253, <ItemUsesModel>{
            "item": "EquipmentTools3",
            "displayName": new GameText("Iron_Pickaxe"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools5",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(254, <ItemUsesModel>{
            "item": "EquipmentTools5",
            "displayName": new GameText("Gold_Pickaxe"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools6",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(255, <ItemUsesModel>{
            "item": "EquipmentTools6",
            "displayName": new GameText("Platinum_Pickaxe"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools7",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(256, <ItemUsesModel>{
            "item": "EquipmentTools7",
            "displayName": new GameText("Dementia_Pickaxe"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools11",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(257, <ItemUsesModel>{
            "item": "EquipmentTools8",
            "displayName": new GameText("Lustre_Pickaxe"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools12",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(258, <ItemUsesModel>{
            "item": "EquipmentTools9",
            "displayName": new GameText("Dreadlo_Pickolo"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools14",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(259, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet1",
            "displayName": new GameText("Iron_Hatchet"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet2",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(260, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet10",
            "displayName": new GameText("Annihilator_of|the_Yggdrasil"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet13",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(261, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet12",
            "displayName": new GameText("Marbiglass|Hatchet"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(262, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet2",
            "displayName": new GameText("Golden_Axe"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet4",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(263, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet3",
            "displayName": new GameText("Copper_Chopper"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Hamish: The Hamazing Plot Twist",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(264, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet4",
            "displayName": new GameText("Plat_Hatchet"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet5",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(265, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet5",
            "displayName": new GameText("Dementia_Dicer"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet7",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(266, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet6",
            "displayName": new GameText("Lustre_Logger"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet8",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(267, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet7",
            "displayName": new GameText("Void_Imperium_Axe"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet6",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(268, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet8",
            "displayName": new GameText("Starfire_Hatchet"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(269, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet9",
            "displayName": new GameText("Dreadlo_Hatchet"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet12",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(270, <ItemUsesModel>{
            "item": "EquipmentWands1",
            "displayName": new GameText("Gnarled_Wand"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(271, <ItemUsesModel>{
            "item": "EquipmentWands10",
            "displayName": new GameText("Cattle_Core|Soothsayer_Staff"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands11",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(272, <ItemUsesModel>{
            "item": "EquipmentWands11",
            "displayName": new GameText("Staff_of_the|Undead_Plague"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands12",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(273, <ItemUsesModel>{
            "item": "EquipmentWands12",
            "displayName": new GameText("Sparky_Marble|Staff"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands13",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(274, <ItemUsesModel>{
            "item": "EquipmentWands13",
            "displayName": new GameText("Magnifique|Godcaster"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands14",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(275, <ItemUsesModel>{
            "item": "EquipmentWands2",
            "displayName": new GameText("Quarterstaff"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
        new ItemUsesBase(276, <ItemUsesModel>{
            "item": "EquipmentWands3",
            "displayName": new GameText("Spriggly_Storm"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands7",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(277, <ItemUsesModel>{
            "item": "EquipmentWands5",
            "displayName": new GameText("Starlight"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands6",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(278, <ItemUsesModel>{
            "item": "EquipmentWands6",
            "displayName": new GameText("Crows_Nest"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(279, <ItemUsesModel>{
            "item": "EquipmentWands7",
            "displayName": new GameText("Grey_Gatsby"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands8",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(280, <ItemUsesModel>{
            "item": "EquipmentWands8",
            "displayName": new GameText("Skullslip_Hallow"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(281, <ItemUsesModel>{
            "item": "EquipmentWands9",
            "displayName": new GameText("Diabolical|Opticule"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(282, <ItemUsesModel>{
            "item": "FillerMaterial",
            "displayName": new GameText("Not_Yet"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: BUBBLE",
                    "quantity": 50000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: BUBBLE",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: BUBBLE",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: BUBBLE",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: BUBBLE",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: BUBBLE",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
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
        new ItemUsesBase(283, <ItemUsesModel>{
            "item": "Fish1",
            "displayName": new GameText("Goldfish"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants22",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod2",
                    "quantity": 180
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi1",
                    "quantity": 180
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants4",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings11",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi4",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes18",
                    "quantity": 1250
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes28",
                    "quantity": 300000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: LIL BIG DAMAGE",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: DROPPIN LOADS",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: SEAWATER",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "SEAWATER",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "ChipRepo",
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
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(284, <ItemUsesModel>{
            "item": "Fish10",
            "displayName": new GameText("Shellfish"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts37",
                    "quantity": 2000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
        new ItemUsesBase(285, <ItemUsesModel>{
            "item": "Fish11",
            "displayName": new GameText("Jumbo_Shrimp"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod12",
                    "quantity": 5000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi12",
                    "quantity": 50000000
                }
            ]
        }),
        new ItemUsesBase(286, <ItemUsesModel>{
            "item": "Fish12",
            "displayName": new GameText("Caulifish"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats106",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi11",
                    "quantity": 5000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod13",
                    "quantity": 100000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: FLAVORGIL",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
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
        new ItemUsesBase(287, <ItemUsesModel>{
            "item": "Fish13",
            "displayName": new GameText("Equinox_Fish"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: SHINYFIN STEW",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "SHINYFIN STEW",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(288, <ItemUsesModel>{
            "item": "Fish2",
            "displayName": new GameText("Hermit_Can"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod3",
                    "quantity": 650
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi2",
                    "quantity": 425
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod4",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi3",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "Quest13",
                    "quantity": 250
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes18",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FoodFish1",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: SPLOOSH SPLOOSH",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: SLUG SLURP",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "SLUG SLURP",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(289, <ItemUsesModel>{
            "item": "Fish3",
            "displayName": new GameText("Jellyfish"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats19",
                    "quantity": 2250
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes4",
                    "quantity": 3000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: UNDEVELOPED COSTS",
                    "quantity": 65
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(290, <ItemUsesModel>{
            "item": "Fish4",
            "displayName": new GameText("Bloach"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows6",
                    "quantity": 1400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod5",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi4",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs3",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BadgeD2",
                    "quantity": 4000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi6",
                    "quantity": 40000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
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
                    "repository": "PostOfficeRepo",
                    "key": "Simple Shippin",
                    "quantity": 40
                }
            ]
        }),
        new ItemUsesBase(291, <ItemUsesModel>{
            "item": "Fish5",
            "displayName": new GameText("Skelefish"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats70",
                    "quantity": 80000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows9",
                    "quantity": 110000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod8",
                    "quantity": 90000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi7",
                    "quantity": 120000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: PENNY OF STRENGTH",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "ChipRepo",
                    "key": "Galvanic Motherboard",
                    "quantity": 250000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 250
                }
            ]
        }),
        new ItemUsesBase(292, <ItemUsesModel>{
            "item": "Fish6",
            "displayName": new GameText("Sand_Shark"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "InvBag111",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: LONG ISLAND TEA",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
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
        new ItemUsesBase(293, <ItemUsesModel>{
            "item": "Fish7",
            "displayName": new GameText("Manta_Ray"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes25",
                    "quantity": 500000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod9",
                    "quantity": 40000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi8",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: HYPERSWIFT",
                    "quantity": 250
                }
            ]
        }),
        new ItemUsesBase(294, <ItemUsesModel>{
            "item": "Fish8",
            "displayName": new GameText("Kraken"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword5",
                    "quantity": 200000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod10",
                    "quantity": 250000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi9",
                    "quantity": 900000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: KRAKENADE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "KRAKENADE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "ChipRepo",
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
        new ItemUsesBase(295, <ItemUsesModel>{
            "item": "Fish9",
            "displayName": new GameText("Icefish"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod11",
                    "quantity": 2000000
                }
            ]
        }),
        new ItemUsesBase(296, <ItemUsesModel>{
            "item": "FishingRod10",
            "displayName": new GameText("Dreadlo_Rod"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod11",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(297, <ItemUsesModel>{
            "item": "FishingRod11",
            "displayName": new GameText("Marbiglass_Rod"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod12",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(298, <ItemUsesModel>{
            "item": "FishingRod12",
            "displayName": new GameText("Angler_of_the|Iliunne"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod13",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(299, <ItemUsesModel>{
            "item": "FishingRod3",
            "displayName": new GameText("Iron_Fishing_Rod"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod4",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(300, <ItemUsesModel>{
            "item": "FishingRod4",
            "displayName": new GameText("Gold_Fishing_Rod"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod5",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(301, <ItemUsesModel>{
            "item": "FishingRod5",
            "displayName": new GameText("Plat_Fishing_Rod"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod6",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(302, <ItemUsesModel>{
            "item": "FishingRod6",
            "displayName": new GameText("Dementia_Rod|for_Fishing"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod7",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(303, <ItemUsesModel>{
            "item": "FishingRod7",
            "displayName": new GameText("Void_Imperium_Rod"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod8",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(304, <ItemUsesModel>{
            "item": "FishingRod8",
            "displayName": new GameText("Lustre_Rod"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(305, <ItemUsesModel>{
            "item": "FishingRod9",
            "displayName": new GameText("Starfire_Rod"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(306, <ItemUsesModel>{
            "item": "FoodCatch1",
            "displayName": new GameText("Buttered_Toasted|Butter"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF5",
                    "quantity": 1500
                }
            ]
        }),
        new ItemUsesBase(307, <ItemUsesModel>{
            "item": "FoodChoppin1",
            "displayName": new GameText("Saucy_Logfries"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF3",
                    "quantity": 700
                }
            ]
        }),
        new ItemUsesBase(308, <ItemUsesModel>{
            "item": "FoodFish1",
            "displayName": new GameText("Slurpin_Herm"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF5",
                    "quantity": 1500
                }
            ]
        }),
        new ItemUsesBase(309, <ItemUsesModel>{
            "item": "FoodG10",
            "displayName": new GameText("Golden_Hampter|Gummy_Candy"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching8",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF9",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FoodG13",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(310, <ItemUsesModel>{
            "item": "FoodG11",
            "displayName": new GameText("Golden_Nigiri"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF11",
                    "quantity": 30000
                }
            ]
        }),
        new ItemUsesBase(311, <ItemUsesModel>{
            "item": "FoodG12",
            "displayName": new GameText("Golden_Dumpling"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF10",
                    "quantity": 500
                }
            ]
        }),
        new ItemUsesBase(312, <ItemUsesModel>{
            "item": "FoodG14",
            "displayName": new GameText("Golden_Saltwater|Taffy"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF12",
                    "quantity": 5000
                }
            ]
        }),
        new ItemUsesBase(313, <ItemUsesModel>{
            "item": "FoodG3",
            "displayName": new GameText("Golden_Meat_Pie"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF4",
                    "quantity": 9
                }
            ]
        }),
        new ItemUsesBase(314, <ItemUsesModel>{
            "item": "FoodG4",
            "displayName": new GameText("Golden_Nomwich"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FoodG13",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(315, <ItemUsesModel>{
            "item": "FoodG5",
            "displayName": new GameText("Golden_Ham"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF6",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(316, <ItemUsesModel>{
            "item": "FoodG9",
            "displayName": new GameText("Golden_Grilled|Cheese_Nomwich"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF9",
                    "quantity": 50
                }
            ]
        }),
        new ItemUsesBase(317, <ItemUsesModel>{
            "item": "FoodHealth1",
            "displayName": new GameText("Nomwich"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBag8",
                    "quantity": 30
                }
            ]
        }),
        new ItemUsesBase(318, <ItemUsesModel>{
            "item": "FoodHealth11",
            "displayName": new GameText("Sheepie_Dairy"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF7",
                    "quantity": 175000
                }
            ]
        }),
        new ItemUsesBase(319, <ItemUsesModel>{
            "item": "FoodHealth12",
            "displayName": new GameText("Spicy_Space_Ribs"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF8",
                    "quantity": 500000
                }
            ]
        }),
        new ItemUsesBase(320, <ItemUsesModel>{
            "item": "FoodHealth15",
            "displayName": new GameText("Grilled_Cheese|Nomwich"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF9",
                    "quantity": 2500000
                }
            ]
        }),
        new ItemUsesBase(321, <ItemUsesModel>{
            "item": "FoodHealth16",
            "displayName": new GameText("Raw_Nigiri"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF11",
                    "quantity": 10000000
                }
            ]
        }),
        new ItemUsesBase(322, <ItemUsesModel>{
            "item": "FoodHealth17",
            "displayName": new GameText("Dumpling"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF10",
                    "quantity": 2000000
                }
            ]
        }),
        new ItemUsesBase(323, <ItemUsesModel>{
            "item": "FoodHealth19",
            "displayName": new GameText("Sugar_Cookie"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF12",
                    "quantity": 2000000
                }
            ]
        }),
        new ItemUsesBase(324, <ItemUsesModel>{
            "item": "FoodHealth3",
            "displayName": new GameText("Hot_Dog"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBag8",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "Peanut",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(325, <ItemUsesModel>{
            "item": "FoodHealth6",
            "displayName": new GameText("Kebab_Sticks"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
        new ItemUsesBase(326, <ItemUsesModel>{
            "item": "FoodHealth7",
            "displayName": new GameText("Meat_Pie"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
        new ItemUsesBase(327, <ItemUsesModel>{
            "item": "FoodHealth9",
            "displayName": new GameText("Yeti_Ham"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF5",
                    "quantity": 10000
                }
            ]
        }),
        new ItemUsesBase(328, <ItemUsesModel>{
            "item": "FoodMining1",
            "displayName": new GameText("Icing_Ironbite"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF3",
                    "quantity": 700
                }
            ]
        }),
        new ItemUsesBase(329, <ItemUsesModel>{
            "item": "FoodPotMana1",
            "displayName": new GameText("Small_Mana|Potion"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
        new ItemUsesBase(330, <ItemUsesModel>{
            "item": "FoodPotMana3",
            "displayName": new GameText("Decent_Mana|Potion"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Snouts: Mana Plox",
                    "quantity": 250
                }
            ]
        }),
        new ItemUsesBase(331, <ItemUsesModel>{
            "item": "FoodPotOr2",
            "displayName": new GameText("Average_Strength|Potion"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FoodFish1",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(332, <ItemUsesModel>{
            "item": "FoodPotRe1",
            "displayName": new GameText("Small_Life|Potion"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
        new ItemUsesBase(333, <ItemUsesModel>{
            "item": "FoodTrapping1",
            "displayName": new GameText("Critter_Numnums"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF6",
                    "quantity": 30
                }
            ]
        }),
        new ItemUsesBase(334, <ItemUsesModel>{
            "item": "FoodWorship1",
            "displayName": new GameText("Soulble_Gum"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF6",
                    "quantity": 30
                }
            ]
        }),
        new ItemUsesBase(335, <ItemUsesModel>{
            "item": "Forest1",
            "displayName": new GameText("Glublin_Ear"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats18",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts10",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: ANEARFUL",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "ANEARFUL",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(336, <ItemUsesModel>{
            "item": "Forest2",
            "displayName": new GameText("Plank"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants15",
                    "quantity": 275
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(337, <ItemUsesModel>{
            "item": "Forest3",
            "displayName": new GameText("Bullfrog_Horn"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs2",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants17",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: RAMIFICOCTION",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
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
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 90
                }
            ]
        }),
        new ItemUsesBase(338, <ItemUsesModel>{
            "item": "ForestTree",
            "displayName": new GameText("Forest_Fibres"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats22",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet3",
                    "quantity": 800
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TestObj3",
                    "quantity": 1250
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagT3",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "Bullet",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes17",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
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
        new ItemUsesBase(339, <ItemUsesModel>{
            "item": "GalaxyA1",
            "displayName": new GameText("Purple_Mush_Cap"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts32",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings30",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: CAPACHINO",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "CAPACHINO",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(340, <ItemUsesModel>{
            "item": "GalaxyA2",
            "displayName": new GameText("TV_Remote"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
        new ItemUsesBase(341, <ItemUsesModel>{
            "item": "GalaxyA2b",
            "displayName": new GameText("Lost_Batteries"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF7",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM8",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "DNAgun3",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "JewelRepo",
                    "key": "Emerald Ulthurite",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(342, <ItemUsesModel>{
            "item": "GalaxyA3",
            "displayName": new GameText("Half_Eaten_Donut"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: MULTORANGE",
                    "quantity": 250
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: DONUT DRINK",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "DONUT DRINK",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(343, <ItemUsesModel>{
            "item": "GalaxyA4",
            "displayName": new GameText("Genie_Lamp"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM8",
                    "quantity": 130000
                }
            ]
        }),
        new ItemUsesBase(344, <ItemUsesModel>{
            "item": "GalaxyB1",
            "displayName": new GameText("Bottle_Cap"),
            "uses": [
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 1000
                }
            ]
        }),
        new ItemUsesBase(345, <ItemUsesModel>{
            "item": "GalaxyB2",
            "displayName": new GameText("Wurm_Tail"),
            "uses": [
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "ChipRepo",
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
        new ItemUsesBase(346, <ItemUsesModel>{
            "item": "GalaxyB3",
            "displayName": new GameText("Tongue_Bone"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: CALCIUM CARBONATE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "CALCIUM CARBONATE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 300
                }
            ]
        }),
        new ItemUsesBase(347, <ItemUsesModel>{
            "item": "GalaxyB4",
            "displayName": new GameText("Crumpled_Wrapper"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: CHOCO MILKSHAKE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "CHOCO MILKSHAKE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 300
                }
            ]
        }),
        new ItemUsesBase(348, <ItemUsesModel>{
            "item": "GalaxyC1",
            "displayName": new GameText("Empty_Oyster|Shell"),
            "uses": [
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 300
                }
            ]
        }),
        new ItemUsesBase(349, <ItemUsesModel>{
            "item": "GalaxyC1b",
            "displayName": new GameText("Pearler_Shell"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools12",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagMi8",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet8",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagT8",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod9",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet9",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF8",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM9",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts34",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FoodG13",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: PEARL SELTZER",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "PEARL SELTZER",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "JewelRepo",
                    "key": "Black Diamond Rhinestone",
                    "quantity": 300
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(350, <ItemUsesModel>{
            "item": "GalaxyC4",
            "displayName": new GameText("Condensed_Zap"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM9",
                    "quantity": 500000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants8",
                    "quantity": 333333
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: BITE BUT NOT CHEW",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: ELECTROLYTE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "ELECTROLYTE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 300
                }
            ]
        }),
        new ItemUsesBase(351, <ItemUsesModel>{
            "item": "Godshard",
            "displayName": new GameText("Godshard_Ore"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagMi11",
                    "quantity": 5000000
                }
            ]
        }),
        new ItemUsesBase(352, <ItemUsesModel>{
            "item": "GodshardBar",
            "displayName": new GameText("Godshard_Bar"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats106",
                    "quantity": 50000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts38",
                    "quantity": 40000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants30",
                    "quantity": 30000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes38",
                    "quantity": 30000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching11",
                    "quantity": 1000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword9",
                    "quantity": 150000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows14",
                    "quantity": 150000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands13",
                    "quantity": 150000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools15",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet10",
                    "quantity": 30000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod12",
                    "quantity": 30000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet12",
                    "quantity": 40000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet10",
                    "quantity": 50000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull11",
                    "quantity": 50000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs7",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: DABAR SPECIAL",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "DABAR SPECIAL",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(353, <ItemUsesModel>{
            "item": "Gold",
            "displayName": new GameText("Gold_Ore"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBag3",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BulletB",
                    "quantity": 15
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts40",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: NAME I GUESS",
                    "quantity": 40
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: GOLD GUZZLE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "GOLD GUZZLE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "ChipRepo",
                    "key": "Conductive Motherboard",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(354, <ItemUsesModel>{
            "item": "GoldBar",
            "displayName": new GameText("Gold_Bar"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "PeanutG",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats28",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts13",
                    "quantity": 250
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants4",
                    "quantity": 300
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes3",
                    "quantity": 600
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows5",
                    "quantity": 250
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools5",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TestObj13",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "Quest36",
                    "quantity": 80
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Simple Shippin",
                    "quantity": 25
                }
            ]
        }),
        new ItemUsesBase(355, <ItemUsesModel>{
            "item": "GoldricP1",
            "displayName": new GameText("Casual_Confidante"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Goldric: Only Winners have Portraits",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(356, <ItemUsesModel>{
            "item": "GoldricP2",
            "displayName": new GameText("Triumphant_Treason"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Goldric: Only Winners have Portraits",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(357, <ItemUsesModel>{
            "item": "GoldricP3",
            "displayName": new GameText("Claiming_Cashe"),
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
            "item": "Grasslands1",
            "displayName": new GameText("Spore_Cap"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats1",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts2",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "InvBag102",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: WARRIORS RULE",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: ARCHER OR BUST",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: MAGE IS BEST",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: MUSHROOM SOUP",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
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
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 125
                }
            ]
        }),
        new ItemUsesBase(359, <ItemUsesModel>{
            "item": "Grasslands2",
            "displayName": new GameText("Frog_Leg"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants1",
                    "quantity": 6
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats15",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM2",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(360, <ItemUsesModel>{
            "item": "Grasslands3",
            "displayName": new GameText("Bean_Slices"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TestObj1",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows1",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands1",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes9",
                    "quantity": 12
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats17",
                    "quantity": 40
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: DIETER DRINK",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "DIETER DRINK",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(361, <ItemUsesModel>{
            "item": "Grasslands4",
            "displayName": new GameText("Red_Spore_Cap"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts25",
                    "quantity": 40
                }
            ]
        }),
        new ItemUsesBase(362, <ItemUsesModel>{
            "item": "Hgg",
            "displayName": new GameText("Minuteglass"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants20",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BadgeD3",
                    "quantity": 13
                }
            ]
        }),
        new ItemUsesBase(363, <ItemUsesModel>{
            "item": "InvBag100",
            "displayName": new GameText("Snakeskinventory|Bag"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "InvBag103",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(364, <ItemUsesModel>{
            "item": "InvBag105",
            "displayName": new GameText("Capitalist_Case"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "Quest35",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(365, <ItemUsesModel>{
            "item": "InvBag110",
            "displayName": new GameText("Mamooth_Hide_Bag"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "InvBag109",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(366, <ItemUsesModel>{
            "item": "Iron",
            "displayName": new GameText("Iron_Ore"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools3",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBag2",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats8",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FoodMining1",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants18",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes16",
                    "quantity": 1200
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: HAMMER HAMMER",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(367, <ItemUsesModel>{
            "item": "IronBar",
            "displayName": new GameText("Iron_Bar"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats20",
                    "quantity": 15
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats3",
                    "quantity": 15
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats16",
                    "quantity": 15
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats21",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats18",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts12",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants3",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs2",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes15",
                    "quantity": 125
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings3",
                    "quantity": 600
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts10",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings26",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts18",
                    "quantity": 300
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod3",
                    "quantity": 300
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes14",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "Quest68",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: MOLTO LOGGO",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: BARLEY BREW",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "BARLEY BREW",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(368, <ItemUsesModel>{
            "item": "JobApplication",
            "displayName": new GameText("Job_Application"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "TP Pete: Fired for BS Reasons!",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(369, <ItemUsesModel>{
            "item": "Jungle1",
            "displayName": new GameText("Slime_Sludge"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TestObj7",
                    "quantity": 125
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows3",
                    "quantity": 125
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands2",
                    "quantity": 125
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes7",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings14",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: SANIC TOOLS",
                    "quantity": 130
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(370, <ItemUsesModel>{
            "item": "Jungle2",
            "displayName": new GameText("Snake_Skin"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: SKINNY 0 CAL",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "SKINNY 0 CAL",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(371, <ItemUsesModel>{
            "item": "Jungle3",
            "displayName": new GameText("Carrot_Cube"),
            "uses": [
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(372, <ItemUsesModel>{
            "item": "JungleTree",
            "displayName": new GameText("Jungle_Logs"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet1",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts12",
                    "quantity": 60
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs2",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FoodChoppin1",
                    "quantity": 6
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes7",
                    "quantity": 40
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet2",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes17",
                    "quantity": 1600
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: HEARTY DIGGY",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: JUNGLE JUICE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "JUNGLE JUICE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Simple Shippin",
                    "quantity": 80
                }
            ]
        }),
        new ItemUsesBase(373, <ItemUsesModel>{
            "item": "KrukPart",
            "displayName": new GameText("Kruk_Tooth"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats83",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts36",
                    "quantity": 30
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants27",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes36",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching9",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword7",
                    "quantity": 30
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows12",
                    "quantity": 30
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands11",
                    "quantity": 30
                }
            ]
        }),
        new ItemUsesBase(374, <ItemUsesModel>{
            "item": "KrukPart2",
            "displayName": new GameText("Kruk_Cavity_Tooth"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs6",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats83",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching9",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword7",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows12",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands11",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant30",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings35",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(375, <ItemUsesModel>{
            "item": "LavaA1",
            "displayName": new GameText("Suggma_Ashes"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM10",
                    "quantity": 2000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats107",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: ASH AGUA",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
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
        new ItemUsesBase(376, <ItemUsesModel>{
            "item": "LavaA1b",
            "displayName": new GameText("Royal_Suggma_Urn"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats107",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(377, <ItemUsesModel>{
            "item": "LavaA2",
            "displayName": new GameText("Plated_Crumbs"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lava Larry: W5 Task Req Check",
                    "quantity": 1000
                }
            ]
        }),
        new ItemUsesBase(378, <ItemUsesModel>{
            "item": "LavaA3",
            "displayName": new GameText("Sundried_Glass"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
        new ItemUsesBase(379, <ItemUsesModel>{
            "item": "LavaA4",
            "displayName": new GameText("Cheesy_Crumbs"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants26",
                    "quantity": 1000000
                }
            ]
        }),
        new ItemUsesBase(380, <ItemUsesModel>{
            "item": "LavaA5b",
            "displayName": new GameText("Hampter"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching8",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword6",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows11",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands10",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM10",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: HAMPTER DRIPPY",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "HAMPTER DRIPPY",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(381, <ItemUsesModel>{
            "item": "LavaB1",
            "displayName": new GameText("Meteorite"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM10",
                    "quantity": 600000
                }
            ]
        }),
        new ItemUsesBase(382, <ItemUsesModel>{
            "item": "LavaB3",
            "displayName": new GameText("Orange_Slice"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes35",
                    "quantity": 1200000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: OJ JOOCE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "OJ JOOCE",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(383, <ItemUsesModel>{
            "item": "LavaB3b",
            "displayName": new GameText("OJ_Juice"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: SLABI STRENGTH",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(384, <ItemUsesModel>{
            "item": "LavaB4",
            "displayName": new GameText("Molten_Lamp"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands11",
                    "quantity": 5000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes39",
                    "quantity": 50000
                }
            ]
        }),
        new ItemUsesBase(385, <ItemUsesModel>{
            "item": "LavaB5",
            "displayName": new GameText("Spitfire"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "Bullet3",
                    "quantity": 500
                }
            ]
        }),
        new ItemUsesBase(386, <ItemUsesModel>{
            "item": "LavaB6",
            "displayName": new GameText("Hard_Hat"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows12",
                    "quantity": 4000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: SLABO AGILITY",
                    "quantity": 250
                }
            ]
        }),
        new ItemUsesBase(387, <ItemUsesModel>{
            "item": "LavaC1",
            "displayName": new GameText("Wormie_Slices"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword7",
                    "quantity": 3000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: SLABE WISDOM",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(388, <ItemUsesModel>{
            "item": "LavaC2",
            "displayName": new GameText("Mongo_Worm_Slices"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching9",
                    "quantity": 20000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: ATOM SPLIT",
                    "quantity": 250
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: VENISON MALT",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "VENISON MALT",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(389, <ItemUsesModel>{
            "item": "Leaf1",
            "displayName": new GameText("Grass_Leaf"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "OilBarrel5",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
        new ItemUsesBase(390, <ItemUsesModel>{
            "item": "Leaf2",
            "displayName": new GameText("Twisty_Leaf"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lonely Hunter: Leaf Him Alone!",
                    "quantity": 50
                }
            ]
        }),
        new ItemUsesBase(391, <ItemUsesModel>{
            "item": "Line3",
            "displayName": new GameText("Gold_Twine"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats74",
                    "quantity": 3
                }
            ]
        }),
        new ItemUsesBase(392, <ItemUsesModel>{
            "item": "Lustre",
            "displayName": new GameText("Lustre_Ore"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagMi7",
                    "quantity": 110000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 300
                }
            ]
        }),
        new ItemUsesBase(393, <ItemUsesModel>{
            "item": "LustreBar",
            "displayName": new GameText("Lustre_Bar"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats70",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts32",
                    "quantity": 1200
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants24",
                    "quantity": 1600
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes24",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools8",
                    "quantity": 250
                }
            ]
        }),
        new ItemUsesBase(394, <ItemUsesModel>{
            "item": "Marble",
            "displayName": new GameText("Marble_Ore"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagMi10",
                    "quantity": 2000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: MARBLE MOCHA",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "MARBLE MOCHA",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(395, <ItemUsesModel>{
            "item": "MarbleBar",
            "displayName": new GameText("Marble_Bar"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats105",
                    "quantity": 15000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts37",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants29",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes37",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools14",
                    "quantity": 7500
                }
            ]
        }),
        new ItemUsesBase(396, <ItemUsesModel>{
            "item": "Meatloaf",
            "displayName": new GameText("Magic_Meatloaf"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
        new ItemUsesBase(397, <ItemUsesModel>{
            "item": "MidnightCookie",
            "displayName": new GameText("Midnight_Cookie"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts26",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
        new ItemUsesBase(398, <ItemUsesModel>{
            "item": "NPCtoken1",
            "displayName": new GameText("Easy_Blunderhills|NPC_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BadgeG1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(399, <ItemUsesModel>{
            "item": "NPCtoken10",
            "displayName": new GameText("Krunk_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken2",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(400, <ItemUsesModel>{
            "item": "NPCtoken11",
            "displayName": new GameText("Tiki_Chief_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken2",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(401, <ItemUsesModel>{
            "item": "NPCtoken12",
            "displayName": new GameText("Sproutinald_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(402, <ItemUsesModel>{
            "item": "NPCtoken13",
            "displayName": new GameText("Dog_Bone_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken2",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(403, <ItemUsesModel>{
            "item": "NPCtoken14",
            "displayName": new GameText("Dazey_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(404, <ItemUsesModel>{
            "item": "NPCtoken15",
            "displayName": new GameText("TP_Pete_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(405, <ItemUsesModel>{
            "item": "NPCtoken16",
            "displayName": new GameText("Bandit_Bob_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken28",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(406, <ItemUsesModel>{
            "item": "NPCtoken17",
            "displayName": new GameText("Snake_Jar_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken28",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(407, <ItemUsesModel>{
            "item": "NPCtoken18",
            "displayName": new GameText("Whattso_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken28",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(408, <ItemUsesModel>{
            "item": "NPCtoken19",
            "displayName": new GameText("Cowbo_Jones_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken28",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(409, <ItemUsesModel>{
            "item": "NPCtoken2",
            "displayName": new GameText("Med_Blunderhills|NPC_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BadgeG1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(410, <ItemUsesModel>{
            "item": "NPCtoken20",
            "displayName": new GameText("Carpetiem_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken29",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(411, <ItemUsesModel>{
            "item": "NPCtoken21",
            "displayName": new GameText("Goldric_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken29",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(412, <ItemUsesModel>{
            "item": "NPCtoken22",
            "displayName": new GameText("Fishpaste_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken29",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(413, <ItemUsesModel>{
            "item": "NPCtoken23",
            "displayName": new GameText("Wellington_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken30",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(414, <ItemUsesModel>{
            "item": "NPCtoken24",
            "displayName": new GameText("Loominadi_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken30",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(415, <ItemUsesModel>{
            "item": "NPCtoken25",
            "displayName": new GameText("Djonnut_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken30",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(416, <ItemUsesModel>{
            "item": "NPCtoken26",
            "displayName": new GameText("Scubidew_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken30",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(417, <ItemUsesModel>{
            "item": "NPCtoken27",
            "displayName": new GameText("Cattleprod_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken29",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(418, <ItemUsesModel>{
            "item": "NPCtoken28",
            "displayName": new GameText("Easy_Yumyum_Dez|NPC_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BadgeD1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(419, <ItemUsesModel>{
            "item": "NPCtoken29",
            "displayName": new GameText("Med_Yumyum_Dez|NPC_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BadgeD1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(420, <ItemUsesModel>{
            "item": "NPCtoken3",
            "displayName": new GameText("Hard_Blunderhills|NPC_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BadgeG1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(421, <ItemUsesModel>{
            "item": "NPCtoken30",
            "displayName": new GameText("Hard_Yumyum_Dez|NPC_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BadgeD1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(422, <ItemUsesModel>{
            "item": "NPCtoken31",
            "displayName": new GameText("Lonely_Hunter|Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken39",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(423, <ItemUsesModel>{
            "item": "NPCtoken32",
            "displayName": new GameText("Hoggi_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken39",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(424, <ItemUsesModel>{
            "item": "NPCtoken33",
            "displayName": new GameText("Bellows_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken41",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(425, <ItemUsesModel>{
            "item": "NPCtoken34",
            "displayName": new GameText("Snouts_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken39",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(426, <ItemUsesModel>{
            "item": "NPCtoken35",
            "displayName": new GameText("Shuvelle_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken40",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(427, <ItemUsesModel>{
            "item": "NPCtoken36",
            "displayName": new GameText("Yondergreen_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken40",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(428, <ItemUsesModel>{
            "item": "NPCtoken37",
            "displayName": new GameText("Bill_Brr_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken41",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(429, <ItemUsesModel>{
            "item": "NPCtoken38",
            "displayName": new GameText("Crystalswine_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken40",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(430, <ItemUsesModel>{
            "item": "NPCtoken39",
            "displayName": new GameText("Easy_FB_Tundra|NPC_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BadgeI1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(431, <ItemUsesModel>{
            "item": "NPCtoken4",
            "displayName": new GameText("Stiltzcho_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(432, <ItemUsesModel>{
            "item": "NPCtoken40",
            "displayName": new GameText("Med_FB_Tundra|NPC_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BadgeI1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(433, <ItemUsesModel>{
            "item": "NPCtoken41",
            "displayName": new GameText("Hard_FB_Tundra|NPC_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BadgeI1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(434, <ItemUsesModel>{
            "item": "NPCtoken5",
            "displayName": new GameText("Woodsman_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(435, <ItemUsesModel>{
            "item": "NPCtoken6",
            "displayName": new GameText("Glumlee_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(436, <ItemUsesModel>{
            "item": "NPCtoken7",
            "displayName": new GameText("Papua_Piggea|Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken2",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(437, <ItemUsesModel>{
            "item": "NPCtoken9",
            "displayName": new GameText("Funguy_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "NPCtoken1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(438, <ItemUsesModel>{
            "item": "OakTree",
            "displayName": new GameText("Oak_Logs"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet3",
                    "quantity": 6
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBag7",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants2",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts2",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes27",
                    "quantity": 300000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: STABLE JENIUS",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: SIPPY SPLINTERS",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "SIPPY SPLINTERS",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "ChipRepo",
                    "key": "Grounded Motherboard",
                    "quantity": 30000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(439, <ItemUsesModel>{
            "item": "OilBarrel1",
            "displayName": new GameText("Crude_Oil"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats8",
                    "quantity": 60
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
        new ItemUsesBase(440, <ItemUsesModel>{
            "item": "PalmTree",
            "displayName": new GameText("Tropilogs"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes4",
                    "quantity": 7000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet4",
                    "quantity": 6500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagT4",
                    "quantity": 7500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats41",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Simple Shippin",
                    "quantity": 110
                }
            ]
        }),
        new ItemUsesBase(441, <ItemUsesModel>{
            "item": "Peanut",
            "displayName": new GameText("Peanut"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
        new ItemUsesBase(442, <ItemUsesModel>{
            "item": "PeanutG",
            "displayName": new GameText("Golden_Peanut"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
        new ItemUsesBase(443, <ItemUsesModel>{
            "item": "Plat",
            "displayName": new GameText("Platinum_Ore"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBag4",
                    "quantity": 7500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet5",
                    "quantity": 3000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: STRONK TOOLS",
                    "quantity": 60
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: BLUE FLAV",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "BLUE FLAV",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(444, <ItemUsesModel>{
            "item": "PlatBar",
            "displayName": new GameText("Platinum_Bar"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BadgeG2",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats19",
                    "quantity": 750
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts14",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants5",
                    "quantity": 1250
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools6",
                    "quantity": 800
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod5",
                    "quantity": 800
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs3",
                    "quantity": 2000
                }
            ]
        }),
        new ItemUsesBase(445, <ItemUsesModel>{
            "item": "Prehistrium",
            "displayName": new GameText("Prehistrium_Ore"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagMi12",
                    "quantity": 50000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: DEEP DEPTH",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: ROCKY BOBA",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "ROCKY BOBA",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(446, <ItemUsesModel>{
            "item": "PrehistriumBar",
            "displayName": new GameText("Prehistrium_Bar"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats123",
                    "quantity": 150000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts41",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants32",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes41",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools16",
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
        new ItemUsesBase(447, <ItemUsesModel>{
            "item": "PureWater",
            "displayName": new GameText("Distilled_Water"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant17",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod3",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi2",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet3",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB2",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes3",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TestObj3",
                    "quantity": 8
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows5",
                    "quantity": 8
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands5",
                    "quantity": 8
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings11",
                    "quantity": 15
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant16",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant26",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "Quest13",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "Quest35",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats64",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes16",
                    "quantity": 9
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes18",
                    "quantity": 9
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes19",
                    "quantity": 9
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes17",
                    "quantity": 9
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts26",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants20",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings27",
                    "quantity": 35
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant27",
                    "quantity": 30
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant36",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "ResetCompletedS",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings38",
                    "quantity": 40
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FoodTrapping1",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FoodWorship1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(448, <ItemUsesModel>{
            "item": "PureWater2",
            "displayName": new GameText("Dense_Water"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BadgeD2",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings28",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings29",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats54",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts27",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants21",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes22",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching5",
                    "quantity": 15
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword3",
                    "quantity": 7
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows8",
                    "quantity": 7
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands7",
                    "quantity": 7
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools11",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet7",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod7",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet7",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet5",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull5",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats66",
                    "quantity": 25
                }
            ]
        }),
        new ItemUsesBase(449, <ItemUsesModel>{
            "item": "Quest1",
            "displayName": new GameText("Mining|Certificate"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Scripticus: Certified Swinger, of Pickaxes of course!",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(450, <ItemUsesModel>{
            "item": "Quest12",
            "displayName": new GameText("Wood_Board_Bone"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Dog Bone: Why he Die???",
                    "quantity": 3
                }
            ]
        }),
        new ItemUsesBase(451, <ItemUsesModel>{
            "item": "Quest13",
            "displayName": new GameText("Empty_Box"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Postboy Pablob: Signed, Sealed and Lost in the Post",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(452, <ItemUsesModel>{
            "item": "Quest14",
            "displayName": new GameText("Employment|Statistics"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "TP Pete: The Rats are to Blame!",
                    "quantity": 50
                }
            ]
        }),
        new ItemUsesBase(453, <ItemUsesModel>{
            "item": "Quest15",
            "displayName": new GameText("Red_Frisbee"),
            "uses": [
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "JewelRepo",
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
        new ItemUsesBase(454, <ItemUsesModel>{
            "item": "Quest16",
            "displayName": new GameText("Broken_Mic"),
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
        new ItemUsesBase(455, <ItemUsesModel>{
            "item": "Quest17",
            "displayName": new GameText("Amarok_Slab"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats22",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts18",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants17",
                    "quantity": 6
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes20",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant17",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(456, <ItemUsesModel>{
            "item": "Quest18",
            "displayName": new GameText("Loomi's_Room_Key"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Loominadi: Rhyming is Key!",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(457, <ItemUsesModel>{
            "item": "Quest19",
            "displayName": new GameText("Golden_Dubloon"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet2",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
        new ItemUsesBase(458, <ItemUsesModel>{
            "item": "Quest20",
            "displayName": new GameText("Signed_Arrest|Warrant"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Cowbo Jones: Bake Him Away, Toys",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(459, <ItemUsesModel>{
            "item": "Quest21",
            "displayName": new GameText("Time_Thingy"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Funguy: Partycrastination",
                    "quantity": 50
                }
            ]
        }),
        new ItemUsesBase(460, <ItemUsesModel>{
            "item": "Quest22",
            "displayName": new GameText("Corporatube_Sub"),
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
        new ItemUsesBase(461, <ItemUsesModel>{
            "item": "Quest23",
            "displayName": new GameText("Instablab|Follower"),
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
        new ItemUsesBase(462, <ItemUsesModel>{
            "item": "Quest24",
            "displayName": new GameText("Cloudsound|Follower"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Mutton: 7 Figure Followers",
                    "quantity": 500000
                }
            ]
        }),
        new ItemUsesBase(463, <ItemUsesModel>{
            "item": "Quest29",
            "displayName": new GameText("Chaotic_Amarok|Slab"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant17",
                    "quantity": 4
                }
            ]
        }),
        new ItemUsesBase(464, <ItemUsesModel>{
            "item": "Quest3",
            "displayName": new GameText("Ketchup_Bottle"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: Beating Up Frogs for some Sauce",
                    "quantity": 3
                }
            ]
        }),
        new ItemUsesBase(465, <ItemUsesModel>{
            "item": "Quest32",
            "displayName": new GameText("Monster_Rating"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "XxX Cattleprod XxX: Ok, NOW it's Peak Gaming!",
                    "quantity": 1000
                }
            ]
        }),
        new ItemUsesBase(466, <ItemUsesModel>{
            "item": "Quest33",
            "displayName": new GameText("Player_Rating|With_Letter_P"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "XxX Cattleprod XxX: Ok, NOW it's Peak Gaming!",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(467, <ItemUsesModel>{
            "item": "Quest34",
            "displayName": new GameText("Player_Rating|With_Letter_S"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "XxX Cattleprod XxX: Ok, NOW it's Peak Gaming!",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(468, <ItemUsesModel>{
            "item": "Quest35",
            "displayName": new GameText("Googley_Eyes"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats64",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "JewelRepo",
                    "key": "Purple Navette",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(469, <ItemUsesModel>{
            "item": "Quest36",
            "displayName": new GameText("Dootjat_Eye"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats52",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching5",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(470, <ItemUsesModel>{
            "item": "Quest37",
            "displayName": new GameText("Silver_Antique"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "Quest36",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(471, <ItemUsesModel>{
            "item": "Quest38",
            "displayName": new GameText("Guild_Giftbox"),
            "uses": [
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "JewelRepo",
                    "key": "Sapphire Pyramite",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(472, <ItemUsesModel>{
            "item": "Quest39",
            "displayName": new GameText("Lovey_Dovey|Letter"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Loveulyte: Heart Hogger",
                    "quantity": 3
                }
            ]
        }),
        new ItemUsesBase(473, <ItemUsesModel>{
            "item": "Quest4",
            "displayName": new GameText("Mustard_Bottle"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: Beating Up Frogs for some Sauce",
                    "quantity": 3
                }
            ]
        }),
        new ItemUsesBase(474, <ItemUsesModel>{
            "item": "Quest41",
            "displayName": new GameText("Flowies"),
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
        new ItemUsesBase(475, <ItemUsesModel>{
            "item": "Quest45",
            "displayName": new GameText("Sesame_Seed"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Bandit Bob: The Desert Dungeon Prequest",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(476, <ItemUsesModel>{
            "item": "Quest48",
            "displayName": new GameText("Pete_the_Peanut"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Cactolyte: Peanut De-Aging",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(477, <ItemUsesModel>{
            "item": "Quest58",
            "displayName": new GameText("Refurbished_Cog"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BadgeI2",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(478, <ItemUsesModel>{
            "item": "Quest59",
            "displayName": new GameText("Shuvelle's_Vote"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Hoggindaz: Voter Recognition",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(479, <ItemUsesModel>{
            "item": "Quest6",
            "displayName": new GameText("Scouting_Report"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Scripticus: Stiltzcho, the Leaf Scout",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(480, <ItemUsesModel>{
            "item": "Quest60",
            "displayName": new GameText("Yondergreens_Vote"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Hoggindaz: Voter Appeasement",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(481, <ItemUsesModel>{
            "item": "Quest61",
            "displayName": new GameText("Bill_Brr's_Vote"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Hoggindaz: Voter Apathy",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(482, <ItemUsesModel>{
            "item": "Quest62",
            "displayName": new GameText("Signed_Contract"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Yondergreen: Legislative Action",
                    "quantity": 4
                }
            ]
        }),
        new ItemUsesBase(483, <ItemUsesModel>{
            "item": "Quest66",
            "displayName": new GameText("Strung_Jewels"),
            "uses": [
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "JewelRepo",
                    "key": "Amethyst Rhinestone",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(484, <ItemUsesModel>{
            "item": "Quest7",
            "displayName": new GameText("Strange_Rock"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Stiltzcho: No Stone Unturned",
                    "quantity": 4
                }
            ]
        }),
        new ItemUsesBase(485, <ItemUsesModel>{
            "item": "Quest9",
            "displayName": new GameText("Picnic_Token"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
        new ItemUsesBase(486, <ItemUsesModel>{
            "item": "Refinery1",
            "displayName": new GameText("Redox_Salts"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet2",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr1",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull2",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS1",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet3",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr3",
                    "quantity": 15
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull3",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS3",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword2",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows7",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands3",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet5",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod6",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi5",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet6",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet4",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull4",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: MATTY STAFFORD",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: RED MALT",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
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
                    "repository": "BuildingRepo",
                    "key": "3D Printer",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "BuildingRepo",
                    "key": "Talent Book Library",
                    "quantity": 6
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "BuildingRepo",
                    "key": "Pulse Mage",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "BuildingRepo",
                    "key": "Fireball Lobber",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "BuildingRepo",
                    "key": "Woodular Shrine",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "BuildingRepo",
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
        new ItemUsesBase(487, <ItemUsesModel>{
            "item": "Refinery2",
            "displayName": new GameText("Explosive_Salts"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet9",
                    "quantity": 250000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr9",
                    "quantity": 300000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: CARPENTER",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: ORANGE MALT",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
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
                    "repository": "BuildingRepo",
                    "key": "Death Note",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "BuildingRepo",
                    "key": "Salt Lick",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "BuildingRepo",
                    "key": "Chest Space",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "BuildingRepo",
                    "key": "Boulder Roller",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "BuildingRepo",
                    "key": "Frozone Malone",
                    "quantity": 7
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "BuildingRepo",
                    "key": "Crystal Shrine",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "BuildingRepo",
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
        new ItemUsesBase(488, <ItemUsesModel>{
            "item": "Refinery3",
            "displayName": new GameText("Spontaneity_Salts"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings28",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings29",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats54",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows8",
                    "quantity": 350
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod7",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs4",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull10",
                    "quantity": 125000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS9",
                    "quantity": 125000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching11",
                    "quantity": 1000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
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
                    "kind": UseKindEnum.Building,
                    "repository": "BuildingRepo",
                    "key": "Cost Cruncher",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "BuildingRepo",
                    "key": "Trapper Drone",
                    "quantity": 30
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "BuildingRepo",
                    "key": "Automation Arm",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "BuildingRepo",
                    "key": "Stormcaller",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "BuildingRepo",
                    "key": "Party Starter",
                    "quantity": 9
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "BuildingRepo",
                    "key": "Clover Shrine",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "BuildingRepo",
                    "key": "Summereading Shrine",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(489, <ItemUsesModel>{
            "item": "Refinery4",
            "displayName": new GameText("Dioxide_Synthesis"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats61",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats58",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats59",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats60",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts31",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts28",
                    "quantity": 250
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts29",
                    "quantity": 250
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts30",
                    "quantity": 250
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants9",
                    "quantity": 250
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes23",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching6",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword4",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows9",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands8",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools8",
                    "quantity": 600
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagMi7",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet6",
                    "quantity": 600
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagT7",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FishingRod8",
                    "quantity": 750
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi7",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "CatchingNet8",
                    "quantity": 750
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB7",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet6",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr6",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull6",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS6",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF7",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM8",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr8",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS8",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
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
                    "kind": UseKindEnum.Building,
                    "repository": "BuildingRepo",
                    "key": "Kraken Cosplayer",
                    "quantity": 7
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "BuildingRepo",
                    "key": "Crescent Shrine",
                    "quantity": 12
                }
            ]
        }),
        new ItemUsesBase(490, <ItemUsesModel>{
            "item": "Refinery5",
            "displayName": new GameText("Purple_Salt"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats68",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts6",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagMi8",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagT8",
                    "quantity": 300
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet11",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr11",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: SHAVED ICE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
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
                    "kind": UseKindEnum.Building,
                    "repository": "BuildingRepo",
                    "key": "Poisonic Elder",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "BuildingRepo",
                    "key": "Undead Shrine",
                    "quantity": 14
                }
            ]
        }),
        new ItemUsesBase(491, <ItemUsesModel>{
            "item": "Refinery6",
            "displayName": new GameText("Nullo_Salt"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BadgeI3",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats71",
                    "quantity": 800
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts33",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants25",
                    "quantity": 600
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes25",
                    "quantity": 700
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching7",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword5",
                    "quantity": 750
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows10",
                    "quantity": 750
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands9",
                    "quantity": 800
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi8",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB8",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr7",
                    "quantity": 800
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS7",
                    "quantity": 800
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF8",
                    "quantity": 800
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM9",
                    "quantity": 800
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs5",
                    "quantity": 600
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats74",
                    "quantity": 4000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts34",
                    "quantity": 2800
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants8",
                    "quantity": 1600
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes34",
                    "quantity": 750
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet8",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull9",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull12",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS11",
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
                    "kind": UseKindEnum.Building,
                    "repository": "BuildingRepo",
                    "key": "Atom Collider",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "BuildingRepo",
                    "key": "Voidinator",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Building,
                    "repository": "BuildingRepo",
                    "key": "Primordial Shrine",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(492, <ItemUsesModel>{
            "item": "Refinery7",
            "displayName": new GameText("Crosslink_Salt"),
            "uses": [
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery8",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(493, <ItemUsesModel>{
            "item": "Refinery8",
            "displayName": new GameText("Propagated_Salt"),
            "uses": [
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery9",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(494, <ItemUsesModel>{
            "item": "ResetFrag",
            "displayName": new GameText("Talent_Point|Reset_Fragment"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "ResetCompletedS",
                    "quantity": 25
                }
            ]
        }),
        new ItemUsesBase(495, <ItemUsesModel>{
            "item": "SaharanFoal",
            "displayName": new GameText("Tundra_Logs"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands3",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet5",
                    "quantity": 15000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagT5",
                    "quantity": 20000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: CALL ME ASH",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: THE SPANISH SAHARA",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "THE SPANISH SAHARA",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(496, <ItemUsesModel>{
            "item": "Secretstone",
            "displayName": new GameText("Secretstone"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Secretkeeper: The Few, the Proud",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(497, <ItemUsesModel>{
            "item": "Sewers1",
            "displayName": new GameText("Corn_Kernels"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts18",
                    "quantity": 600
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats26",
                    "quantity": 4000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(498, <ItemUsesModel>{
            "item": "Sewers1b",
            "displayName": new GameText("Golden_Plop"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BadgeG3",
                    "quantity": 12
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings11",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands6",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM5",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "InvBag103",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "JewelRepo",
                    "key": "Sapphire Rhombol",
                    "quantity": 30
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(499, <ItemUsesModel>{
            "item": "Sewers2",
            "displayName": new GameText("Rats_Tail"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: TAIL TIME",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "TAIL TIME",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(500, <ItemUsesModel>{
            "item": "Sewers3",
            "displayName": new GameText("Bonemeal"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Meel: Waitin' for the Cards to Drop",
                    "quantity": 777
                }
            ]
        }),
        new ItemUsesBase(501, <ItemUsesModel>{
            "item": "SmithingHammerChisel",
            "displayName": new GameText("Sculpting_Tools"),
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
        new ItemUsesBase(502, <ItemUsesModel>{
            "item": "SnowA1",
            "displayName": new GameText("Floof_Ploof"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants6",
                    "quantity": 8000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: FUR REFRESHER",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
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
                    "repository": "PostOfficeRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 250
                }
            ]
        }),
        new ItemUsesBase(503, <ItemUsesModel>{
            "item": "SnowA2",
            "displayName": new GameText("Melty_Cube"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching4",
                    "quantity": 70000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword2",
                    "quantity": 25000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "InvBag109",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "Quest68",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: COGS FOR HANDS",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(504, <ItemUsesModel>{
            "item": "SnowA2a",
            "displayName": new GameText("Yellow_Snowflake"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching5",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "InvBag109",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "JewelRepo",
                    "key": "Emerald Navette",
                    "quantity": 80
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Down Undelivery",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(505, <ItemUsesModel>{
            "item": "SnowA3",
            "displayName": new GameText("Moustache_Comb"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools7",
                    "quantity": 15000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: CALL ME BOB",
                    "quantity": 120
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 220
                }
            ]
        }),
        new ItemUsesBase(506, <ItemUsesModel>{
            "item": "SnowA4",
            "displayName": new GameText("Ram_Wool"),
            "uses": [
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(507, <ItemUsesModel>{
            "item": "SnowB1",
            "displayName": new GameText("Sticky_Stick"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM6",
                    "quantity": 15000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(508, <ItemUsesModel>{
            "item": "SnowB2",
            "displayName": new GameText("Mamooth_Tusk"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: ETRUSCAN LAGER",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "ETRUSCAN LAGER",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(509, <ItemUsesModel>{
            "item": "SnowB2a",
            "displayName": new GameText("Ice_Age_3"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM6",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes23",
                    "quantity": 10
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "DNAgun2",
                    "quantity": 30
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "JewelRepo",
                    "key": "Emerald Rhombol",
                    "quantity": 120
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(510, <ItemUsesModel>{
            "item": "SnowB3",
            "displayName": new GameText("Pen"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: VISIBLE INK",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "VISIBLE INK",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 170
                }
            ]
        }),
        new ItemUsesBase(511, <ItemUsesModel>{
            "item": "SnowB4",
            "displayName": new GameText("Cracked_Glass"),
            "uses": [
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery5",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 160
                }
            ]
        }),
        new ItemUsesBase(512, <ItemUsesModel>{
            "item": "SnowB5",
            "displayName": new GameText("Snow_Ball"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "Quest68",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: SNOW SLURRY",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "SNOW SLURRY",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 180
                }
            ]
        }),
        new ItemUsesBase(513, <ItemUsesModel>{
            "item": "SnowC1",
            "displayName": new GameText("Sippy_Straw"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: SMART BOI TALENT",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: SIPPY CUP",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "SIPPY CUP",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "ChipRepo",
                    "key": "Galvanic Nanochip",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 150
                }
            ]
        }),
        new ItemUsesBase(514, <ItemUsesModel>{
            "item": "SnowC2",
            "displayName": new GameText("Cryosnake_Skin"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts6",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 145
                }
            ]
        }),
        new ItemUsesBase(515, <ItemUsesModel>{
            "item": "SnowC3",
            "displayName": new GameText("Audio_Cord"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts27",
                    "quantity": 75000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM7",
                    "quantity": 20000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 140
                }
            ]
        }),
        new ItemUsesBase(516, <ItemUsesModel>{
            "item": "SnowC4",
            "displayName": new GameText("Contact_Lense"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: 40-40 PURITY",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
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
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(517, <ItemUsesModel>{
            "item": "SnowC4a",
            "displayName": new GameText("Black_Lense"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword3",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows8",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands7",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM7",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BadgeI3",
                    "quantity": 60
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants9",
                    "quantity": 8
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "JewelRepo",
                    "key": "Emerald Pyramite",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(518, <ItemUsesModel>{
            "item": "SnowC5",
            "displayName": new GameText("Blood_Bone"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats68",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 50
                }
            ]
        }),
        new ItemUsesBase(519, <ItemUsesModel>{
            "item": "Soul1",
            "displayName": new GameText("Forest_Soul"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull2",
                    "quantity": 250
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS1",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts15",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows7",
                    "quantity": 7000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: BOW JACK",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: PURPLE BARGAIN",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: SIPPY SOUL",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "SIPPY SOUL",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(520, <ItemUsesModel>{
            "item": "Soul2",
            "displayName": new GameText("Dune_Soul"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull3",
                    "quantity": 1200
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS3",
                    "quantity": 1500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "FoodWorship1",
                    "quantity": 70
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: SAMPLE IT",
                    "quantity": 15
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: CHONKER CHUG",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "CHONKER CHUG",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery4",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(521, <ItemUsesModel>{
            "item": "Soul3",
            "displayName": new GameText("Rooted_Soul"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull4",
                    "quantity": 7000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS4",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS5",
                    "quantity": 30000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: CUZ I CATCH EM ALL",
                    "quantity": 25
                }
            ]
        }),
        new ItemUsesBase(522, <ItemUsesModel>{
            "item": "Soul4",
            "displayName": new GameText("Frigid_Soul"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands7",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull5",
                    "quantity": 8000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs4",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BadgeI2",
                    "quantity": 12500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull6",
                    "quantity": 40000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS6",
                    "quantity": 90000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: ORANGE BARGAIN",
                    "quantity": 30
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: SLOWERGY DRINK",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "SLOWERGY DRINK",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery6",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(523, <ItemUsesModel>{
            "item": "Soul5",
            "displayName": new GameText("Squishy_Soul"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands9",
                    "quantity": 15000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull7",
                    "quantity": 60000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS7",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "InvBag111",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: TREE SLEEPER",
                    "quantity": 60
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: SPOOK PINT",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "SPOOK PINT",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "ChipRepo",
                    "key": "Silkrode Motherboard",
                    "quantity": 2000000
                }
            ]
        }),
        new ItemUsesBase(524, <ItemUsesModel>{
            "item": "Soul6",
            "displayName": new GameText("Oozie_Soul"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull9",
                    "quantity": 125000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS8",
                    "quantity": 800000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull10",
                    "quantity": 3000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS9",
                    "quantity": 2000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: SLABI OREFISH",
                    "quantity": 150
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: OOZIE OOBLEK",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "OOZIE OOBLEK",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(525, <ItemUsesModel>{
            "item": "Soul7",
            "displayName": new GameText("Breezy_Soul"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants30",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull11",
                    "quantity": 5000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS10",
                    "quantity": 5000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: ESSENCE BOOST",
                    "quantity": 250
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: REFRESHMENT",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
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
        new ItemUsesBase(526, <ItemUsesModel>{
            "item": "Soul8",
            "displayName": new GameText("Deepsea_Soul"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword10",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows15",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands14",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull12",
                    "quantity": 50000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS11",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: DUST BUBBLE",
                    "quantity": 300
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: OCTOSODA",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "OCTOSODA",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery9",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(527, <ItemUsesModel>{
            "item": "Spelunking0",
            "displayName": new GameText("Chapter_One|'The_Fear_Within'"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes41",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: CHAPTER CHUG",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "CHAPTER CHUG",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(528, <ItemUsesModel>{
            "item": "Spelunking1",
            "displayName": new GameText("Chapter_Two|'Decay_Surrounds'"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: DMG OF THE MOON",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(529, <ItemUsesModel>{
            "item": "Spelunking2",
            "displayName": new GameText("Chapter_Three|'This_is_Gospel'"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: PAPER PINT",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "PAPER PINT",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(530, <ItemUsesModel>{
            "item": "Spelunking5",
            "displayName": new GameText("Chapter_Six|'Kelp_Primeval'"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: CANTEEN READ",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "CANTEEN READ",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(531, <ItemUsesModel>{
            "item": "SpiA1",
            "displayName": new GameText("Leafy_Droplet"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants29",
                    "quantity": 5000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM11",
                    "quantity": 3000000
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "JewelRepo",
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
        new ItemUsesBase(532, <ItemUsesModel>{
            "item": "SpiA2",
            "displayName": new GameText("Rice_Cake"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: RICECAKORADE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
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
        new ItemUsesBase(533, <ItemUsesModel>{
            "item": "SpiA2b",
            "displayName": new GameText("Stacked_Rice_Cake"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching10",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM11",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: ENDGAME EFF I",
                    "quantity": 150
                }
            ]
        }),
        new ItemUsesBase(534, <ItemUsesModel>{
            "item": "SpiA3",
            "displayName": new GameText("Bamboo"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword8",
                    "quantity": 4000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
        new ItemUsesBase(535, <ItemUsesModel>{
            "item": "SpiA4",
            "displayName": new GameText("Leafy_Horn"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows13",
                    "quantity": 4000000
                }
            ]
        }),
        new ItemUsesBase(536, <ItemUsesModel>{
            "item": "SpiA5",
            "displayName": new GameText("Wooden_Aortic|Mass"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands12",
                    "quantity": 4000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: CROPIUS MAPPER",
                    "quantity": 1000
                }
            ]
        }),
        new ItemUsesBase(537, <ItemUsesModel>{
            "item": "SpiB1",
            "displayName": new GameText("Leafy_Branch"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: GREENLEAF TEA",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "GREENLEAF TEA",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(538, <ItemUsesModel>{
            "item": "SpiB2",
            "displayName": new GameText("Light_Lantern"),
            "uses": [
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery7",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(539, <ItemUsesModel>{
            "item": "SpiB2b",
            "displayName": new GameText("Dark_Lantern"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant35",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching11",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM12",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant35",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "JewelRepo",
                    "key": "Pure Opal Navette",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "JewelRepo",
                    "key": "Deadly Wrath Jewel",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "JewelRepo",
                    "key": "North Winds Jewel",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "JewelRepo",
                    "key": "Eternal Energy Jewel",
                    "quantity": 1000
                }
            ]
        }),
        new ItemUsesBase(540, <ItemUsesModel>{
            "item": "SpiB3",
            "displayName": new GameText("Troll_Flower"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes38",
                    "quantity": 10000000
                }
            ]
        }),
        new ItemUsesBase(541, <ItemUsesModel>{
            "item": "SpiB4",
            "displayName": new GameText("Chopped_Leek"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants30",
                    "quantity": 10000000
                }
            ]
        }),
        new ItemUsesBase(542, <ItemUsesModel>{
            "item": "SpiC1",
            "displayName": new GameText("Shattered_Ceramic"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts38",
                    "quantity": 10000000
                }
            ]
        }),
        new ItemUsesBase(543, <ItemUsesModel>{
            "item": "SpiC2",
            "displayName": new GameText("Eviscerated_Chunk"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: GIBBED DRINK",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "GIBBED DRINK",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(544, <ItemUsesModel>{
            "item": "SpiD1",
            "displayName": new GameText("Royal_Yolk"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools15",
                    "quantity": 5000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM12",
                    "quantity": 1000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: LO COST MO JADE",
                    "quantity": 2500
                }
            ]
        }),
        new ItemUsesBase(545, <ItemUsesModel>{
            "item": "SpiD2",
            "displayName": new GameText("Royal_Fabric"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant35",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats106",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet10",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM12",
                    "quantity": 3000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant35",
                    "quantity": 10000000
                }
            ]
        }),
        new ItemUsesBase(546, <ItemUsesModel>{
            "item": "SpiD3",
            "displayName": new GameText("Royal_Headpiece"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings36",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings36",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: ROYALE COLA",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "ROYALE COLA",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(547, <ItemUsesModel>{
            "item": "StampA12",
            "displayName": new GameText("Vitality_Stamp"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Papua Piggea: Stamp Collecting",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(548, <ItemUsesModel>{
            "item": "StampA3",
            "displayName": new GameText("Mana_Stamp"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Papua Piggea: Stamp Collecting",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(549, <ItemUsesModel>{
            "item": "StampA5",
            "displayName": new GameText("Target_Stamp"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Papua Piggea: Stamp Collecting",
                    "quantity": 3
                }
            ]
        }),
        new ItemUsesBase(550, <ItemUsesModel>{
            "item": "StampA8",
            "displayName": new GameText("Kapow_Stamp"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Papua Piggea: Oinko Boinko",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(551, <ItemUsesModel>{
            "item": "StampC3",
            "displayName": new GameText("Crystallin"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Papua Piggea: Crystal Crime Stopper",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(552, <ItemUsesModel>{
            "item": "Starfire",
            "displayName": new GameText("Starfire_Ore"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagMi8",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagMi9",
                    "quantity": 900000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(553, <ItemUsesModel>{
            "item": "StarfireBar",
            "displayName": new GameText("Starfire_Bar"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats71",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts33",
                    "quantity": 2500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants25",
                    "quantity": 4000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes25",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching7",
                    "quantity": 50000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword5",
                    "quantity": 3000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows10",
                    "quantity": 3000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands9",
                    "quantity": 3000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools12",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs5",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats74",
                    "quantity": 20000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts34",
                    "quantity": 10000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants8",
                    "quantity": 5000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes34",
                    "quantity": 3000
                }
            ]
        }),
        new ItemUsesBase(554, <ItemUsesModel>{
            "item": "StoneA3b",
            "displayName": new GameText("Armor_Upgrade|Stone_C"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats52",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(555, <ItemUsesModel>{
            "item": "StumpTree",
            "displayName": new GameText("Veiny_Logs"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "BadgeG2",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: ALL FOR KILL",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "ChipRepo",
                    "key": "Conductive Nanochip",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Simple Shippin",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(556, <ItemUsesModel>{
            "item": "TestObj1",
            "displayName": new GameText("Wooden_Spear"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant10",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(557, <ItemUsesModel>{
            "item": "TestObj3",
            "displayName": new GameText("Royal_Bayonet"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword1",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(558, <ItemUsesModel>{
            "item": "TestObj7",
            "displayName": new GameText("Steel_Axe"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts20",
                    "quantity": 1
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
        new ItemUsesBase(559, <ItemUsesModel>{
            "item": "Timecandy1",
            "displayName": new GameText("1_HR_Time_Candy"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "Timecandy2",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "JewelRepo",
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
        new ItemUsesBase(560, <ItemUsesModel>{
            "item": "Timecandy2",
            "displayName": new GameText("2_HR_Time_Candy"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
        new ItemUsesBase(561, <ItemUsesModel>{
            "item": "Timecandy3",
            "displayName": new GameText("4_HR_Time_Candy"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
        new ItemUsesBase(562, <ItemUsesModel>{
            "item": "Timecandy4",
            "displayName": new GameText("12_HR_Time_Candy"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "Timecandy5",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(563, <ItemUsesModel>{
            "item": "ToiletTree",
            "displayName": new GameText("Potty_Rolls"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching3",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: COOKIN ROADKILL",
                    "quantity": 75
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: PROWESESSARY",
                    "quantity": 20
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: TEA WITH PEA",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "TEA WITH PEA",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(564, <ItemUsesModel>{
            "item": "TrapBoxSet1",
            "displayName": new GameText("Cardboard_Traps"),
            "uses": [
                {
                    "kind": UseKindEnum.Quest,
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Pelt for the Pelt God",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(565, <ItemUsesModel>{
            "item": "TrapBoxSet10",
            "displayName": new GameText("Containment_of|the_Zrgyios"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet11",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(566, <ItemUsesModel>{
            "item": "TrapBoxSet3",
            "displayName": new GameText("Wooden_Traps"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet4",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(567, <ItemUsesModel>{
            "item": "TrapBoxSet4",
            "displayName": new GameText("Natural_Traps"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet5",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(568, <ItemUsesModel>{
            "item": "TrapBoxSet5",
            "displayName": new GameText("Steel_Traps"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet6",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(569, <ItemUsesModel>{
            "item": "TrapBoxSet6",
            "displayName": new GameText("Meaty_Traps"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet7",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(570, <ItemUsesModel>{
            "item": "TrapBoxSet7",
            "displayName": new GameText("Royal_Traps"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet8",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(571, <ItemUsesModel>{
            "item": "TrapBoxSet8",
            "displayName": new GameText("Egalitarian_Traps"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(572, <ItemUsesModel>{
            "item": "TrapBoxSet9",
            "displayName": new GameText("Forbidden_Traps"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(573, <ItemUsesModel>{
            "item": "Tree10",
            "displayName": new GameText("Dandielogs"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword6",
                    "quantity": 500000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows11",
                    "quantity": 500000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands10",
                    "quantity": 500000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "Bullet3",
                    "quantity": 100
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs6",
                    "quantity": 2000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: BIT BY BIT",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(574, <ItemUsesModel>{
            "item": "Tree11",
            "displayName": new GameText("Willow_Logs"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats105",
                    "quantity": 3000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet12",
                    "quantity": 3000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: WILLOW SIPPY",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "WILLOW SIPPY",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(575, <ItemUsesModel>{
            "item": "Tree12",
            "displayName": new GameText("Bamboo_Logs"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes37",
                    "quantity": 2500000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagT10",
                    "quantity": 2000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: ESSENCE BOOST",
                    "quantity": 500
                }
            ]
        }),
        new ItemUsesBase(576, <ItemUsesModel>{
            "item": "Tree13",
            "displayName": new GameText("Effervescent_Logs"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts38",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword9",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows14",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands13",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet10",
                    "quantity": 10000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagT11",
                    "quantity": 5000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs7",
                    "quantity": 25000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: ESSENCE BOOST",
                    "quantity": 200
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: DED SAP",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "DED SAP",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(577, <ItemUsesModel>{
            "item": "Tree14",
            "displayName": new GameText("Seaweed_Logs"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants32",
                    "quantity": 5000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet13",
                    "quantity": 3000000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagT12",
                    "quantity": 50000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: FASTER NRG",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: SIPPY SEAWEED",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "SIPPY SEAWEED",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(578, <ItemUsesModel>{
            "item": "Tree7",
            "displayName": new GameText("Wispy_Lumber"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants21",
                    "quantity": 75000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet7",
                    "quantity": 50000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagT6",
                    "quantity": 30000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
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
        new ItemUsesBase(579, <ItemUsesModel>{
            "item": "Tree8",
            "displayName": new GameText("Cubed_Logs"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts33",
                    "quantity": 400000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet8",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagT8",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs5",
                    "quantity": 200000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: MATRIX EVOLVED",
                    "quantity": 250
                },
                {
                    "kind": UseKindEnum.Chip,
                    "repository": "ChipRepo",
                    "key": "Wood Chip",
                    "quantity": 250000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 300
                }
            ]
        }),
        new ItemUsesBase(580, <ItemUsesModel>{
            "item": "Tree9",
            "displayName": new GameText("Maple_Logs"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet9",
                    "quantity": 250000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagT9",
                    "quantity": 900000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: SLABO CRITTERBUG",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: MAPLE SYRUP",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "MAPLE SYRUP",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(581, <ItemUsesModel>{
            "item": "TreeInterior1",
            "displayName": new GameText("Stick"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts23",
                    "quantity": 2000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(582, <ItemUsesModel>{
            "item": "TreeInterior1b",
            "displayName": new GameText("Woodular_Circle"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats67",
                    "quantity": 15
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats22",
                    "quantity": 5
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows6",
                    "quantity": 3
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM5",
                    "quantity": 4
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "Quest35",
                    "quantity": 2
                },
                {
                    "kind": UseKindEnum.Jewel,
                    "repository": "JewelRepo",
                    "key": "Sapphire Navette",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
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
        new ItemUsesBase(583, <ItemUsesModel>{
            "item": "TreeInterior2",
            "displayName": new GameText("Acorn"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats67",
                    "quantity": 25000
                },
                {
                    "kind": UseKindEnum.PostOffice,
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 70
                }
            ]
        }),
        new ItemUsesBase(584, <ItemUsesModel>{
            "item": "TrollPart",
            "displayName": new GameText("Troll_Scales"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats74",
                    "quantity": 50
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts34",
                    "quantity": 25
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants8",
                    "quantity": 15
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes34",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(585, <ItemUsesModel>{
            "item": "Trophy2",
            "displayName": new GameText("Lucky_Lad"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "Trophy20",
                    "quantity": 75
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant30",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(586, <ItemUsesModel>{
            "item": "Void",
            "displayName": new GameText("Void_Ore"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagMi6",
                    "quantity": 40000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: SEVERAPURPLE",
                    "quantity": 175
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: VOID VIAL",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "VOID VIAL",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(587, <ItemUsesModel>{
            "item": "VoidBar",
            "displayName": new GameText("Void_Bar"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats54",
                    "quantity": 1000
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts27",
                    "quantity": 500
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants21",
                    "quantity": 650
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes22",
                    "quantity": 725
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools11",
                    "quantity": 400
                },
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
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
        new ItemUsesBase(588, <ItemUsesModel>{
            "item": "W7item0",
            "displayName": new GameText("Strung_Jewels"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: DMG OF THE SUN",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(589, <ItemUsesModel>{
            "item": "W7item1",
            "displayName": new GameText("Strung_Jewels"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: KATTLE DA GOAT",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(590, <ItemUsesModel>{
            "item": "W7item2",
            "displayName": new GameText("Strung_Jewels"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: CODFREY RULZ OK",
                    "quantity": 20
                }
            ]
        }),
        new ItemUsesBase(591, <ItemUsesModel>{
            "item": "WorshipSkull10",
            "displayName": new GameText("Cultist_Skull"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull11",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(592, <ItemUsesModel>{
            "item": "WorshipSkull11",
            "displayName": new GameText("Crystal_Skull_of|Esquire_Vnoze"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull12",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(593, <ItemUsesModel>{
            "item": "WorshipSkull3",
            "displayName": new GameText("Horned_Skull"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull4",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(594, <ItemUsesModel>{
            "item": "WorshipSkull4",
            "displayName": new GameText("Prickle_Skull"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull5",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(595, <ItemUsesModel>{
            "item": "WorshipSkull5",
            "displayName": new GameText("Manifested_Skull"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull6",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(596, <ItemUsesModel>{
            "item": "WorshipSkull6",
            "displayName": new GameText("Glauss_Skull"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull7",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(597, <ItemUsesModel>{
            "item": "WorshipSkull7",
            "displayName": new GameText("Luciferian_Skull"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(598, <ItemUsesModel>{
            "item": "WorshipSkull8",
            "displayName": new GameText("Slush_Skull"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(599, <ItemUsesModel>{
            "item": "WorshipSkull9",
            "displayName": new GameText("Dreadnaught_Skull"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(600, <ItemUsesModel>{
            "item": "w7A1",
            "displayName": new GameText("Equinox_Flesh"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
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
        new ItemUsesBase(601, <ItemUsesModel>{
            "item": "w7A11",
            "displayName": new GameText("Crabclaw"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM13",
                    "quantity": 1000000
                }
            ]
        }),
        new ItemUsesBase(602, <ItemUsesModel>{
            "item": "w7A12",
            "displayName": new GameText("Guardian_Mace"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching12",
                    "quantity": 500000000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: CRABOMAYSE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "CRABOMAYSE",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(603, <ItemUsesModel>{
            "item": "w7A2",
            "displayName": new GameText("Doodlefins"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: SPAPUNKIE",
                    "quantity": 4000
                }
            ]
        }),
        new ItemUsesBase(604, <ItemUsesModel>{
            "item": "w7A3",
            "displayName": new GameText("Earl_Tail"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword10",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: WRIGGLE WATER",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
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
        new ItemUsesBase(605, <ItemUsesModel>{
            "item": "w7A4",
            "displayName": new GameText("Cracked_Shell"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows15",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: DMG OF THE SOUL",
                    "quantity": 4000
                }
            ]
        }),
        new ItemUsesBase(606, <ItemUsesModel>{
            "item": "w7A5",
            "displayName": new GameText("Scaled_Fragment"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands14",
                    "quantity": 100000
                },
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: SCALE ON ICE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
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
        new ItemUsesBase(607, <ItemUsesModel>{
            "item": "w7A6",
            "displayName": new GameText("Clammy_Chunk"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM13",
                    "quantity": 1000
                }
            ]
        }),
        new ItemUsesBase(608, <ItemUsesModel>{
            "item": "w7A8",
            "displayName": new GameText("Pufferflesh"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: TACHYON BUBBLE",
                    "quantity": 4000
                }
            ]
        }),
        new ItemUsesBase(609, <ItemUsesModel>{
            "item": "w7A9",
            "displayName": new GameText("Demonflesh"),
            "uses": [
                {
                    "kind": UseKindEnum.Recipe,
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM13",
                    "quantity": 200000
                }
            ]
        }),
        new ItemUsesBase(610, <ItemUsesModel>{
            "item": "w7B10",
            "displayName": new GameText("Magmaspike"),
            "uses": [
                {
                    "kind": UseKindEnum.Refinery,
                    "repository": "RefineryCostRepo",
                    "key": "Refinery9",
                    "quantity": 50
                }
            ]
        }),
        new ItemUsesBase(611, <ItemUsesModel>{
            "item": "w7B12b",
            "displayName": new GameText("Pirate_Ship|Figurine"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Vials: SHIPINABOTTLE",
                    "quantity": undefined
                },
                {
                    "kind": UseKindEnum.Vial,
                    "repository": "VialRepo",
                    "key": "SHIPINABOTTLE",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(612, <ItemUsesModel>{
            "item": "w7B2",
            "displayName": new GameText("Bubble_N_Chains"),
            "uses": [
                {
                    "kind": UseKindEnum.Bubble,
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: ROYAL RICHES",
                    "quantity": 10000
                }
            ]
        })    
]
}
