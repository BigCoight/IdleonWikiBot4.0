import { TaskUnlockModel } from '../model/taskUnlockModel';
import { TaskUnlocksModel } from '../model/taskUnlocksModel';

export class TaskUnlocksBase { constructor(public index: number, public data: TaskUnlocksModel) { } }



export const initTaskUnlocksRepo = () => {
    return [    
        new TaskUnlocksBase(0, <TaskUnlocksModel>{
            "world": 0,
            "tiers": [
                [
                    {
                        "item": "TestObj7",
                        "tab": 0,
                        "recipe": 24
                    },
                    {
                        "item": "EquipmentHats20",
                        "tab": 0,
                        "recipe": 20
                    }
                ],
                [
                    {
                        "item": "EquipmentBows3",
                        "tab": 0,
                        "recipe": 25
                    },
                    {
                        "item": "EquipmentHats3",
                        "tab": 0,
                        "recipe": 21
                    }
                ],
                [
                    {
                        "item": "EquipmentWands2",
                        "tab": 0,
                        "recipe": 26
                    },
                    {
                        "item": "EquipmentHats16",
                        "tab": 0,
                        "recipe": 22
                    }
                ],
                [
                    {
                        "item": "FoodMining1",
                        "tab": 0,
                        "recipe": 41
                    },
                    {
                        "item": "FoodChoppin1",
                        "tab": 0,
                        "recipe": 42
                    }
                ],
                [
                    {
                        "item": "FishingRod2",
                        "tab": 0,
                        "recipe": 72
                    },
                    {
                        "item": "MaxCapBagFi1",
                        "tab": 0,
                        "recipe": 73
                    }
                ],
                [
                    {
                        "item": "CatchingNet2",
                        "tab": 0,
                        "recipe": 74
                    },
                    {
                        "item": "MaxCapBagB1",
                        "tab": 0,
                        "recipe": 75
                    }
                ],
                [
                    {
                        "item": "FishingRod3",
                        "tab": 0,
                        "recipe": 76
                    },
                    {
                        "item": "MaxCapBagFi2",
                        "tab": 0,
                        "recipe": 77
                    }
                ],
                [
                    {
                        "item": "CatchingNet3",
                        "tab": 0,
                        "recipe": 78
                    },
                    {
                        "item": "MaxCapBagB2",
                        "tab": 0,
                        "recipe": 79
                    }
                ],
                [
                    {
                        "item": "InvBag102",
                        "tab": 0,
                        "recipe": 52
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 30,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentShirts20",
                        "tab": 0,
                        "recipe": 45
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 20,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentPants18",
                        "tab": 0,
                        "recipe": 49
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 20,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentPendant10",
                        "tab": 0,
                        "recipe": 37
                    },
                    {
                        "item": "EquipmentRings3",
                        "tab": 0,
                        "recipe": 39
                    }
                ],
                [
                    {
                        "item": "OilBarrel5",
                        "tab": 0,
                        "recipe": 46
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 20,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentShirts25",
                        "tab": 0,
                        "recipe": 53
                    },
                    {
                        "item": "EquipmentShirts24",
                        "tab": 0,
                        "recipe": 54
                    }
                ],
                [
                    {
                        "item": "EquipmentShirts3",
                        "tab": 0,
                        "recipe": 55
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 20,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "PremiumGem",
                        "tab": 50,
                        "recipe": 0
                    }
                ]
            ]
        }),
        new TaskUnlocksBase(1, <TaskUnlocksModel>{
            "world": 1,
            "tiers": [
                [
                    {
                        "item": "TestObj3",
                        "tab": 1,
                        "recipe": 5
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 25,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentBows5",
                        "tab": 1,
                        "recipe": 6
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 25,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentWands5",
                        "tab": 1,
                        "recipe": 7
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 25,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "Bullet",
                        "tab": 1,
                        "recipe": 42
                    },
                    {
                        "item": "BulletB",
                        "tab": 1,
                        "recipe": 43
                    }
                ],
                [
                    {
                        "item": "EquipmentTools5",
                        "tab": 1,
                        "recipe": 8
                    },
                    {
                        "item": "MaxCapBag3",
                        "tab": 1,
                        "recipe": 9
                    }
                ],
                [
                    {
                        "item": "EquipmentToolsHatchet2",
                        "tab": 1,
                        "recipe": 10
                    },
                    {
                        "item": "MaxCapBagT3",
                        "tab": 1,
                        "recipe": 11
                    }
                ],
                [
                    {
                        "item": "FishingRod4",
                        "tab": 1,
                        "recipe": 12
                    },
                    {
                        "item": "MaxCapBagFi3",
                        "tab": 1,
                        "recipe": 13
                    }
                ],
                [
                    {
                        "item": "CatchingNet4",
                        "tab": 1,
                        "recipe": 14
                    },
                    {
                        "item": "MaxCapBagB3",
                        "tab": 1,
                        "recipe": 15
                    }
                ],
                [
                    {
                        "item": "EquipmentPunching3",
                        "tab": 1,
                        "recipe": 4
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 25,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentSword1",
                        "tab": 1,
                        "recipe": 25
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 25,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentBows6",
                        "tab": 1,
                        "recipe": 26
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 25,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentWands6",
                        "tab": 1,
                        "recipe": 27
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 25,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "InvBag103",
                        "tab": 1,
                        "recipe": 59
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 25,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "TestObj13",
                        "tab": 1,
                        "recipe": 45
                    },
                    {
                        "item": "EquipmentShirts5",
                        "tab": 1,
                        "recipe": 49
                    }
                ],
                [
                    {
                        "item": "EquipmentHats41",
                        "tab": 1,
                        "recipe": 46
                    },
                    {
                        "item": "EquipmentShirts23",
                        "tab": 1,
                        "recipe": 50
                    }
                ],
                [
                    {
                        "item": "EquipmentHats26",
                        "tab": 1,
                        "recipe": 47
                    },
                    {
                        "item": "EquipmentShirts22",
                        "tab": 1,
                        "recipe": 51
                    }
                ],
                [
                    {
                        "item": "EquipmentShoes16",
                        "tab": 1,
                        "recipe": 52
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 25,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentShoes18",
                        "tab": 1,
                        "recipe": 53
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 25,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentShoes19",
                        "tab": 1,
                        "recipe": 54
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 25,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentShoes17",
                        "tab": 1,
                        "recipe": 55
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 25,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentTools6",
                        "tab": 1,
                        "recipe": 28
                    },
                    {
                        "item": "MaxCapBag4",
                        "tab": 1,
                        "recipe": 29
                    }
                ],
                [
                    {
                        "item": "EquipmentToolsHatchet4",
                        "tab": 1,
                        "recipe": 30
                    },
                    {
                        "item": "MaxCapBagT4",
                        "tab": 1,
                        "recipe": 31
                    }
                ],
                [
                    {
                        "item": "FishingRod5",
                        "tab": 1,
                        "recipe": 32
                    },
                    {
                        "item": "MaxCapBagFi4",
                        "tab": 1,
                        "recipe": 33
                    }
                ],
                [
                    {
                        "item": "CatchingNet5",
                        "tab": 1,
                        "recipe": 34
                    },
                    {
                        "item": "MaxCapBagB4",
                        "tab": 1,
                        "recipe": 35
                    }
                ],
                [
                    {
                        "item": "FoodFish1",
                        "tab": 1,
                        "recipe": 56
                    },
                    {
                        "item": "FoodCatch1",
                        "tab": 1,
                        "recipe": 57
                    }
                ],
                [
                    {
                        "item": "MaxCapBagF4",
                        "tab": 1,
                        "recipe": 36
                    },
                    {
                        "item": "MaxCapBagM5",
                        "tab": 1,
                        "recipe": 37
                    }
                ],
                [
                    {
                        "item": "PremiumGem",
                        "tab": 70,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "PremiumGem",
                        "tab": 70,
                        "recipe": 0
                    }
                ]
            ]
        }),
        new TaskUnlocksBase(2, <TaskUnlocksModel>{
            "world": 2,
            "tiers": [
                [
                    {
                        "item": "EquipmentSword2",
                        "tab": 2,
                        "recipe": 5
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 30,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentBows7",
                        "tab": 2,
                        "recipe": 6
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 30,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentWands3",
                        "tab": 2,
                        "recipe": 7
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 30,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "FoodTrapping1",
                        "tab": 2,
                        "recipe": 56
                    },
                    {
                        "item": "FoodWorship1",
                        "tab": 2,
                        "recipe": 57
                    }
                ],
                [
                    {
                        "item": "EquipmentTools7",
                        "tab": 2,
                        "recipe": 8
                    },
                    {
                        "item": "MaxCapBag5",
                        "tab": 2,
                        "recipe": 9
                    }
                ],
                [
                    {
                        "item": "EquipmentToolsHatchet5",
                        "tab": 2,
                        "recipe": 10
                    },
                    {
                        "item": "MaxCapBagT5",
                        "tab": 2,
                        "recipe": 11
                    }
                ],
                [
                    {
                        "item": "FishingRod6",
                        "tab": 2,
                        "recipe": 12
                    },
                    {
                        "item": "MaxCapBagFi5",
                        "tab": 2,
                        "recipe": 13
                    }
                ],
                [
                    {
                        "item": "CatchingNet6",
                        "tab": 2,
                        "recipe": 14
                    },
                    {
                        "item": "MaxCapBagB5",
                        "tab": 2,
                        "recipe": 15
                    }
                ],
                [
                    {
                        "item": "TrapBoxSet4",
                        "tab": 2,
                        "recipe": 16
                    },
                    {
                        "item": "MaxCapBagTr4",
                        "tab": 2,
                        "recipe": 17
                    }
                ],
                [
                    {
                        "item": "WorshipSkull4",
                        "tab": 2,
                        "recipe": 18
                    },
                    {
                        "item": "MaxCapBagS4",
                        "tab": 2,
                        "recipe": 19
                    }
                ],
                [
                    {
                        "item": "TrapBoxSet5",
                        "tab": 2,
                        "recipe": 40
                    },
                    {
                        "item": "MaxCapBagTr5",
                        "tab": 2,
                        "recipe": 41
                    }
                ],
                [
                    {
                        "item": "WorshipSkull5",
                        "tab": 2,
                        "recipe": 42
                    },
                    {
                        "item": "MaxCapBagS5",
                        "tab": 2,
                        "recipe": 43
                    }
                ],
                [
                    {
                        "item": "EquipmentPunching5",
                        "tab": 2,
                        "recipe": 28
                    },
                    {
                        "item": "EquipmentPunching4",
                        "tab": 2,
                        "recipe": 4
                    }
                ],
                [
                    {
                        "item": "EquipmentSword3",
                        "tab": 2,
                        "recipe": 29
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 35,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentBows8",
                        "tab": 2,
                        "recipe": 30
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 35,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentWands7",
                        "tab": 2,
                        "recipe": 31
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 35,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentHats61",
                        "tab": 2,
                        "recipe": 48
                    },
                    {
                        "item": "EquipmentShirts31",
                        "tab": 2,
                        "recipe": 52
                    }
                ],
                [
                    {
                        "item": "EquipmentHats58",
                        "tab": 2,
                        "recipe": 49
                    },
                    {
                        "item": "EquipmentShirts28",
                        "tab": 2,
                        "recipe": 53
                    }
                ],
                [
                    {
                        "item": "EquipmentHats59",
                        "tab": 2,
                        "recipe": 50
                    },
                    {
                        "item": "EquipmentShirts29",
                        "tab": 2,
                        "recipe": 54
                    }
                ],
                [
                    {
                        "item": "EquipmentHats60",
                        "tab": 2,
                        "recipe": 51
                    },
                    {
                        "item": "EquipmentShirts30",
                        "tab": 2,
                        "recipe": 55
                    }
                ],
                [
                    {
                        "item": "EquipmentTools11",
                        "tab": 2,
                        "recipe": 32
                    },
                    {
                        "item": "MaxCapBagMi6",
                        "tab": 2,
                        "recipe": 33
                    }
                ],
                [
                    {
                        "item": "EquipmentToolsHatchet7",
                        "tab": 2,
                        "recipe": 34
                    },
                    {
                        "item": "MaxCapBagT6",
                        "tab": 2,
                        "recipe": 35
                    }
                ],
                [
                    {
                        "item": "FishingRod7",
                        "tab": 2,
                        "recipe": 36
                    },
                    {
                        "item": "MaxCapBagFi6",
                        "tab": 2,
                        "recipe": 37
                    }
                ],
                [
                    {
                        "item": "CatchingNet7",
                        "tab": 2,
                        "recipe": 38
                    },
                    {
                        "item": "MaxCapBagB6",
                        "tab": 2,
                        "recipe": 39
                    }
                ],
                [
                    {
                        "item": "InvBag109",
                        "tab": 2,
                        "recipe": 58
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 35,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "MaxCapBagF6",
                        "tab": 2,
                        "recipe": 44
                    },
                    {
                        "item": "MaxCapBagM7",
                        "tab": 2,
                        "recipe": 45
                    }
                ],
                [
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ]
            ]
        }),
        new TaskUnlocksBase(3, <TaskUnlocksModel>{
            "world": 3,
            "tiers": [
                [
                    {
                        "item": "EquipmentPunching6",
                        "tab": 3,
                        "recipe": 4
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentSword4",
                        "tab": 3,
                        "recipe": 5
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentBows9",
                        "tab": 3,
                        "recipe": 6
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentWands8",
                        "tab": 3,
                        "recipe": 7
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentTools8",
                        "tab": 3,
                        "recipe": 8
                    },
                    {
                        "item": "MaxCapBagMi7",
                        "tab": 3,
                        "recipe": 9
                    }
                ],
                [
                    {
                        "item": "EquipmentToolsHatchet6",
                        "tab": 3,
                        "recipe": 10
                    },
                    {
                        "item": "MaxCapBagT7",
                        "tab": 3,
                        "recipe": 11
                    }
                ],
                [
                    {
                        "item": "FishingRod8",
                        "tab": 3,
                        "recipe": 12
                    },
                    {
                        "item": "MaxCapBagFi7",
                        "tab": 3,
                        "recipe": 13
                    }
                ],
                [
                    {
                        "item": "CatchingNet8",
                        "tab": 3,
                        "recipe": 14
                    },
                    {
                        "item": "MaxCapBagB7",
                        "tab": 3,
                        "recipe": 15
                    }
                ],
                [
                    {
                        "item": "TrapBoxSet6",
                        "tab": 3,
                        "recipe": 16
                    },
                    {
                        "item": "MaxCapBagTr6",
                        "tab": 3,
                        "recipe": 17
                    }
                ],
                [
                    {
                        "item": "WorshipSkull6",
                        "tab": 3,
                        "recipe": 18
                    },
                    {
                        "item": "MaxCapBagS6",
                        "tab": 3,
                        "recipe": 19
                    }
                ],
                [
                    {
                        "item": "TrapBoxSet7",
                        "tab": 3,
                        "recipe": 44
                    },
                    {
                        "item": "MaxCapBagTr7",
                        "tab": 3,
                        "recipe": 45
                    }
                ],
                [
                    {
                        "item": "WorshipSkull7",
                        "tab": 3,
                        "recipe": 46
                    },
                    {
                        "item": "MaxCapBagS7",
                        "tab": 3,
                        "recipe": 47
                    }
                ],
                [
                    {
                        "item": "EquipmentShoes26",
                        "tab": 3,
                        "recipe": 20
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentShoes27",
                        "tab": 3,
                        "recipe": 21
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentShoes28",
                        "tab": 3,
                        "recipe": 22
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentShoes29",
                        "tab": 3,
                        "recipe": 23
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentHats71",
                        "tab": 3,
                        "recipe": 28
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentShirts33",
                        "tab": 3,
                        "recipe": 29
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentPants25",
                        "tab": 3,
                        "recipe": 30
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentShoes25",
                        "tab": 3,
                        "recipe": 31
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentPunching7",
                        "tab": 3,
                        "recipe": 32
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentSword5",
                        "tab": 3,
                        "recipe": 33
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentBows10",
                        "tab": 3,
                        "recipe": 34
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentWands9",
                        "tab": 3,
                        "recipe": 35
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentTools12",
                        "tab": 3,
                        "recipe": 36
                    },
                    {
                        "item": "MaxCapBagMi8",
                        "tab": 3,
                        "recipe": 37
                    }
                ],
                [
                    {
                        "item": "EquipmentToolsHatchet8",
                        "tab": 3,
                        "recipe": 38
                    },
                    {
                        "item": "MaxCapBagT8",
                        "tab": 3,
                        "recipe": 39
                    }
                ],
                [
                    {
                        "item": "FishingRod9",
                        "tab": 3,
                        "recipe": 40
                    },
                    {
                        "item": "MaxCapBagFi8",
                        "tab": 3,
                        "recipe": 41
                    }
                ],
                [
                    {
                        "item": "CatchingNet9",
                        "tab": 3,
                        "recipe": 42
                    },
                    {
                        "item": "MaxCapBagB8",
                        "tab": 3,
                        "recipe": 43
                    }
                ],
                [
                    {
                        "item": "EquipmentShoes31",
                        "tab": 3,
                        "recipe": 24
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "EquipmentShoes33",
                        "tab": 3,
                        "recipe": 25
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "MaxCapBagF8",
                        "tab": 3,
                        "recipe": 48
                    },
                    {
                        "item": "MaxCapBagM9",
                        "tab": 3,
                        "recipe": 49
                    }
                ],
                [
                    {
                        "item": "InvBag111",
                        "tab": 3,
                        "recipe": 52
                    },
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ]
            ]
        }),
        new TaskUnlocksBase(4, <TaskUnlocksModel>{
            "world": 4,
            "tiers": [
                [
                    {
                        "item": "Timecandy2",
                        "tab": 3,
                        "recipe": 56
                    }
                ],
                [
                    {
                        "item": "Timecandy3",
                        "tab": 3,
                        "recipe": 57
                    }
                ],
                [
                    {
                        "item": "Timecandy4",
                        "tab": 3,
                        "recipe": 58
                    }
                ],
                [
                    {
                        "item": "Timecandy5",
                        "tab": 3,
                        "recipe": 59
                    }
                ],
                [
                    {
                        "item": "PremiumGem",
                        "tab": 10,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "PremiumGem",
                        "tab": 15,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "PremiumGem",
                        "tab": 20,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "PremiumGem",
                        "tab": 25,
                        "recipe": 0
                    }
                ]
            ]
        }),
        new TaskUnlocksBase(5, <TaskUnlocksModel>{
            "world": 5,
            "tiers": [
                [
                    {
                        "item": "EquipmentPendant35",
                        "tab": 5,
                        "recipe": 23
                    }
                ],
                [
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "PremiumGem",
                        "tab": 10,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "PremiumGem",
                        "tab": 15,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "PremiumGem",
                        "tab": 20,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "PremiumGem",
                        "tab": 25,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "PremiumGem",
                        "tab": 30,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "PremiumGem",
                        "tab": 35,
                        "recipe": 0
                    }
                ]
            ]
        }),
        new TaskUnlocksBase(6, <TaskUnlocksModel>{
            "world": 6,
            "tiers": [
                [
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ],
                [
                    {
                        "item": "PremiumGem",
                        "tab": 5,
                        "recipe": 0
                    }
                ]
            ]
        })    
]
}
