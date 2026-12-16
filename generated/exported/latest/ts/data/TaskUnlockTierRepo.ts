import { TaskUnlockTierModel } from '../model/taskUnlockTierModel';

export class TaskUnlockTierBase { constructor(public index: number, public data: TaskUnlockTierModel) { } }



export const initTaskUnlockTierRepo = () => {
    return [    
        new TaskUnlockTierBase(0, <TaskUnlockTierModel>{
            "set": 0,
            "tier": 1,
            "firstKind": "item",
            "first": "TestObj7",
            "secondKind": "item",
            "second": "EquipmentHats20",
            "firstItem": "TestObj7",
            "secondItem": "EquipmentHats20"
        }),
        new TaskUnlockTierBase(1, <TaskUnlockTierModel>{
            "set": 0,
            "tier": 2,
            "firstKind": "item",
            "first": "EquipmentBows3",
            "secondKind": "item",
            "second": "EquipmentHats3",
            "firstItem": "EquipmentBows3",
            "secondItem": "EquipmentHats3"
        }),
        new TaskUnlockTierBase(2, <TaskUnlockTierModel>{
            "set": 0,
            "tier": 3,
            "firstKind": "item",
            "first": "EquipmentWands2",
            "secondKind": "item",
            "second": "EquipmentHats16",
            "firstItem": "EquipmentWands2",
            "secondItem": "EquipmentHats16"
        }),
        new TaskUnlockTierBase(3, <TaskUnlockTierModel>{
            "set": 0,
            "tier": 4,
            "firstKind": "item",
            "first": "FoodMining1",
            "secondKind": "item",
            "second": "FoodChoppin1",
            "firstItem": "FoodMining1",
            "secondItem": "FoodChoppin1"
        }),
        new TaskUnlockTierBase(4, <TaskUnlockTierModel>{
            "set": 0,
            "tier": 5,
            "firstKind": "item",
            "first": "FishingRod2",
            "secondKind": "item",
            "second": "MaxCapBagFi1",
            "firstItem": "FishingRod2",
            "secondItem": "MaxCapBagFi1"
        }),
        new TaskUnlockTierBase(5, <TaskUnlockTierModel>{
            "set": 0,
            "tier": 6,
            "firstKind": "item",
            "first": "CatchingNet2",
            "secondKind": "item",
            "second": "MaxCapBagB1",
            "firstItem": "CatchingNet2",
            "secondItem": "MaxCapBagB1"
        }),
        new TaskUnlockTierBase(6, <TaskUnlockTierModel>{
            "set": 0,
            "tier": 7,
            "firstKind": "item",
            "first": "FishingRod3",
            "secondKind": "item",
            "second": "MaxCapBagFi2",
            "firstItem": "FishingRod3",
            "secondItem": "MaxCapBagFi2"
        }),
        new TaskUnlockTierBase(7, <TaskUnlockTierModel>{
            "set": 0,
            "tier": 8,
            "firstKind": "item",
            "first": "CatchingNet3",
            "secondKind": "item",
            "second": "MaxCapBagB2",
            "firstItem": "CatchingNet3",
            "secondItem": "MaxCapBagB2"
        }),
        new TaskUnlockTierBase(8, <TaskUnlockTierModel>{
            "set": 0,
            "tier": 9,
            "firstKind": "item",
            "first": "InvBag102",
            "secondKind": "gems",
            "second": 30,
            "firstItem": "InvBag102",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(9, <TaskUnlockTierModel>{
            "set": 0,
            "tier": 10,
            "firstKind": "item",
            "first": "EquipmentShirts20",
            "secondKind": "gems",
            "second": 20,
            "firstItem": "EquipmentShirts20",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(10, <TaskUnlockTierModel>{
            "set": 0,
            "tier": 11,
            "firstKind": "item",
            "first": "EquipmentPants18",
            "secondKind": "gems",
            "second": 20,
            "firstItem": "EquipmentPants18",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(11, <TaskUnlockTierModel>{
            "set": 0,
            "tier": 12,
            "firstKind": "item",
            "first": "EquipmentPendant10",
            "secondKind": "item",
            "second": "EquipmentRings3",
            "firstItem": "EquipmentPendant10",
            "secondItem": "EquipmentRings3"
        }),
        new TaskUnlockTierBase(12, <TaskUnlockTierModel>{
            "set": 0,
            "tier": 13,
            "firstKind": "item",
            "first": "OilBarrel5",
            "secondKind": "gems",
            "second": 20,
            "firstItem": "OilBarrel5",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(13, <TaskUnlockTierModel>{
            "set": 0,
            "tier": 14,
            "firstKind": "item",
            "first": "EquipmentShirts25",
            "secondKind": "item",
            "second": "EquipmentShirts24",
            "firstItem": "EquipmentShirts25",
            "secondItem": "EquipmentShirts24"
        }),
        new TaskUnlockTierBase(14, <TaskUnlockTierModel>{
            "set": 0,
            "tier": 15,
            "firstKind": "item",
            "first": "EquipmentShirts3",
            "secondKind": "gems",
            "second": 20,
            "firstItem": "EquipmentShirts3",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(15, <TaskUnlockTierModel>{
            "set": 0,
            "tier": 16,
            "firstKind": "gems",
            "first": 50,
            "secondKind": undefined,
            "second": undefined,
            "firstItem": undefined,
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(16, <TaskUnlockTierModel>{
            "set": 1,
            "tier": 1,
            "firstKind": "item",
            "first": "TestObj3",
            "secondKind": "gems",
            "second": 25,
            "firstItem": "TestObj3",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(17, <TaskUnlockTierModel>{
            "set": 1,
            "tier": 2,
            "firstKind": "item",
            "first": "EquipmentBows5",
            "secondKind": "gems",
            "second": 25,
            "firstItem": "EquipmentBows5",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(18, <TaskUnlockTierModel>{
            "set": 1,
            "tier": 3,
            "firstKind": "item",
            "first": "EquipmentWands5",
            "secondKind": "gems",
            "second": 25,
            "firstItem": "EquipmentWands5",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(19, <TaskUnlockTierModel>{
            "set": 1,
            "tier": 4,
            "firstKind": "item",
            "first": "Bullet",
            "secondKind": "item",
            "second": "BulletB",
            "firstItem": "Bullet",
            "secondItem": "BulletB"
        }),
        new TaskUnlockTierBase(20, <TaskUnlockTierModel>{
            "set": 1,
            "tier": 5,
            "firstKind": "item",
            "first": "EquipmentTools5",
            "secondKind": "item",
            "second": "MaxCapBag3",
            "firstItem": "EquipmentTools5",
            "secondItem": "MaxCapBag3"
        }),
        new TaskUnlockTierBase(21, <TaskUnlockTierModel>{
            "set": 1,
            "tier": 6,
            "firstKind": "item",
            "first": "EquipmentToolsHatchet2",
            "secondKind": "item",
            "second": "MaxCapBagT3",
            "firstItem": "EquipmentToolsHatchet2",
            "secondItem": "MaxCapBagT3"
        }),
        new TaskUnlockTierBase(22, <TaskUnlockTierModel>{
            "set": 1,
            "tier": 7,
            "firstKind": "item",
            "first": "FishingRod4",
            "secondKind": "item",
            "second": "MaxCapBagFi3",
            "firstItem": "FishingRod4",
            "secondItem": "MaxCapBagFi3"
        }),
        new TaskUnlockTierBase(23, <TaskUnlockTierModel>{
            "set": 1,
            "tier": 8,
            "firstKind": "item",
            "first": "CatchingNet4",
            "secondKind": "item",
            "second": "MaxCapBagB3",
            "firstItem": "CatchingNet4",
            "secondItem": "MaxCapBagB3"
        }),
        new TaskUnlockTierBase(24, <TaskUnlockTierModel>{
            "set": 1,
            "tier": 9,
            "firstKind": "item",
            "first": "EquipmentPunching3",
            "secondKind": "gems",
            "second": 25,
            "firstItem": "EquipmentPunching3",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(25, <TaskUnlockTierModel>{
            "set": 1,
            "tier": 10,
            "firstKind": "item",
            "first": "EquipmentSword1",
            "secondKind": "gems",
            "second": 25,
            "firstItem": "EquipmentSword1",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(26, <TaskUnlockTierModel>{
            "set": 1,
            "tier": 11,
            "firstKind": "item",
            "first": "EquipmentBows6",
            "secondKind": "gems",
            "second": 25,
            "firstItem": "EquipmentBows6",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(27, <TaskUnlockTierModel>{
            "set": 1,
            "tier": 12,
            "firstKind": "item",
            "first": "EquipmentWands6",
            "secondKind": "gems",
            "second": 25,
            "firstItem": "EquipmentWands6",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(28, <TaskUnlockTierModel>{
            "set": 1,
            "tier": 13,
            "firstKind": "item",
            "first": "InvBag103",
            "secondKind": "gems",
            "second": 25,
            "firstItem": "InvBag103",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(29, <TaskUnlockTierModel>{
            "set": 1,
            "tier": 14,
            "firstKind": "item",
            "first": "TestObj13",
            "secondKind": "item",
            "second": "EquipmentShirts5",
            "firstItem": "TestObj13",
            "secondItem": "EquipmentShirts5"
        }),
        new TaskUnlockTierBase(30, <TaskUnlockTierModel>{
            "set": 1,
            "tier": 15,
            "firstKind": "item",
            "first": "EquipmentHats41",
            "secondKind": "item",
            "second": "EquipmentShirts23",
            "firstItem": "EquipmentHats41",
            "secondItem": "EquipmentShirts23"
        }),
        new TaskUnlockTierBase(31, <TaskUnlockTierModel>{
            "set": 1,
            "tier": 16,
            "firstKind": "item",
            "first": "EquipmentHats26",
            "secondKind": "item",
            "second": "EquipmentShirts22",
            "firstItem": "EquipmentHats26",
            "secondItem": "EquipmentShirts22"
        }),
        new TaskUnlockTierBase(32, <TaskUnlockTierModel>{
            "set": 1,
            "tier": 17,
            "firstKind": "item",
            "first": "EquipmentShoes16",
            "secondKind": "gems",
            "second": 25,
            "firstItem": "EquipmentShoes16",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(33, <TaskUnlockTierModel>{
            "set": 1,
            "tier": 18,
            "firstKind": "item",
            "first": "EquipmentShoes18",
            "secondKind": "gems",
            "second": 25,
            "firstItem": "EquipmentShoes18",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(34, <TaskUnlockTierModel>{
            "set": 1,
            "tier": 19,
            "firstKind": "item",
            "first": "EquipmentShoes19",
            "secondKind": "gems",
            "second": 25,
            "firstItem": "EquipmentShoes19",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(35, <TaskUnlockTierModel>{
            "set": 1,
            "tier": 20,
            "firstKind": "item",
            "first": "EquipmentShoes17",
            "secondKind": "gems",
            "second": 25,
            "firstItem": "EquipmentShoes17",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(36, <TaskUnlockTierModel>{
            "set": 1,
            "tier": 21,
            "firstKind": "item",
            "first": "EquipmentTools6",
            "secondKind": "item",
            "second": "MaxCapBag4",
            "firstItem": "EquipmentTools6",
            "secondItem": "MaxCapBag4"
        }),
        new TaskUnlockTierBase(37, <TaskUnlockTierModel>{
            "set": 1,
            "tier": 22,
            "firstKind": "item",
            "first": "EquipmentToolsHatchet4",
            "secondKind": "item",
            "second": "MaxCapBagT4",
            "firstItem": "EquipmentToolsHatchet4",
            "secondItem": "MaxCapBagT4"
        }),
        new TaskUnlockTierBase(38, <TaskUnlockTierModel>{
            "set": 1,
            "tier": 23,
            "firstKind": "item",
            "first": "FishingRod5",
            "secondKind": "item",
            "second": "MaxCapBagFi4",
            "firstItem": "FishingRod5",
            "secondItem": "MaxCapBagFi4"
        }),
        new TaskUnlockTierBase(39, <TaskUnlockTierModel>{
            "set": 1,
            "tier": 24,
            "firstKind": "item",
            "first": "CatchingNet5",
            "secondKind": "item",
            "second": "MaxCapBagB4",
            "firstItem": "CatchingNet5",
            "secondItem": "MaxCapBagB4"
        }),
        new TaskUnlockTierBase(40, <TaskUnlockTierModel>{
            "set": 1,
            "tier": 25,
            "firstKind": "item",
            "first": "FoodFish1",
            "secondKind": "item",
            "second": "FoodCatch1",
            "firstItem": "FoodFish1",
            "secondItem": "FoodCatch1"
        }),
        new TaskUnlockTierBase(41, <TaskUnlockTierModel>{
            "set": 1,
            "tier": 26,
            "firstKind": "item",
            "first": "MaxCapBagF4",
            "secondKind": "item",
            "second": "MaxCapBagM5",
            "firstItem": "MaxCapBagF4",
            "secondItem": "MaxCapBagM5"
        }),
        new TaskUnlockTierBase(42, <TaskUnlockTierModel>{
            "set": 1,
            "tier": 27,
            "firstKind": "gems",
            "first": 70,
            "secondKind": undefined,
            "second": undefined,
            "firstItem": undefined,
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(43, <TaskUnlockTierModel>{
            "set": 1,
            "tier": 28,
            "firstKind": "gems",
            "first": 70,
            "secondKind": undefined,
            "second": undefined,
            "firstItem": undefined,
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(44, <TaskUnlockTierModel>{
            "set": 2,
            "tier": 1,
            "firstKind": "item",
            "first": "EquipmentSword2",
            "secondKind": "gems",
            "second": 30,
            "firstItem": "EquipmentSword2",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(45, <TaskUnlockTierModel>{
            "set": 2,
            "tier": 2,
            "firstKind": "item",
            "first": "EquipmentBows7",
            "secondKind": "gems",
            "second": 30,
            "firstItem": "EquipmentBows7",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(46, <TaskUnlockTierModel>{
            "set": 2,
            "tier": 3,
            "firstKind": "item",
            "first": "EquipmentWands3",
            "secondKind": "gems",
            "second": 30,
            "firstItem": "EquipmentWands3",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(47, <TaskUnlockTierModel>{
            "set": 2,
            "tier": 4,
            "firstKind": "item",
            "first": "FoodTrapping1",
            "secondKind": "item",
            "second": "FoodWorship1",
            "firstItem": "FoodTrapping1",
            "secondItem": "FoodWorship1"
        }),
        new TaskUnlockTierBase(48, <TaskUnlockTierModel>{
            "set": 2,
            "tier": 5,
            "firstKind": "item",
            "first": "EquipmentTools7",
            "secondKind": "item",
            "second": "MaxCapBag5",
            "firstItem": "EquipmentTools7",
            "secondItem": "MaxCapBag5"
        }),
        new TaskUnlockTierBase(49, <TaskUnlockTierModel>{
            "set": 2,
            "tier": 6,
            "firstKind": "item",
            "first": "EquipmentToolsHatchet5",
            "secondKind": "item",
            "second": "MaxCapBagT5",
            "firstItem": "EquipmentToolsHatchet5",
            "secondItem": "MaxCapBagT5"
        }),
        new TaskUnlockTierBase(50, <TaskUnlockTierModel>{
            "set": 2,
            "tier": 7,
            "firstKind": "item",
            "first": "FishingRod6",
            "secondKind": "item",
            "second": "MaxCapBagFi5",
            "firstItem": "FishingRod6",
            "secondItem": "MaxCapBagFi5"
        }),
        new TaskUnlockTierBase(51, <TaskUnlockTierModel>{
            "set": 2,
            "tier": 8,
            "firstKind": "item",
            "first": "CatchingNet6",
            "secondKind": "item",
            "second": "MaxCapBagB5",
            "firstItem": "CatchingNet6",
            "secondItem": "MaxCapBagB5"
        }),
        new TaskUnlockTierBase(52, <TaskUnlockTierModel>{
            "set": 2,
            "tier": 9,
            "firstKind": "item",
            "first": "TrapBoxSet4",
            "secondKind": "item",
            "second": "MaxCapBagTr4",
            "firstItem": "TrapBoxSet4",
            "secondItem": "MaxCapBagTr4"
        }),
        new TaskUnlockTierBase(53, <TaskUnlockTierModel>{
            "set": 2,
            "tier": 10,
            "firstKind": "item",
            "first": "WorshipSkull4",
            "secondKind": "item",
            "second": "MaxCapBagS4",
            "firstItem": "WorshipSkull4",
            "secondItem": "MaxCapBagS4"
        }),
        new TaskUnlockTierBase(54, <TaskUnlockTierModel>{
            "set": 2,
            "tier": 11,
            "firstKind": "item",
            "first": "TrapBoxSet5",
            "secondKind": "item",
            "second": "MaxCapBagTr5",
            "firstItem": "TrapBoxSet5",
            "secondItem": "MaxCapBagTr5"
        }),
        new TaskUnlockTierBase(55, <TaskUnlockTierModel>{
            "set": 2,
            "tier": 12,
            "firstKind": "item",
            "first": "WorshipSkull5",
            "secondKind": "item",
            "second": "MaxCapBagS5",
            "firstItem": "WorshipSkull5",
            "secondItem": "MaxCapBagS5"
        }),
        new TaskUnlockTierBase(56, <TaskUnlockTierModel>{
            "set": 2,
            "tier": 13,
            "firstKind": "item",
            "first": "EquipmentPunching5",
            "secondKind": "item",
            "second": "EquipmentPunching4",
            "firstItem": "EquipmentPunching5",
            "secondItem": "EquipmentPunching4"
        }),
        new TaskUnlockTierBase(57, <TaskUnlockTierModel>{
            "set": 2,
            "tier": 14,
            "firstKind": "item",
            "first": "EquipmentSword3",
            "secondKind": "gems",
            "second": 35,
            "firstItem": "EquipmentSword3",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(58, <TaskUnlockTierModel>{
            "set": 2,
            "tier": 15,
            "firstKind": "item",
            "first": "EquipmentBows8",
            "secondKind": "gems",
            "second": 35,
            "firstItem": "EquipmentBows8",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(59, <TaskUnlockTierModel>{
            "set": 2,
            "tier": 16,
            "firstKind": "item",
            "first": "EquipmentWands7",
            "secondKind": "gems",
            "second": 35,
            "firstItem": "EquipmentWands7",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(60, <TaskUnlockTierModel>{
            "set": 2,
            "tier": 17,
            "firstKind": "item",
            "first": "EquipmentHats61",
            "secondKind": "item",
            "second": "EquipmentShirts31",
            "firstItem": "EquipmentHats61",
            "secondItem": "EquipmentShirts31"
        }),
        new TaskUnlockTierBase(61, <TaskUnlockTierModel>{
            "set": 2,
            "tier": 18,
            "firstKind": "item",
            "first": "EquipmentHats58",
            "secondKind": "item",
            "second": "EquipmentShirts28",
            "firstItem": "EquipmentHats58",
            "secondItem": "EquipmentShirts28"
        }),
        new TaskUnlockTierBase(62, <TaskUnlockTierModel>{
            "set": 2,
            "tier": 19,
            "firstKind": "item",
            "first": "EquipmentHats59",
            "secondKind": "item",
            "second": "EquipmentShirts29",
            "firstItem": "EquipmentHats59",
            "secondItem": "EquipmentShirts29"
        }),
        new TaskUnlockTierBase(63, <TaskUnlockTierModel>{
            "set": 2,
            "tier": 20,
            "firstKind": "item",
            "first": "EquipmentHats60",
            "secondKind": "item",
            "second": "EquipmentShirts30",
            "firstItem": "EquipmentHats60",
            "secondItem": "EquipmentShirts30"
        }),
        new TaskUnlockTierBase(64, <TaskUnlockTierModel>{
            "set": 2,
            "tier": 21,
            "firstKind": "item",
            "first": "EquipmentTools11",
            "secondKind": "item",
            "second": "MaxCapBagMi6",
            "firstItem": "EquipmentTools11",
            "secondItem": "MaxCapBagMi6"
        }),
        new TaskUnlockTierBase(65, <TaskUnlockTierModel>{
            "set": 2,
            "tier": 22,
            "firstKind": "item",
            "first": "EquipmentToolsHatchet7",
            "secondKind": "item",
            "second": "MaxCapBagT6",
            "firstItem": "EquipmentToolsHatchet7",
            "secondItem": "MaxCapBagT6"
        }),
        new TaskUnlockTierBase(66, <TaskUnlockTierModel>{
            "set": 2,
            "tier": 23,
            "firstKind": "item",
            "first": "FishingRod7",
            "secondKind": "item",
            "second": "MaxCapBagFi6",
            "firstItem": "FishingRod7",
            "secondItem": "MaxCapBagFi6"
        }),
        new TaskUnlockTierBase(67, <TaskUnlockTierModel>{
            "set": 2,
            "tier": 24,
            "firstKind": "item",
            "first": "CatchingNet7",
            "secondKind": "item",
            "second": "MaxCapBagB6",
            "firstItem": "CatchingNet7",
            "secondItem": "MaxCapBagB6"
        }),
        new TaskUnlockTierBase(68, <TaskUnlockTierModel>{
            "set": 2,
            "tier": 25,
            "firstKind": "item",
            "first": "InvBag109",
            "secondKind": "gems",
            "second": 35,
            "firstItem": "InvBag109",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(69, <TaskUnlockTierModel>{
            "set": 2,
            "tier": 26,
            "firstKind": "item",
            "first": "MaxCapBagF6",
            "secondKind": "item",
            "second": "MaxCapBagM7",
            "firstItem": "MaxCapBagF6",
            "secondItem": "MaxCapBagM7"
        }),
        new TaskUnlockTierBase(70, <TaskUnlockTierModel>{
            "set": 2,
            "tier": 27,
            "firstKind": "gems",
            "first": 5,
            "secondKind": undefined,
            "second": undefined,
            "firstItem": undefined,
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(71, <TaskUnlockTierModel>{
            "set": 2,
            "tier": 28,
            "firstKind": "gems",
            "first": 5,
            "secondKind": undefined,
            "second": undefined,
            "firstItem": undefined,
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(72, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 1,
            "firstKind": "item",
            "first": "EquipmentPunching6",
            "secondKind": "gems",
            "second": 5,
            "firstItem": "EquipmentPunching6",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(73, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 2,
            "firstKind": "item",
            "first": "EquipmentSword4",
            "secondKind": "gems",
            "second": 5,
            "firstItem": "EquipmentSword4",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(74, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 3,
            "firstKind": "item",
            "first": "EquipmentBows9",
            "secondKind": "gems",
            "second": 5,
            "firstItem": "EquipmentBows9",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(75, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 4,
            "firstKind": "item",
            "first": "EquipmentWands8",
            "secondKind": "gems",
            "second": 5,
            "firstItem": "EquipmentWands8",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(76, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 5,
            "firstKind": "item",
            "first": "EquipmentTools8",
            "secondKind": "item",
            "second": "MaxCapBagMi7",
            "firstItem": "EquipmentTools8",
            "secondItem": "MaxCapBagMi7"
        }),
        new TaskUnlockTierBase(77, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 6,
            "firstKind": "item",
            "first": "EquipmentToolsHatchet6",
            "secondKind": "item",
            "second": "MaxCapBagT7",
            "firstItem": "EquipmentToolsHatchet6",
            "secondItem": "MaxCapBagT7"
        }),
        new TaskUnlockTierBase(78, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 7,
            "firstKind": "item",
            "first": "FishingRod8",
            "secondKind": "item",
            "second": "MaxCapBagFi7",
            "firstItem": "FishingRod8",
            "secondItem": "MaxCapBagFi7"
        }),
        new TaskUnlockTierBase(79, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 8,
            "firstKind": "item",
            "first": "CatchingNet8",
            "secondKind": "item",
            "second": "MaxCapBagB7",
            "firstItem": "CatchingNet8",
            "secondItem": "MaxCapBagB7"
        }),
        new TaskUnlockTierBase(80, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 9,
            "firstKind": "item",
            "first": "TrapBoxSet6",
            "secondKind": "item",
            "second": "MaxCapBagTr6",
            "firstItem": "TrapBoxSet6",
            "secondItem": "MaxCapBagTr6"
        }),
        new TaskUnlockTierBase(81, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 10,
            "firstKind": "item",
            "first": "WorshipSkull6",
            "secondKind": "item",
            "second": "MaxCapBagS6",
            "firstItem": "WorshipSkull6",
            "secondItem": "MaxCapBagS6"
        }),
        new TaskUnlockTierBase(82, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 11,
            "firstKind": "item",
            "first": "TrapBoxSet7",
            "secondKind": "item",
            "second": "MaxCapBagTr7",
            "firstItem": "TrapBoxSet7",
            "secondItem": "MaxCapBagTr7"
        }),
        new TaskUnlockTierBase(83, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 12,
            "firstKind": "item",
            "first": "WorshipSkull7",
            "secondKind": "item",
            "second": "MaxCapBagS7",
            "firstItem": "WorshipSkull7",
            "secondItem": "MaxCapBagS7"
        }),
        new TaskUnlockTierBase(84, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 13,
            "firstKind": "item",
            "first": "EquipmentShoes26",
            "secondKind": "gems",
            "second": 5,
            "firstItem": "EquipmentShoes26",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(85, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 14,
            "firstKind": "item",
            "first": "EquipmentShoes27",
            "secondKind": "gems",
            "second": 5,
            "firstItem": "EquipmentShoes27",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(86, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 15,
            "firstKind": "item",
            "first": "EquipmentShoes28",
            "secondKind": "gems",
            "second": 5,
            "firstItem": "EquipmentShoes28",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(87, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 16,
            "firstKind": "item",
            "first": "EquipmentShoes29",
            "secondKind": "gems",
            "second": 5,
            "firstItem": "EquipmentShoes29",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(88, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 17,
            "firstKind": "item",
            "first": "EquipmentHats71",
            "secondKind": "gems",
            "second": 5,
            "firstItem": "EquipmentHats71",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(89, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 18,
            "firstKind": "item",
            "first": "EquipmentShirts33",
            "secondKind": "gems",
            "second": 5,
            "firstItem": "EquipmentShirts33",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(90, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 19,
            "firstKind": "item",
            "first": "EquipmentPants25",
            "secondKind": "gems",
            "second": 5,
            "firstItem": "EquipmentPants25",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(91, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 20,
            "firstKind": "item",
            "first": "EquipmentShoes25",
            "secondKind": "gems",
            "second": 5,
            "firstItem": "EquipmentShoes25",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(92, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 21,
            "firstKind": "item",
            "first": "EquipmentPunching7",
            "secondKind": "gems",
            "second": 5,
            "firstItem": "EquipmentPunching7",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(93, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 22,
            "firstKind": "item",
            "first": "EquipmentSword5",
            "secondKind": "gems",
            "second": 5,
            "firstItem": "EquipmentSword5",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(94, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 23,
            "firstKind": "item",
            "first": "EquipmentBows10",
            "secondKind": "gems",
            "second": 5,
            "firstItem": "EquipmentBows10",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(95, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 24,
            "firstKind": "item",
            "first": "EquipmentWands9",
            "secondKind": "gems",
            "second": 5,
            "firstItem": "EquipmentWands9",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(96, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 25,
            "firstKind": "item",
            "first": "EquipmentTools12",
            "secondKind": "item",
            "second": "MaxCapBagMi8",
            "firstItem": "EquipmentTools12",
            "secondItem": "MaxCapBagMi8"
        }),
        new TaskUnlockTierBase(97, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 26,
            "firstKind": "item",
            "first": "EquipmentToolsHatchet8",
            "secondKind": "item",
            "second": "MaxCapBagT8",
            "firstItem": "EquipmentToolsHatchet8",
            "secondItem": "MaxCapBagT8"
        }),
        new TaskUnlockTierBase(98, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 27,
            "firstKind": "item",
            "first": "FishingRod9",
            "secondKind": "item",
            "second": "MaxCapBagFi8",
            "firstItem": "FishingRod9",
            "secondItem": "MaxCapBagFi8"
        }),
        new TaskUnlockTierBase(99, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 28,
            "firstKind": "item",
            "first": "CatchingNet9",
            "secondKind": "item",
            "second": "MaxCapBagB8",
            "firstItem": "CatchingNet9",
            "secondItem": "MaxCapBagB8"
        }),
        new TaskUnlockTierBase(100, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 29,
            "firstKind": "item",
            "first": "EquipmentShoes31",
            "secondKind": "gems",
            "second": 5,
            "firstItem": "EquipmentShoes31",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(101, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 30,
            "firstKind": "item",
            "first": "EquipmentShoes33",
            "secondKind": "gems",
            "second": 5,
            "firstItem": "EquipmentShoes33",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(102, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 31,
            "firstKind": "item",
            "first": "MaxCapBagF8",
            "secondKind": "item",
            "second": "MaxCapBagM9",
            "firstItem": "MaxCapBagF8",
            "secondItem": "MaxCapBagM9"
        }),
        new TaskUnlockTierBase(103, <TaskUnlockTierModel>{
            "set": 3,
            "tier": 32,
            "firstKind": "item",
            "first": "InvBag111",
            "secondKind": "gems",
            "second": 5,
            "firstItem": "InvBag111",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(104, <TaskUnlockTierModel>{
            "set": 4,
            "tier": 1,
            "firstKind": "item",
            "first": "Timecandy2",
            "secondKind": undefined,
            "second": undefined,
            "firstItem": "Timecandy2",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(105, <TaskUnlockTierModel>{
            "set": 4,
            "tier": 2,
            "firstKind": "item",
            "first": "Timecandy3",
            "secondKind": undefined,
            "second": undefined,
            "firstItem": "Timecandy3",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(106, <TaskUnlockTierModel>{
            "set": 4,
            "tier": 3,
            "firstKind": "item",
            "first": "Timecandy4",
            "secondKind": undefined,
            "second": undefined,
            "firstItem": "Timecandy4",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(107, <TaskUnlockTierModel>{
            "set": 4,
            "tier": 4,
            "firstKind": "item",
            "first": "Timecandy5",
            "secondKind": undefined,
            "second": undefined,
            "firstItem": "Timecandy5",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(108, <TaskUnlockTierModel>{
            "set": 4,
            "tier": 5,
            "firstKind": "gems",
            "first": 10,
            "secondKind": undefined,
            "second": undefined,
            "firstItem": undefined,
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(109, <TaskUnlockTierModel>{
            "set": 4,
            "tier": 6,
            "firstKind": "gems",
            "first": 15,
            "secondKind": undefined,
            "second": undefined,
            "firstItem": undefined,
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(110, <TaskUnlockTierModel>{
            "set": 4,
            "tier": 7,
            "firstKind": "gems",
            "first": 20,
            "secondKind": undefined,
            "second": undefined,
            "firstItem": undefined,
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(111, <TaskUnlockTierModel>{
            "set": 4,
            "tier": 8,
            "firstKind": "gems",
            "first": 25,
            "secondKind": undefined,
            "second": undefined,
            "firstItem": undefined,
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(112, <TaskUnlockTierModel>{
            "set": 5,
            "tier": 1,
            "firstKind": "item",
            "first": "EquipmentPendant35",
            "secondKind": undefined,
            "second": undefined,
            "firstItem": "EquipmentPendant35",
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(113, <TaskUnlockTierModel>{
            "set": 5,
            "tier": 2,
            "firstKind": "gems",
            "first": 5,
            "secondKind": undefined,
            "second": undefined,
            "firstItem": undefined,
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(114, <TaskUnlockTierModel>{
            "set": 5,
            "tier": 3,
            "firstKind": "gems",
            "first": 10,
            "secondKind": undefined,
            "second": undefined,
            "firstItem": undefined,
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(115, <TaskUnlockTierModel>{
            "set": 5,
            "tier": 4,
            "firstKind": "gems",
            "first": 15,
            "secondKind": undefined,
            "second": undefined,
            "firstItem": undefined,
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(116, <TaskUnlockTierModel>{
            "set": 5,
            "tier": 5,
            "firstKind": "gems",
            "first": 20,
            "secondKind": undefined,
            "second": undefined,
            "firstItem": undefined,
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(117, <TaskUnlockTierModel>{
            "set": 5,
            "tier": 6,
            "firstKind": "gems",
            "first": 25,
            "secondKind": undefined,
            "second": undefined,
            "firstItem": undefined,
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(118, <TaskUnlockTierModel>{
            "set": 5,
            "tier": 7,
            "firstKind": "gems",
            "first": 30,
            "secondKind": undefined,
            "second": undefined,
            "firstItem": undefined,
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(119, <TaskUnlockTierModel>{
            "set": 5,
            "tier": 8,
            "firstKind": "gems",
            "first": 35,
            "secondKind": undefined,
            "second": undefined,
            "firstItem": undefined,
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(120, <TaskUnlockTierModel>{
            "set": 6,
            "tier": 1,
            "firstKind": "gems",
            "first": 5,
            "secondKind": undefined,
            "second": undefined,
            "firstItem": undefined,
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(121, <TaskUnlockTierModel>{
            "set": 6,
            "tier": 2,
            "firstKind": "gems",
            "first": 5,
            "secondKind": undefined,
            "second": undefined,
            "firstItem": undefined,
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(122, <TaskUnlockTierModel>{
            "set": 6,
            "tier": 3,
            "firstKind": "gems",
            "first": 5,
            "secondKind": undefined,
            "second": undefined,
            "firstItem": undefined,
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(123, <TaskUnlockTierModel>{
            "set": 6,
            "tier": 4,
            "firstKind": "gems",
            "first": 5,
            "secondKind": undefined,
            "second": undefined,
            "firstItem": undefined,
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(124, <TaskUnlockTierModel>{
            "set": 6,
            "tier": 5,
            "firstKind": "gems",
            "first": 5,
            "secondKind": undefined,
            "second": undefined,
            "firstItem": undefined,
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(125, <TaskUnlockTierModel>{
            "set": 6,
            "tier": 6,
            "firstKind": "gems",
            "first": 5,
            "secondKind": undefined,
            "second": undefined,
            "firstItem": undefined,
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(126, <TaskUnlockTierModel>{
            "set": 6,
            "tier": 7,
            "firstKind": "gems",
            "first": 5,
            "secondKind": undefined,
            "second": undefined,
            "firstItem": undefined,
            "secondItem": undefined
        }),
        new TaskUnlockTierBase(127, <TaskUnlockTierModel>{
            "set": 6,
            "tier": 8,
            "firstKind": "gems",
            "first": 5,
            "secondKind": undefined,
            "second": undefined,
            "firstItem": undefined,
            "secondItem": undefined
        })    
]
}
