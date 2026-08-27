import { ItemUsesModel } from '../model/itemUsesModel';
import { UseModel } from '../model/useModel';

export class ItemUsesBase { constructor(public index: number, public data: ItemUsesModel) { } }



export const initUsesRepo = () => {
    return [    
        new ItemUsesBase(0, <ItemUsesModel>{
            "item": "AlienTree",
            "displayName": "Alien Hive Chunk",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword4",
                    "quantity": 90000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet6",
                    "quantity": 110000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagT7",
                    "quantity": 110000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "InvBag111",
                    "quantity": 20000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: NICKEL OF WISDOM",
                    "quantity": 150
                },
                {
                    "repository": "PostOfficeRepo",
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
                    "repository": "JewelRepo",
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
                    "repository": "BubbleRepo",
                    "key": "Vials: BALL PICKLE JAR",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(12, <ItemUsesModel>{
            "item": "BirchTree",
            "displayName": "Bleach Logs",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats16",
                    "quantity": 50
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows3",
                    "quantity": 100
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBag9",
                    "quantity": 500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats8",
                    "quantity": 100
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts20",
                    "quantity": 325
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants15",
                    "quantity": 700
                },
                {
                    "repository": "RecipeRepo",
                    "key": "Peanut",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts25",
                    "quantity": 100
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: STARTUE EXP",
                    "quantity": 5
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Simple Shippin",
                    "quantity": 100
                },
                {
                    "repository": "NpcRepo",
                    "key": "Krunk: King of the Cavern",
                    "quantity": 1200
                },
                {
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: Brunchin' with the Blobs",
                    "quantity": 1500
                },
                {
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
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: SPEAR POWAH",
                    "quantity": 10000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: BOW POWER",
                    "quantity": 10000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: WAND PAWUR",
                    "quantity": 10000
                },
                {
                    "repository": "BubbleRepo",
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
                    "repository": "BubbleRepo",
                    "key": "Vials: PICKLE JAR",
                    "quantity": undefined
                },
                {
                    "repository": "NpcRepo",
                    "key": "Obol Altar: Bad Kitty, get off that altar!",
                    "quantity": 1
                },
                {
                    "repository": "NpcRepo",
                    "key": "Omar Da Ogar: Helping Omar A 3rd Time",
                    "quantity": 1
                },
                {
                    "repository": "NpcRepo",
                    "key": "Omar Da Ogar: Helping Omar Some More",
                    "quantity": 1
                },
                {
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
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants23",
                    "quantity": 500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "CatchingNet2",
                    "quantity": 400
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB1",
                    "quantity": 180
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats28",
                    "quantity": 2000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "Bullet",
                    "quantity": 10
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes19",
                    "quantity": 2000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes29",
                    "quantity": 300000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: WYOMING BLOOD",
                    "quantity": 10
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: FLY IN MY DRINK",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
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
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats77",
                    "quantity": 80000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "Bullet3",
                    "quantity": 100
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs6",
                    "quantity": 1000000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: GIFTS ABOUND",
                    "quantity": 200
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: DUSTED DRINK",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(17, <ItemUsesModel>{
            "item": "Bug11",
            "displayName": "Dream Particulate",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching10",
                    "quantity": 10000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "CatchingNet11",
                    "quantity": 2000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB10",
                    "quantity": 2000000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: DREAMY DRINK",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(18, <ItemUsesModel>{
            "item": "Bug12",
            "displayName": "Ladybug",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword8",
                    "quantity": 1000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows13",
                    "quantity": 1000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands12",
                    "quantity": 1000000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: ESSENCE BOOST",
                    "quantity": 1500
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: LADYBUG SERUM",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(19, <ItemUsesModel>{
            "item": "Bug13",
            "displayName": "Firefly",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes38",
                    "quantity": 10000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "CatchingNet12",
                    "quantity": 5000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB11",
                    "quantity": 5000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs7",
                    "quantity": 25000000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: TOME AGILITY",
                    "quantity": 750
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: FIREFLY GROG",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(20, <ItemUsesModel>{
            "item": "Bug15",
            "displayName": "Litterbug",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts41",
                    "quantity": 2000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "CatchingNet13",
                    "quantity": 20000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB12",
                    "quantity": 50000000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: BONE BUBBLE",
                    "quantity": 1000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: TRASH DRANK",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(21, <ItemUsesModel>{
            "item": "Bug2",
            "displayName": "Butterfly",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "CatchingNet3",
                    "quantity": 850
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB2",
                    "quantity": 425
                },
                {
                    "repository": "RecipeRepo",
                    "key": "CatchingNet4",
                    "quantity": 2500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB3",
                    "quantity": 2000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes19",
                    "quantity": 1250
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FoodCatch1",
                    "quantity": 5
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant36",
                    "quantity": 600
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: STAMP TRAMP",
                    "quantity": 45
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Simple Shippin",
                    "quantity": 100
                },
                {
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
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants5",
                    "quantity": 5000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: BUG]",
                    "quantity": 70
                },
                {
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: LE BRAIN TOOLS",
                    "quantity": 55
                },
                {
                    "repository": "PostOfficeRepo",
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
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands6",
                    "quantity": 4000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "CatchingNet5",
                    "quantity": 7000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB4",
                    "quantity": 7500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs3",
                    "quantity": 2000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeD2",
                    "quantity": 8000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings38",
                    "quantity": 300
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: FMJ",
                    "quantity": 50
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Simple Shippin",
                    "quantity": 65
                },
                {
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
                    "repository": "RecipeRepo",
                    "key": "CatchingNet6",
                    "quantity": 15000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB5",
                    "quantity": 10000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: CHEAP SHOT",
                    "quantity": 35
                },
                {
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: GOSPEL LEADER",
                    "quantity": 150
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: EW GROSS GROSS",
                    "quantity": undefined
                },
                {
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
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes22",
                    "quantity": 60000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "CatchingNet7",
                    "quantity": 50000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB6",
                    "quantity": 30000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: FAST BOI TALENT",
                    "quantity": 120
                }
            ]
        }),
        new ItemUsesBase(26, <ItemUsesModel>{
            "item": "Bug7",
            "displayName": "Worker Bee",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "CatchingNet8",
                    "quantity": 130000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB7",
                    "quantity": 110000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "InvBag111",
                    "quantity": 20000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: FLY IN MIND",
                    "quantity": 350
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 300
                },
                {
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
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants25",
                    "quantity": 450000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "CatchingNet9",
                    "quantity": 100000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB8",
                    "quantity": 100000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs5",
                    "quantity": 150000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: AFK EXPEXP",
                    "quantity": 300
                },
                {
                    "repository": "PostOfficeRepo",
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
                    "repository": "RecipeRepo",
                    "key": "CatchingNet10",
                    "quantity": 250000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB9",
                    "quantity": 900000
                },
                {
                    "repository": "BubbleRepo",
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
                    "repository": "RecipeRepo",
                    "key": "BulletB",
                    "quantity": 2
                },
                {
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
                    "repository": "RecipeRepo",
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
                    "repository": "RecipeRepo",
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
                    "repository": "RecipeRepo",
                    "key": "CatchingNet13",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(33, <ItemUsesModel>{
            "item": "CatchingNet3",
            "displayName": "Reinforced Net",
            "uses": [
                {
                    "repository": "RecipeRepo",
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
                    "repository": "RecipeRepo",
                    "key": "CatchingNet5",
                    "quantity": 1
                },
                {
                    "repository": "PostOfficeRepo",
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
                    "repository": "RecipeRepo",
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
                    "repository": "RecipeRepo",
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
                    "repository": "RecipeRepo",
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
                    "repository": "RecipeRepo",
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
                    "repository": "RecipeRepo",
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
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant25",
                    "quantity": 30
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats68",
                    "quantity": 25
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts6",
                    "quantity": 18
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants9",
                    "quantity": 10
                },
                {
                    "repository": "RecipeRepo",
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
                    "repository": "RecipeRepo",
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
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools2",
                    "quantity": 8
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBag1",
                    "quantity": 50
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching2",
                    "quantity": 20
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBag8",
                    "quantity": 10
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats17",
                    "quantity": 20
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts11",
                    "quantity": 25
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats20",
                    "quantity": 80
                },
                {
                    "repository": "RecipeRepo",
                    "key": "Peanut",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes16",
                    "quantity": 1500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes26",
                    "quantity": 300000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: ROID RAGIN",
                    "quantity": 1
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: COPPER CORONA",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Simple Shippin",
                    "quantity": 150
                },
                {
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
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants2",
                    "quantity": 10
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes1",
                    "quantity": 30
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands2",
                    "quantity": 30
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings2",
                    "quantity": 100
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant34",
                    "quantity": 25
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod2",
                    "quantity": 200
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: BARIUM MIXTURE",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Simple Shippin",
                    "quantity": 50
                },
                {
                    "repository": "NpcRepo",
                    "key": "Glumlee: Learning to Smelt",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(44, <ItemUsesModel>{
            "item": "CraftMat1",
            "displayName": "Thread",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts1",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes9",
                    "quantity": 10
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM2",
                    "quantity": 50
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats3",
                    "quantity": 40
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant10",
                    "quantity": 300
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts24",
                    "quantity": 150
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: LOTTO SKILLS",
                    "quantity": 1
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: SPOOL SPRITE",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Simple Shippin",
                    "quantity": 100
                },
                {
                    "repository": "NpcRepo",
                    "key": "Krunk: King of the Cavern",
                    "quantity": 600
                },
                {
                    "repository": "NpcRepo",
                    "key": "Omar Da Ogar: Helping Omar",
                    "quantity": 20000
                }
            ]
        }),
        new ItemUsesBase(45, <ItemUsesModel>{
            "item": "CraftMat11",
            "displayName": "Purple Screw",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants24",
                    "quantity": 60000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: DOLLAR OF AGILITY",
                    "quantity": 250
                }
            ]
        }),
        new ItemUsesBase(46, <ItemUsesModel>{
            "item": "CraftMat12",
            "displayName": "Thingymabob",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching6",
                    "quantity": 50000
                }
            ]
        }),
        new ItemUsesBase(47, <ItemUsesModel>{
            "item": "CraftMat13",
            "displayName": "Tangled Cords",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: DREAM OF IRONFISH",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(48, <ItemUsesModel>{
            "item": "CraftMat14",
            "displayName": "PVC Pipe",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: SHIMMERON",
                    "quantity": 300
                }
            ]
        }),
        new ItemUsesBase(49, <ItemUsesModel>{
            "item": "CraftMat2",
            "displayName": "Crimson String",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(50, <ItemUsesModel>{
            "item": "CraftMat3",
            "displayName": "Cue Tape",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching1",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching3",
                    "quantity": 5000
                }
            ]
        }),
        new ItemUsesBase(51, <ItemUsesModel>{
            "item": "CraftMat5",
            "displayName": "Trusty Nails",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching2",
                    "quantity": 20
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts11",
                    "quantity": 120
                },
                {
                    "repository": "RecipeRepo",
                    "key": "TestObj7",
                    "quantity": 125
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes15",
                    "quantity": 500
                },
                {
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: HOCUS CHOPPUS",
                    "quantity": 5
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: THUMB POW",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Simple Shippin",
                    "quantity": 40
                },
                {
                    "repository": "NpcRepo",
                    "key": "Krunk: King of the Cavern",
                    "quantity": 300
                },
                {
                    "repository": "NpcRepo",
                    "key": "Tiki Chief: Brochure Building",
                    "quantity": 25
                },
                {
                    "repository": "NpcRepo",
                    "key": "Cowbo Jones: A Hat in Crime",
                    "quantity": 750
                }
            ]
        }),
        new ItemUsesBase(52, <ItemUsesModel>{
            "item": "CraftMat6",
            "displayName": "Boring Brick",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants3",
                    "quantity": 50
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: REELY SMART",
                    "quantity": 20
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Simple Shippin",
                    "quantity": 25
                }
            ]
        }),
        new ItemUsesBase(53, <ItemUsesModel>{
            "item": "CraftMat7",
            "displayName": "Chain Link",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs2",
                    "quantity": 100
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants17",
                    "quantity": 300
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands5",
                    "quantity": 1000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM4",
                    "quantity": 1700
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet4",
                    "quantity": 5000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: NOODUBBLE",
                    "quantity": 20
                }
            ]
        }),
        new ItemUsesBase(54, <ItemUsesModel>{
            "item": "CraftMat8",
            "displayName": "Pinion Spur",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: BAPPITY BOOPITY",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(55, <ItemUsesModel>{
            "item": "CraftMat9",
            "displayName": "Leather Hide",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod4",
                    "quantity": 1000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword1",
                    "quantity": 2500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts22",
                    "quantity": 1500
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: DA DAILY DRIP",
                    "quantity": 125
                },
                {
                    "repository": "NpcRepo",
                    "key": "Cowbo Jones: A Hat in Crime",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(56, <ItemUsesModel>{
            "item": "Critter1",
            "displayName": "Froge",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr1",
                    "quantity": 200
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats53",
                    "quantity": 5000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: BRITTLEY SPEARS",
                    "quantity": 10
                },
                {
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Frogecoin to the MOON!",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(57, <ItemUsesModel>{
            "item": "Critter10",
            "displayName": "Blobfish",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats71",
                    "quantity": 600000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet7",
                    "quantity": 100000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr7",
                    "quantity": 100000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr8",
                    "quantity": 900000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: PETTING THE RIFT",
                    "quantity": 100
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: BLOAT DRAFT",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(58, <ItemUsesModel>{
            "item": "Critter10A",
            "displayName": "Voodofish",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows10",
                    "quantity": 10
                },
                {
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet8",
                    "quantity": 100
                },
                {
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet11",
                    "quantity": 1000
                },
                {
                    "repository": "JewelRepo",
                    "key": "Black Diamond Ulthurite",
                    "quantity": 10000
                }
            ]
        }),
        new ItemUsesBase(59, <ItemUsesModel>{
            "item": "Critter11",
            "displayName": "Tuttle",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr11",
                    "quantity": 1500000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: TURTLE TISANE",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(60, <ItemUsesModel>{
            "item": "Critter11A",
            "displayName": "Tottoise",
            "uses": [
                {
                    "repository": "JewelRepo",
                    "key": "Pure Opal Rhombol",
                    "quantity": 5000
                }
            ]
        }),
        new ItemUsesBase(61, <ItemUsesModel>{
            "item": "Critter1A",
            "displayName": "Poison Froge",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet2",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes5",
                    "quantity": 3
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: POISON TINCTURE",
                    "quantity": undefined
                },
                {
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Frogecoin to the MOON!",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(62, <ItemUsesModel>{
            "item": "Critter2",
            "displayName": "Crabbo",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr3",
                    "quantity": 1000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FoodTrapping1",
                    "quantity": 100
                },
                {
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: CALL ME POPE",
                    "quantity": 25
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: CRAB JUICE",
                    "quantity": undefined
                },
                {
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Yet another Cartoon Reference",
                    "quantity": 250
                }
            ]
        }),
        new ItemUsesBase(63, <ItemUsesModel>{
            "item": "Critter2A",
            "displayName": "Mutant Crabbo",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet3",
                    "quantity": 2
                },
                {
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet10",
                    "quantity": 25000
                },
                {
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Yet another Cartoon Reference",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(64, <ItemUsesModel>{
            "item": "Critter3",
            "displayName": "Scorpie",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: BIG GAME HUNTER",
                    "quantity": 40
                },
                {
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Small Stingers, Big Owie",
                    "quantity": 500
                }
            ]
        }),
        new ItemUsesBase(65, <ItemUsesModel>{
            "item": "Critter3A",
            "displayName": "Crescent Scorpie",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi5",
                    "quantity": 4
                },
                {
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Small Stingers, Big Owie",
                    "quantity": 2
                },
                {
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: To Trap or not to Trap",
                    "quantity": 500
                },
                {
                    "repository": "NpcRepo",
                    "key": "Blobbo: Glitter Critter",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(66, <ItemUsesModel>{
            "item": "Critter4",
            "displayName": "Mousey",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr4",
                    "quantity": 15000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: BUFF BOI TALENT",
                    "quantity": 50
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: BUBONIC BURP",
                    "quantity": undefined
                },
                {
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: The Mouse n the Molerat",
                    "quantity": 1000
                }
            ]
        }),
        new ItemUsesBase(67, <ItemUsesModel>{
            "item": "Critter4A",
            "displayName": "Nakeo Moleo",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet4",
                    "quantity": 5
                },
                {
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: The Mouse n the Molerat",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(68, <ItemUsesModel>{
            "item": "Critter5",
            "displayName": "Owlio",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr10",
                    "quantity": 5555555
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: GREEN BARGAIN",
                    "quantity": 200
                },
                {
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Happy Tree Friend",
                    "quantity": 1500
                }
            ]
        }),
        new ItemUsesBase(69, <ItemUsesModel>{
            "item": "Critter5A",
            "displayName": "Minervowl",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching5",
                    "quantity": 50
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod7",
                    "quantity": 3
                },
                {
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet9",
                    "quantity": 1000
                },
                {
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Happy Tree Friend",
                    "quantity": 3
                }
            ]
        }),
        new ItemUsesBase(70, <ItemUsesModel>{
            "item": "Critter6",
            "displayName": "Pingy",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr5",
                    "quantity": 30000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: YELLOW BARGAIN",
                    "quantity": 250
                },
                {
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Noot Noot!",
                    "quantity": 2500
                }
            ]
        }),
        new ItemUsesBase(71, <ItemUsesModel>{
            "item": "Critter6A",
            "displayName": "Eternal Lord of The Undying Ember",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword3",
                    "quantity": 15
                },
                {
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet5",
                    "quantity": 6
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs4",
                    "quantity": 10
                },
                {
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Noot Noot!",
                    "quantity": 4
                },
                {
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: To Trap or not to Trap",
                    "quantity": 250
                },
                {
                    "repository": "NpcRepo",
                    "key": "Blobbo: Glitter Critter",
                    "quantity": 60
                }
            ]
        }),
        new ItemUsesBase(72, <ItemUsesModel>{
            "item": "Critter7",
            "displayName": "Bunny",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands8",
                    "quantity": 50000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: BUNNY BREW",
                    "quantity": undefined
                },
                {
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Bunny you Should Say That!",
                    "quantity": 4000
                }
            ]
        }),
        new ItemUsesBase(73, <ItemUsesModel>{
            "item": "Critter7A",
            "displayName": "Purbunni",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Bunny you Should Say That!",
                    "quantity": 6
                }
            ]
        }),
        new ItemUsesBase(74, <ItemUsesModel>{
            "item": "Critter8",
            "displayName": "Dung Beat",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: PREMIGREEN",
                    "quantity": 150
                },
                {
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Rollin' Thunder!",
                    "quantity": 8000
                }
            ]
        }),
        new ItemUsesBase(75, <ItemUsesModel>{
            "item": "Critter8A",
            "displayName": "Jade Scarab",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeI2",
                    "quantity": 4
                },
                {
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet6",
                    "quantity": 10
                },
                {
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Rollin' Thunder!",
                    "quantity": 10
                },
                {
                    "repository": "NpcRepo",
                    "key": "Blobbo: Glitter Critter",
                    "quantity": 30
                }
            ]
        }),
        new ItemUsesBase(76, <ItemUsesModel>{
            "item": "Critter9",
            "displayName": "Honker",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats66",
                    "quantity": 1000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr6",
                    "quantity": 100000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr9",
                    "quantity": 1500000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: GOOSEY GLUG",
                    "quantity": undefined
                },
                {
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Untitled Quest",
                    "quantity": 65000
                },
                {
                    "repository": "NpcRepo",
                    "key": "Blobbo: A Honker Took mah Baby!",
                    "quantity": 10000
                }
            ]
        }),
        new ItemUsesBase(77, <ItemUsesModel>{
            "item": "Critter9A",
            "displayName": "Diamond Duck",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats66",
                    "quantity": 1
                },
                {
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Untitled Quest",
                    "quantity": 1
                },
                {
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: To Trap or not to Trap",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(78, <ItemUsesModel>{
            "item": "Crystal1",
            "displayName": "Desert Topaz",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Builder Bird: Restoring Power to the Portal",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(79, <ItemUsesModel>{
            "item": "Crystal2",
            "displayName": "Glacier Quartz",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Constructor Crow: Restoring Power to another Portal",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(80, <ItemUsesModel>{
            "item": "Crystal3",
            "displayName": "Galaxial Amethyst",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Carpenter Cardinal: Restoring Power, once again, to a Portal",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(81, <ItemUsesModel>{
            "item": "Crystal5",
            "displayName": "Spirit Diamond",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings35",
                    "quantity": 25
                }
            ]
        }),
        new ItemUsesBase(82, <ItemUsesModel>{
            "item": "Cutter",
            "displayName": "Bolt Cutters",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeG3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(83, <ItemUsesModel>{
            "item": "DNAgun0",
            "displayName": "Sappy DNA Splicer",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "DNAgun1",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(84, <ItemUsesModel>{
            "item": "DNAgun1",
            "displayName": "Bolstered DNA Splicer",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "DNAgun2",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(85, <ItemUsesModel>{
            "item": "DNAgun2",
            "displayName": "Double Barreled DNA Splicer",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "DNAgun3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(86, <ItemUsesModel>{
            "item": "Dementia",
            "displayName": "Dementia Ore",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBag5",
                    "quantity": 15000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: LAAARRRRYYYY",
                    "quantity": 50
                }
            ]
        }),
        new ItemUsesBase(87, <ItemUsesModel>{
            "item": "DementiaBar",
            "displayName": "Dementia Bar",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats53",
                    "quantity": 300
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts15",
                    "quantity": 350
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants6",
                    "quantity": 400
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes5",
                    "quantity": 500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools7",
                    "quantity": 275
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod6",
                    "quantity": 300
                }
            ]
        }),
        new ItemUsesBase(88, <ItemUsesModel>{
            "item": "DesertA1",
            "displayName": "Pocket Sand",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts13",
                    "quantity": 1500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "InvBag103",
                    "quantity": 777
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: SWIFT STEPPIN",
                    "quantity": 1
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(89, <ItemUsesModel>{
            "item": "DesertA1b",
            "displayName": "Glass Shard",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant16",
                    "quantity": 4
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM4",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "TestObj13",
                    "quantity": 2
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats41",
                    "quantity": 2
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats26",
                    "quantity": 2
                },
                {
                    "repository": "JewelRepo",
                    "key": "Pyrite Rhinestone",
                    "quantity": 50
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Down Undelivery",
                    "quantity": 1
                },
                {
                    "repository": "NpcRepo",
                    "key": "Giftmas Blobulyte: You Shouldn't Have! No, really.",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(90, <ItemUsesModel>{
            "item": "DesertA2",
            "displayName": "Megalodon Tooth",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools5",
                    "quantity": 2500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "Quest13",
                    "quantity": 400
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts5",
                    "quantity": 2000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: MIMICRAUGHT",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 95
                },
                {
                    "repository": "NpcRepo",
                    "key": "Snake Jar: Lookin' Like a Snack",
                    "quantity": 4200
                }
            ]
        }),
        new ItemUsesBase(91, <ItemUsesModel>{
            "item": "DesertA3",
            "displayName": "Crabby Cakey",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet2",
                    "quantity": 2000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: LEVEL UP GIFT",
                    "quantity": 10
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 150
                },
                {
                    "repository": "NpcRepo",
                    "key": "Speccius: More like 'Sleepius' lmao",
                    "quantity": 50
                }
            ]
        }),
        new ItemUsesBase(92, <ItemUsesModel>{
            "item": "DesertA3b",
            "displayName": "Nuget Cake",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword1",
                    "quantity": 3
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF4",
                    "quantity": 4
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats64",
                    "quantity": 5
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts40",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts5",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts23",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts22",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes21",
                    "quantity": 3
                },
                {
                    "repository": "JewelRepo",
                    "key": "Pyrite Rhombol",
                    "quantity": 50
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Down Undelivery",
                    "quantity": 1
                },
                {
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: Don't Desert the Dessert",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(93, <ItemUsesModel>{
            "item": "DesertB1",
            "displayName": "Coconotnotto",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes14",
                    "quantity": 1000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: QUICK SLAP",
                    "quantity": 90
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 100
                },
                {
                    "repository": "NpcRepo",
                    "key": "Centurion: Which one of yous is the Mafia?",
                    "quantity": 2500
                }
            ]
        }),
        new ItemUsesBase(94, <ItemUsesModel>{
            "item": "DesertB2",
            "displayName": "Furled Flag",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: BIG MEATY CLAWS",
                    "quantity": 200
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(95, <ItemUsesModel>{
            "item": "DesertB3",
            "displayName": "Pincer Arm",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools6",
                    "quantity": 10500
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 80
                }
            ]
        }),
        new ItemUsesBase(96, <ItemUsesModel>{
            "item": "DesertB4",
            "displayName": "Potato Remains",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts14",
                    "quantity": 5000
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 80
                }
            ]
        }),
        new ItemUsesBase(97, <ItemUsesModel>{
            "item": "DesertC1",
            "displayName": "High Steaks",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs3",
                    "quantity": 1500
                },
                {
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: BREWSTACHIO",
                    "quantity": 150
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 80
                },
                {
                    "repository": "NpcRepo",
                    "key": "Wellington: Findin' Fingerprints",
                    "quantity": 2500
                }
            ]
        }),
        new ItemUsesBase(98, <ItemUsesModel>{
            "item": "DesertC2",
            "displayName": "Wakka Cherry",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings38",
                    "quantity": 1500
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 80
                },
                {
                    "repository": "NpcRepo",
                    "key": "Wellington: Findin' Fingerprints",
                    "quantity": 2500
                }
            ]
        }),
        new ItemUsesBase(99, <ItemUsesModel>{
            "item": "DesertC2b",
            "displayName": "Ghost",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "Quest36",
                    "quantity": 5
                },
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeD3",
                    "quantity": 100
                },
                {
                    "repository": "RecipeRepo",
                    "key": "DNAgun1",
                    "quantity": 100
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FoodG13",
                    "quantity": 10
                },
                {
                    "repository": "JewelRepo",
                    "key": "Pyrite Pyramite",
                    "quantity": 50
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Down Undelivery",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(100, <ItemUsesModel>{
            "item": "DesertC3",
            "displayName": "Singlecle",
            "uses": [
                {
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 80
                },
                {
                    "repository": "NpcRepo",
                    "key": "Wellington: Findin' Fingerprints",
                    "quantity": 2500
                }
            ]
        }),
        new ItemUsesBase(101, <ItemUsesModel>{
            "item": "DesertC4",
            "displayName": "Shrapshell",
            "uses": [
                {
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 80
                },
                {
                    "repository": "NpcRepo",
                    "key": "Djonnut: Genie Dieting",
                    "quantity": 10
                },
                {
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Pelt for the Pelt God",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(102, <ItemUsesModel>{
            "item": "DreadloBar",
            "displayName": "Dreadlo Bar",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats77",
                    "quantity": 2500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts35",
                    "quantity": 1200
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants26",
                    "quantity": 1600
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes35",
                    "quantity": 2000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools9",
                    "quantity": 600
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs6",
                    "quantity": 8500
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: DREADNOG",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(103, <ItemUsesModel>{
            "item": "EfauntDrop1",
            "displayName": "Ripped Tunic",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats52",
                    "quantity": 20
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts26",
                    "quantity": 10
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants20",
                    "quantity": 7
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes21",
                    "quantity": 5
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings16",
                    "quantity": 15
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(104, <ItemUsesModel>{
            "item": "EfauntDrop2",
            "displayName": "Ribbed Tunic",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings16",
                    "quantity": 4
                }
            ]
        }),
        new ItemUsesBase(105, <ItemUsesModel>{
            "item": "EmpPart",
            "displayName": "Emperor Ribbon",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs7",
                    "quantity": 50
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats119",
                    "quantity": 40
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts39",
                    "quantity": 25
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants31",
                    "quantity": 20
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes40",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(106, <ItemUsesModel>{
            "item": "EquipmentBows1",
            "displayName": "Wooden Bow",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(107, <ItemUsesModel>{
            "item": "EquipmentBows10",
            "displayName": "Diabolical Continuit",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows11",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(108, <ItemUsesModel>{
            "item": "EquipmentBows11",
            "displayName": "Sediment Core Grunkler",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows12",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(109, <ItemUsesModel>{
            "item": "EquipmentBows12",
            "displayName": "Spine Tingler Sniper",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows13",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(110, <ItemUsesModel>{
            "item": "EquipmentBows13",
            "displayName": "Pristine Longbow",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows14",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(111, <ItemUsesModel>{
            "item": "EquipmentBows14",
            "displayName": "Doublestring Godshooter",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows15",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(112, <ItemUsesModel>{
            "item": "EquipmentBows3",
            "displayName": "Birch Longbow",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows5",
                    "quantity": 1
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                },
                {
                    "repository": "NpcRepo",
                    "key": "Desert Davey: U Cool?",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(113, <ItemUsesModel>{
            "item": "EquipmentBows4",
            "displayName": "Carrot Launcher",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeG3",
                    "quantity": 1
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(114, <ItemUsesModel>{
            "item": "EquipmentBows5",
            "displayName": "Spiked Menace",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows6",
                    "quantity": 1
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(115, <ItemUsesModel>{
            "item": "EquipmentBows6",
            "displayName": "Pharaoh Bow",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings16",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows7",
                    "quantity": 1
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(116, <ItemUsesModel>{
            "item": "EquipmentBows7",
            "displayName": "Blizzard Bow",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows8",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(117, <ItemUsesModel>{
            "item": "EquipmentBows8",
            "displayName": "Blackhole Bow",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(118, <ItemUsesModel>{
            "item": "EquipmentBows9",
            "displayName": "Shardsure Leif",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(119, <ItemUsesModel>{
            "item": "EquipmentHats1",
            "displayName": "Farmer Brim",
            "uses": [
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(120, <ItemUsesModel>{
            "item": "EquipmentHats105",
            "displayName": "Marbiglass Headdress",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats106",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(121, <ItemUsesModel>{
            "item": "EquipmentHats106",
            "displayName": "Crown of the Gods",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats119",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(122, <ItemUsesModel>{
            "item": "EquipmentHats119",
            "displayName": "Emperor Kabuto",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats123",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(123, <ItemUsesModel>{
            "item": "EquipmentHats15",
            "displayName": "Leather Cap",
            "uses": [
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(124, <ItemUsesModel>{
            "item": "EquipmentHats16",
            "displayName": "Top Hat",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats26",
                    "quantity": 1
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(125, <ItemUsesModel>{
            "item": "EquipmentHats17",
            "displayName": "Copper Helmet",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats20",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats3",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats16",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats21",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats28",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(126, <ItemUsesModel>{
            "item": "EquipmentHats18",
            "displayName": "Iron Helmet",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats19",
                    "quantity": 1
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                },
                {
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: Early Evening Eating Endeavor",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(127, <ItemUsesModel>{
            "item": "EquipmentHats20",
            "displayName": "Militia Helm",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "TestObj13",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(128, <ItemUsesModel>{
            "item": "EquipmentHats22",
            "displayName": "Amarok Helmet",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeG2",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(129, <ItemUsesModel>{
            "item": "EquipmentHats25",
            "displayName": "Bored Beanie",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats107",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(130, <ItemUsesModel>{
            "item": "EquipmentHats28",
            "displayName": "Gold Helmet",
            "uses": [
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(131, <ItemUsesModel>{
            "item": "EquipmentHats3",
            "displayName": "Thief Hood",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats41",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(132, <ItemUsesModel>{
            "item": "EquipmentHats39",
            "displayName": "Grandma Disguise",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats61",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(133, <ItemUsesModel>{
            "item": "EquipmentHats5",
            "displayName": "White Headband",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Mutton: Beatboxing Starterpack",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(134, <ItemUsesModel>{
            "item": "EquipmentHats52",
            "displayName": "Efaunt Helmet",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeD3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(135, <ItemUsesModel>{
            "item": "EquipmentHats53",
            "displayName": "Dementia Helmet",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats54",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(136, <ItemUsesModel>{
            "item": "EquipmentHats54",
            "displayName": "Void Imperium Helmet",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats61",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats58",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats59",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats60",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats68",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats70",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(137, <ItemUsesModel>{
            "item": "EquipmentHats6",
            "displayName": "Green Headband",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "InvBag102",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(138, <ItemUsesModel>{
            "item": "EquipmentHats68",
            "displayName": "Chizoar Helmet",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeI3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(139, <ItemUsesModel>{
            "item": "EquipmentHats70",
            "displayName": "Lustre Veil",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats71",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(140, <ItemUsesModel>{
            "item": "EquipmentHats74",
            "displayName": "Thin Veil of The Troll",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats77",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(141, <ItemUsesModel>{
            "item": "EquipmentHats77",
            "displayName": "Magma Core Headdress",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats83",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(142, <ItemUsesModel>{
            "item": "EquipmentHats8",
            "displayName": "Purple Tupacband",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Hamish: Should We Tell Him?",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(143, <ItemUsesModel>{
            "item": "EquipmentHats83",
            "displayName": "Skulled Helmet of the Divine",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats105",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(144, <ItemUsesModel>{
            "item": "EquipmentHats9",
            "displayName": "Yellow Headband",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Bandit Bob: Bob's Brand New Bandana",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(145, <ItemUsesModel>{
            "item": "EquipmentKeychain24",
            "displayName": "BobGoldPickle Chain",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings29",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(146, <ItemUsesModel>{
            "item": "EquipmentKeychain29",
            "displayName": "Spiritlord Horn Chain",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant35",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant35",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(147, <ItemUsesModel>{
            "item": "EquipmentPants1",
            "displayName": "Torn Jeans",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants15",
                    "quantity": 3
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants18",
                    "quantity": 3
                }
            ]
        }),
        new ItemUsesBase(148, <ItemUsesModel>{
            "item": "EquipmentPants10",
            "displayName": "Give Up On Life Pants",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Mutton: Beatboxing Starterpack",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(149, <ItemUsesModel>{
            "item": "EquipmentPants15",
            "displayName": "Bleached Designer Wode Patch Pants",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants22",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(150, <ItemUsesModel>{
            "item": "EquipmentPants18",
            "displayName": "Dirty Coal Miner Baggy Soot Pants",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants23",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(151, <ItemUsesModel>{
            "item": "EquipmentPants19",
            "displayName": "Trimmed Rune Platelegs",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats52",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings27",
                    "quantity": 1
                },
                {
                    "repository": "JewelRepo",
                    "key": "Pyrite Navette",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(152, <ItemUsesModel>{
            "item": "EquipmentPants2",
            "displayName": "Copper Platelegs",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants4",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(153, <ItemUsesModel>{
            "item": "EquipmentPants21",
            "displayName": "Void Imperium Shardshins",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants9",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants24",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(154, <ItemUsesModel>{
            "item": "EquipmentPants24",
            "displayName": "Lustre Scales",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants25",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(155, <ItemUsesModel>{
            "item": "EquipmentPants26",
            "displayName": "Magma Core Battleskirt",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants27",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(156, <ItemUsesModel>{
            "item": "EquipmentPants27",
            "displayName": "Spiked Leggings of the Divine",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants29",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(157, <ItemUsesModel>{
            "item": "EquipmentPants29",
            "displayName": "Marbiglass Legplates",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants30",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(158, <ItemUsesModel>{
            "item": "EquipmentPants3",
            "displayName": "Iron Platelegs",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants5",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(159, <ItemUsesModel>{
            "item": "EquipmentPants30",
            "displayName": "Tatters of the Gods",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants31",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(160, <ItemUsesModel>{
            "item": "EquipmentPants31",
            "displayName": "Emperor Zubon",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants32",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(161, <ItemUsesModel>{
            "item": "EquipmentPants5",
            "displayName": "Platinum Shins",
            "uses": [
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(162, <ItemUsesModel>{
            "item": "EquipmentPants6",
            "displayName": "Dementia Shins",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants21",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(163, <ItemUsesModel>{
            "item": "EquipmentPants8",
            "displayName": "Twisted Scales",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants26",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(164, <ItemUsesModel>{
            "item": "EquipmentPendant10",
            "displayName": "Sleek Shank",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant16",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(165, <ItemUsesModel>{
            "item": "EquipmentPendant14",
            "displayName": "Fuscismatia",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeD3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(166, <ItemUsesModel>{
            "item": "EquipmentPendant16",
            "displayName": "Strung Bludgeon",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant26",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(167, <ItemUsesModel>{
            "item": "EquipmentPendant19",
            "displayName": "Cedar Pendant",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant34",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(168, <ItemUsesModel>{
            "item": "EquipmentPendant20",
            "displayName": "Fishhead Pendant",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant27",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(169, <ItemUsesModel>{
            "item": "EquipmentPendant23",
            "displayName": "Persephones Bouquet",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant35",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant35",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(170, <ItemUsesModel>{
            "item": "EquipmentPendant24",
            "displayName": "Chizoars Blankie",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant25",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(171, <ItemUsesModel>{
            "item": "EquipmentPendant25",
            "displayName": "Chizoars Caustic Scarf",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant30",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(172, <ItemUsesModel>{
            "item": "EquipmentPendant29",
            "displayName": "Strung Tooth of the Divine",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant30",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(173, <ItemUsesModel>{
            "item": "EquipmentPunching10",
            "displayName": "Pentastud Slapper",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching11",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(174, <ItemUsesModel>{
            "item": "EquipmentPunching11",
            "displayName": "Mittens of the Gods",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching12",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(175, <ItemUsesModel>{
            "item": "EquipmentPunching2",
            "displayName": "The Stingers",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching3",
                    "quantity": 3
                }
            ]
        }),
        new ItemUsesBase(176, <ItemUsesModel>{
            "item": "EquipmentPunching3",
            "displayName": "Bandage Wraps",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings16",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching4",
                    "quantity": 2
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(177, <ItemUsesModel>{
            "item": "EquipmentPunching4",
            "displayName": "Uninflated Glove",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts31",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(178, <ItemUsesModel>{
            "item": "EquipmentPunching5",
            "displayName": "Eclectic Ordeal",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching6",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(179, <ItemUsesModel>{
            "item": "EquipmentPunching6",
            "displayName": "Knuckle Sabers",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching7",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(180, <ItemUsesModel>{
            "item": "EquipmentPunching7",
            "displayName": "Diabolical Gauntlet",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching8",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(181, <ItemUsesModel>{
            "item": "EquipmentPunching8",
            "displayName": "Molten Core Knucklers",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(182, <ItemUsesModel>{
            "item": "EquipmentPunching9",
            "displayName": "Crackled Skull Destroyer",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(183, <ItemUsesModel>{
            "item": "EquipmentRings11",
            "displayName": "Defenders Dignity",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings27",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(184, <ItemUsesModel>{
            "item": "EquipmentRings13",
            "displayName": "Silver Stopwatch",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings28",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings29",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(185, <ItemUsesModel>{
            "item": "EquipmentRings18",
            "displayName": "The Emperor's Opal",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings36",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings36",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(186, <ItemUsesModel>{
            "item": "EquipmentRings19",
            "displayName": "Bejeweled Ring",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings38",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(187, <ItemUsesModel>{
            "item": "EquipmentRings2",
            "displayName": "Copper Band",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings14",
                    "quantity": 1
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(188, <ItemUsesModel>{
            "item": "EquipmentRings20",
            "displayName": "Rex Ring",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings26",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(189, <ItemUsesModel>{
            "item": "EquipmentRings23",
            "displayName": "Neutron Ice Ring",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeI3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(190, <ItemUsesModel>{
            "item": "EquipmentRings24",
            "displayName": "Lab Ring",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings30",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(191, <ItemUsesModel>{
            "item": "EquipmentRings25",
            "displayName": "Chef Ring",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings30",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(192, <ItemUsesModel>{
            "item": "EquipmentRings28",
            "displayName": "Midnight Stopwatch",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings35",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(193, <ItemUsesModel>{
            "item": "EquipmentRings29",
            "displayName": "Dawn Stopwatch",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings35",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(194, <ItemUsesModel>{
            "item": "EquipmentRings3",
            "displayName": "Steel Band",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings14",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(195, <ItemUsesModel>{
            "item": "EquipmentShirts1",
            "displayName": "Orange Tee",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts2",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts25",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts24",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts3",
                    "quantity": 5
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts40",
                    "quantity": 1
                },
                {
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: The Hungry Stowaway",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(196, <ItemUsesModel>{
            "item": "EquipmentShirts10",
            "displayName": "Fur Shirt",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts23",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(197, <ItemUsesModel>{
            "item": "EquipmentShirts11",
            "displayName": "Copper Platebody",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts20",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts13",
                    "quantity": 1
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(198, <ItemUsesModel>{
            "item": "EquipmentShirts12",
            "displayName": "Iron Platebody",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts14",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(199, <ItemUsesModel>{
            "item": "EquipmentShirts15",
            "displayName": "Dementia Body",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts27",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(200, <ItemUsesModel>{
            "item": "EquipmentShirts16",
            "displayName": "Spore Tee",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "InvBag102",
                    "quantity": 2
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts24",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(201, <ItemUsesModel>{
            "item": "EquipmentShirts2",
            "displayName": "Blue Tee",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts3",
                    "quantity": 2
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(202, <ItemUsesModel>{
            "item": "EquipmentShirts20",
            "displayName": "Hide Shirt",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts5",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(203, <ItemUsesModel>{
            "item": "EquipmentShirts21",
            "displayName": "Tattered Cloth",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts22",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(204, <ItemUsesModel>{
            "item": "EquipmentShirts24",
            "displayName": "Green Tee",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts3",
                    "quantity": 2
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(205, <ItemUsesModel>{
            "item": "EquipmentShirts25",
            "displayName": "Purple Tee",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts3",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(206, <ItemUsesModel>{
            "item": "EquipmentShirts27",
            "displayName": "Void Imperium Platebody",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts31",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts28",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts29",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts30",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts6",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts32",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(207, <ItemUsesModel>{
            "item": "EquipmentShirts3",
            "displayName": "Black Tee",
            "uses": [
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(208, <ItemUsesModel>{
            "item": "EquipmentShirts32",
            "displayName": "Lustre Chestplate",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts33",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(209, <ItemUsesModel>{
            "item": "EquipmentShirts34",
            "displayName": "Trollish Garb",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts35",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(210, <ItemUsesModel>{
            "item": "EquipmentShirts35",
            "displayName": "Magma Core Wavemaille",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts36",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(211, <ItemUsesModel>{
            "item": "EquipmentShirts36",
            "displayName": "Serrated Chest of the Divine",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts37",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(212, <ItemUsesModel>{
            "item": "EquipmentShirts37",
            "displayName": "Marbiglass Tunic",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts38",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(213, <ItemUsesModel>{
            "item": "EquipmentShirts38",
            "displayName": "Robe of the Gods",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts39",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(214, <ItemUsesModel>{
            "item": "EquipmentShirts39",
            "displayName": "Emperor Sokutai Ho",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts41",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(215, <ItemUsesModel>{
            "item": "EquipmentShoes1",
            "displayName": "Copper Boots",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes15",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes7",
                    "quantity": 1
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(216, <ItemUsesModel>{
            "item": "EquipmentShoes15",
            "displayName": "Iron Boots",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes20",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes3",
                    "quantity": 1
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                },
                {
                    "repository": "NpcRepo",
                    "key": "Sprout: Shoe Shopping with Sprout",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(217, <ItemUsesModel>{
            "item": "EquipmentShoes16",
            "displayName": "Cavern Trekkers",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes26",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(218, <ItemUsesModel>{
            "item": "EquipmentShoes17",
            "displayName": "Logger Heels",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes27",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(219, <ItemUsesModel>{
            "item": "EquipmentShoes18",
            "displayName": "Angler Boots",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes28",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(220, <ItemUsesModel>{
            "item": "EquipmentShoes19",
            "displayName": "Bandito Boots",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes29",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(221, <ItemUsesModel>{
            "item": "EquipmentShoes22",
            "displayName": "Void Imperium Kicks",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes23",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes24",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(222, <ItemUsesModel>{
            "item": "EquipmentShoes24",
            "displayName": "Lustre Shieldshoe",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes26",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes27",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes28",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes29",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes31",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes33",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes25",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(223, <ItemUsesModel>{
            "item": "EquipmentShoes3",
            "displayName": "Gold Boots",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes4",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes16",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes18",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes19",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes17",
                    "quantity": 1
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(224, <ItemUsesModel>{
            "item": "EquipmentShoes30",
            "displayName": "Cooking Clogs",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes31",
                    "quantity": 4
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes34",
                    "quantity": 8
                }
            ]
        }),
        new ItemUsesBase(225, <ItemUsesModel>{
            "item": "EquipmentShoes31",
            "displayName": "Chef Hat Shoes",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes39",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(226, <ItemUsesModel>{
            "item": "EquipmentShoes32",
            "displayName": "Laboratory Scrubs",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes33",
                    "quantity": 4
                }
            ]
        }),
        new ItemUsesBase(227, <ItemUsesModel>{
            "item": "EquipmentShoes33",
            "displayName": "Sheek Scrubs",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes39",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(228, <ItemUsesModel>{
            "item": "EquipmentShoes34",
            "displayName": "Soles of the Troll",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes35",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(229, <ItemUsesModel>{
            "item": "EquipmentShoes35",
            "displayName": "Magma Core Lavarunners",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes36",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(230, <ItemUsesModel>{
            "item": "EquipmentShoes36",
            "displayName": "Devious Slippers of the Divine",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes37",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(231, <ItemUsesModel>{
            "item": "EquipmentShoes37",
            "displayName": "Marbiglass Soles",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes38",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(232, <ItemUsesModel>{
            "item": "EquipmentShoes38",
            "displayName": "Drip of the Gods",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes40",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(233, <ItemUsesModel>{
            "item": "EquipmentShoes4",
            "displayName": "Platinum Boots",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes21",
                    "quantity": 1
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(234, <ItemUsesModel>{
            "item": "EquipmentShoes40",
            "displayName": "Emperor Geta",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes41",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(235, <ItemUsesModel>{
            "item": "EquipmentShoes5",
            "displayName": "Dementia Boots",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes22",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(236, <ItemUsesModel>{
            "item": "EquipmentShoes7",
            "displayName": "Goo Galoshes",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes14",
                    "quantity": 1
                },
                {
                    "repository": "NpcRepo",
                    "key": "Sprout: Shoe Shopping with Sprout",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(237, <ItemUsesModel>{
            "item": "EquipmentShoes9",
            "displayName": "Flip Flops",
            "uses": [
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                },
                {
                    "repository": "NpcRepo",
                    "key": "Sprout: Shoe Shopping with Sprout",
                    "quantity": 2
                },
                {
                    "repository": "NpcRepo",
                    "key": "Mutton: Beatboxing Starterpack",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(238, <ItemUsesModel>{
            "item": "EquipmentStatues1",
            "displayName": "Power Statue",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Krunk: The Scientific Method, According to a Rock",
                    "quantity": 20
                },
                {
                    "repository": "NpcRepo",
                    "key": "Monolith: Onyx Statue Crafting",
                    "quantity": 20000
                },
                {
                    "repository": "NpcRepo",
                    "key": "Zenelith: 1 Million Statues",
                    "quantity": 1000000
                }
            ]
        }),
        new ItemUsesBase(239, <ItemUsesModel>{
            "item": "EquipmentSword1",
            "displayName": "Enforced Slasher",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword2",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(240, <ItemUsesModel>{
            "item": "EquipmentSword2",
            "displayName": "The Ice Breaker",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(241, <ItemUsesModel>{
            "item": "EquipmentSword3",
            "displayName": "Deuscythe",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword4",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(242, <ItemUsesModel>{
            "item": "EquipmentSword4",
            "displayName": "Slimsharp Fin",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword5",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(243, <ItemUsesModel>{
            "item": "EquipmentSword5",
            "displayName": "Diabolical Flesh Ripper",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword6",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(244, <ItemUsesModel>{
            "item": "EquipmentSword6",
            "displayName": "Magma Maul",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword7",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(245, <ItemUsesModel>{
            "item": "EquipmentSword7",
            "displayName": "Skull Lance",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword8",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(246, <ItemUsesModel>{
            "item": "EquipmentSword8",
            "displayName": "Elegant Spear",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(247, <ItemUsesModel>{
            "item": "EquipmentSword9",
            "displayName": "Massive Godbreaker",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(248, <ItemUsesModel>{
            "item": "EquipmentTools11",
            "displayName": "Void Imperium Pik",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools8",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(249, <ItemUsesModel>{
            "item": "EquipmentTools12",
            "displayName": "Starfire Pickaxe",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(250, <ItemUsesModel>{
            "item": "EquipmentTools14",
            "displayName": "Marbiglass Pickaxe",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools15",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(251, <ItemUsesModel>{
            "item": "EquipmentTools15",
            "displayName": "Destroyer of the Mollo Gomme",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools16",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(252, <ItemUsesModel>{
            "item": "EquipmentTools3",
            "displayName": "Iron Pickaxe",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools5",
                    "quantity": 1
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(253, <ItemUsesModel>{
            "item": "EquipmentTools5",
            "displayName": "Gold Pickaxe",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools6",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(254, <ItemUsesModel>{
            "item": "EquipmentTools6",
            "displayName": "Platinum Pickaxe",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools7",
                    "quantity": 1
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(255, <ItemUsesModel>{
            "item": "EquipmentTools7",
            "displayName": "Dementia Pickaxe",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools11",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(256, <ItemUsesModel>{
            "item": "EquipmentTools8",
            "displayName": "Lustre Pickaxe",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools12",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(257, <ItemUsesModel>{
            "item": "EquipmentTools9",
            "displayName": "Dreadlo Pickolo",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools14",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(258, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet1",
            "displayName": "Iron Hatchet",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet2",
                    "quantity": 1
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(259, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet10",
            "displayName": "Annihilator of the Yggdrasil",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet13",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(260, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet12",
            "displayName": "Marbiglass Hatchet",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(261, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet2",
            "displayName": "Golden Axe",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet4",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(262, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet3",
            "displayName": "Copper Chopper",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Hamish: The Hamazing Plot Twist",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(263, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet4",
            "displayName": "Plat Hatchet",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet5",
                    "quantity": 1
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(264, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet5",
            "displayName": "Dementia Dicer",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet7",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(265, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet6",
            "displayName": "Lustre Logger",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet8",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(266, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet7",
            "displayName": "Void Imperium Axe",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet6",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(267, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet8",
            "displayName": "Starfire Hatchet",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(268, <ItemUsesModel>{
            "item": "EquipmentToolsHatchet9",
            "displayName": "Dreadlo Hatchet",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet12",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(269, <ItemUsesModel>{
            "item": "EquipmentWands1",
            "displayName": "Gnarled Wand",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(270, <ItemUsesModel>{
            "item": "EquipmentWands10",
            "displayName": "Cattle Core Soothsayer Staff",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands11",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(271, <ItemUsesModel>{
            "item": "EquipmentWands11",
            "displayName": "Staff of the Undead Plague",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands12",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(272, <ItemUsesModel>{
            "item": "EquipmentWands12",
            "displayName": "Sparky Marble Staff",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands13",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(273, <ItemUsesModel>{
            "item": "EquipmentWands13",
            "displayName": "Magnifique Godcaster",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands14",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(274, <ItemUsesModel>{
            "item": "EquipmentWands2",
            "displayName": "Quarterstaff",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands5",
                    "quantity": 1
                },
                {
                    "repository": "NpcRepo",
                    "key": "Desert Davey: U Cool?",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(275, <ItemUsesModel>{
            "item": "EquipmentWands3",
            "displayName": "Spriggly Storm",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands7",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(276, <ItemUsesModel>{
            "item": "EquipmentWands5",
            "displayName": "Starlight",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands6",
                    "quantity": 1
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(277, <ItemUsesModel>{
            "item": "EquipmentWands6",
            "displayName": "Crows Nest",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(278, <ItemUsesModel>{
            "item": "EquipmentWands7",
            "displayName": "Grey Gatsby",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands8",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(279, <ItemUsesModel>{
            "item": "EquipmentWands8",
            "displayName": "Skullslip Hallow",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(280, <ItemUsesModel>{
            "item": "EquipmentWands9",
            "displayName": "Diabolical Opticule",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(281, <ItemUsesModel>{
            "item": "FillerMaterial",
            "displayName": "Not Yet",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: BUBBLE",
                    "quantity": 50000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: BUBBLE",
                    "quantity": 2500
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: BUBBLE",
                    "quantity": 2500
                },
                {
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: BUBBLE",
                    "quantity": 2500
                },
                {
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: BUBBLE",
                    "quantity": 2500
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: BUBBLE",
                    "quantity": 2500
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: BUBBLE",
                    "quantity": 2500
                }
            ]
        }),
        new ItemUsesBase(282, <ItemUsesModel>{
            "item": "Fish1",
            "displayName": "Goldfish",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants22",
                    "quantity": 500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod2",
                    "quantity": 180
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi1",
                    "quantity": 180
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants4",
                    "quantity": 500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings11",
                    "quantity": 10000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi4",
                    "quantity": 5000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes18",
                    "quantity": 1250
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes28",
                    "quantity": 300000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: LIL BIG DAMAGE",
                    "quantity": 10
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: DROPPIN LOADS",
                    "quantity": 3
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: SEAWATER",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Simple Shippin",
                    "quantity": 120
                },
                {
                    "repository": "NpcRepo",
                    "key": "Scubidew: Don't Step to Me, Bro!",
                    "quantity": 400
                },
                {
                    "repository": "NpcRepo",
                    "key": "Scubidew: A Normal Quest.",
                    "quantity": 1
                },
                {
                    "repository": "NpcRepo",
                    "key": "Whattso: Mopey Dick",
                    "quantity": 20
                }
            ]
        }),
        new ItemUsesBase(283, <ItemUsesModel>{
            "item": "Fish10",
            "displayName": "Shellfish",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts37",
                    "quantity": 2000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi10",
                    "quantity": 2000000
                },
                {
                    "repository": "NpcRepo",
                    "key": "Omar Da Ogar: Helping Omar For the Final Time",
                    "quantity": 1000
                }
            ]
        }),
        new ItemUsesBase(284, <ItemUsesModel>{
            "item": "Fish11",
            "displayName": "Jumbo Shrimp",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod12",
                    "quantity": 5000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi12",
                    "quantity": 50000000
                }
            ]
        }),
        new ItemUsesBase(285, <ItemUsesModel>{
            "item": "Fish12",
            "displayName": "Caulifish",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats106",
                    "quantity": 10000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi11",
                    "quantity": 5000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod13",
                    "quantity": 100000000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: FLAVORGIL",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(286, <ItemUsesModel>{
            "item": "Fish13",
            "displayName": "Equinox Fish",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: SHINYFIN STEW",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(287, <ItemUsesModel>{
            "item": "Fish2",
            "displayName": "Hermit Can",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod3",
                    "quantity": 650
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi2",
                    "quantity": 425
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod4",
                    "quantity": 2500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi3",
                    "quantity": 2000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "Quest13",
                    "quantity": 250
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes18",
                    "quantity": 1000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FoodFish1",
                    "quantity": 5
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: SPLOOSH SPLOOSH",
                    "quantity": 100
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: SLUG SLURP",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Simple Shippin",
                    "quantity": 100
                },
                {
                    "repository": "NpcRepo",
                    "key": "Scubidew: Don't Step to Me, Bro!",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(288, <ItemUsesModel>{
            "item": "Fish3",
            "displayName": "Jellyfish",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats19",
                    "quantity": 2250
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes4",
                    "quantity": 3000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: UNDEVELOPED COSTS",
                    "quantity": 65
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Simple Shippin",
                    "quantity": 70
                },
                {
                    "repository": "NpcRepo",
                    "key": "Scubidew: Don't Step to Me, Bro!",
                    "quantity": 25
                }
            ]
        }),
        new ItemUsesBase(289, <ItemUsesModel>{
            "item": "Fish4",
            "displayName": "Bloach",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows6",
                    "quantity": 1400
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod5",
                    "quantity": 2000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi4",
                    "quantity": 2500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs3",
                    "quantity": 2000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeD2",
                    "quantity": 4000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi6",
                    "quantity": 40000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: SHAQURACY",
                    "quantity": 65
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Simple Shippin",
                    "quantity": 40
                }
            ]
        }),
        new ItemUsesBase(290, <ItemUsesModel>{
            "item": "Fish5",
            "displayName": "Skelefish",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats70",
                    "quantity": 80000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows9",
                    "quantity": 110000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod8",
                    "quantity": 90000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi7",
                    "quantity": 120000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: PENNY OF STRENGTH",
                    "quantity": 200
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 250
                }
            ]
        }),
        new ItemUsesBase(291, <ItemUsesModel>{
            "item": "Fish6",
            "displayName": "Sand Shark",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "InvBag111",
                    "quantity": 10000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: LONG ISLAND TEA",
                    "quantity": undefined
                },
                {
                    "repository": "NpcRepo",
                    "key": "Omar Da Ogar: Helping Omar A 3rd Time",
                    "quantity": 40000
                }
            ]
        }),
        new ItemUsesBase(292, <ItemUsesModel>{
            "item": "Fish7",
            "displayName": "Manta Ray",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes25",
                    "quantity": 500000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod9",
                    "quantity": 40000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi8",
                    "quantity": 100000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: HYPERSWIFT",
                    "quantity": 250
                }
            ]
        }),
        new ItemUsesBase(293, <ItemUsesModel>{
            "item": "Fish8",
            "displayName": "Kraken",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword5",
                    "quantity": 200000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod10",
                    "quantity": 250000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi9",
                    "quantity": 900000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: KRAKENADE",
                    "quantity": undefined
                },
                {
                    "repository": "NpcRepo",
                    "key": "Omar Da Ogar: Helping Omar Some More",
                    "quantity": 250000
                }
            ]
        }),
        new ItemUsesBase(294, <ItemUsesModel>{
            "item": "Fish9",
            "displayName": "Icefish",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod11",
                    "quantity": 2000000
                }
            ]
        }),
        new ItemUsesBase(295, <ItemUsesModel>{
            "item": "FishingRod10",
            "displayName": "Dreadlo Rod",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod11",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(296, <ItemUsesModel>{
            "item": "FishingRod11",
            "displayName": "Marbiglass Rod",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod12",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(297, <ItemUsesModel>{
            "item": "FishingRod12",
            "displayName": "Angler of the Iliunne",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod13",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(298, <ItemUsesModel>{
            "item": "FishingRod3",
            "displayName": "Iron Fishing Rod",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod4",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(299, <ItemUsesModel>{
            "item": "FishingRod4",
            "displayName": "Gold Fishing Rod",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod5",
                    "quantity": 1
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(300, <ItemUsesModel>{
            "item": "FishingRod5",
            "displayName": "Plat Fishing Rod",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod6",
                    "quantity": 1
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(301, <ItemUsesModel>{
            "item": "FishingRod6",
            "displayName": "Dementia Rod for Fishing",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod7",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(302, <ItemUsesModel>{
            "item": "FishingRod7",
            "displayName": "Void Imperium Rod",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod8",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(303, <ItemUsesModel>{
            "item": "FishingRod8",
            "displayName": "Lustre Rod",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(304, <ItemUsesModel>{
            "item": "FishingRod9",
            "displayName": "Starfire Rod",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(305, <ItemUsesModel>{
            "item": "FoodCatch1",
            "displayName": "Buttered Toasted Butter",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF5",
                    "quantity": 1500
                }
            ]
        }),
        new ItemUsesBase(306, <ItemUsesModel>{
            "item": "FoodChoppin1",
            "displayName": "Saucy Logfries",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF3",
                    "quantity": 700
                }
            ]
        }),
        new ItemUsesBase(307, <ItemUsesModel>{
            "item": "FoodFish1",
            "displayName": "Slurpin Herm",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF5",
                    "quantity": 1500
                }
            ]
        }),
        new ItemUsesBase(308, <ItemUsesModel>{
            "item": "FoodG10",
            "displayName": "Golden Hampter Gummy Candy",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching8",
                    "quantity": 1000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF9",
                    "quantity": 50
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FoodG13",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(309, <ItemUsesModel>{
            "item": "FoodG11",
            "displayName": "Golden Nigiri",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF11",
                    "quantity": 30000
                }
            ]
        }),
        new ItemUsesBase(310, <ItemUsesModel>{
            "item": "FoodG12",
            "displayName": "Golden Dumpling",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF10",
                    "quantity": 500
                }
            ]
        }),
        new ItemUsesBase(311, <ItemUsesModel>{
            "item": "FoodG14",
            "displayName": "Golden Saltwater Taffy",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF12",
                    "quantity": 5000
                }
            ]
        }),
        new ItemUsesBase(312, <ItemUsesModel>{
            "item": "FoodG3",
            "displayName": "Golden Meat Pie",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF4",
                    "quantity": 9
                }
            ]
        }),
        new ItemUsesBase(313, <ItemUsesModel>{
            "item": "FoodG4",
            "displayName": "Golden Nomwich",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "FoodG13",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(314, <ItemUsesModel>{
            "item": "FoodG5",
            "displayName": "Golden Ham",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF6",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(315, <ItemUsesModel>{
            "item": "FoodG9",
            "displayName": "Golden Grilled Cheese Nomwich",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF9",
                    "quantity": 50
                }
            ]
        }),
        new ItemUsesBase(316, <ItemUsesModel>{
            "item": "FoodHealth1",
            "displayName": "Nomwich",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBag8",
                    "quantity": 30
                }
            ]
        }),
        new ItemUsesBase(317, <ItemUsesModel>{
            "item": "FoodHealth11",
            "displayName": "Sheepie Dairy",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF7",
                    "quantity": 175000
                }
            ]
        }),
        new ItemUsesBase(318, <ItemUsesModel>{
            "item": "FoodHealth12",
            "displayName": "Spicy Space Ribs",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF8",
                    "quantity": 500000
                }
            ]
        }),
        new ItemUsesBase(319, <ItemUsesModel>{
            "item": "FoodHealth15",
            "displayName": "Grilled Cheese Nomwich",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF9",
                    "quantity": 2500000
                }
            ]
        }),
        new ItemUsesBase(320, <ItemUsesModel>{
            "item": "FoodHealth16",
            "displayName": "Raw Nigiri",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF11",
                    "quantity": 10000000
                }
            ]
        }),
        new ItemUsesBase(321, <ItemUsesModel>{
            "item": "FoodHealth17",
            "displayName": "Dumpling",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF10",
                    "quantity": 2000000
                }
            ]
        }),
        new ItemUsesBase(322, <ItemUsesModel>{
            "item": "FoodHealth19",
            "displayName": "Sugar Cookie",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF12",
                    "quantity": 2000000
                }
            ]
        }),
        new ItemUsesBase(323, <ItemUsesModel>{
            "item": "FoodHealth3",
            "displayName": "Hot Dog",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBag8",
                    "quantity": 20
                },
                {
                    "repository": "RecipeRepo",
                    "key": "Peanut",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(324, <ItemUsesModel>{
            "item": "FoodHealth6",
            "displayName": "Kebab Sticks",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "FoodCatch1",
                    "quantity": 1
                },
                {
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: Early Evening Eating Endeavor",
                    "quantity": 500
                },
                {
                    "repository": "NpcRepo",
                    "key": "Speccius: More like 'Sleepius' lmao",
                    "quantity": 100
                },
                {
                    "repository": "NpcRepo",
                    "key": "Djonnut: Genie Dieting",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(325, <ItemUsesModel>{
            "item": "FoodHealth7",
            "displayName": "Meat Pie",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF3",
                    "quantity": 400
                },
                {
                    "repository": "NpcRepo",
                    "key": "Djonnut: Genie Dieting",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(326, <ItemUsesModel>{
            "item": "FoodHealth9",
            "displayName": "Yeti Ham",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF5",
                    "quantity": 10000
                }
            ]
        }),
        new ItemUsesBase(327, <ItemUsesModel>{
            "item": "FoodMining1",
            "displayName": "Icing Ironbite",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF3",
                    "quantity": 700
                }
            ]
        }),
        new ItemUsesBase(328, <ItemUsesModel>{
            "item": "FoodPotMana1",
            "displayName": "Small Mana Potion",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "FoodMining1",
                    "quantity": 2
                },
                {
                    "repository": "NpcRepo",
                    "key": "Krunk: A Plot to be Perfect",
                    "quantity": 50
                }
            ]
        }),
        new ItemUsesBase(329, <ItemUsesModel>{
            "item": "FoodPotMana3",
            "displayName": "Decent Mana Potion",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Snouts: Mana Plox",
                    "quantity": 250
                }
            ]
        }),
        new ItemUsesBase(330, <ItemUsesModel>{
            "item": "FoodPotOr2",
            "displayName": "Average Strength Potion",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "FoodFish1",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(331, <ItemUsesModel>{
            "item": "FoodPotRe1",
            "displayName": "Small Life Potion",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "FoodChoppin1",
                    "quantity": 3
                },
                {
                    "repository": "NpcRepo",
                    "key": "Snake Jar: Red Stuff Bad!",
                    "quantity": 8500
                }
            ]
        }),
        new ItemUsesBase(332, <ItemUsesModel>{
            "item": "FoodTrapping1",
            "displayName": "Critter Numnums",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF6",
                    "quantity": 30
                }
            ]
        }),
        new ItemUsesBase(333, <ItemUsesModel>{
            "item": "FoodWorship1",
            "displayName": "Soulble Gum",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF6",
                    "quantity": 30
                }
            ]
        }),
        new ItemUsesBase(334, <ItemUsesModel>{
            "item": "Forest1",
            "displayName": "Glublin Ear",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats18",
                    "quantity": 50
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts10",
                    "quantity": 500
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: ANEARFUL",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(335, <ItemUsesModel>{
            "item": "Forest2",
            "displayName": "Plank",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants15",
                    "quantity": 275
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 90
                },
                {
                    "repository": "NpcRepo",
                    "key": "Tiki Chief: Brochure Building",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(336, <ItemUsesModel>{
            "item": "Forest3",
            "displayName": "Bullfrog Horn",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs2",
                    "quantity": 100
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants17",
                    "quantity": 500
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: RAMIFICOCTION",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 90
                }
            ]
        }),
        new ItemUsesBase(337, <ItemUsesModel>{
            "item": "ForestTree",
            "displayName": "Forest Fibres",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats22",
                    "quantity": 2500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "CatchingNet3",
                    "quantity": 800
                },
                {
                    "repository": "RecipeRepo",
                    "key": "TestObj3",
                    "quantity": 1250
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagT3",
                    "quantity": 2000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "Bullet",
                    "quantity": 10
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes17",
                    "quantity": 1000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: ANVILNOMICS",
                    "quantity": 20
                },
                {
                    "repository": "NpcRepo",
                    "key": "Woodsman: Exotic Pranks... I mean Logs!",
                    "quantity": 1
                },
                {
                    "repository": "NpcRepo",
                    "key": "Dazey: Dressing like a Dork",
                    "quantity": 1000
                },
                {
                    "repository": "NpcRepo",
                    "key": "Dazey: Literally Physics",
                    "quantity": 1000
                }
            ]
        }),
        new ItemUsesBase(338, <ItemUsesModel>{
            "item": "GalaxyA1",
            "displayName": "Purple Mush Cap",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts32",
                    "quantity": 100000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings30",
                    "quantity": 100000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: CAPACHINO",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 500
                },
                {
                    "repository": "NpcRepo",
                    "key": "Nebula Neddy: Task Requirement Affirmative",
                    "quantity": 200
                },
                {
                    "repository": "NpcRepo",
                    "key": "Rift Ripper: Entering The Rift...",
                    "quantity": 878
                }
            ]
        }),
        new ItemUsesBase(339, <ItemUsesModel>{
            "item": "GalaxyA2",
            "displayName": "TV Remote",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes24",
                    "quantity": 120000
                },
                {
                    "repository": "NpcRepo",
                    "key": "Nebula Neddy: Task Requirement Affirmative",
                    "quantity": 400
                }
            ]
        }),
        new ItemUsesBase(340, <ItemUsesModel>{
            "item": "GalaxyA2b",
            "displayName": "Lost Batteries",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF7",
                    "quantity": 10
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM8",
                    "quantity": 10
                },
                {
                    "repository": "RecipeRepo",
                    "key": "DNAgun3",
                    "quantity": 200
                },
                {
                    "repository": "JewelRepo",
                    "key": "Emerald Ulthurite",
                    "quantity": 200
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 1
                },
                {
                    "repository": "NpcRepo",
                    "key": "Rift Ripper: Entering The Rift...",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(341, <ItemUsesModel>{
            "item": "GalaxyA3",
            "displayName": "Half Eaten Donut",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: MULTORANGE",
                    "quantity": 250
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: DONUT DRINK",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 500
                },
                {
                    "repository": "NpcRepo",
                    "key": "Nebula Neddy: Task Requirement Affirmative",
                    "quantity": 750
                }
            ]
        }),
        new ItemUsesBase(342, <ItemUsesModel>{
            "item": "GalaxyA4",
            "displayName": "Genie Lamp",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM8",
                    "quantity": 130000
                }
            ]
        }),
        new ItemUsesBase(343, <ItemUsesModel>{
            "item": "GalaxyB1",
            "displayName": "Bottle Cap",
            "uses": [
                {
                    "repository": "PostOfficeRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 1000
                }
            ]
        }),
        new ItemUsesBase(344, <ItemUsesModel>{
            "item": "GalaxyB2",
            "displayName": "Wurm Tail",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Rift Ripper: Entering The Rift...",
                    "quantity": 592
                },
                {
                    "repository": "NpcRepo",
                    "key": "Royal Worm: A Royal Gift",
                    "quantity": 10000000
                }
            ]
        }),
        new ItemUsesBase(345, <ItemUsesModel>{
            "item": "GalaxyB3",
            "displayName": "Tongue Bone",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: CALCIUM CARBONATE",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 300
                }
            ]
        }),
        new ItemUsesBase(346, <ItemUsesModel>{
            "item": "GalaxyB4",
            "displayName": "Crumpled Wrapper",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: CHOCO MILKSHAKE",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 300
                }
            ]
        }),
        new ItemUsesBase(347, <ItemUsesModel>{
            "item": "GalaxyC1",
            "displayName": "Empty Oyster Shell",
            "uses": [
                {
                    "repository": "PostOfficeRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 300
                }
            ]
        }),
        new ItemUsesBase(348, <ItemUsesModel>{
            "item": "GalaxyC1b",
            "displayName": "Pearler Shell",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools12",
                    "quantity": 5
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagMi8",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet8",
                    "quantity": 5
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagT8",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod9",
                    "quantity": 5
                },
                {
                    "repository": "RecipeRepo",
                    "key": "CatchingNet9",
                    "quantity": 5
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF8",
                    "quantity": 5
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM9",
                    "quantity": 5
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts34",
                    "quantity": 5
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FoodG13",
                    "quantity": 1
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: PEARL SELTZER",
                    "quantity": undefined
                },
                {
                    "repository": "JewelRepo",
                    "key": "Black Diamond Rhinestone",
                    "quantity": 300
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(349, <ItemUsesModel>{
            "item": "GalaxyC4",
            "displayName": "Condensed Zap",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM9",
                    "quantity": 500000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants8",
                    "quantity": 333333
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: BITE BUT NOT CHEW",
                    "quantity": 200
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: ELECTROLYTE",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 300
                }
            ]
        }),
        new ItemUsesBase(350, <ItemUsesModel>{
            "item": "Godshard",
            "displayName": "Godshard Ore",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagMi11",
                    "quantity": 5000000
                }
            ]
        }),
        new ItemUsesBase(351, <ItemUsesModel>{
            "item": "GodshardBar",
            "displayName": "Godshard Bar",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats106",
                    "quantity": 50000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts38",
                    "quantity": 40000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants30",
                    "quantity": 30000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes38",
                    "quantity": 30000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching11",
                    "quantity": 1000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword9",
                    "quantity": 150000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows14",
                    "quantity": 150000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands13",
                    "quantity": 150000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools15",
                    "quantity": 10000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet10",
                    "quantity": 30000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod12",
                    "quantity": 30000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "CatchingNet12",
                    "quantity": 40000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet10",
                    "quantity": 50000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull11",
                    "quantity": 50000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs7",
                    "quantity": 100000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: DABAR SPECIAL",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(352, <ItemUsesModel>{
            "item": "Gold",
            "displayName": "Gold Ore",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBag3",
                    "quantity": 2000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "BulletB",
                    "quantity": 15
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts40",
                    "quantity": 2000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: NAME I GUESS",
                    "quantity": 40
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: GOLD GUZZLE",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Simple Shippin",
                    "quantity": 100
                },
                {
                    "repository": "NpcRepo",
                    "key": "Krunk: The Scientific Method, According to a Rock",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(353, <ItemUsesModel>{
            "item": "GoldBar",
            "displayName": "Gold Bar",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "PeanutG",
                    "quantity": 50
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats28",
                    "quantity": 200
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts13",
                    "quantity": 250
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants4",
                    "quantity": 300
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes3",
                    "quantity": 600
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows5",
                    "quantity": 250
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools5",
                    "quantity": 400
                },
                {
                    "repository": "RecipeRepo",
                    "key": "TestObj13",
                    "quantity": 400
                },
                {
                    "repository": "RecipeRepo",
                    "key": "Quest36",
                    "quantity": 80
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Simple Shippin",
                    "quantity": 25
                }
            ]
        }),
        new ItemUsesBase(354, <ItemUsesModel>{
            "item": "GoldricP1",
            "displayName": "Casual Confidante",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Goldric: Only Winners have Portraits",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(355, <ItemUsesModel>{
            "item": "GoldricP2",
            "displayName": "Triumphant Treason",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Goldric: Only Winners have Portraits",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(356, <ItemUsesModel>{
            "item": "GoldricP3",
            "displayName": "Claiming Cashe",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Goldric: Only Winners have Portraits",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(357, <ItemUsesModel>{
            "item": "Grasslands1",
            "displayName": "Spore Cap",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats1",
                    "quantity": 4
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts2",
                    "quantity": 25
                },
                {
                    "repository": "RecipeRepo",
                    "key": "InvBag102",
                    "quantity": 150
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: WARRIORS RULE",
                    "quantity": 3
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: ARCHER OR BUST",
                    "quantity": 3
                },
                {
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: MAGE IS BEST",
                    "quantity": 3
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: MUSHROOM SOUP",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 125
                }
            ]
        }),
        new ItemUsesBase(358, <ItemUsesModel>{
            "item": "Grasslands2",
            "displayName": "Frog Leg",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants1",
                    "quantity": 6
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats15",
                    "quantity": 20
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM2",
                    "quantity": 50
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 120
                },
                {
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: The Most Important Meal of the Day",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(359, <ItemUsesModel>{
            "item": "Grasslands3",
            "displayName": "Bean Slices",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "TestObj1",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows1",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands1",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes9",
                    "quantity": 12
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats17",
                    "quantity": 40
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: DIETER DRINK",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 115
                },
                {
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: The Most Important Meal of the Day",
                    "quantity": 100
                },
                {
                    "repository": "NpcRepo",
                    "key": "Funguy: Mushroom Munchies",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(360, <ItemUsesModel>{
            "item": "Grasslands4",
            "displayName": "Red Spore Cap",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts25",
                    "quantity": 40
                }
            ]
        }),
        new ItemUsesBase(361, <ItemUsesModel>{
            "item": "Hgg",
            "displayName": "Minuteglass",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants20",
                    "quantity": 3
                },
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeD3",
                    "quantity": 13
                }
            ]
        }),
        new ItemUsesBase(362, <ItemUsesModel>{
            "item": "InvBag100",
            "displayName": "Snakeskinventory Bag",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "InvBag103",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(363, <ItemUsesModel>{
            "item": "InvBag105",
            "displayName": "Capitalist Case",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "Quest35",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(364, <ItemUsesModel>{
            "item": "InvBag110",
            "displayName": "Mamooth Hide Bag",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "InvBag109",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(365, <ItemUsesModel>{
            "item": "Iron",
            "displayName": "Iron Ore",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools3",
                    "quantity": 100
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBag2",
                    "quantity": 500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats8",
                    "quantity": 50
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FoodMining1",
                    "quantity": 5
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants18",
                    "quantity": 200
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes16",
                    "quantity": 1200
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: HAMMER HAMMER",
                    "quantity": 5
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Simple Shippin",
                    "quantity": 150
                },
                {
                    "repository": "NpcRepo",
                    "key": "Sprout: Sticks and Stone Something Something Bones...",
                    "quantity": 1500
                },
                {
                    "repository": "NpcRepo",
                    "key": "Krunk: A Plot to be Perfect",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(366, <ItemUsesModel>{
            "item": "IronBar",
            "displayName": "Iron Bar",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats20",
                    "quantity": 15
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats3",
                    "quantity": 15
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats16",
                    "quantity": 15
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats21",
                    "quantity": 150
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats18",
                    "quantity": 20
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts12",
                    "quantity": 25
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants3",
                    "quantity": 10
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs2",
                    "quantity": 100
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes15",
                    "quantity": 125
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings3",
                    "quantity": 600
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts10",
                    "quantity": 500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings26",
                    "quantity": 1000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts18",
                    "quantity": 300
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod3",
                    "quantity": 300
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes14",
                    "quantity": 500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "Quest68",
                    "quantity": 5
                },
                {
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: MOLTO LOGGO",
                    "quantity": 10
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: BARLEY BREW",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Simple Shippin",
                    "quantity": 50
                },
                {
                    "repository": "NpcRepo",
                    "key": "Krunk: The Scientific Method, According to a Rock",
                    "quantity": 100
                },
                {
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: Luncheon with the Inlaws",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(367, <ItemUsesModel>{
            "item": "JobApplication",
            "displayName": "Job Application",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "TP Pete: Fired for BS Reasons!",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(368, <ItemUsesModel>{
            "item": "Jungle1",
            "displayName": "Slime Sludge",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "TestObj7",
                    "quantity": 125
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows3",
                    "quantity": 125
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands2",
                    "quantity": 125
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes7",
                    "quantity": 100
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings14",
                    "quantity": 1000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: SANIC TOOLS",
                    "quantity": 130
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 110
                },
                {
                    "repository": "NpcRepo",
                    "key": "Hamish: Slime for Storage",
                    "quantity": 50
                },
                {
                    "repository": "NpcRepo",
                    "key": "Funguy: Mushroom Munchies",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(369, <ItemUsesModel>{
            "item": "Jungle2",
            "displayName": "Snake Skin",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: SKINNY 0 CAL",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 105
                },
                {
                    "repository": "NpcRepo",
                    "key": "Funguy: Mushroom Munchies",
                    "quantity": 15
                },
                {
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Pelt for the Pelt God",
                    "quantity": 12
                }
            ]
        }),
        new ItemUsesBase(370, <ItemUsesModel>{
            "item": "Jungle3",
            "displayName": "Carrot Cube",
            "uses": [
                {
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 100
                },
                {
                    "repository": "NpcRepo",
                    "key": "Stiltzcho: Investigator by Day, Prankster by Night",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(371, <ItemUsesModel>{
            "item": "JungleTree",
            "displayName": "Jungle Logs",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet1",
                    "quantity": 200
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts12",
                    "quantity": 60
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs2",
                    "quantity": 100
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FoodChoppin1",
                    "quantity": 6
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes7",
                    "quantity": 40
                },
                {
                    "repository": "RecipeRepo",
                    "key": "CatchingNet2",
                    "quantity": 500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes17",
                    "quantity": 1600
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: HEARTY DIGGY",
                    "quantity": 5
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: JUNGLE JUICE",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Simple Shippin",
                    "quantity": 80
                }
            ]
        }),
        new ItemUsesBase(372, <ItemUsesModel>{
            "item": "KrukPart",
            "displayName": "Kruk Tooth",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats83",
                    "quantity": 50
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts36",
                    "quantity": 30
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants27",
                    "quantity": 20
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes36",
                    "quantity": 10
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching9",
                    "quantity": 100
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword7",
                    "quantity": 30
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows12",
                    "quantity": 30
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands11",
                    "quantity": 30
                }
            ]
        }),
        new ItemUsesBase(373, <ItemUsesModel>{
            "item": "KrukPart2",
            "displayName": "Kruk Cavity Tooth",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs6",
                    "quantity": 10
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats83",
                    "quantity": 2
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching9",
                    "quantity": 4
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword7",
                    "quantity": 4
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows12",
                    "quantity": 4
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands11",
                    "quantity": 4
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant30",
                    "quantity": 10
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings35",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(374, <ItemUsesModel>{
            "item": "LavaA1",
            "displayName": "Suggma Ashes",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM10",
                    "quantity": 2000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats107",
                    "quantity": 1000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: ASH AGUA",
                    "quantity": undefined
                },
                {
                    "repository": "NpcRepo",
                    "key": "Lava Larry: W5 Task Req Check",
                    "quantity": 2500
                }
            ]
        }),
        new ItemUsesBase(375, <ItemUsesModel>{
            "item": "LavaA1b",
            "displayName": "Royal Suggma Urn",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats107",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(376, <ItemUsesModel>{
            "item": "LavaA2",
            "displayName": "Plated Crumbs",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Lava Larry: W5 Task Req Check",
                    "quantity": 1000
                }
            ]
        }),
        new ItemUsesBase(377, <ItemUsesModel>{
            "item": "LavaA3",
            "displayName": "Sundried Glass",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts35",
                    "quantity": 900000
                },
                {
                    "repository": "NpcRepo",
                    "key": "Lava Larry: W5 Task Req Check",
                    "quantity": 500
                }
            ]
        }),
        new ItemUsesBase(378, <ItemUsesModel>{
            "item": "LavaA4",
            "displayName": "Cheesy Crumbs",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants26",
                    "quantity": 1000000
                }
            ]
        }),
        new ItemUsesBase(379, <ItemUsesModel>{
            "item": "LavaA5b",
            "displayName": "Hampter",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching8",
                    "quantity": 500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword6",
                    "quantity": 100
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows11",
                    "quantity": 100
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands10",
                    "quantity": 100
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM10",
                    "quantity": 200
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: HAMPTER DRIPPY",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(380, <ItemUsesModel>{
            "item": "LavaB1",
            "displayName": "Meteorite",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM10",
                    "quantity": 600000
                }
            ]
        }),
        new ItemUsesBase(381, <ItemUsesModel>{
            "item": "LavaB3",
            "displayName": "Orange Slice",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes35",
                    "quantity": 1200000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: OJ JOOCE",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(382, <ItemUsesModel>{
            "item": "LavaB3b",
            "displayName": "OJ Juice",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: SLABI STRENGTH",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(383, <ItemUsesModel>{
            "item": "LavaB4",
            "displayName": "Molten Lamp",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands11",
                    "quantity": 5000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes39",
                    "quantity": 50000
                }
            ]
        }),
        new ItemUsesBase(384, <ItemUsesModel>{
            "item": "LavaB5",
            "displayName": "Spitfire",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "Bullet3",
                    "quantity": 500
                }
            ]
        }),
        new ItemUsesBase(385, <ItemUsesModel>{
            "item": "LavaB6",
            "displayName": "Hard Hat",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows12",
                    "quantity": 4000000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: SLABO AGILITY",
                    "quantity": 250
                }
            ]
        }),
        new ItemUsesBase(386, <ItemUsesModel>{
            "item": "LavaC1",
            "displayName": "Wormie Slices",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword7",
                    "quantity": 3000000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: SLABE WISDOM",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(387, <ItemUsesModel>{
            "item": "LavaC2",
            "displayName": "Mongo Worm Slices",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching9",
                    "quantity": 20000000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: ATOM SPLIT",
                    "quantity": 250
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: VENISON MALT",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(388, <ItemUsesModel>{
            "item": "Leaf1",
            "displayName": "Grass Leaf",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "OilBarrel5",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes20",
                    "quantity": 125
                },
                {
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: Brunchin' with the Blobs",
                    "quantity": 50
                },
                {
                    "repository": "NpcRepo",
                    "key": "Lonely Hunter: Leaf Him Alone!",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(389, <ItemUsesModel>{
            "item": "Leaf2",
            "displayName": "Twisty Leaf",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Lonely Hunter: Leaf Him Alone!",
                    "quantity": 50
                }
            ]
        }),
        new ItemUsesBase(390, <ItemUsesModel>{
            "item": "Line3",
            "displayName": "Gold Twine",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats74",
                    "quantity": 3
                }
            ]
        }),
        new ItemUsesBase(391, <ItemUsesModel>{
            "item": "Lustre",
            "displayName": "Lustre Ore",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagMi7",
                    "quantity": 110000
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 300
                }
            ]
        }),
        new ItemUsesBase(392, <ItemUsesModel>{
            "item": "LustreBar",
            "displayName": "Lustre Bar",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats70",
                    "quantity": 2500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts32",
                    "quantity": 1200
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants24",
                    "quantity": 1600
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes24",
                    "quantity": 2000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools8",
                    "quantity": 250
                }
            ]
        }),
        new ItemUsesBase(393, <ItemUsesModel>{
            "item": "Marble",
            "displayName": "Marble Ore",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagMi10",
                    "quantity": 2000000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: MARBLE MOCHA",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(394, <ItemUsesModel>{
            "item": "MarbleBar",
            "displayName": "Marble Bar",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats105",
                    "quantity": 15000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts37",
                    "quantity": 10000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants29",
                    "quantity": 10000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes37",
                    "quantity": 10000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools14",
                    "quantity": 7500
                }
            ]
        }),
        new ItemUsesBase(395, <ItemUsesModel>{
            "item": "Meatloaf",
            "displayName": "Magic Meatloaf",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF7",
                    "quantity": 30
                },
                {
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: The Last Supper, at Least for Today!",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(396, <ItemUsesModel>{
            "item": "MidnightCookie",
            "displayName": "Midnight Cookie",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts26",
                    "quantity": 10
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings28",
                    "quantity": 30
                },
                {
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: A Midnight Snack",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(397, <ItemUsesModel>{
            "item": "NPCtoken1",
            "displayName": "Easy Blunderhills NPC Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeG1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(398, <ItemUsesModel>{
            "item": "NPCtoken10",
            "displayName": "Krunk Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken2",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(399, <ItemUsesModel>{
            "item": "NPCtoken11",
            "displayName": "Tiki Chief Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken2",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(400, <ItemUsesModel>{
            "item": "NPCtoken12",
            "displayName": "Sproutinald Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(401, <ItemUsesModel>{
            "item": "NPCtoken13",
            "displayName": "Dog Bone Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken2",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(402, <ItemUsesModel>{
            "item": "NPCtoken14",
            "displayName": "Dazey Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(403, <ItemUsesModel>{
            "item": "NPCtoken15",
            "displayName": "TP Pete Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken3",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(404, <ItemUsesModel>{
            "item": "NPCtoken16",
            "displayName": "Bandit Bob Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken28",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(405, <ItemUsesModel>{
            "item": "NPCtoken17",
            "displayName": "Snake Jar Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken28",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(406, <ItemUsesModel>{
            "item": "NPCtoken18",
            "displayName": "Whattso Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken28",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(407, <ItemUsesModel>{
            "item": "NPCtoken19",
            "displayName": "Cowbo Jones Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken28",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(408, <ItemUsesModel>{
            "item": "NPCtoken2",
            "displayName": "Med Blunderhills NPC Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeG1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(409, <ItemUsesModel>{
            "item": "NPCtoken20",
            "displayName": "Carpetiem Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken29",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(410, <ItemUsesModel>{
            "item": "NPCtoken21",
            "displayName": "Goldric Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken29",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(411, <ItemUsesModel>{
            "item": "NPCtoken22",
            "displayName": "Fishpaste Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken29",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(412, <ItemUsesModel>{
            "item": "NPCtoken23",
            "displayName": "Wellington Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken30",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(413, <ItemUsesModel>{
            "item": "NPCtoken24",
            "displayName": "Loominadi Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken30",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(414, <ItemUsesModel>{
            "item": "NPCtoken25",
            "displayName": "Djonnut Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken30",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(415, <ItemUsesModel>{
            "item": "NPCtoken26",
            "displayName": "Scubidew Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken30",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(416, <ItemUsesModel>{
            "item": "NPCtoken27",
            "displayName": "Cattleprod Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken29",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(417, <ItemUsesModel>{
            "item": "NPCtoken28",
            "displayName": "Easy Yumyum Dez NPC Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeD1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(418, <ItemUsesModel>{
            "item": "NPCtoken29",
            "displayName": "Med Yumyum Dez NPC Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeD1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(419, <ItemUsesModel>{
            "item": "NPCtoken3",
            "displayName": "Hard Blunderhills NPC Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeG1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(420, <ItemUsesModel>{
            "item": "NPCtoken30",
            "displayName": "Hard Yumyum Dez NPC Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeD1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(421, <ItemUsesModel>{
            "item": "NPCtoken31",
            "displayName": "Lonely Hunter Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken39",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(422, <ItemUsesModel>{
            "item": "NPCtoken32",
            "displayName": "Hoggi Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken39",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(423, <ItemUsesModel>{
            "item": "NPCtoken33",
            "displayName": "Bellows Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken41",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(424, <ItemUsesModel>{
            "item": "NPCtoken34",
            "displayName": "Snouts Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken39",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(425, <ItemUsesModel>{
            "item": "NPCtoken35",
            "displayName": "Shuvelle Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken40",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(426, <ItemUsesModel>{
            "item": "NPCtoken36",
            "displayName": "Yondergreen Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken40",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(427, <ItemUsesModel>{
            "item": "NPCtoken37",
            "displayName": "Bill Brr Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken41",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(428, <ItemUsesModel>{
            "item": "NPCtoken38",
            "displayName": "Crystalswine Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken40",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(429, <ItemUsesModel>{
            "item": "NPCtoken39",
            "displayName": "Easy FB Tundra NPC Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeI1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(430, <ItemUsesModel>{
            "item": "NPCtoken4",
            "displayName": "Stiltzcho Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(431, <ItemUsesModel>{
            "item": "NPCtoken40",
            "displayName": "Med FB Tundra NPC Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeI1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(432, <ItemUsesModel>{
            "item": "NPCtoken41",
            "displayName": "Hard FB Tundra NPC Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeI1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(433, <ItemUsesModel>{
            "item": "NPCtoken5",
            "displayName": "Woodsman Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(434, <ItemUsesModel>{
            "item": "NPCtoken6",
            "displayName": "Glumlee Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(435, <ItemUsesModel>{
            "item": "NPCtoken7",
            "displayName": "Papua Piggea Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken2",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(436, <ItemUsesModel>{
            "item": "NPCtoken9",
            "displayName": "Funguy Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(437, <ItemUsesModel>{
            "item": "OakTree",
            "displayName": "Oak Logs",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet3",
                    "quantity": 6
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBag7",
                    "quantity": 50
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants2",
                    "quantity": 150
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts2",
                    "quantity": 50
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes27",
                    "quantity": 300000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: STABLE JENIUS",
                    "quantity": 1
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: SIPPY SPLINTERS",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Simple Shippin",
                    "quantity": 200
                },
                {
                    "repository": "NpcRepo",
                    "key": "Woodsman: A noob's first swing",
                    "quantity": 3
                },
                {
                    "repository": "NpcRepo",
                    "key": "Woodsman: A noob's 2nd first swing",
                    "quantity": 30
                },
                {
                    "repository": "NpcRepo",
                    "key": "Woodsman: It's Just a Plank, Bro!",
                    "quantity": 1000
                }
            ]
        }),
        new ItemUsesBase(438, <ItemUsesModel>{
            "item": "OilBarrel1",
            "displayName": "Crude Oil",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats8",
                    "quantity": 60
                },
                {
                    "repository": "RecipeRepo",
                    "key": "OilBarrel5",
                    "quantity": 1
                },
                {
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: Luncheon with the Inlaws",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(439, <ItemUsesModel>{
            "item": "PalmTree",
            "displayName": "Tropilogs",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes4",
                    "quantity": 7000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet4",
                    "quantity": 6500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagT4",
                    "quantity": 7500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats41",
                    "quantity": 2000
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Simple Shippin",
                    "quantity": 110
                }
            ]
        }),
        new ItemUsesBase(440, <ItemUsesModel>{
            "item": "Peanut",
            "displayName": "Peanut",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "PeanutG",
                    "quantity": 100
                },
                {
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: Brunchin' with the Blobs",
                    "quantity": 100
                },
                {
                    "repository": "NpcRepo",
                    "key": "Bushlyte: A Peanut for your Thoughts",
                    "quantity": 50
                },
                {
                    "repository": "NpcRepo",
                    "key": "Bushlyte: Honk if you Love Peanuts!",
                    "quantity": 200
                },
                {
                    "repository": "NpcRepo",
                    "key": "Bushlyte: A Peanut Saved is a Peanut not Eaten!",
                    "quantity": 400
                },
                {
                    "repository": "NpcRepo",
                    "key": "Rocklyte: How It's Made, Episode 7. The Super Peanut",
                    "quantity": 500
                }
            ]
        }),
        new ItemUsesBase(441, <ItemUsesModel>{
            "item": "PeanutG",
            "displayName": "Golden Peanut",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeG3",
                    "quantity": 30
                },
                {
                    "repository": "NpcRepo",
                    "key": "Rocklyte: If Life Gives you Peanuts, make Shiny Peanuts!",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(442, <ItemUsesModel>{
            "item": "Plat",
            "displayName": "Platinum Ore",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBag4",
                    "quantity": 7500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "CatchingNet5",
                    "quantity": 3000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: STRONK TOOLS",
                    "quantity": 60
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: BLUE FLAV",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(443, <ItemUsesModel>{
            "item": "PlatBar",
            "displayName": "Platinum Bar",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeG2",
                    "quantity": 1000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats19",
                    "quantity": 750
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts14",
                    "quantity": 1000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants5",
                    "quantity": 1250
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools6",
                    "quantity": 800
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod5",
                    "quantity": 800
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs3",
                    "quantity": 2000
                }
            ]
        }),
        new ItemUsesBase(444, <ItemUsesModel>{
            "item": "Prehistrium",
            "displayName": "Prehistrium Ore",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagMi12",
                    "quantity": 50000000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: DEEP DEPTH",
                    "quantity": 1000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: ROCKY BOBA",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(445, <ItemUsesModel>{
            "item": "PrehistriumBar",
            "displayName": "Prehistrium Bar",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats123",
                    "quantity": 150000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts41",
                    "quantity": 100000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants32",
                    "quantity": 100000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes41",
                    "quantity": 100000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools16",
                    "quantity": 50000
                }
            ]
        }),
        new ItemUsesBase(446, <ItemUsesModel>{
            "item": "PureWater",
            "displayName": "Distilled Water",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant17",
                    "quantity": 25
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod3",
                    "quantity": 3
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi2",
                    "quantity": 2
                },
                {
                    "repository": "RecipeRepo",
                    "key": "CatchingNet3",
                    "quantity": 3
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB2",
                    "quantity": 2
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes3",
                    "quantity": 4
                },
                {
                    "repository": "RecipeRepo",
                    "key": "TestObj3",
                    "quantity": 8
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows5",
                    "quantity": 8
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands5",
                    "quantity": 8
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings11",
                    "quantity": 15
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant16",
                    "quantity": 20
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant26",
                    "quantity": 25
                },
                {
                    "repository": "RecipeRepo",
                    "key": "Quest13",
                    "quantity": 4
                },
                {
                    "repository": "RecipeRepo",
                    "key": "Quest35",
                    "quantity": 5
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats64",
                    "quantity": 20
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes16",
                    "quantity": 9
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes18",
                    "quantity": 9
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes19",
                    "quantity": 9
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes17",
                    "quantity": 9
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts26",
                    "quantity": 25
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants20",
                    "quantity": 25
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings27",
                    "quantity": 35
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant27",
                    "quantity": 30
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant36",
                    "quantity": 20
                },
                {
                    "repository": "RecipeRepo",
                    "key": "ResetCompletedS",
                    "quantity": 5
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings38",
                    "quantity": 40
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FoodTrapping1",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FoodWorship1",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(447, <ItemUsesModel>{
            "item": "PureWater2",
            "displayName": "Dense Water",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeD2",
                    "quantity": 50
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings28",
                    "quantity": 20
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings29",
                    "quantity": 20
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats54",
                    "quantity": 5
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts27",
                    "quantity": 4
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants21",
                    "quantity": 4
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes22",
                    "quantity": 4
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching5",
                    "quantity": 15
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword3",
                    "quantity": 7
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows8",
                    "quantity": 7
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands7",
                    "quantity": 7
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools11",
                    "quantity": 5
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet7",
                    "quantity": 5
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod7",
                    "quantity": 5
                },
                {
                    "repository": "RecipeRepo",
                    "key": "CatchingNet7",
                    "quantity": 5
                },
                {
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet5",
                    "quantity": 5
                },
                {
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull5",
                    "quantity": 5
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats66",
                    "quantity": 25
                }
            ]
        }),
        new ItemUsesBase(448, <ItemUsesModel>{
            "item": "Quest1",
            "displayName": "Mining Certificate",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Scripticus: Certified Swinger, of Pickaxes of course!",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(449, <ItemUsesModel>{
            "item": "Quest12",
            "displayName": "Wood Board Bone",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Dog Bone: Why he Die???",
                    "quantity": 3
                }
            ]
        }),
        new ItemUsesBase(450, <ItemUsesModel>{
            "item": "Quest13",
            "displayName": "Empty Box",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Postboy Pablob: Signed, Sealed and Lost in the Post",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(451, <ItemUsesModel>{
            "item": "Quest14",
            "displayName": "Employment Statistics",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "TP Pete: The Rats are to Blame!",
                    "quantity": 50
                }
            ]
        }),
        new ItemUsesBase(452, <ItemUsesModel>{
            "item": "Quest15",
            "displayName": "Red Frisbee",
            "uses": [
                {
                    "repository": "JewelRepo",
                    "key": "Sapphire Rhinestone",
                    "quantity": 10
                },
                {
                    "repository": "NpcRepo",
                    "key": "Sprout: Frisbee Fanatic",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(453, <ItemUsesModel>{
            "item": "Quest16",
            "displayName": "Broken Mic",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Glumlee: The Impossible Task",
                    "quantity": 1
                },
                {
                    "repository": "NpcRepo",
                    "key": "Glumlee: He's Havin' a Bad Day",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(454, <ItemUsesModel>{
            "item": "Quest17",
            "displayName": "Amarok Slab",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats22",
                    "quantity": 20
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts18",
                    "quantity": 10
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants17",
                    "quantity": 6
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes20",
                    "quantity": 5
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant17",
                    "quantity": 10
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 2
                },
                {
                    "repository": "NpcRepo",
                    "key": "Dog Bone: Bow Wow going Dow..n!",
                    "quantity": 25
                }
            ]
        }),
        new ItemUsesBase(455, <ItemUsesModel>{
            "item": "Quest18",
            "displayName": "Loomi's Room Key",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Loominadi: Rhyming is Key!",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(456, <ItemUsesModel>{
            "item": "Quest19",
            "displayName": "Golden Dubloon",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet2",
                    "quantity": 5
                },
                {
                    "repository": "RecipeRepo",
                    "key": "CatchingNet4",
                    "quantity": 5
                },
                {
                    "repository": "NpcRepo",
                    "key": "Cowbo Jones: Say Goodbye to your Dubloon!",
                    "quantity": 1
                },
                {
                    "repository": "NpcRepo",
                    "key": "Giftmas Blobulyte: You Shouldn't Have! No, really.",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(457, <ItemUsesModel>{
            "item": "Quest20",
            "displayName": "Signed Arrest Warrant",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Cowbo Jones: Bake Him Away, Toys",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(458, <ItemUsesModel>{
            "item": "Quest21",
            "displayName": "Time Thingy",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Funguy: Partycrastination",
                    "quantity": 50
                }
            ]
        }),
        new ItemUsesBase(459, <ItemUsesModel>{
            "item": "Quest22",
            "displayName": "Corporatube Sub",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Mutton: Clout Chasin'",
                    "quantity": 300
                },
                {
                    "repository": "NpcRepo",
                    "key": "Mutton: Cross Platform Promotion",
                    "quantity": 5000
                },
                {
                    "repository": "NpcRepo",
                    "key": "Mutton: 7 Figure Followers",
                    "quantity": 200000
                }
            ]
        }),
        new ItemUsesBase(460, <ItemUsesModel>{
            "item": "Quest23",
            "displayName": "Instablab Follower",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Mutton: Cross Platform Promotion",
                    "quantity": 1000
                },
                {
                    "repository": "NpcRepo",
                    "key": "Mutton: 7 Figure Followers",
                    "quantity": 300000
                }
            ]
        }),
        new ItemUsesBase(461, <ItemUsesModel>{
            "item": "Quest24",
            "displayName": "Cloudsound Follower",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Mutton: 7 Figure Followers",
                    "quantity": 500000
                }
            ]
        }),
        new ItemUsesBase(462, <ItemUsesModel>{
            "item": "Quest29",
            "displayName": "Chaotic Amarok Slab",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant17",
                    "quantity": 4
                }
            ]
        }),
        new ItemUsesBase(463, <ItemUsesModel>{
            "item": "Quest3",
            "displayName": "Ketchup Bottle",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: Beating Up Frogs for some Sauce",
                    "quantity": 3
                }
            ]
        }),
        new ItemUsesBase(464, <ItemUsesModel>{
            "item": "Quest32",
            "displayName": "Monster Rating",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "XxX Cattleprod XxX: Ok, NOW it's Peak Gaming!",
                    "quantity": 1000
                }
            ]
        }),
        new ItemUsesBase(465, <ItemUsesModel>{
            "item": "Quest33",
            "displayName": "Player Rating With Letter P",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "XxX Cattleprod XxX: Ok, NOW it's Peak Gaming!",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(466, <ItemUsesModel>{
            "item": "Quest34",
            "displayName": "Player Rating With Letter S",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "XxX Cattleprod XxX: Ok, NOW it's Peak Gaming!",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(467, <ItemUsesModel>{
            "item": "Quest35",
            "displayName": "Googley Eyes",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats64",
                    "quantity": 1
                },
                {
                    "repository": "JewelRepo",
                    "key": "Purple Navette",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(468, <ItemUsesModel>{
            "item": "Quest36",
            "displayName": "Dootjat Eye",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats52",
                    "quantity": 3
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching5",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(469, <ItemUsesModel>{
            "item": "Quest37",
            "displayName": "Silver Antique",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "Quest36",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(470, <ItemUsesModel>{
            "item": "Quest38",
            "displayName": "Guild Giftbox",
            "uses": [
                {
                    "repository": "JewelRepo",
                    "key": "Sapphire Pyramite",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(471, <ItemUsesModel>{
            "item": "Quest39",
            "displayName": "Lovey Dovey Letter",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Loveulyte: Heart Hogger",
                    "quantity": 3
                }
            ]
        }),
        new ItemUsesBase(472, <ItemUsesModel>{
            "item": "Quest4",
            "displayName": "Mustard Bottle",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: Beating Up Frogs for some Sauce",
                    "quantity": 3
                }
            ]
        }),
        new ItemUsesBase(473, <ItemUsesModel>{
            "item": "Quest41",
            "displayName": "Flowies",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Dazey: Dressing like a Dork",
                    "quantity": 5
                },
                {
                    "repository": "NpcRepo",
                    "key": "Dazey: Literally Physics",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(474, <ItemUsesModel>{
            "item": "Quest45",
            "displayName": "Sesame Seed",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Bandit Bob: The Desert Dungeon Prequest",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(475, <ItemUsesModel>{
            "item": "Quest48",
            "displayName": "Pete the Peanut",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Cactolyte: Peanut De-Aging",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(476, <ItemUsesModel>{
            "item": "Quest58",
            "displayName": "Refurbished Cog",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeI2",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(477, <ItemUsesModel>{
            "item": "Quest59",
            "displayName": "Shuvelle's Vote",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Hoggindaz: Voter Recognition",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(478, <ItemUsesModel>{
            "item": "Quest6",
            "displayName": "Scouting Report",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Scripticus: Stiltzcho, the Leaf Scout",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(479, <ItemUsesModel>{
            "item": "Quest60",
            "displayName": "Yondergreens Vote",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Hoggindaz: Voter Appeasement",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(480, <ItemUsesModel>{
            "item": "Quest61",
            "displayName": "Bill Brr's Vote",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Hoggindaz: Voter Apathy",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(481, <ItemUsesModel>{
            "item": "Quest62",
            "displayName": "Signed Contract",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Yondergreen: Legislative Action",
                    "quantity": 4
                }
            ]
        }),
        new ItemUsesBase(482, <ItemUsesModel>{
            "item": "Quest66",
            "displayName": "Strung Jewels",
            "uses": [
                {
                    "repository": "JewelRepo",
                    "key": "Amethyst Rhinestone",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(483, <ItemUsesModel>{
            "item": "Quest7",
            "displayName": "Strange Rock",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Stiltzcho: No Stone Unturned",
                    "quantity": 4
                }
            ]
        }),
        new ItemUsesBase(484, <ItemUsesModel>{
            "item": "Quest9",
            "displayName": "Picnic Token",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "NPCtoken3",
                    "quantity": 1
                },
                {
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: King of Food",
                    "quantity": 30
                }
            ]
        }),
        new ItemUsesBase(485, <ItemUsesModel>{
            "item": "Refinery1",
            "displayName": "Redox Salts",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet2",
                    "quantity": 5
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr1",
                    "quantity": 3
                },
                {
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull2",
                    "quantity": 5
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS1",
                    "quantity": 3
                },
                {
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet3",
                    "quantity": 20
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr3",
                    "quantity": 15
                },
                {
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull3",
                    "quantity": 25
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS3",
                    "quantity": 20
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword2",
                    "quantity": 150
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows7",
                    "quantity": 150
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands3",
                    "quantity": 150
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet5",
                    "quantity": 50
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod6",
                    "quantity": 50
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi5",
                    "quantity": 50
                },
                {
                    "repository": "RecipeRepo",
                    "key": "CatchingNet6",
                    "quantity": 50
                },
                {
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet4",
                    "quantity": 50
                },
                {
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull4",
                    "quantity": 50
                },
                {
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: MATTY STAFFORD",
                    "quantity": 3
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: RED MALT",
                    "quantity": undefined
                },
                {
                    "repository": "NpcRepo",
                    "key": "Snouts: A Salty Fall",
                    "quantity": 30
                }
            ]
        }),
        new ItemUsesBase(486, <ItemUsesModel>{
            "item": "Refinery2",
            "displayName": "Explosive Salts",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet9",
                    "quantity": 250000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr9",
                    "quantity": 300000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: CARPENTER",
                    "quantity": 3
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: ORANGE MALT",
                    "quantity": undefined
                },
                {
                    "repository": "NpcRepo",
                    "key": "Snouts: Gravity VS Salt",
                    "quantity": 50
                }
            ]
        }),
        new ItemUsesBase(487, <ItemUsesModel>{
            "item": "Refinery3",
            "displayName": "Spontaneity Salts",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings28",
                    "quantity": 400
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings29",
                    "quantity": 400
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats54",
                    "quantity": 500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows8",
                    "quantity": 350
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod7",
                    "quantity": 200
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs4",
                    "quantity": 400
                },
                {
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull10",
                    "quantity": 125000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS9",
                    "quantity": 125000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching11",
                    "quantity": 1000000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: MR MASSACRE",
                    "quantity": 8
                }
            ]
        }),
        new ItemUsesBase(488, <ItemUsesModel>{
            "item": "Refinery4",
            "displayName": "Dioxide Synthesis",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats61",
                    "quantity": 400
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats58",
                    "quantity": 150
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats59",
                    "quantity": 150
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats60",
                    "quantity": 150
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts31",
                    "quantity": 400
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts28",
                    "quantity": 250
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts29",
                    "quantity": 250
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts30",
                    "quantity": 250
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants9",
                    "quantity": 250
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes23",
                    "quantity": 100
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching6",
                    "quantity": 2000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword4",
                    "quantity": 500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows9",
                    "quantity": 500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands8",
                    "quantity": 500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools8",
                    "quantity": 600
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagMi7",
                    "quantity": 400
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet6",
                    "quantity": 600
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagT7",
                    "quantity": 400
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FishingRod8",
                    "quantity": 750
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi7",
                    "quantity": 500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "CatchingNet8",
                    "quantity": 750
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB7",
                    "quantity": 500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet6",
                    "quantity": 1000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr6",
                    "quantity": 1000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull6",
                    "quantity": 1000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS6",
                    "quantity": 1000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF7",
                    "quantity": 1000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM8",
                    "quantity": 1000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr8",
                    "quantity": 5000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS8",
                    "quantity": 5000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: KILL PER KILL",
                    "quantity": 6
                }
            ]
        }),
        new ItemUsesBase(489, <ItemUsesModel>{
            "item": "Refinery5",
            "displayName": "Purple Salt",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats68",
                    "quantity": 100
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts6",
                    "quantity": 50
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagMi8",
                    "quantity": 400
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagT8",
                    "quantity": 300
                },
                {
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet11",
                    "quantity": 10000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr11",
                    "quantity": 10000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: SHAVED ICE",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(490, <ItemUsesModel>{
            "item": "Refinery6",
            "displayName": "Nullo Salt",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeI3",
                    "quantity": 10
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats71",
                    "quantity": 800
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts33",
                    "quantity": 400
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants25",
                    "quantity": 600
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes25",
                    "quantity": 700
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching7",
                    "quantity": 5000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword5",
                    "quantity": 750
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows10",
                    "quantity": 750
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands9",
                    "quantity": 800
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagFi8",
                    "quantity": 200
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagB8",
                    "quantity": 200
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagTr7",
                    "quantity": 800
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS7",
                    "quantity": 800
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagF8",
                    "quantity": 800
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM9",
                    "quantity": 800
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs5",
                    "quantity": 600
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats74",
                    "quantity": 4000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts34",
                    "quantity": 2800
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants8",
                    "quantity": 1600
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes34",
                    "quantity": 750
                },
                {
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet8",
                    "quantity": 10000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull9",
                    "quantity": 10000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull12",
                    "quantity": 5000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS11",
                    "quantity": 5000
                }
            ]
        }),
        new ItemUsesBase(491, <ItemUsesModel>{
            "item": "ResetFrag",
            "displayName": "Talent Point Reset Fragment",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "ResetCompletedS",
                    "quantity": 25
                }
            ]
        }),
        new ItemUsesBase(492, <ItemUsesModel>{
            "item": "SaharanFoal",
            "displayName": "Tundra Logs",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands3",
                    "quantity": 10000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet5",
                    "quantity": 15000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagT5",
                    "quantity": 20000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: CALL ME ASH",
                    "quantity": 100
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: THE SPANISH SAHARA",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(493, <ItemUsesModel>{
            "item": "Secretstone",
            "displayName": "Secretstone",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Secretkeeper: The Few, the Proud",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(494, <ItemUsesModel>{
            "item": "Sewers1",
            "displayName": "Corn Kernels",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts18",
                    "quantity": 600
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats26",
                    "quantity": 4000
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(495, <ItemUsesModel>{
            "item": "Sewers1b",
            "displayName": "Golden Plop",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeG3",
                    "quantity": 12
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings11",
                    "quantity": 4
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands6",
                    "quantity": 3
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM5",
                    "quantity": 3
                },
                {
                    "repository": "RecipeRepo",
                    "key": "InvBag103",
                    "quantity": 1
                },
                {
                    "repository": "JewelRepo",
                    "key": "Sapphire Rhombol",
                    "quantity": 30
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Down Undelivery",
                    "quantity": 1
                },
                {
                    "repository": "NpcRepo",
                    "key": "Goldric: Criminal Code of Conduct",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(496, <ItemUsesModel>{
            "item": "Sewers2",
            "displayName": "Rats Tail",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: TAIL TIME",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(497, <ItemUsesModel>{
            "item": "Sewers3",
            "displayName": "Bonemeal",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Meel: Waitin' for the Cards to Drop",
                    "quantity": 777
                }
            ]
        }),
        new ItemUsesBase(498, <ItemUsesModel>{
            "item": "SmithingHammerChisel",
            "displayName": "Sculpting Tools",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Town Marble: Visualizing the Sculpture Within...",
                    "quantity": 1
                },
                {
                    "repository": "NpcRepo",
                    "key": "Picnic Stowaway: Luncheon with the Inlaws",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(499, <ItemUsesModel>{
            "item": "SnowA1",
            "displayName": "Floof Ploof",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants6",
                    "quantity": 8000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: FUR REFRESHER",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 250
                }
            ]
        }),
        new ItemUsesBase(500, <ItemUsesModel>{
            "item": "SnowA2",
            "displayName": "Melty Cube",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching4",
                    "quantity": 70000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword2",
                    "quantity": 25000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "InvBag109",
                    "quantity": 2000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "Quest68",
                    "quantity": 5
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: COGS FOR HANDS",
                    "quantity": 50
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 230
                },
                {
                    "repository": "NpcRepo",
                    "key": "Djonnut: The Blue New World",
                    "quantity": 2500
                },
                {
                    "repository": "NpcRepo",
                    "key": "Iceland Irwin: Crikey, it's cold out!",
                    "quantity": 250
                }
            ]
        }),
        new ItemUsesBase(501, <ItemUsesModel>{
            "item": "SnowA2a",
            "displayName": "Yellow Snowflake",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching5",
                    "quantity": 100
                },
                {
                    "repository": "RecipeRepo",
                    "key": "InvBag109",
                    "quantity": 3
                },
                {
                    "repository": "JewelRepo",
                    "key": "Emerald Navette",
                    "quantity": 80
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Down Undelivery",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(502, <ItemUsesModel>{
            "item": "SnowA3",
            "displayName": "Moustache Comb",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools7",
                    "quantity": 15000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: CALL ME BOB",
                    "quantity": 120
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 220
                }
            ]
        }),
        new ItemUsesBase(503, <ItemUsesModel>{
            "item": "SnowA4",
            "displayName": "Ram Wool",
            "uses": [
                {
                    "repository": "PostOfficeRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(504, <ItemUsesModel>{
            "item": "SnowB1",
            "displayName": "Sticky Stick",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM6",
                    "quantity": 15000
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 210
                },
                {
                    "repository": "NpcRepo",
                    "key": "Djonnut: The Blue New World",
                    "quantity": 2500
                }
            ]
        }),
        new ItemUsesBase(505, <ItemUsesModel>{
            "item": "SnowB2",
            "displayName": "Mamooth Tusk",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: ETRUSCAN LAGER",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 200
                },
                {
                    "repository": "NpcRepo",
                    "key": "Djonnut: The Blue New World",
                    "quantity": 2500
                },
                {
                    "repository": "NpcRepo",
                    "key": "Shuvelle: Mayoral Sack Size",
                    "quantity": 8000
                }
            ]
        }),
        new ItemUsesBase(506, <ItemUsesModel>{
            "item": "SnowB2a",
            "displayName": "Ice Age 3",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM6",
                    "quantity": 3
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes23",
                    "quantity": 10
                },
                {
                    "repository": "RecipeRepo",
                    "key": "DNAgun2",
                    "quantity": 30
                },
                {
                    "repository": "JewelRepo",
                    "key": "Emerald Rhombol",
                    "quantity": 120
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Down Undelivery",
                    "quantity": 1
                },
                {
                    "repository": "NpcRepo",
                    "key": "Shuvelle: Mayoral Movie Taste",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(507, <ItemUsesModel>{
            "item": "SnowB3",
            "displayName": "Pen",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: VISIBLE INK",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 170
                }
            ]
        }),
        new ItemUsesBase(508, <ItemUsesModel>{
            "item": "SnowB4",
            "displayName": "Cracked Glass",
            "uses": [
                {
                    "repository": "PostOfficeRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 160
                }
            ]
        }),
        new ItemUsesBase(509, <ItemUsesModel>{
            "item": "SnowB5",
            "displayName": "Snow Ball",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "Quest68",
                    "quantity": 20
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: SNOW SLURRY",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 180
                }
            ]
        }),
        new ItemUsesBase(510, <ItemUsesModel>{
            "item": "SnowC1",
            "displayName": "Sippy Straw",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: SMART BOI TALENT",
                    "quantity": 150
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: SIPPY CUP",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 150
                }
            ]
        }),
        new ItemUsesBase(511, <ItemUsesModel>{
            "item": "SnowC2",
            "displayName": "Cryosnake Skin",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts6",
                    "quantity": 100000
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 145
                }
            ]
        }),
        new ItemUsesBase(512, <ItemUsesModel>{
            "item": "SnowC3",
            "displayName": "Audio Cord",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts27",
                    "quantity": 75000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM7",
                    "quantity": 20000
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 140
                }
            ]
        }),
        new ItemUsesBase(513, <ItemUsesModel>{
            "item": "SnowC4",
            "displayName": "Contact Lense",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: 40-40 PURITY",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 135
                },
                {
                    "repository": "NpcRepo",
                    "key": "Bellows: Optometric Hoarder",
                    "quantity": 14000
                }
            ]
        }),
        new ItemUsesBase(514, <ItemUsesModel>{
            "item": "SnowC4a",
            "displayName": "Black Lense",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword3",
                    "quantity": 2
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows8",
                    "quantity": 2
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands7",
                    "quantity": 2
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM7",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeI3",
                    "quantity": 60
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants9",
                    "quantity": 8
                },
                {
                    "repository": "JewelRepo",
                    "key": "Emerald Pyramite",
                    "quantity": 150
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Down Undelivery",
                    "quantity": 1
                },
                {
                    "repository": "NpcRepo",
                    "key": "Bellows: Optometric Hoarder",
                    "quantity": 4
                }
            ]
        }),
        new ItemUsesBase(515, <ItemUsesModel>{
            "item": "SnowC5",
            "displayName": "Blood Bone",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats68",
                    "quantity": 1000
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Alpine Suppliers",
                    "quantity": 50
                }
            ]
        }),
        new ItemUsesBase(516, <ItemUsesModel>{
            "item": "Soul1",
            "displayName": "Forest Soul",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull2",
                    "quantity": 250
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS1",
                    "quantity": 200
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts15",
                    "quantity": 1000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows7",
                    "quantity": 7000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: BOW JACK",
                    "quantity": 5
                },
                {
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: PURPLE BARGAIN",
                    "quantity": 500
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: SIPPY SOUL",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(517, <ItemUsesModel>{
            "item": "Soul2",
            "displayName": "Dune Soul",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull3",
                    "quantity": 1200
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS3",
                    "quantity": 1500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "FoodWorship1",
                    "quantity": 70
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: SAMPLE IT",
                    "quantity": 15
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: CHONKER CHUG",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(518, <ItemUsesModel>{
            "item": "Soul3",
            "displayName": "Rooted Soul",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull4",
                    "quantity": 7000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS4",
                    "quantity": 10000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS5",
                    "quantity": 30000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: CUZ I CATCH EM ALL",
                    "quantity": 25
                }
            ]
        }),
        new ItemUsesBase(519, <ItemUsesModel>{
            "item": "Soul4",
            "displayName": "Frigid Soul",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands7",
                    "quantity": 5000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull5",
                    "quantity": 8000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs4",
                    "quantity": 2500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeI2",
                    "quantity": 12500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull6",
                    "quantity": 40000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS6",
                    "quantity": 90000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: ORANGE BARGAIN",
                    "quantity": 30
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: SLOWERGY DRINK",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(520, <ItemUsesModel>{
            "item": "Soul5",
            "displayName": "Squishy Soul",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands9",
                    "quantity": 15000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull7",
                    "quantity": 60000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS7",
                    "quantity": 100000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "InvBag111",
                    "quantity": 5000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: TREE SLEEPER",
                    "quantity": 60
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: SPOOK PINT",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(521, <ItemUsesModel>{
            "item": "Soul6",
            "displayName": "Oozie Soul",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull9",
                    "quantity": 125000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS8",
                    "quantity": 800000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull10",
                    "quantity": 3000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS9",
                    "quantity": 2000000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: SLABI OREFISH",
                    "quantity": 150
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: OOZIE OOBLEK",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(522, <ItemUsesModel>{
            "item": "Soul7",
            "displayName": "Breezy Soul",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants30",
                    "quantity": 10000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull11",
                    "quantity": 5000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS10",
                    "quantity": 5000000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: ESSENCE BOOST",
                    "quantity": 250
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: REFRESHMENT",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(523, <ItemUsesModel>{
            "item": "Soul8",
            "displayName": "Deepsea Soul",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword10",
                    "quantity": 2000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows15",
                    "quantity": 2000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands14",
                    "quantity": 2000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull12",
                    "quantity": 50000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagS11",
                    "quantity": 100000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: DUST BUBBLE",
                    "quantity": 300
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: OCTOSODA",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(524, <ItemUsesModel>{
            "item": "Spelunking0",
            "displayName": "Chapter One 'The Fear Within'",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes41",
                    "quantity": 100000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: CHAPTER CHUG",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(525, <ItemUsesModel>{
            "item": "Spelunking1",
            "displayName": "Chapter Two 'Decay Surrounds'",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: DMG OF THE MOON",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(526, <ItemUsesModel>{
            "item": "Spelunking2",
            "displayName": "Chapter Three 'This is Gospel'",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: PAPER PINT",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(527, <ItemUsesModel>{
            "item": "Spelunking5",
            "displayName": "Chapter Six 'Kelp Primeval'",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: CANTEEN READ",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(528, <ItemUsesModel>{
            "item": "SpiA1",
            "displayName": "Leafy Droplet",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants29",
                    "quantity": 5000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM11",
                    "quantity": 3000000
                },
                {
                    "repository": "JewelRepo",
                    "key": "Pure Opal Rhinestone",
                    "quantity": 3000000
                },
                {
                    "repository": "NpcRepo",
                    "key": "Spirit Sungmin: Mind, Body, Soul, Tasks",
                    "quantity": 2500
                }
            ]
        }),
        new ItemUsesBase(529, <ItemUsesModel>{
            "item": "SpiA2",
            "displayName": "Rice Cake",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: RICECAKORADE",
                    "quantity": undefined
                },
                {
                    "repository": "NpcRepo",
                    "key": "Spirit Sungmin: Mind, Body, Soul, Tasks",
                    "quantity": 1000
                }
            ]
        }),
        new ItemUsesBase(530, <ItemUsesModel>{
            "item": "SpiA2b",
            "displayName": "Stacked Rice Cake",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching10",
                    "quantity": 5000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM11",
                    "quantity": 1000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: ENDGAME EFF I",
                    "quantity": 150
                }
            ]
        }),
        new ItemUsesBase(531, <ItemUsesModel>{
            "item": "SpiA3",
            "displayName": "Bamboo",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword8",
                    "quantity": 4000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM11",
                    "quantity": 1200000
                },
                {
                    "repository": "NpcRepo",
                    "key": "Spirit Sungmin: Mind, Body, Soul, Tasks",
                    "quantity": 500
                }
            ]
        }),
        new ItemUsesBase(532, <ItemUsesModel>{
            "item": "SpiA4",
            "displayName": "Leafy Horn",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows13",
                    "quantity": 4000000
                }
            ]
        }),
        new ItemUsesBase(533, <ItemUsesModel>{
            "item": "SpiA5",
            "displayName": "Wooden Aortic Mass",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands12",
                    "quantity": 4000000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: CROPIUS MAPPER",
                    "quantity": 1000
                }
            ]
        }),
        new ItemUsesBase(534, <ItemUsesModel>{
            "item": "SpiB1",
            "displayName": "Leafy Branch",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: GREENLEAF TEA",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(535, <ItemUsesModel>{
            "item": "SpiB2b",
            "displayName": "Dark Lantern",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant35",
                    "quantity": 50
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching11",
                    "quantity": 100000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM12",
                    "quantity": 5000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant35",
                    "quantity": 50
                },
                {
                    "repository": "JewelRepo",
                    "key": "Pure Opal Navette",
                    "quantity": 1000
                },
                {
                    "repository": "JewelRepo",
                    "key": "Deadly Wrath Jewel",
                    "quantity": 1000
                },
                {
                    "repository": "JewelRepo",
                    "key": "North Winds Jewel",
                    "quantity": 1000
                },
                {
                    "repository": "JewelRepo",
                    "key": "Eternal Energy Jewel",
                    "quantity": 1000
                }
            ]
        }),
        new ItemUsesBase(536, <ItemUsesModel>{
            "item": "SpiB3",
            "displayName": "Troll Flower",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes38",
                    "quantity": 10000000
                }
            ]
        }),
        new ItemUsesBase(537, <ItemUsesModel>{
            "item": "SpiB4",
            "displayName": "Chopped Leek",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants30",
                    "quantity": 10000000
                }
            ]
        }),
        new ItemUsesBase(538, <ItemUsesModel>{
            "item": "SpiC1",
            "displayName": "Shattered Ceramic",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts38",
                    "quantity": 10000000
                }
            ]
        }),
        new ItemUsesBase(539, <ItemUsesModel>{
            "item": "SpiC2",
            "displayName": "Eviscerated Chunk",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: GIBBED DRINK",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(540, <ItemUsesModel>{
            "item": "SpiD1",
            "displayName": "Royal Yolk",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools15",
                    "quantity": 5000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM12",
                    "quantity": 1000000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: LO COST MO JADE",
                    "quantity": 2500
                }
            ]
        }),
        new ItemUsesBase(541, <ItemUsesModel>{
            "item": "SpiD2",
            "displayName": "Royal Fabric",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant35",
                    "quantity": 10000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats106",
                    "quantity": 10000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet10",
                    "quantity": 10000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM12",
                    "quantity": 3000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant35",
                    "quantity": 10000000
                }
            ]
        }),
        new ItemUsesBase(542, <ItemUsesModel>{
            "item": "SpiD3",
            "displayName": "Royal Headpiece",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings36",
                    "quantity": 10000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentRings36",
                    "quantity": 10000000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: ROYALE COLA",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(543, <ItemUsesModel>{
            "item": "StampA12",
            "displayName": "Vitality Stamp",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Papua Piggea: Stamp Collecting",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(544, <ItemUsesModel>{
            "item": "StampA3",
            "displayName": "Mana Stamp",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Papua Piggea: Stamp Collecting",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(545, <ItemUsesModel>{
            "item": "StampA5",
            "displayName": "Target Stamp",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Papua Piggea: Stamp Collecting",
                    "quantity": 3
                }
            ]
        }),
        new ItemUsesBase(546, <ItemUsesModel>{
            "item": "StampA8",
            "displayName": "Kapow Stamp",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Papua Piggea: Oinko Boinko",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(547, <ItemUsesModel>{
            "item": "StampC3",
            "displayName": "Crystallin",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Papua Piggea: Crystal Crime Stopper",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(548, <ItemUsesModel>{
            "item": "Starfire",
            "displayName": "Starfire Ore",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagMi8",
                    "quantity": 100000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagMi9",
                    "quantity": 900000
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(549, <ItemUsesModel>{
            "item": "StarfireBar",
            "displayName": "Starfire Bar",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats71",
                    "quantity": 10000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts33",
                    "quantity": 2500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants25",
                    "quantity": 4000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes25",
                    "quantity": 5000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching7",
                    "quantity": 50000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword5",
                    "quantity": 3000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows10",
                    "quantity": 3000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands9",
                    "quantity": 3000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools12",
                    "quantity": 500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs5",
                    "quantity": 5000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats74",
                    "quantity": 20000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts34",
                    "quantity": 10000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants8",
                    "quantity": 5000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes34",
                    "quantity": 3000
                }
            ]
        }),
        new ItemUsesBase(550, <ItemUsesModel>{
            "item": "StoneA3b",
            "displayName": "Armor Upgrade Stone C",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats52",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(551, <ItemUsesModel>{
            "item": "StumpTree",
            "displayName": "Veiny Logs",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "BadgeG2",
                    "quantity": 2000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: ALL FOR KILL",
                    "quantity": 100
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Simple Shippin",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(552, <ItemUsesModel>{
            "item": "TestObj1",
            "displayName": "Wooden Spear",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant10",
                    "quantity": 2
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(553, <ItemUsesModel>{
            "item": "TestObj3",
            "displayName": "Royal Bayonet",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword1",
                    "quantity": 1
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Plan-it Express",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(554, <ItemUsesModel>{
            "item": "TestObj7",
            "displayName": "Steel Axe",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts20",
                    "quantity": 1
                },
                {
                    "repository": "RecipeRepo",
                    "key": "TestObj3",
                    "quantity": 1
                },
                {
                    "repository": "NpcRepo",
                    "key": "Desert Davey: U Cool?",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(555, <ItemUsesModel>{
            "item": "Timecandy1",
            "displayName": "1 HR Time Candy",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "Timecandy2",
                    "quantity": 2
                },
                {
                    "repository": "JewelRepo",
                    "key": "Purple Rhombol",
                    "quantity": 10
                },
                {
                    "repository": "NpcRepo",
                    "key": "Omar Da Ogar: Helping Omar Again",
                    "quantity": 24
                },
                {
                    "repository": "NpcRepo",
                    "key": "Bill Brr: Have a Candy",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(556, <ItemUsesModel>{
            "item": "Timecandy2",
            "displayName": "2 HR Time Candy",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "Timecandy3",
                    "quantity": 2
                },
                {
                    "repository": "NpcRepo",
                    "key": "Omar Da Ogar: Helping Omar Again",
                    "quantity": 10
                },
                {
                    "repository": "NpcRepo",
                    "key": "Bill Brr: Have a Candy",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(557, <ItemUsesModel>{
            "item": "Timecandy3",
            "displayName": "4 HR Time Candy",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "Timecandy4",
                    "quantity": 3
                },
                {
                    "repository": "NpcRepo",
                    "key": "Omar Da Ogar: Helping Omar Again",
                    "quantity": 5
                }
            ]
        }),
        new ItemUsesBase(558, <ItemUsesModel>{
            "item": "Timecandy4",
            "displayName": "12 HR Time Candy",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "Timecandy5",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(559, <ItemUsesModel>{
            "item": "ToiletTree",
            "displayName": "Potty Rolls",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching3",
                    "quantity": 2000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: COOKIN ROADKILL",
                    "quantity": 75
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: PROWESESSARY",
                    "quantity": 20
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: TEA WITH PEA",
                    "quantity": undefined
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Simple Shippin",
                    "quantity": 125
                },
                {
                    "repository": "NpcRepo",
                    "key": "Funguy: Wicked Party Cleanup",
                    "quantity": 100
                }
            ]
        }),
        new ItemUsesBase(560, <ItemUsesModel>{
            "item": "TrapBoxSet1",
            "displayName": "Cardboard Traps",
            "uses": [
                {
                    "repository": "NpcRepo",
                    "key": "Lord of the Hunt: Pelt for the Pelt God",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(561, <ItemUsesModel>{
            "item": "TrapBoxSet10",
            "displayName": "Containment of the Zrgyios",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet11",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(562, <ItemUsesModel>{
            "item": "TrapBoxSet3",
            "displayName": "Wooden Traps",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet4",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(563, <ItemUsesModel>{
            "item": "TrapBoxSet4",
            "displayName": "Natural Traps",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet5",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(564, <ItemUsesModel>{
            "item": "TrapBoxSet5",
            "displayName": "Steel Traps",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet6",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(565, <ItemUsesModel>{
            "item": "TrapBoxSet6",
            "displayName": "Meaty Traps",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet7",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(566, <ItemUsesModel>{
            "item": "TrapBoxSet7",
            "displayName": "Royal Traps",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet8",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(567, <ItemUsesModel>{
            "item": "TrapBoxSet8",
            "displayName": "Egalitarian Traps",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(568, <ItemUsesModel>{
            "item": "TrapBoxSet9",
            "displayName": "Forbidden Traps",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "TrapBoxSet10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(569, <ItemUsesModel>{
            "item": "Tree10",
            "displayName": "Dandielogs",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword6",
                    "quantity": 500000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows11",
                    "quantity": 500000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands10",
                    "quantity": 500000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "Bullet3",
                    "quantity": 100
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs6",
                    "quantity": 2000000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: BIT BY BIT",
                    "quantity": 200
                }
            ]
        }),
        new ItemUsesBase(570, <ItemUsesModel>{
            "item": "Tree11",
            "displayName": "Willow Logs",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats105",
                    "quantity": 3000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet12",
                    "quantity": 3000000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: WILLOW SIPPY",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(571, <ItemUsesModel>{
            "item": "Tree12",
            "displayName": "Bamboo Logs",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes37",
                    "quantity": 2500000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagT10",
                    "quantity": 2000000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: ESSENCE BOOST",
                    "quantity": 500
                }
            ]
        }),
        new ItemUsesBase(572, <ItemUsesModel>{
            "item": "Tree13",
            "displayName": "Effervescent Logs",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts38",
                    "quantity": 10000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword9",
                    "quantity": 10000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows14",
                    "quantity": 10000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands13",
                    "quantity": 10000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet10",
                    "quantity": 10000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagT11",
                    "quantity": 5000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs7",
                    "quantity": 25000000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: ESSENCE BOOST",
                    "quantity": 200
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: DED SAP",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(573, <ItemUsesModel>{
            "item": "Tree14",
            "displayName": "Seaweed Logs",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants32",
                    "quantity": 5000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet13",
                    "quantity": 3000000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagT12",
                    "quantity": 50000000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: FASTER NRG",
                    "quantity": 1000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: SIPPY SEAWEED",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(574, <ItemUsesModel>{
            "item": "Tree7",
            "displayName": "Wispy Lumber",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants21",
                    "quantity": 75000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet7",
                    "quantity": 50000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagT6",
                    "quantity": 30000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: IGNORE OVERDUES",
                    "quantity": 120
                }
            ]
        }),
        new ItemUsesBase(575, <ItemUsesModel>{
            "item": "Tree8",
            "displayName": "Cubed Logs",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts33",
                    "quantity": 400000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet8",
                    "quantity": 100000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagT8",
                    "quantity": 100000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs5",
                    "quantity": 200000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: MATRIX EVOLVED",
                    "quantity": 250
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Cosmic Carrier",
                    "quantity": 300
                }
            ]
        }),
        new ItemUsesBase(576, <ItemUsesModel>{
            "item": "Tree9",
            "displayName": "Maple Logs",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentToolsHatchet9",
                    "quantity": 250000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagT9",
                    "quantity": 900000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: SLABO CRITTERBUG",
                    "quantity": 500
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: MAPLE SYRUP",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(577, <ItemUsesModel>{
            "item": "TreeInterior1",
            "displayName": "Stick",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts23",
                    "quantity": 2000
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 80
                },
                {
                    "repository": "NpcRepo",
                    "key": "Sprout: Sticks and Stone Something Something Bones...",
                    "quantity": 500
                }
            ]
        }),
        new ItemUsesBase(578, <ItemUsesModel>{
            "item": "TreeInterior1b",
            "displayName": "Woodular Circle",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats67",
                    "quantity": 15
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats22",
                    "quantity": 5
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows6",
                    "quantity": 3
                },
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM5",
                    "quantity": 4
                },
                {
                    "repository": "RecipeRepo",
                    "key": "Quest35",
                    "quantity": 2
                },
                {
                    "repository": "JewelRepo",
                    "key": "Sapphire Navette",
                    "quantity": 25
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Down Undelivery",
                    "quantity": 1
                },
                {
                    "repository": "NpcRepo",
                    "key": "Dazey: Literally Physics",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(579, <ItemUsesModel>{
            "item": "TreeInterior2",
            "displayName": "Acorn",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats67",
                    "quantity": 25000
                },
                {
                    "repository": "PostOfficeRepo",
                    "key": "Dudes Next Door",
                    "quantity": 70
                }
            ]
        }),
        new ItemUsesBase(580, <ItemUsesModel>{
            "item": "TrollPart",
            "displayName": "Troll Scales",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats74",
                    "quantity": 50
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts34",
                    "quantity": 25
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants8",
                    "quantity": 15
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes34",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(581, <ItemUsesModel>{
            "item": "Trophy2",
            "displayName": "Lucky Lad",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "Trophy20",
                    "quantity": 75
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPendant30",
                    "quantity": 2
                }
            ]
        }),
        new ItemUsesBase(582, <ItemUsesModel>{
            "item": "Void",
            "displayName": "Void Ore",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagMi6",
                    "quantity": 40000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: SEVERAPURPLE",
                    "quantity": 175
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: VOID VIAL",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(583, <ItemUsesModel>{
            "item": "VoidBar",
            "displayName": "Void Bar",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentHats54",
                    "quantity": 1000
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShirts27",
                    "quantity": 500
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPants21",
                    "quantity": 650
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentShoes22",
                    "quantity": 725
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentTools11",
                    "quantity": 400
                },
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSmithingTabs4",
                    "quantity": 1000
                }
            ]
        }),
        new ItemUsesBase(584, <ItemUsesModel>{
            "item": "W7item0",
            "displayName": "Strung Jewels",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: DMG OF THE SUN",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(585, <ItemUsesModel>{
            "item": "W7item1",
            "displayName": "Strung Jewels",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: KATTLE DA GOAT",
                    "quantity": 10
                }
            ]
        }),
        new ItemUsesBase(586, <ItemUsesModel>{
            "item": "W7item2",
            "displayName": "Strung Jewels",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Kazam Cauldron: CODFREY RULZ OK",
                    "quantity": 20
                }
            ]
        }),
        new ItemUsesBase(587, <ItemUsesModel>{
            "item": "WorshipSkull10",
            "displayName": "Cultist Skull",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull11",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(588, <ItemUsesModel>{
            "item": "WorshipSkull11",
            "displayName": "Crystal Skull of Esquire Vnoze",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull12",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(589, <ItemUsesModel>{
            "item": "WorshipSkull3",
            "displayName": "Horned Skull",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull4",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(590, <ItemUsesModel>{
            "item": "WorshipSkull4",
            "displayName": "Prickle Skull",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull5",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(591, <ItemUsesModel>{
            "item": "WorshipSkull5",
            "displayName": "Manifested Skull",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull6",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(592, <ItemUsesModel>{
            "item": "WorshipSkull6",
            "displayName": "Glauss Skull",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull7",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(593, <ItemUsesModel>{
            "item": "WorshipSkull7",
            "displayName": "Luciferian Skull",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(594, <ItemUsesModel>{
            "item": "WorshipSkull8",
            "displayName": "Slush Skull",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull9",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(595, <ItemUsesModel>{
            "item": "WorshipSkull9",
            "displayName": "Dreadnaught Skull",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "WorshipSkull10",
                    "quantity": 1
                }
            ]
        }),
        new ItemUsesBase(596, <ItemUsesModel>{
            "item": "w7A1",
            "displayName": "Equinox Flesh",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: DOUBLE PAGEY",
                    "quantity": 4000
                }
            ]
        }),
        new ItemUsesBase(597, <ItemUsesModel>{
            "item": "w7A11",
            "displayName": "Crabclaw",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM13",
                    "quantity": 1000000
                }
            ]
        }),
        new ItemUsesBase(598, <ItemUsesModel>{
            "item": "w7A12",
            "displayName": "Guardian Mace",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentPunching12",
                    "quantity": 500000000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: CRABOMAYSE",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(599, <ItemUsesModel>{
            "item": "w7A2",
            "displayName": "Doodlefins",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Quicc Cauldron: SPAPUNKIE",
                    "quantity": 4000
                }
            ]
        }),
        new ItemUsesBase(600, <ItemUsesModel>{
            "item": "w7A3",
            "displayName": "Earl Tail",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentSword10",
                    "quantity": 100000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: WRIGGLE WATER",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(601, <ItemUsesModel>{
            "item": "w7A4",
            "displayName": "Cracked Shell",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentBows15",
                    "quantity": 100000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: DMG OF THE SOUL",
                    "quantity": 4000
                }
            ]
        }),
        new ItemUsesBase(602, <ItemUsesModel>{
            "item": "w7A5",
            "displayName": "Scaled Fragment",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "EquipmentWands14",
                    "quantity": 100000
                },
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: SCALE ON ICE",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(603, <ItemUsesModel>{
            "item": "w7A6",
            "displayName": "Clammy Chunk",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM13",
                    "quantity": 1000
                }
            ]
        }),
        new ItemUsesBase(604, <ItemUsesModel>{
            "item": "w7A8",
            "displayName": "Pufferflesh",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "High-IQ Cauldron: TACHYON BUBBLE",
                    "quantity": 4000
                }
            ]
        }),
        new ItemUsesBase(605, <ItemUsesModel>{
            "item": "w7A9",
            "displayName": "Demonflesh",
            "uses": [
                {
                    "repository": "RecipeRepo",
                    "key": "MaxCapBagM13",
                    "quantity": 200000
                }
            ]
        }),
        new ItemUsesBase(606, <ItemUsesModel>{
            "item": "w7B12b",
            "displayName": "Pirate Ship Figurine",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Vials: SHIPINABOTTLE",
                    "quantity": undefined
                }
            ]
        }),
        new ItemUsesBase(607, <ItemUsesModel>{
            "item": "w7B2",
            "displayName": "Bubble N Chains",
            "uses": [
                {
                    "repository": "BubbleRepo",
                    "key": "Power Cauldron: ROYAL RICHES",
                    "quantity": 10000
                }
            ]
        })    
]
}
