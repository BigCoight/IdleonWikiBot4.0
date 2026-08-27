import { ItemSetModel } from '../model/itemSetModel';

export class ItemSetBase { constructor(public index: number, public data: ItemSetModel) { } }



export const initItemSetRepo = () => {
    return [    
        new ItemSetBase(0, <ItemSetModel>{
            "item": "EquipmentHats6",
            "setName": "Green",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(1, <ItemSetModel>{
            "item": "EquipmentHats11",
            "setName": "Grey",
            "members": 7,
            "displayName": undefined
        }),
        new ItemSetBase(2, <ItemSetModel>{
            "item": "EquipmentHats17",
            "setName": "Copper",
            "members": 9,
            "displayName": undefined
        }),
        new ItemSetBase(3, <ItemSetModel>{
            "item": "EquipmentHats18",
            "setName": "Iron",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(4, <ItemSetModel>{
            "item": "EquipmentHats28",
            "setName": "Gold",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(5, <ItemSetModel>{
            "item": "EquipmentHats22",
            "setName": "Amarok",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(6, <ItemSetModel>{
            "item": "EquipmentHats19",
            "setName": "Platinum",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(7, <ItemSetModel>{
            "item": "EquipmentHats53",
            "setName": "Dementia",
            "members": 26,
            "displayName": undefined
        }),
        new ItemSetBase(8, <ItemSetModel>{
            "item": "EquipmentHats52",
            "setName": "Efaunt",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(9, <ItemSetModel>{
            "item": "EquipmentHats54",
            "setName": "Void",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(10, <ItemSetModel>{
            "item": "EquipmentHats68",
            "setName": "Chizoar",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(11, <ItemSetModel>{
            "item": "EquipmentHats70",
            "setName": "Lustre",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(12, <ItemSetModel>{
            "item": "EquipmentHats71",
            "setName": "Diabolical",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(13, <ItemSetModel>{
            "item": "EquipmentHats77",
            "setName": "Magma",
            "members": 7,
            "displayName": undefined
        }),
        new ItemSetBase(14, <ItemSetModel>{
            "item": "EquipmentHats105",
            "setName": "Marbiglass",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(15, <ItemSetModel>{
            "item": "EquipmentHats119",
            "setName": "Emperor",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(16, <ItemSetModel>{
            "item": "EquipmentHats123",
            "setName": "Prehistoric",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(17, <ItemSetModel>{
            "item": "EquipmentHats2",
            "setName": "Royal",
            "members": 7,
            "displayName": undefined
        }),
        new ItemSetBase(18, <ItemSetModel>{
            "item": "EquipmentPunching1",
            "setName": "Boxing",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(19, <ItemSetModel>{
            "item": "EquipmentPunching3",
            "setName": "Bandage",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(20, <ItemSetModel>{
            "item": "EquipmentPunching4",
            "setName": "Uninflated",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(21, <ItemSetModel>{
            "item": "EquipmentPunching5",
            "setName": "Eclectic",
            "members": 11,
            "displayName": undefined
        }),
        new ItemSetBase(22, <ItemSetModel>{
            "item": "EquipmentPunching7",
            "setName": "Diabolical",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(23, <ItemSetModel>{
            "item": "EquipmentPunching8",
            "setName": "Molten",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(24, <ItemSetModel>{
            "item": "TestObj1",
            "setName": "Wooden",
            "members": 15,
            "displayName": undefined
        }),
        new ItemSetBase(25, <ItemSetModel>{
            "item": "TestObj7",
            "setName": "Steel",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(26, <ItemSetModel>{
            "item": "TestObj3",
            "setName": "Royal",
            "members": 7,
            "displayName": undefined
        }),
        new ItemSetBase(27, <ItemSetModel>{
            "item": "EquipmentSword1",
            "setName": "Enforced",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(28, <ItemSetModel>{
            "item": "EquipmentSword3",
            "setName": "Deuscythe",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(29, <ItemSetModel>{
            "item": "EquipmentSword5",
            "setName": "Diabolical",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(30, <ItemSetModel>{
            "item": "EquipmentSword6",
            "setName": "Magma",
            "members": 7,
            "displayName": undefined
        }),
        new ItemSetBase(31, <ItemSetModel>{
            "item": "TestObj9",
            "setName": "Emerald",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(32, <ItemSetModel>{
            "item": "EquipmentWeapons1",
            "setName": "Iron",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(33, <ItemSetModel>{
            "item": "TestObj2",
            "setName": "Steel",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(34, <ItemSetModel>{
            "item": "EquipmentBows1",
            "setName": "Wooden",
            "members": 15,
            "displayName": undefined
        }),
        new ItemSetBase(35, <ItemSetModel>{
            "item": "EquipmentBows3",
            "setName": "Birch",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(36, <ItemSetModel>{
            "item": "EquipmentBows5",
            "setName": "Spiked",
            "members": 7,
            "displayName": undefined
        }),
        new ItemSetBase(37, <ItemSetModel>{
            "item": "EquipmentBows7",
            "setName": "Blizzard",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(38, <ItemSetModel>{
            "item": "EquipmentBows8",
            "setName": "Blackhole",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(39, <ItemSetModel>{
            "item": "EquipmentBows10",
            "setName": "Diabolical",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(40, <ItemSetModel>{
            "item": "EquipmentWands1",
            "setName": "Gnarled",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(41, <ItemSetModel>{
            "item": "EquipmentWands2",
            "setName": "Quarterstaff",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(42, <ItemSetModel>{
            "item": "EquipmentWands5",
            "setName": "Starlight",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(43, <ItemSetModel>{
            "item": "EquipmentWands6",
            "setName": "Crows",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(44, <ItemSetModel>{
            "item": "EquipmentWands3",
            "setName": "Spriggly",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(45, <ItemSetModel>{
            "item": "EquipmentWands7",
            "setName": "Grey",
            "members": 7,
            "displayName": undefined
        }),
        new ItemSetBase(46, <ItemSetModel>{
            "item": "EquipmentWands9",
            "setName": "Diabolical",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(47, <ItemSetModel>{
            "item": "EquipmentShirts24",
            "setName": "Green",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(48, <ItemSetModel>{
            "item": "EquipmentShirts7",
            "setName": "Molten",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(49, <ItemSetModel>{
            "item": "EquipmentShirts11",
            "setName": "Copper",
            "members": 9,
            "displayName": undefined
        }),
        new ItemSetBase(50, <ItemSetModel>{
            "item": "EquipmentShirts12",
            "setName": "Iron",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(51, <ItemSetModel>{
            "item": "EquipmentShirts13",
            "setName": "Gold",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(52, <ItemSetModel>{
            "item": "EquipmentShirts18",
            "setName": "Amarok",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(53, <ItemSetModel>{
            "item": "EquipmentShirts14",
            "setName": "Platinum",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(54, <ItemSetModel>{
            "item": "EquipmentShirts15",
            "setName": "Dementia",
            "members": 26,
            "displayName": undefined
        }),
        new ItemSetBase(55, <ItemSetModel>{
            "item": "EquipmentShirts26",
            "setName": "Efaunt",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(56, <ItemSetModel>{
            "item": "EquipmentShirts27",
            "setName": "Void",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(57, <ItemSetModel>{
            "item": "EquipmentShirts6",
            "setName": "Chizoar",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(58, <ItemSetModel>{
            "item": "EquipmentShirts32",
            "setName": "Lustre",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(59, <ItemSetModel>{
            "item": "EquipmentShirts33",
            "setName": "Diabolical",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(60, <ItemSetModel>{
            "item": "EquipmentShirts35",
            "setName": "Magma",
            "members": 7,
            "displayName": undefined
        }),
        new ItemSetBase(61, <ItemSetModel>{
            "item": "EquipmentShirts37",
            "setName": "Marbiglass",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(62, <ItemSetModel>{
            "item": "EquipmentShirts39",
            "setName": "Emperor",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(63, <ItemSetModel>{
            "item": "EquipmentShirts41",
            "setName": "Prehistoric",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(64, <ItemSetModel>{
            "item": "EquipmentPants2",
            "setName": "Copper",
            "members": 9,
            "displayName": undefined
        }),
        new ItemSetBase(65, <ItemSetModel>{
            "item": "EquipmentPants3",
            "setName": "Iron",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(66, <ItemSetModel>{
            "item": "EquipmentPants4",
            "setName": "Gold",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(67, <ItemSetModel>{
            "item": "EquipmentPants17",
            "setName": "Amarok",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(68, <ItemSetModel>{
            "item": "EquipmentPants5",
            "setName": "Platinum",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(69, <ItemSetModel>{
            "item": "EquipmentPants6",
            "setName": "Dementia",
            "members": 26,
            "displayName": undefined
        }),
        new ItemSetBase(70, <ItemSetModel>{
            "item": "EquipmentPants20",
            "setName": "Efaunt",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(71, <ItemSetModel>{
            "item": "EquipmentPants21",
            "setName": "Void",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(72, <ItemSetModel>{
            "item": "EquipmentPants7",
            "setName": "Gilded",
            "members": 5,
            "displayName": undefined
        }),
        new ItemSetBase(73, <ItemSetModel>{
            "item": "EquipmentPants9",
            "setName": "Chizoar",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(74, <ItemSetModel>{
            "item": "EquipmentPants24",
            "setName": "Lustre",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(75, <ItemSetModel>{
            "item": "EquipmentPants25",
            "setName": "Diabolical",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(76, <ItemSetModel>{
            "item": "EquipmentPants26",
            "setName": "Magma",
            "members": 7,
            "displayName": undefined
        }),
        new ItemSetBase(77, <ItemSetModel>{
            "item": "EquipmentPants27",
            "setName": "Spiked",
            "members": 7,
            "displayName": undefined
        }),
        new ItemSetBase(78, <ItemSetModel>{
            "item": "EquipmentPants29",
            "setName": "Marbiglass",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(79, <ItemSetModel>{
            "item": "EquipmentPants31",
            "setName": "Emperor",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(80, <ItemSetModel>{
            "item": "EquipmentPants32",
            "setName": "Prehistoric",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(81, <ItemSetModel>{
            "item": "EquipmentShoes1",
            "setName": "Copper",
            "members": 9,
            "displayName": undefined
        }),
        new ItemSetBase(82, <ItemSetModel>{
            "item": "EquipmentShoes15",
            "setName": "Iron",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(83, <ItemSetModel>{
            "item": "EquipmentShoes3",
            "setName": "Gold",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(84, <ItemSetModel>{
            "item": "EquipmentShoes20",
            "setName": "Amarok",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(85, <ItemSetModel>{
            "item": "EquipmentShoes4",
            "setName": "Platinum",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(86, <ItemSetModel>{
            "item": "EquipmentShoes5",
            "setName": "Dementia",
            "members": 26,
            "displayName": undefined
        }),
        new ItemSetBase(87, <ItemSetModel>{
            "item": "EquipmentShoes22",
            "setName": "Void",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(88, <ItemSetModel>{
            "item": "EquipmentShoes23",
            "setName": "Chizoar",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(89, <ItemSetModel>{
            "item": "EquipmentShoes24",
            "setName": "Lustre",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(90, <ItemSetModel>{
            "item": "EquipmentShoes25",
            "setName": "Diabolical",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(91, <ItemSetModel>{
            "item": "EquipmentShoes35",
            "setName": "Magma",
            "members": 7,
            "displayName": undefined
        }),
        new ItemSetBase(92, <ItemSetModel>{
            "item": "EquipmentShoes37",
            "setName": "Marbiglass",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(93, <ItemSetModel>{
            "item": "EquipmentShoes40",
            "setName": "Emperor",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(94, <ItemSetModel>{
            "item": "EquipmentShoes41",
            "setName": "Prehistoric",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(95, <ItemSetModel>{
            "item": "EquipmentPendant7",
            "setName": "Lava",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(96, <ItemSetModel>{
            "item": "EquipmentPendant15",
            "setName": "Lucky",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(97, <ItemSetModel>{
            "item": "EquipmentPendant33",
            "setName": "Emerald",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(98, <ItemSetModel>{
            "item": "EquipmentRings1",
            "setName": "Gold",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(99, <ItemSetModel>{
            "item": "EquipmentRings2",
            "setName": "Copper",
            "members": 9,
            "displayName": undefined
        }),
        new ItemSetBase(100, <ItemSetModel>{
            "item": "EquipmentRings3",
            "setName": "Steel",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(101, <ItemSetModel>{
            "item": "EquipmentRings13",
            "setName": "Silver",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(102, <ItemSetModel>{
            "item": "EquipmentRings16",
            "setName": "Efaunt",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(103, <ItemSetModel>{
            "item": "EquipmentRings34",
            "setName": "Magma",
            "members": 7,
            "displayName": undefined
        }),
        new ItemSetBase(104, <ItemSetModel>{
            "item": "EquipmentRingsChat8",
            "setName": "Lava",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(105, <ItemSetModel>{
            "item": "EquipmentRingsChat13",
            "setName": "Bronze",
            "members": 20,
            "displayName": undefined
        }),
        new ItemSetBase(106, <ItemSetModel>{
            "item": "EquipmentRingsChat14",
            "setName": "Silver",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(107, <ItemSetModel>{
            "item": "EquipmentRingsChat15",
            "setName": "Gold",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(108, <ItemSetModel>{
            "item": "EquipmentCape1",
            "setName": "Lava",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(109, <ItemSetModel>{
            "item": "EquipmentCape4",
            "setName": "Gilded",
            "members": 5,
            "displayName": undefined
        }),
        new ItemSetBase(110, <ItemSetModel>{
            "item": "EquipmentCape7",
            "setName": "Molten",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(111, <ItemSetModel>{
            "item": "EquipmentCape8",
            "setName": "Giant",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(112, <ItemSetModel>{
            "item": "EquipmentCape9",
            "setName": "Giant",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(113, <ItemSetModel>{
            "item": "EquipmentCape10",
            "setName": "Giant",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(114, <ItemSetModel>{
            "item": "EquipmentCape15",
            "setName": "Giant",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(115, <ItemSetModel>{
            "item": "EquipmentCape17",
            "setName": "Gilded",
            "members": 5,
            "displayName": undefined
        }),
        new ItemSetBase(116, <ItemSetModel>{
            "item": "ObolHyper0",
            "setName": "Hyper",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(117, <ItemSetModel>{
            "item": "ObolHyper1",
            "setName": "Hyper",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(118, <ItemSetModel>{
            "item": "ObolHyper2",
            "setName": "Hyper",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(119, <ItemSetModel>{
            "item": "ObolHyper3",
            "setName": "Hyper",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(120, <ItemSetModel>{
            "item": "ObolHyperB0",
            "setName": "Hyper",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(121, <ItemSetModel>{
            "item": "ObolHyperB1",
            "setName": "Hyper",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(122, <ItemSetModel>{
            "item": "ObolHyperB2",
            "setName": "Hyper",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(123, <ItemSetModel>{
            "item": "ObolHyperB3",
            "setName": "Hyper",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(124, <ItemSetModel>{
            "item": "ObolBronze0",
            "setName": "Bronze",
            "members": 20,
            "displayName": undefined
        }),
        new ItemSetBase(125, <ItemSetModel>{
            "item": "ObolSilver0",
            "setName": "Silver",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(126, <ItemSetModel>{
            "item": "ObolGold0",
            "setName": "Gold",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(127, <ItemSetModel>{
            "item": "ObolPlatinum0",
            "setName": "Platinum",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(128, <ItemSetModel>{
            "item": "ObolPink0",
            "setName": "Dementia",
            "members": 26,
            "displayName": undefined
        }),
        new ItemSetBase(129, <ItemSetModel>{
            "item": "ObolBronze1",
            "setName": "Bronze",
            "members": 20,
            "displayName": undefined
        }),
        new ItemSetBase(130, <ItemSetModel>{
            "item": "ObolSilver1",
            "setName": "Silver",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(131, <ItemSetModel>{
            "item": "ObolGold1",
            "setName": "Gold",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(132, <ItemSetModel>{
            "item": "ObolPlatinum1",
            "setName": "Platinum",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(133, <ItemSetModel>{
            "item": "ObolPink1",
            "setName": "Dementia",
            "members": 26,
            "displayName": undefined
        }),
        new ItemSetBase(134, <ItemSetModel>{
            "item": "ObolBronze2",
            "setName": "Bronze",
            "members": 20,
            "displayName": undefined
        }),
        new ItemSetBase(135, <ItemSetModel>{
            "item": "ObolSilver2",
            "setName": "Silver",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(136, <ItemSetModel>{
            "item": "ObolGold2",
            "setName": "Gold",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(137, <ItemSetModel>{
            "item": "ObolPlatinum2",
            "setName": "Platinum",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(138, <ItemSetModel>{
            "item": "ObolPink2",
            "setName": "Dementia",
            "members": 26,
            "displayName": undefined
        }),
        new ItemSetBase(139, <ItemSetModel>{
            "item": "ObolBronze3",
            "setName": "Bronze",
            "members": 20,
            "displayName": undefined
        }),
        new ItemSetBase(140, <ItemSetModel>{
            "item": "ObolSilver3",
            "setName": "Silver",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(141, <ItemSetModel>{
            "item": "ObolGold3",
            "setName": "Gold",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(142, <ItemSetModel>{
            "item": "ObolPlatinum3",
            "setName": "Platinum",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(143, <ItemSetModel>{
            "item": "ObolPink3",
            "setName": "Dementia",
            "members": 26,
            "displayName": undefined
        }),
        new ItemSetBase(144, <ItemSetModel>{
            "item": "ObolBronzeDamage",
            "setName": "Bronze",
            "members": 20,
            "displayName": undefined
        }),
        new ItemSetBase(145, <ItemSetModel>{
            "item": "ObolSilverDamage",
            "setName": "Silver",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(146, <ItemSetModel>{
            "item": "ObolGoldDamage",
            "setName": "Golden",
            "members": 17,
            "displayName": undefined
        }),
        new ItemSetBase(147, <ItemSetModel>{
            "item": "ObolPlatinumDamage",
            "setName": "Platinum",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(148, <ItemSetModel>{
            "item": "ObolPinkDamage",
            "setName": "Dementia",
            "members": 26,
            "displayName": undefined
        }),
        new ItemSetBase(149, <ItemSetModel>{
            "item": "ObolPlatinumSpeed",
            "setName": "Platinum",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(150, <ItemSetModel>{
            "item": "ObolSilverMoney",
            "setName": "Silver",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(151, <ItemSetModel>{
            "item": "ObolGoldMoney",
            "setName": "Golden",
            "members": 17,
            "displayName": undefined
        }),
        new ItemSetBase(152, <ItemSetModel>{
            "item": "ObolBronzeMining",
            "setName": "Bronze",
            "members": 20,
            "displayName": undefined
        }),
        new ItemSetBase(153, <ItemSetModel>{
            "item": "ObolSilverMining",
            "setName": "Silver",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(154, <ItemSetModel>{
            "item": "ObolGoldMining",
            "setName": "Golden",
            "members": 17,
            "displayName": undefined
        }),
        new ItemSetBase(155, <ItemSetModel>{
            "item": "ObolPlatinumMining",
            "setName": "Platinum",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(156, <ItemSetModel>{
            "item": "ObolPinkMining",
            "setName": "Dementia",
            "members": 26,
            "displayName": undefined
        }),
        new ItemSetBase(157, <ItemSetModel>{
            "item": "ObolBronzeChoppin",
            "setName": "Bronze",
            "members": 20,
            "displayName": undefined
        }),
        new ItemSetBase(158, <ItemSetModel>{
            "item": "ObolSilverChoppin",
            "setName": "Silver",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(159, <ItemSetModel>{
            "item": "ObolGoldChoppin",
            "setName": "Golden",
            "members": 17,
            "displayName": undefined
        }),
        new ItemSetBase(160, <ItemSetModel>{
            "item": "ObolPlatinumChoppin",
            "setName": "Platinum",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(161, <ItemSetModel>{
            "item": "ObolPinkChoppin",
            "setName": "Dementia",
            "members": 26,
            "displayName": undefined
        }),
        new ItemSetBase(162, <ItemSetModel>{
            "item": "ObolBronzeFishing",
            "setName": "Bronze",
            "members": 20,
            "displayName": undefined
        }),
        new ItemSetBase(163, <ItemSetModel>{
            "item": "ObolSilverFishing",
            "setName": "Silver",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(164, <ItemSetModel>{
            "item": "ObolGoldFishing",
            "setName": "Golden",
            "members": 17,
            "displayName": undefined
        }),
        new ItemSetBase(165, <ItemSetModel>{
            "item": "ObolPlatinumFishing",
            "setName": "Platinum",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(166, <ItemSetModel>{
            "item": "ObolPinkFishing",
            "setName": "Dementia",
            "members": 26,
            "displayName": undefined
        }),
        new ItemSetBase(167, <ItemSetModel>{
            "item": "ObolBronzeCatching",
            "setName": "Bronze",
            "members": 20,
            "displayName": undefined
        }),
        new ItemSetBase(168, <ItemSetModel>{
            "item": "ObolSilverCatching",
            "setName": "Silver",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(169, <ItemSetModel>{
            "item": "ObolGoldCatching",
            "setName": "Golden",
            "members": 17,
            "displayName": undefined
        }),
        new ItemSetBase(170, <ItemSetModel>{
            "item": "ObolPlatinumCatching",
            "setName": "Platinum",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(171, <ItemSetModel>{
            "item": "ObolPinkCatching",
            "setName": "Dementia",
            "members": 26,
            "displayName": undefined
        }),
        new ItemSetBase(172, <ItemSetModel>{
            "item": "ObolSilverLuck",
            "setName": "Silver",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(173, <ItemSetModel>{
            "item": "ObolGoldLuck",
            "setName": "Golden",
            "members": 17,
            "displayName": undefined
        }),
        new ItemSetBase(174, <ItemSetModel>{
            "item": "ObolPlatinumLuck",
            "setName": "Platinum",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(175, <ItemSetModel>{
            "item": "ObolPinkLuck",
            "setName": "Dementia",
            "members": 26,
            "displayName": undefined
        }),
        new ItemSetBase(176, <ItemSetModel>{
            "item": "ObolBronzePop",
            "setName": "Bronze",
            "members": 20,
            "displayName": undefined
        }),
        new ItemSetBase(177, <ItemSetModel>{
            "item": "ObolSilverPop",
            "setName": "Silver",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(178, <ItemSetModel>{
            "item": "ObolGoldPop",
            "setName": "Golden",
            "members": 17,
            "displayName": undefined
        }),
        new ItemSetBase(179, <ItemSetModel>{
            "item": "ObolPlatinumPop",
            "setName": "Platinum",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(180, <ItemSetModel>{
            "item": "ObolPinkPop",
            "setName": "Dementia",
            "members": 26,
            "displayName": undefined
        }),
        new ItemSetBase(181, <ItemSetModel>{
            "item": "ObolBronzeKill",
            "setName": "Bronze",
            "members": 20,
            "displayName": undefined
        }),
        new ItemSetBase(182, <ItemSetModel>{
            "item": "ObolSilverKill",
            "setName": "Silver",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(183, <ItemSetModel>{
            "item": "ObolGoldKill",
            "setName": "Golden",
            "members": 17,
            "displayName": undefined
        }),
        new ItemSetBase(184, <ItemSetModel>{
            "item": "ObolPlatinumKill",
            "setName": "Platinum",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(185, <ItemSetModel>{
            "item": "ObolPinkKill",
            "setName": "Dementia",
            "members": 26,
            "displayName": undefined
        }),
        new ItemSetBase(186, <ItemSetModel>{
            "item": "ObolBronzeEXP",
            "setName": "Bronze",
            "members": 20,
            "displayName": undefined
        }),
        new ItemSetBase(187, <ItemSetModel>{
            "item": "ObolSilverEXP",
            "setName": "Silver",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(188, <ItemSetModel>{
            "item": "ObolGoldEXP",
            "setName": "Golden",
            "members": 17,
            "displayName": undefined
        }),
        new ItemSetBase(189, <ItemSetModel>{
            "item": "ObolPlatinumEXP",
            "setName": "Platinum",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(190, <ItemSetModel>{
            "item": "ObolPinkEXP",
            "setName": "Dementia",
            "members": 26,
            "displayName": undefined
        }),
        new ItemSetBase(191, <ItemSetModel>{
            "item": "ObolBronzeCard",
            "setName": "Bronze",
            "members": 20,
            "displayName": undefined
        }),
        new ItemSetBase(192, <ItemSetModel>{
            "item": "ObolSilverCard",
            "setName": "Silver",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(193, <ItemSetModel>{
            "item": "ObolGoldCard",
            "setName": "Golden",
            "members": 17,
            "displayName": undefined
        }),
        new ItemSetBase(194, <ItemSetModel>{
            "item": "ObolPlatinumCard",
            "setName": "Platinum",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(195, <ItemSetModel>{
            "item": "ObolPinkCard",
            "setName": "Dementia",
            "members": 26,
            "displayName": undefined
        }),
        new ItemSetBase(196, <ItemSetModel>{
            "item": "ObolBronzeDef",
            "setName": "Bronze",
            "members": 20,
            "displayName": undefined
        }),
        new ItemSetBase(197, <ItemSetModel>{
            "item": "ObolSilverDef",
            "setName": "Silver",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(198, <ItemSetModel>{
            "item": "ObolGoldDef",
            "setName": "Golden",
            "members": 17,
            "displayName": undefined
        }),
        new ItemSetBase(199, <ItemSetModel>{
            "item": "ObolPlatinumDef",
            "setName": "Platinum",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(200, <ItemSetModel>{
            "item": "ObolPinkDef",
            "setName": "Dementia",
            "members": 26,
            "displayName": undefined
        }),
        new ItemSetBase(201, <ItemSetModel>{
            "item": "ObolBronzeTrapping",
            "setName": "Bronze",
            "members": 20,
            "displayName": undefined
        }),
        new ItemSetBase(202, <ItemSetModel>{
            "item": "ObolSilverTrapping",
            "setName": "Silver",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(203, <ItemSetModel>{
            "item": "ObolGoldTrapping",
            "setName": "Golden",
            "members": 17,
            "displayName": undefined
        }),
        new ItemSetBase(204, <ItemSetModel>{
            "item": "ObolPlatinumTrapping",
            "setName": "Platinum",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(205, <ItemSetModel>{
            "item": "ObolPinkTrapping",
            "setName": "Dementia",
            "members": 26,
            "displayName": undefined
        }),
        new ItemSetBase(206, <ItemSetModel>{
            "item": "ObolBronzeCons",
            "setName": "Bronze",
            "members": 20,
            "displayName": undefined
        }),
        new ItemSetBase(207, <ItemSetModel>{
            "item": "ObolSilverCons",
            "setName": "Silver",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(208, <ItemSetModel>{
            "item": "ObolGoldCons",
            "setName": "Golden",
            "members": 17,
            "displayName": undefined
        }),
        new ItemSetBase(209, <ItemSetModel>{
            "item": "ObolPlatinumCons",
            "setName": "Platinum",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(210, <ItemSetModel>{
            "item": "ObolPinkCons",
            "setName": "Dementia",
            "members": 26,
            "displayName": undefined
        }),
        new ItemSetBase(211, <ItemSetModel>{
            "item": "ObolBronzeWorship",
            "setName": "Bronze",
            "members": 20,
            "displayName": undefined
        }),
        new ItemSetBase(212, <ItemSetModel>{
            "item": "ObolSilverWorship",
            "setName": "Silver",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(213, <ItemSetModel>{
            "item": "ObolGoldWorship",
            "setName": "Golden",
            "members": 17,
            "displayName": undefined
        }),
        new ItemSetBase(214, <ItemSetModel>{
            "item": "ObolPlatinumWorship",
            "setName": "Platinum",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(215, <ItemSetModel>{
            "item": "ObolPinkWorship",
            "setName": "Dementia",
            "members": 26,
            "displayName": undefined
        }),
        new ItemSetBase(216, <ItemSetModel>{
            "item": "ObolLava",
            "setName": "Magma",
            "members": 7,
            "displayName": undefined
        }),
        new ItemSetBase(217, <ItemSetModel>{
            "item": "ObolKruk",
            "setName": "Molten",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(218, <ItemSetModel>{
            "item": "ObolEmp",
            "setName": "Gilded",
            "members": 5,
            "displayName": undefined
        }),
        new ItemSetBase(219, <ItemSetModel>{
            "item": "EquipmentTools2",
            "setName": "Copper",
            "members": 9,
            "displayName": undefined
        }),
        new ItemSetBase(220, <ItemSetModel>{
            "item": "EquipmentTools3",
            "setName": "Iron",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(221, <ItemSetModel>{
            "item": "EquipmentTools5",
            "setName": "Gold",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(222, <ItemSetModel>{
            "item": "EquipmentTools6",
            "setName": "Platinum",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(223, <ItemSetModel>{
            "item": "EquipmentTools7",
            "setName": "Dementia",
            "members": 26,
            "displayName": undefined
        }),
        new ItemSetBase(224, <ItemSetModel>{
            "item": "EquipmentTools11",
            "setName": "Void",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(225, <ItemSetModel>{
            "item": "EquipmentTools8",
            "setName": "Lustre",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(226, <ItemSetModel>{
            "item": "EquipmentTools12",
            "setName": "Starfire",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(227, <ItemSetModel>{
            "item": "EquipmentTools9",
            "setName": "Dreadlo",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(228, <ItemSetModel>{
            "item": "EquipmentTools14",
            "setName": "Marbiglass",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(229, <ItemSetModel>{
            "item": "EquipmentTools16",
            "setName": "Prehistoric",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(230, <ItemSetModel>{
            "item": "EquipmentToolsHatchet3",
            "setName": "Copper",
            "members": 9,
            "displayName": undefined
        }),
        new ItemSetBase(231, <ItemSetModel>{
            "item": "EquipmentToolsHatchet1",
            "setName": "Iron",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(232, <ItemSetModel>{
            "item": "EquipmentToolsHatchet2",
            "setName": "Golden",
            "members": 17,
            "displayName": undefined
        }),
        new ItemSetBase(233, <ItemSetModel>{
            "item": "EquipmentToolsHatchet5",
            "setName": "Dementia",
            "members": 26,
            "displayName": undefined
        }),
        new ItemSetBase(234, <ItemSetModel>{
            "item": "EquipmentToolsHatchet7",
            "setName": "Void",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(235, <ItemSetModel>{
            "item": "EquipmentToolsHatchet6",
            "setName": "Lustre",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(236, <ItemSetModel>{
            "item": "EquipmentToolsHatchet8",
            "setName": "Starfire",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(237, <ItemSetModel>{
            "item": "EquipmentToolsHatchet9",
            "setName": "Dreadlo",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(238, <ItemSetModel>{
            "item": "EquipmentToolsHatchet12",
            "setName": "Marbiglass",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(239, <ItemSetModel>{
            "item": "EquipmentToolsHatchet13",
            "setName": "Prehistoric",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(240, <ItemSetModel>{
            "item": "FishingRod2",
            "setName": "Copper",
            "members": 9,
            "displayName": undefined
        }),
        new ItemSetBase(241, <ItemSetModel>{
            "item": "FishingRod3",
            "setName": "Iron",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(242, <ItemSetModel>{
            "item": "FishingRod4",
            "setName": "Gold",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(243, <ItemSetModel>{
            "item": "FishingRod6",
            "setName": "Dementia",
            "members": 26,
            "displayName": undefined
        }),
        new ItemSetBase(244, <ItemSetModel>{
            "item": "FishingRod7",
            "setName": "Void",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(245, <ItemSetModel>{
            "item": "FishingRod8",
            "setName": "Lustre",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(246, <ItemSetModel>{
            "item": "FishingRod9",
            "setName": "Starfire",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(247, <ItemSetModel>{
            "item": "FishingRod10",
            "setName": "Dreadlo",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(248, <ItemSetModel>{
            "item": "FishingRod11",
            "setName": "Marbiglass",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(249, <ItemSetModel>{
            "item": "FishingRod13",
            "setName": "Prehistoric",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(250, <ItemSetModel>{
            "item": "CatchingNet2",
            "setName": "Copper",
            "members": 9,
            "displayName": undefined
        }),
        new ItemSetBase(251, <ItemSetModel>{
            "item": "CatchingNet4",
            "setName": "Golden",
            "members": 17,
            "displayName": undefined
        }),
        new ItemSetBase(252, <ItemSetModel>{
            "item": "CatchingNet6",
            "setName": "Dementia",
            "members": 26,
            "displayName": undefined
        }),
        new ItemSetBase(253, <ItemSetModel>{
            "item": "CatchingNet7",
            "setName": "Void",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(254, <ItemSetModel>{
            "item": "CatchingNet8",
            "setName": "Lustre",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(255, <ItemSetModel>{
            "item": "CatchingNet9",
            "setName": "Starfire",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(256, <ItemSetModel>{
            "item": "CatchingNet10",
            "setName": "Dreadlo",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(257, <ItemSetModel>{
            "item": "CatchingNet11",
            "setName": "Marbiglass",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(258, <ItemSetModel>{
            "item": "CatchingNet13",
            "setName": "Prehistoric",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(259, <ItemSetModel>{
            "item": "EquipmentBowsTempest0",
            "setName": "Tempest",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(260, <ItemSetModel>{
            "item": "EquipmentBowsTempest1",
            "setName": "Tempest",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(261, <ItemSetModel>{
            "item": "EquipmentBowsTempest2",
            "setName": "Tempest",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(262, <ItemSetModel>{
            "item": "EquipmentBowsTempest3",
            "setName": "Tempest",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(263, <ItemSetModel>{
            "item": "EquipmentBowsTempest4",
            "setName": "Tempest",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(264, <ItemSetModel>{
            "item": "EquipmentRingsTempest0",
            "setName": "Tempest",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(265, <ItemSetModel>{
            "item": "EquipmentRingsTempest1",
            "setName": "Tempest",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(266, <ItemSetModel>{
            "item": "EquipmentRingsTempest2",
            "setName": "Tempest",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(267, <ItemSetModel>{
            "item": "EquipmentRingsTempest3",
            "setName": "Tempest",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(268, <ItemSetModel>{
            "item": "EquipmentRingsTempest4",
            "setName": "Tempest",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(269, <ItemSetModel>{
            "item": "EquipmentRingsTempest5",
            "setName": "Tempest",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(270, <ItemSetModel>{
            "item": "EquipmentRingsTempest6",
            "setName": "Tempest",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(271, <ItemSetModel>{
            "item": "EquipmentRingsTempest7",
            "setName": "Tempest",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(272, <ItemSetModel>{
            "item": "EquipmentRingsTempest8",
            "setName": "Tempest",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(273, <ItemSetModel>{
            "item": "DungWeaponPunchA1",
            "setName": "Boxing",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(274, <ItemSetModel>{
            "item": "DungWeaponPunchA2",
            "setName": "Boxing",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(275, <ItemSetModel>{
            "item": "DungWeaponPunchA3",
            "setName": "Boxing",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(276, <ItemSetModel>{
            "item": "DungWeaponPunchA4",
            "setName": "Boxing",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(277, <ItemSetModel>{
            "item": "DungWeaponPunchA5",
            "setName": "Boxing",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(278, <ItemSetModel>{
            "item": "DungWeaponPunchC1",
            "setName": "Bandage",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(279, <ItemSetModel>{
            "item": "DungWeaponPunchC2",
            "setName": "Bandage",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(280, <ItemSetModel>{
            "item": "DungWeaponPunchC3",
            "setName": "Bandage",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(281, <ItemSetModel>{
            "item": "DungWeaponPunchC4",
            "setName": "Bandage",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(282, <ItemSetModel>{
            "item": "DungWeaponPunchC5",
            "setName": "Bandage",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(283, <ItemSetModel>{
            "item": "DungWeaponPunchD1",
            "setName": "Uninflated",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(284, <ItemSetModel>{
            "item": "DungWeaponPunchD2",
            "setName": "Uninflated",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(285, <ItemSetModel>{
            "item": "DungWeaponPunchD3",
            "setName": "Uninflated",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(286, <ItemSetModel>{
            "item": "DungWeaponPunchD4",
            "setName": "Uninflated",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(287, <ItemSetModel>{
            "item": "DungWeaponPunchD5",
            "setName": "Uninflated",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(288, <ItemSetModel>{
            "item": "DungWeaponPunchE1",
            "setName": "Eclectic",
            "members": 11,
            "displayName": undefined
        }),
        new ItemSetBase(289, <ItemSetModel>{
            "item": "DungWeaponPunchE2",
            "setName": "Eclectic",
            "members": 11,
            "displayName": undefined
        }),
        new ItemSetBase(290, <ItemSetModel>{
            "item": "DungWeaponPunchE3",
            "setName": "Eclectic",
            "members": 11,
            "displayName": undefined
        }),
        new ItemSetBase(291, <ItemSetModel>{
            "item": "DungWeaponPunchE4",
            "setName": "Eclectic",
            "members": 11,
            "displayName": undefined
        }),
        new ItemSetBase(292, <ItemSetModel>{
            "item": "DungWeaponPunchE5",
            "setName": "Eclectic",
            "members": 11,
            "displayName": undefined
        }),
        new ItemSetBase(293, <ItemSetModel>{
            "item": "DungWeaponPunchF1",
            "setName": "Eclectic",
            "members": 11,
            "displayName": undefined
        }),
        new ItemSetBase(294, <ItemSetModel>{
            "item": "DungWeaponPunchF2",
            "setName": "Eclectic",
            "members": 11,
            "displayName": undefined
        }),
        new ItemSetBase(295, <ItemSetModel>{
            "item": "DungWeaponPunchF3",
            "setName": "Eclectic",
            "members": 11,
            "displayName": undefined
        }),
        new ItemSetBase(296, <ItemSetModel>{
            "item": "DungWeaponPunchF4",
            "setName": "Eclectic",
            "members": 11,
            "displayName": undefined
        }),
        new ItemSetBase(297, <ItemSetModel>{
            "item": "DungWeaponPunchF5",
            "setName": "Eclectic",
            "members": 11,
            "displayName": undefined
        }),
        new ItemSetBase(298, <ItemSetModel>{
            "item": "DungWeaponSwordA1",
            "setName": "Wooden",
            "members": 15,
            "displayName": undefined
        }),
        new ItemSetBase(299, <ItemSetModel>{
            "item": "DungWeaponSwordA2",
            "setName": "Wooden",
            "members": 15,
            "displayName": undefined
        }),
        new ItemSetBase(300, <ItemSetModel>{
            "item": "DungWeaponSwordA3",
            "setName": "Wooden",
            "members": 15,
            "displayName": undefined
        }),
        new ItemSetBase(301, <ItemSetModel>{
            "item": "DungWeaponSwordA4",
            "setName": "Wooden",
            "members": 15,
            "displayName": undefined
        }),
        new ItemSetBase(302, <ItemSetModel>{
            "item": "DungWeaponSwordA5",
            "setName": "Wooden",
            "members": 15,
            "displayName": undefined
        }),
        new ItemSetBase(303, <ItemSetModel>{
            "item": "DungWeaponSwordB1",
            "setName": "Steel",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(304, <ItemSetModel>{
            "item": "DungWeaponSwordB2",
            "setName": "Steel",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(305, <ItemSetModel>{
            "item": "DungWeaponSwordB3",
            "setName": "Steel",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(306, <ItemSetModel>{
            "item": "DungWeaponSwordB4",
            "setName": "Steel",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(307, <ItemSetModel>{
            "item": "DungWeaponSwordB5",
            "setName": "Steel",
            "members": 8,
            "displayName": undefined
        }),
        new ItemSetBase(308, <ItemSetModel>{
            "item": "DungWeaponSwordC1",
            "setName": "Royal",
            "members": 7,
            "displayName": undefined
        }),
        new ItemSetBase(309, <ItemSetModel>{
            "item": "DungWeaponSwordC2",
            "setName": "Royal",
            "members": 7,
            "displayName": undefined
        }),
        new ItemSetBase(310, <ItemSetModel>{
            "item": "DungWeaponSwordC3",
            "setName": "Royal",
            "members": 7,
            "displayName": undefined
        }),
        new ItemSetBase(311, <ItemSetModel>{
            "item": "DungWeaponSwordC4",
            "setName": "Royal",
            "members": 7,
            "displayName": undefined
        }),
        new ItemSetBase(312, <ItemSetModel>{
            "item": "DungWeaponSwordC5",
            "setName": "Royal",
            "members": 7,
            "displayName": undefined
        }),
        new ItemSetBase(313, <ItemSetModel>{
            "item": "DungWeaponSwordD1",
            "setName": "Enforced",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(314, <ItemSetModel>{
            "item": "DungWeaponSwordD2",
            "setName": "Enforced",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(315, <ItemSetModel>{
            "item": "DungWeaponSwordD3",
            "setName": "Enforced",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(316, <ItemSetModel>{
            "item": "DungWeaponSwordD4",
            "setName": "Enforced",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(317, <ItemSetModel>{
            "item": "DungWeaponSwordD5",
            "setName": "Enforced",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(318, <ItemSetModel>{
            "item": "DungWeaponSwordF1",
            "setName": "Deuscythe",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(319, <ItemSetModel>{
            "item": "DungWeaponSwordF2",
            "setName": "Deuscythe",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(320, <ItemSetModel>{
            "item": "DungWeaponSwordF3",
            "setName": "Deuscythe",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(321, <ItemSetModel>{
            "item": "DungWeaponSwordF4",
            "setName": "Deuscythe",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(322, <ItemSetModel>{
            "item": "DungWeaponSwordF5",
            "setName": "Deuscythe",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(323, <ItemSetModel>{
            "item": "DungWeaponBowA1",
            "setName": "Wooden",
            "members": 15,
            "displayName": undefined
        }),
        new ItemSetBase(324, <ItemSetModel>{
            "item": "DungWeaponBowA2",
            "setName": "Wooden",
            "members": 15,
            "displayName": undefined
        }),
        new ItemSetBase(325, <ItemSetModel>{
            "item": "DungWeaponBowA3",
            "setName": "Wooden",
            "members": 15,
            "displayName": undefined
        }),
        new ItemSetBase(326, <ItemSetModel>{
            "item": "DungWeaponBowA4",
            "setName": "Wooden",
            "members": 15,
            "displayName": undefined
        }),
        new ItemSetBase(327, <ItemSetModel>{
            "item": "DungWeaponBowA5",
            "setName": "Wooden",
            "members": 15,
            "displayName": undefined
        }),
        new ItemSetBase(328, <ItemSetModel>{
            "item": "DungWeaponBowB1",
            "setName": "Birch",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(329, <ItemSetModel>{
            "item": "DungWeaponBowB2",
            "setName": "Birch",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(330, <ItemSetModel>{
            "item": "DungWeaponBowB3",
            "setName": "Birch",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(331, <ItemSetModel>{
            "item": "DungWeaponBowB4",
            "setName": "Birch",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(332, <ItemSetModel>{
            "item": "DungWeaponBowB5",
            "setName": "Birch",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(333, <ItemSetModel>{
            "item": "DungWeaponBowC1",
            "setName": "Spiked",
            "members": 7,
            "displayName": undefined
        }),
        new ItemSetBase(334, <ItemSetModel>{
            "item": "DungWeaponBowC2",
            "setName": "Spiked",
            "members": 7,
            "displayName": undefined
        }),
        new ItemSetBase(335, <ItemSetModel>{
            "item": "DungWeaponBowC3",
            "setName": "Spiked",
            "members": 7,
            "displayName": undefined
        }),
        new ItemSetBase(336, <ItemSetModel>{
            "item": "DungWeaponBowC4",
            "setName": "Spiked",
            "members": 7,
            "displayName": undefined
        }),
        new ItemSetBase(337, <ItemSetModel>{
            "item": "DungWeaponBowC5",
            "setName": "Spiked",
            "members": 7,
            "displayName": undefined
        }),
        new ItemSetBase(338, <ItemSetModel>{
            "item": "DungWeaponBowD1",
            "setName": "Pharoah",
            "members": 5,
            "displayName": undefined
        }),
        new ItemSetBase(339, <ItemSetModel>{
            "item": "DungWeaponBowD2",
            "setName": "Pharoah",
            "members": 5,
            "displayName": undefined
        }),
        new ItemSetBase(340, <ItemSetModel>{
            "item": "DungWeaponBowD3",
            "setName": "Pharoah",
            "members": 5,
            "displayName": undefined
        }),
        new ItemSetBase(341, <ItemSetModel>{
            "item": "DungWeaponBowD4",
            "setName": "Pharoah",
            "members": 5,
            "displayName": undefined
        }),
        new ItemSetBase(342, <ItemSetModel>{
            "item": "DungWeaponBowD5",
            "setName": "Pharoah",
            "members": 5,
            "displayName": undefined
        }),
        new ItemSetBase(343, <ItemSetModel>{
            "item": "DungWeaponBowE1",
            "setName": "Blizzard",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(344, <ItemSetModel>{
            "item": "DungWeaponBowE2",
            "setName": "Blizzard",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(345, <ItemSetModel>{
            "item": "DungWeaponBowE3",
            "setName": "Blizzard",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(346, <ItemSetModel>{
            "item": "DungWeaponBowE4",
            "setName": "Blizzard",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(347, <ItemSetModel>{
            "item": "DungWeaponBowE5",
            "setName": "Blizzard",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(348, <ItemSetModel>{
            "item": "DungWeaponBowF1",
            "setName": "Blackhole",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(349, <ItemSetModel>{
            "item": "DungWeaponBowF2",
            "setName": "Blackhole",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(350, <ItemSetModel>{
            "item": "DungWeaponBowF3",
            "setName": "Blackhole",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(351, <ItemSetModel>{
            "item": "DungWeaponBowF4",
            "setName": "Blackhole",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(352, <ItemSetModel>{
            "item": "DungWeaponBowF5",
            "setName": "Blackhole",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(353, <ItemSetModel>{
            "item": "DungWeaponWandA1",
            "setName": "Gnarled",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(354, <ItemSetModel>{
            "item": "DungWeaponWandA2",
            "setName": "Gnarled",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(355, <ItemSetModel>{
            "item": "DungWeaponWandA3",
            "setName": "Gnarled",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(356, <ItemSetModel>{
            "item": "DungWeaponWandA4",
            "setName": "Gnarled",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(357, <ItemSetModel>{
            "item": "DungWeaponWandA5",
            "setName": "Gnarled",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(358, <ItemSetModel>{
            "item": "DungWeaponWandB1",
            "setName": "Quarterstaff",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(359, <ItemSetModel>{
            "item": "DungWeaponWandB2",
            "setName": "Quarterstaff",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(360, <ItemSetModel>{
            "item": "DungWeaponWandB3",
            "setName": "Quarterstaff",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(361, <ItemSetModel>{
            "item": "DungWeaponWandB4",
            "setName": "Quarterstaff",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(362, <ItemSetModel>{
            "item": "DungWeaponWandB5",
            "setName": "Quarterstaff",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(363, <ItemSetModel>{
            "item": "DungWeaponWandC1",
            "setName": "Starlight",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(364, <ItemSetModel>{
            "item": "DungWeaponWandC2",
            "setName": "Starlight",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(365, <ItemSetModel>{
            "item": "DungWeaponWandC3",
            "setName": "Starlight",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(366, <ItemSetModel>{
            "item": "DungWeaponWandC4",
            "setName": "Starlight",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(367, <ItemSetModel>{
            "item": "DungWeaponWandC5",
            "setName": "Starlight",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(368, <ItemSetModel>{
            "item": "DungWeaponWandD1",
            "setName": "Crows",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(369, <ItemSetModel>{
            "item": "DungWeaponWandD2",
            "setName": "Crows",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(370, <ItemSetModel>{
            "item": "DungWeaponWandD3",
            "setName": "Crows",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(371, <ItemSetModel>{
            "item": "DungWeaponWandD4",
            "setName": "Crows",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(372, <ItemSetModel>{
            "item": "DungWeaponWandD5",
            "setName": "Crows",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(373, <ItemSetModel>{
            "item": "DungWeaponWandE1",
            "setName": "Spriggly",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(374, <ItemSetModel>{
            "item": "DungWeaponWandE2",
            "setName": "Spriggly",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(375, <ItemSetModel>{
            "item": "DungWeaponWandE3",
            "setName": "Spriggly",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(376, <ItemSetModel>{
            "item": "DungWeaponWandE4",
            "setName": "Spriggly",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(377, <ItemSetModel>{
            "item": "DungWeaponWandE5",
            "setName": "Spriggly",
            "members": 6,
            "displayName": undefined
        }),
        new ItemSetBase(378, <ItemSetModel>{
            "item": "DungWeaponWandF1",
            "setName": "Grey",
            "members": 7,
            "displayName": undefined
        }),
        new ItemSetBase(379, <ItemSetModel>{
            "item": "DungWeaponWandF2",
            "setName": "Grey",
            "members": 7,
            "displayName": undefined
        }),
        new ItemSetBase(380, <ItemSetModel>{
            "item": "DungWeaponWandF3",
            "setName": "Grey",
            "members": 7,
            "displayName": undefined
        }),
        new ItemSetBase(381, <ItemSetModel>{
            "item": "DungWeaponWandF4",
            "setName": "Grey",
            "members": 7,
            "displayName": undefined
        }),
        new ItemSetBase(382, <ItemSetModel>{
            "item": "DungWeaponWandF5",
            "setName": "Grey",
            "members": 7,
            "displayName": undefined
        }),
        new ItemSetBase(383, <ItemSetModel>{
            "item": "DungWeaponSword1",
            "setName": "Wooden",
            "members": 15,
            "displayName": undefined
        }),
        new ItemSetBase(384, <ItemSetModel>{
            "item": "DungWeaponWand1",
            "setName": "Wooden",
            "members": 15,
            "displayName": undefined
        }),
        new ItemSetBase(385, <ItemSetModel>{
            "item": "DungWeaponBow1",
            "setName": "Wooden",
            "members": 15,
            "displayName": undefined
        }),
        new ItemSetBase(386, <ItemSetModel>{
            "item": "DungEquipmentShirt1",
            "setName": "Green",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(387, <ItemSetModel>{
            "item": "DungEquipmentPendant4",
            "setName": "Lava",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(388, <ItemSetModel>{
            "item": "DungEquipmentRings0",
            "setName": "Silver",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(389, <ItemSetModel>{
            "item": "Trophy2",
            "setName": "Lucky",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(390, <ItemSetModel>{
            "item": "Trophy3",
            "setName": "Club",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(391, <ItemSetModel>{
            "item": "Trophy13",
            "setName": "Club",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(392, <ItemSetModel>{
            "item": "TrophyReplica2",
            "setName": "Lucky",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(393, <ItemSetModel>{
            "item": "TrophyReplica3",
            "setName": "Club",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(394, <ItemSetModel>{
            "item": "TrophyReplica13",
            "setName": "Club",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(395, <ItemSetModel>{
            "item": "EquipmentNametag22",
            "setName": "Tome",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(396, <ItemSetModel>{
            "item": "EquipmentNametag23",
            "setName": "Tome",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(397, <ItemSetModel>{
            "item": "EquipmentNametag24",
            "setName": "Tome",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(398, <ItemSetModel>{
            "item": "EquipmentNametag25",
            "setName": "Tome",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(399, <ItemSetModel>{
            "item": "EquipmentNametag26",
            "setName": "Tome",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(400, <ItemSetModel>{
            "item": "EquipmentNametag27",
            "setName": "Tome",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(401, <ItemSetModel>{
            "item": "EquipmentNametag28",
            "setName": "Tome",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(402, <ItemSetModel>{
            "item": "EquipmentNametag34",
            "setName": "Emerald",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(403, <ItemSetModel>{
            "item": "EquipmentNametagReplica22",
            "setName": "Tome",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(404, <ItemSetModel>{
            "item": "EquipmentNametagReplica23",
            "setName": "Tome",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(405, <ItemSetModel>{
            "item": "EquipmentNametagReplica24",
            "setName": "Tome",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(406, <ItemSetModel>{
            "item": "EquipmentNametagReplica25",
            "setName": "Tome",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(407, <ItemSetModel>{
            "item": "EquipmentNametagReplica26",
            "setName": "Tome",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(408, <ItemSetModel>{
            "item": "EquipmentNametagReplica27",
            "setName": "Tome",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(409, <ItemSetModel>{
            "item": "EquipmentNametagReplica28",
            "setName": "Tome",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(410, <ItemSetModel>{
            "item": "EquipmentNametagReplica34",
            "setName": "Emerald",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(411, <ItemSetModel>{
            "item": "EquipmentNametagReplica38",
            "setName": "Bronze",
            "members": 20,
            "displayName": undefined
        }),
        new ItemSetBase(412, <ItemSetModel>{
            "item": "EquipmentNametagReplica39",
            "setName": "Silver",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(413, <ItemSetModel>{
            "item": "EquipmentNametagReplica40",
            "setName": "Gold",
            "members": 14,
            "displayName": undefined
        }),
        new ItemSetBase(414, <ItemSetModel>{
            "item": "EquipmentHats50",
            "setName": "Green",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(415, <ItemSetModel>{
            "item": "EquipmentHats95",
            "setName": "Gilded",
            "members": 5,
            "displayName": undefined
        }),
        new ItemSetBase(416, <ItemSetModel>{
            "item": "EquipmentHats131",
            "setName": "Lucky",
            "members": 4,
            "displayName": undefined
        }),
        new ItemSetBase(417, <ItemSetModel>{
            "item": "EquipmentHats136",
            "setName": "Bronze",
            "members": 20,
            "displayName": undefined
        }),
        new ItemSetBase(418, <ItemSetModel>{
            "item": "EquipmentHats137",
            "setName": "Silver",
            "members": 24,
            "displayName": undefined
        }),
        new ItemSetBase(419, <ItemSetModel>{
            "item": "EquipmentHats138",
            "setName": "Gold",
            "members": 14,
            "displayName": undefined
        })    
]
}
