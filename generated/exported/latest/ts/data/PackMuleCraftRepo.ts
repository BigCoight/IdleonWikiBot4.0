import { PackMuleCraftModel } from '../model/packMuleCraftModel';
import { PackMulePartModel } from '../model/packMulePartModel';

export class PackMuleCraftBase { constructor(public index: number, public data: PackMuleCraftModel) { } }



export const initPackMuleCraftRepo = () => {
    return [    
        new PackMuleCraftBase(0, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 1,
            "item": "EquipmentWands1",
            "smithing": 1,
            "materials": [
                {
                    "item": "Grasslands3",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(1, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 2,
            "item": "EquipmentShirts1",
            "smithing": 1,
            "materials": [
                {
                    "item": "CraftMat1",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(2, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 3,
            "item": "EquipmentBows1",
            "smithing": 1,
            "materials": [
                {
                    "item": "Grasslands3",
                    "quantity": 1
                }
            ],
            "reaches": 1
        }),
        new PackMuleCraftBase(3, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 4,
            "item": "TestObj1",
            "smithing": 1,
            "materials": [
                {
                    "item": "Grasslands3",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(4, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 5,
            "item": "EquipmentPunching1",
            "smithing": 1,
            "materials": [
                {
                    "item": "CraftMat2",
                    "quantity": 1
                },
                {
                    "item": "CraftMat3",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(5, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 6,
            "item": "NPCtoken41",
            "smithing": 1,
            "materials": [
                {
                    "item": "NPCtoken33",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken37",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(6, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 7,
            "item": "OilBarrel5",
            "smithing": 4,
            "materials": [
                {
                    "item": "OilBarrel1",
                    "quantity": 1
                },
                {
                    "item": "Leaf1",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(7, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 8,
            "item": "Timecandy2",
            "smithing": 60,
            "materials": [
                {
                    "item": "Timecandy1",
                    "quantity": 2
                }
            ],
            "reaches": 2
        }),
        new PackMuleCraftBase(8, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 9,
            "item": "NPCtoken39",
            "smithing": 1,
            "materials": [
                {
                    "item": "NPCtoken31",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken32",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken34",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(9, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 10,
            "item": "NPCtoken40",
            "smithing": 2,
            "materials": [
                {
                    "item": "NPCtoken35",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken36",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken38",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(10, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 11,
            "item": "NPCtoken1",
            "smithing": 1,
            "materials": [
                {
                    "item": "NPCtoken5",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken6",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken4",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken9",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(11, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 12,
            "item": "EquipmentHats1",
            "smithing": 1,
            "materials": [
                {
                    "item": "Grasslands1",
                    "quantity": 4
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(12, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 13,
            "item": "NPCtoken3",
            "smithing": 1,
            "materials": [
                {
                    "item": "Quest9",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken15",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken12",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken14",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(13, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 14,
            "item": "NPCtoken2",
            "smithing": 1,
            "materials": [
                {
                    "item": "NPCtoken10",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken11",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken13",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken7",
                    "quantity": 1
                }
            ],
            "reaches": 3
        }),
        new PackMuleCraftBase(14, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 15,
            "item": "Peanut",
            "smithing": 5,
            "materials": [
                {
                    "item": "FoodHealth3",
                    "quantity": 2
                },
                {
                    "item": "Copper",
                    "quantity": 1
                },
                {
                    "item": "BirchTree",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(15, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 16,
            "item": "NPCtoken28",
            "smithing": 30,
            "materials": [
                {
                    "item": "NPCtoken16",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken17",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken18",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken19",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(16, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 17,
            "item": "NPCtoken30",
            "smithing": 30,
            "materials": [
                {
                    "item": "NPCtoken24",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken25",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken26",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken23",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(17, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 18,
            "item": "NPCtoken29",
            "smithing": 30,
            "materials": [
                {
                    "item": "NPCtoken20",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken21",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken22",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken27",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(18, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 19,
            "item": "Timecandy3",
            "smithing": 60,
            "materials": [
                {
                    "item": "Timecandy2",
                    "quantity": 2
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(19, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 20,
            "item": "EquipmentPants1",
            "smithing": 2,
            "materials": [
                {
                    "item": "Grasslands2",
                    "quantity": 6
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(20, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 21,
            "item": "EquipmentToolsHatchet3",
            "smithing": 3,
            "materials": [
                {
                    "item": "OakTree",
                    "quantity": 6
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(21, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 22,
            "item": "TrapBoxSet2",
            "smithing": 16,
            "materials": [
                {
                    "item": "Critter1A",
                    "quantity": 1
                },
                {
                    "item": "Refinery1",
                    "quantity": 5
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(22, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 23,
            "item": "FoodCatch1",
            "smithing": 24,
            "materials": [
                {
                    "item": "Bug2",
                    "quantity": 5
                },
                {
                    "item": "FoodHealth6",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(23, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 24,
            "item": "FoodMining1",
            "smithing": 2,
            "materials": [
                {
                    "item": "Iron",
                    "quantity": 5
                },
                {
                    "item": "FoodPotMana1",
                    "quantity": 2
                }
            ],
            "reaches": 4
        }),
        new PackMuleCraftBase(24, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 25,
            "item": "FoodFish1",
            "smithing": 24,
            "materials": [
                {
                    "item": "Fish2",
                    "quantity": 5
                },
                {
                    "item": "FoodPotOr2",
                    "quantity": 2
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(25, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 26,
            "item": "MaxCapBagM5",
            "smithing": 30,
            "materials": [
                {
                    "item": "Sewers1b",
                    "quantity": 3
                },
                {
                    "item": "TreeInterior1b",
                    "quantity": 4
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(26, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 27,
            "item": "BadgeI1",
            "smithing": 1,
            "materials": [
                {
                    "item": "NPCtoken39",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken40",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken41",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(27, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 28,
            "item": "EquipmentTools2",
            "smithing": 3,
            "materials": [
                {
                    "item": "Copper",
                    "quantity": 8
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(28, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 29,
            "item": "Quest35",
            "smithing": 17,
            "materials": [
                {
                    "item": "TreeInterior1b",
                    "quantity": 2
                },
                {
                    "item": "PureWater",
                    "quantity": 5
                },
                {
                    "item": "InvBag105",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(29, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 30,
            "item": "FoodChoppin1",
            "smithing": 1,
            "materials": [
                {
                    "item": "JungleTree",
                    "quantity": 6
                },
                {
                    "item": "FoodPotRe1",
                    "quantity": 3
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(30, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 31,
            "item": "BadgeG1",
            "smithing": 1,
            "materials": [
                {
                    "item": "NPCtoken1",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken2",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken3",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(31, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 32,
            "item": "BadgeD1",
            "smithing": 30,
            "materials": [
                {
                    "item": "NPCtoken28",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken29",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken30",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(32, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 33,
            "item": "Timecandy4",
            "smithing": 60,
            "materials": [
                {
                    "item": "Timecandy3",
                    "quantity": 3
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(33, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 34,
            "item": "MaxCapBagF4",
            "smithing": 28,
            "materials": [
                {
                    "item": "FoodG3",
                    "quantity": 9
                },
                {
                    "item": "DesertA3b",
                    "quantity": 4
                }
            ],
            "reaches": 5
        }),
        new PackMuleCraftBase(34, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 35,
            "item": "FoodG13",
            "smithing": 80,
            "materials": [
                {
                    "item": "FoodG4",
                    "quantity": 1
                },
                {
                    "item": "FoodG10",
                    "quantity": 1
                },
                {
                    "item": "GalaxyC1b",
                    "quantity": 1
                },
                {
                    "item": "DesertC2b",
                    "quantity": 10
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(35, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 36,
            "item": "EquipmentHats15",
            "smithing": 4,
            "materials": [
                {
                    "item": "Grasslands2",
                    "quantity": 20
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(36, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 37,
            "item": "Bullet",
            "smithing": 16,
            "materials": [
                {
                    "item": "ForestTree",
                    "quantity": 10
                },
                {
                    "item": "Bug1",
                    "quantity": 10
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(37, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 38,
            "item": "EquipmentShoes9",
            "smithing": 6,
            "materials": [
                {
                    "item": "Grasslands3",
                    "quantity": 12
                },
                {
                    "item": "CraftMat1",
                    "quantity": 10
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(38, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 39,
            "item": "TrapBoxSet3",
            "smithing": 29,
            "materials": [
                {
                    "item": "Critter2A",
                    "quantity": 2
                },
                {
                    "item": "Refinery1",
                    "quantity": 20
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(39, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 40,
            "item": "Timecandy5",
            "smithing": 60,
            "materials": [
                {
                    "item": "Timecandy4",
                    "quantity": 2
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(40, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 41,
            "item": "EquipmentPendant34",
            "smithing": 1,
            "materials": [
                {
                    "item": "EquipmentPendant19",
                    "quantity": 1
                },
                {
                    "item": "CopperBar",
                    "quantity": 25
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(41, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 42,
            "item": "EquipmentShoes1",
            "smithing": 10,
            "materials": [
                {
                    "item": "CopperBar",
                    "quantity": 30
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(42, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 43,
            "item": "ResetCompletedS",
            "smithing": 28,
            "materials": [
                {
                    "item": "ResetFrag",
                    "quantity": 25
                },
                {
                    "item": "PureWater",
                    "quantity": 5
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(43, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 44,
            "item": "Quest68",
            "smithing": 38,
            "materials": [
                {
                    "item": "SnowA2",
                    "quantity": 5
                },
                {
                    "item": "SnowB5",
                    "quantity": 20
                },
                {
                    "item": "IronBar",
                    "quantity": 5
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(44, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 45,
            "item": "EquipmentPendant27",
            "smithing": 38,
            "materials": [
                {
                    "item": "EquipmentPendant20",
                    "quantity": 1
                },
                {
                    "item": "PureWater",
                    "quantity": 30
                }
            ],
            "reaches": 6
        }),
        new PackMuleCraftBase(45, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 46,
            "item": "EquipmentHats64",
            "smithing": 19,
            "materials": [
                {
                    "item": "DesertA3b",
                    "quantity": 5
                },
                {
                    "item": "PureWater",
                    "quantity": 20
                },
                {
                    "item": "Quest35",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(46, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 47,
            "item": "EquipmentPants20",
            "smithing": 37,
            "materials": [
                {
                    "item": "EfauntDrop1",
                    "quantity": 7
                },
                {
                    "item": "Hgg",
                    "quantity": 3
                },
                {
                    "item": "PureWater",
                    "quantity": 25
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(47, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 48,
            "item": "EquipmentPendant17",
            "smithing": 25,
            "materials": [
                {
                    "item": "Quest29",
                    "quantity": 4
                },
                {
                    "item": "Quest17",
                    "quantity": 10
                },
                {
                    "item": "PureWater",
                    "quantity": 25
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(48, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 49,
            "item": "EquipmentPunching2",
            "smithing": 4,
            "materials": [
                {
                    "item": "Copper",
                    "quantity": 20
                },
                {
                    "item": "CraftMat5",
                    "quantity": 20
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(49, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 50,
            "item": "EquipmentShirts26",
            "smithing": 39,
            "materials": [
                {
                    "item": "EfauntDrop1",
                    "quantity": 10
                },
                {
                    "item": "MidnightCookie",
                    "quantity": 10
                },
                {
                    "item": "PureWater",
                    "quantity": 25
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(50, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 51,
            "item": "EquipmentPendant25",
            "smithing": 52,
            "materials": [
                {
                    "item": "EquipmentPendant24",
                    "quantity": 1
                },
                {
                    "item": "Chiz1",
                    "quantity": 15
                },
                {
                    "item": "Chiz0",
                    "quantity": 30
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(51, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 52,
            "item": "MaxCapBag7",
            "smithing": 3,
            "materials": [
                {
                    "item": "OakTree",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(52, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 53,
            "item": "MaxCapBag1",
            "smithing": 3,
            "materials": [
                {
                    "item": "Copper",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(53, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 54,
            "item": "MaxCapBagFi5",
            "smithing": 35,
            "materials": [
                {
                    "item": "Critter3A",
                    "quantity": 4
                },
                {
                    "item": "Refinery1",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(54, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 55,
            "item": "BulletB",
            "smithing": 20,
            "materials": [
                {
                    "item": "Gold",
                    "quantity": 15
                },
                {
                    "item": "Bullet",
                    "quantity": 2
                }
            ],
            "reaches": 7
        }),
        new PackMuleCraftBase(55, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 56,
            "item": "EquipmentPendant30",
            "smithing": 80,
            "materials": [
                {
                    "item": "EquipmentPendant25",
                    "quantity": 1
                },
                {
                    "item": "EquipmentPendant29",
                    "quantity": 1
                },
                {
                    "item": "KrukPart2",
                    "quantity": 10
                },
                {
                    "item": "Trophy2",
                    "quantity": 2
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(56, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 57,
            "item": "MaxCapBag8",
            "smithing": 5,
            "materials": [
                {
                    "item": "FoodHealth1",
                    "quantity": 30
                },
                {
                    "item": "FoodHealth3",
                    "quantity": 20
                },
                {
                    "item": "Copper",
                    "quantity": 10
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(57, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 58,
            "item": "EquipmentHats17",
            "smithing": 6,
            "materials": [
                {
                    "item": "Copper",
                    "quantity": 20
                },
                {
                    "item": "Grasslands3",
                    "quantity": 40
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(58, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 59,
            "item": "EquipmentPants3",
            "smithing": 14,
            "materials": [
                {
                    "item": "IronBar",
                    "quantity": 10
                },
                {
                    "item": "CraftMat6",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(59, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 60,
            "item": "EquipmentHats18",
            "smithing": 12,
            "materials": [
                {
                    "item": "IronBar",
                    "quantity": 20
                },
                {
                    "item": "Forest1",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(60, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 61,
            "item": "FoodWorship1",
            "smithing": 36,
            "materials": [
                {
                    "item": "Soul2",
                    "quantity": 70
                },
                {
                    "item": "PureWater",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(61, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 62,
            "item": "Trophy20",
            "smithing": 45,
            "materials": [
                {
                    "item": "Trophy2",
                    "quantity": 75
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(62, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 63,
            "item": "EquipmentShirts2",
            "smithing": 3,
            "materials": [
                {
                    "item": "EquipmentShirts1",
                    "quantity": 1
                },
                {
                    "item": "Grasslands1",
                    "quantity": 25
                },
                {
                    "item": "OakTree",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(63, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 64,
            "item": "TrapBoxSet4",
            "smithing": 40,
            "materials": [
                {
                    "item": "Critter4A",
                    "quantity": 5
                },
                {
                    "item": "Refinery1",
                    "quantity": 50
                },
                {
                    "item": "TrapBoxSet3",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(64, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 65,
            "item": "EquipmentShirts12",
            "smithing": 13,
            "materials": [
                {
                    "item": "IronBar",
                    "quantity": 25
                },
                {
                    "item": "JungleTree",
                    "quantity": 60
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(65, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 66,
            "item": "Quest36",
            "smithing": 21,
            "materials": [
                {
                    "item": "Quest37",
                    "quantity": 1
                },
                {
                    "item": "GoldBar",
                    "quantity": 80
                },
                {
                    "item": "DesertC2b",
                    "quantity": 5
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(66, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 67,
            "item": "TrapBoxSet5",
            "smithing": 46,
            "materials": [
                {
                    "item": "Critter6A",
                    "quantity": 6
                },
                {
                    "item": "TrapBoxSet4",
                    "quantity": 1
                },
                {
                    "item": "PureWater2",
                    "quantity": 5
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(67, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 68,
            "item": "MaxCapBagM2",
            "smithing": 6,
            "materials": [
                {
                    "item": "CraftMat1",
                    "quantity": 50
                },
                {
                    "item": "Grasslands2",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(68, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 69,
            "item": "EquipmentRings2",
            "smithing": 11,
            "materials": [
                {
                    "item": "CopperBar",
                    "quantity": 100
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(69, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 70,
            "item": "EquipmentTools3",
            "smithing": 13,
            "materials": [
                {
                    "item": "Iron",
                    "quantity": 100
                }
            ],
            "reaches": 8
        }),
        new PackMuleCraftBase(70, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 71,
            "item": "FoodTrapping1",
            "smithing": 36,
            "materials": [
                {
                    "item": "Critter2",
                    "quantity": 100
                },
                {
                    "item": "PureWater",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(71, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 72,
            "item": "DNAgun1",
            "smithing": 55,
            "materials": [
                {
                    "item": "DesertC2b",
                    "quantity": 100
                },
                {
                    "item": "DNAgun0",
                    "quantity": 5
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(72, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 73,
            "item": "EquipmentHats3",
            "smithing": 10,
            "materials": [
                {
                    "item": "EquipmentHats17",
                    "quantity": 1
                },
                {
                    "item": "IronBar",
                    "quantity": 15
                },
                {
                    "item": "CraftMat1",
                    "quantity": 40
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(73, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 74,
            "item": "EquipmentHats16",
            "smithing": 10,
            "materials": [
                {
                    "item": "EquipmentHats17",
                    "quantity": 1
                },
                {
                    "item": "IronBar",
                    "quantity": 15
                },
                {
                    "item": "BirchTree",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(74, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 75,
            "item": "DNAgun2",
            "smithing": 60,
            "materials": [
                {
                    "item": "SnowB2a",
                    "quantity": 30
                },
                {
                    "item": "DNAgun1",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(75, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 76,
            "item": "EquipmentShirts25",
            "smithing": 5,
            "materials": [
                {
                    "item": "EquipmentShirts1",
                    "quantity": 1
                },
                {
                    "item": "Grasslands4",
                    "quantity": 40
                },
                {
                    "item": "BirchTree",
                    "quantity": 100
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(76, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 77,
            "item": "EquipmentShirts11",
            "smithing": 7,
            "materials": [
                {
                    "item": "Copper",
                    "quantity": 25
                },
                {
                    "item": "CraftMat5",
                    "quantity": 120
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(77, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 78,
            "item": "EquipmentShirts24",
            "smithing": 7,
            "materials": [
                {
                    "item": "EquipmentShirts16",
                    "quantity": 1
                },
                {
                    "item": "EquipmentShirts1",
                    "quantity": 1
                },
                {
                    "item": "CraftMat1",
                    "quantity": 150
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(78, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 79,
            "item": "InvBag102",
            "smithing": 8,
            "materials": [
                {
                    "item": "EquipmentShirts16",
                    "quantity": 2
                },
                {
                    "item": "EquipmentHats6",
                    "quantity": 2
                },
                {
                    "item": "Grasslands1",
                    "quantity": 150
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(79, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 80,
            "item": "EquipmentHats20",
            "smithing": 10,
            "materials": [
                {
                    "item": "EquipmentHats17",
                    "quantity": 1
                },
                {
                    "item": "IronBar",
                    "quantity": 15
                },
                {
                    "item": "Copper",
                    "quantity": 80
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(80, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 81,
            "item": "EquipmentWands2",
            "smithing": 12,
            "materials": [
                {
                    "item": "Jungle1",
                    "quantity": 125
                },
                {
                    "item": "CopperBar",
                    "quantity": 30
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(81, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 82,
            "item": "EquipmentPants2",
            "smithing": 8,
            "materials": [
                {
                    "item": "CopperBar",
                    "quantity": 10
                },
                {
                    "item": "OakTree",
                    "quantity": 150
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(82, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 83,
            "item": "EquipmentShoes7",
            "smithing": 11,
            "materials": [
                {
                    "item": "EquipmentShoes1",
                    "quantity": 1
                },
                {
                    "item": "Jungle1",
                    "quantity": 100
                },
                {
                    "item": "JungleTree",
                    "quantity": 40
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(83, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 84,
            "item": "MaxCapBagB1",
            "smithing": 9,
            "materials": [
                {
                    "item": "Bug1",
                    "quantity": 180
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(84, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 85,
            "item": "MaxCapBagFi1",
            "smithing": 9,
            "materials": [
                {
                    "item": "Fish1",
                    "quantity": 180
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(85, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 86,
            "item": "EquipmentToolsHatchet1",
            "smithing": 14,
            "materials": [
                {
                    "item": "JungleTree",
                    "quantity": 200
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(86, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 87,
            "item": "MaxCapBagTr1",
            "smithing": 15,
            "materials": [
                {
                    "item": "Critter1",
                    "quantity": 200
                },
                {
                    "item": "Refinery1",
                    "quantity": 3
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(87, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 88,
            "item": "MaxCapBagS1",
            "smithing": 15,
            "materials": [
                {
                    "item": "Soul1",
                    "quantity": 200
                },
                {
                    "item": "Refinery1",
                    "quantity": 3
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(88, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 89,
            "item": "EquipmentHats8",
            "smithing": 5,
            "materials": [
                {
                    "item": "BirchTree",
                    "quantity": 100
                },
                {
                    "item": "Iron",
                    "quantity": 50
                },
                {
                    "item": "OilBarrel1",
                    "quantity": 60
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(89, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 90,
            "item": "EquipmentHats21",
            "smithing": 12,
            "materials": [
                {
                    "item": "EquipmentHats17",
                    "quantity": 1
                },
                {
                    "item": "IronBar",
                    "quantity": 150
                }
            ],
            "reaches": 9
        }),
        new PackMuleCraftBase(90, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 91,
            "item": "EquipmentPants18",
            "smithing": 12,
            "materials": [
                {
                    "item": "EquipmentPants1",
                    "quantity": 3
                },
                {
                    "item": "Iron",
                    "quantity": 200
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(91, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 92,
            "item": "EquipmentBows3",
            "smithing": 12,
            "materials": [
                {
                    "item": "Jungle1",
                    "quantity": 125
                },
                {
                    "item": "BirchTree",
                    "quantity": 100
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(92, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 93,
            "item": "TestObj7",
            "smithing": 12,
            "materials": [
                {
                    "item": "Jungle1",
                    "quantity": 125
                },
                {
                    "item": "CraftMat5",
                    "quantity": 125
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(93, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 94,
            "item": "WorshipSkull2",
            "smithing": 16,
            "materials": [
                {
                    "item": "Soul1",
                    "quantity": 250
                },
                {
                    "item": "Refinery1",
                    "quantity": 5
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(94, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 95,
            "item": "EquipmentHats52",
            "smithing": 43,
            "materials": [
                {
                    "item": "EquipmentPants19",
                    "quantity": 1
                },
                {
                    "item": "EfauntDrop1",
                    "quantity": 20
                },
                {
                    "item": "StoneA3b",
                    "quantity": 2
                },
                {
                    "item": "Quest36",
                    "quantity": 3
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(95, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 96,
            "item": "EquipmentPendant10",
            "smithing": 10,
            "materials": [
                {
                    "item": "EquipmentBows1",
                    "quantity": 1
                },
                {
                    "item": "EquipmentWands1",
                    "quantity": 1
                },
                {
                    "item": "TestObj1",
                    "quantity": 2
                },
                {
                    "item": "CraftMat1",
                    "quantity": 300
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(96, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 97,
            "item": "EquipmentPendant16",
            "smithing": 28,
            "materials": [
                {
                    "item": "EquipmentPendant10",
                    "quantity": 1
                },
                {
                    "item": "DesertA1b",
                    "quantity": 4
                },
                {
                    "item": "PureWater",
                    "quantity": 20
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(97, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 98,
            "item": "DNAgun3",
            "smithing": 65,
            "materials": [
                {
                    "item": "GalaxyA2b",
                    "quantity": 200
                },
                {
                    "item": "DNAgun2",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(98, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 99,
            "item": "EquipmentPendant26",
            "smithing": 25,
            "materials": [
                {
                    "item": "EquipmentPendant16",
                    "quantity": 1
                },
                {
                    "item": "PureWater",
                    "quantity": 25
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(99, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 100,
            "item": "FishingRod2",
            "smithing": 10,
            "materials": [
                {
                    "item": "CopperBar",
                    "quantity": 200
                },
                {
                    "item": "Fish1",
                    "quantity": 180
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(100, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 101,
            "item": "BadgeD3",
            "smithing": 30,
            "materials": [
                {
                    "item": "EquipmentHats52",
                    "quantity": 1
                },
                {
                    "item": "EquipmentPendant14",
                    "quantity": 1
                },
                {
                    "item": "Hgg",
                    "quantity": 13
                },
                {
                    "item": "DesertC2b",
                    "quantity": 100
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(101, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 102,
            "item": "EquipmentSmithingTabs2",
            "smithing": 15,
            "materials": [
                {
                    "item": "IronBar",
                    "quantity": 100
                },
                {
                    "item": "CraftMat7",
                    "quantity": 100
                },
                {
                    "item": "JungleTree",
                    "quantity": 100
                },
                {
                    "item": "Forest3",
                    "quantity": 100
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(102, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 103,
            "item": "EquipmentRings29",
            "smithing": 45,
            "materials": [
                {
                    "item": "EquipmentRings13",
                    "quantity": 1
                },
                {
                    "item": "EquipmentKeychain24",
                    "quantity": 1
                },
                {
                    "item": "PureWater2",
                    "quantity": 20
                },
                {
                    "item": "Refinery3",
                    "quantity": 400
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(103, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 104,
            "item": "MaxCapBagB2",
            "smithing": 15,
            "materials": [
                {
                    "item": "Bug2",
                    "quantity": 425
                },
                {
                    "item": "PureWater",
                    "quantity": 2
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(104, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 105,
            "item": "MaxCapBagFi2",
            "smithing": 15,
            "materials": [
                {
                    "item": "Fish2",
                    "quantity": 425
                },
                {
                    "item": "PureWater",
                    "quantity": 2
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(105, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 106,
            "item": "PeanutG",
            "smithing": 18,
            "materials": [
                {
                    "item": "Peanut",
                    "quantity": 100
                },
                {
                    "item": "GoldBar",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(106, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 107,
            "item": "EquipmentRings28",
            "smithing": 45,
            "materials": [
                {
                    "item": "EquipmentRings13",
                    "quantity": 1
                },
                {
                    "item": "MidnightCookie",
                    "quantity": 30
                },
                {
                    "item": "PureWater2",
                    "quantity": 20
                },
                {
                    "item": "Refinery3",
                    "quantity": 400
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(107, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 108,
            "item": "EquipmentBows5",
            "smithing": 17,
            "materials": [
                {
                    "item": "EquipmentBows3",
                    "quantity": 1
                },
                {
                    "item": "GoldBar",
                    "quantity": 250
                },
                {
                    "item": "PureWater",
                    "quantity": 8
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(108, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 109,
            "item": "MaxCapBag2",
            "smithing": 14,
            "materials": [
                {
                    "item": "Iron",
                    "quantity": 500
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(109, <PackMuleCraftModel>{
            "list": "Fewest Materials",
            "order": 110,
            "item": "MaxCapBag9",
            "smithing": 15,
            "materials": [
                {
                    "item": "BirchTree",
                    "quantity": 500
                }
            ],
            "reaches": 10
        }),
        new PackMuleCraftBase(110, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 1,
            "item": "EquipmentWands1",
            "smithing": 1,
            "materials": [
                {
                    "item": "Grasslands3",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(111, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 2,
            "item": "EquipmentShirts1",
            "smithing": 1,
            "materials": [
                {
                    "item": "CraftMat1",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(112, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 3,
            "item": "EquipmentBows1",
            "smithing": 1,
            "materials": [
                {
                    "item": "Grasslands3",
                    "quantity": 1
                }
            ],
            "reaches": 1
        }),
        new PackMuleCraftBase(113, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 4,
            "item": "TestObj1",
            "smithing": 1,
            "materials": [
                {
                    "item": "Grasslands3",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(114, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 5,
            "item": "EquipmentPunching1",
            "smithing": 1,
            "materials": [
                {
                    "item": "CraftMat2",
                    "quantity": 1
                },
                {
                    "item": "CraftMat3",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(115, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 6,
            "item": "NPCtoken41",
            "smithing": 1,
            "materials": [
                {
                    "item": "NPCtoken33",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken37",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(116, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 7,
            "item": "NPCtoken39",
            "smithing": 1,
            "materials": [
                {
                    "item": "NPCtoken31",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken32",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken34",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(117, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 8,
            "item": "NPCtoken1",
            "smithing": 1,
            "materials": [
                {
                    "item": "NPCtoken5",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken6",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken4",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken9",
                    "quantity": 1
                }
            ],
            "reaches": 2
        }),
        new PackMuleCraftBase(118, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 9,
            "item": "EquipmentHats1",
            "smithing": 1,
            "materials": [
                {
                    "item": "Grasslands1",
                    "quantity": 4
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(119, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 10,
            "item": "NPCtoken3",
            "smithing": 1,
            "materials": [
                {
                    "item": "Quest9",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken15",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken12",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken14",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(120, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 11,
            "item": "NPCtoken2",
            "smithing": 1,
            "materials": [
                {
                    "item": "NPCtoken10",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken11",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken13",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken7",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(121, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 12,
            "item": "NPCtoken40",
            "smithing": 2,
            "materials": [
                {
                    "item": "NPCtoken35",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken36",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken38",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(122, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 13,
            "item": "BadgeI1",
            "smithing": 1,
            "materials": [
                {
                    "item": "NPCtoken39",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken40",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken41",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(123, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 14,
            "item": "FoodChoppin1",
            "smithing": 1,
            "materials": [
                {
                    "item": "JungleTree",
                    "quantity": 6
                },
                {
                    "item": "FoodPotRe1",
                    "quantity": 3
                }
            ],
            "reaches": 3
        }),
        new PackMuleCraftBase(124, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 15,
            "item": "BadgeG1",
            "smithing": 1,
            "materials": [
                {
                    "item": "NPCtoken1",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken2",
                    "quantity": 1
                },
                {
                    "item": "NPCtoken3",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(125, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 16,
            "item": "EquipmentPendant34",
            "smithing": 1,
            "materials": [
                {
                    "item": "EquipmentPendant19",
                    "quantity": 1
                },
                {
                    "item": "CopperBar",
                    "quantity": 25
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(126, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 17,
            "item": "EquipmentHats53",
            "smithing": 36,
            "materials": [
                {
                    "item": "Critter1",
                    "quantity": 5000
                },
                {
                    "item": "DementiaBar",
                    "quantity": 300
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(127, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 18,
            "item": "EquipmentHats54",
            "smithing": 43,
            "materials": [
                {
                    "item": "EquipmentHats53",
                    "quantity": 1
                },
                {
                    "item": "Refinery3",
                    "quantity": 500
                },
                {
                    "item": "VoidBar",
                    "quantity": 1000
                },
                {
                    "item": "PureWater2",
                    "quantity": 5
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(128, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 19,
            "item": "EquipmentHats68",
            "smithing": 50,
            "materials": [
                {
                    "item": "EquipmentHats54",
                    "quantity": 1
                },
                {
                    "item": "Chiz0",
                    "quantity": 25
                },
                {
                    "item": "SnowC5",
                    "quantity": 1000
                },
                {
                    "item": "Refinery5",
                    "quantity": 100
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(129, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 20,
            "item": "BadgeI3",
            "smithing": 1,
            "materials": [
                {
                    "item": "EquipmentHats68",
                    "quantity": 1
                },
                {
                    "item": "EquipmentRings23",
                    "quantity": 1
                },
                {
                    "item": "Refinery6",
                    "quantity": 10
                },
                {
                    "item": "SnowC4a",
                    "quantity": 60
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(130, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 21,
            "item": "Peanut",
            "smithing": 5,
            "materials": [
                {
                    "item": "FoodHealth3",
                    "quantity": 2
                },
                {
                    "item": "Copper",
                    "quantity": 1
                },
                {
                    "item": "BirchTree",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(131, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 22,
            "item": "PeanutG",
            "smithing": 18,
            "materials": [
                {
                    "item": "Peanut",
                    "quantity": 100
                },
                {
                    "item": "GoldBar",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(132, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 23,
            "item": "BadgeG3",
            "smithing": 1,
            "materials": [
                {
                    "item": "EquipmentBows4",
                    "quantity": 1
                },
                {
                    "item": "PeanutG",
                    "quantity": 30
                },
                {
                    "item": "Sewers1b",
                    "quantity": 12
                },
                {
                    "item": "Cutter",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(133, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 24,
            "item": "EquipmentPants1",
            "smithing": 2,
            "materials": [
                {
                    "item": "Grasslands2",
                    "quantity": 6
                }
            ],
            "reaches": 4
        }),
        new PackMuleCraftBase(134, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 25,
            "item": "FoodMining1",
            "smithing": 2,
            "materials": [
                {
                    "item": "Iron",
                    "quantity": 5
                },
                {
                    "item": "FoodPotMana1",
                    "quantity": 2
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(135, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 26,
            "item": "BadgeI2",
            "smithing": 2,
            "materials": [
                {
                    "item": "Soul4",
                    "quantity": 12500
                },
                {
                    "item": "Critter8A",
                    "quantity": 4
                },
                {
                    "item": "Quest58",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(136, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 27,
            "item": "EquipmentToolsHatchet3",
            "smithing": 3,
            "materials": [
                {
                    "item": "OakTree",
                    "quantity": 6
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(137, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 28,
            "item": "EquipmentTools2",
            "smithing": 3,
            "materials": [
                {
                    "item": "Copper",
                    "quantity": 8
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(138, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 29,
            "item": "MaxCapBag7",
            "smithing": 3,
            "materials": [
                {
                    "item": "OakTree",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(139, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 30,
            "item": "MaxCapBag1",
            "smithing": 3,
            "materials": [
                {
                    "item": "Copper",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(140, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 31,
            "item": "EquipmentShirts2",
            "smithing": 3,
            "materials": [
                {
                    "item": "EquipmentShirts1",
                    "quantity": 1
                },
                {
                    "item": "Grasslands1",
                    "quantity": 25
                },
                {
                    "item": "OakTree",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(141, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 32,
            "item": "OilBarrel5",
            "smithing": 4,
            "materials": [
                {
                    "item": "OilBarrel1",
                    "quantity": 1
                },
                {
                    "item": "Leaf1",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(142, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 33,
            "item": "EquipmentHats15",
            "smithing": 4,
            "materials": [
                {
                    "item": "Grasslands2",
                    "quantity": 20
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(143, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 34,
            "item": "EquipmentPunching2",
            "smithing": 4,
            "materials": [
                {
                    "item": "Copper",
                    "quantity": 20
                },
                {
                    "item": "CraftMat5",
                    "quantity": 20
                }
            ],
            "reaches": 5
        }),
        new PackMuleCraftBase(144, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 35,
            "item": "MaxCapBag8",
            "smithing": 5,
            "materials": [
                {
                    "item": "FoodHealth1",
                    "quantity": 30
                },
                {
                    "item": "FoodHealth3",
                    "quantity": 20
                },
                {
                    "item": "Copper",
                    "quantity": 10
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(145, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 36,
            "item": "EquipmentShirts25",
            "smithing": 5,
            "materials": [
                {
                    "item": "EquipmentShirts1",
                    "quantity": 1
                },
                {
                    "item": "Grasslands4",
                    "quantity": 40
                },
                {
                    "item": "BirchTree",
                    "quantity": 100
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(146, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 37,
            "item": "EquipmentHats8",
            "smithing": 5,
            "materials": [
                {
                    "item": "BirchTree",
                    "quantity": 100
                },
                {
                    "item": "Iron",
                    "quantity": 50
                },
                {
                    "item": "OilBarrel1",
                    "quantity": 60
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(147, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 38,
            "item": "EquipmentShoes9",
            "smithing": 6,
            "materials": [
                {
                    "item": "Grasslands3",
                    "quantity": 12
                },
                {
                    "item": "CraftMat1",
                    "quantity": 10
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(148, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 39,
            "item": "EquipmentHats17",
            "smithing": 6,
            "materials": [
                {
                    "item": "Copper",
                    "quantity": 20
                },
                {
                    "item": "Grasslands3",
                    "quantity": 40
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(149, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 40,
            "item": "MaxCapBagM2",
            "smithing": 6,
            "materials": [
                {
                    "item": "CraftMat1",
                    "quantity": 50
                },
                {
                    "item": "Grasslands2",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(150, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 41,
            "item": "EquipmentShirts11",
            "smithing": 7,
            "materials": [
                {
                    "item": "Copper",
                    "quantity": 25
                },
                {
                    "item": "CraftMat5",
                    "quantity": 120
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(151, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 42,
            "item": "EquipmentShirts24",
            "smithing": 7,
            "materials": [
                {
                    "item": "EquipmentShirts16",
                    "quantity": 1
                },
                {
                    "item": "EquipmentShirts1",
                    "quantity": 1
                },
                {
                    "item": "CraftMat1",
                    "quantity": 150
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(152, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 43,
            "item": "InvBag102",
            "smithing": 8,
            "materials": [
                {
                    "item": "EquipmentShirts16",
                    "quantity": 2
                },
                {
                    "item": "EquipmentHats6",
                    "quantity": 2
                },
                {
                    "item": "Grasslands1",
                    "quantity": 150
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(153, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 44,
            "item": "EquipmentPants2",
            "smithing": 8,
            "materials": [
                {
                    "item": "CopperBar",
                    "quantity": 10
                },
                {
                    "item": "OakTree",
                    "quantity": 150
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(154, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 45,
            "item": "MaxCapBagB1",
            "smithing": 9,
            "materials": [
                {
                    "item": "Bug1",
                    "quantity": 180
                }
            ],
            "reaches": 6
        }),
        new PackMuleCraftBase(155, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 46,
            "item": "MaxCapBagFi1",
            "smithing": 9,
            "materials": [
                {
                    "item": "Fish1",
                    "quantity": 180
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(156, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 47,
            "item": "EquipmentShirts3",
            "smithing": 9,
            "materials": [
                {
                    "item": "EquipmentShirts1",
                    "quantity": 5
                },
                {
                    "item": "EquipmentShirts2",
                    "quantity": 2
                },
                {
                    "item": "EquipmentShirts25",
                    "quantity": 2
                },
                {
                    "item": "EquipmentShirts24",
                    "quantity": 2
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(157, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 48,
            "item": "EquipmentShoes1",
            "smithing": 10,
            "materials": [
                {
                    "item": "CopperBar",
                    "quantity": 30
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(158, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 49,
            "item": "EquipmentHats3",
            "smithing": 10,
            "materials": [
                {
                    "item": "EquipmentHats17",
                    "quantity": 1
                },
                {
                    "item": "IronBar",
                    "quantity": 15
                },
                {
                    "item": "CraftMat1",
                    "quantity": 40
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(159, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 50,
            "item": "EquipmentHats16",
            "smithing": 10,
            "materials": [
                {
                    "item": "EquipmentHats17",
                    "quantity": 1
                },
                {
                    "item": "IronBar",
                    "quantity": 15
                },
                {
                    "item": "BirchTree",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(160, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 51,
            "item": "EquipmentHats20",
            "smithing": 10,
            "materials": [
                {
                    "item": "EquipmentHats17",
                    "quantity": 1
                },
                {
                    "item": "IronBar",
                    "quantity": 15
                },
                {
                    "item": "Copper",
                    "quantity": 80
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(161, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 52,
            "item": "EquipmentPendant10",
            "smithing": 10,
            "materials": [
                {
                    "item": "EquipmentBows1",
                    "quantity": 1
                },
                {
                    "item": "EquipmentWands1",
                    "quantity": 1
                },
                {
                    "item": "TestObj1",
                    "quantity": 2
                },
                {
                    "item": "CraftMat1",
                    "quantity": 300
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(162, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 53,
            "item": "FishingRod2",
            "smithing": 10,
            "materials": [
                {
                    "item": "CopperBar",
                    "quantity": 200
                },
                {
                    "item": "Fish1",
                    "quantity": 180
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(163, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 54,
            "item": "CatchingNet2",
            "smithing": 10,
            "materials": [
                {
                    "item": "JungleTree",
                    "quantity": 500
                },
                {
                    "item": "Bug1",
                    "quantity": 400
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(164, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 55,
            "item": "EquipmentHats67",
            "smithing": 10,
            "materials": [
                {
                    "item": "TreeInterior2",
                    "quantity": 25000
                },
                {
                    "item": "TreeInterior1b",
                    "quantity": 15
                }
            ],
            "reaches": 7
        }),
        new PackMuleCraftBase(165, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 56,
            "item": "EquipmentRings2",
            "smithing": 11,
            "materials": [
                {
                    "item": "CopperBar",
                    "quantity": 100
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(166, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 57,
            "item": "EquipmentShoes7",
            "smithing": 11,
            "materials": [
                {
                    "item": "EquipmentShoes1",
                    "quantity": 1
                },
                {
                    "item": "Jungle1",
                    "quantity": 100
                },
                {
                    "item": "JungleTree",
                    "quantity": 40
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(167, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 58,
            "item": "EquipmentHats18",
            "smithing": 12,
            "materials": [
                {
                    "item": "IronBar",
                    "quantity": 20
                },
                {
                    "item": "Forest1",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(168, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 59,
            "item": "EquipmentWands2",
            "smithing": 12,
            "materials": [
                {
                    "item": "Jungle1",
                    "quantity": 125
                },
                {
                    "item": "CopperBar",
                    "quantity": 30
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(169, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 60,
            "item": "EquipmentHats21",
            "smithing": 12,
            "materials": [
                {
                    "item": "EquipmentHats17",
                    "quantity": 1
                },
                {
                    "item": "IronBar",
                    "quantity": 150
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(170, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 61,
            "item": "EquipmentPants18",
            "smithing": 12,
            "materials": [
                {
                    "item": "EquipmentPants1",
                    "quantity": 3
                },
                {
                    "item": "Iron",
                    "quantity": 200
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(171, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 62,
            "item": "EquipmentBows3",
            "smithing": 12,
            "materials": [
                {
                    "item": "Jungle1",
                    "quantity": 125
                },
                {
                    "item": "BirchTree",
                    "quantity": 100
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(172, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 63,
            "item": "TestObj7",
            "smithing": 12,
            "materials": [
                {
                    "item": "Jungle1",
                    "quantity": 125
                },
                {
                    "item": "CraftMat5",
                    "quantity": 125
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(173, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 64,
            "item": "EquipmentPants15",
            "smithing": 12,
            "materials": [
                {
                    "item": "EquipmentPants1",
                    "quantity": 3
                },
                {
                    "item": "Forest2",
                    "quantity": 275
                },
                {
                    "item": "BirchTree",
                    "quantity": 700
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(174, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 65,
            "item": "EquipmentShirts12",
            "smithing": 13,
            "materials": [
                {
                    "item": "IronBar",
                    "quantity": 25
                },
                {
                    "item": "JungleTree",
                    "quantity": 60
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(175, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 66,
            "item": "EquipmentTools3",
            "smithing": 13,
            "materials": [
                {
                    "item": "Iron",
                    "quantity": 100
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(176, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 67,
            "item": "EquipmentRings3",
            "smithing": 13,
            "materials": [
                {
                    "item": "IronBar",
                    "quantity": 600
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(177, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 68,
            "item": "EquipmentShoes15",
            "smithing": 13,
            "materials": [
                {
                    "item": "EquipmentShoes1",
                    "quantity": 1
                },
                {
                    "item": "CraftMat5",
                    "quantity": 500
                },
                {
                    "item": "IronBar",
                    "quantity": 125
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(178, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 69,
            "item": "EquipmentPants3",
            "smithing": 14,
            "materials": [
                {
                    "item": "IronBar",
                    "quantity": 10
                },
                {
                    "item": "CraftMat6",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(179, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 70,
            "item": "EquipmentToolsHatchet1",
            "smithing": 14,
            "materials": [
                {
                    "item": "JungleTree",
                    "quantity": 200
                }
            ],
            "reaches": 8
        }),
        new PackMuleCraftBase(180, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 71,
            "item": "MaxCapBag2",
            "smithing": 14,
            "materials": [
                {
                    "item": "Iron",
                    "quantity": 500
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(181, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 72,
            "item": "EquipmentShirts20",
            "smithing": 14,
            "materials": [
                {
                    "item": "EquipmentShirts11",
                    "quantity": 1
                },
                {
                    "item": "TestObj7",
                    "quantity": 1
                },
                {
                    "item": "BirchTree",
                    "quantity": 325
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(182, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 73,
            "item": "EquipmentShoes20",
            "smithing": 14,
            "materials": [
                {
                    "item": "EquipmentShoes15",
                    "quantity": 1
                },
                {
                    "item": "Quest17",
                    "quantity": 5
                },
                {
                    "item": "Leaf1",
                    "quantity": 125
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(183, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 74,
            "item": "EquipmentPants23",
            "smithing": 14,
            "materials": [
                {
                    "item": "EquipmentPants18",
                    "quantity": 2
                },
                {
                    "item": "Bug1",
                    "quantity": 500
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(184, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 75,
            "item": "EquipmentShirts10",
            "smithing": 14,
            "materials": [
                {
                    "item": "Forest1",
                    "quantity": 500
                },
                {
                    "item": "IronBar",
                    "quantity": 500
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(185, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 76,
            "item": "EquipmentPants22",
            "smithing": 14,
            "materials": [
                {
                    "item": "EquipmentPants15",
                    "quantity": 2
                },
                {
                    "item": "Fish1",
                    "quantity": 500
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(186, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 77,
            "item": "MaxCapBagTr1",
            "smithing": 15,
            "materials": [
                {
                    "item": "Critter1",
                    "quantity": 200
                },
                {
                    "item": "Refinery1",
                    "quantity": 3
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(187, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 78,
            "item": "MaxCapBagS1",
            "smithing": 15,
            "materials": [
                {
                    "item": "Soul1",
                    "quantity": 200
                },
                {
                    "item": "Refinery1",
                    "quantity": 3
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(188, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 79,
            "item": "EquipmentSmithingTabs2",
            "smithing": 15,
            "materials": [
                {
                    "item": "IronBar",
                    "quantity": 100
                },
                {
                    "item": "CraftMat7",
                    "quantity": 100
                },
                {
                    "item": "JungleTree",
                    "quantity": 100
                },
                {
                    "item": "Forest3",
                    "quantity": 100
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(189, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 80,
            "item": "MaxCapBagB2",
            "smithing": 15,
            "materials": [
                {
                    "item": "Bug2",
                    "quantity": 425
                },
                {
                    "item": "PureWater",
                    "quantity": 2
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(190, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 81,
            "item": "MaxCapBagFi2",
            "smithing": 15,
            "materials": [
                {
                    "item": "Fish2",
                    "quantity": 425
                },
                {
                    "item": "PureWater",
                    "quantity": 2
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(191, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 82,
            "item": "MaxCapBag9",
            "smithing": 15,
            "materials": [
                {
                    "item": "BirchTree",
                    "quantity": 500
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(192, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 83,
            "item": "MaxCapBagT3",
            "smithing": 15,
            "materials": [
                {
                    "item": "ForestTree",
                    "quantity": 2000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(193, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 84,
            "item": "MaxCapBag3",
            "smithing": 15,
            "materials": [
                {
                    "item": "Gold",
                    "quantity": 2000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(194, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 85,
            "item": "EquipmentHats28",
            "smithing": 15,
            "materials": [
                {
                    "item": "EquipmentHats17",
                    "quantity": 1
                },
                {
                    "item": "Bug1",
                    "quantity": 2000
                },
                {
                    "item": "GoldBar",
                    "quantity": 200
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(195, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 86,
            "item": "TrapBoxSet2",
            "smithing": 16,
            "materials": [
                {
                    "item": "Critter1A",
                    "quantity": 1
                },
                {
                    "item": "Refinery1",
                    "quantity": 5
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(196, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 87,
            "item": "Bullet",
            "smithing": 16,
            "materials": [
                {
                    "item": "ForestTree",
                    "quantity": 10
                },
                {
                    "item": "Bug1",
                    "quantity": 10
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(197, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 88,
            "item": "WorshipSkull2",
            "smithing": 16,
            "materials": [
                {
                    "item": "Soul1",
                    "quantity": 250
                },
                {
                    "item": "Refinery1",
                    "quantity": 5
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(198, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 89,
            "item": "FishingRod3",
            "smithing": 16,
            "materials": [
                {
                    "item": "IronBar",
                    "quantity": 300
                },
                {
                    "item": "Fish2",
                    "quantity": 650
                },
                {
                    "item": "PureWater",
                    "quantity": 3
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(199, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 90,
            "item": "CatchingNet3",
            "smithing": 16,
            "materials": [
                {
                    "item": "ForestTree",
                    "quantity": 800
                },
                {
                    "item": "Bug2",
                    "quantity": 850
                },
                {
                    "item": "PureWater",
                    "quantity": 3
                }
            ],
            "reaches": 9
        }),
        new PackMuleCraftBase(200, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 91,
            "item": "EquipmentRings14",
            "smithing": 16,
            "materials": [
                {
                    "item": "EquipmentRings2",
                    "quantity": 1
                },
                {
                    "item": "EquipmentRings3",
                    "quantity": 1
                },
                {
                    "item": "Jungle1",
                    "quantity": 1000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(201, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 92,
            "item": "EquipmentShirts13",
            "smithing": 16,
            "materials": [
                {
                    "item": "EquipmentShirts11",
                    "quantity": 1
                },
                {
                    "item": "DesertA1",
                    "quantity": 1500
                },
                {
                    "item": "GoldBar",
                    "quantity": 250
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(202, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 93,
            "item": "Quest35",
            "smithing": 17,
            "materials": [
                {
                    "item": "TreeInterior1b",
                    "quantity": 2
                },
                {
                    "item": "PureWater",
                    "quantity": 5
                },
                {
                    "item": "InvBag105",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(203, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 94,
            "item": "EquipmentBows5",
            "smithing": 17,
            "materials": [
                {
                    "item": "EquipmentBows3",
                    "quantity": 1
                },
                {
                    "item": "GoldBar",
                    "quantity": 250
                },
                {
                    "item": "PureWater",
                    "quantity": 8
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(204, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 95,
            "item": "EquipmentPants17",
            "smithing": 17,
            "materials": [
                {
                    "item": "Quest17",
                    "quantity": 6
                },
                {
                    "item": "CraftMat7",
                    "quantity": 300
                },
                {
                    "item": "Forest3",
                    "quantity": 500
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(205, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 96,
            "item": "EquipmentWands5",
            "smithing": 17,
            "materials": [
                {
                    "item": "EquipmentWands2",
                    "quantity": 1
                },
                {
                    "item": "CraftMat7",
                    "quantity": 1000
                },
                {
                    "item": "PureWater",
                    "quantity": 8
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(206, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 97,
            "item": "TestObj3",
            "smithing": 17,
            "materials": [
                {
                    "item": "ForestTree",
                    "quantity": 1250
                },
                {
                    "item": "TestObj7",
                    "quantity": 1
                },
                {
                    "item": "PureWater",
                    "quantity": 8
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(207, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 98,
            "item": "MaxCapBagB3",
            "smithing": 17,
            "materials": [
                {
                    "item": "Bug2",
                    "quantity": 2000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(208, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 99,
            "item": "MaxCapBagFi3",
            "smithing": 17,
            "materials": [
                {
                    "item": "Fish2",
                    "quantity": 2000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(209, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 100,
            "item": "EquipmentPendant36",
            "smithing": 18,
            "materials": [
                {
                    "item": "Bug2",
                    "quantity": 600
                },
                {
                    "item": "PureWater",
                    "quantity": 20
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(210, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 101,
            "item": "Quest13",
            "smithing": 18,
            "materials": [
                {
                    "item": "Fish2",
                    "quantity": 250
                },
                {
                    "item": "DesertA2",
                    "quantity": 400
                },
                {
                    "item": "PureWater",
                    "quantity": 4
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(211, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 102,
            "item": "InvBag103",
            "smithing": 18,
            "materials": [
                {
                    "item": "Sewers1b",
                    "quantity": 1
                },
                {
                    "item": "InvBag100",
                    "quantity": 1
                },
                {
                    "item": "DesertA1",
                    "quantity": 777
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(212, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 103,
            "item": "EquipmentPants4",
            "smithing": 18,
            "materials": [
                {
                    "item": "EquipmentPants2",
                    "quantity": 1
                },
                {
                    "item": "Fish1",
                    "quantity": 500
                },
                {
                    "item": "GoldBar",
                    "quantity": 300
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(213, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 104,
            "item": "MaxCapBagM4",
            "smithing": 18,
            "materials": [
                {
                    "item": "DesertA1b",
                    "quantity": 1
                },
                {
                    "item": "CraftMat7",
                    "quantity": 1700
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(214, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 105,
            "item": "EquipmentPunching3",
            "smithing": 18,
            "materials": [
                {
                    "item": "EquipmentPunching2",
                    "quantity": 3
                },
                {
                    "item": "CraftMat3",
                    "quantity": 5000
                },
                {
                    "item": "ToiletTree",
                    "quantity": 2000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(215, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 106,
            "item": "MaxCapBagF3",
            "smithing": 18,
            "materials": [
                {
                    "item": "FoodHealth7",
                    "quantity": 400
                },
                {
                    "item": "FoodMining1",
                    "quantity": 700
                },
                {
                    "item": "FoodChoppin1",
                    "quantity": 700
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(216, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 107,
            "item": "EquipmentHats64",
            "smithing": 19,
            "materials": [
                {
                    "item": "DesertA3b",
                    "quantity": 5
                },
                {
                    "item": "PureWater",
                    "quantity": 20
                },
                {
                    "item": "Quest35",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(217, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 108,
            "item": "BulletB",
            "smithing": 20,
            "materials": [
                {
                    "item": "Gold",
                    "quantity": 15
                },
                {
                    "item": "Bullet",
                    "quantity": 2
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(218, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 109,
            "item": "EquipmentRings26",
            "smithing": 20,
            "materials": [
                {
                    "item": "EquipmentRings20",
                    "quantity": 1
                },
                {
                    "item": "IronBar",
                    "quantity": 1000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(219, <PackMuleCraftModel>{
            "list": "Lowest Level First",
            "order": 110,
            "item": "EquipmentShoes3",
            "smithing": 20,
            "materials": [
                {
                    "item": "EquipmentShoes15",
                    "quantity": 1
                },
                {
                    "item": "GoldBar",
                    "quantity": 600
                },
                {
                    "item": "PureWater",
                    "quantity": 4
                }
            ],
            "reaches": 10
        }),
        new PackMuleCraftBase(220, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 1,
            "item": "EquipmentWands1",
            "smithing": 1,
            "materials": [
                {
                    "item": "Grasslands3",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(221, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 2,
            "item": "EquipmentShirts1",
            "smithing": 1,
            "materials": [
                {
                    "item": "CraftMat1",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(222, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 3,
            "item": "EquipmentBows1",
            "smithing": 1,
            "materials": [
                {
                    "item": "Grasslands3",
                    "quantity": 1
                }
            ],
            "reaches": 1
        }),
        new PackMuleCraftBase(223, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 4,
            "item": "TestObj1",
            "smithing": 1,
            "materials": [
                {
                    "item": "Grasslands3",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(224, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 5,
            "item": "EquipmentHats1",
            "smithing": 1,
            "materials": [
                {
                    "item": "Grasslands1",
                    "quantity": 4
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(225, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 6,
            "item": "EquipmentPants1",
            "smithing": 2,
            "materials": [
                {
                    "item": "Grasslands2",
                    "quantity": 6
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(226, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 7,
            "item": "EquipmentToolsHatchet3",
            "smithing": 3,
            "materials": [
                {
                    "item": "OakTree",
                    "quantity": 6
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(227, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 8,
            "item": "EquipmentTools2",
            "smithing": 3,
            "materials": [
                {
                    "item": "Copper",
                    "quantity": 8
                }
            ],
            "reaches": 2
        }),
        new PackMuleCraftBase(228, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 9,
            "item": "MaxCapBag7",
            "smithing": 3,
            "materials": [
                {
                    "item": "OakTree",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(229, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 10,
            "item": "MaxCapBag1",
            "smithing": 3,
            "materials": [
                {
                    "item": "Copper",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(230, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 11,
            "item": "EquipmentShirts2",
            "smithing": 3,
            "materials": [
                {
                    "item": "EquipmentShirts1",
                    "quantity": 1
                },
                {
                    "item": "Grasslands1",
                    "quantity": 25
                },
                {
                    "item": "OakTree",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(231, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 12,
            "item": "OilBarrel5",
            "smithing": 4,
            "materials": [
                {
                    "item": "OilBarrel1",
                    "quantity": 1
                },
                {
                    "item": "Leaf1",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(232, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 13,
            "item": "EquipmentHats15",
            "smithing": 4,
            "materials": [
                {
                    "item": "Grasslands2",
                    "quantity": 20
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(233, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 14,
            "item": "EquipmentPunching2",
            "smithing": 4,
            "materials": [
                {
                    "item": "Copper",
                    "quantity": 20
                },
                {
                    "item": "CraftMat5",
                    "quantity": 20
                }
            ],
            "reaches": 3
        }),
        new PackMuleCraftBase(234, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 15,
            "item": "Peanut",
            "smithing": 5,
            "materials": [
                {
                    "item": "FoodHealth3",
                    "quantity": 2
                },
                {
                    "item": "Copper",
                    "quantity": 1
                },
                {
                    "item": "BirchTree",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(235, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 16,
            "item": "EquipmentShirts25",
            "smithing": 5,
            "materials": [
                {
                    "item": "EquipmentShirts1",
                    "quantity": 1
                },
                {
                    "item": "Grasslands4",
                    "quantity": 40
                },
                {
                    "item": "BirchTree",
                    "quantity": 100
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(236, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 17,
            "item": "EquipmentHats8",
            "smithing": 5,
            "materials": [
                {
                    "item": "BirchTree",
                    "quantity": 100
                },
                {
                    "item": "Iron",
                    "quantity": 50
                },
                {
                    "item": "OilBarrel1",
                    "quantity": 60
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(237, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 18,
            "item": "EquipmentShoes9",
            "smithing": 6,
            "materials": [
                {
                    "item": "Grasslands3",
                    "quantity": 12
                },
                {
                    "item": "CraftMat1",
                    "quantity": 10
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(238, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 19,
            "item": "EquipmentHats17",
            "smithing": 6,
            "materials": [
                {
                    "item": "Copper",
                    "quantity": 20
                },
                {
                    "item": "Grasslands3",
                    "quantity": 40
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(239, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 20,
            "item": "MaxCapBagM2",
            "smithing": 6,
            "materials": [
                {
                    "item": "CraftMat1",
                    "quantity": 50
                },
                {
                    "item": "Grasslands2",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(240, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 21,
            "item": "EquipmentShirts11",
            "smithing": 7,
            "materials": [
                {
                    "item": "Copper",
                    "quantity": 25
                },
                {
                    "item": "CraftMat5",
                    "quantity": 120
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(241, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 22,
            "item": "EquipmentShirts24",
            "smithing": 7,
            "materials": [
                {
                    "item": "EquipmentShirts16",
                    "quantity": 1
                },
                {
                    "item": "EquipmentShirts1",
                    "quantity": 1
                },
                {
                    "item": "CraftMat1",
                    "quantity": 150
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(242, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 23,
            "item": "EquipmentPants2",
            "smithing": 8,
            "materials": [
                {
                    "item": "CopperBar",
                    "quantity": 10
                },
                {
                    "item": "OakTree",
                    "quantity": 150
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(243, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 24,
            "item": "MaxCapBagB1",
            "smithing": 9,
            "materials": [
                {
                    "item": "Bug1",
                    "quantity": 180
                }
            ],
            "reaches": 4
        }),
        new PackMuleCraftBase(244, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 25,
            "item": "MaxCapBagFi1",
            "smithing": 9,
            "materials": [
                {
                    "item": "Fish1",
                    "quantity": 180
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(245, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 26,
            "item": "EquipmentShirts3",
            "smithing": 9,
            "materials": [
                {
                    "item": "EquipmentShirts1",
                    "quantity": 5
                },
                {
                    "item": "EquipmentShirts2",
                    "quantity": 2
                },
                {
                    "item": "EquipmentShirts25",
                    "quantity": 2
                },
                {
                    "item": "EquipmentShirts24",
                    "quantity": 2
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(246, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 27,
            "item": "EquipmentShoes1",
            "smithing": 10,
            "materials": [
                {
                    "item": "CopperBar",
                    "quantity": 30
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(247, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 28,
            "item": "EquipmentHats3",
            "smithing": 10,
            "materials": [
                {
                    "item": "EquipmentHats17",
                    "quantity": 1
                },
                {
                    "item": "IronBar",
                    "quantity": 15
                },
                {
                    "item": "CraftMat1",
                    "quantity": 40
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(248, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 29,
            "item": "EquipmentHats16",
            "smithing": 10,
            "materials": [
                {
                    "item": "EquipmentHats17",
                    "quantity": 1
                },
                {
                    "item": "IronBar",
                    "quantity": 15
                },
                {
                    "item": "BirchTree",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(249, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 30,
            "item": "EquipmentHats20",
            "smithing": 10,
            "materials": [
                {
                    "item": "EquipmentHats17",
                    "quantity": 1
                },
                {
                    "item": "IronBar",
                    "quantity": 15
                },
                {
                    "item": "Copper",
                    "quantity": 80
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(250, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 31,
            "item": "EquipmentPendant10",
            "smithing": 10,
            "materials": [
                {
                    "item": "EquipmentBows1",
                    "quantity": 1
                },
                {
                    "item": "EquipmentWands1",
                    "quantity": 1
                },
                {
                    "item": "TestObj1",
                    "quantity": 2
                },
                {
                    "item": "CraftMat1",
                    "quantity": 300
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(251, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 32,
            "item": "FishingRod2",
            "smithing": 10,
            "materials": [
                {
                    "item": "CopperBar",
                    "quantity": 200
                },
                {
                    "item": "Fish1",
                    "quantity": 180
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(252, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 33,
            "item": "CatchingNet2",
            "smithing": 10,
            "materials": [
                {
                    "item": "JungleTree",
                    "quantity": 500
                },
                {
                    "item": "Bug1",
                    "quantity": 400
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(253, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 34,
            "item": "EquipmentRings2",
            "smithing": 11,
            "materials": [
                {
                    "item": "CopperBar",
                    "quantity": 100
                }
            ],
            "reaches": 5
        }),
        new PackMuleCraftBase(254, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 35,
            "item": "EquipmentShoes7",
            "smithing": 11,
            "materials": [
                {
                    "item": "EquipmentShoes1",
                    "quantity": 1
                },
                {
                    "item": "Jungle1",
                    "quantity": 100
                },
                {
                    "item": "JungleTree",
                    "quantity": 40
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(255, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 36,
            "item": "EquipmentHats18",
            "smithing": 12,
            "materials": [
                {
                    "item": "IronBar",
                    "quantity": 20
                },
                {
                    "item": "Forest1",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(256, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 37,
            "item": "EquipmentWands2",
            "smithing": 12,
            "materials": [
                {
                    "item": "Jungle1",
                    "quantity": 125
                },
                {
                    "item": "CopperBar",
                    "quantity": 30
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(257, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 38,
            "item": "EquipmentPants18",
            "smithing": 12,
            "materials": [
                {
                    "item": "EquipmentPants1",
                    "quantity": 3
                },
                {
                    "item": "Iron",
                    "quantity": 200
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(258, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 39,
            "item": "EquipmentBows3",
            "smithing": 12,
            "materials": [
                {
                    "item": "Jungle1",
                    "quantity": 125
                },
                {
                    "item": "BirchTree",
                    "quantity": 100
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(259, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 40,
            "item": "TestObj7",
            "smithing": 12,
            "materials": [
                {
                    "item": "Jungle1",
                    "quantity": 125
                },
                {
                    "item": "CraftMat5",
                    "quantity": 125
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(260, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 41,
            "item": "EquipmentPants15",
            "smithing": 12,
            "materials": [
                {
                    "item": "EquipmentPants1",
                    "quantity": 3
                },
                {
                    "item": "Forest2",
                    "quantity": 275
                },
                {
                    "item": "BirchTree",
                    "quantity": 700
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(261, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 42,
            "item": "EquipmentShirts12",
            "smithing": 13,
            "materials": [
                {
                    "item": "IronBar",
                    "quantity": 25
                },
                {
                    "item": "JungleTree",
                    "quantity": 60
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(262, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 43,
            "item": "EquipmentTools3",
            "smithing": 13,
            "materials": [
                {
                    "item": "Iron",
                    "quantity": 100
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(263, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 44,
            "item": "EquipmentRings3",
            "smithing": 13,
            "materials": [
                {
                    "item": "IronBar",
                    "quantity": 600
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(264, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 45,
            "item": "EquipmentShoes15",
            "smithing": 13,
            "materials": [
                {
                    "item": "EquipmentShoes1",
                    "quantity": 1
                },
                {
                    "item": "CraftMat5",
                    "quantity": 500
                },
                {
                    "item": "IronBar",
                    "quantity": 125
                }
            ],
            "reaches": 6
        }),
        new PackMuleCraftBase(265, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 46,
            "item": "EquipmentToolsHatchet1",
            "smithing": 14,
            "materials": [
                {
                    "item": "JungleTree",
                    "quantity": 200
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(266, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 47,
            "item": "MaxCapBag2",
            "smithing": 14,
            "materials": [
                {
                    "item": "Iron",
                    "quantity": 500
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(267, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 48,
            "item": "EquipmentShirts20",
            "smithing": 14,
            "materials": [
                {
                    "item": "EquipmentShirts11",
                    "quantity": 1
                },
                {
                    "item": "TestObj7",
                    "quantity": 1
                },
                {
                    "item": "BirchTree",
                    "quantity": 325
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(268, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 49,
            "item": "EquipmentShoes20",
            "smithing": 14,
            "materials": [
                {
                    "item": "EquipmentShoes15",
                    "quantity": 1
                },
                {
                    "item": "Quest17",
                    "quantity": 5
                },
                {
                    "item": "Leaf1",
                    "quantity": 125
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(269, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 50,
            "item": "EquipmentPants23",
            "smithing": 14,
            "materials": [
                {
                    "item": "EquipmentPants18",
                    "quantity": 2
                },
                {
                    "item": "Bug1",
                    "quantity": 500
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(270, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 51,
            "item": "EquipmentShirts10",
            "smithing": 14,
            "materials": [
                {
                    "item": "Forest1",
                    "quantity": 500
                },
                {
                    "item": "IronBar",
                    "quantity": 500
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(271, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 52,
            "item": "EquipmentPants22",
            "smithing": 14,
            "materials": [
                {
                    "item": "EquipmentPants15",
                    "quantity": 2
                },
                {
                    "item": "Fish1",
                    "quantity": 500
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(272, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 53,
            "item": "MaxCapBagS1",
            "smithing": 15,
            "materials": [
                {
                    "item": "Soul1",
                    "quantity": 200
                },
                {
                    "item": "Refinery1",
                    "quantity": 3
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(273, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 54,
            "item": "EquipmentSmithingTabs2",
            "smithing": 15,
            "materials": [
                {
                    "item": "IronBar",
                    "quantity": 100
                },
                {
                    "item": "CraftMat7",
                    "quantity": 100
                },
                {
                    "item": "JungleTree",
                    "quantity": 100
                },
                {
                    "item": "Forest3",
                    "quantity": 100
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(274, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 55,
            "item": "MaxCapBagB2",
            "smithing": 15,
            "materials": [
                {
                    "item": "Bug2",
                    "quantity": 425
                },
                {
                    "item": "PureWater",
                    "quantity": 2
                }
            ],
            "reaches": 7
        }),
        new PackMuleCraftBase(275, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 56,
            "item": "MaxCapBagFi2",
            "smithing": 15,
            "materials": [
                {
                    "item": "Fish2",
                    "quantity": 425
                },
                {
                    "item": "PureWater",
                    "quantity": 2
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(276, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 57,
            "item": "MaxCapBag9",
            "smithing": 15,
            "materials": [
                {
                    "item": "BirchTree",
                    "quantity": 500
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(277, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 58,
            "item": "MaxCapBagT3",
            "smithing": 15,
            "materials": [
                {
                    "item": "ForestTree",
                    "quantity": 2000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(278, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 59,
            "item": "MaxCapBag3",
            "smithing": 15,
            "materials": [
                {
                    "item": "Gold",
                    "quantity": 2000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(279, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 60,
            "item": "EquipmentHats28",
            "smithing": 15,
            "materials": [
                {
                    "item": "EquipmentHats17",
                    "quantity": 1
                },
                {
                    "item": "Bug1",
                    "quantity": 2000
                },
                {
                    "item": "GoldBar",
                    "quantity": 200
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(280, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 61,
            "item": "Bullet",
            "smithing": 16,
            "materials": [
                {
                    "item": "ForestTree",
                    "quantity": 10
                },
                {
                    "item": "Bug1",
                    "quantity": 10
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(281, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 62,
            "item": "WorshipSkull2",
            "smithing": 16,
            "materials": [
                {
                    "item": "Soul1",
                    "quantity": 250
                },
                {
                    "item": "Refinery1",
                    "quantity": 5
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(282, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 63,
            "item": "FishingRod3",
            "smithing": 16,
            "materials": [
                {
                    "item": "IronBar",
                    "quantity": 300
                },
                {
                    "item": "Fish2",
                    "quantity": 650
                },
                {
                    "item": "PureWater",
                    "quantity": 3
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(283, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 64,
            "item": "CatchingNet3",
            "smithing": 16,
            "materials": [
                {
                    "item": "ForestTree",
                    "quantity": 800
                },
                {
                    "item": "Bug2",
                    "quantity": 850
                },
                {
                    "item": "PureWater",
                    "quantity": 3
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(284, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 65,
            "item": "EquipmentRings14",
            "smithing": 16,
            "materials": [
                {
                    "item": "EquipmentRings2",
                    "quantity": 1
                },
                {
                    "item": "EquipmentRings3",
                    "quantity": 1
                },
                {
                    "item": "Jungle1",
                    "quantity": 1000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(285, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 66,
            "item": "Quest35",
            "smithing": 17,
            "materials": [
                {
                    "item": "TreeInterior1b",
                    "quantity": 2
                },
                {
                    "item": "PureWater",
                    "quantity": 5
                },
                {
                    "item": "InvBag105",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(286, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 67,
            "item": "EquipmentBows5",
            "smithing": 17,
            "materials": [
                {
                    "item": "EquipmentBows3",
                    "quantity": 1
                },
                {
                    "item": "GoldBar",
                    "quantity": 250
                },
                {
                    "item": "PureWater",
                    "quantity": 8
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(287, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 68,
            "item": "EquipmentPants17",
            "smithing": 17,
            "materials": [
                {
                    "item": "Quest17",
                    "quantity": 6
                },
                {
                    "item": "CraftMat7",
                    "quantity": 300
                },
                {
                    "item": "Forest3",
                    "quantity": 500
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(288, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 69,
            "item": "EquipmentWands5",
            "smithing": 17,
            "materials": [
                {
                    "item": "EquipmentWands2",
                    "quantity": 1
                },
                {
                    "item": "CraftMat7",
                    "quantity": 1000
                },
                {
                    "item": "PureWater",
                    "quantity": 8
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(289, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 70,
            "item": "TestObj3",
            "smithing": 17,
            "materials": [
                {
                    "item": "ForestTree",
                    "quantity": 1250
                },
                {
                    "item": "TestObj7",
                    "quantity": 1
                },
                {
                    "item": "PureWater",
                    "quantity": 8
                }
            ],
            "reaches": 8
        }),
        new PackMuleCraftBase(290, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 71,
            "item": "MaxCapBagB3",
            "smithing": 17,
            "materials": [
                {
                    "item": "Bug2",
                    "quantity": 2000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(291, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 72,
            "item": "MaxCapBagFi3",
            "smithing": 17,
            "materials": [
                {
                    "item": "Fish2",
                    "quantity": 2000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(292, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 73,
            "item": "PeanutG",
            "smithing": 18,
            "materials": [
                {
                    "item": "Peanut",
                    "quantity": 100
                },
                {
                    "item": "GoldBar",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(293, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 74,
            "item": "EquipmentPendant36",
            "smithing": 18,
            "materials": [
                {
                    "item": "Bug2",
                    "quantity": 600
                },
                {
                    "item": "PureWater",
                    "quantity": 20
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(294, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 75,
            "item": "Quest13",
            "smithing": 18,
            "materials": [
                {
                    "item": "Fish2",
                    "quantity": 250
                },
                {
                    "item": "DesertA2",
                    "quantity": 400
                },
                {
                    "item": "PureWater",
                    "quantity": 4
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(295, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 76,
            "item": "EquipmentPants4",
            "smithing": 18,
            "materials": [
                {
                    "item": "EquipmentPants2",
                    "quantity": 1
                },
                {
                    "item": "Fish1",
                    "quantity": 500
                },
                {
                    "item": "GoldBar",
                    "quantity": 300
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(296, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 77,
            "item": "MaxCapBagM4",
            "smithing": 18,
            "materials": [
                {
                    "item": "DesertA1b",
                    "quantity": 1
                },
                {
                    "item": "CraftMat7",
                    "quantity": 1700
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(297, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 78,
            "item": "EquipmentHats64",
            "smithing": 19,
            "materials": [
                {
                    "item": "DesertA3b",
                    "quantity": 5
                },
                {
                    "item": "PureWater",
                    "quantity": 20
                },
                {
                    "item": "Quest35",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(298, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 79,
            "item": "BulletB",
            "smithing": 20,
            "materials": [
                {
                    "item": "Gold",
                    "quantity": 15
                },
                {
                    "item": "Bullet",
                    "quantity": 2
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(299, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 80,
            "item": "EquipmentShoes3",
            "smithing": 20,
            "materials": [
                {
                    "item": "EquipmentShoes15",
                    "quantity": 1
                },
                {
                    "item": "GoldBar",
                    "quantity": 600
                },
                {
                    "item": "PureWater",
                    "quantity": 4
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(300, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 81,
            "item": "EquipmentShirts40",
            "smithing": 20,
            "materials": [
                {
                    "item": "EquipmentShirts1",
                    "quantity": 1
                },
                {
                    "item": "Gold",
                    "quantity": 2000
                },
                {
                    "item": "DesertA3b",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(301, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 82,
            "item": "EquipmentToolsHatchet2",
            "smithing": 20,
            "materials": [
                {
                    "item": "EquipmentToolsHatchet1",
                    "quantity": 1
                },
                {
                    "item": "Quest19",
                    "quantity": 5
                },
                {
                    "item": "DesertA3",
                    "quantity": 2000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(302, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 83,
            "item": "EquipmentTools5",
            "smithing": 20,
            "materials": [
                {
                    "item": "EquipmentTools3",
                    "quantity": 1
                },
                {
                    "item": "DesertA2",
                    "quantity": 2500
                },
                {
                    "item": "GoldBar",
                    "quantity": 400
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(303, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 84,
            "item": "EquipmentShirts18",
            "smithing": 21,
            "materials": [
                {
                    "item": "Quest17",
                    "quantity": 10
                },
                {
                    "item": "IronBar",
                    "quantity": 300
                },
                {
                    "item": "Sewers1",
                    "quantity": 600
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(304, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 85,
            "item": "EquipmentShoes16",
            "smithing": 22,
            "materials": [
                {
                    "item": "EquipmentShoes3",
                    "quantity": 1
                },
                {
                    "item": "PureWater",
                    "quantity": 9
                },
                {
                    "item": "Copper",
                    "quantity": 1500
                },
                {
                    "item": "Iron",
                    "quantity": 1200
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(305, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 86,
            "item": "CatchingNet4",
            "smithing": 22,
            "materials": [
                {
                    "item": "Quest19",
                    "quantity": 5
                },
                {
                    "item": "Bug2",
                    "quantity": 2500
                },
                {
                    "item": "CatchingNet3",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(306, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 87,
            "item": "FishingRod4",
            "smithing": 22,
            "materials": [
                {
                    "item": "Fish2",
                    "quantity": 2500
                },
                {
                    "item": "CraftMat9",
                    "quantity": 1000
                },
                {
                    "item": "FishingRod3",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(307, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 88,
            "item": "EquipmentShoes19",
            "smithing": 22,
            "materials": [
                {
                    "item": "EquipmentShoes3",
                    "quantity": 1
                },
                {
                    "item": "PureWater",
                    "quantity": 9
                },
                {
                    "item": "Bug1",
                    "quantity": 2000
                },
                {
                    "item": "Bug2",
                    "quantity": 1250
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(308, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 89,
            "item": "EquipmentBows6",
            "smithing": 23,
            "materials": [
                {
                    "item": "EquipmentBows5",
                    "quantity": 1
                },
                {
                    "item": "TreeInterior1b",
                    "quantity": 3
                },
                {
                    "item": "Fish4",
                    "quantity": 1400
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(309, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 90,
            "item": "EquipmentHats22",
            "smithing": 23,
            "materials": [
                {
                    "item": "Quest17",
                    "quantity": 20
                },
                {
                    "item": "ForestTree",
                    "quantity": 2500
                },
                {
                    "item": "TreeInterior1b",
                    "quantity": 5
                }
            ],
            "reaches": 9
        }),
        new PackMuleCraftBase(310, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 91,
            "item": "EquipmentSword1",
            "smithing": 23,
            "materials": [
                {
                    "item": "DesertA3b",
                    "quantity": 3
                },
                {
                    "item": "CraftMat9",
                    "quantity": 2500
                },
                {
                    "item": "TestObj3",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(311, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 92,
            "item": "EquipmentWands6",
            "smithing": 23,
            "materials": [
                {
                    "item": "EquipmentWands5",
                    "quantity": 1
                },
                {
                    "item": "Sewers1b",
                    "quantity": 3
                },
                {
                    "item": "Bug4",
                    "quantity": 4000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(312, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 93,
            "item": "EquipmentRings11",
            "smithing": 23,
            "materials": [
                {
                    "item": "Fish1",
                    "quantity": 10000
                },
                {
                    "item": "Sewers1b",
                    "quantity": 4
                },
                {
                    "item": "PureWater",
                    "quantity": 15
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(313, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 94,
            "item": "TestObj13",
            "smithing": 24,
            "materials": [
                {
                    "item": "EquipmentHats20",
                    "quantity": 1
                },
                {
                    "item": "GoldBar",
                    "quantity": 400
                },
                {
                    "item": "DesertA1b",
                    "quantity": 2
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(314, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 95,
            "item": "EquipmentHats41",
            "smithing": 24,
            "materials": [
                {
                    "item": "EquipmentHats3",
                    "quantity": 1
                },
                {
                    "item": "PalmTree",
                    "quantity": 2000
                },
                {
                    "item": "DesertA1b",
                    "quantity": 2
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(315, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 96,
            "item": "EquipmentShoes18",
            "smithing": 24,
            "materials": [
                {
                    "item": "EquipmentShoes3",
                    "quantity": 1
                },
                {
                    "item": "PureWater",
                    "quantity": 9
                },
                {
                    "item": "Fish1",
                    "quantity": 1250
                },
                {
                    "item": "Fish2",
                    "quantity": 1000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(316, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 97,
            "item": "EquipmentShoes17",
            "smithing": 24,
            "materials": [
                {
                    "item": "EquipmentShoes3",
                    "quantity": 1
                },
                {
                    "item": "PureWater",
                    "quantity": 9
                },
                {
                    "item": "JungleTree",
                    "quantity": 1600
                },
                {
                    "item": "ForestTree",
                    "quantity": 1000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(317, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 98,
            "item": "EquipmentHats26",
            "smithing": 24,
            "materials": [
                {
                    "item": "EquipmentHats16",
                    "quantity": 1
                },
                {
                    "item": "Sewers1",
                    "quantity": 4000
                },
                {
                    "item": "DesertA1b",
                    "quantity": 2
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(318, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 99,
            "item": "MaxCapBagT4",
            "smithing": 24,
            "materials": [
                {
                    "item": "PalmTree",
                    "quantity": 7500
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(319, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 100,
            "item": "MaxCapBag4",
            "smithing": 24,
            "materials": [
                {
                    "item": "Plat",
                    "quantity": 7500
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(320, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 101,
            "item": "EquipmentPendant16",
            "smithing": 28,
            "materials": [
                {
                    "item": "EquipmentPendant10",
                    "quantity": 1
                },
                {
                    "item": "DesertA1b",
                    "quantity": 4
                },
                {
                    "item": "PureWater",
                    "quantity": 20
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(321, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 102,
            "item": "EquipmentPendant26",
            "smithing": 25,
            "materials": [
                {
                    "item": "EquipmentPendant16",
                    "quantity": 1
                },
                {
                    "item": "PureWater",
                    "quantity": 25
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(322, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 103,
            "item": "EquipmentShirts5",
            "smithing": 26,
            "materials": [
                {
                    "item": "EquipmentShirts20",
                    "quantity": 1
                },
                {
                    "item": "DesertA2",
                    "quantity": 2000
                },
                {
                    "item": "DesertA3b",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(323, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 104,
            "item": "EquipmentToolsHatchet4",
            "smithing": 26,
            "materials": [
                {
                    "item": "EquipmentToolsHatchet2",
                    "quantity": 1
                },
                {
                    "item": "PalmTree",
                    "quantity": 6500
                },
                {
                    "item": "CraftMat7",
                    "quantity": 5000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(324, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 105,
            "item": "MaxCapBagB4",
            "smithing": 27,
            "materials": [
                {
                    "item": "Bug4",
                    "quantity": 7500
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(325, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 106,
            "item": "MaxCapBagFi4",
            "smithing": 27,
            "materials": [
                {
                    "item": "Fish4",
                    "quantity": 2500
                },
                {
                    "item": "Fish1",
                    "quantity": 5000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(326, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 107,
            "item": "MaxCapBagS3",
            "smithing": 28,
            "materials": [
                {
                    "item": "Soul2",
                    "quantity": 1500
                },
                {
                    "item": "Refinery1",
                    "quantity": 20
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(327, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 108,
            "item": "WorshipSkull3",
            "smithing": 29,
            "materials": [
                {
                    "item": "Soul2",
                    "quantity": 1200
                },
                {
                    "item": "Refinery1",
                    "quantity": 25
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(328, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 109,
            "item": "CatchingNet5",
            "smithing": 29,
            "materials": [
                {
                    "item": "Bug4",
                    "quantity": 7000
                },
                {
                    "item": "Plat",
                    "quantity": 3000
                },
                {
                    "item": "CatchingNet4",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(329, <PackMuleCraftModel>{
            "list": "Up to Tab 2",
            "order": 110,
            "item": "MaxCapBagM5",
            "smithing": 30,
            "materials": [
                {
                    "item": "Sewers1b",
                    "quantity": 3
                },
                {
                    "item": "TreeInterior1b",
                    "quantity": 4
                }
            ],
            "reaches": 10
        }),
        new PackMuleCraftBase(330, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 1,
            "item": "EquipmentWands1",
            "smithing": 1,
            "materials": [
                {
                    "item": "Grasslands3",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(331, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 2,
            "item": "EquipmentShirts1",
            "smithing": 1,
            "materials": [
                {
                    "item": "CraftMat1",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(332, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 3,
            "item": "EquipmentBows1",
            "smithing": 1,
            "materials": [
                {
                    "item": "Grasslands3",
                    "quantity": 1
                }
            ],
            "reaches": 1
        }),
        new PackMuleCraftBase(333, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 4,
            "item": "TestObj1",
            "smithing": 1,
            "materials": [
                {
                    "item": "Grasslands3",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(334, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 5,
            "item": "EquipmentPants1",
            "smithing": 2,
            "materials": [
                {
                    "item": "Grasslands2",
                    "quantity": 6
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(335, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 6,
            "item": "EquipmentToolsHatchet3",
            "smithing": 3,
            "materials": [
                {
                    "item": "OakTree",
                    "quantity": 6
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(336, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 7,
            "item": "EquipmentTools2",
            "smithing": 3,
            "materials": [
                {
                    "item": "Copper",
                    "quantity": 8
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(337, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 8,
            "item": "MaxCapBag7",
            "smithing": 3,
            "materials": [
                {
                    "item": "OakTree",
                    "quantity": 50
                }
            ],
            "reaches": 2
        }),
        new PackMuleCraftBase(338, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 9,
            "item": "MaxCapBag1",
            "smithing": 3,
            "materials": [
                {
                    "item": "Copper",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(339, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 10,
            "item": "EquipmentHats15",
            "smithing": 4,
            "materials": [
                {
                    "item": "Grasslands2",
                    "quantity": 20
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(340, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 11,
            "item": "EquipmentPunching2",
            "smithing": 4,
            "materials": [
                {
                    "item": "Copper",
                    "quantity": 20
                },
                {
                    "item": "CraftMat5",
                    "quantity": 20
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(341, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 12,
            "item": "EquipmentShoes9",
            "smithing": 6,
            "materials": [
                {
                    "item": "Grasslands3",
                    "quantity": 12
                },
                {
                    "item": "CraftMat1",
                    "quantity": 10
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(342, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 13,
            "item": "EquipmentHats17",
            "smithing": 6,
            "materials": [
                {
                    "item": "Copper",
                    "quantity": 20
                },
                {
                    "item": "Grasslands3",
                    "quantity": 40
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(343, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 14,
            "item": "MaxCapBagM2",
            "smithing": 6,
            "materials": [
                {
                    "item": "CraftMat1",
                    "quantity": 50
                },
                {
                    "item": "Grasslands2",
                    "quantity": 50
                }
            ],
            "reaches": 3
        }),
        new PackMuleCraftBase(344, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 15,
            "item": "EquipmentShirts11",
            "smithing": 7,
            "materials": [
                {
                    "item": "Copper",
                    "quantity": 25
                },
                {
                    "item": "CraftMat5",
                    "quantity": 120
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(345, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 16,
            "item": "EquipmentPants2",
            "smithing": 8,
            "materials": [
                {
                    "item": "CopperBar",
                    "quantity": 10
                },
                {
                    "item": "OakTree",
                    "quantity": 150
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(346, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 17,
            "item": "MaxCapBagB1",
            "smithing": 9,
            "materials": [
                {
                    "item": "Bug1",
                    "quantity": 180
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(347, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 18,
            "item": "MaxCapBagFi1",
            "smithing": 9,
            "materials": [
                {
                    "item": "Fish1",
                    "quantity": 180
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(348, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 19,
            "item": "EquipmentShoes1",
            "smithing": 10,
            "materials": [
                {
                    "item": "CopperBar",
                    "quantity": 30
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(349, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 20,
            "item": "EquipmentHats3",
            "smithing": 10,
            "materials": [
                {
                    "item": "EquipmentHats17",
                    "quantity": 1
                },
                {
                    "item": "IronBar",
                    "quantity": 15
                },
                {
                    "item": "CraftMat1",
                    "quantity": 40
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(350, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 21,
            "item": "EquipmentHats16",
            "smithing": 10,
            "materials": [
                {
                    "item": "EquipmentHats17",
                    "quantity": 1
                },
                {
                    "item": "IronBar",
                    "quantity": 15
                },
                {
                    "item": "BirchTree",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(351, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 22,
            "item": "EquipmentHats20",
            "smithing": 10,
            "materials": [
                {
                    "item": "EquipmentHats17",
                    "quantity": 1
                },
                {
                    "item": "IronBar",
                    "quantity": 15
                },
                {
                    "item": "Copper",
                    "quantity": 80
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(352, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 23,
            "item": "EquipmentPendant10",
            "smithing": 10,
            "materials": [
                {
                    "item": "EquipmentBows1",
                    "quantity": 1
                },
                {
                    "item": "EquipmentWands1",
                    "quantity": 1
                },
                {
                    "item": "TestObj1",
                    "quantity": 2
                },
                {
                    "item": "CraftMat1",
                    "quantity": 300
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(353, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 24,
            "item": "FishingRod2",
            "smithing": 10,
            "materials": [
                {
                    "item": "CopperBar",
                    "quantity": 200
                },
                {
                    "item": "Fish1",
                    "quantity": 180
                }
            ],
            "reaches": 4
        }),
        new PackMuleCraftBase(354, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 25,
            "item": "CatchingNet2",
            "smithing": 10,
            "materials": [
                {
                    "item": "JungleTree",
                    "quantity": 500
                },
                {
                    "item": "Bug1",
                    "quantity": 400
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(355, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 26,
            "item": "EquipmentRings2",
            "smithing": 11,
            "materials": [
                {
                    "item": "CopperBar",
                    "quantity": 100
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(356, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 27,
            "item": "EquipmentShoes7",
            "smithing": 11,
            "materials": [
                {
                    "item": "EquipmentShoes1",
                    "quantity": 1
                },
                {
                    "item": "Jungle1",
                    "quantity": 100
                },
                {
                    "item": "JungleTree",
                    "quantity": 40
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(357, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 28,
            "item": "EquipmentWands2",
            "smithing": 12,
            "materials": [
                {
                    "item": "Jungle1",
                    "quantity": 125
                },
                {
                    "item": "CopperBar",
                    "quantity": 30
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(358, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 29,
            "item": "EquipmentPants18",
            "smithing": 12,
            "materials": [
                {
                    "item": "EquipmentPants1",
                    "quantity": 3
                },
                {
                    "item": "Iron",
                    "quantity": 200
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(359, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 30,
            "item": "EquipmentBows3",
            "smithing": 12,
            "materials": [
                {
                    "item": "Jungle1",
                    "quantity": 125
                },
                {
                    "item": "BirchTree",
                    "quantity": 100
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(360, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 31,
            "item": "TestObj7",
            "smithing": 12,
            "materials": [
                {
                    "item": "Jungle1",
                    "quantity": 125
                },
                {
                    "item": "CraftMat5",
                    "quantity": 125
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(361, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 32,
            "item": "EquipmentShirts12",
            "smithing": 13,
            "materials": [
                {
                    "item": "IronBar",
                    "quantity": 25
                },
                {
                    "item": "JungleTree",
                    "quantity": 60
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(362, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 33,
            "item": "EquipmentTools3",
            "smithing": 13,
            "materials": [
                {
                    "item": "Iron",
                    "quantity": 100
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(363, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 34,
            "item": "EquipmentRings3",
            "smithing": 13,
            "materials": [
                {
                    "item": "IronBar",
                    "quantity": 600
                }
            ],
            "reaches": 5
        }),
        new PackMuleCraftBase(364, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 35,
            "item": "EquipmentShoes15",
            "smithing": 13,
            "materials": [
                {
                    "item": "EquipmentShoes1",
                    "quantity": 1
                },
                {
                    "item": "CraftMat5",
                    "quantity": 500
                },
                {
                    "item": "IronBar",
                    "quantity": 125
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(365, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 36,
            "item": "EquipmentToolsHatchet1",
            "smithing": 14,
            "materials": [
                {
                    "item": "JungleTree",
                    "quantity": 200
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(366, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 37,
            "item": "MaxCapBag2",
            "smithing": 14,
            "materials": [
                {
                    "item": "Iron",
                    "quantity": 500
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(367, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 38,
            "item": "EquipmentShirts20",
            "smithing": 14,
            "materials": [
                {
                    "item": "EquipmentShirts11",
                    "quantity": 1
                },
                {
                    "item": "TestObj7",
                    "quantity": 1
                },
                {
                    "item": "BirchTree",
                    "quantity": 325
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(368, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 39,
            "item": "EquipmentPants23",
            "smithing": 14,
            "materials": [
                {
                    "item": "EquipmentPants18",
                    "quantity": 2
                },
                {
                    "item": "Bug1",
                    "quantity": 500
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(369, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 40,
            "item": "MaxCapBagTr1",
            "smithing": 15,
            "materials": [
                {
                    "item": "Critter1",
                    "quantity": 200
                },
                {
                    "item": "Refinery1",
                    "quantity": 3
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(370, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 41,
            "item": "MaxCapBagS1",
            "smithing": 15,
            "materials": [
                {
                    "item": "Soul1",
                    "quantity": 200
                },
                {
                    "item": "Refinery1",
                    "quantity": 3
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(371, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 42,
            "item": "MaxCapBagB2",
            "smithing": 15,
            "materials": [
                {
                    "item": "Bug2",
                    "quantity": 425
                },
                {
                    "item": "PureWater",
                    "quantity": 2
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(372, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 43,
            "item": "MaxCapBagFi2",
            "smithing": 15,
            "materials": [
                {
                    "item": "Fish2",
                    "quantity": 425
                },
                {
                    "item": "PureWater",
                    "quantity": 2
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(373, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 44,
            "item": "MaxCapBag9",
            "smithing": 15,
            "materials": [
                {
                    "item": "BirchTree",
                    "quantity": 500
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(374, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 45,
            "item": "MaxCapBagT3",
            "smithing": 15,
            "materials": [
                {
                    "item": "ForestTree",
                    "quantity": 2000
                }
            ],
            "reaches": 6
        }),
        new PackMuleCraftBase(375, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 46,
            "item": "MaxCapBag3",
            "smithing": 15,
            "materials": [
                {
                    "item": "Gold",
                    "quantity": 2000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(376, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 47,
            "item": "EquipmentHats28",
            "smithing": 15,
            "materials": [
                {
                    "item": "EquipmentHats17",
                    "quantity": 1
                },
                {
                    "item": "Bug1",
                    "quantity": 2000
                },
                {
                    "item": "GoldBar",
                    "quantity": 200
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(377, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 48,
            "item": "TrapBoxSet2",
            "smithing": 16,
            "materials": [
                {
                    "item": "Critter1A",
                    "quantity": 1
                },
                {
                    "item": "Refinery1",
                    "quantity": 5
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(378, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 49,
            "item": "Bullet",
            "smithing": 16,
            "materials": [
                {
                    "item": "ForestTree",
                    "quantity": 10
                },
                {
                    "item": "Bug1",
                    "quantity": 10
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(379, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 50,
            "item": "WorshipSkull2",
            "smithing": 16,
            "materials": [
                {
                    "item": "Soul1",
                    "quantity": 250
                },
                {
                    "item": "Refinery1",
                    "quantity": 5
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(380, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 51,
            "item": "FishingRod3",
            "smithing": 16,
            "materials": [
                {
                    "item": "IronBar",
                    "quantity": 300
                },
                {
                    "item": "Fish2",
                    "quantity": 650
                },
                {
                    "item": "PureWater",
                    "quantity": 3
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(381, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 52,
            "item": "CatchingNet3",
            "smithing": 16,
            "materials": [
                {
                    "item": "ForestTree",
                    "quantity": 800
                },
                {
                    "item": "Bug2",
                    "quantity": 850
                },
                {
                    "item": "PureWater",
                    "quantity": 3
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(382, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 53,
            "item": "EquipmentRings14",
            "smithing": 16,
            "materials": [
                {
                    "item": "EquipmentRings2",
                    "quantity": 1
                },
                {
                    "item": "EquipmentRings3",
                    "quantity": 1
                },
                {
                    "item": "Jungle1",
                    "quantity": 1000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(383, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 54,
            "item": "EquipmentBows5",
            "smithing": 17,
            "materials": [
                {
                    "item": "EquipmentBows3",
                    "quantity": 1
                },
                {
                    "item": "GoldBar",
                    "quantity": 250
                },
                {
                    "item": "PureWater",
                    "quantity": 8
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(384, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 55,
            "item": "EquipmentWands5",
            "smithing": 17,
            "materials": [
                {
                    "item": "EquipmentWands2",
                    "quantity": 1
                },
                {
                    "item": "CraftMat7",
                    "quantity": 1000
                },
                {
                    "item": "PureWater",
                    "quantity": 8
                }
            ],
            "reaches": 7
        }),
        new PackMuleCraftBase(385, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 56,
            "item": "TestObj3",
            "smithing": 17,
            "materials": [
                {
                    "item": "ForestTree",
                    "quantity": 1250
                },
                {
                    "item": "TestObj7",
                    "quantity": 1
                },
                {
                    "item": "PureWater",
                    "quantity": 8
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(386, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 57,
            "item": "MaxCapBagB3",
            "smithing": 17,
            "materials": [
                {
                    "item": "Bug2",
                    "quantity": 2000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(387, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 58,
            "item": "MaxCapBagFi3",
            "smithing": 17,
            "materials": [
                {
                    "item": "Fish2",
                    "quantity": 2000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(388, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 59,
            "item": "EquipmentPendant36",
            "smithing": 18,
            "materials": [
                {
                    "item": "Bug2",
                    "quantity": 600
                },
                {
                    "item": "PureWater",
                    "quantity": 20
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(389, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 60,
            "item": "EquipmentPants4",
            "smithing": 18,
            "materials": [
                {
                    "item": "EquipmentPants2",
                    "quantity": 1
                },
                {
                    "item": "Fish1",
                    "quantity": 500
                },
                {
                    "item": "GoldBar",
                    "quantity": 300
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(390, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 61,
            "item": "MaxCapBagM4",
            "smithing": 18,
            "materials": [
                {
                    "item": "DesertA1b",
                    "quantity": 1
                },
                {
                    "item": "CraftMat7",
                    "quantity": 1700
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(391, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 62,
            "item": "BulletB",
            "smithing": 20,
            "materials": [
                {
                    "item": "Gold",
                    "quantity": 15
                },
                {
                    "item": "Bullet",
                    "quantity": 2
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(392, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 63,
            "item": "EquipmentShoes3",
            "smithing": 20,
            "materials": [
                {
                    "item": "EquipmentShoes15",
                    "quantity": 1
                },
                {
                    "item": "GoldBar",
                    "quantity": 600
                },
                {
                    "item": "PureWater",
                    "quantity": 4
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(393, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 64,
            "item": "EquipmentToolsHatchet2",
            "smithing": 20,
            "materials": [
                {
                    "item": "EquipmentToolsHatchet1",
                    "quantity": 1
                },
                {
                    "item": "Quest19",
                    "quantity": 5
                },
                {
                    "item": "DesertA3",
                    "quantity": 2000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(394, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 65,
            "item": "EquipmentShoes16",
            "smithing": 22,
            "materials": [
                {
                    "item": "EquipmentShoes3",
                    "quantity": 1
                },
                {
                    "item": "PureWater",
                    "quantity": 9
                },
                {
                    "item": "Copper",
                    "quantity": 1500
                },
                {
                    "item": "Iron",
                    "quantity": 1200
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(395, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 66,
            "item": "CatchingNet4",
            "smithing": 22,
            "materials": [
                {
                    "item": "Quest19",
                    "quantity": 5
                },
                {
                    "item": "Bug2",
                    "quantity": 2500
                },
                {
                    "item": "CatchingNet3",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(396, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 67,
            "item": "EquipmentShoes19",
            "smithing": 22,
            "materials": [
                {
                    "item": "EquipmentShoes3",
                    "quantity": 1
                },
                {
                    "item": "PureWater",
                    "quantity": 9
                },
                {
                    "item": "Bug1",
                    "quantity": 2000
                },
                {
                    "item": "Bug2",
                    "quantity": 1250
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(397, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 68,
            "item": "EquipmentBows6",
            "smithing": 23,
            "materials": [
                {
                    "item": "EquipmentBows5",
                    "quantity": 1
                },
                {
                    "item": "TreeInterior1b",
                    "quantity": 3
                },
                {
                    "item": "Fish4",
                    "quantity": 1400
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(398, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 69,
            "item": "EquipmentWands6",
            "smithing": 23,
            "materials": [
                {
                    "item": "EquipmentWands5",
                    "quantity": 1
                },
                {
                    "item": "Sewers1b",
                    "quantity": 3
                },
                {
                    "item": "Bug4",
                    "quantity": 4000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(399, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 70,
            "item": "EquipmentRings11",
            "smithing": 23,
            "materials": [
                {
                    "item": "Fish1",
                    "quantity": 10000
                },
                {
                    "item": "Sewers1b",
                    "quantity": 4
                },
                {
                    "item": "PureWater",
                    "quantity": 15
                }
            ],
            "reaches": 8
        }),
        new PackMuleCraftBase(400, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 71,
            "item": "TestObj13",
            "smithing": 24,
            "materials": [
                {
                    "item": "EquipmentHats20",
                    "quantity": 1
                },
                {
                    "item": "GoldBar",
                    "quantity": 400
                },
                {
                    "item": "DesertA1b",
                    "quantity": 2
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(401, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 72,
            "item": "EquipmentHats41",
            "smithing": 24,
            "materials": [
                {
                    "item": "EquipmentHats3",
                    "quantity": 1
                },
                {
                    "item": "PalmTree",
                    "quantity": 2000
                },
                {
                    "item": "DesertA1b",
                    "quantity": 2
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(402, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 73,
            "item": "EquipmentShoes18",
            "smithing": 24,
            "materials": [
                {
                    "item": "EquipmentShoes3",
                    "quantity": 1
                },
                {
                    "item": "PureWater",
                    "quantity": 9
                },
                {
                    "item": "Fish1",
                    "quantity": 1250
                },
                {
                    "item": "Fish2",
                    "quantity": 1000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(403, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 74,
            "item": "EquipmentShoes17",
            "smithing": 24,
            "materials": [
                {
                    "item": "EquipmentShoes3",
                    "quantity": 1
                },
                {
                    "item": "PureWater",
                    "quantity": 9
                },
                {
                    "item": "JungleTree",
                    "quantity": 1600
                },
                {
                    "item": "ForestTree",
                    "quantity": 1000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(404, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 75,
            "item": "MaxCapBagT4",
            "smithing": 24,
            "materials": [
                {
                    "item": "PalmTree",
                    "quantity": 7500
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(405, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 76,
            "item": "MaxCapBag4",
            "smithing": 24,
            "materials": [
                {
                    "item": "Plat",
                    "quantity": 7500
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(406, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 77,
            "item": "EquipmentPendant16",
            "smithing": 28,
            "materials": [
                {
                    "item": "EquipmentPendant10",
                    "quantity": 1
                },
                {
                    "item": "DesertA1b",
                    "quantity": 4
                },
                {
                    "item": "PureWater",
                    "quantity": 20
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(407, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 78,
            "item": "EquipmentPendant26",
            "smithing": 25,
            "materials": [
                {
                    "item": "EquipmentPendant16",
                    "quantity": 1
                },
                {
                    "item": "PureWater",
                    "quantity": 25
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(408, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 79,
            "item": "EquipmentToolsHatchet4",
            "smithing": 26,
            "materials": [
                {
                    "item": "EquipmentToolsHatchet2",
                    "quantity": 1
                },
                {
                    "item": "PalmTree",
                    "quantity": 6500
                },
                {
                    "item": "CraftMat7",
                    "quantity": 5000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(409, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 80,
            "item": "MaxCapBagB4",
            "smithing": 27,
            "materials": [
                {
                    "item": "Bug4",
                    "quantity": 7500
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(410, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 81,
            "item": "MaxCapBagFi4",
            "smithing": 27,
            "materials": [
                {
                    "item": "Fish4",
                    "quantity": 2500
                },
                {
                    "item": "Fish1",
                    "quantity": 5000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(411, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 82,
            "item": "MaxCapBagS3",
            "smithing": 28,
            "materials": [
                {
                    "item": "Soul2",
                    "quantity": 1500
                },
                {
                    "item": "Refinery1",
                    "quantity": 20
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(412, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 83,
            "item": "WorshipSkull3",
            "smithing": 29,
            "materials": [
                {
                    "item": "Soul2",
                    "quantity": 1200
                },
                {
                    "item": "Refinery1",
                    "quantity": 25
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(413, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 84,
            "item": "CatchingNet5",
            "smithing": 29,
            "materials": [
                {
                    "item": "Bug4",
                    "quantity": 7000
                },
                {
                    "item": "Plat",
                    "quantity": 3000
                },
                {
                    "item": "CatchingNet4",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(414, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 85,
            "item": "MaxCapBagM5",
            "smithing": 30,
            "materials": [
                {
                    "item": "Sewers1b",
                    "quantity": 3
                },
                {
                    "item": "TreeInterior1b",
                    "quantity": 4
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(415, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 86,
            "item": "BadgeD2",
            "smithing": 30,
            "materials": [
                {
                    "item": "Fish4",
                    "quantity": 4000
                },
                {
                    "item": "Bug4",
                    "quantity": 8000
                },
                {
                    "item": "PureWater2",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(416, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 87,
            "item": "MaxCapBagB5",
            "smithing": 35,
            "materials": [
                {
                    "item": "Bug5",
                    "quantity": 10000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(417, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 88,
            "item": "MaxCapBagT5",
            "smithing": 35,
            "materials": [
                {
                    "item": "SaharanFoal",
                    "quantity": 20000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(418, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 89,
            "item": "FoodWorship1",
            "smithing": 36,
            "materials": [
                {
                    "item": "Soul2",
                    "quantity": 70
                },
                {
                    "item": "PureWater",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(419, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 90,
            "item": "EquipmentHats53",
            "smithing": 36,
            "materials": [
                {
                    "item": "Critter1",
                    "quantity": 5000
                },
                {
                    "item": "DementiaBar",
                    "quantity": 300
                }
            ],
            "reaches": 9
        }),
        new PackMuleCraftBase(420, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 91,
            "item": "EquipmentShirts15",
            "smithing": 37,
            "materials": [
                {
                    "item": "Soul1",
                    "quantity": 1000
                },
                {
                    "item": "DementiaBar",
                    "quantity": 350
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(421, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 92,
            "item": "MaxCapBagS4",
            "smithing": 37,
            "materials": [
                {
                    "item": "Soul3",
                    "quantity": 10000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(422, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 93,
            "item": "EquipmentToolsHatchet5",
            "smithing": 38,
            "materials": [
                {
                    "item": "EquipmentToolsHatchet4",
                    "quantity": 1
                },
                {
                    "item": "SaharanFoal",
                    "quantity": 15000
                },
                {
                    "item": "Refinery1",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(423, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 94,
            "item": "CatchingNet6",
            "smithing": 38,
            "materials": [
                {
                    "item": "Bug5",
                    "quantity": 15000
                },
                {
                    "item": "Refinery1",
                    "quantity": 50
                },
                {
                    "item": "CatchingNet5",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(424, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 95,
            "item": "EquipmentShoes5",
            "smithing": 39,
            "materials": [
                {
                    "item": "Critter1A",
                    "quantity": 3
                },
                {
                    "item": "DementiaBar",
                    "quantity": 500
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(425, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 96,
            "item": "EquipmentBows7",
            "smithing": 39,
            "materials": [
                {
                    "item": "EquipmentBows6",
                    "quantity": 1
                },
                {
                    "item": "Soul1",
                    "quantity": 7000
                },
                {
                    "item": "Refinery1",
                    "quantity": 150
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(426, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 97,
            "item": "EquipmentWands3",
            "smithing": 39,
            "materials": [
                {
                    "item": "EquipmentWands6",
                    "quantity": 1
                },
                {
                    "item": "SaharanFoal",
                    "quantity": 10000
                },
                {
                    "item": "Refinery1",
                    "quantity": 150
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(427, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 98,
            "item": "WorshipSkull4",
            "smithing": 40,
            "materials": [
                {
                    "item": "Soul3",
                    "quantity": 7000
                },
                {
                    "item": "Refinery1",
                    "quantity": 50
                },
                {
                    "item": "WorshipSkull3",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(428, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 99,
            "item": "EquipmentHats54",
            "smithing": 43,
            "materials": [
                {
                    "item": "EquipmentHats53",
                    "quantity": 1
                },
                {
                    "item": "Refinery3",
                    "quantity": 500
                },
                {
                    "item": "VoidBar",
                    "quantity": 1000
                },
                {
                    "item": "PureWater2",
                    "quantity": 5
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(429, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 100,
            "item": "MaxCapBagB6",
            "smithing": 43,
            "materials": [
                {
                    "item": "Bug6",
                    "quantity": 30000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(430, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 101,
            "item": "MaxCapBagFi6",
            "smithing": 43,
            "materials": [
                {
                    "item": "Fish4",
                    "quantity": 40000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(431, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 102,
            "item": "MaxCapBagS5",
            "smithing": 44,
            "materials": [
                {
                    "item": "Soul3",
                    "quantity": 30000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(432, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 103,
            "item": "EquipmentShirts27",
            "smithing": 44,
            "materials": [
                {
                    "item": "EquipmentShirts15",
                    "quantity": 1
                },
                {
                    "item": "SnowC3",
                    "quantity": 75000
                },
                {
                    "item": "VoidBar",
                    "quantity": 500
                },
                {
                    "item": "PureWater2",
                    "quantity": 4
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(433, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 104,
            "item": "CatchingNet7",
            "smithing": 45,
            "materials": [
                {
                    "item": "Bug6",
                    "quantity": 50000
                },
                {
                    "item": "CatchingNet6",
                    "quantity": 1
                },
                {
                    "item": "PureWater2",
                    "quantity": 5
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(434, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 105,
            "item": "EquipmentHats60",
            "smithing": 48,
            "materials": [
                {
                    "item": "EquipmentHats54",
                    "quantity": 1
                },
                {
                    "item": "Refinery4",
                    "quantity": 150
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(435, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 106,
            "item": "EquipmentHats59",
            "smithing": 48,
            "materials": [
                {
                    "item": "EquipmentHats54",
                    "quantity": 1
                },
                {
                    "item": "Refinery4",
                    "quantity": 150
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(436, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 107,
            "item": "EquipmentHats58",
            "smithing": 48,
            "materials": [
                {
                    "item": "EquipmentHats54",
                    "quantity": 1
                },
                {
                    "item": "Refinery4",
                    "quantity": 150
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(437, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 108,
            "item": "EquipmentShirts28",
            "smithing": 49,
            "materials": [
                {
                    "item": "EquipmentShirts27",
                    "quantity": 1
                },
                {
                    "item": "Refinery4",
                    "quantity": 250
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(438, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 109,
            "item": "EquipmentShirts30",
            "smithing": 49,
            "materials": [
                {
                    "item": "EquipmentShirts27",
                    "quantity": 1
                },
                {
                    "item": "Refinery4",
                    "quantity": 250
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(439, <PackMuleCraftModel>{
            "list": "Up to Tab 3",
            "order": 110,
            "item": "EquipmentShirts29",
            "smithing": 49,
            "materials": [
                {
                    "item": "EquipmentShirts27",
                    "quantity": 1
                },
                {
                    "item": "Refinery4",
                    "quantity": 250
                }
            ],
            "reaches": 10
        }),
        new PackMuleCraftBase(440, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 1,
            "item": "EquipmentWands1",
            "smithing": 1,
            "materials": [
                {
                    "item": "Grasslands3",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(441, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 2,
            "item": "EquipmentShirts1",
            "smithing": 1,
            "materials": [
                {
                    "item": "CraftMat1",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(442, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 3,
            "item": "EquipmentBows1",
            "smithing": 1,
            "materials": [
                {
                    "item": "Grasslands3",
                    "quantity": 1
                }
            ],
            "reaches": 1
        }),
        new PackMuleCraftBase(443, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 4,
            "item": "TestObj1",
            "smithing": 1,
            "materials": [
                {
                    "item": "Grasslands3",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(444, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 5,
            "item": "EquipmentPants1",
            "smithing": 2,
            "materials": [
                {
                    "item": "Grasslands2",
                    "quantity": 6
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(445, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 6,
            "item": "EquipmentToolsHatchet3",
            "smithing": 3,
            "materials": [
                {
                    "item": "OakTree",
                    "quantity": 6
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(446, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 7,
            "item": "EquipmentTools2",
            "smithing": 3,
            "materials": [
                {
                    "item": "Copper",
                    "quantity": 8
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(447, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 8,
            "item": "MaxCapBag7",
            "smithing": 3,
            "materials": [
                {
                    "item": "OakTree",
                    "quantity": 50
                }
            ],
            "reaches": 2
        }),
        new PackMuleCraftBase(448, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 9,
            "item": "MaxCapBag1",
            "smithing": 3,
            "materials": [
                {
                    "item": "Copper",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(449, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 10,
            "item": "EquipmentHats15",
            "smithing": 4,
            "materials": [
                {
                    "item": "Grasslands2",
                    "quantity": 20
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(450, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 11,
            "item": "EquipmentPunching2",
            "smithing": 4,
            "materials": [
                {
                    "item": "Copper",
                    "quantity": 20
                },
                {
                    "item": "CraftMat5",
                    "quantity": 20
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(451, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 12,
            "item": "EquipmentShoes9",
            "smithing": 6,
            "materials": [
                {
                    "item": "Grasslands3",
                    "quantity": 12
                },
                {
                    "item": "CraftMat1",
                    "quantity": 10
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(452, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 13,
            "item": "EquipmentHats17",
            "smithing": 6,
            "materials": [
                {
                    "item": "Copper",
                    "quantity": 20
                },
                {
                    "item": "Grasslands3",
                    "quantity": 40
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(453, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 14,
            "item": "MaxCapBagM2",
            "smithing": 6,
            "materials": [
                {
                    "item": "CraftMat1",
                    "quantity": 50
                },
                {
                    "item": "Grasslands2",
                    "quantity": 50
                }
            ],
            "reaches": 3
        }),
        new PackMuleCraftBase(454, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 15,
            "item": "EquipmentShirts11",
            "smithing": 7,
            "materials": [
                {
                    "item": "Copper",
                    "quantity": 25
                },
                {
                    "item": "CraftMat5",
                    "quantity": 120
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(455, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 16,
            "item": "EquipmentPants2",
            "smithing": 8,
            "materials": [
                {
                    "item": "CopperBar",
                    "quantity": 10
                },
                {
                    "item": "OakTree",
                    "quantity": 150
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(456, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 17,
            "item": "MaxCapBagB1",
            "smithing": 9,
            "materials": [
                {
                    "item": "Bug1",
                    "quantity": 180
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(457, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 18,
            "item": "MaxCapBagFi1",
            "smithing": 9,
            "materials": [
                {
                    "item": "Fish1",
                    "quantity": 180
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(458, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 19,
            "item": "EquipmentShoes1",
            "smithing": 10,
            "materials": [
                {
                    "item": "CopperBar",
                    "quantity": 30
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(459, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 20,
            "item": "EquipmentHats3",
            "smithing": 10,
            "materials": [
                {
                    "item": "EquipmentHats17",
                    "quantity": 1
                },
                {
                    "item": "IronBar",
                    "quantity": 15
                },
                {
                    "item": "CraftMat1",
                    "quantity": 40
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(460, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 21,
            "item": "EquipmentHats16",
            "smithing": 10,
            "materials": [
                {
                    "item": "EquipmentHats17",
                    "quantity": 1
                },
                {
                    "item": "IronBar",
                    "quantity": 15
                },
                {
                    "item": "BirchTree",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(461, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 22,
            "item": "EquipmentHats20",
            "smithing": 10,
            "materials": [
                {
                    "item": "EquipmentHats17",
                    "quantity": 1
                },
                {
                    "item": "IronBar",
                    "quantity": 15
                },
                {
                    "item": "Copper",
                    "quantity": 80
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(462, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 23,
            "item": "EquipmentPendant10",
            "smithing": 10,
            "materials": [
                {
                    "item": "EquipmentBows1",
                    "quantity": 1
                },
                {
                    "item": "EquipmentWands1",
                    "quantity": 1
                },
                {
                    "item": "TestObj1",
                    "quantity": 2
                },
                {
                    "item": "CraftMat1",
                    "quantity": 300
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(463, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 24,
            "item": "FishingRod2",
            "smithing": 10,
            "materials": [
                {
                    "item": "CopperBar",
                    "quantity": 200
                },
                {
                    "item": "Fish1",
                    "quantity": 180
                }
            ],
            "reaches": 4
        }),
        new PackMuleCraftBase(464, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 25,
            "item": "CatchingNet2",
            "smithing": 10,
            "materials": [
                {
                    "item": "JungleTree",
                    "quantity": 500
                },
                {
                    "item": "Bug1",
                    "quantity": 400
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(465, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 26,
            "item": "EquipmentRings2",
            "smithing": 11,
            "materials": [
                {
                    "item": "CopperBar",
                    "quantity": 100
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(466, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 27,
            "item": "EquipmentShoes7",
            "smithing": 11,
            "materials": [
                {
                    "item": "EquipmentShoes1",
                    "quantity": 1
                },
                {
                    "item": "Jungle1",
                    "quantity": 100
                },
                {
                    "item": "JungleTree",
                    "quantity": 40
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(467, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 28,
            "item": "EquipmentWands2",
            "smithing": 12,
            "materials": [
                {
                    "item": "Jungle1",
                    "quantity": 125
                },
                {
                    "item": "CopperBar",
                    "quantity": 30
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(468, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 29,
            "item": "EquipmentPants18",
            "smithing": 12,
            "materials": [
                {
                    "item": "EquipmentPants1",
                    "quantity": 3
                },
                {
                    "item": "Iron",
                    "quantity": 200
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(469, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 30,
            "item": "EquipmentBows3",
            "smithing": 12,
            "materials": [
                {
                    "item": "Jungle1",
                    "quantity": 125
                },
                {
                    "item": "BirchTree",
                    "quantity": 100
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(470, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 31,
            "item": "TestObj7",
            "smithing": 12,
            "materials": [
                {
                    "item": "Jungle1",
                    "quantity": 125
                },
                {
                    "item": "CraftMat5",
                    "quantity": 125
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(471, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 32,
            "item": "EquipmentShirts12",
            "smithing": 13,
            "materials": [
                {
                    "item": "IronBar",
                    "quantity": 25
                },
                {
                    "item": "JungleTree",
                    "quantity": 60
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(472, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 33,
            "item": "EquipmentTools3",
            "smithing": 13,
            "materials": [
                {
                    "item": "Iron",
                    "quantity": 100
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(473, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 34,
            "item": "EquipmentRings3",
            "smithing": 13,
            "materials": [
                {
                    "item": "IronBar",
                    "quantity": 600
                }
            ],
            "reaches": 5
        }),
        new PackMuleCraftBase(474, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 35,
            "item": "EquipmentShoes15",
            "smithing": 13,
            "materials": [
                {
                    "item": "EquipmentShoes1",
                    "quantity": 1
                },
                {
                    "item": "CraftMat5",
                    "quantity": 500
                },
                {
                    "item": "IronBar",
                    "quantity": 125
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(475, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 36,
            "item": "EquipmentToolsHatchet1",
            "smithing": 14,
            "materials": [
                {
                    "item": "JungleTree",
                    "quantity": 200
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(476, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 37,
            "item": "MaxCapBag2",
            "smithing": 14,
            "materials": [
                {
                    "item": "Iron",
                    "quantity": 500
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(477, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 38,
            "item": "EquipmentShirts20",
            "smithing": 14,
            "materials": [
                {
                    "item": "EquipmentShirts11",
                    "quantity": 1
                },
                {
                    "item": "TestObj7",
                    "quantity": 1
                },
                {
                    "item": "BirchTree",
                    "quantity": 325
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(478, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 39,
            "item": "EquipmentPants23",
            "smithing": 14,
            "materials": [
                {
                    "item": "EquipmentPants18",
                    "quantity": 2
                },
                {
                    "item": "Bug1",
                    "quantity": 500
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(479, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 40,
            "item": "MaxCapBagTr1",
            "smithing": 15,
            "materials": [
                {
                    "item": "Critter1",
                    "quantity": 200
                },
                {
                    "item": "Refinery1",
                    "quantity": 3
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(480, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 41,
            "item": "MaxCapBagS1",
            "smithing": 15,
            "materials": [
                {
                    "item": "Soul1",
                    "quantity": 200
                },
                {
                    "item": "Refinery1",
                    "quantity": 3
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(481, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 42,
            "item": "MaxCapBagB2",
            "smithing": 15,
            "materials": [
                {
                    "item": "Bug2",
                    "quantity": 425
                },
                {
                    "item": "PureWater",
                    "quantity": 2
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(482, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 43,
            "item": "MaxCapBagFi2",
            "smithing": 15,
            "materials": [
                {
                    "item": "Fish2",
                    "quantity": 425
                },
                {
                    "item": "PureWater",
                    "quantity": 2
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(483, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 44,
            "item": "MaxCapBag9",
            "smithing": 15,
            "materials": [
                {
                    "item": "BirchTree",
                    "quantity": 500
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(484, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 45,
            "item": "MaxCapBagT3",
            "smithing": 15,
            "materials": [
                {
                    "item": "ForestTree",
                    "quantity": 2000
                }
            ],
            "reaches": 6
        }),
        new PackMuleCraftBase(485, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 46,
            "item": "EquipmentHats28",
            "smithing": 15,
            "materials": [
                {
                    "item": "EquipmentHats17",
                    "quantity": 1
                },
                {
                    "item": "Bug1",
                    "quantity": 2000
                },
                {
                    "item": "GoldBar",
                    "quantity": 200
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(486, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 47,
            "item": "TrapBoxSet2",
            "smithing": 16,
            "materials": [
                {
                    "item": "Critter1A",
                    "quantity": 1
                },
                {
                    "item": "Refinery1",
                    "quantity": 5
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(487, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 48,
            "item": "Bullet",
            "smithing": 16,
            "materials": [
                {
                    "item": "ForestTree",
                    "quantity": 10
                },
                {
                    "item": "Bug1",
                    "quantity": 10
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(488, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 49,
            "item": "WorshipSkull2",
            "smithing": 16,
            "materials": [
                {
                    "item": "Soul1",
                    "quantity": 250
                },
                {
                    "item": "Refinery1",
                    "quantity": 5
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(489, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 50,
            "item": "FishingRod3",
            "smithing": 16,
            "materials": [
                {
                    "item": "IronBar",
                    "quantity": 300
                },
                {
                    "item": "Fish2",
                    "quantity": 650
                },
                {
                    "item": "PureWater",
                    "quantity": 3
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(490, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 51,
            "item": "CatchingNet3",
            "smithing": 16,
            "materials": [
                {
                    "item": "ForestTree",
                    "quantity": 800
                },
                {
                    "item": "Bug2",
                    "quantity": 850
                },
                {
                    "item": "PureWater",
                    "quantity": 3
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(491, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 52,
            "item": "EquipmentRings14",
            "smithing": 16,
            "materials": [
                {
                    "item": "EquipmentRings2",
                    "quantity": 1
                },
                {
                    "item": "EquipmentRings3",
                    "quantity": 1
                },
                {
                    "item": "Jungle1",
                    "quantity": 1000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(492, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 53,
            "item": "EquipmentBows5",
            "smithing": 17,
            "materials": [
                {
                    "item": "EquipmentBows3",
                    "quantity": 1
                },
                {
                    "item": "GoldBar",
                    "quantity": 250
                },
                {
                    "item": "PureWater",
                    "quantity": 8
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(493, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 54,
            "item": "EquipmentWands5",
            "smithing": 17,
            "materials": [
                {
                    "item": "EquipmentWands2",
                    "quantity": 1
                },
                {
                    "item": "CraftMat7",
                    "quantity": 1000
                },
                {
                    "item": "PureWater",
                    "quantity": 8
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(494, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 55,
            "item": "TestObj3",
            "smithing": 17,
            "materials": [
                {
                    "item": "ForestTree",
                    "quantity": 1250
                },
                {
                    "item": "TestObj7",
                    "quantity": 1
                },
                {
                    "item": "PureWater",
                    "quantity": 8
                }
            ],
            "reaches": 7
        }),
        new PackMuleCraftBase(495, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 56,
            "item": "MaxCapBagB3",
            "smithing": 17,
            "materials": [
                {
                    "item": "Bug2",
                    "quantity": 2000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(496, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 57,
            "item": "MaxCapBagFi3",
            "smithing": 17,
            "materials": [
                {
                    "item": "Fish2",
                    "quantity": 2000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(497, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 58,
            "item": "EquipmentPendant36",
            "smithing": 18,
            "materials": [
                {
                    "item": "Bug2",
                    "quantity": 600
                },
                {
                    "item": "PureWater",
                    "quantity": 20
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(498, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 59,
            "item": "EquipmentPants4",
            "smithing": 18,
            "materials": [
                {
                    "item": "EquipmentPants2",
                    "quantity": 1
                },
                {
                    "item": "Fish1",
                    "quantity": 500
                },
                {
                    "item": "GoldBar",
                    "quantity": 300
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(499, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 60,
            "item": "MaxCapBagM4",
            "smithing": 18,
            "materials": [
                {
                    "item": "DesertA1b",
                    "quantity": 1
                },
                {
                    "item": "CraftMat7",
                    "quantity": 1700
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(500, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 61,
            "item": "EquipmentShoes3",
            "smithing": 20,
            "materials": [
                {
                    "item": "EquipmentShoes15",
                    "quantity": 1
                },
                {
                    "item": "GoldBar",
                    "quantity": 600
                },
                {
                    "item": "PureWater",
                    "quantity": 4
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(501, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 62,
            "item": "EquipmentShoes16",
            "smithing": 22,
            "materials": [
                {
                    "item": "EquipmentShoes3",
                    "quantity": 1
                },
                {
                    "item": "PureWater",
                    "quantity": 9
                },
                {
                    "item": "Copper",
                    "quantity": 1500
                },
                {
                    "item": "Iron",
                    "quantity": 1200
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(502, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 63,
            "item": "EquipmentShoes19",
            "smithing": 22,
            "materials": [
                {
                    "item": "EquipmentShoes3",
                    "quantity": 1
                },
                {
                    "item": "PureWater",
                    "quantity": 9
                },
                {
                    "item": "Bug1",
                    "quantity": 2000
                },
                {
                    "item": "Bug2",
                    "quantity": 1250
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(503, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 64,
            "item": "EquipmentBows6",
            "smithing": 23,
            "materials": [
                {
                    "item": "EquipmentBows5",
                    "quantity": 1
                },
                {
                    "item": "TreeInterior1b",
                    "quantity": 3
                },
                {
                    "item": "Fish4",
                    "quantity": 1400
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(504, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 65,
            "item": "EquipmentWands6",
            "smithing": 23,
            "materials": [
                {
                    "item": "EquipmentWands5",
                    "quantity": 1
                },
                {
                    "item": "Sewers1b",
                    "quantity": 3
                },
                {
                    "item": "Bug4",
                    "quantity": 4000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(505, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 66,
            "item": "EquipmentRings11",
            "smithing": 23,
            "materials": [
                {
                    "item": "Fish1",
                    "quantity": 10000
                },
                {
                    "item": "Sewers1b",
                    "quantity": 4
                },
                {
                    "item": "PureWater",
                    "quantity": 15
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(506, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 67,
            "item": "TestObj13",
            "smithing": 24,
            "materials": [
                {
                    "item": "EquipmentHats20",
                    "quantity": 1
                },
                {
                    "item": "GoldBar",
                    "quantity": 400
                },
                {
                    "item": "DesertA1b",
                    "quantity": 2
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(507, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 68,
            "item": "EquipmentHats41",
            "smithing": 24,
            "materials": [
                {
                    "item": "EquipmentHats3",
                    "quantity": 1
                },
                {
                    "item": "PalmTree",
                    "quantity": 2000
                },
                {
                    "item": "DesertA1b",
                    "quantity": 2
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(508, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 69,
            "item": "EquipmentShoes18",
            "smithing": 24,
            "materials": [
                {
                    "item": "EquipmentShoes3",
                    "quantity": 1
                },
                {
                    "item": "PureWater",
                    "quantity": 9
                },
                {
                    "item": "Fish1",
                    "quantity": 1250
                },
                {
                    "item": "Fish2",
                    "quantity": 1000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(509, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 70,
            "item": "EquipmentShoes17",
            "smithing": 24,
            "materials": [
                {
                    "item": "EquipmentShoes3",
                    "quantity": 1
                },
                {
                    "item": "PureWater",
                    "quantity": 9
                },
                {
                    "item": "JungleTree",
                    "quantity": 1600
                },
                {
                    "item": "ForestTree",
                    "quantity": 1000
                }
            ],
            "reaches": 8
        }),
        new PackMuleCraftBase(510, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 71,
            "item": "MaxCapBagT4",
            "smithing": 24,
            "materials": [
                {
                    "item": "PalmTree",
                    "quantity": 7500
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(511, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 72,
            "item": "EquipmentPendant16",
            "smithing": 28,
            "materials": [
                {
                    "item": "EquipmentPendant10",
                    "quantity": 1
                },
                {
                    "item": "DesertA1b",
                    "quantity": 4
                },
                {
                    "item": "PureWater",
                    "quantity": 20
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(512, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 73,
            "item": "EquipmentPendant26",
            "smithing": 25,
            "materials": [
                {
                    "item": "EquipmentPendant16",
                    "quantity": 1
                },
                {
                    "item": "PureWater",
                    "quantity": 25
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(513, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 74,
            "item": "MaxCapBagB4",
            "smithing": 27,
            "materials": [
                {
                    "item": "Bug4",
                    "quantity": 7500
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(514, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 75,
            "item": "MaxCapBagFi4",
            "smithing": 27,
            "materials": [
                {
                    "item": "Fish4",
                    "quantity": 2500
                },
                {
                    "item": "Fish1",
                    "quantity": 5000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(515, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 76,
            "item": "MaxCapBagS3",
            "smithing": 28,
            "materials": [
                {
                    "item": "Soul2",
                    "quantity": 1500
                },
                {
                    "item": "Refinery1",
                    "quantity": 20
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(516, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 77,
            "item": "WorshipSkull3",
            "smithing": 29,
            "materials": [
                {
                    "item": "Soul2",
                    "quantity": 1200
                },
                {
                    "item": "Refinery1",
                    "quantity": 25
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(517, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 78,
            "item": "MaxCapBagM5",
            "smithing": 30,
            "materials": [
                {
                    "item": "Sewers1b",
                    "quantity": 3
                },
                {
                    "item": "TreeInterior1b",
                    "quantity": 4
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(518, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 79,
            "item": "BadgeD2",
            "smithing": 30,
            "materials": [
                {
                    "item": "Fish4",
                    "quantity": 4000
                },
                {
                    "item": "Bug4",
                    "quantity": 8000
                },
                {
                    "item": "PureWater2",
                    "quantity": 50
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(519, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 80,
            "item": "FoodWorship1",
            "smithing": 36,
            "materials": [
                {
                    "item": "Soul2",
                    "quantity": 70
                },
                {
                    "item": "PureWater",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(520, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 81,
            "item": "EquipmentHats53",
            "smithing": 36,
            "materials": [
                {
                    "item": "Critter1",
                    "quantity": 5000
                },
                {
                    "item": "DementiaBar",
                    "quantity": 300
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(521, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 82,
            "item": "EquipmentShirts15",
            "smithing": 37,
            "materials": [
                {
                    "item": "Soul1",
                    "quantity": 1000
                },
                {
                    "item": "DementiaBar",
                    "quantity": 350
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(522, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 83,
            "item": "MaxCapBagS4",
            "smithing": 37,
            "materials": [
                {
                    "item": "Soul3",
                    "quantity": 10000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(523, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 84,
            "item": "EquipmentShoes5",
            "smithing": 39,
            "materials": [
                {
                    "item": "Critter1A",
                    "quantity": 3
                },
                {
                    "item": "DementiaBar",
                    "quantity": 500
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(524, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 85,
            "item": "EquipmentBows7",
            "smithing": 39,
            "materials": [
                {
                    "item": "EquipmentBows6",
                    "quantity": 1
                },
                {
                    "item": "Soul1",
                    "quantity": 7000
                },
                {
                    "item": "Refinery1",
                    "quantity": 150
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(525, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 86,
            "item": "WorshipSkull4",
            "smithing": 40,
            "materials": [
                {
                    "item": "Soul3",
                    "quantity": 7000
                },
                {
                    "item": "Refinery1",
                    "quantity": 50
                },
                {
                    "item": "WorshipSkull3",
                    "quantity": 1
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(526, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 87,
            "item": "EquipmentHats54",
            "smithing": 43,
            "materials": [
                {
                    "item": "EquipmentHats53",
                    "quantity": 1
                },
                {
                    "item": "Refinery3",
                    "quantity": 500
                },
                {
                    "item": "VoidBar",
                    "quantity": 1000
                },
                {
                    "item": "PureWater2",
                    "quantity": 5
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(527, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 88,
            "item": "MaxCapBagB6",
            "smithing": 43,
            "materials": [
                {
                    "item": "Bug6",
                    "quantity": 30000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(528, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 89,
            "item": "MaxCapBagFi6",
            "smithing": 43,
            "materials": [
                {
                    "item": "Fish4",
                    "quantity": 40000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(529, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 90,
            "item": "MaxCapBagS5",
            "smithing": 44,
            "materials": [
                {
                    "item": "Soul3",
                    "quantity": 30000
                }
            ],
            "reaches": 9
        }),
        new PackMuleCraftBase(530, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 91,
            "item": "EquipmentShirts27",
            "smithing": 44,
            "materials": [
                {
                    "item": "EquipmentShirts15",
                    "quantity": 1
                },
                {
                    "item": "SnowC3",
                    "quantity": 75000
                },
                {
                    "item": "VoidBar",
                    "quantity": 500
                },
                {
                    "item": "PureWater2",
                    "quantity": 4
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(531, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 92,
            "item": "WorshipSkull5",
            "smithing": 46,
            "materials": [
                {
                    "item": "Soul4",
                    "quantity": 8000
                },
                {
                    "item": "WorshipSkull4",
                    "quantity": 1
                },
                {
                    "item": "PureWater2",
                    "quantity": 5
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(532, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 93,
            "item": "EquipmentShoes22",
            "smithing": 46,
            "materials": [
                {
                    "item": "EquipmentShoes5",
                    "quantity": 1
                },
                {
                    "item": "Bug6",
                    "quantity": 60000
                },
                {
                    "item": "VoidBar",
                    "quantity": 725
                },
                {
                    "item": "PureWater2",
                    "quantity": 4
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(533, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 94,
            "item": "EquipmentHats60",
            "smithing": 48,
            "materials": [
                {
                    "item": "EquipmentHats54",
                    "quantity": 1
                },
                {
                    "item": "Refinery4",
                    "quantity": 150
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(534, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 95,
            "item": "EquipmentHats59",
            "smithing": 48,
            "materials": [
                {
                    "item": "EquipmentHats54",
                    "quantity": 1
                },
                {
                    "item": "Refinery4",
                    "quantity": 150
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(535, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 96,
            "item": "EquipmentHats58",
            "smithing": 48,
            "materials": [
                {
                    "item": "EquipmentHats54",
                    "quantity": 1
                },
                {
                    "item": "Refinery4",
                    "quantity": 150
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(536, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 97,
            "item": "EquipmentShirts28",
            "smithing": 49,
            "materials": [
                {
                    "item": "EquipmentShirts27",
                    "quantity": 1
                },
                {
                    "item": "Refinery4",
                    "quantity": 250
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(537, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 98,
            "item": "EquipmentShirts30",
            "smithing": 49,
            "materials": [
                {
                    "item": "EquipmentShirts27",
                    "quantity": 1
                },
                {
                    "item": "Refinery4",
                    "quantity": 250
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(538, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 99,
            "item": "EquipmentShirts29",
            "smithing": 49,
            "materials": [
                {
                    "item": "EquipmentShirts27",
                    "quantity": 1
                },
                {
                    "item": "Refinery4",
                    "quantity": 250
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(539, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 100,
            "item": "EquipmentShoes24",
            "smithing": 53,
            "materials": [
                {
                    "item": "EquipmentShoes22",
                    "quantity": 1
                },
                {
                    "item": "GalaxyA2",
                    "quantity": 120000
                },
                {
                    "item": "LustreBar",
                    "quantity": 2000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(540, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 101,
            "item": "WorshipSkull6",
            "smithing": 54,
            "materials": [
                {
                    "item": "Soul4",
                    "quantity": 40000
                },
                {
                    "item": "WorshipSkull5",
                    "quantity": 1
                },
                {
                    "item": "Refinery4",
                    "quantity": 1000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(541, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 102,
            "item": "MaxCapBagS6",
            "smithing": 55,
            "materials": [
                {
                    "item": "Soul4",
                    "quantity": 90000
                },
                {
                    "item": "Refinery4",
                    "quantity": 1000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(542, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 103,
            "item": "EquipmentShoes28",
            "smithing": 56,
            "materials": [
                {
                    "item": "EquipmentShoes18",
                    "quantity": 1
                },
                {
                    "item": "EquipmentShoes24",
                    "quantity": 1
                },
                {
                    "item": "Fish1",
                    "quantity": 300000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(543, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 104,
            "item": "EquipmentShoes27",
            "smithing": 56,
            "materials": [
                {
                    "item": "EquipmentShoes17",
                    "quantity": 1
                },
                {
                    "item": "EquipmentShoes24",
                    "quantity": 1
                },
                {
                    "item": "OakTree",
                    "quantity": 300000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(544, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 105,
            "item": "EquipmentShoes26",
            "smithing": 56,
            "materials": [
                {
                    "item": "EquipmentShoes16",
                    "quantity": 1
                },
                {
                    "item": "EquipmentShoes24",
                    "quantity": 1
                },
                {
                    "item": "Copper",
                    "quantity": 300000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(545, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 106,
            "item": "EquipmentShoes29",
            "smithing": 56,
            "materials": [
                {
                    "item": "EquipmentShoes19",
                    "quantity": 1
                },
                {
                    "item": "EquipmentShoes24",
                    "quantity": 1
                },
                {
                    "item": "Bug1",
                    "quantity": 300000
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(546, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 107,
            "item": "Timecandy2",
            "smithing": 60,
            "materials": [
                {
                    "item": "Timecandy1",
                    "quantity": 2
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(547, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 108,
            "item": "Timecandy3",
            "smithing": 60,
            "materials": [
                {
                    "item": "Timecandy2",
                    "quantity": 2
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(548, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 109,
            "item": "Timecandy4",
            "smithing": 60,
            "materials": [
                {
                    "item": "Timecandy3",
                    "quantity": 3
                }
            ],
            "reaches": undefined
        }),
        new PackMuleCraftBase(549, <PackMuleCraftModel>{
            "list": "Up to Tab 4",
            "order": 110,
            "item": "Timecandy5",
            "smithing": 60,
            "materials": [
                {
                    "item": "Timecandy4",
                    "quantity": 2
                }
            ],
            "reaches": 10
        })    
]
}
