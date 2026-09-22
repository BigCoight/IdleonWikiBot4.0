import { GameText } from '../model/gameText';
import { ItemSetModel } from '../model/itemSetModel';

export class ItemSetBase { constructor(public index: number, public data: ItemSetModel) { } }



export const initItemSetRepo = () => {
    return [    
        new ItemSetBase(0, <ItemSetModel>{
            "key": "Copper:EquipmentHats17",
            "item": "EquipmentHats17",
            "setName": "Copper",
            "slot": "Armour",
            "members": 9,
            "bonus": 60,
            "effect": new GameText("+{% Mining and Chopping Efficiency"),
            "displayName": undefined
        }),
        new ItemSetBase(1, <ItemSetModel>{
            "key": "Copper:EquipmentShirts11",
            "item": "EquipmentShirts11",
            "setName": "Copper",
            "slot": "Armour",
            "members": 9,
            "bonus": 60,
            "effect": new GameText("+{% Mining and Chopping Efficiency"),
            "displayName": undefined
        }),
        new ItemSetBase(2, <ItemSetModel>{
            "key": "Copper:EquipmentPants2",
            "item": "EquipmentPants2",
            "setName": "Copper",
            "slot": "Armour",
            "members": 9,
            "bonus": 60,
            "effect": new GameText("+{% Mining and Chopping Efficiency"),
            "displayName": undefined
        }),
        new ItemSetBase(3, <ItemSetModel>{
            "key": "Copper:EquipmentTools2",
            "item": "EquipmentTools2",
            "setName": "Copper",
            "slot": "Tool",
            "members": 9,
            "bonus": 60,
            "effect": new GameText("+{% Mining and Chopping Efficiency"),
            "displayName": undefined
        }),
        new ItemSetBase(4, <ItemSetModel>{
            "key": "Copper:EquipmentToolsHatchet3",
            "item": "EquipmentToolsHatchet3",
            "setName": "Copper",
            "slot": "Tool",
            "members": 9,
            "bonus": 60,
            "effect": new GameText("+{% Mining and Chopping Efficiency"),
            "displayName": undefined
        }),
        new ItemSetBase(5, <ItemSetModel>{
            "key": "Copper:FishingRod2",
            "item": "FishingRod2",
            "setName": "Copper",
            "slot": "Tool",
            "members": 9,
            "bonus": 60,
            "effect": new GameText("+{% Mining and Chopping Efficiency"),
            "displayName": undefined
        }),
        new ItemSetBase(6, <ItemSetModel>{
            "key": "Copper:CatchingNet2",
            "item": "CatchingNet2",
            "setName": "Copper",
            "slot": "Tool",
            "members": 9,
            "bonus": 60,
            "effect": new GameText("+{% Mining and Chopping Efficiency"),
            "displayName": undefined
        }),
        new ItemSetBase(7, <ItemSetModel>{
            "key": "Copper:TrapBoxSet2",
            "item": "TrapBoxSet2",
            "setName": "Copper",
            "slot": "Tool",
            "members": 9,
            "bonus": 60,
            "effect": new GameText("+{% Mining and Chopping Efficiency"),
            "displayName": undefined
        }),
        new ItemSetBase(8, <ItemSetModel>{
            "key": "Copper:WorshipSkull2",
            "item": "WorshipSkull2",
            "setName": "Copper",
            "slot": "Tool",
            "members": 9,
            "bonus": 60,
            "effect": new GameText("+{% Mining and Chopping Efficiency"),
            "displayName": undefined
        }),
        new ItemSetBase(9, <ItemSetModel>{
            "key": "Iron:EquipmentHats18",
            "item": "EquipmentHats18",
            "setName": "Iron",
            "slot": "Armour",
            "members": 8,
            "bonus": 25,
            "effect": new GameText("+{% Class EXP Gain"),
            "displayName": undefined
        }),
        new ItemSetBase(10, <ItemSetModel>{
            "key": "Iron:EquipmentShirts12",
            "item": "EquipmentShirts12",
            "setName": "Iron",
            "slot": "Armour",
            "members": 8,
            "bonus": 25,
            "effect": new GameText("+{% Class EXP Gain"),
            "displayName": undefined
        }),
        new ItemSetBase(11, <ItemSetModel>{
            "key": "Iron:EquipmentPants3",
            "item": "EquipmentPants3",
            "setName": "Iron",
            "slot": "Armour",
            "members": 8,
            "bonus": 25,
            "effect": new GameText("+{% Class EXP Gain"),
            "displayName": undefined
        }),
        new ItemSetBase(12, <ItemSetModel>{
            "key": "Iron:EquipmentTools3",
            "item": "EquipmentTools3",
            "setName": "Iron",
            "slot": "Tool",
            "members": 8,
            "bonus": 25,
            "effect": new GameText("+{% Class EXP Gain"),
            "displayName": undefined
        }),
        new ItemSetBase(13, <ItemSetModel>{
            "key": "Iron:EquipmentToolsHatchet1",
            "item": "EquipmentToolsHatchet1",
            "setName": "Iron",
            "slot": "Tool",
            "members": 8,
            "bonus": 25,
            "effect": new GameText("+{% Class EXP Gain"),
            "displayName": undefined
        }),
        new ItemSetBase(14, <ItemSetModel>{
            "key": "Iron:FishingRod3",
            "item": "FishingRod3",
            "setName": "Iron",
            "slot": "Tool",
            "members": 8,
            "bonus": 25,
            "effect": new GameText("+{% Class EXP Gain"),
            "displayName": undefined
        }),
        new ItemSetBase(15, <ItemSetModel>{
            "key": "Iron:CatchingNet3",
            "item": "CatchingNet3",
            "setName": "Iron",
            "slot": "Tool",
            "members": 8,
            "bonus": 25,
            "effect": new GameText("+{% Class EXP Gain"),
            "displayName": undefined
        }),
        new ItemSetBase(16, <ItemSetModel>{
            "key": "Iron:WorshipSkull2",
            "item": "WorshipSkull2",
            "setName": "Iron",
            "slot": "Tool",
            "members": 8,
            "bonus": 25,
            "effect": new GameText("+{% Class EXP Gain"),
            "displayName": undefined
        }),
        new ItemSetBase(17, <ItemSetModel>{
            "key": "Amarok:EquipmentHats22",
            "item": "EquipmentHats22",
            "setName": "Amarok",
            "slot": "Armour",
            "members": 4,
            "bonus": 40,
            "effect": new GameText("+{% Accuracy and Defence"),
            "displayName": undefined
        }),
        new ItemSetBase(18, <ItemSetModel>{
            "key": "Amarok:EquipmentShirts18",
            "item": "EquipmentShirts18",
            "setName": "Amarok",
            "slot": "Armour",
            "members": 4,
            "bonus": 40,
            "effect": new GameText("+{% Accuracy and Defence"),
            "displayName": undefined
        }),
        new ItemSetBase(19, <ItemSetModel>{
            "key": "Amarok:EquipmentPants17",
            "item": "EquipmentPants17",
            "setName": "Amarok",
            "slot": "Armour",
            "members": 4,
            "bonus": 40,
            "effect": new GameText("+{% Accuracy and Defence"),
            "displayName": undefined
        }),
        new ItemSetBase(20, <ItemSetModel>{
            "key": "Amarok:EquipmentShoes20",
            "item": "EquipmentShoes20",
            "setName": "Amarok",
            "slot": "Armour",
            "members": 4,
            "bonus": 40,
            "effect": new GameText("+{% Accuracy and Defence"),
            "displayName": undefined
        }),
        new ItemSetBase(21, <ItemSetModel>{
            "key": "Gold:EquipmentHats28",
            "item": "EquipmentHats28",
            "setName": "Gold",
            "slot": "Armour",
            "members": 13,
            "bonus": 50,
            "effect": new GameText("}x Coins Dropped by Monsters"),
            "displayName": undefined
        }),
        new ItemSetBase(22, <ItemSetModel>{
            "key": "Gold:EquipmentShirts13",
            "item": "EquipmentShirts13",
            "setName": "Gold",
            "slot": "Armour",
            "members": 13,
            "bonus": 50,
            "effect": new GameText("}x Coins Dropped by Monsters"),
            "displayName": undefined
        }),
        new ItemSetBase(23, <ItemSetModel>{
            "key": "Gold:EquipmentPants4",
            "item": "EquipmentPants4",
            "setName": "Gold",
            "slot": "Armour",
            "members": 13,
            "bonus": 50,
            "effect": new GameText("}x Coins Dropped by Monsters"),
            "displayName": undefined
        }),
        new ItemSetBase(24, <ItemSetModel>{
            "key": "Gold:EquipmentShoes3",
            "item": "EquipmentShoes3",
            "setName": "Gold",
            "slot": "Armour",
            "members": 13,
            "bonus": 50,
            "effect": new GameText("}x Coins Dropped by Monsters"),
            "displayName": undefined
        }),
        new ItemSetBase(25, <ItemSetModel>{
            "key": "Gold:EquipmentTools5",
            "item": "EquipmentTools5",
            "setName": "Gold",
            "slot": "Tool",
            "members": 13,
            "bonus": 50,
            "effect": new GameText("}x Coins Dropped by Monsters"),
            "displayName": undefined
        }),
        new ItemSetBase(26, <ItemSetModel>{
            "key": "Gold:EquipmentToolsHatchet2",
            "item": "EquipmentToolsHatchet2",
            "setName": "Gold",
            "slot": "Tool",
            "members": 13,
            "bonus": 50,
            "effect": new GameText("}x Coins Dropped by Monsters"),
            "displayName": undefined
        }),
        new ItemSetBase(27, <ItemSetModel>{
            "key": "Gold:FishingRod4",
            "item": "FishingRod4",
            "setName": "Gold",
            "slot": "Tool",
            "members": 13,
            "bonus": 50,
            "effect": new GameText("}x Coins Dropped by Monsters"),
            "displayName": undefined
        }),
        new ItemSetBase(28, <ItemSetModel>{
            "key": "Gold:CatchingNet4",
            "item": "CatchingNet4",
            "setName": "Gold",
            "slot": "Tool",
            "members": 13,
            "bonus": 50,
            "effect": new GameText("}x Coins Dropped by Monsters"),
            "displayName": undefined
        }),
        new ItemSetBase(29, <ItemSetModel>{
            "key": "Gold:WorshipSkull2",
            "item": "WorshipSkull2",
            "setName": "Gold",
            "slot": "Tool",
            "members": 13,
            "bonus": 50,
            "effect": new GameText("}x Coins Dropped by Monsters"),
            "displayName": undefined
        }),
        new ItemSetBase(30, <ItemSetModel>{
            "key": "Gold:EquipmentPunching3",
            "item": "EquipmentPunching3",
            "setName": "Gold",
            "slot": "Weapon",
            "members": 13,
            "bonus": 50,
            "effect": new GameText("}x Coins Dropped by Monsters"),
            "displayName": undefined
        }),
        new ItemSetBase(31, <ItemSetModel>{
            "key": "Gold:TestObj3",
            "item": "TestObj3",
            "setName": "Gold",
            "slot": "Weapon",
            "members": 13,
            "bonus": 50,
            "effect": new GameText("}x Coins Dropped by Monsters"),
            "displayName": undefined
        }),
        new ItemSetBase(32, <ItemSetModel>{
            "key": "Gold:EquipmentBows5",
            "item": "EquipmentBows5",
            "setName": "Gold",
            "slot": "Weapon",
            "members": 13,
            "bonus": 50,
            "effect": new GameText("}x Coins Dropped by Monsters"),
            "displayName": undefined
        }),
        new ItemSetBase(33, <ItemSetModel>{
            "key": "Gold:EquipmentWands5",
            "item": "EquipmentWands5",
            "setName": "Gold",
            "slot": "Weapon",
            "members": 13,
            "bonus": 50,
            "effect": new GameText("}x Coins Dropped by Monsters"),
            "displayName": undefined
        }),
        new ItemSetBase(34, <ItemSetModel>{
            "key": "Platinum:EquipmentHats19",
            "item": "EquipmentHats19",
            "setName": "Platinum",
            "slot": "Armour",
            "members": 13,
            "bonus": 60,
            "effect": new GameText("+{% Fishing and Catching Efficiency"),
            "displayName": undefined
        }),
        new ItemSetBase(35, <ItemSetModel>{
            "key": "Platinum:EquipmentShirts14",
            "item": "EquipmentShirts14",
            "setName": "Platinum",
            "slot": "Armour",
            "members": 13,
            "bonus": 60,
            "effect": new GameText("+{% Fishing and Catching Efficiency"),
            "displayName": undefined
        }),
        new ItemSetBase(36, <ItemSetModel>{
            "key": "Platinum:EquipmentPants5",
            "item": "EquipmentPants5",
            "setName": "Platinum",
            "slot": "Armour",
            "members": 13,
            "bonus": 60,
            "effect": new GameText("+{% Fishing and Catching Efficiency"),
            "displayName": undefined
        }),
        new ItemSetBase(37, <ItemSetModel>{
            "key": "Platinum:EquipmentShoes4",
            "item": "EquipmentShoes4",
            "setName": "Platinum",
            "slot": "Armour",
            "members": 13,
            "bonus": 60,
            "effect": new GameText("+{% Fishing and Catching Efficiency"),
            "displayName": undefined
        }),
        new ItemSetBase(38, <ItemSetModel>{
            "key": "Platinum:EquipmentTools6",
            "item": "EquipmentTools6",
            "setName": "Platinum",
            "slot": "Tool",
            "members": 13,
            "bonus": 60,
            "effect": new GameText("+{% Fishing and Catching Efficiency"),
            "displayName": undefined
        }),
        new ItemSetBase(39, <ItemSetModel>{
            "key": "Platinum:EquipmentToolsHatchet4",
            "item": "EquipmentToolsHatchet4",
            "setName": "Platinum",
            "slot": "Tool",
            "members": 13,
            "bonus": 60,
            "effect": new GameText("+{% Fishing and Catching Efficiency"),
            "displayName": undefined
        }),
        new ItemSetBase(40, <ItemSetModel>{
            "key": "Platinum:FishingRod5",
            "item": "FishingRod5",
            "setName": "Platinum",
            "slot": "Tool",
            "members": 13,
            "bonus": 60,
            "effect": new GameText("+{% Fishing and Catching Efficiency"),
            "displayName": undefined
        }),
        new ItemSetBase(41, <ItemSetModel>{
            "key": "Platinum:CatchingNet5",
            "item": "CatchingNet5",
            "setName": "Platinum",
            "slot": "Tool",
            "members": 13,
            "bonus": 60,
            "effect": new GameText("+{% Fishing and Catching Efficiency"),
            "displayName": undefined
        }),
        new ItemSetBase(42, <ItemSetModel>{
            "key": "Platinum:TrapBoxSet3",
            "item": "TrapBoxSet3",
            "setName": "Platinum",
            "slot": "Tool",
            "members": 13,
            "bonus": 60,
            "effect": new GameText("+{% Fishing and Catching Efficiency"),
            "displayName": undefined
        }),
        new ItemSetBase(43, <ItemSetModel>{
            "key": "Platinum:WorshipSkull3",
            "item": "WorshipSkull3",
            "setName": "Platinum",
            "slot": "Tool",
            "members": 13,
            "bonus": 60,
            "effect": new GameText("+{% Fishing and Catching Efficiency"),
            "displayName": undefined
        }),
        new ItemSetBase(44, <ItemSetModel>{
            "key": "Platinum:EquipmentSword1",
            "item": "EquipmentSword1",
            "setName": "Platinum",
            "slot": "Weapon",
            "members": 13,
            "bonus": 60,
            "effect": new GameText("+{% Fishing and Catching Efficiency"),
            "displayName": undefined
        }),
        new ItemSetBase(45, <ItemSetModel>{
            "key": "Platinum:EquipmentBows6",
            "item": "EquipmentBows6",
            "setName": "Platinum",
            "slot": "Weapon",
            "members": 13,
            "bonus": 60,
            "effect": new GameText("+{% Fishing and Catching Efficiency"),
            "displayName": undefined
        }),
        new ItemSetBase(46, <ItemSetModel>{
            "key": "Platinum:EquipmentWands6",
            "item": "EquipmentWands6",
            "setName": "Platinum",
            "slot": "Weapon",
            "members": 13,
            "bonus": 60,
            "effect": new GameText("+{% Fishing and Catching Efficiency"),
            "displayName": undefined
        }),
        new ItemSetBase(47, <ItemSetModel>{
            "key": "Efaunt:EquipmentHats52",
            "item": "EquipmentHats52",
            "setName": "Efaunt",
            "slot": "Armour",
            "members": 4,
            "bonus": 25,
            "effect": new GameText("+{% Drop Rate"),
            "displayName": undefined
        }),
        new ItemSetBase(48, <ItemSetModel>{
            "key": "Efaunt:EquipmentShirts26",
            "item": "EquipmentShirts26",
            "setName": "Efaunt",
            "slot": "Armour",
            "members": 4,
            "bonus": 25,
            "effect": new GameText("+{% Drop Rate"),
            "displayName": undefined
        }),
        new ItemSetBase(49, <ItemSetModel>{
            "key": "Efaunt:EquipmentPants20",
            "item": "EquipmentPants20",
            "setName": "Efaunt",
            "slot": "Armour",
            "members": 4,
            "bonus": 25,
            "effect": new GameText("+{% Drop Rate"),
            "displayName": undefined
        }),
        new ItemSetBase(50, <ItemSetModel>{
            "key": "Efaunt:EquipmentShoes21",
            "item": "EquipmentShoes21",
            "setName": "Efaunt",
            "slot": "Armour",
            "members": 4,
            "bonus": 25,
            "effect": new GameText("+{% Drop Rate"),
            "displayName": undefined
        }),
        new ItemSetBase(51, <ItemSetModel>{
            "key": "Dementia:EquipmentHats53",
            "item": "EquipmentHats53",
            "setName": "Dementia",
            "slot": "Armour",
            "members": 14,
            "bonus": 50,
            "effect": new GameText("+{% Critters and Souls gained"),
            "displayName": undefined
        }),
        new ItemSetBase(52, <ItemSetModel>{
            "key": "Dementia:EquipmentShirts15",
            "item": "EquipmentShirts15",
            "setName": "Dementia",
            "slot": "Armour",
            "members": 14,
            "bonus": 50,
            "effect": new GameText("+{% Critters and Souls gained"),
            "displayName": undefined
        }),
        new ItemSetBase(53, <ItemSetModel>{
            "key": "Dementia:EquipmentPants6",
            "item": "EquipmentPants6",
            "setName": "Dementia",
            "slot": "Armour",
            "members": 14,
            "bonus": 50,
            "effect": new GameText("+{% Critters and Souls gained"),
            "displayName": undefined
        }),
        new ItemSetBase(54, <ItemSetModel>{
            "key": "Dementia:EquipmentShoes5",
            "item": "EquipmentShoes5",
            "setName": "Dementia",
            "slot": "Armour",
            "members": 14,
            "bonus": 50,
            "effect": new GameText("+{% Critters and Souls gained"),
            "displayName": undefined
        }),
        new ItemSetBase(55, <ItemSetModel>{
            "key": "Dementia:EquipmentTools7",
            "item": "EquipmentTools7",
            "setName": "Dementia",
            "slot": "Tool",
            "members": 14,
            "bonus": 50,
            "effect": new GameText("+{% Critters and Souls gained"),
            "displayName": undefined
        }),
        new ItemSetBase(56, <ItemSetModel>{
            "key": "Dementia:EquipmentToolsHatchet5",
            "item": "EquipmentToolsHatchet5",
            "setName": "Dementia",
            "slot": "Tool",
            "members": 14,
            "bonus": 50,
            "effect": new GameText("+{% Critters and Souls gained"),
            "displayName": undefined
        }),
        new ItemSetBase(57, <ItemSetModel>{
            "key": "Dementia:FishingRod6",
            "item": "FishingRod6",
            "setName": "Dementia",
            "slot": "Tool",
            "members": 14,
            "bonus": 50,
            "effect": new GameText("+{% Critters and Souls gained"),
            "displayName": undefined
        }),
        new ItemSetBase(58, <ItemSetModel>{
            "key": "Dementia:CatchingNet6",
            "item": "CatchingNet6",
            "setName": "Dementia",
            "slot": "Tool",
            "members": 14,
            "bonus": 50,
            "effect": new GameText("+{% Critters and Souls gained"),
            "displayName": undefined
        }),
        new ItemSetBase(59, <ItemSetModel>{
            "key": "Dementia:TrapBoxSet4",
            "item": "TrapBoxSet4",
            "setName": "Dementia",
            "slot": "Tool",
            "members": 14,
            "bonus": 50,
            "effect": new GameText("+{% Critters and Souls gained"),
            "displayName": undefined
        }),
        new ItemSetBase(60, <ItemSetModel>{
            "key": "Dementia:WorshipSkull4",
            "item": "WorshipSkull4",
            "setName": "Dementia",
            "slot": "Tool",
            "members": 14,
            "bonus": 50,
            "effect": new GameText("+{% Critters and Souls gained"),
            "displayName": undefined
        }),
        new ItemSetBase(61, <ItemSetModel>{
            "key": "Dementia:EquipmentPunching4",
            "item": "EquipmentPunching4",
            "setName": "Dementia",
            "slot": "Weapon",
            "members": 14,
            "bonus": 50,
            "effect": new GameText("+{% Critters and Souls gained"),
            "displayName": undefined
        }),
        new ItemSetBase(62, <ItemSetModel>{
            "key": "Dementia:EquipmentSword2",
            "item": "EquipmentSword2",
            "setName": "Dementia",
            "slot": "Weapon",
            "members": 14,
            "bonus": 50,
            "effect": new GameText("+{% Critters and Souls gained"),
            "displayName": undefined
        }),
        new ItemSetBase(63, <ItemSetModel>{
            "key": "Dementia:EquipmentBows7",
            "item": "EquipmentBows7",
            "setName": "Dementia",
            "slot": "Weapon",
            "members": 14,
            "bonus": 50,
            "effect": new GameText("+{% Critters and Souls gained"),
            "displayName": undefined
        }),
        new ItemSetBase(64, <ItemSetModel>{
            "key": "Dementia:EquipmentWands3",
            "item": "EquipmentWands3",
            "setName": "Dementia",
            "slot": "Weapon",
            "members": 14,
            "bonus": 50,
            "effect": new GameText("+{% Critters and Souls gained"),
            "displayName": undefined
        }),
        new ItemSetBase(65, <ItemSetModel>{
            "key": "Void:EquipmentHats54",
            "item": "EquipmentHats54",
            "setName": "Void",
            "slot": "Armour",
            "members": 14,
            "bonus": 10,
            "effect": new GameText("+{% AFK Gains"),
            "displayName": undefined
        }),
        new ItemSetBase(66, <ItemSetModel>{
            "key": "Void:EquipmentShirts27",
            "item": "EquipmentShirts27",
            "setName": "Void",
            "slot": "Armour",
            "members": 14,
            "bonus": 10,
            "effect": new GameText("+{% AFK Gains"),
            "displayName": undefined
        }),
        new ItemSetBase(67, <ItemSetModel>{
            "key": "Void:EquipmentPants21",
            "item": "EquipmentPants21",
            "setName": "Void",
            "slot": "Armour",
            "members": 14,
            "bonus": 10,
            "effect": new GameText("+{% AFK Gains"),
            "displayName": undefined
        }),
        new ItemSetBase(68, <ItemSetModel>{
            "key": "Void:EquipmentShoes22",
            "item": "EquipmentShoes22",
            "setName": "Void",
            "slot": "Armour",
            "members": 14,
            "bonus": 10,
            "effect": new GameText("+{% AFK Gains"),
            "displayName": undefined
        }),
        new ItemSetBase(69, <ItemSetModel>{
            "key": "Void:EquipmentTools11",
            "item": "EquipmentTools11",
            "setName": "Void",
            "slot": "Tool",
            "members": 14,
            "bonus": 10,
            "effect": new GameText("+{% AFK Gains"),
            "displayName": undefined
        }),
        new ItemSetBase(70, <ItemSetModel>{
            "key": "Void:EquipmentToolsHatchet7",
            "item": "EquipmentToolsHatchet7",
            "setName": "Void",
            "slot": "Tool",
            "members": 14,
            "bonus": 10,
            "effect": new GameText("+{% AFK Gains"),
            "displayName": undefined
        }),
        new ItemSetBase(71, <ItemSetModel>{
            "key": "Void:FishingRod7",
            "item": "FishingRod7",
            "setName": "Void",
            "slot": "Tool",
            "members": 14,
            "bonus": 10,
            "effect": new GameText("+{% AFK Gains"),
            "displayName": undefined
        }),
        new ItemSetBase(72, <ItemSetModel>{
            "key": "Void:CatchingNet7",
            "item": "CatchingNet7",
            "setName": "Void",
            "slot": "Tool",
            "members": 14,
            "bonus": 10,
            "effect": new GameText("+{% AFK Gains"),
            "displayName": undefined
        }),
        new ItemSetBase(73, <ItemSetModel>{
            "key": "Void:TrapBoxSet5",
            "item": "TrapBoxSet5",
            "setName": "Void",
            "slot": "Tool",
            "members": 14,
            "bonus": 10,
            "effect": new GameText("+{% AFK Gains"),
            "displayName": undefined
        }),
        new ItemSetBase(74, <ItemSetModel>{
            "key": "Void:WorshipSkull5",
            "item": "WorshipSkull5",
            "setName": "Void",
            "slot": "Tool",
            "members": 14,
            "bonus": 10,
            "effect": new GameText("+{% AFK Gains"),
            "displayName": undefined
        }),
        new ItemSetBase(75, <ItemSetModel>{
            "key": "Void:EquipmentPunching5",
            "item": "EquipmentPunching5",
            "setName": "Void",
            "slot": "Weapon",
            "members": 14,
            "bonus": 10,
            "effect": new GameText("+{% AFK Gains"),
            "displayName": undefined
        }),
        new ItemSetBase(76, <ItemSetModel>{
            "key": "Void:EquipmentSword3",
            "item": "EquipmentSword3",
            "setName": "Void",
            "slot": "Weapon",
            "members": 14,
            "bonus": 10,
            "effect": new GameText("+{% AFK Gains"),
            "displayName": undefined
        }),
        new ItemSetBase(77, <ItemSetModel>{
            "key": "Void:EquipmentBows8",
            "item": "EquipmentBows8",
            "setName": "Void",
            "slot": "Weapon",
            "members": 14,
            "bonus": 10,
            "effect": new GameText("+{% AFK Gains"),
            "displayName": undefined
        }),
        new ItemSetBase(78, <ItemSetModel>{
            "key": "Void:EquipmentWands7",
            "item": "EquipmentWands7",
            "setName": "Void",
            "slot": "Weapon",
            "members": 14,
            "bonus": 10,
            "effect": new GameText("+{% AFK Gains"),
            "displayName": undefined
        }),
        new ItemSetBase(79, <ItemSetModel>{
            "key": "Chizoar:EquipmentHats68",
            "item": "EquipmentHats68",
            "setName": "Chizoar",
            "slot": "Armour",
            "members": 4,
            "bonus": 40,
            "effect": new GameText("+{% All Skill EXP Gain"),
            "displayName": undefined
        }),
        new ItemSetBase(80, <ItemSetModel>{
            "key": "Chizoar:EquipmentShirts6",
            "item": "EquipmentShirts6",
            "setName": "Chizoar",
            "slot": "Armour",
            "members": 4,
            "bonus": 40,
            "effect": new GameText("+{% All Skill EXP Gain"),
            "displayName": undefined
        }),
        new ItemSetBase(81, <ItemSetModel>{
            "key": "Chizoar:EquipmentPants9",
            "item": "EquipmentPants9",
            "setName": "Chizoar",
            "slot": "Armour",
            "members": 4,
            "bonus": 40,
            "effect": new GameText("+{% All Skill EXP Gain"),
            "displayName": undefined
        }),
        new ItemSetBase(82, <ItemSetModel>{
            "key": "Chizoar:EquipmentShoes23",
            "item": "EquipmentShoes23",
            "setName": "Chizoar",
            "slot": "Armour",
            "members": 4,
            "bonus": 40,
            "effect": new GameText("+{% All Skill EXP Gain"),
            "displayName": undefined
        }),
        new ItemSetBase(83, <ItemSetModel>{
            "key": "Lustre:EquipmentHats70",
            "item": "EquipmentHats70",
            "setName": "Lustre",
            "slot": "Armour",
            "members": 14,
            "bonus": 75,
            "effect": new GameText("+{% Total Damage"),
            "displayName": undefined
        }),
        new ItemSetBase(84, <ItemSetModel>{
            "key": "Lustre:EquipmentShirts32",
            "item": "EquipmentShirts32",
            "setName": "Lustre",
            "slot": "Armour",
            "members": 14,
            "bonus": 75,
            "effect": new GameText("+{% Total Damage"),
            "displayName": undefined
        }),
        new ItemSetBase(85, <ItemSetModel>{
            "key": "Lustre:EquipmentPants24",
            "item": "EquipmentPants24",
            "setName": "Lustre",
            "slot": "Armour",
            "members": 14,
            "bonus": 75,
            "effect": new GameText("+{% Total Damage"),
            "displayName": undefined
        }),
        new ItemSetBase(86, <ItemSetModel>{
            "key": "Lustre:EquipmentShoes24",
            "item": "EquipmentShoes24",
            "setName": "Lustre",
            "slot": "Armour",
            "members": 14,
            "bonus": 75,
            "effect": new GameText("+{% Total Damage"),
            "displayName": undefined
        }),
        new ItemSetBase(87, <ItemSetModel>{
            "key": "Lustre:EquipmentTools8",
            "item": "EquipmentTools8",
            "setName": "Lustre",
            "slot": "Tool",
            "members": 14,
            "bonus": 75,
            "effect": new GameText("+{% Total Damage"),
            "displayName": undefined
        }),
        new ItemSetBase(88, <ItemSetModel>{
            "key": "Lustre:EquipmentToolsHatchet6",
            "item": "EquipmentToolsHatchet6",
            "setName": "Lustre",
            "slot": "Tool",
            "members": 14,
            "bonus": 75,
            "effect": new GameText("+{% Total Damage"),
            "displayName": undefined
        }),
        new ItemSetBase(89, <ItemSetModel>{
            "key": "Lustre:FishingRod8",
            "item": "FishingRod8",
            "setName": "Lustre",
            "slot": "Tool",
            "members": 14,
            "bonus": 75,
            "effect": new GameText("+{% Total Damage"),
            "displayName": undefined
        }),
        new ItemSetBase(90, <ItemSetModel>{
            "key": "Lustre:CatchingNet8",
            "item": "CatchingNet8",
            "setName": "Lustre",
            "slot": "Tool",
            "members": 14,
            "bonus": 75,
            "effect": new GameText("+{% Total Damage"),
            "displayName": undefined
        }),
        new ItemSetBase(91, <ItemSetModel>{
            "key": "Lustre:TrapBoxSet6",
            "item": "TrapBoxSet6",
            "setName": "Lustre",
            "slot": "Tool",
            "members": 14,
            "bonus": 75,
            "effect": new GameText("+{% Total Damage"),
            "displayName": undefined
        }),
        new ItemSetBase(92, <ItemSetModel>{
            "key": "Lustre:WorshipSkull6",
            "item": "WorshipSkull6",
            "setName": "Lustre",
            "slot": "Tool",
            "members": 14,
            "bonus": 75,
            "effect": new GameText("+{% Total Damage"),
            "displayName": undefined
        }),
        new ItemSetBase(93, <ItemSetModel>{
            "key": "Lustre:EquipmentPunching6",
            "item": "EquipmentPunching6",
            "setName": "Lustre",
            "slot": "Weapon",
            "members": 14,
            "bonus": 75,
            "effect": new GameText("+{% Total Damage"),
            "displayName": undefined
        }),
        new ItemSetBase(94, <ItemSetModel>{
            "key": "Lustre:EquipmentSword4",
            "item": "EquipmentSword4",
            "setName": "Lustre",
            "slot": "Weapon",
            "members": 14,
            "bonus": 75,
            "effect": new GameText("+{% Total Damage"),
            "displayName": undefined
        }),
        new ItemSetBase(95, <ItemSetModel>{
            "key": "Lustre:EquipmentBows9",
            "item": "EquipmentBows9",
            "setName": "Lustre",
            "slot": "Weapon",
            "members": 14,
            "bonus": 75,
            "effect": new GameText("+{% Total Damage"),
            "displayName": undefined
        }),
        new ItemSetBase(96, <ItemSetModel>{
            "key": "Lustre:EquipmentWands8",
            "item": "EquipmentWands8",
            "setName": "Lustre",
            "slot": "Weapon",
            "members": 14,
            "bonus": 75,
            "effect": new GameText("+{% Total Damage"),
            "displayName": undefined
        }),
        new ItemSetBase(97, <ItemSetModel>{
            "key": "Diabolical:EquipmentHats71",
            "item": "EquipmentHats71",
            "setName": "Diabolical",
            "slot": "Armour",
            "members": 14,
            "bonus": 20,
            "effect": new GameText("+{% Faster Monster Respawning"),
            "displayName": undefined
        }),
        new ItemSetBase(98, <ItemSetModel>{
            "key": "Diabolical:EquipmentShirts33",
            "item": "EquipmentShirts33",
            "setName": "Diabolical",
            "slot": "Armour",
            "members": 14,
            "bonus": 20,
            "effect": new GameText("+{% Faster Monster Respawning"),
            "displayName": undefined
        }),
        new ItemSetBase(99, <ItemSetModel>{
            "key": "Diabolical:EquipmentPants25",
            "item": "EquipmentPants25",
            "setName": "Diabolical",
            "slot": "Armour",
            "members": 14,
            "bonus": 20,
            "effect": new GameText("+{% Faster Monster Respawning"),
            "displayName": undefined
        }),
        new ItemSetBase(100, <ItemSetModel>{
            "key": "Diabolical:EquipmentShoes25",
            "item": "EquipmentShoes25",
            "setName": "Diabolical",
            "slot": "Armour",
            "members": 14,
            "bonus": 20,
            "effect": new GameText("+{% Faster Monster Respawning"),
            "displayName": undefined
        }),
        new ItemSetBase(101, <ItemSetModel>{
            "key": "Diabolical:EquipmentTools12",
            "item": "EquipmentTools12",
            "setName": "Diabolical",
            "slot": "Tool",
            "members": 14,
            "bonus": 20,
            "effect": new GameText("+{% Faster Monster Respawning"),
            "displayName": undefined
        }),
        new ItemSetBase(102, <ItemSetModel>{
            "key": "Diabolical:EquipmentToolsHatchet8",
            "item": "EquipmentToolsHatchet8",
            "setName": "Diabolical",
            "slot": "Tool",
            "members": 14,
            "bonus": 20,
            "effect": new GameText("+{% Faster Monster Respawning"),
            "displayName": undefined
        }),
        new ItemSetBase(103, <ItemSetModel>{
            "key": "Diabolical:FishingRod9",
            "item": "FishingRod9",
            "setName": "Diabolical",
            "slot": "Tool",
            "members": 14,
            "bonus": 20,
            "effect": new GameText("+{% Faster Monster Respawning"),
            "displayName": undefined
        }),
        new ItemSetBase(104, <ItemSetModel>{
            "key": "Diabolical:CatchingNet9",
            "item": "CatchingNet9",
            "setName": "Diabolical",
            "slot": "Tool",
            "members": 14,
            "bonus": 20,
            "effect": new GameText("+{% Faster Monster Respawning"),
            "displayName": undefined
        }),
        new ItemSetBase(105, <ItemSetModel>{
            "key": "Diabolical:TrapBoxSet7",
            "item": "TrapBoxSet7",
            "setName": "Diabolical",
            "slot": "Tool",
            "members": 14,
            "bonus": 20,
            "effect": new GameText("+{% Faster Monster Respawning"),
            "displayName": undefined
        }),
        new ItemSetBase(106, <ItemSetModel>{
            "key": "Diabolical:WorshipSkull7",
            "item": "WorshipSkull7",
            "setName": "Diabolical",
            "slot": "Tool",
            "members": 14,
            "bonus": 20,
            "effect": new GameText("+{% Faster Monster Respawning"),
            "displayName": undefined
        }),
        new ItemSetBase(107, <ItemSetModel>{
            "key": "Diabolical:EquipmentPunching7",
            "item": "EquipmentPunching7",
            "setName": "Diabolical",
            "slot": "Weapon",
            "members": 14,
            "bonus": 20,
            "effect": new GameText("+{% Faster Monster Respawning"),
            "displayName": undefined
        }),
        new ItemSetBase(108, <ItemSetModel>{
            "key": "Diabolical:EquipmentSword5",
            "item": "EquipmentSword5",
            "setName": "Diabolical",
            "slot": "Weapon",
            "members": 14,
            "bonus": 20,
            "effect": new GameText("+{% Faster Monster Respawning"),
            "displayName": undefined
        }),
        new ItemSetBase(109, <ItemSetModel>{
            "key": "Diabolical:EquipmentBows10",
            "item": "EquipmentBows10",
            "setName": "Diabolical",
            "slot": "Weapon",
            "members": 14,
            "bonus": 20,
            "effect": new GameText("+{% Faster Monster Respawning"),
            "displayName": undefined
        }),
        new ItemSetBase(110, <ItemSetModel>{
            "key": "Diabolical:EquipmentWands9",
            "item": "EquipmentWands9",
            "setName": "Diabolical",
            "slot": "Weapon",
            "members": 14,
            "bonus": 20,
            "effect": new GameText("+{% Faster Monster Respawning"),
            "displayName": undefined
        }),
        new ItemSetBase(111, <ItemSetModel>{
            "key": "Troll:EquipmentHats74",
            "item": "EquipmentHats74",
            "setName": "Troll",
            "slot": "Armour",
            "members": 4,
            "bonus": 25,
            "effect": new GameText("}x Higher Bonuses from Tome"),
            "displayName": undefined
        }),
        new ItemSetBase(112, <ItemSetModel>{
            "key": "Troll:EquipmentShirts34",
            "item": "EquipmentShirts34",
            "setName": "Troll",
            "slot": "Armour",
            "members": 4,
            "bonus": 25,
            "effect": new GameText("}x Higher Bonuses from Tome"),
            "displayName": undefined
        }),
        new ItemSetBase(113, <ItemSetModel>{
            "key": "Troll:EquipmentPants8",
            "item": "EquipmentPants8",
            "setName": "Troll",
            "slot": "Armour",
            "members": 4,
            "bonus": 25,
            "effect": new GameText("}x Higher Bonuses from Tome"),
            "displayName": undefined
        }),
        new ItemSetBase(114, <ItemSetModel>{
            "key": "Troll:EquipmentShoes34",
            "item": "EquipmentShoes34",
            "setName": "Troll",
            "slot": "Armour",
            "members": 4,
            "bonus": 25,
            "effect": new GameText("}x Higher Bonuses from Tome"),
            "displayName": undefined
        }),
        new ItemSetBase(115, <ItemSetModel>{
            "key": "Magma:EquipmentHats77",
            "item": "EquipmentHats77",
            "setName": "Magma",
            "slot": "Armour",
            "members": 14,
            "bonus": 100,
            "effect": new GameText("+{% Lab and Divinity EXP Gain"),
            "displayName": undefined
        }),
        new ItemSetBase(116, <ItemSetModel>{
            "key": "Magma:EquipmentShirts35",
            "item": "EquipmentShirts35",
            "setName": "Magma",
            "slot": "Armour",
            "members": 14,
            "bonus": 100,
            "effect": new GameText("+{% Lab and Divinity EXP Gain"),
            "displayName": undefined
        }),
        new ItemSetBase(117, <ItemSetModel>{
            "key": "Magma:EquipmentPants26",
            "item": "EquipmentPants26",
            "setName": "Magma",
            "slot": "Armour",
            "members": 14,
            "bonus": 100,
            "effect": new GameText("+{% Lab and Divinity EXP Gain"),
            "displayName": undefined
        }),
        new ItemSetBase(118, <ItemSetModel>{
            "key": "Magma:EquipmentShoes35",
            "item": "EquipmentShoes35",
            "setName": "Magma",
            "slot": "Armour",
            "members": 14,
            "bonus": 100,
            "effect": new GameText("+{% Lab and Divinity EXP Gain"),
            "displayName": undefined
        }),
        new ItemSetBase(119, <ItemSetModel>{
            "key": "Magma:EquipmentTools9",
            "item": "EquipmentTools9",
            "setName": "Magma",
            "slot": "Tool",
            "members": 14,
            "bonus": 100,
            "effect": new GameText("+{% Lab and Divinity EXP Gain"),
            "displayName": undefined
        }),
        new ItemSetBase(120, <ItemSetModel>{
            "key": "Magma:EquipmentToolsHatchet9",
            "item": "EquipmentToolsHatchet9",
            "setName": "Magma",
            "slot": "Tool",
            "members": 14,
            "bonus": 100,
            "effect": new GameText("+{% Lab and Divinity EXP Gain"),
            "displayName": undefined
        }),
        new ItemSetBase(121, <ItemSetModel>{
            "key": "Magma:FishingRod10",
            "item": "FishingRod10",
            "setName": "Magma",
            "slot": "Tool",
            "members": 14,
            "bonus": 100,
            "effect": new GameText("+{% Lab and Divinity EXP Gain"),
            "displayName": undefined
        }),
        new ItemSetBase(122, <ItemSetModel>{
            "key": "Magma:CatchingNet10",
            "item": "CatchingNet10",
            "setName": "Magma",
            "slot": "Tool",
            "members": 14,
            "bonus": 100,
            "effect": new GameText("+{% Lab and Divinity EXP Gain"),
            "displayName": undefined
        }),
        new ItemSetBase(123, <ItemSetModel>{
            "key": "Magma:TrapBoxSet8",
            "item": "TrapBoxSet8",
            "setName": "Magma",
            "slot": "Tool",
            "members": 14,
            "bonus": 100,
            "effect": new GameText("+{% Lab and Divinity EXP Gain"),
            "displayName": undefined
        }),
        new ItemSetBase(124, <ItemSetModel>{
            "key": "Magma:WorshipSkull9",
            "item": "WorshipSkull9",
            "setName": "Magma",
            "slot": "Tool",
            "members": 14,
            "bonus": 100,
            "effect": new GameText("+{% Lab and Divinity EXP Gain"),
            "displayName": undefined
        }),
        new ItemSetBase(125, <ItemSetModel>{
            "key": "Magma:EquipmentPunching8",
            "item": "EquipmentPunching8",
            "setName": "Magma",
            "slot": "Weapon",
            "members": 14,
            "bonus": 100,
            "effect": new GameText("+{% Lab and Divinity EXP Gain"),
            "displayName": undefined
        }),
        new ItemSetBase(126, <ItemSetModel>{
            "key": "Magma:EquipmentSword6",
            "item": "EquipmentSword6",
            "setName": "Magma",
            "slot": "Weapon",
            "members": 14,
            "bonus": 100,
            "effect": new GameText("+{% Lab and Divinity EXP Gain"),
            "displayName": undefined
        }),
        new ItemSetBase(127, <ItemSetModel>{
            "key": "Magma:EquipmentBows11",
            "item": "EquipmentBows11",
            "setName": "Magma",
            "slot": "Weapon",
            "members": 14,
            "bonus": 100,
            "effect": new GameText("+{% Lab and Divinity EXP Gain"),
            "displayName": undefined
        }),
        new ItemSetBase(128, <ItemSetModel>{
            "key": "Magma:EquipmentWands10",
            "item": "EquipmentWands10",
            "setName": "Magma",
            "slot": "Weapon",
            "members": 14,
            "bonus": 100,
            "effect": new GameText("+{% Lab and Divinity EXP Gain"),
            "displayName": undefined
        }),
        new ItemSetBase(129, <ItemSetModel>{
            "key": "Kattlekruk:EquipmentHats83",
            "item": "EquipmentHats83",
            "setName": "Kattlekruk",
            "slot": "Armour",
            "members": 9,
            "bonus": 5,
            "effect": new GameText("+{ LV for all Talents"),
            "displayName": undefined
        }),
        new ItemSetBase(130, <ItemSetModel>{
            "key": "Kattlekruk:EquipmentShirts36",
            "item": "EquipmentShirts36",
            "setName": "Kattlekruk",
            "slot": "Armour",
            "members": 9,
            "bonus": 5,
            "effect": new GameText("+{ LV for all Talents"),
            "displayName": undefined
        }),
        new ItemSetBase(131, <ItemSetModel>{
            "key": "Kattlekruk:EquipmentPants27",
            "item": "EquipmentPants27",
            "setName": "Kattlekruk",
            "slot": "Armour",
            "members": 9,
            "bonus": 5,
            "effect": new GameText("+{ LV for all Talents"),
            "displayName": undefined
        }),
        new ItemSetBase(132, <ItemSetModel>{
            "key": "Kattlekruk:EquipmentShoes36",
            "item": "EquipmentShoes36",
            "setName": "Kattlekruk",
            "slot": "Armour",
            "members": 9,
            "bonus": 5,
            "effect": new GameText("+{ LV for all Talents"),
            "displayName": undefined
        }),
        new ItemSetBase(133, <ItemSetModel>{
            "key": "Kattlekruk:EquipmentCape13",
            "item": "EquipmentCape13",
            "setName": "Kattlekruk",
            "slot": "Armour",
            "members": 9,
            "bonus": 5,
            "effect": new GameText("+{ LV for all Talents"),
            "displayName": undefined
        }),
        new ItemSetBase(134, <ItemSetModel>{
            "key": "Kattlekruk:EquipmentPunching9",
            "item": "EquipmentPunching9",
            "setName": "Kattlekruk",
            "slot": "Weapon",
            "members": 9,
            "bonus": 5,
            "effect": new GameText("+{ LV for all Talents"),
            "displayName": undefined
        }),
        new ItemSetBase(135, <ItemSetModel>{
            "key": "Kattlekruk:EquipmentSword7",
            "item": "EquipmentSword7",
            "setName": "Kattlekruk",
            "slot": "Weapon",
            "members": 9,
            "bonus": 5,
            "effect": new GameText("+{ LV for all Talents"),
            "displayName": undefined
        }),
        new ItemSetBase(136, <ItemSetModel>{
            "key": "Kattlekruk:EquipmentBows12",
            "item": "EquipmentBows12",
            "setName": "Kattlekruk",
            "slot": "Weapon",
            "members": 9,
            "bonus": 5,
            "effect": new GameText("+{ LV for all Talents"),
            "displayName": undefined
        }),
        new ItemSetBase(137, <ItemSetModel>{
            "key": "Kattlekruk:EquipmentWands11",
            "item": "EquipmentWands11",
            "setName": "Kattlekruk",
            "slot": "Weapon",
            "members": 9,
            "bonus": 5,
            "effect": new GameText("+{ LV for all Talents"),
            "displayName": undefined
        }),
        new ItemSetBase(138, <ItemSetModel>{
            "key": "Marbiglass:EquipmentHats105",
            "item": "EquipmentHats105",
            "setName": "Marbiglass",
            "slot": "Armour",
            "members": 14,
            "bonus": 10,
            "effect": new GameText("+{% All Stat"),
            "displayName": undefined
        }),
        new ItemSetBase(139, <ItemSetModel>{
            "key": "Marbiglass:EquipmentShirts37",
            "item": "EquipmentShirts37",
            "setName": "Marbiglass",
            "slot": "Armour",
            "members": 14,
            "bonus": 10,
            "effect": new GameText("+{% All Stat"),
            "displayName": undefined
        }),
        new ItemSetBase(140, <ItemSetModel>{
            "key": "Marbiglass:EquipmentPants29",
            "item": "EquipmentPants29",
            "setName": "Marbiglass",
            "slot": "Armour",
            "members": 14,
            "bonus": 10,
            "effect": new GameText("+{% All Stat"),
            "displayName": undefined
        }),
        new ItemSetBase(141, <ItemSetModel>{
            "key": "Marbiglass:EquipmentShoes37",
            "item": "EquipmentShoes37",
            "setName": "Marbiglass",
            "slot": "Armour",
            "members": 14,
            "bonus": 10,
            "effect": new GameText("+{% All Stat"),
            "displayName": undefined
        }),
        new ItemSetBase(142, <ItemSetModel>{
            "key": "Marbiglass:EquipmentTools14",
            "item": "EquipmentTools14",
            "setName": "Marbiglass",
            "slot": "Tool",
            "members": 14,
            "bonus": 10,
            "effect": new GameText("+{% All Stat"),
            "displayName": undefined
        }),
        new ItemSetBase(143, <ItemSetModel>{
            "key": "Marbiglass:EquipmentToolsHatchet12",
            "item": "EquipmentToolsHatchet12",
            "setName": "Marbiglass",
            "slot": "Tool",
            "members": 14,
            "bonus": 10,
            "effect": new GameText("+{% All Stat"),
            "displayName": undefined
        }),
        new ItemSetBase(144, <ItemSetModel>{
            "key": "Marbiglass:FishingRod11",
            "item": "FishingRod11",
            "setName": "Marbiglass",
            "slot": "Tool",
            "members": 14,
            "bonus": 10,
            "effect": new GameText("+{% All Stat"),
            "displayName": undefined
        }),
        new ItemSetBase(145, <ItemSetModel>{
            "key": "Marbiglass:CatchingNet11",
            "item": "CatchingNet11",
            "setName": "Marbiglass",
            "slot": "Tool",
            "members": 14,
            "bonus": 10,
            "effect": new GameText("+{% All Stat"),
            "displayName": undefined
        }),
        new ItemSetBase(146, <ItemSetModel>{
            "key": "Marbiglass:TrapBoxSet9",
            "item": "TrapBoxSet9",
            "setName": "Marbiglass",
            "slot": "Tool",
            "members": 14,
            "bonus": 10,
            "effect": new GameText("+{% All Stat"),
            "displayName": undefined
        }),
        new ItemSetBase(147, <ItemSetModel>{
            "key": "Marbiglass:WorshipSkull10",
            "item": "WorshipSkull10",
            "setName": "Marbiglass",
            "slot": "Tool",
            "members": 14,
            "bonus": 10,
            "effect": new GameText("+{% All Stat"),
            "displayName": undefined
        }),
        new ItemSetBase(148, <ItemSetModel>{
            "key": "Marbiglass:EquipmentPunching10",
            "item": "EquipmentPunching10",
            "setName": "Marbiglass",
            "slot": "Weapon",
            "members": 14,
            "bonus": 10,
            "effect": new GameText("+{% All Stat"),
            "displayName": undefined
        }),
        new ItemSetBase(149, <ItemSetModel>{
            "key": "Marbiglass:EquipmentSword8",
            "item": "EquipmentSword8",
            "setName": "Marbiglass",
            "slot": "Weapon",
            "members": 14,
            "bonus": 10,
            "effect": new GameText("+{% All Stat"),
            "displayName": undefined
        }),
        new ItemSetBase(150, <ItemSetModel>{
            "key": "Marbiglass:EquipmentBows13",
            "item": "EquipmentBows13",
            "setName": "Marbiglass",
            "slot": "Weapon",
            "members": 14,
            "bonus": 10,
            "effect": new GameText("+{% All Stat"),
            "displayName": undefined
        }),
        new ItemSetBase(151, <ItemSetModel>{
            "key": "Marbiglass:EquipmentWands12",
            "item": "EquipmentWands12",
            "setName": "Marbiglass",
            "slot": "Weapon",
            "members": 14,
            "bonus": 10,
            "effect": new GameText("+{% All Stat"),
            "displayName": undefined
        }),
        new ItemSetBase(152, <ItemSetModel>{
            "key": "Godshard:EquipmentHats106",
            "item": "EquipmentHats106",
            "setName": "Godshard",
            "slot": "Armour",
            "members": 14,
            "bonus": 15,
            "effect": new GameText("}x Higher Winners Bonuses from Summoning"),
            "displayName": undefined
        }),
        new ItemSetBase(153, <ItemSetModel>{
            "key": "Godshard:EquipmentShirts38",
            "item": "EquipmentShirts38",
            "setName": "Godshard",
            "slot": "Armour",
            "members": 14,
            "bonus": 15,
            "effect": new GameText("}x Higher Winners Bonuses from Summoning"),
            "displayName": undefined
        }),
        new ItemSetBase(154, <ItemSetModel>{
            "key": "Godshard:EquipmentPants30",
            "item": "EquipmentPants30",
            "setName": "Godshard",
            "slot": "Armour",
            "members": 14,
            "bonus": 15,
            "effect": new GameText("}x Higher Winners Bonuses from Summoning"),
            "displayName": undefined
        }),
        new ItemSetBase(155, <ItemSetModel>{
            "key": "Godshard:EquipmentShoes38",
            "item": "EquipmentShoes38",
            "setName": "Godshard",
            "slot": "Armour",
            "members": 14,
            "bonus": 15,
            "effect": new GameText("}x Higher Winners Bonuses from Summoning"),
            "displayName": undefined
        }),
        new ItemSetBase(156, <ItemSetModel>{
            "key": "Godshard:EquipmentTools15",
            "item": "EquipmentTools15",
            "setName": "Godshard",
            "slot": "Tool",
            "members": 14,
            "bonus": 15,
            "effect": new GameText("}x Higher Winners Bonuses from Summoning"),
            "displayName": undefined
        }),
        new ItemSetBase(157, <ItemSetModel>{
            "key": "Godshard:EquipmentToolsHatchet10",
            "item": "EquipmentToolsHatchet10",
            "setName": "Godshard",
            "slot": "Tool",
            "members": 14,
            "bonus": 15,
            "effect": new GameText("}x Higher Winners Bonuses from Summoning"),
            "displayName": undefined
        }),
        new ItemSetBase(158, <ItemSetModel>{
            "key": "Godshard:FishingRod12",
            "item": "FishingRod12",
            "setName": "Godshard",
            "slot": "Tool",
            "members": 14,
            "bonus": 15,
            "effect": new GameText("}x Higher Winners Bonuses from Summoning"),
            "displayName": undefined
        }),
        new ItemSetBase(159, <ItemSetModel>{
            "key": "Godshard:CatchingNet12",
            "item": "CatchingNet12",
            "setName": "Godshard",
            "slot": "Tool",
            "members": 14,
            "bonus": 15,
            "effect": new GameText("}x Higher Winners Bonuses from Summoning"),
            "displayName": undefined
        }),
        new ItemSetBase(160, <ItemSetModel>{
            "key": "Godshard:TrapBoxSet10",
            "item": "TrapBoxSet10",
            "setName": "Godshard",
            "slot": "Tool",
            "members": 14,
            "bonus": 15,
            "effect": new GameText("}x Higher Winners Bonuses from Summoning"),
            "displayName": undefined
        }),
        new ItemSetBase(161, <ItemSetModel>{
            "key": "Godshard:WorshipSkull11",
            "item": "WorshipSkull11",
            "setName": "Godshard",
            "slot": "Tool",
            "members": 14,
            "bonus": 15,
            "effect": new GameText("}x Higher Winners Bonuses from Summoning"),
            "displayName": undefined
        }),
        new ItemSetBase(162, <ItemSetModel>{
            "key": "Godshard:EquipmentPunching11",
            "item": "EquipmentPunching11",
            "setName": "Godshard",
            "slot": "Weapon",
            "members": 14,
            "bonus": 15,
            "effect": new GameText("}x Higher Winners Bonuses from Summoning"),
            "displayName": undefined
        }),
        new ItemSetBase(163, <ItemSetModel>{
            "key": "Godshard:EquipmentSword9",
            "item": "EquipmentSword9",
            "setName": "Godshard",
            "slot": "Weapon",
            "members": 14,
            "bonus": 15,
            "effect": new GameText("}x Higher Winners Bonuses from Summoning"),
            "displayName": undefined
        }),
        new ItemSetBase(164, <ItemSetModel>{
            "key": "Godshard:EquipmentBows14",
            "item": "EquipmentBows14",
            "setName": "Godshard",
            "slot": "Weapon",
            "members": 14,
            "bonus": 15,
            "effect": new GameText("}x Higher Winners Bonuses from Summoning"),
            "displayName": undefined
        }),
        new ItemSetBase(165, <ItemSetModel>{
            "key": "Godshard:EquipmentWands13",
            "item": "EquipmentWands13",
            "setName": "Godshard",
            "slot": "Weapon",
            "members": 14,
            "bonus": 15,
            "effect": new GameText("}x Higher Winners Bonuses from Summoning"),
            "displayName": undefined
        }),
        new ItemSetBase(166, <ItemSetModel>{
            "key": "Emperor:EquipmentHats119",
            "item": "EquipmentHats119",
            "setName": "Emperor",
            "slot": "Armour",
            "members": 7,
            "bonus": 20,
            "effect": new GameText("Ribbons and Exalted Stamps give }x more multi"),
            "displayName": undefined
        }),
        new ItemSetBase(167, <ItemSetModel>{
            "key": "Emperor:EquipmentShirts39",
            "item": "EquipmentShirts39",
            "setName": "Emperor",
            "slot": "Armour",
            "members": 7,
            "bonus": 20,
            "effect": new GameText("Ribbons and Exalted Stamps give }x more multi"),
            "displayName": undefined
        }),
        new ItemSetBase(168, <ItemSetModel>{
            "key": "Emperor:EquipmentPants31",
            "item": "EquipmentPants31",
            "setName": "Emperor",
            "slot": "Armour",
            "members": 7,
            "bonus": 20,
            "effect": new GameText("Ribbons and Exalted Stamps give }x more multi"),
            "displayName": undefined
        }),
        new ItemSetBase(169, <ItemSetModel>{
            "key": "Emperor:EquipmentShoes40",
            "item": "EquipmentShoes40",
            "setName": "Emperor",
            "slot": "Armour",
            "members": 7,
            "bonus": 20,
            "effect": new GameText("Ribbons and Exalted Stamps give }x more multi"),
            "displayName": undefined
        }),
        new ItemSetBase(170, <ItemSetModel>{
            "key": "Emperor:EquipmentRings36",
            "item": "EquipmentRings36",
            "setName": "Emperor",
            "slot": "Armour",
            "members": 7,
            "bonus": 20,
            "effect": new GameText("Ribbons and Exalted Stamps give }x more multi"),
            "displayName": undefined
        }),
        new ItemSetBase(171, <ItemSetModel>{
            "key": "Emperor:EquipmentPendant35",
            "item": "EquipmentPendant35",
            "setName": "Emperor",
            "slot": "Armour",
            "members": 7,
            "bonus": 20,
            "effect": new GameText("Ribbons and Exalted Stamps give }x more multi"),
            "displayName": undefined
        }),
        new ItemSetBase(172, <ItemSetModel>{
            "key": "Emperor:EquipmentCape17",
            "item": "EquipmentCape17",
            "setName": "Emperor",
            "slot": "Armour",
            "members": 7,
            "bonus": 20,
            "effect": new GameText("Ribbons and Exalted Stamps give }x more multi"),
            "displayName": undefined
        }),
        new ItemSetBase(173, <ItemSetModel>{
            "key": "Prehistoric:EquipmentHats123",
            "item": "EquipmentHats123",
            "setName": "Prehistoric",
            "slot": "Armour",
            "members": 14,
            "bonus": 100,
            "effect": new GameText("}x EXP Gain in all World 7 Skills"),
            "displayName": undefined
        }),
        new ItemSetBase(174, <ItemSetModel>{
            "key": "Prehistoric:EquipmentShirts41",
            "item": "EquipmentShirts41",
            "setName": "Prehistoric",
            "slot": "Armour",
            "members": 14,
            "bonus": 100,
            "effect": new GameText("}x EXP Gain in all World 7 Skills"),
            "displayName": undefined
        }),
        new ItemSetBase(175, <ItemSetModel>{
            "key": "Prehistoric:EquipmentPants32",
            "item": "EquipmentPants32",
            "setName": "Prehistoric",
            "slot": "Armour",
            "members": 14,
            "bonus": 100,
            "effect": new GameText("}x EXP Gain in all World 7 Skills"),
            "displayName": undefined
        }),
        new ItemSetBase(176, <ItemSetModel>{
            "key": "Prehistoric:EquipmentShoes41",
            "item": "EquipmentShoes41",
            "setName": "Prehistoric",
            "slot": "Armour",
            "members": 14,
            "bonus": 100,
            "effect": new GameText("}x EXP Gain in all World 7 Skills"),
            "displayName": undefined
        }),
        new ItemSetBase(177, <ItemSetModel>{
            "key": "Prehistoric:EquipmentTools16",
            "item": "EquipmentTools16",
            "setName": "Prehistoric",
            "slot": "Tool",
            "members": 14,
            "bonus": 100,
            "effect": new GameText("}x EXP Gain in all World 7 Skills"),
            "displayName": undefined
        }),
        new ItemSetBase(178, <ItemSetModel>{
            "key": "Prehistoric:EquipmentToolsHatchet13",
            "item": "EquipmentToolsHatchet13",
            "setName": "Prehistoric",
            "slot": "Tool",
            "members": 14,
            "bonus": 100,
            "effect": new GameText("}x EXP Gain in all World 7 Skills"),
            "displayName": undefined
        }),
        new ItemSetBase(179, <ItemSetModel>{
            "key": "Prehistoric:FishingRod13",
            "item": "FishingRod13",
            "setName": "Prehistoric",
            "slot": "Tool",
            "members": 14,
            "bonus": 100,
            "effect": new GameText("}x EXP Gain in all World 7 Skills"),
            "displayName": undefined
        }),
        new ItemSetBase(180, <ItemSetModel>{
            "key": "Prehistoric:CatchingNet13",
            "item": "CatchingNet13",
            "setName": "Prehistoric",
            "slot": "Tool",
            "members": 14,
            "bonus": 100,
            "effect": new GameText("}x EXP Gain in all World 7 Skills"),
            "displayName": undefined
        }),
        new ItemSetBase(181, <ItemSetModel>{
            "key": "Prehistoric:TrapBoxSet11",
            "item": "TrapBoxSet11",
            "setName": "Prehistoric",
            "slot": "Tool",
            "members": 14,
            "bonus": 100,
            "effect": new GameText("}x EXP Gain in all World 7 Skills"),
            "displayName": undefined
        }),
        new ItemSetBase(182, <ItemSetModel>{
            "key": "Prehistoric:WorshipSkull12",
            "item": "WorshipSkull12",
            "setName": "Prehistoric",
            "slot": "Tool",
            "members": 14,
            "bonus": 100,
            "effect": new GameText("}x EXP Gain in all World 7 Skills"),
            "displayName": undefined
        }),
        new ItemSetBase(183, <ItemSetModel>{
            "key": "Prehistoric:EquipmentPunching12",
            "item": "EquipmentPunching12",
            "setName": "Prehistoric",
            "slot": "Weapon",
            "members": 14,
            "bonus": 100,
            "effect": new GameText("}x EXP Gain in all World 7 Skills"),
            "displayName": undefined
        }),
        new ItemSetBase(184, <ItemSetModel>{
            "key": "Prehistoric:EquipmentSword10",
            "item": "EquipmentSword10",
            "setName": "Prehistoric",
            "slot": "Weapon",
            "members": 14,
            "bonus": 100,
            "effect": new GameText("}x EXP Gain in all World 7 Skills"),
            "displayName": undefined
        }),
        new ItemSetBase(185, <ItemSetModel>{
            "key": "Prehistoric:EquipmentBows15",
            "item": "EquipmentBows15",
            "setName": "Prehistoric",
            "slot": "Weapon",
            "members": 14,
            "bonus": 100,
            "effect": new GameText("}x EXP Gain in all World 7 Skills"),
            "displayName": undefined
        }),
        new ItemSetBase(186, <ItemSetModel>{
            "key": "Prehistoric:EquipmentWands14",
            "item": "EquipmentWands14",
            "setName": "Prehistoric",
            "slot": "Weapon",
            "members": 14,
            "bonus": 100,
            "effect": new GameText("}x EXP Gain in all World 7 Skills"),
            "displayName": undefined
        }),
        new ItemSetBase(187, <ItemSetModel>{
            "key": "Secret:EquipmentHats61",
            "item": "EquipmentHats61",
            "setName": "Secret",
            "slot": "Armour",
            "members": 5,
            "bonus": 25,
            "effect": new GameText("}x Gold Food effect"),
            "displayName": undefined
        }),
        new ItemSetBase(188, <ItemSetModel>{
            "key": "Secret:EquipmentPunching11",
            "item": "EquipmentPunching11",
            "setName": "Secret",
            "slot": "Armour",
            "members": 5,
            "bonus": 25,
            "effect": new GameText("}x Gold Food effect"),
            "displayName": undefined
        }),
        new ItemSetBase(189, <ItemSetModel>{
            "key": "Secret:EquipmentShirts31",
            "item": "EquipmentShirts31",
            "setName": "Secret",
            "slot": "Armour",
            "members": 5,
            "bonus": 25,
            "effect": new GameText("}x Gold Food effect"),
            "displayName": undefined
        }),
        new ItemSetBase(190, <ItemSetModel>{
            "key": "Secret:Trophy3",
            "item": "Trophy3",
            "setName": "Secret",
            "slot": "Armour",
            "members": 5,
            "bonus": 25,
            "effect": new GameText("}x Gold Food effect"),
            "displayName": undefined
        }),
        new ItemSetBase(191, <ItemSetModel>{
            "key": "Secret:EquipmentNametag4",
            "item": "EquipmentNametag4",
            "setName": "Secret",
            "slot": "Armour",
            "members": 5,
            "bonus": 25,
            "effect": new GameText("}x Gold Food effect"),
            "displayName": undefined
        })    
]
}
