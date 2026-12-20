import { ItemEntryModel } from '../model/itemEntryModel';

export class ItemEntryBase { constructor(public index: number, public data: ItemEntryModel) { } }



export const initItemEntryRepo = () => {
    return [    
        new ItemEntryBase(0, <ItemEntryModel>{
            "internalName": "LockedInvSpace",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1, <ItemEntryModel>{
            "internalName": "COIN",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2, <ItemEntryModel>{
            "internalName": "EXP",
            "slabOrder": undefined
        }),
        new ItemEntryBase(3, <ItemEntryModel>{
            "internalName": "Copper",
            "slabOrder": 1
        }),
        new ItemEntryBase(4, <ItemEntryModel>{
            "internalName": "Iron",
            "slabOrder": 2
        }),
        new ItemEntryBase(5, <ItemEntryModel>{
            "internalName": "Gold",
            "slabOrder": 3
        }),
        new ItemEntryBase(6, <ItemEntryModel>{
            "internalName": "Plat",
            "slabOrder": 4
        }),
        new ItemEntryBase(7, <ItemEntryModel>{
            "internalName": "Dementia",
            "slabOrder": 5
        }),
        new ItemEntryBase(8, <ItemEntryModel>{
            "internalName": "Void",
            "slabOrder": 6
        }),
        new ItemEntryBase(9, <ItemEntryModel>{
            "internalName": "Lustre",
            "slabOrder": 7
        }),
        new ItemEntryBase(10, <ItemEntryModel>{
            "internalName": "Starfire",
            "slabOrder": 8
        }),
        new ItemEntryBase(11, <ItemEntryModel>{
            "internalName": "Dreadlo",
            "slabOrder": 11
        }),
        new ItemEntryBase(12, <ItemEntryModel>{
            "internalName": "Marble",
            "slabOrder": 9
        }),
        new ItemEntryBase(13, <ItemEntryModel>{
            "internalName": "Godshard",
            "slabOrder": 12
        }),
        new ItemEntryBase(14, <ItemEntryModel>{
            "internalName": "Prehistrium",
            "slabOrder": 13
        }),
        new ItemEntryBase(15, <ItemEntryModel>{
            "internalName": "Ore1",
            "slabOrder": 14
        }),
        new ItemEntryBase(16, <ItemEntryModel>{
            "internalName": "Ore2",
            "slabOrder": 15
        }),
        new ItemEntryBase(17, <ItemEntryModel>{
            "internalName": "Ore3",
            "slabOrder": 16
        }),
        new ItemEntryBase(18, <ItemEntryModel>{
            "internalName": "Ore4",
            "slabOrder": 17
        }),
        new ItemEntryBase(19, <ItemEntryModel>{
            "internalName": "Ore5",
            "slabOrder": 18
        }),
        new ItemEntryBase(20, <ItemEntryModel>{
            "internalName": "Ore6",
            "slabOrder": 19
        }),
        new ItemEntryBase(21, <ItemEntryModel>{
            "internalName": "Ore7",
            "slabOrder": 20
        }),
        new ItemEntryBase(22, <ItemEntryModel>{
            "internalName": "Ore8",
            "slabOrder": 21
        }),
        new ItemEntryBase(23, <ItemEntryModel>{
            "internalName": "Ore9",
            "slabOrder": 22
        }),
        new ItemEntryBase(24, <ItemEntryModel>{
            "internalName": "Ore10",
            "slabOrder": 23
        }),
        new ItemEntryBase(25, <ItemEntryModel>{
            "internalName": "Ore11",
            "slabOrder": 24
        }),
        new ItemEntryBase(26, <ItemEntryModel>{
            "internalName": "Ore12",
            "slabOrder": 25
        }),
        new ItemEntryBase(27, <ItemEntryModel>{
            "internalName": "Ore13",
            "slabOrder": 26
        }),
        new ItemEntryBase(28, <ItemEntryModel>{
            "internalName": "Ore14",
            "slabOrder": 27
        }),
        new ItemEntryBase(29, <ItemEntryModel>{
            "internalName": "Motherlode",
            "slabOrder": 10
        }),
        new ItemEntryBase(30, <ItemEntryModel>{
            "internalName": "Bug14",
            "slabOrder": 105
        }),
        new ItemEntryBase(31, <ItemEntryModel>{
            "internalName": "MotherlodeTREE",
            "slabOrder": 71
        }),
        new ItemEntryBase(32, <ItemEntryModel>{
            "internalName": "Fish14",
            "slabOrder": 91
        }),
        new ItemEntryBase(33, <ItemEntryModel>{
            "internalName": "CopperBar",
            "slabOrder": 28
        }),
        new ItemEntryBase(34, <ItemEntryModel>{
            "internalName": "IronBar",
            "slabOrder": 29
        }),
        new ItemEntryBase(35, <ItemEntryModel>{
            "internalName": "GoldBar",
            "slabOrder": 30
        }),
        new ItemEntryBase(36, <ItemEntryModel>{
            "internalName": "PlatBar",
            "slabOrder": 31
        }),
        new ItemEntryBase(37, <ItemEntryModel>{
            "internalName": "DementiaBar",
            "slabOrder": 32
        }),
        new ItemEntryBase(38, <ItemEntryModel>{
            "internalName": "VoidBar",
            "slabOrder": 33
        }),
        new ItemEntryBase(39, <ItemEntryModel>{
            "internalName": "LustreBar",
            "slabOrder": 34
        }),
        new ItemEntryBase(40, <ItemEntryModel>{
            "internalName": "StarfireBar",
            "slabOrder": 35
        }),
        new ItemEntryBase(41, <ItemEntryModel>{
            "internalName": "DreadloBar",
            "slabOrder": 37
        }),
        new ItemEntryBase(42, <ItemEntryModel>{
            "internalName": "GodshardBar",
            "slabOrder": 38
        }),
        new ItemEntryBase(43, <ItemEntryModel>{
            "internalName": "MarbleBar",
            "slabOrder": 36
        }),
        new ItemEntryBase(44, <ItemEntryModel>{
            "internalName": "PrehistriumBar",
            "slabOrder": 39
        }),
        new ItemEntryBase(45, <ItemEntryModel>{
            "internalName": "Ore1Bar",
            "slabOrder": 40
        }),
        new ItemEntryBase(46, <ItemEntryModel>{
            "internalName": "Ore2Bar",
            "slabOrder": 41
        }),
        new ItemEntryBase(47, <ItemEntryModel>{
            "internalName": "Ore3Bar",
            "slabOrder": 42
        }),
        new ItemEntryBase(48, <ItemEntryModel>{
            "internalName": "Ore4Bar",
            "slabOrder": 43
        }),
        new ItemEntryBase(49, <ItemEntryModel>{
            "internalName": "Ore5Bar",
            "slabOrder": 44
        }),
        new ItemEntryBase(50, <ItemEntryModel>{
            "internalName": "Ore6Bar",
            "slabOrder": 45
        }),
        new ItemEntryBase(51, <ItemEntryModel>{
            "internalName": "Ore7Bar",
            "slabOrder": 46
        }),
        new ItemEntryBase(52, <ItemEntryModel>{
            "internalName": "Ore8Bar",
            "slabOrder": 47
        }),
        new ItemEntryBase(53, <ItemEntryModel>{
            "internalName": "Ore9Bar",
            "slabOrder": 48
        }),
        new ItemEntryBase(54, <ItemEntryModel>{
            "internalName": "Ore10Bar",
            "slabOrder": 49
        }),
        new ItemEntryBase(55, <ItemEntryModel>{
            "internalName": "Ore11Bar",
            "slabOrder": 50
        }),
        new ItemEntryBase(56, <ItemEntryModel>{
            "internalName": "Ore12Bar",
            "slabOrder": 51
        }),
        new ItemEntryBase(57, <ItemEntryModel>{
            "internalName": "Ore13Bar",
            "slabOrder": 52
        }),
        new ItemEntryBase(58, <ItemEntryModel>{
            "internalName": "Ore14Bar",
            "slabOrder": 53
        }),
        new ItemEntryBase(59, <ItemEntryModel>{
            "internalName": "OilBarrel1",
            "slabOrder": 166
        }),
        new ItemEntryBase(60, <ItemEntryModel>{
            "internalName": "OilBarrel2",
            "slabOrder": 167
        }),
        new ItemEntryBase(61, <ItemEntryModel>{
            "internalName": "OilBarrel3",
            "slabOrder": 168
        }),
        new ItemEntryBase(62, <ItemEntryModel>{
            "internalName": "OilBarrel4",
            "slabOrder": 169
        }),
        new ItemEntryBase(63, <ItemEntryModel>{
            "internalName": "OilBarrel5",
            "slabOrder": 170
        }),
        new ItemEntryBase(64, <ItemEntryModel>{
            "internalName": "OilBarrel6",
            "slabOrder": 171
        }),
        new ItemEntryBase(65, <ItemEntryModel>{
            "internalName": "OilBarrel7",
            "slabOrder": 172
        }),
        new ItemEntryBase(66, <ItemEntryModel>{
            "internalName": "OakTree",
            "slabOrder": 54
        }),
        new ItemEntryBase(67, <ItemEntryModel>{
            "internalName": "BirchTree",
            "slabOrder": 55
        }),
        new ItemEntryBase(68, <ItemEntryModel>{
            "internalName": "JungleTree",
            "slabOrder": 56
        }),
        new ItemEntryBase(69, <ItemEntryModel>{
            "internalName": "ForestTree",
            "slabOrder": 57
        }),
        new ItemEntryBase(70, <ItemEntryModel>{
            "internalName": "ToiletTree",
            "slabOrder": 58
        }),
        new ItemEntryBase(71, <ItemEntryModel>{
            "internalName": "PalmTree",
            "slabOrder": 59
        }),
        new ItemEntryBase(72, <ItemEntryModel>{
            "internalName": "StumpTree",
            "slabOrder": 60
        }),
        new ItemEntryBase(73, <ItemEntryModel>{
            "internalName": "SaharanFoal",
            "slabOrder": 61
        }),
        new ItemEntryBase(74, <ItemEntryModel>{
            "internalName": "Tree7",
            "slabOrder": 62
        }),
        new ItemEntryBase(75, <ItemEntryModel>{
            "internalName": "AlienTree",
            "slabOrder": 63
        }),
        new ItemEntryBase(76, <ItemEntryModel>{
            "internalName": "Tree8",
            "slabOrder": 64
        }),
        new ItemEntryBase(77, <ItemEntryModel>{
            "internalName": "Tree9",
            "slabOrder": 65
        }),
        new ItemEntryBase(78, <ItemEntryModel>{
            "internalName": "Tree10",
            "slabOrder": 67
        }),
        new ItemEntryBase(79, <ItemEntryModel>{
            "internalName": "Tree11",
            "slabOrder": 66
        }),
        new ItemEntryBase(80, <ItemEntryModel>{
            "internalName": "Tree12",
            "slabOrder": 68
        }),
        new ItemEntryBase(81, <ItemEntryModel>{
            "internalName": "Tree13",
            "slabOrder": 69
        }),
        new ItemEntryBase(82, <ItemEntryModel>{
            "internalName": "Tree14",
            "slabOrder": 70
        }),
        new ItemEntryBase(83, <ItemEntryModel>{
            "internalName": "Leaf1",
            "slabOrder": 72
        }),
        new ItemEntryBase(84, <ItemEntryModel>{
            "internalName": "Leaf2",
            "slabOrder": 73
        }),
        new ItemEntryBase(85, <ItemEntryModel>{
            "internalName": "Leaf3",
            "slabOrder": 74
        }),
        new ItemEntryBase(86, <ItemEntryModel>{
            "internalName": "Leaf4",
            "slabOrder": 75
        }),
        new ItemEntryBase(87, <ItemEntryModel>{
            "internalName": "Leaf5",
            "slabOrder": 76
        }),
        new ItemEntryBase(88, <ItemEntryModel>{
            "internalName": "Leaf6",
            "slabOrder": 77
        }),
        new ItemEntryBase(89, <ItemEntryModel>{
            "internalName": "FillerMaterial",
            "slabOrder": undefined
        }),
        new ItemEntryBase(90, <ItemEntryModel>{
            "internalName": "Fish1",
            "slabOrder": 78
        }),
        new ItemEntryBase(91, <ItemEntryModel>{
            "internalName": "Fish2",
            "slabOrder": 79
        }),
        new ItemEntryBase(92, <ItemEntryModel>{
            "internalName": "Fish3",
            "slabOrder": 80
        }),
        new ItemEntryBase(93, <ItemEntryModel>{
            "internalName": "Fish4",
            "slabOrder": 81
        }),
        new ItemEntryBase(94, <ItemEntryModel>{
            "internalName": "Fish5",
            "slabOrder": 82
        }),
        new ItemEntryBase(95, <ItemEntryModel>{
            "internalName": "Fish6",
            "slabOrder": 83
        }),
        new ItemEntryBase(96, <ItemEntryModel>{
            "internalName": "Fish7",
            "slabOrder": 84
        }),
        new ItemEntryBase(97, <ItemEntryModel>{
            "internalName": "Fish8",
            "slabOrder": 85
        }),
        new ItemEntryBase(98, <ItemEntryModel>{
            "internalName": "Fish9",
            "slabOrder": 86
        }),
        new ItemEntryBase(99, <ItemEntryModel>{
            "internalName": "Fish10",
            "slabOrder": 87
        }),
        new ItemEntryBase(100, <ItemEntryModel>{
            "internalName": "Fish11",
            "slabOrder": 88
        }),
        new ItemEntryBase(101, <ItemEntryModel>{
            "internalName": "Fish12",
            "slabOrder": 89
        }),
        new ItemEntryBase(102, <ItemEntryModel>{
            "internalName": "Fish13",
            "slabOrder": 90
        }),
        new ItemEntryBase(103, <ItemEntryModel>{
            "internalName": "Bug1",
            "slabOrder": 92
        }),
        new ItemEntryBase(104, <ItemEntryModel>{
            "internalName": "Bug2",
            "slabOrder": 93
        }),
        new ItemEntryBase(105, <ItemEntryModel>{
            "internalName": "Bug3",
            "slabOrder": 94
        }),
        new ItemEntryBase(106, <ItemEntryModel>{
            "internalName": "Bug4",
            "slabOrder": 95
        }),
        new ItemEntryBase(107, <ItemEntryModel>{
            "internalName": "Bug5",
            "slabOrder": 96
        }),
        new ItemEntryBase(108, <ItemEntryModel>{
            "internalName": "Bug6",
            "slabOrder": 97
        }),
        new ItemEntryBase(109, <ItemEntryModel>{
            "internalName": "Bug7",
            "slabOrder": 98
        }),
        new ItemEntryBase(110, <ItemEntryModel>{
            "internalName": "Bug8",
            "slabOrder": 99
        }),
        new ItemEntryBase(111, <ItemEntryModel>{
            "internalName": "Bug9",
            "slabOrder": 100
        }),
        new ItemEntryBase(112, <ItemEntryModel>{
            "internalName": "Bug10",
            "slabOrder": 102
        }),
        new ItemEntryBase(113, <ItemEntryModel>{
            "internalName": "Bug11",
            "slabOrder": 101
        }),
        new ItemEntryBase(114, <ItemEntryModel>{
            "internalName": "Bug12",
            "slabOrder": 103
        }),
        new ItemEntryBase(115, <ItemEntryModel>{
            "internalName": "Bug13",
            "slabOrder": 104
        }),
        new ItemEntryBase(116, <ItemEntryModel>{
            "internalName": "Bug15",
            "slabOrder": 106
        }),
        new ItemEntryBase(117, <ItemEntryModel>{
            "internalName": "Critter1",
            "slabOrder": 107
        }),
        new ItemEntryBase(118, <ItemEntryModel>{
            "internalName": "Critter1A",
            "slabOrder": 108
        }),
        new ItemEntryBase(119, <ItemEntryModel>{
            "internalName": "Critter2",
            "slabOrder": 109
        }),
        new ItemEntryBase(120, <ItemEntryModel>{
            "internalName": "Critter2A",
            "slabOrder": 110
        }),
        new ItemEntryBase(121, <ItemEntryModel>{
            "internalName": "Critter3",
            "slabOrder": 111
        }),
        new ItemEntryBase(122, <ItemEntryModel>{
            "internalName": "Critter3A",
            "slabOrder": 112
        }),
        new ItemEntryBase(123, <ItemEntryModel>{
            "internalName": "Critter4",
            "slabOrder": 113
        }),
        new ItemEntryBase(124, <ItemEntryModel>{
            "internalName": "Critter4A",
            "slabOrder": 114
        }),
        new ItemEntryBase(125, <ItemEntryModel>{
            "internalName": "Critter5",
            "slabOrder": 115
        }),
        new ItemEntryBase(126, <ItemEntryModel>{
            "internalName": "Critter5A",
            "slabOrder": 116
        }),
        new ItemEntryBase(127, <ItemEntryModel>{
            "internalName": "Critter6",
            "slabOrder": 117
        }),
        new ItemEntryBase(128, <ItemEntryModel>{
            "internalName": "Critter6A",
            "slabOrder": 118
        }),
        new ItemEntryBase(129, <ItemEntryModel>{
            "internalName": "Critter7",
            "slabOrder": 119
        }),
        new ItemEntryBase(130, <ItemEntryModel>{
            "internalName": "Critter7A",
            "slabOrder": 120
        }),
        new ItemEntryBase(131, <ItemEntryModel>{
            "internalName": "Critter8",
            "slabOrder": 121
        }),
        new ItemEntryBase(132, <ItemEntryModel>{
            "internalName": "Critter8A",
            "slabOrder": 122
        }),
        new ItemEntryBase(133, <ItemEntryModel>{
            "internalName": "Critter9",
            "slabOrder": 123
        }),
        new ItemEntryBase(134, <ItemEntryModel>{
            "internalName": "Critter9A",
            "slabOrder": 124
        }),
        new ItemEntryBase(135, <ItemEntryModel>{
            "internalName": "Critter10",
            "slabOrder": 125
        }),
        new ItemEntryBase(136, <ItemEntryModel>{
            "internalName": "Critter10A",
            "slabOrder": 126
        }),
        new ItemEntryBase(137, <ItemEntryModel>{
            "internalName": "Critter11",
            "slabOrder": 127
        }),
        new ItemEntryBase(138, <ItemEntryModel>{
            "internalName": "Critter11A",
            "slabOrder": 128
        }),
        new ItemEntryBase(139, <ItemEntryModel>{
            "internalName": "Soul1",
            "slabOrder": 129
        }),
        new ItemEntryBase(140, <ItemEntryModel>{
            "internalName": "Soul2",
            "slabOrder": 130
        }),
        new ItemEntryBase(141, <ItemEntryModel>{
            "internalName": "Soul3",
            "slabOrder": 131
        }),
        new ItemEntryBase(142, <ItemEntryModel>{
            "internalName": "Soul4",
            "slabOrder": 132
        }),
        new ItemEntryBase(143, <ItemEntryModel>{
            "internalName": "Soul5",
            "slabOrder": 133
        }),
        new ItemEntryBase(144, <ItemEntryModel>{
            "internalName": "Soul6",
            "slabOrder": 134
        }),
        new ItemEntryBase(145, <ItemEntryModel>{
            "internalName": "Soul7",
            "slabOrder": 135
        }),
        new ItemEntryBase(146, <ItemEntryModel>{
            "internalName": "Soul8",
            "slabOrder": 136
        }),
        new ItemEntryBase(147, <ItemEntryModel>{
            "internalName": "Spelunking0",
            "slabOrder": 137
        }),
        new ItemEntryBase(148, <ItemEntryModel>{
            "internalName": "Spelunking1",
            "slabOrder": 138
        }),
        new ItemEntryBase(149, <ItemEntryModel>{
            "internalName": "Spelunking2",
            "slabOrder": 139
        }),
        new ItemEntryBase(150, <ItemEntryModel>{
            "internalName": "Spelunking3",
            "slabOrder": 140
        }),
        new ItemEntryBase(151, <ItemEntryModel>{
            "internalName": "Spelunking4",
            "slabOrder": 141
        }),
        new ItemEntryBase(152, <ItemEntryModel>{
            "internalName": "Spelunking5",
            "slabOrder": 142
        }),
        new ItemEntryBase(153, <ItemEntryModel>{
            "internalName": "Spelunking6",
            "slabOrder": 143
        }),
        new ItemEntryBase(154, <ItemEntryModel>{
            "internalName": "EquipmentHats1",
            "slabOrder": 313
        }),
        new ItemEntryBase(155, <ItemEntryModel>{
            "internalName": "TestObj15",
            "slabOrder": undefined
        }),
        new ItemEntryBase(156, <ItemEntryModel>{
            "internalName": "EquipmentHatsBeg1",
            "slabOrder": 366
        }),
        new ItemEntryBase(157, <ItemEntryModel>{
            "internalName": "EquipmentHats61",
            "slabOrder": 330
        }),
        new ItemEntryBase(158, <ItemEntryModel>{
            "internalName": "EquipmentHats15",
            "slabOrder": 314
        }),
        new ItemEntryBase(159, <ItemEntryModel>{
            "internalName": "EquipmentHats5",
            "slabOrder": 345
        }),
        new ItemEntryBase(160, <ItemEntryModel>{
            "internalName": "EquipmentHats6",
            "slabOrder": 346
        }),
        new ItemEntryBase(161, <ItemEntryModel>{
            "internalName": "EquipmentHats7",
            "slabOrder": 347
        }),
        new ItemEntryBase(162, <ItemEntryModel>{
            "internalName": "EquipmentHats8",
            "slabOrder": 348
        }),
        new ItemEntryBase(163, <ItemEntryModel>{
            "internalName": "EquipmentHats9",
            "slabOrder": 349
        }),
        new ItemEntryBase(164, <ItemEntryModel>{
            "internalName": "EquipmentHats10",
            "slabOrder": 350
        }),
        new ItemEntryBase(165, <ItemEntryModel>{
            "internalName": "EquipmentHats11",
            "slabOrder": 309
        }),
        new ItemEntryBase(166, <ItemEntryModel>{
            "internalName": "EquipmentHats12",
            "slabOrder": 310
        }),
        new ItemEntryBase(167, <ItemEntryModel>{
            "internalName": "EquipmentHats13",
            "slabOrder": 311
        }),
        new ItemEntryBase(168, <ItemEntryModel>{
            "internalName": "EquipmentHats14",
            "slabOrder": 312
        }),
        new ItemEntryBase(169, <ItemEntryModel>{
            "internalName": "TestObj14",
            "slabOrder": undefined
        }),
        new ItemEntryBase(170, <ItemEntryModel>{
            "internalName": "TestObj16",
            "slabOrder": undefined
        }),
        new ItemEntryBase(171, <ItemEntryModel>{
            "internalName": "EquipmentHats4Choppin",
            "slabOrder": 351
        }),
        new ItemEntryBase(172, <ItemEntryModel>{
            "internalName": "EquipmentHats17",
            "slabOrder": 315
        }),
        new ItemEntryBase(173, <ItemEntryModel>{
            "internalName": "EquipmentHats18",
            "slabOrder": 320
        }),
        new ItemEntryBase(174, <ItemEntryModel>{
            "internalName": "EquipmentHats28",
            "slabOrder": 322
        }),
        new ItemEntryBase(175, <ItemEntryModel>{
            "internalName": "EquipmentHats22",
            "slabOrder": 321
        }),
        new ItemEntryBase(176, <ItemEntryModel>{
            "internalName": "EquipmentHats19",
            "slabOrder": 323
        }),
        new ItemEntryBase(177, <ItemEntryModel>{
            "internalName": "EquipmentHats53",
            "slabOrder": 328
        }),
        new ItemEntryBase(178, <ItemEntryModel>{
            "internalName": "EquipmentHats52",
            "slabOrder": 327
        }),
        new ItemEntryBase(179, <ItemEntryModel>{
            "internalName": "EquipmentHats54",
            "slabOrder": 329
        }),
        new ItemEntryBase(180, <ItemEntryModel>{
            "internalName": "EquipmentHats68",
            "slabOrder": 334
        }),
        new ItemEntryBase(181, <ItemEntryModel>{
            "internalName": "EquipmentHats70",
            "slabOrder": 335
        }),
        new ItemEntryBase(182, <ItemEntryModel>{
            "internalName": "EquipmentHats71",
            "slabOrder": 336
        }),
        new ItemEntryBase(183, <ItemEntryModel>{
            "internalName": "EquipmentHats74",
            "slabOrder": 337
        }),
        new ItemEntryBase(184, <ItemEntryModel>{
            "internalName": "EquipmentHats77",
            "slabOrder": 338
        }),
        new ItemEntryBase(185, <ItemEntryModel>{
            "internalName": "EquipmentHats83",
            "slabOrder": 339
        }),
        new ItemEntryBase(186, <ItemEntryModel>{
            "internalName": "EquipmentHats105",
            "slabOrder": 340
        }),
        new ItemEntryBase(187, <ItemEntryModel>{
            "internalName": "EquipmentHats106",
            "slabOrder": 341
        }),
        new ItemEntryBase(188, <ItemEntryModel>{
            "internalName": "EquipmentHats119",
            "slabOrder": 342
        }),
        new ItemEntryBase(189, <ItemEntryModel>{
            "internalName": "EquipmentHats123",
            "slabOrder": 343
        }),
        new ItemEntryBase(190, <ItemEntryModel>{
            "internalName": "EquipmentHats151",
            "slabOrder": 344
        }),
        new ItemEntryBase(191, <ItemEntryModel>{
            "internalName": "EquipmentHats84",
            "slabOrder": 409
        }),
        new ItemEntryBase(192, <ItemEntryModel>{
            "internalName": "EquipmentHats21",
            "slabOrder": 319
        }),
        new ItemEntryBase(193, <ItemEntryModel>{
            "internalName": "EquipmentHats23",
            "slabOrder": undefined
        }),
        new ItemEntryBase(194, <ItemEntryModel>{
            "internalName": "EquipmentHats24",
            "slabOrder": 397
        }),
        new ItemEntryBase(195, <ItemEntryModel>{
            "internalName": "EquipmentHats25",
            "slabOrder": 352
        }),
        new ItemEntryBase(196, <ItemEntryModel>{
            "internalName": "EquipmentHats107",
            "slabOrder": 353
        }),
        new ItemEntryBase(197, <ItemEntryModel>{
            "internalName": "EquipmentHats2",
            "slabOrder": 359
        }),
        new ItemEntryBase(198, <ItemEntryModel>{
            "internalName": "EquipmentHats27",
            "slabOrder": 356
        }),
        new ItemEntryBase(199, <ItemEntryModel>{
            "internalName": "EquipmentHats29",
            "slabOrder": 354
        }),
        new ItemEntryBase(200, <ItemEntryModel>{
            "internalName": "EquipmentHats30",
            "slabOrder": 357
        }),
        new ItemEntryBase(201, <ItemEntryModel>{
            "internalName": "EquipmentHats39",
            "slabOrder": 355
        }),
        new ItemEntryBase(202, <ItemEntryModel>{
            "internalName": "EquipmentHats42",
            "slabOrder": 373
        }),
        new ItemEntryBase(203, <ItemEntryModel>{
            "internalName": "EquipmentHats111",
            "slabOrder": 411
        }),
        new ItemEntryBase(204, <ItemEntryModel>{
            "internalName": "EquipmentHats44",
            "slabOrder": 358
        }),
        new ItemEntryBase(205, <ItemEntryModel>{
            "internalName": "EquipmentHats51",
            "slabOrder": 365
        }),
        new ItemEntryBase(206, <ItemEntryModel>{
            "internalName": "EquipmentHats55",
            "slabOrder": 377
        }),
        new ItemEntryBase(207, <ItemEntryModel>{
            "internalName": "EquipmentHats108",
            "slabOrder": 375
        }),
        new ItemEntryBase(208, <ItemEntryModel>{
            "internalName": "EquipmentHats56",
            "slabOrder": 367
        }),
        new ItemEntryBase(209, <ItemEntryModel>{
            "internalName": "EquipmentHats63",
            "slabOrder": 368
        }),
        new ItemEntryBase(210, <ItemEntryModel>{
            "internalName": "EquipmentHats64",
            "slabOrder": 361
        }),
        new ItemEntryBase(211, <ItemEntryModel>{
            "internalName": "EquipmentHats66",
            "slabOrder": 362
        }),
        new ItemEntryBase(212, <ItemEntryModel>{
            "internalName": "EquipmentHats67",
            "slabOrder": 360
        }),
        new ItemEntryBase(213, <ItemEntryModel>{
            "internalName": "EquipmentHats72",
            "slabOrder": undefined
        }),
        new ItemEntryBase(214, <ItemEntryModel>{
            "internalName": "EquipmentHats73",
            "slabOrder": 364
        }),
        new ItemEntryBase(215, <ItemEntryModel>{
            "internalName": "EquipmentHats75",
            "slabOrder": 378
        }),
        new ItemEntryBase(216, <ItemEntryModel>{
            "internalName": "EquipmentHats76",
            "slabOrder": 379
        }),
        new ItemEntryBase(217, <ItemEntryModel>{
            "internalName": "EquipmentHats78",
            "slabOrder": 384
        }),
        new ItemEntryBase(218, <ItemEntryModel>{
            "internalName": "EquipmentHats79",
            "slabOrder": 363
        }),
        new ItemEntryBase(219, <ItemEntryModel>{
            "internalName": "EquipmentHats20",
            "slabOrder": 316
        }),
        new ItemEntryBase(220, <ItemEntryModel>{
            "internalName": "TestObj13",
            "slabOrder": 324
        }),
        new ItemEntryBase(221, <ItemEntryModel>{
            "internalName": "EquipmentHats58",
            "slabOrder": 331
        }),
        new ItemEntryBase(222, <ItemEntryModel>{
            "internalName": "EquipmentHats3",
            "slabOrder": 317
        }),
        new ItemEntryBase(223, <ItemEntryModel>{
            "internalName": "EquipmentHats41",
            "slabOrder": 325
        }),
        new ItemEntryBase(224, <ItemEntryModel>{
            "internalName": "EquipmentHats59",
            "slabOrder": 332
        }),
        new ItemEntryBase(225, <ItemEntryModel>{
            "internalName": "EquipmentHats16",
            "slabOrder": 318
        }),
        new ItemEntryBase(226, <ItemEntryModel>{
            "internalName": "EquipmentHats26",
            "slabOrder": 326
        }),
        new ItemEntryBase(227, <ItemEntryModel>{
            "internalName": "EquipmentHats60",
            "slabOrder": 333
        }),
        new ItemEntryBase(228, <ItemEntryModel>{
            "internalName": "EquipmentPunching1",
            "slabOrder": 450
        }),
        new ItemEntryBase(229, <ItemEntryModel>{
            "internalName": "EquipmentPunching2",
            "slabOrder": 451
        }),
        new ItemEntryBase(230, <ItemEntryModel>{
            "internalName": "EquipmentPunching3",
            "slabOrder": 452
        }),
        new ItemEntryBase(231, <ItemEntryModel>{
            "internalName": "EquipmentPunching4",
            "slabOrder": 453
        }),
        new ItemEntryBase(232, <ItemEntryModel>{
            "internalName": "EquipmentPunching5",
            "slabOrder": 454
        }),
        new ItemEntryBase(233, <ItemEntryModel>{
            "internalName": "EquipmentPunching6",
            "slabOrder": 455
        }),
        new ItemEntryBase(234, <ItemEntryModel>{
            "internalName": "EquipmentPunching7",
            "slabOrder": 456
        }),
        new ItemEntryBase(235, <ItemEntryModel>{
            "internalName": "EquipmentPunching8",
            "slabOrder": 457
        }),
        new ItemEntryBase(236, <ItemEntryModel>{
            "internalName": "EquipmentPunching9",
            "slabOrder": 458
        }),
        new ItemEntryBase(237, <ItemEntryModel>{
            "internalName": "EquipmentPunching10",
            "slabOrder": 459
        }),
        new ItemEntryBase(238, <ItemEntryModel>{
            "internalName": "EquipmentPunching11",
            "slabOrder": 460
        }),
        new ItemEntryBase(239, <ItemEntryModel>{
            "internalName": "EquipmentPunching12",
            "slabOrder": 461
        }),
        new ItemEntryBase(240, <ItemEntryModel>{
            "internalName": "EquipmentPunching13",
            "slabOrder": 462
        }),
        new ItemEntryBase(241, <ItemEntryModel>{
            "internalName": "TestObj1",
            "slabOrder": 463
        }),
        new ItemEntryBase(242, <ItemEntryModel>{
            "internalName": "TestObj7",
            "slabOrder": 464
        }),
        new ItemEntryBase(243, <ItemEntryModel>{
            "internalName": "TestObj3",
            "slabOrder": 465
        }),
        new ItemEntryBase(244, <ItemEntryModel>{
            "internalName": "EquipmentSword1",
            "slabOrder": 466
        }),
        new ItemEntryBase(245, <ItemEntryModel>{
            "internalName": "EquipmentSword2",
            "slabOrder": 467
        }),
        new ItemEntryBase(246, <ItemEntryModel>{
            "internalName": "EquipmentSword3",
            "slabOrder": 468
        }),
        new ItemEntryBase(247, <ItemEntryModel>{
            "internalName": "EquipmentSword4",
            "slabOrder": 469
        }),
        new ItemEntryBase(248, <ItemEntryModel>{
            "internalName": "EquipmentSword5",
            "slabOrder": 470
        }),
        new ItemEntryBase(249, <ItemEntryModel>{
            "internalName": "EquipmentSword6",
            "slabOrder": 471
        }),
        new ItemEntryBase(250, <ItemEntryModel>{
            "internalName": "EquipmentSword7",
            "slabOrder": 472
        }),
        new ItemEntryBase(251, <ItemEntryModel>{
            "internalName": "EquipmentSword8",
            "slabOrder": 473
        }),
        new ItemEntryBase(252, <ItemEntryModel>{
            "internalName": "EquipmentSword9",
            "slabOrder": 474
        }),
        new ItemEntryBase(253, <ItemEntryModel>{
            "internalName": "EquipmentSword10",
            "slabOrder": 475
        }),
        new ItemEntryBase(254, <ItemEntryModel>{
            "internalName": "EquipmentSword11",
            "slabOrder": 476
        }),
        new ItemEntryBase(255, <ItemEntryModel>{
            "internalName": "TestObj4",
            "slabOrder": undefined
        }),
        new ItemEntryBase(256, <ItemEntryModel>{
            "internalName": "TestObj5",
            "slabOrder": undefined
        }),
        new ItemEntryBase(257, <ItemEntryModel>{
            "internalName": "TestObj8",
            "slabOrder": undefined
        }),
        new ItemEntryBase(258, <ItemEntryModel>{
            "internalName": "TestObj9",
            "slabOrder": undefined
        }),
        new ItemEntryBase(259, <ItemEntryModel>{
            "internalName": "TestObj10",
            "slabOrder": undefined
        }),
        new ItemEntryBase(260, <ItemEntryModel>{
            "internalName": "EquipmentWeapons1",
            "slabOrder": undefined
        }),
        new ItemEntryBase(261, <ItemEntryModel>{
            "internalName": "TestObj2",
            "slabOrder": undefined
        }),
        new ItemEntryBase(262, <ItemEntryModel>{
            "internalName": "EquipmentBows1",
            "slabOrder": 477
        }),
        new ItemEntryBase(263, <ItemEntryModel>{
            "internalName": "EquipmentBows3",
            "slabOrder": 478
        }),
        new ItemEntryBase(264, <ItemEntryModel>{
            "internalName": "EquipmentBows4",
            "slabOrder": 479
        }),
        new ItemEntryBase(265, <ItemEntryModel>{
            "internalName": "EquipmentBows5",
            "slabOrder": 480
        }),
        new ItemEntryBase(266, <ItemEntryModel>{
            "internalName": "EquipmentBows6",
            "slabOrder": 481
        }),
        new ItemEntryBase(267, <ItemEntryModel>{
            "internalName": "EquipmentBows7",
            "slabOrder": 482
        }),
        new ItemEntryBase(268, <ItemEntryModel>{
            "internalName": "EquipmentBows8",
            "slabOrder": 483
        }),
        new ItemEntryBase(269, <ItemEntryModel>{
            "internalName": "EquipmentBows9",
            "slabOrder": 484
        }),
        new ItemEntryBase(270, <ItemEntryModel>{
            "internalName": "EquipmentBows10",
            "slabOrder": 485
        }),
        new ItemEntryBase(271, <ItemEntryModel>{
            "internalName": "EquipmentBows11",
            "slabOrder": 486
        }),
        new ItemEntryBase(272, <ItemEntryModel>{
            "internalName": "EquipmentBows12",
            "slabOrder": 487
        }),
        new ItemEntryBase(273, <ItemEntryModel>{
            "internalName": "EquipmentBows13",
            "slabOrder": 488
        }),
        new ItemEntryBase(274, <ItemEntryModel>{
            "internalName": "EquipmentBows14",
            "slabOrder": 489
        }),
        new ItemEntryBase(275, <ItemEntryModel>{
            "internalName": "EquipmentBows15",
            "slabOrder": 490
        }),
        new ItemEntryBase(276, <ItemEntryModel>{
            "internalName": "EquipmentBows16",
            "slabOrder": 491
        }),
        new ItemEntryBase(277, <ItemEntryModel>{
            "internalName": "EquipmentWands1",
            "slabOrder": 492
        }),
        new ItemEntryBase(278, <ItemEntryModel>{
            "internalName": "EquipmentWands2",
            "slabOrder": 493
        }),
        new ItemEntryBase(279, <ItemEntryModel>{
            "internalName": "EquipmentWands5",
            "slabOrder": 494
        }),
        new ItemEntryBase(280, <ItemEntryModel>{
            "internalName": "EquipmentWands6",
            "slabOrder": 495
        }),
        new ItemEntryBase(281, <ItemEntryModel>{
            "internalName": "EquipmentWands3",
            "slabOrder": 496
        }),
        new ItemEntryBase(282, <ItemEntryModel>{
            "internalName": "EquipmentWands7",
            "slabOrder": 497
        }),
        new ItemEntryBase(283, <ItemEntryModel>{
            "internalName": "EquipmentWands8",
            "slabOrder": 498
        }),
        new ItemEntryBase(284, <ItemEntryModel>{
            "internalName": "EquipmentWands9",
            "slabOrder": 499
        }),
        new ItemEntryBase(285, <ItemEntryModel>{
            "internalName": "EquipmentWands10",
            "slabOrder": 500
        }),
        new ItemEntryBase(286, <ItemEntryModel>{
            "internalName": "EquipmentWands11",
            "slabOrder": 501
        }),
        new ItemEntryBase(287, <ItemEntryModel>{
            "internalName": "EquipmentWands12",
            "slabOrder": 502
        }),
        new ItemEntryBase(288, <ItemEntryModel>{
            "internalName": "EquipmentWands13",
            "slabOrder": 503
        }),
        new ItemEntryBase(289, <ItemEntryModel>{
            "internalName": "EquipmentWands14",
            "slabOrder": 504
        }),
        new ItemEntryBase(290, <ItemEntryModel>{
            "internalName": "EquipmentWands15",
            "slabOrder": 505
        }),
        new ItemEntryBase(291, <ItemEntryModel>{
            "internalName": "EquipmentWands4",
            "slabOrder": undefined
        }),
        new ItemEntryBase(292, <ItemEntryModel>{
            "internalName": "EquipmentShirts1",
            "slabOrder": 506
        }),
        new ItemEntryBase(293, <ItemEntryModel>{
            "internalName": "EquipmentShirts17",
            "slabOrder": 507
        }),
        new ItemEntryBase(294, <ItemEntryModel>{
            "internalName": "EquipmentShirts19",
            "slabOrder": 508
        }),
        new ItemEntryBase(295, <ItemEntryModel>{
            "internalName": "EquipmentShirts20",
            "slabOrder": 509
        }),
        new ItemEntryBase(296, <ItemEntryModel>{
            "internalName": "EquipmentShirts24",
            "slabOrder": 510
        }),
        new ItemEntryBase(297, <ItemEntryModel>{
            "internalName": "EquipmentShirts25",
            "slabOrder": 511
        }),
        new ItemEntryBase(298, <ItemEntryModel>{
            "internalName": "EquipmentShirts2",
            "slabOrder": 512
        }),
        new ItemEntryBase(299, <ItemEntryModel>{
            "internalName": "EquipmentShirts16",
            "slabOrder": 513
        }),
        new ItemEntryBase(300, <ItemEntryModel>{
            "internalName": "EquipmentShirts3",
            "slabOrder": 514
        }),
        new ItemEntryBase(301, <ItemEntryModel>{
            "internalName": "EquipmentShirts4",
            "slabOrder": undefined
        }),
        new ItemEntryBase(302, <ItemEntryModel>{
            "internalName": "EquipmentShirts7",
            "slabOrder": undefined
        }),
        new ItemEntryBase(303, <ItemEntryModel>{
            "internalName": "EquipmentShirts21",
            "slabOrder": 515
        }),
        new ItemEntryBase(304, <ItemEntryModel>{
            "internalName": "EquipmentShirts10",
            "slabOrder": 516
        }),
        new ItemEntryBase(305, <ItemEntryModel>{
            "internalName": "EquipmentShirts11",
            "slabOrder": 517
        }),
        new ItemEntryBase(306, <ItemEntryModel>{
            "internalName": "EquipmentShirts12",
            "slabOrder": 518
        }),
        new ItemEntryBase(307, <ItemEntryModel>{
            "internalName": "EquipmentShirts13",
            "slabOrder": 519
        }),
        new ItemEntryBase(308, <ItemEntryModel>{
            "internalName": "EquipmentShirts18",
            "slabOrder": 520
        }),
        new ItemEntryBase(309, <ItemEntryModel>{
            "internalName": "EquipmentShirts14",
            "slabOrder": 521
        }),
        new ItemEntryBase(310, <ItemEntryModel>{
            "internalName": "EquipmentShirts40",
            "slabOrder": 522
        }),
        new ItemEntryBase(311, <ItemEntryModel>{
            "internalName": "EquipmentShirts5",
            "slabOrder": 523
        }),
        new ItemEntryBase(312, <ItemEntryModel>{
            "internalName": "EquipmentShirts23",
            "slabOrder": 524
        }),
        new ItemEntryBase(313, <ItemEntryModel>{
            "internalName": "EquipmentShirts22",
            "slabOrder": 525
        }),
        new ItemEntryBase(314, <ItemEntryModel>{
            "internalName": "EquipmentShirts15",
            "slabOrder": 526
        }),
        new ItemEntryBase(315, <ItemEntryModel>{
            "internalName": "EquipmentShirts26",
            "slabOrder": 527
        }),
        new ItemEntryBase(316, <ItemEntryModel>{
            "internalName": "EquipmentShirts27",
            "slabOrder": 528
        }),
        new ItemEntryBase(317, <ItemEntryModel>{
            "internalName": "EquipmentShirts31",
            "slabOrder": 529
        }),
        new ItemEntryBase(318, <ItemEntryModel>{
            "internalName": "EquipmentShirts28",
            "slabOrder": 530
        }),
        new ItemEntryBase(319, <ItemEntryModel>{
            "internalName": "EquipmentShirts29",
            "slabOrder": 531
        }),
        new ItemEntryBase(320, <ItemEntryModel>{
            "internalName": "EquipmentShirts30",
            "slabOrder": 532
        }),
        new ItemEntryBase(321, <ItemEntryModel>{
            "internalName": "EquipmentShirts6",
            "slabOrder": 533
        }),
        new ItemEntryBase(322, <ItemEntryModel>{
            "internalName": "EquipmentShirts32",
            "slabOrder": 534
        }),
        new ItemEntryBase(323, <ItemEntryModel>{
            "internalName": "EquipmentShirts33",
            "slabOrder": 535
        }),
        new ItemEntryBase(324, <ItemEntryModel>{
            "internalName": "EquipmentShirts34",
            "slabOrder": 536
        }),
        new ItemEntryBase(325, <ItemEntryModel>{
            "internalName": "EquipmentShirts35",
            "slabOrder": 537
        }),
        new ItemEntryBase(326, <ItemEntryModel>{
            "internalName": "EquipmentShirts36",
            "slabOrder": 538
        }),
        new ItemEntryBase(327, <ItemEntryModel>{
            "internalName": "EquipmentShirts37",
            "slabOrder": 539
        }),
        new ItemEntryBase(328, <ItemEntryModel>{
            "internalName": "EquipmentShirts38",
            "slabOrder": 540
        }),
        new ItemEntryBase(329, <ItemEntryModel>{
            "internalName": "EquipmentShirts39",
            "slabOrder": 541
        }),
        new ItemEntryBase(330, <ItemEntryModel>{
            "internalName": "EquipmentShirts41",
            "slabOrder": 542
        }),
        new ItemEntryBase(331, <ItemEntryModel>{
            "internalName": "EquipmentShirts42",
            "slabOrder": 543
        }),
        new ItemEntryBase(332, <ItemEntryModel>{
            "internalName": "EquipmentPants1",
            "slabOrder": 544
        }),
        new ItemEntryBase(333, <ItemEntryModel>{
            "internalName": "EquipmentPants2",
            "slabOrder": 545
        }),
        new ItemEntryBase(334, <ItemEntryModel>{
            "internalName": "EquipmentPants3",
            "slabOrder": 546
        }),
        new ItemEntryBase(335, <ItemEntryModel>{
            "internalName": "EquipmentPants4",
            "slabOrder": 547
        }),
        new ItemEntryBase(336, <ItemEntryModel>{
            "internalName": "EquipmentPants17",
            "slabOrder": 548
        }),
        new ItemEntryBase(337, <ItemEntryModel>{
            "internalName": "EquipmentPants5",
            "slabOrder": 549
        }),
        new ItemEntryBase(338, <ItemEntryModel>{
            "internalName": "EquipmentPants6",
            "slabOrder": 550
        }),
        new ItemEntryBase(339, <ItemEntryModel>{
            "internalName": "EquipmentPants20",
            "slabOrder": 551
        }),
        new ItemEntryBase(340, <ItemEntryModel>{
            "internalName": "EquipmentPants21",
            "slabOrder": 552
        }),
        new ItemEntryBase(341, <ItemEntryModel>{
            "internalName": "EquipmentPants7",
            "slabOrder": undefined
        }),
        new ItemEntryBase(342, <ItemEntryModel>{
            "internalName": "EquipmentPants10",
            "slabOrder": 553
        }),
        new ItemEntryBase(343, <ItemEntryModel>{
            "internalName": "EquipmentPants11",
            "slabOrder": undefined
        }),
        new ItemEntryBase(344, <ItemEntryModel>{
            "internalName": "EquipmentPants12",
            "slabOrder": undefined
        }),
        new ItemEntryBase(345, <ItemEntryModel>{
            "internalName": "EquipmentPants13",
            "slabOrder": undefined
        }),
        new ItemEntryBase(346, <ItemEntryModel>{
            "internalName": "EquipmentPants14",
            "slabOrder": undefined
        }),
        new ItemEntryBase(347, <ItemEntryModel>{
            "internalName": "EquipmentPants15",
            "slabOrder": 554
        }),
        new ItemEntryBase(348, <ItemEntryModel>{
            "internalName": "EquipmentPants16",
            "slabOrder": 555
        }),
        new ItemEntryBase(349, <ItemEntryModel>{
            "internalName": "EquipmentPants18",
            "slabOrder": 556
        }),
        new ItemEntryBase(350, <ItemEntryModel>{
            "internalName": "EquipmentPants19",
            "slabOrder": 557
        }),
        new ItemEntryBase(351, <ItemEntryModel>{
            "internalName": "EquipmentPants22",
            "slabOrder": 558
        }),
        new ItemEntryBase(352, <ItemEntryModel>{
            "internalName": "EquipmentPants23",
            "slabOrder": 559
        }),
        new ItemEntryBase(353, <ItemEntryModel>{
            "internalName": "EquipmentPants9",
            "slabOrder": 560
        }),
        new ItemEntryBase(354, <ItemEntryModel>{
            "internalName": "EquipmentPants24",
            "slabOrder": 561
        }),
        new ItemEntryBase(355, <ItemEntryModel>{
            "internalName": "EquipmentPants25",
            "slabOrder": 562
        }),
        new ItemEntryBase(356, <ItemEntryModel>{
            "internalName": "EquipmentPants8",
            "slabOrder": 563
        }),
        new ItemEntryBase(357, <ItemEntryModel>{
            "internalName": "EquipmentPants26",
            "slabOrder": 564
        }),
        new ItemEntryBase(358, <ItemEntryModel>{
            "internalName": "EquipmentPants27",
            "slabOrder": 565
        }),
        new ItemEntryBase(359, <ItemEntryModel>{
            "internalName": "EquipmentPants29",
            "slabOrder": 566
        }),
        new ItemEntryBase(360, <ItemEntryModel>{
            "internalName": "EquipmentPants30",
            "slabOrder": 567
        }),
        new ItemEntryBase(361, <ItemEntryModel>{
            "internalName": "EquipmentPants31",
            "slabOrder": 568
        }),
        new ItemEntryBase(362, <ItemEntryModel>{
            "internalName": "EquipmentPants32",
            "slabOrder": 569
        }),
        new ItemEntryBase(363, <ItemEntryModel>{
            "internalName": "EquipmentPants33",
            "slabOrder": 570
        }),
        new ItemEntryBase(364, <ItemEntryModel>{
            "internalName": "EquipmentShoes1",
            "slabOrder": 571
        }),
        new ItemEntryBase(365, <ItemEntryModel>{
            "internalName": "EquipmentShoes9",
            "slabOrder": 572
        }),
        new ItemEntryBase(366, <ItemEntryModel>{
            "internalName": "EquipmentShoes10",
            "slabOrder": undefined
        }),
        new ItemEntryBase(367, <ItemEntryModel>{
            "internalName": "EquipmentShoes11",
            "slabOrder": undefined
        }),
        new ItemEntryBase(368, <ItemEntryModel>{
            "internalName": "EquipmentShoes12",
            "slabOrder": undefined
        }),
        new ItemEntryBase(369, <ItemEntryModel>{
            "internalName": "EquipmentShoes15",
            "slabOrder": 573
        }),
        new ItemEntryBase(370, <ItemEntryModel>{
            "internalName": "EquipmentShoes3",
            "slabOrder": 574
        }),
        new ItemEntryBase(371, <ItemEntryModel>{
            "internalName": "EquipmentShoes20",
            "slabOrder": 575
        }),
        new ItemEntryBase(372, <ItemEntryModel>{
            "internalName": "EquipmentShoes4",
            "slabOrder": 576
        }),
        new ItemEntryBase(373, <ItemEntryModel>{
            "internalName": "EquipmentShoes5",
            "slabOrder": 577
        }),
        new ItemEntryBase(374, <ItemEntryModel>{
            "internalName": "EquipmentShoes21",
            "slabOrder": 578
        }),
        new ItemEntryBase(375, <ItemEntryModel>{
            "internalName": "EquipmentShoes22",
            "slabOrder": 579
        }),
        new ItemEntryBase(376, <ItemEntryModel>{
            "internalName": "EquipmentShoes6",
            "slabOrder": undefined
        }),
        new ItemEntryBase(377, <ItemEntryModel>{
            "internalName": "EquipmentShoes7",
            "slabOrder": 580
        }),
        new ItemEntryBase(378, <ItemEntryModel>{
            "internalName": "EquipmentShoes8",
            "slabOrder": undefined
        }),
        new ItemEntryBase(379, <ItemEntryModel>{
            "internalName": "EquipmentShoes13",
            "slabOrder": undefined
        }),
        new ItemEntryBase(380, <ItemEntryModel>{
            "internalName": "EquipmentShoes14",
            "slabOrder": 586
        }),
        new ItemEntryBase(381, <ItemEntryModel>{
            "internalName": "EquipmentShoes16",
            "slabOrder": 581
        }),
        new ItemEntryBase(382, <ItemEntryModel>{
            "internalName": "EquipmentShoes17",
            "slabOrder": 582
        }),
        new ItemEntryBase(383, <ItemEntryModel>{
            "internalName": "EquipmentShoes18",
            "slabOrder": 583
        }),
        new ItemEntryBase(384, <ItemEntryModel>{
            "internalName": "EquipmentShoes19",
            "slabOrder": 584
        }),
        new ItemEntryBase(385, <ItemEntryModel>{
            "internalName": "EquipmentShoes2",
            "slabOrder": 585
        }),
        new ItemEntryBase(386, <ItemEntryModel>{
            "internalName": "EquipmentShoes23",
            "slabOrder": 587
        }),
        new ItemEntryBase(387, <ItemEntryModel>{
            "internalName": "EquipmentShoes26",
            "slabOrder": 588
        }),
        new ItemEntryBase(388, <ItemEntryModel>{
            "internalName": "EquipmentShoes27",
            "slabOrder": 589
        }),
        new ItemEntryBase(389, <ItemEntryModel>{
            "internalName": "EquipmentShoes28",
            "slabOrder": 590
        }),
        new ItemEntryBase(390, <ItemEntryModel>{
            "internalName": "EquipmentShoes29",
            "slabOrder": 591
        }),
        new ItemEntryBase(391, <ItemEntryModel>{
            "internalName": "EquipmentShoes30",
            "slabOrder": 592
        }),
        new ItemEntryBase(392, <ItemEntryModel>{
            "internalName": "EquipmentShoes31",
            "slabOrder": 593
        }),
        new ItemEntryBase(393, <ItemEntryModel>{
            "internalName": "EquipmentShoes32",
            "slabOrder": 594
        }),
        new ItemEntryBase(394, <ItemEntryModel>{
            "internalName": "EquipmentShoes33",
            "slabOrder": 595
        }),
        new ItemEntryBase(395, <ItemEntryModel>{
            "internalName": "EquipmentShoes39",
            "slabOrder": 596
        }),
        new ItemEntryBase(396, <ItemEntryModel>{
            "internalName": "EquipmentShoes24",
            "slabOrder": 597
        }),
        new ItemEntryBase(397, <ItemEntryModel>{
            "internalName": "EquipmentShoes25",
            "slabOrder": 598
        }),
        new ItemEntryBase(398, <ItemEntryModel>{
            "internalName": "EquipmentShoes34",
            "slabOrder": 599
        }),
        new ItemEntryBase(399, <ItemEntryModel>{
            "internalName": "EquipmentShoes35",
            "slabOrder": 600
        }),
        new ItemEntryBase(400, <ItemEntryModel>{
            "internalName": "EquipmentShoes36",
            "slabOrder": 601
        }),
        new ItemEntryBase(401, <ItemEntryModel>{
            "internalName": "EquipmentShoes37",
            "slabOrder": 602
        }),
        new ItemEntryBase(402, <ItemEntryModel>{
            "internalName": "EquipmentShoes38",
            "slabOrder": 603
        }),
        new ItemEntryBase(403, <ItemEntryModel>{
            "internalName": "EquipmentShoes40",
            "slabOrder": 604
        }),
        new ItemEntryBase(404, <ItemEntryModel>{
            "internalName": "EquipmentShoes41",
            "slabOrder": 605
        }),
        new ItemEntryBase(405, <ItemEntryModel>{
            "internalName": "EquipmentShoes42",
            "slabOrder": 606
        }),
        new ItemEntryBase(406, <ItemEntryModel>{
            "internalName": "EquipmentPendant1",
            "slabOrder": undefined
        }),
        new ItemEntryBase(407, <ItemEntryModel>{
            "internalName": "EquipmentPendant2",
            "slabOrder": undefined
        }),
        new ItemEntryBase(408, <ItemEntryModel>{
            "internalName": "EquipmentPendant3",
            "slabOrder": undefined
        }),
        new ItemEntryBase(409, <ItemEntryModel>{
            "internalName": "EquipmentPendant4",
            "slabOrder": undefined
        }),
        new ItemEntryBase(410, <ItemEntryModel>{
            "internalName": "EquipmentPendant5",
            "slabOrder": undefined
        }),
        new ItemEntryBase(411, <ItemEntryModel>{
            "internalName": "EquipmentPendant6",
            "slabOrder": undefined
        }),
        new ItemEntryBase(412, <ItemEntryModel>{
            "internalName": "EquipmentPendant7",
            "slabOrder": undefined
        }),
        new ItemEntryBase(413, <ItemEntryModel>{
            "internalName": "EquipmentPendant8",
            "slabOrder": undefined
        }),
        new ItemEntryBase(414, <ItemEntryModel>{
            "internalName": "EquipmentPendant9",
            "slabOrder": 607
        }),
        new ItemEntryBase(415, <ItemEntryModel>{
            "internalName": "EquipmentPendant10",
            "slabOrder": 609
        }),
        new ItemEntryBase(416, <ItemEntryModel>{
            "internalName": "EquipmentPendant11",
            "slabOrder": 610
        }),
        new ItemEntryBase(417, <ItemEntryModel>{
            "internalName": "EquipmentPendant12",
            "slabOrder": 611
        }),
        new ItemEntryBase(418, <ItemEntryModel>{
            "internalName": "EquipmentPendant13",
            "slabOrder": undefined
        }),
        new ItemEntryBase(419, <ItemEntryModel>{
            "internalName": "EquipmentPendant14",
            "slabOrder": 612
        }),
        new ItemEntryBase(420, <ItemEntryModel>{
            "internalName": "EquipmentPendant15",
            "slabOrder": undefined
        }),
        new ItemEntryBase(421, <ItemEntryModel>{
            "internalName": "EquipmentPendant16",
            "slabOrder": 613
        }),
        new ItemEntryBase(422, <ItemEntryModel>{
            "internalName": "EquipmentPendant17",
            "slabOrder": 614
        }),
        new ItemEntryBase(423, <ItemEntryModel>{
            "internalName": "EquipmentPendant18",
            "slabOrder": 615
        }),
        new ItemEntryBase(424, <ItemEntryModel>{
            "internalName": "EquipmentPendant19",
            "slabOrder": 616
        }),
        new ItemEntryBase(425, <ItemEntryModel>{
            "internalName": "EquipmentPendant20",
            "slabOrder": 618
        }),
        new ItemEntryBase(426, <ItemEntryModel>{
            "internalName": "EquipmentPendant21",
            "slabOrder": 619
        }),
        new ItemEntryBase(427, <ItemEntryModel>{
            "internalName": "EquipmentPendant22",
            "slabOrder": 620
        }),
        new ItemEntryBase(428, <ItemEntryModel>{
            "internalName": "EquipmentPendant23",
            "slabOrder": 621
        }),
        new ItemEntryBase(429, <ItemEntryModel>{
            "internalName": "EquipmentPendant24",
            "slabOrder": 622
        }),
        new ItemEntryBase(430, <ItemEntryModel>{
            "internalName": "EquipmentPendant25",
            "slabOrder": 623
        }),
        new ItemEntryBase(431, <ItemEntryModel>{
            "internalName": "EquipmentPendant26",
            "slabOrder": 624
        }),
        new ItemEntryBase(432, <ItemEntryModel>{
            "internalName": "EquipmentPendant27",
            "slabOrder": 625
        }),
        new ItemEntryBase(433, <ItemEntryModel>{
            "internalName": "EquipmentPendant28",
            "slabOrder": 627
        }),
        new ItemEntryBase(434, <ItemEntryModel>{
            "internalName": "EquipmentPendant29",
            "slabOrder": 629
        }),
        new ItemEntryBase(435, <ItemEntryModel>{
            "internalName": "EquipmentPendant30",
            "slabOrder": 630
        }),
        new ItemEntryBase(436, <ItemEntryModel>{
            "internalName": "EquipmentPendant31",
            "slabOrder": 628
        }),
        new ItemEntryBase(437, <ItemEntryModel>{
            "internalName": "EquipmentPendant32",
            "slabOrder": 608
        }),
        new ItemEntryBase(438, <ItemEntryModel>{
            "internalName": "EquipmentPendant33",
            "slabOrder": 631
        }),
        new ItemEntryBase(439, <ItemEntryModel>{
            "internalName": "EquipmentPendant34",
            "slabOrder": 617
        }),
        new ItemEntryBase(440, <ItemEntryModel>{
            "internalName": "EquipmentPendant35",
            "slabOrder": 632
        }),
        new ItemEntryBase(441, <ItemEntryModel>{
            "internalName": "EquipmentPendant36",
            "slabOrder": 626
        }),
        new ItemEntryBase(442, <ItemEntryModel>{
            "internalName": "EquipmentRings1",
            "slabOrder": undefined
        }),
        new ItemEntryBase(443, <ItemEntryModel>{
            "internalName": "EquipmentRings2",
            "slabOrder": 633
        }),
        new ItemEntryBase(444, <ItemEntryModel>{
            "internalName": "EquipmentRings3",
            "slabOrder": 634
        }),
        new ItemEntryBase(445, <ItemEntryModel>{
            "internalName": "EquipmentRings4",
            "slabOrder": undefined
        }),
        new ItemEntryBase(446, <ItemEntryModel>{
            "internalName": "EquipmentRings5",
            "slabOrder": undefined
        }),
        new ItemEntryBase(447, <ItemEntryModel>{
            "internalName": "EquipmentRings6",
            "slabOrder": 635
        }),
        new ItemEntryBase(448, <ItemEntryModel>{
            "internalName": "EquipmentRings7",
            "slabOrder": 636
        }),
        new ItemEntryBase(449, <ItemEntryModel>{
            "internalName": "EquipmentRings8",
            "slabOrder": undefined
        }),
        new ItemEntryBase(450, <ItemEntryModel>{
            "internalName": "EquipmentRings9",
            "slabOrder": undefined
        }),
        new ItemEntryBase(451, <ItemEntryModel>{
            "internalName": "EquipmentRings10",
            "slabOrder": undefined
        }),
        new ItemEntryBase(452, <ItemEntryModel>{
            "internalName": "EquipmentRings11",
            "slabOrder": 637
        }),
        new ItemEntryBase(453, <ItemEntryModel>{
            "internalName": "EquipmentRingsFishing1",
            "slabOrder": 647
        }),
        new ItemEntryBase(454, <ItemEntryModel>{
            "internalName": "EquipmentRingsFishing2",
            "slabOrder": 648
        }),
        new ItemEntryBase(455, <ItemEntryModel>{
            "internalName": "EquipmentRingsFishing3",
            "slabOrder": 649
        }),
        new ItemEntryBase(456, <ItemEntryModel>{
            "internalName": "EquipmentRings12",
            "slabOrder": 638
        }),
        new ItemEntryBase(457, <ItemEntryModel>{
            "internalName": "EquipmentRings13",
            "slabOrder": 639
        }),
        new ItemEntryBase(458, <ItemEntryModel>{
            "internalName": "EquipmentRings14",
            "slabOrder": 640
        }),
        new ItemEntryBase(459, <ItemEntryModel>{
            "internalName": "EquipmentRings15",
            "slabOrder": 641
        }),
        new ItemEntryBase(460, <ItemEntryModel>{
            "internalName": "EquipmentRings16",
            "slabOrder": 642
        }),
        new ItemEntryBase(461, <ItemEntryModel>{
            "internalName": "EquipmentRings21",
            "slabOrder": 643
        }),
        new ItemEntryBase(462, <ItemEntryModel>{
            "internalName": "EquipmentRings20",
            "slabOrder": 644
        }),
        new ItemEntryBase(463, <ItemEntryModel>{
            "internalName": "EquipmentRings19",
            "slabOrder": 645
        }),
        new ItemEntryBase(464, <ItemEntryModel>{
            "internalName": "EquipmentRings22",
            "slabOrder": 650
        }),
        new ItemEntryBase(465, <ItemEntryModel>{
            "internalName": "EquipmentRings18",
            "slabOrder": 651
        }),
        new ItemEntryBase(466, <ItemEntryModel>{
            "internalName": "EquipmentRings23",
            "slabOrder": 653
        }),
        new ItemEntryBase(467, <ItemEntryModel>{
            "internalName": "EquipmentRings24",
            "slabOrder": 654
        }),
        new ItemEntryBase(468, <ItemEntryModel>{
            "internalName": "EquipmentRings25",
            "slabOrder": 655
        }),
        new ItemEntryBase(469, <ItemEntryModel>{
            "internalName": "EquipmentRings26",
            "slabOrder": 656
        }),
        new ItemEntryBase(470, <ItemEntryModel>{
            "internalName": "EquipmentRings27",
            "slabOrder": 657
        }),
        new ItemEntryBase(471, <ItemEntryModel>{
            "internalName": "EquipmentRings28",
            "slabOrder": 658
        }),
        new ItemEntryBase(472, <ItemEntryModel>{
            "internalName": "EquipmentRings29",
            "slabOrder": 659
        }),
        new ItemEntryBase(473, <ItemEntryModel>{
            "internalName": "EquipmentRings30",
            "slabOrder": 661
        }),
        new ItemEntryBase(474, <ItemEntryModel>{
            "internalName": "EquipmentRings31",
            "slabOrder": 663
        }),
        new ItemEntryBase(475, <ItemEntryModel>{
            "internalName": "EquipmentRings32",
            "slabOrder": 664
        }),
        new ItemEntryBase(476, <ItemEntryModel>{
            "internalName": "EquipmentRings33",
            "slabOrder": 662
        }),
        new ItemEntryBase(477, <ItemEntryModel>{
            "internalName": "EquipmentRings34",
            "slabOrder": 665
        }),
        new ItemEntryBase(478, <ItemEntryModel>{
            "internalName": "EquipmentRings35",
            "slabOrder": 660
        }),
        new ItemEntryBase(479, <ItemEntryModel>{
            "internalName": "EquipmentRings36",
            "slabOrder": 652
        }),
        new ItemEntryBase(480, <ItemEntryModel>{
            "internalName": "EquipmentRings37",
            "slabOrder": 666
        }),
        new ItemEntryBase(481, <ItemEntryModel>{
            "internalName": "EquipmentRings38",
            "slabOrder": 646
        }),
        new ItemEntryBase(482, <ItemEntryModel>{
            "internalName": "EquipmentRingsChat1",
            "slabOrder": 668
        }),
        new ItemEntryBase(483, <ItemEntryModel>{
            "internalName": "EquipmentRingsChat2",
            "slabOrder": 669
        }),
        new ItemEntryBase(484, <ItemEntryModel>{
            "internalName": "EquipmentRingsChat3",
            "slabOrder": 670
        }),
        new ItemEntryBase(485, <ItemEntryModel>{
            "internalName": "EquipmentRingsChat4",
            "slabOrder": 671
        }),
        new ItemEntryBase(486, <ItemEntryModel>{
            "internalName": "EquipmentRingsChat5",
            "slabOrder": 672
        }),
        new ItemEntryBase(487, <ItemEntryModel>{
            "internalName": "EquipmentRingsChat6",
            "slabOrder": 675
        }),
        new ItemEntryBase(488, <ItemEntryModel>{
            "internalName": "EquipmentRingsChat8",
            "slabOrder": undefined
        }),
        new ItemEntryBase(489, <ItemEntryModel>{
            "internalName": "EquipmentRingsChat9",
            "slabOrder": 674
        }),
        new ItemEntryBase(490, <ItemEntryModel>{
            "internalName": "EquipmentRingsChat10",
            "slabOrder": 667
        }),
        new ItemEntryBase(491, <ItemEntryModel>{
            "internalName": "EquipmentRingsChat11",
            "slabOrder": 673
        }),
        new ItemEntryBase(492, <ItemEntryModel>{
            "internalName": "EquipmentRingsChat12",
            "slabOrder": undefined
        }),
        new ItemEntryBase(493, <ItemEntryModel>{
            "internalName": "EquipmentRingsChat13",
            "slabOrder": undefined
        }),
        new ItemEntryBase(494, <ItemEntryModel>{
            "internalName": "EquipmentRingsChat14",
            "slabOrder": undefined
        }),
        new ItemEntryBase(495, <ItemEntryModel>{
            "internalName": "EquipmentRingsChat15",
            "slabOrder": undefined
        }),
        new ItemEntryBase(496, <ItemEntryModel>{
            "internalName": "EquipmentCape0",
            "slabOrder": 682
        }),
        new ItemEntryBase(497, <ItemEntryModel>{
            "internalName": "EquipmentCape1",
            "slabOrder": undefined
        }),
        new ItemEntryBase(498, <ItemEntryModel>{
            "internalName": "EquipmentCape2",
            "slabOrder": 683
        }),
        new ItemEntryBase(499, <ItemEntryModel>{
            "internalName": "EquipmentCape3",
            "slabOrder": 676
        }),
        new ItemEntryBase(500, <ItemEntryModel>{
            "internalName": "EquipmentCape4",
            "slabOrder": 677
        }),
        new ItemEntryBase(501, <ItemEntryModel>{
            "internalName": "EquipmentCape5",
            "slabOrder": 678
        }),
        new ItemEntryBase(502, <ItemEntryModel>{
            "internalName": "EquipmentCape6",
            "slabOrder": 679
        }),
        new ItemEntryBase(503, <ItemEntryModel>{
            "internalName": "EquipmentCape7",
            "slabOrder": 684
        }),
        new ItemEntryBase(504, <ItemEntryModel>{
            "internalName": "EquipmentCape8",
            "slabOrder": 685
        }),
        new ItemEntryBase(505, <ItemEntryModel>{
            "internalName": "EquipmentCape9",
            "slabOrder": 686
        }),
        new ItemEntryBase(506, <ItemEntryModel>{
            "internalName": "EquipmentCape10",
            "slabOrder": 687
        }),
        new ItemEntryBase(507, <ItemEntryModel>{
            "internalName": "EquipmentCape11",
            "slabOrder": 688
        }),
        new ItemEntryBase(508, <ItemEntryModel>{
            "internalName": "EquipmentCape12",
            "slabOrder": 689
        }),
        new ItemEntryBase(509, <ItemEntryModel>{
            "internalName": "EquipmentCape13",
            "slabOrder": 680
        }),
        new ItemEntryBase(510, <ItemEntryModel>{
            "internalName": "EquipmentCape14",
            "slabOrder": 690
        }),
        new ItemEntryBase(511, <ItemEntryModel>{
            "internalName": "EquipmentCape15",
            "slabOrder": 691
        }),
        new ItemEntryBase(512, <ItemEntryModel>{
            "internalName": "EquipmentCape16",
            "slabOrder": 692
        }),
        new ItemEntryBase(513, <ItemEntryModel>{
            "internalName": "EquipmentCape17",
            "slabOrder": 681
        }),
        new ItemEntryBase(514, <ItemEntryModel>{
            "internalName": "EquipmentCape18",
            "slabOrder": 693
        }),
        new ItemEntryBase(515, <ItemEntryModel>{
            "internalName": "EquipmentCape19",
            "slabOrder": 694
        }),
        new ItemEntryBase(516, <ItemEntryModel>{
            "internalName": "EquipmentCape20",
            "slabOrder": 695
        }),
        new ItemEntryBase(517, <ItemEntryModel>{
            "internalName": "EquipmentCape21",
            "slabOrder": 696
        }),
        new ItemEntryBase(518, <ItemEntryModel>{
            "internalName": "EquipmentCape22",
            "slabOrder": 697
        }),
        new ItemEntryBase(519, <ItemEntryModel>{
            "internalName": "EquipmentCape23",
            "slabOrder": 698
        }),
        new ItemEntryBase(520, <ItemEntryModel>{
            "internalName": "EquipmentCape24",
            "slabOrder": 699
        }),
        new ItemEntryBase(521, <ItemEntryModel>{
            "internalName": "StampA1",
            "slabOrder": 1548
        }),
        new ItemEntryBase(522, <ItemEntryModel>{
            "internalName": "StampA2",
            "slabOrder": 1549
        }),
        new ItemEntryBase(523, <ItemEntryModel>{
            "internalName": "StampA3",
            "slabOrder": 1550
        }),
        new ItemEntryBase(524, <ItemEntryModel>{
            "internalName": "StampA4",
            "slabOrder": 1551
        }),
        new ItemEntryBase(525, <ItemEntryModel>{
            "internalName": "StampA5",
            "slabOrder": 1552
        }),
        new ItemEntryBase(526, <ItemEntryModel>{
            "internalName": "StampA6",
            "slabOrder": 1553
        }),
        new ItemEntryBase(527, <ItemEntryModel>{
            "internalName": "StampA7",
            "slabOrder": 1554
        }),
        new ItemEntryBase(528, <ItemEntryModel>{
            "internalName": "StampA8",
            "slabOrder": 1555
        }),
        new ItemEntryBase(529, <ItemEntryModel>{
            "internalName": "StampA9",
            "slabOrder": 1556
        }),
        new ItemEntryBase(530, <ItemEntryModel>{
            "internalName": "StampA10",
            "slabOrder": 1557
        }),
        new ItemEntryBase(531, <ItemEntryModel>{
            "internalName": "StampA11",
            "slabOrder": 1558
        }),
        new ItemEntryBase(532, <ItemEntryModel>{
            "internalName": "StampA12",
            "slabOrder": 1559
        }),
        new ItemEntryBase(533, <ItemEntryModel>{
            "internalName": "StampA13",
            "slabOrder": 1560
        }),
        new ItemEntryBase(534, <ItemEntryModel>{
            "internalName": "StampA14",
            "slabOrder": 1561
        }),
        new ItemEntryBase(535, <ItemEntryModel>{
            "internalName": "StampA15",
            "slabOrder": 1562
        }),
        new ItemEntryBase(536, <ItemEntryModel>{
            "internalName": "StampA16",
            "slabOrder": 1563
        }),
        new ItemEntryBase(537, <ItemEntryModel>{
            "internalName": "StampA17",
            "slabOrder": 1564
        }),
        new ItemEntryBase(538, <ItemEntryModel>{
            "internalName": "StampA18",
            "slabOrder": 1565
        }),
        new ItemEntryBase(539, <ItemEntryModel>{
            "internalName": "StampA19",
            "slabOrder": 1566
        }),
        new ItemEntryBase(540, <ItemEntryModel>{
            "internalName": "StampA20",
            "slabOrder": 1567
        }),
        new ItemEntryBase(541, <ItemEntryModel>{
            "internalName": "StampA21",
            "slabOrder": 1568
        }),
        new ItemEntryBase(542, <ItemEntryModel>{
            "internalName": "StampA22",
            "slabOrder": 1569
        }),
        new ItemEntryBase(543, <ItemEntryModel>{
            "internalName": "StampA23",
            "slabOrder": 1570
        }),
        new ItemEntryBase(544, <ItemEntryModel>{
            "internalName": "StampA24",
            "slabOrder": 1571
        }),
        new ItemEntryBase(545, <ItemEntryModel>{
            "internalName": "StampA25",
            "slabOrder": 1572
        }),
        new ItemEntryBase(546, <ItemEntryModel>{
            "internalName": "StampA26",
            "slabOrder": 1573
        }),
        new ItemEntryBase(547, <ItemEntryModel>{
            "internalName": "StampA27",
            "slabOrder": 1574
        }),
        new ItemEntryBase(548, <ItemEntryModel>{
            "internalName": "StampA28",
            "slabOrder": 1575
        }),
        new ItemEntryBase(549, <ItemEntryModel>{
            "internalName": "StampA29",
            "slabOrder": 1576
        }),
        new ItemEntryBase(550, <ItemEntryModel>{
            "internalName": "StampA30",
            "slabOrder": 1577
        }),
        new ItemEntryBase(551, <ItemEntryModel>{
            "internalName": "StampA31",
            "slabOrder": 1578
        }),
        new ItemEntryBase(552, <ItemEntryModel>{
            "internalName": "StampA32",
            "slabOrder": 1579
        }),
        new ItemEntryBase(553, <ItemEntryModel>{
            "internalName": "StampA33",
            "slabOrder": 1580
        }),
        new ItemEntryBase(554, <ItemEntryModel>{
            "internalName": "StampA34",
            "slabOrder": 1581
        }),
        new ItemEntryBase(555, <ItemEntryModel>{
            "internalName": "StampA35",
            "slabOrder": 1582
        }),
        new ItemEntryBase(556, <ItemEntryModel>{
            "internalName": "StampA36",
            "slabOrder": 1583
        }),
        new ItemEntryBase(557, <ItemEntryModel>{
            "internalName": "StampA37",
            "slabOrder": 1584
        }),
        new ItemEntryBase(558, <ItemEntryModel>{
            "internalName": "StampA38",
            "slabOrder": 1585
        }),
        new ItemEntryBase(559, <ItemEntryModel>{
            "internalName": "StampA39",
            "slabOrder": 1586
        }),
        new ItemEntryBase(560, <ItemEntryModel>{
            "internalName": "StampA40",
            "slabOrder": 1587
        }),
        new ItemEntryBase(561, <ItemEntryModel>{
            "internalName": "StampA41",
            "slabOrder": 1588
        }),
        new ItemEntryBase(562, <ItemEntryModel>{
            "internalName": "StampA42",
            "slabOrder": 1589
        }),
        new ItemEntryBase(563, <ItemEntryModel>{
            "internalName": "StampA43",
            "slabOrder": 1590
        }),
        new ItemEntryBase(564, <ItemEntryModel>{
            "internalName": "StampA44",
            "slabOrder": 1591
        }),
        new ItemEntryBase(565, <ItemEntryModel>{
            "internalName": "StampB1",
            "slabOrder": 1592
        }),
        new ItemEntryBase(566, <ItemEntryModel>{
            "internalName": "StampB2",
            "slabOrder": 1593
        }),
        new ItemEntryBase(567, <ItemEntryModel>{
            "internalName": "StampB3",
            "slabOrder": 1594
        }),
        new ItemEntryBase(568, <ItemEntryModel>{
            "internalName": "StampB4",
            "slabOrder": 1595
        }),
        new ItemEntryBase(569, <ItemEntryModel>{
            "internalName": "StampB5",
            "slabOrder": 1596
        }),
        new ItemEntryBase(570, <ItemEntryModel>{
            "internalName": "StampB6",
            "slabOrder": 1597
        }),
        new ItemEntryBase(571, <ItemEntryModel>{
            "internalName": "StampB7",
            "slabOrder": 1598
        }),
        new ItemEntryBase(572, <ItemEntryModel>{
            "internalName": "StampB8",
            "slabOrder": 1599
        }),
        new ItemEntryBase(573, <ItemEntryModel>{
            "internalName": "StampB9",
            "slabOrder": 1600
        }),
        new ItemEntryBase(574, <ItemEntryModel>{
            "internalName": "StampB10",
            "slabOrder": 1601
        }),
        new ItemEntryBase(575, <ItemEntryModel>{
            "internalName": "StampB11",
            "slabOrder": 1602
        }),
        new ItemEntryBase(576, <ItemEntryModel>{
            "internalName": "StampB12",
            "slabOrder": 1603
        }),
        new ItemEntryBase(577, <ItemEntryModel>{
            "internalName": "StampB13",
            "slabOrder": 1604
        }),
        new ItemEntryBase(578, <ItemEntryModel>{
            "internalName": "StampB14",
            "slabOrder": 1605
        }),
        new ItemEntryBase(579, <ItemEntryModel>{
            "internalName": "StampB15",
            "slabOrder": 1606
        }),
        new ItemEntryBase(580, <ItemEntryModel>{
            "internalName": "StampB16",
            "slabOrder": 1607
        }),
        new ItemEntryBase(581, <ItemEntryModel>{
            "internalName": "StampB17",
            "slabOrder": 1608
        }),
        new ItemEntryBase(582, <ItemEntryModel>{
            "internalName": "StampB18",
            "slabOrder": 1609
        }),
        new ItemEntryBase(583, <ItemEntryModel>{
            "internalName": "StampB19",
            "slabOrder": 1610
        }),
        new ItemEntryBase(584, <ItemEntryModel>{
            "internalName": "StampB20",
            "slabOrder": 1611
        }),
        new ItemEntryBase(585, <ItemEntryModel>{
            "internalName": "StampB21",
            "slabOrder": 1612
        }),
        new ItemEntryBase(586, <ItemEntryModel>{
            "internalName": "StampB22",
            "slabOrder": 1613
        }),
        new ItemEntryBase(587, <ItemEntryModel>{
            "internalName": "StampB23",
            "slabOrder": 1614
        }),
        new ItemEntryBase(588, <ItemEntryModel>{
            "internalName": "StampB24",
            "slabOrder": 1615
        }),
        new ItemEntryBase(589, <ItemEntryModel>{
            "internalName": "StampB25",
            "slabOrder": 1616
        }),
        new ItemEntryBase(590, <ItemEntryModel>{
            "internalName": "StampB26",
            "slabOrder": 1617
        }),
        new ItemEntryBase(591, <ItemEntryModel>{
            "internalName": "StampB27",
            "slabOrder": 1618
        }),
        new ItemEntryBase(592, <ItemEntryModel>{
            "internalName": "StampB28",
            "slabOrder": 1619
        }),
        new ItemEntryBase(593, <ItemEntryModel>{
            "internalName": "StampB29",
            "slabOrder": 1620
        }),
        new ItemEntryBase(594, <ItemEntryModel>{
            "internalName": "StampB30",
            "slabOrder": 1621
        }),
        new ItemEntryBase(595, <ItemEntryModel>{
            "internalName": "StampB31",
            "slabOrder": 1622
        }),
        new ItemEntryBase(596, <ItemEntryModel>{
            "internalName": "StampB32",
            "slabOrder": 1623
        }),
        new ItemEntryBase(597, <ItemEntryModel>{
            "internalName": "StampB33",
            "slabOrder": 1624
        }),
        new ItemEntryBase(598, <ItemEntryModel>{
            "internalName": "StampB34",
            "slabOrder": 1625
        }),
        new ItemEntryBase(599, <ItemEntryModel>{
            "internalName": "StampB35",
            "slabOrder": 1626
        }),
        new ItemEntryBase(600, <ItemEntryModel>{
            "internalName": "StampB36",
            "slabOrder": 1627
        }),
        new ItemEntryBase(601, <ItemEntryModel>{
            "internalName": "StampB37",
            "slabOrder": 1628
        }),
        new ItemEntryBase(602, <ItemEntryModel>{
            "internalName": "StampB38",
            "slabOrder": 1629
        }),
        new ItemEntryBase(603, <ItemEntryModel>{
            "internalName": "StampB39",
            "slabOrder": 1630
        }),
        new ItemEntryBase(604, <ItemEntryModel>{
            "internalName": "StampB40",
            "slabOrder": 1631
        }),
        new ItemEntryBase(605, <ItemEntryModel>{
            "internalName": "StampB41",
            "slabOrder": 1632
        }),
        new ItemEntryBase(606, <ItemEntryModel>{
            "internalName": "StampB42",
            "slabOrder": 1633
        }),
        new ItemEntryBase(607, <ItemEntryModel>{
            "internalName": "StampB43",
            "slabOrder": 1634
        }),
        new ItemEntryBase(608, <ItemEntryModel>{
            "internalName": "StampB44",
            "slabOrder": 1635
        }),
        new ItemEntryBase(609, <ItemEntryModel>{
            "internalName": "StampB45",
            "slabOrder": 1636
        }),
        new ItemEntryBase(610, <ItemEntryModel>{
            "internalName": "StampB46",
            "slabOrder": 1637
        }),
        new ItemEntryBase(611, <ItemEntryModel>{
            "internalName": "StampB47",
            "slabOrder": 1638
        }),
        new ItemEntryBase(612, <ItemEntryModel>{
            "internalName": "StampB48",
            "slabOrder": 1639
        }),
        new ItemEntryBase(613, <ItemEntryModel>{
            "internalName": "StampB49",
            "slabOrder": 1640
        }),
        new ItemEntryBase(614, <ItemEntryModel>{
            "internalName": "StampB50",
            "slabOrder": 1641
        }),
        new ItemEntryBase(615, <ItemEntryModel>{
            "internalName": "StampB51",
            "slabOrder": 1642
        }),
        new ItemEntryBase(616, <ItemEntryModel>{
            "internalName": "StampB52",
            "slabOrder": 1643
        }),
        new ItemEntryBase(617, <ItemEntryModel>{
            "internalName": "StampB53",
            "slabOrder": 1644
        }),
        new ItemEntryBase(618, <ItemEntryModel>{
            "internalName": "StampB54",
            "slabOrder": 1645
        }),
        new ItemEntryBase(619, <ItemEntryModel>{
            "internalName": "StampB55",
            "slabOrder": 1646
        }),
        new ItemEntryBase(620, <ItemEntryModel>{
            "internalName": "StampB56",
            "slabOrder": 1647
        }),
        new ItemEntryBase(621, <ItemEntryModel>{
            "internalName": "StampB57",
            "slabOrder": 1648
        }),
        new ItemEntryBase(622, <ItemEntryModel>{
            "internalName": "StampC1",
            "slabOrder": 1649
        }),
        new ItemEntryBase(623, <ItemEntryModel>{
            "internalName": "StampC2",
            "slabOrder": 1650
        }),
        new ItemEntryBase(624, <ItemEntryModel>{
            "internalName": "StampC3",
            "slabOrder": 1651
        }),
        new ItemEntryBase(625, <ItemEntryModel>{
            "internalName": "StampC4",
            "slabOrder": 1652
        }),
        new ItemEntryBase(626, <ItemEntryModel>{
            "internalName": "StampC5",
            "slabOrder": 1653
        }),
        new ItemEntryBase(627, <ItemEntryModel>{
            "internalName": "StampC6",
            "slabOrder": 1654
        }),
        new ItemEntryBase(628, <ItemEntryModel>{
            "internalName": "StampC7",
            "slabOrder": 1655
        }),
        new ItemEntryBase(629, <ItemEntryModel>{
            "internalName": "StampC8",
            "slabOrder": 1656
        }),
        new ItemEntryBase(630, <ItemEntryModel>{
            "internalName": "StampC9",
            "slabOrder": 1657
        }),
        new ItemEntryBase(631, <ItemEntryModel>{
            "internalName": "StampC10",
            "slabOrder": 1658
        }),
        new ItemEntryBase(632, <ItemEntryModel>{
            "internalName": "StampC11",
            "slabOrder": 1659
        }),
        new ItemEntryBase(633, <ItemEntryModel>{
            "internalName": "StampC12",
            "slabOrder": 1660
        }),
        new ItemEntryBase(634, <ItemEntryModel>{
            "internalName": "StampC13",
            "slabOrder": 1661
        }),
        new ItemEntryBase(635, <ItemEntryModel>{
            "internalName": "StampC14",
            "slabOrder": 1662
        }),
        new ItemEntryBase(636, <ItemEntryModel>{
            "internalName": "StampC15",
            "slabOrder": 1663
        }),
        new ItemEntryBase(637, <ItemEntryModel>{
            "internalName": "StampC16",
            "slabOrder": 1664
        }),
        new ItemEntryBase(638, <ItemEntryModel>{
            "internalName": "StampC17",
            "slabOrder": 1665
        }),
        new ItemEntryBase(639, <ItemEntryModel>{
            "internalName": "StampC18",
            "slabOrder": 1666
        }),
        new ItemEntryBase(640, <ItemEntryModel>{
            "internalName": "StampC19",
            "slabOrder": 1667
        }),
        new ItemEntryBase(641, <ItemEntryModel>{
            "internalName": "StampC20",
            "slabOrder": 1668
        }),
        new ItemEntryBase(642, <ItemEntryModel>{
            "internalName": "StampC21",
            "slabOrder": 1669
        }),
        new ItemEntryBase(643, <ItemEntryModel>{
            "internalName": "StampC22",
            "slabOrder": 1670
        }),
        new ItemEntryBase(644, <ItemEntryModel>{
            "internalName": "StampC23",
            "slabOrder": 1671
        }),
        new ItemEntryBase(645, <ItemEntryModel>{
            "internalName": "StampC24",
            "slabOrder": 1672
        }),
        new ItemEntryBase(646, <ItemEntryModel>{
            "internalName": "StampC25",
            "slabOrder": 1673
        }),
        new ItemEntryBase(647, <ItemEntryModel>{
            "internalName": "StampC26",
            "slabOrder": 1674
        }),
        new ItemEntryBase(648, <ItemEntryModel>{
            "internalName": "StampC27",
            "slabOrder": 1675
        }),
        new ItemEntryBase(649, <ItemEntryModel>{
            "internalName": "StoneWe",
            "slabOrder": 1069
        }),
        new ItemEntryBase(650, <ItemEntryModel>{
            "internalName": "StoneWeb",
            "slabOrder": 1070
        }),
        new ItemEntryBase(651, <ItemEntryModel>{
            "internalName": "StoneW1",
            "slabOrder": 1071
        }),
        new ItemEntryBase(652, <ItemEntryModel>{
            "internalName": "StoneW2",
            "slabOrder": 1072
        }),
        new ItemEntryBase(653, <ItemEntryModel>{
            "internalName": "StoneW3",
            "slabOrder": 1073
        }),
        new ItemEntryBase(654, <ItemEntryModel>{
            "internalName": "StoneW3b",
            "slabOrder": 1074
        }),
        new ItemEntryBase(655, <ItemEntryModel>{
            "internalName": "StoneW6",
            "slabOrder": 1075
        }),
        new ItemEntryBase(656, <ItemEntryModel>{
            "internalName": "StoneW4",
            "slabOrder": 1076
        }),
        new ItemEntryBase(657, <ItemEntryModel>{
            "internalName": "StoneW5",
            "slabOrder": 1077
        }),
        new ItemEntryBase(658, <ItemEntryModel>{
            "internalName": "StoneW7",
            "slabOrder": 1078
        }),
        new ItemEntryBase(659, <ItemEntryModel>{
            "internalName": "StoneW8",
            "slabOrder": 1079
        }),
        new ItemEntryBase(660, <ItemEntryModel>{
            "internalName": "StoneW9",
            "slabOrder": 1080
        }),
        new ItemEntryBase(661, <ItemEntryModel>{
            "internalName": "StoneAe",
            "slabOrder": 1081
        }),
        new ItemEntryBase(662, <ItemEntryModel>{
            "internalName": "StoneAeB",
            "slabOrder": 1082
        }),
        new ItemEntryBase(663, <ItemEntryModel>{
            "internalName": "StoneA1",
            "slabOrder": 1083
        }),
        new ItemEntryBase(664, <ItemEntryModel>{
            "internalName": "StoneA1b",
            "slabOrder": 1084
        }),
        new ItemEntryBase(665, <ItemEntryModel>{
            "internalName": "StoneA2",
            "slabOrder": 1085
        }),
        new ItemEntryBase(666, <ItemEntryModel>{
            "internalName": "StoneA2b",
            "slabOrder": 1086
        }),
        new ItemEntryBase(667, <ItemEntryModel>{
            "internalName": "StoneA3",
            "slabOrder": 1087
        }),
        new ItemEntryBase(668, <ItemEntryModel>{
            "internalName": "StoneA3b",
            "slabOrder": 1088
        }),
        new ItemEntryBase(669, <ItemEntryModel>{
            "internalName": "StoneA4",
            "slabOrder": 1089
        }),
        new ItemEntryBase(670, <ItemEntryModel>{
            "internalName": "StoneA5",
            "slabOrder": 1090
        }),
        new ItemEntryBase(671, <ItemEntryModel>{
            "internalName": "StoneA6",
            "slabOrder": 1091
        }),
        new ItemEntryBase(672, <ItemEntryModel>{
            "internalName": "StoneA7",
            "slabOrder": 1092
        }),
        new ItemEntryBase(673, <ItemEntryModel>{
            "internalName": "StoneA8",
            "slabOrder": 1093
        }),
        new ItemEntryBase(674, <ItemEntryModel>{
            "internalName": "StoneTe",
            "slabOrder": 1094
        }),
        new ItemEntryBase(675, <ItemEntryModel>{
            "internalName": "StoneT1",
            "slabOrder": 1095
        }),
        new ItemEntryBase(676, <ItemEntryModel>{
            "internalName": "StoneT1e",
            "slabOrder": 1096
        }),
        new ItemEntryBase(677, <ItemEntryModel>{
            "internalName": "StoneT1eb",
            "slabOrder": 1097
        }),
        new ItemEntryBase(678, <ItemEntryModel>{
            "internalName": "StoneT2",
            "slabOrder": 1098
        }),
        new ItemEntryBase(679, <ItemEntryModel>{
            "internalName": "StoneT3",
            "slabOrder": 1099
        }),
        new ItemEntryBase(680, <ItemEntryModel>{
            "internalName": "StoneT4",
            "slabOrder": 1100
        }),
        new ItemEntryBase(681, <ItemEntryModel>{
            "internalName": "StoneT5",
            "slabOrder": 1101
        }),
        new ItemEntryBase(682, <ItemEntryModel>{
            "internalName": "StoneT6",
            "slabOrder": 1102
        }),
        new ItemEntryBase(683, <ItemEntryModel>{
            "internalName": "StoneT7",
            "slabOrder": 1103
        }),
        new ItemEntryBase(684, <ItemEntryModel>{
            "internalName": "StoneT8",
            "slabOrder": 1104
        }),
        new ItemEntryBase(685, <ItemEntryModel>{
            "internalName": "StoneHelm1",
            "slabOrder": 1105
        }),
        new ItemEntryBase(686, <ItemEntryModel>{
            "internalName": "StoneHelm6",
            "slabOrder": 1106
        }),
        new ItemEntryBase(687, <ItemEntryModel>{
            "internalName": "StoneHelm1b",
            "slabOrder": 1107
        }),
        new ItemEntryBase(688, <ItemEntryModel>{
            "internalName": "StoneHelm7",
            "slabOrder": 1108
        }),
        new ItemEntryBase(689, <ItemEntryModel>{
            "internalName": "StoneZ1",
            "slabOrder": 1109
        }),
        new ItemEntryBase(690, <ItemEntryModel>{
            "internalName": "StoneZ2",
            "slabOrder": 1110
        }),
        new ItemEntryBase(691, <ItemEntryModel>{
            "internalName": "StoneZ3",
            "slabOrder": 1111
        }),
        new ItemEntryBase(692, <ItemEntryModel>{
            "internalName": "StoneZ4",
            "slabOrder": 1112
        }),
        new ItemEntryBase(693, <ItemEntryModel>{
            "internalName": "StonePremSTR",
            "slabOrder": undefined
        }),
        new ItemEntryBase(694, <ItemEntryModel>{
            "internalName": "StonePremAGI",
            "slabOrder": undefined
        }),
        new ItemEntryBase(695, <ItemEntryModel>{
            "internalName": "StonePremWIS",
            "slabOrder": undefined
        }),
        new ItemEntryBase(696, <ItemEntryModel>{
            "internalName": "StonePremLUK",
            "slabOrder": undefined
        }),
        new ItemEntryBase(697, <ItemEntryModel>{
            "internalName": "IceMountains2",
            "slabOrder": undefined
        }),
        new ItemEntryBase(698, <ItemEntryModel>{
            "internalName": "Hgg",
            "slabOrder": 298
        }),
        new ItemEntryBase(699, <ItemEntryModel>{
            "internalName": "Starlight",
            "slabOrder": undefined
        }),
        new ItemEntryBase(700, <ItemEntryModel>{
            "internalName": "AlienTreetutorial",
            "slabOrder": undefined
        }),
        new ItemEntryBase(701, <ItemEntryModel>{
            "internalName": "EquipmentWeapons2",
            "slabOrder": undefined
        }),
        new ItemEntryBase(702, <ItemEntryModel>{
            "internalName": "Secretstone",
            "slabOrder": undefined
        }),
        new ItemEntryBase(703, <ItemEntryModel>{
            "internalName": "Timecandy1",
            "slabOrder": 1059
        }),
        new ItemEntryBase(704, <ItemEntryModel>{
            "internalName": "Timecandy2",
            "slabOrder": 1060
        }),
        new ItemEntryBase(705, <ItemEntryModel>{
            "internalName": "Timecandy3",
            "slabOrder": 1061
        }),
        new ItemEntryBase(706, <ItemEntryModel>{
            "internalName": "Timecandy4",
            "slabOrder": 1062
        }),
        new ItemEntryBase(707, <ItemEntryModel>{
            "internalName": "Timecandy5",
            "slabOrder": 1063
        }),
        new ItemEntryBase(708, <ItemEntryModel>{
            "internalName": "Timecandy6",
            "slabOrder": 1064
        }),
        new ItemEntryBase(709, <ItemEntryModel>{
            "internalName": "Timecandy7",
            "slabOrder": 1065
        }),
        new ItemEntryBase(710, <ItemEntryModel>{
            "internalName": "Timecandy8",
            "slabOrder": 1066
        }),
        new ItemEntryBase(711, <ItemEntryModel>{
            "internalName": "Timecandy9",
            "slabOrder": 1067
        }),
        new ItemEntryBase(712, <ItemEntryModel>{
            "internalName": "Timecandy10",
            "slabOrder": 1068
        }),
        new ItemEntryBase(713, <ItemEntryModel>{
            "internalName": "InvBag1",
            "slabOrder": 1676
        }),
        new ItemEntryBase(714, <ItemEntryModel>{
            "internalName": "InvBag2",
            "slabOrder": 1677
        }),
        new ItemEntryBase(715, <ItemEntryModel>{
            "internalName": "InvBag3",
            "slabOrder": 1678
        }),
        new ItemEntryBase(716, <ItemEntryModel>{
            "internalName": "InvBag4",
            "slabOrder": 1679
        }),
        new ItemEntryBase(717, <ItemEntryModel>{
            "internalName": "InvBag5",
            "slabOrder": 1680
        }),
        new ItemEntryBase(718, <ItemEntryModel>{
            "internalName": "InvBag6",
            "slabOrder": 1681
        }),
        new ItemEntryBase(719, <ItemEntryModel>{
            "internalName": "InvBag7",
            "slabOrder": 1682
        }),
        new ItemEntryBase(720, <ItemEntryModel>{
            "internalName": "InvBag8",
            "slabOrder": 1683
        }),
        new ItemEntryBase(721, <ItemEntryModel>{
            "internalName": "InvBag9",
            "slabOrder": undefined
        }),
        new ItemEntryBase(722, <ItemEntryModel>{
            "internalName": "InvBag21",
            "slabOrder": undefined
        }),
        new ItemEntryBase(723, <ItemEntryModel>{
            "internalName": "InvBag22",
            "slabOrder": undefined
        }),
        new ItemEntryBase(724, <ItemEntryModel>{
            "internalName": "InvBag23",
            "slabOrder": undefined
        }),
        new ItemEntryBase(725, <ItemEntryModel>{
            "internalName": "InvBag24",
            "slabOrder": undefined
        }),
        new ItemEntryBase(726, <ItemEntryModel>{
            "internalName": "InvBag25",
            "slabOrder": undefined
        }),
        new ItemEntryBase(727, <ItemEntryModel>{
            "internalName": "InvBag26",
            "slabOrder": undefined
        }),
        new ItemEntryBase(728, <ItemEntryModel>{
            "internalName": "InvBag100",
            "slabOrder": 1684
        }),
        new ItemEntryBase(729, <ItemEntryModel>{
            "internalName": "InvBag101",
            "slabOrder": 1685
        }),
        new ItemEntryBase(730, <ItemEntryModel>{
            "internalName": "InvBag102",
            "slabOrder": 1686
        }),
        new ItemEntryBase(731, <ItemEntryModel>{
            "internalName": "InvBag103",
            "slabOrder": 1687
        }),
        new ItemEntryBase(732, <ItemEntryModel>{
            "internalName": "InvBag104",
            "slabOrder": 1688
        }),
        new ItemEntryBase(733, <ItemEntryModel>{
            "internalName": "InvBag105",
            "slabOrder": 1689
        }),
        new ItemEntryBase(734, <ItemEntryModel>{
            "internalName": "InvBag106",
            "slabOrder": 1690
        }),
        new ItemEntryBase(735, <ItemEntryModel>{
            "internalName": "InvBag107",
            "slabOrder": 1691
        }),
        new ItemEntryBase(736, <ItemEntryModel>{
            "internalName": "InvBag108",
            "slabOrder": 1692
        }),
        new ItemEntryBase(737, <ItemEntryModel>{
            "internalName": "InvBag109",
            "slabOrder": 1696
        }),
        new ItemEntryBase(738, <ItemEntryModel>{
            "internalName": "InvBag110",
            "slabOrder": 1697
        }),
        new ItemEntryBase(739, <ItemEntryModel>{
            "internalName": "InvBag111",
            "slabOrder": 1698
        }),
        new ItemEntryBase(740, <ItemEntryModel>{
            "internalName": "InvBag112",
            "slabOrder": 1699
        }),
        new ItemEntryBase(741, <ItemEntryModel>{
            "internalName": "InvBag113",
            "slabOrder": 1693
        }),
        new ItemEntryBase(742, <ItemEntryModel>{
            "internalName": "InvBag114",
            "slabOrder": 1694
        }),
        new ItemEntryBase(743, <ItemEntryModel>{
            "internalName": "InvBag115",
            "slabOrder": 1695
        }),
        new ItemEntryBase(744, <ItemEntryModel>{
            "internalName": "InvStorage1",
            "slabOrder": 1700
        }),
        new ItemEntryBase(745, <ItemEntryModel>{
            "internalName": "InvStorage2",
            "slabOrder": 1701
        }),
        new ItemEntryBase(746, <ItemEntryModel>{
            "internalName": "InvStorage3",
            "slabOrder": 1702
        }),
        new ItemEntryBase(747, <ItemEntryModel>{
            "internalName": "InvStorage4",
            "slabOrder": 1703
        }),
        new ItemEntryBase(748, <ItemEntryModel>{
            "internalName": "InvStorage5",
            "slabOrder": 1704
        }),
        new ItemEntryBase(749, <ItemEntryModel>{
            "internalName": "InvStorage6",
            "slabOrder": 1705
        }),
        new ItemEntryBase(750, <ItemEntryModel>{
            "internalName": "InvStorage7",
            "slabOrder": 1706
        }),
        new ItemEntryBase(751, <ItemEntryModel>{
            "internalName": "InvStorage8",
            "slabOrder": 1707
        }),
        new ItemEntryBase(752, <ItemEntryModel>{
            "internalName": "InvStorage9",
            "slabOrder": 1708
        }),
        new ItemEntryBase(753, <ItemEntryModel>{
            "internalName": "InvStorage10",
            "slabOrder": 1709
        }),
        new ItemEntryBase(754, <ItemEntryModel>{
            "internalName": "InvStorage11",
            "slabOrder": 1710
        }),
        new ItemEntryBase(755, <ItemEntryModel>{
            "internalName": "InvStorage12",
            "slabOrder": 1711
        }),
        new ItemEntryBase(756, <ItemEntryModel>{
            "internalName": "InvStorage13",
            "slabOrder": 1712
        }),
        new ItemEntryBase(757, <ItemEntryModel>{
            "internalName": "InvStorage14",
            "slabOrder": 1713
        }),
        new ItemEntryBase(758, <ItemEntryModel>{
            "internalName": "InvStorage15",
            "slabOrder": 1714
        }),
        new ItemEntryBase(759, <ItemEntryModel>{
            "internalName": "InvStorage16",
            "slabOrder": 1715
        }),
        new ItemEntryBase(760, <ItemEntryModel>{
            "internalName": "InvStorage17",
            "slabOrder": 1716
        }),
        new ItemEntryBase(761, <ItemEntryModel>{
            "internalName": "InvStorage18",
            "slabOrder": 1717
        }),
        new ItemEntryBase(762, <ItemEntryModel>{
            "internalName": "InvStorage19",
            "slabOrder": 1718
        }),
        new ItemEntryBase(763, <ItemEntryModel>{
            "internalName": "InvStorage20",
            "slabOrder": 1719
        }),
        new ItemEntryBase(764, <ItemEntryModel>{
            "internalName": "InvStorage21",
            "slabOrder": 1720
        }),
        new ItemEntryBase(765, <ItemEntryModel>{
            "internalName": "InvStorage22",
            "slabOrder": 1721
        }),
        new ItemEntryBase(766, <ItemEntryModel>{
            "internalName": "InvStorage23",
            "slabOrder": 1722
        }),
        new ItemEntryBase(767, <ItemEntryModel>{
            "internalName": "InvStorage24",
            "slabOrder": 1723
        }),
        new ItemEntryBase(768, <ItemEntryModel>{
            "internalName": "InvStorage25",
            "slabOrder": 1724
        }),
        new ItemEntryBase(769, <ItemEntryModel>{
            "internalName": "InvStorage26",
            "slabOrder": 1725
        }),
        new ItemEntryBase(770, <ItemEntryModel>{
            "internalName": "InvStorage27",
            "slabOrder": 1726
        }),
        new ItemEntryBase(771, <ItemEntryModel>{
            "internalName": "InvStorage28",
            "slabOrder": 1727
        }),
        new ItemEntryBase(772, <ItemEntryModel>{
            "internalName": "InvStorage29",
            "slabOrder": 1728
        }),
        new ItemEntryBase(773, <ItemEntryModel>{
            "internalName": "InvStorage30",
            "slabOrder": 1729
        }),
        new ItemEntryBase(774, <ItemEntryModel>{
            "internalName": "InvStorage31",
            "slabOrder": undefined
        }),
        new ItemEntryBase(775, <ItemEntryModel>{
            "internalName": "InvStorage32",
            "slabOrder": undefined
        }),
        new ItemEntryBase(776, <ItemEntryModel>{
            "internalName": "InvStorage33",
            "slabOrder": undefined
        }),
        new ItemEntryBase(777, <ItemEntryModel>{
            "internalName": "InvStorage34",
            "slabOrder": undefined
        }),
        new ItemEntryBase(778, <ItemEntryModel>{
            "internalName": "InvStorage35",
            "slabOrder": undefined
        }),
        new ItemEntryBase(779, <ItemEntryModel>{
            "internalName": "InvStorage36",
            "slabOrder": undefined
        }),
        new ItemEntryBase(780, <ItemEntryModel>{
            "internalName": "InvStorage37",
            "slabOrder": undefined
        }),
        new ItemEntryBase(781, <ItemEntryModel>{
            "internalName": "InvStorage38",
            "slabOrder": undefined
        }),
        new ItemEntryBase(782, <ItemEntryModel>{
            "internalName": "InvStorage39",
            "slabOrder": undefined
        }),
        new ItemEntryBase(783, <ItemEntryModel>{
            "internalName": "InvStorage40",
            "slabOrder": undefined
        }),
        new ItemEntryBase(784, <ItemEntryModel>{
            "internalName": "InvStorage41",
            "slabOrder": undefined
        }),
        new ItemEntryBase(785, <ItemEntryModel>{
            "internalName": "InvStorage42",
            "slabOrder": undefined
        }),
        new ItemEntryBase(786, <ItemEntryModel>{
            "internalName": "InvStorageF",
            "slabOrder": 1730
        }),
        new ItemEntryBase(787, <ItemEntryModel>{
            "internalName": "InvStorageS",
            "slabOrder": 1731
        }),
        new ItemEntryBase(788, <ItemEntryModel>{
            "internalName": "InvStorageC",
            "slabOrder": 1732
        }),
        new ItemEntryBase(789, <ItemEntryModel>{
            "internalName": "InvStorageD",
            "slabOrder": 1733
        }),
        new ItemEntryBase(790, <ItemEntryModel>{
            "internalName": "InvStorageN",
            "slabOrder": 1734
        }),
        new ItemEntryBase(791, <ItemEntryModel>{
            "internalName": "InvStorageH",
            "slabOrder": 1735
        }),
        new ItemEntryBase(792, <ItemEntryModel>{
            "internalName": "InvStorageL",
            "slabOrder": 1736
        }),
        new ItemEntryBase(793, <ItemEntryModel>{
            "internalName": "InvStorageZ",
            "slabOrder": 1737
        }),
        new ItemEntryBase(794, <ItemEntryModel>{
            "internalName": "Line1",
            "slabOrder": 1752
        }),
        new ItemEntryBase(795, <ItemEntryModel>{
            "internalName": "Line2",
            "slabOrder": 1753
        }),
        new ItemEntryBase(796, <ItemEntryModel>{
            "internalName": "Line3",
            "slabOrder": 1754
        }),
        new ItemEntryBase(797, <ItemEntryModel>{
            "internalName": "Line4",
            "slabOrder": 1755
        }),
        new ItemEntryBase(798, <ItemEntryModel>{
            "internalName": "Line5",
            "slabOrder": 1756
        }),
        new ItemEntryBase(799, <ItemEntryModel>{
            "internalName": "Line6",
            "slabOrder": 1757
        }),
        new ItemEntryBase(800, <ItemEntryModel>{
            "internalName": "Line7",
            "slabOrder": 1758
        }),
        new ItemEntryBase(801, <ItemEntryModel>{
            "internalName": "Line8",
            "slabOrder": 1759
        }),
        new ItemEntryBase(802, <ItemEntryModel>{
            "internalName": "Line9",
            "slabOrder": 1760
        }),
        new ItemEntryBase(803, <ItemEntryModel>{
            "internalName": "Line10",
            "slabOrder": 1761
        }),
        new ItemEntryBase(804, <ItemEntryModel>{
            "internalName": "Line11",
            "slabOrder": 1762
        }),
        new ItemEntryBase(805, <ItemEntryModel>{
            "internalName": "Line12",
            "slabOrder": 1763
        }),
        new ItemEntryBase(806, <ItemEntryModel>{
            "internalName": "Line13",
            "slabOrder": 1764
        }),
        new ItemEntryBase(807, <ItemEntryModel>{
            "internalName": "Line14",
            "slabOrder": 1765
        }),
        new ItemEntryBase(808, <ItemEntryModel>{
            "internalName": "Weight1",
            "slabOrder": 1738
        }),
        new ItemEntryBase(809, <ItemEntryModel>{
            "internalName": "Weight2",
            "slabOrder": 1739
        }),
        new ItemEntryBase(810, <ItemEntryModel>{
            "internalName": "Weight3",
            "slabOrder": 1740
        }),
        new ItemEntryBase(811, <ItemEntryModel>{
            "internalName": "Weight4",
            "slabOrder": 1741
        }),
        new ItemEntryBase(812, <ItemEntryModel>{
            "internalName": "Weight5",
            "slabOrder": 1742
        }),
        new ItemEntryBase(813, <ItemEntryModel>{
            "internalName": "Weight6",
            "slabOrder": 1743
        }),
        new ItemEntryBase(814, <ItemEntryModel>{
            "internalName": "Weight7",
            "slabOrder": 1744
        }),
        new ItemEntryBase(815, <ItemEntryModel>{
            "internalName": "Weight8",
            "slabOrder": 1745
        }),
        new ItemEntryBase(816, <ItemEntryModel>{
            "internalName": "Weight9",
            "slabOrder": 1746
        }),
        new ItemEntryBase(817, <ItemEntryModel>{
            "internalName": "Weight10",
            "slabOrder": 1747
        }),
        new ItemEntryBase(818, <ItemEntryModel>{
            "internalName": "Weight11",
            "slabOrder": 1748
        }),
        new ItemEntryBase(819, <ItemEntryModel>{
            "internalName": "Weight12",
            "slabOrder": 1749
        }),
        new ItemEntryBase(820, <ItemEntryModel>{
            "internalName": "Weight13",
            "slabOrder": 1750
        }),
        new ItemEntryBase(821, <ItemEntryModel>{
            "internalName": "Weight14",
            "slabOrder": 1751
        }),
        new ItemEntryBase(822, <ItemEntryModel>{
            "internalName": "InvStorage99",
            "slabOrder": undefined
        }),
        new ItemEntryBase(823, <ItemEntryModel>{
            "internalName": "Spice0",
            "slabOrder": undefined
        }),
        new ItemEntryBase(824, <ItemEntryModel>{
            "internalName": "Spice6",
            "slabOrder": undefined
        }),
        new ItemEntryBase(825, <ItemEntryModel>{
            "internalName": "Bits",
            "slabOrder": undefined
        }),
        new ItemEntryBase(826, <ItemEntryModel>{
            "internalName": "W6item0",
            "slabOrder": undefined
        }),
        new ItemEntryBase(827, <ItemEntryModel>{
            "internalName": "W7item0",
            "slabOrder": undefined
        }),
        new ItemEntryBase(828, <ItemEntryModel>{
            "internalName": "W7item1",
            "slabOrder": undefined
        }),
        new ItemEntryBase(829, <ItemEntryModel>{
            "internalName": "W7item2",
            "slabOrder": undefined
        }),
        new ItemEntryBase(830, <ItemEntryModel>{
            "internalName": "W7item3",
            "slabOrder": undefined
        }),
        new ItemEntryBase(831, <ItemEntryModel>{
            "internalName": "Ladle",
            "slabOrder": 1766
        }),
        new ItemEntryBase(832, <ItemEntryModel>{
            "internalName": "PetEgg",
            "slabOrder": 1767
        }),
        new ItemEntryBase(833, <ItemEntryModel>{
            "internalName": "Genetic0",
            "slabOrder": 1768
        }),
        new ItemEntryBase(834, <ItemEntryModel>{
            "internalName": "Genetic1",
            "slabOrder": 1769
        }),
        new ItemEntryBase(835, <ItemEntryModel>{
            "internalName": "Genetic2",
            "slabOrder": 1770
        }),
        new ItemEntryBase(836, <ItemEntryModel>{
            "internalName": "Genetic3",
            "slabOrder": 1771
        }),
        new ItemEntryBase(837, <ItemEntryModel>{
            "internalName": "Refinery1",
            "slabOrder": 144
        }),
        new ItemEntryBase(838, <ItemEntryModel>{
            "internalName": "Refinery2",
            "slabOrder": 145
        }),
        new ItemEntryBase(839, <ItemEntryModel>{
            "internalName": "Refinery3",
            "slabOrder": 146
        }),
        new ItemEntryBase(840, <ItemEntryModel>{
            "internalName": "Refinery4",
            "slabOrder": 147
        }),
        new ItemEntryBase(841, <ItemEntryModel>{
            "internalName": "Refinery5",
            "slabOrder": 148
        }),
        new ItemEntryBase(842, <ItemEntryModel>{
            "internalName": "Refinery6",
            "slabOrder": 149
        }),
        new ItemEntryBase(843, <ItemEntryModel>{
            "internalName": "Refinery7",
            "slabOrder": 150
        }),
        new ItemEntryBase(844, <ItemEntryModel>{
            "internalName": "Refinery8",
            "slabOrder": 151
        }),
        new ItemEntryBase(845, <ItemEntryModel>{
            "internalName": "Refinery9",
            "slabOrder": 152
        }),
        new ItemEntryBase(846, <ItemEntryModel>{
            "internalName": "CraftMat1",
            "slabOrder": 153
        }),
        new ItemEntryBase(847, <ItemEntryModel>{
            "internalName": "CraftMat2",
            "slabOrder": 154
        }),
        new ItemEntryBase(848, <ItemEntryModel>{
            "internalName": "CraftMat3",
            "slabOrder": 155
        }),
        new ItemEntryBase(849, <ItemEntryModel>{
            "internalName": "CraftMat5",
            "slabOrder": 156
        }),
        new ItemEntryBase(850, <ItemEntryModel>{
            "internalName": "CraftMat6",
            "slabOrder": 157
        }),
        new ItemEntryBase(851, <ItemEntryModel>{
            "internalName": "CraftMat7",
            "slabOrder": 158
        }),
        new ItemEntryBase(852, <ItemEntryModel>{
            "internalName": "CraftMat9",
            "slabOrder": 159
        }),
        new ItemEntryBase(853, <ItemEntryModel>{
            "internalName": "CraftMat8",
            "slabOrder": 160
        }),
        new ItemEntryBase(854, <ItemEntryModel>{
            "internalName": "CraftMat10",
            "slabOrder": 161
        }),
        new ItemEntryBase(855, <ItemEntryModel>{
            "internalName": "CraftMat11",
            "slabOrder": 162
        }),
        new ItemEntryBase(856, <ItemEntryModel>{
            "internalName": "CraftMat12",
            "slabOrder": 163
        }),
        new ItemEntryBase(857, <ItemEntryModel>{
            "internalName": "CraftMat13",
            "slabOrder": 164
        }),
        new ItemEntryBase(858, <ItemEntryModel>{
            "internalName": "CraftMat14",
            "slabOrder": 165
        }),
        new ItemEntryBase(859, <ItemEntryModel>{
            "internalName": "BadgeG1",
            "slabOrder": 1243
        }),
        new ItemEntryBase(860, <ItemEntryModel>{
            "internalName": "BadgeG2",
            "slabOrder": 1244
        }),
        new ItemEntryBase(861, <ItemEntryModel>{
            "internalName": "BadgeG3",
            "slabOrder": 1245
        }),
        new ItemEntryBase(862, <ItemEntryModel>{
            "internalName": "BadgeD1",
            "slabOrder": 1246
        }),
        new ItemEntryBase(863, <ItemEntryModel>{
            "internalName": "BadgeD2",
            "slabOrder": 1247
        }),
        new ItemEntryBase(864, <ItemEntryModel>{
            "internalName": "BadgeD3",
            "slabOrder": 1248
        }),
        new ItemEntryBase(865, <ItemEntryModel>{
            "internalName": "NPCtoken1",
            "slabOrder": 1249
        }),
        new ItemEntryBase(866, <ItemEntryModel>{
            "internalName": "NPCtoken2",
            "slabOrder": 1250
        }),
        new ItemEntryBase(867, <ItemEntryModel>{
            "internalName": "NPCtoken3",
            "slabOrder": 1251
        }),
        new ItemEntryBase(868, <ItemEntryModel>{
            "internalName": "NPCtoken5",
            "slabOrder": 1252
        }),
        new ItemEntryBase(869, <ItemEntryModel>{
            "internalName": "NPCtoken6",
            "slabOrder": 1253
        }),
        new ItemEntryBase(870, <ItemEntryModel>{
            "internalName": "NPCtoken4",
            "slabOrder": 1254
        }),
        new ItemEntryBase(871, <ItemEntryModel>{
            "internalName": "NPCtoken9",
            "slabOrder": 1255
        }),
        new ItemEntryBase(872, <ItemEntryModel>{
            "internalName": "NPCtoken10",
            "slabOrder": 1256
        }),
        new ItemEntryBase(873, <ItemEntryModel>{
            "internalName": "NPCtoken11",
            "slabOrder": 1257
        }),
        new ItemEntryBase(874, <ItemEntryModel>{
            "internalName": "NPCtoken13",
            "slabOrder": 1258
        }),
        new ItemEntryBase(875, <ItemEntryModel>{
            "internalName": "NPCtoken7",
            "slabOrder": 1259
        }),
        new ItemEntryBase(876, <ItemEntryModel>{
            "internalName": "Quest9",
            "slabOrder": 1260
        }),
        new ItemEntryBase(877, <ItemEntryModel>{
            "internalName": "NPCtoken15",
            "slabOrder": 1261
        }),
        new ItemEntryBase(878, <ItemEntryModel>{
            "internalName": "NPCtoken12",
            "slabOrder": 1262
        }),
        new ItemEntryBase(879, <ItemEntryModel>{
            "internalName": "NPCtoken14",
            "slabOrder": 1263
        }),
        new ItemEntryBase(880, <ItemEntryModel>{
            "internalName": "NPCtoken16",
            "slabOrder": 1264
        }),
        new ItemEntryBase(881, <ItemEntryModel>{
            "internalName": "NPCtoken17",
            "slabOrder": 1265
        }),
        new ItemEntryBase(882, <ItemEntryModel>{
            "internalName": "NPCtoken18",
            "slabOrder": 1266
        }),
        new ItemEntryBase(883, <ItemEntryModel>{
            "internalName": "NPCtoken19",
            "slabOrder": 1267
        }),
        new ItemEntryBase(884, <ItemEntryModel>{
            "internalName": "NPCtoken20",
            "slabOrder": 1268
        }),
        new ItemEntryBase(885, <ItemEntryModel>{
            "internalName": "NPCtoken21",
            "slabOrder": 1269
        }),
        new ItemEntryBase(886, <ItemEntryModel>{
            "internalName": "NPCtoken27",
            "slabOrder": 1270
        }),
        new ItemEntryBase(887, <ItemEntryModel>{
            "internalName": "NPCtoken22",
            "slabOrder": 1271
        }),
        new ItemEntryBase(888, <ItemEntryModel>{
            "internalName": "NPCtoken24",
            "slabOrder": 1272
        }),
        new ItemEntryBase(889, <ItemEntryModel>{
            "internalName": "NPCtoken25",
            "slabOrder": 1273
        }),
        new ItemEntryBase(890, <ItemEntryModel>{
            "internalName": "NPCtoken26",
            "slabOrder": 1274
        }),
        new ItemEntryBase(891, <ItemEntryModel>{
            "internalName": "NPCtoken23",
            "slabOrder": 1275
        }),
        new ItemEntryBase(892, <ItemEntryModel>{
            "internalName": "NPCtoken28",
            "slabOrder": 1276
        }),
        new ItemEntryBase(893, <ItemEntryModel>{
            "internalName": "NPCtoken29",
            "slabOrder": 1277
        }),
        new ItemEntryBase(894, <ItemEntryModel>{
            "internalName": "NPCtoken30",
            "slabOrder": 1278
        }),
        new ItemEntryBase(895, <ItemEntryModel>{
            "internalName": "NPCtoken31",
            "slabOrder": 1279
        }),
        new ItemEntryBase(896, <ItemEntryModel>{
            "internalName": "NPCtoken32",
            "slabOrder": 1280
        }),
        new ItemEntryBase(897, <ItemEntryModel>{
            "internalName": "NPCtoken33",
            "slabOrder": 1281
        }),
        new ItemEntryBase(898, <ItemEntryModel>{
            "internalName": "NPCtoken34",
            "slabOrder": 1282
        }),
        new ItemEntryBase(899, <ItemEntryModel>{
            "internalName": "NPCtoken35",
            "slabOrder": 1283
        }),
        new ItemEntryBase(900, <ItemEntryModel>{
            "internalName": "NPCtoken36",
            "slabOrder": 1284
        }),
        new ItemEntryBase(901, <ItemEntryModel>{
            "internalName": "NPCtoken37",
            "slabOrder": 1285
        }),
        new ItemEntryBase(902, <ItemEntryModel>{
            "internalName": "NPCtoken38",
            "slabOrder": 1286
        }),
        new ItemEntryBase(903, <ItemEntryModel>{
            "internalName": "NPCtoken39",
            "slabOrder": 1287
        }),
        new ItemEntryBase(904, <ItemEntryModel>{
            "internalName": "NPCtoken40",
            "slabOrder": 1288
        }),
        new ItemEntryBase(905, <ItemEntryModel>{
            "internalName": "NPCtoken41",
            "slabOrder": 1289
        }),
        new ItemEntryBase(906, <ItemEntryModel>{
            "internalName": "BadgeI1",
            "slabOrder": 1290
        }),
        new ItemEntryBase(907, <ItemEntryModel>{
            "internalName": "BadgeI2",
            "slabOrder": 1291
        }),
        new ItemEntryBase(908, <ItemEntryModel>{
            "internalName": "BadgeI3",
            "slabOrder": 1292
        }),
        new ItemEntryBase(909, <ItemEntryModel>{
            "internalName": "CardPack1",
            "slabOrder": 1772
        }),
        new ItemEntryBase(910, <ItemEntryModel>{
            "internalName": "CardPack2",
            "slabOrder": 1773
        }),
        new ItemEntryBase(911, <ItemEntryModel>{
            "internalName": "CardPack3",
            "slabOrder": 1774
        }),
        new ItemEntryBase(912, <ItemEntryModel>{
            "internalName": "CardPack4",
            "slabOrder": 1775
        }),
        new ItemEntryBase(913, <ItemEntryModel>{
            "internalName": "CardPack5",
            "slabOrder": 1776
        }),
        new ItemEntryBase(914, <ItemEntryModel>{
            "internalName": "CardPack6",
            "slabOrder": 1777
        }),
        new ItemEntryBase(915, <ItemEntryModel>{
            "internalName": "CardPack7",
            "slabOrder": 1778
        }),
        new ItemEntryBase(916, <ItemEntryModel>{
            "internalName": "DungCredits2",
            "slabOrder": 1802
        }),
        new ItemEntryBase(917, <ItemEntryModel>{
            "internalName": "Cash",
            "slabOrder": 1803
        }),
        new ItemEntryBase(918, <ItemEntryModel>{
            "internalName": "XP",
            "slabOrder": 1804
        }),
        new ItemEntryBase(919, <ItemEntryModel>{
            "internalName": "XPskill",
            "slabOrder": 1805
        }),
        new ItemEntryBase(920, <ItemEntryModel>{
            "internalName": "DungEnhancer0",
            "slabOrder": 1806
        }),
        new ItemEntryBase(921, <ItemEntryModel>{
            "internalName": "DungEnhancer1",
            "slabOrder": 1807
        }),
        new ItemEntryBase(922, <ItemEntryModel>{
            "internalName": "DungEnhancer2",
            "slabOrder": 1808
        }),
        new ItemEntryBase(923, <ItemEntryModel>{
            "internalName": "DungRNG0",
            "slabOrder": 1809
        }),
        new ItemEntryBase(924, <ItemEntryModel>{
            "internalName": "DungRNG1",
            "slabOrder": 1810
        }),
        new ItemEntryBase(925, <ItemEntryModel>{
            "internalName": "DungRNG2",
            "slabOrder": 1811
        }),
        new ItemEntryBase(926, <ItemEntryModel>{
            "internalName": "DungRNG3",
            "slabOrder": 1812
        }),
        new ItemEntryBase(927, <ItemEntryModel>{
            "internalName": "DungRNG4",
            "slabOrder": 1813
        }),
        new ItemEntryBase(928, <ItemEntryModel>{
            "internalName": "DungeonA1",
            "slabOrder": 1814
        }),
        new ItemEntryBase(929, <ItemEntryModel>{
            "internalName": "DungeonA2",
            "slabOrder": 1815
        }),
        new ItemEntryBase(930, <ItemEntryModel>{
            "internalName": "DungeonA3",
            "slabOrder": 1816
        }),
        new ItemEntryBase(931, <ItemEntryModel>{
            "internalName": "DungeonA4",
            "slabOrder": 1817
        }),
        new ItemEntryBase(932, <ItemEntryModel>{
            "internalName": "DungeonA5",
            "slabOrder": 1818
        }),
        new ItemEntryBase(933, <ItemEntryModel>{
            "internalName": "DungeonA6",
            "slabOrder": 1819
        }),
        new ItemEntryBase(934, <ItemEntryModel>{
            "internalName": "DungeonA7",
            "slabOrder": 1820
        }),
        new ItemEntryBase(935, <ItemEntryModel>{
            "internalName": "DungeonA8",
            "slabOrder": 1821
        }),
        new ItemEntryBase(936, <ItemEntryModel>{
            "internalName": "Grasslands1",
            "slabOrder": 175
        }),
        new ItemEntryBase(937, <ItemEntryModel>{
            "internalName": "Grasslands2",
            "slabOrder": 176
        }),
        new ItemEntryBase(938, <ItemEntryModel>{
            "internalName": "Grasslands3",
            "slabOrder": 177
        }),
        new ItemEntryBase(939, <ItemEntryModel>{
            "internalName": "Grasslands4",
            "slabOrder": 178
        }),
        new ItemEntryBase(940, <ItemEntryModel>{
            "internalName": "Jungle1",
            "slabOrder": 179
        }),
        new ItemEntryBase(941, <ItemEntryModel>{
            "internalName": "Jungle2",
            "slabOrder": 180
        }),
        new ItemEntryBase(942, <ItemEntryModel>{
            "internalName": "Jungle3",
            "slabOrder": 181
        }),
        new ItemEntryBase(943, <ItemEntryModel>{
            "internalName": "Forest1",
            "slabOrder": 182
        }),
        new ItemEntryBase(944, <ItemEntryModel>{
            "internalName": "Forest2",
            "slabOrder": 183
        }),
        new ItemEntryBase(945, <ItemEntryModel>{
            "internalName": "Forest3",
            "slabOrder": 184
        }),
        new ItemEntryBase(946, <ItemEntryModel>{
            "internalName": "Sewers1",
            "slabOrder": 185
        }),
        new ItemEntryBase(947, <ItemEntryModel>{
            "internalName": "Sewers1b",
            "slabOrder": 186
        }),
        new ItemEntryBase(948, <ItemEntryModel>{
            "internalName": "Sewers2",
            "slabOrder": 187
        }),
        new ItemEntryBase(949, <ItemEntryModel>{
            "internalName": "Sewers3",
            "slabOrder": 188
        }),
        new ItemEntryBase(950, <ItemEntryModel>{
            "internalName": "TreeInterior1",
            "slabOrder": 189
        }),
        new ItemEntryBase(951, <ItemEntryModel>{
            "internalName": "TreeInterior1b",
            "slabOrder": 190
        }),
        new ItemEntryBase(952, <ItemEntryModel>{
            "internalName": "TreeInterior2",
            "slabOrder": 191
        }),
        new ItemEntryBase(953, <ItemEntryModel>{
            "internalName": "BabaYagaETC",
            "slabOrder": 297
        }),
        new ItemEntryBase(954, <ItemEntryModel>{
            "internalName": "DesertA1",
            "slabOrder": 192
        }),
        new ItemEntryBase(955, <ItemEntryModel>{
            "internalName": "DesertA1b",
            "slabOrder": 193
        }),
        new ItemEntryBase(956, <ItemEntryModel>{
            "internalName": "DesertA2",
            "slabOrder": 194
        }),
        new ItemEntryBase(957, <ItemEntryModel>{
            "internalName": "DesertA3",
            "slabOrder": 195
        }),
        new ItemEntryBase(958, <ItemEntryModel>{
            "internalName": "DesertA3b",
            "slabOrder": 196
        }),
        new ItemEntryBase(959, <ItemEntryModel>{
            "internalName": "DesertB1",
            "slabOrder": 197
        }),
        new ItemEntryBase(960, <ItemEntryModel>{
            "internalName": "DesertB2",
            "slabOrder": 198
        }),
        new ItemEntryBase(961, <ItemEntryModel>{
            "internalName": "DesertB3",
            "slabOrder": 199
        }),
        new ItemEntryBase(962, <ItemEntryModel>{
            "internalName": "DesertB4",
            "slabOrder": 200
        }),
        new ItemEntryBase(963, <ItemEntryModel>{
            "internalName": "DesertC1",
            "slabOrder": 201
        }),
        new ItemEntryBase(964, <ItemEntryModel>{
            "internalName": "DesertC2",
            "slabOrder": 202
        }),
        new ItemEntryBase(965, <ItemEntryModel>{
            "internalName": "DesertC2b",
            "slabOrder": 203
        }),
        new ItemEntryBase(966, <ItemEntryModel>{
            "internalName": "DesertC3",
            "slabOrder": 204
        }),
        new ItemEntryBase(967, <ItemEntryModel>{
            "internalName": "DesertC4",
            "slabOrder": 205
        }),
        new ItemEntryBase(968, <ItemEntryModel>{
            "internalName": "SnowA1",
            "slabOrder": 206
        }),
        new ItemEntryBase(969, <ItemEntryModel>{
            "internalName": "SnowA2",
            "slabOrder": 207
        }),
        new ItemEntryBase(970, <ItemEntryModel>{
            "internalName": "SnowA2a",
            "slabOrder": 208
        }),
        new ItemEntryBase(971, <ItemEntryModel>{
            "internalName": "SnowA3",
            "slabOrder": 209
        }),
        new ItemEntryBase(972, <ItemEntryModel>{
            "internalName": "SnowA4",
            "slabOrder": 210
        }),
        new ItemEntryBase(973, <ItemEntryModel>{
            "internalName": "SnowB1",
            "slabOrder": 211
        }),
        new ItemEntryBase(974, <ItemEntryModel>{
            "internalName": "SnowB2",
            "slabOrder": 212
        }),
        new ItemEntryBase(975, <ItemEntryModel>{
            "internalName": "SnowB2a",
            "slabOrder": 213
        }),
        new ItemEntryBase(976, <ItemEntryModel>{
            "internalName": "SnowB5",
            "slabOrder": 214
        }),
        new ItemEntryBase(977, <ItemEntryModel>{
            "internalName": "SnowB3",
            "slabOrder": 215
        }),
        new ItemEntryBase(978, <ItemEntryModel>{
            "internalName": "SnowB4",
            "slabOrder": 216
        }),
        new ItemEntryBase(979, <ItemEntryModel>{
            "internalName": "SnowC1",
            "slabOrder": 217
        }),
        new ItemEntryBase(980, <ItemEntryModel>{
            "internalName": "SnowC2",
            "slabOrder": 218
        }),
        new ItemEntryBase(981, <ItemEntryModel>{
            "internalName": "SnowC3",
            "slabOrder": 219
        }),
        new ItemEntryBase(982, <ItemEntryModel>{
            "internalName": "SnowC4",
            "slabOrder": 220
        }),
        new ItemEntryBase(983, <ItemEntryModel>{
            "internalName": "SnowC4a",
            "slabOrder": 221
        }),
        new ItemEntryBase(984, <ItemEntryModel>{
            "internalName": "SnowC5",
            "slabOrder": 222
        }),
        new ItemEntryBase(985, <ItemEntryModel>{
            "internalName": "GalaxyA1",
            "slabOrder": 223
        }),
        new ItemEntryBase(986, <ItemEntryModel>{
            "internalName": "GalaxyA2",
            "slabOrder": 224
        }),
        new ItemEntryBase(987, <ItemEntryModel>{
            "internalName": "GalaxyA2b",
            "slabOrder": 225
        }),
        new ItemEntryBase(988, <ItemEntryModel>{
            "internalName": "GalaxyA3",
            "slabOrder": 226
        }),
        new ItemEntryBase(989, <ItemEntryModel>{
            "internalName": "GalaxyA4",
            "slabOrder": 227
        }),
        new ItemEntryBase(990, <ItemEntryModel>{
            "internalName": "GalaxyB1",
            "slabOrder": 228
        }),
        new ItemEntryBase(991, <ItemEntryModel>{
            "internalName": "GalaxyB2",
            "slabOrder": 229
        }),
        new ItemEntryBase(992, <ItemEntryModel>{
            "internalName": "GalaxyB3",
            "slabOrder": 230
        }),
        new ItemEntryBase(993, <ItemEntryModel>{
            "internalName": "GalaxyB4",
            "slabOrder": 231
        }),
        new ItemEntryBase(994, <ItemEntryModel>{
            "internalName": "GalaxyB5",
            "slabOrder": 232
        }),
        new ItemEntryBase(995, <ItemEntryModel>{
            "internalName": "GalaxyC1",
            "slabOrder": 233
        }),
        new ItemEntryBase(996, <ItemEntryModel>{
            "internalName": "GalaxyC1b",
            "slabOrder": 234
        }),
        new ItemEntryBase(997, <ItemEntryModel>{
            "internalName": "GalaxyC2",
            "slabOrder": 235
        }),
        new ItemEntryBase(998, <ItemEntryModel>{
            "internalName": "GalaxyC3",
            "slabOrder": 236
        }),
        new ItemEntryBase(999, <ItemEntryModel>{
            "internalName": "GalaxyC4",
            "slabOrder": 237
        }),
        new ItemEntryBase(1000, <ItemEntryModel>{
            "internalName": "Quest17",
            "slabOrder": 299
        }),
        new ItemEntryBase(1001, <ItemEntryModel>{
            "internalName": "Quest29",
            "slabOrder": 300
        }),
        new ItemEntryBase(1002, <ItemEntryModel>{
            "internalName": "EfauntDrop1",
            "slabOrder": 301
        }),
        new ItemEntryBase(1003, <ItemEntryModel>{
            "internalName": "EfauntDrop2",
            "slabOrder": 302
        }),
        new ItemEntryBase(1004, <ItemEntryModel>{
            "internalName": "Chiz0",
            "slabOrder": 303
        }),
        new ItemEntryBase(1005, <ItemEntryModel>{
            "internalName": "Chiz1",
            "slabOrder": 304
        }),
        new ItemEntryBase(1006, <ItemEntryModel>{
            "internalName": "TrollPart",
            "slabOrder": 305
        }),
        new ItemEntryBase(1007, <ItemEntryModel>{
            "internalName": "KrukPart",
            "slabOrder": 306
        }),
        new ItemEntryBase(1008, <ItemEntryModel>{
            "internalName": "KrukPart2",
            "slabOrder": 307
        }),
        new ItemEntryBase(1009, <ItemEntryModel>{
            "internalName": "EmpPart",
            "slabOrder": 308
        }),
        new ItemEntryBase(1010, <ItemEntryModel>{
            "internalName": "LavaA1",
            "slabOrder": 238
        }),
        new ItemEntryBase(1011, <ItemEntryModel>{
            "internalName": "LavaA1b",
            "slabOrder": 239
        }),
        new ItemEntryBase(1012, <ItemEntryModel>{
            "internalName": "LavaA2",
            "slabOrder": 240
        }),
        new ItemEntryBase(1013, <ItemEntryModel>{
            "internalName": "LavaA3",
            "slabOrder": 241
        }),
        new ItemEntryBase(1014, <ItemEntryModel>{
            "internalName": "LavaA4",
            "slabOrder": 242
        }),
        new ItemEntryBase(1015, <ItemEntryModel>{
            "internalName": "LavaA5",
            "slabOrder": 243
        }),
        new ItemEntryBase(1016, <ItemEntryModel>{
            "internalName": "LavaA5b",
            "slabOrder": 244
        }),
        new ItemEntryBase(1017, <ItemEntryModel>{
            "internalName": "LavaB1",
            "slabOrder": 245
        }),
        new ItemEntryBase(1018, <ItemEntryModel>{
            "internalName": "LavaB2",
            "slabOrder": 246
        }),
        new ItemEntryBase(1019, <ItemEntryModel>{
            "internalName": "LavaB3",
            "slabOrder": 247
        }),
        new ItemEntryBase(1020, <ItemEntryModel>{
            "internalName": "LavaB3b",
            "slabOrder": 248
        }),
        new ItemEntryBase(1021, <ItemEntryModel>{
            "internalName": "LavaB4",
            "slabOrder": 249
        }),
        new ItemEntryBase(1022, <ItemEntryModel>{
            "internalName": "LavaB5",
            "slabOrder": 250
        }),
        new ItemEntryBase(1023, <ItemEntryModel>{
            "internalName": "LavaB6",
            "slabOrder": 251
        }),
        new ItemEntryBase(1024, <ItemEntryModel>{
            "internalName": "LavaC1",
            "slabOrder": 252
        }),
        new ItemEntryBase(1025, <ItemEntryModel>{
            "internalName": "LavaC2",
            "slabOrder": 253
        }),
        new ItemEntryBase(1026, <ItemEntryModel>{
            "internalName": "SpiA1",
            "slabOrder": 254
        }),
        new ItemEntryBase(1027, <ItemEntryModel>{
            "internalName": "SpiA2",
            "slabOrder": 255
        }),
        new ItemEntryBase(1028, <ItemEntryModel>{
            "internalName": "SpiA2b",
            "slabOrder": 256
        }),
        new ItemEntryBase(1029, <ItemEntryModel>{
            "internalName": "SpiA3",
            "slabOrder": 257
        }),
        new ItemEntryBase(1030, <ItemEntryModel>{
            "internalName": "SpiA4",
            "slabOrder": 258
        }),
        new ItemEntryBase(1031, <ItemEntryModel>{
            "internalName": "SpiA5",
            "slabOrder": 259
        }),
        new ItemEntryBase(1032, <ItemEntryModel>{
            "internalName": "SpiB1",
            "slabOrder": 260
        }),
        new ItemEntryBase(1033, <ItemEntryModel>{
            "internalName": "SpiB2",
            "slabOrder": 261
        }),
        new ItemEntryBase(1034, <ItemEntryModel>{
            "internalName": "SpiB2b",
            "slabOrder": 262
        }),
        new ItemEntryBase(1035, <ItemEntryModel>{
            "internalName": "SpiB3",
            "slabOrder": 263
        }),
        new ItemEntryBase(1036, <ItemEntryModel>{
            "internalName": "SpiB4",
            "slabOrder": 264
        }),
        new ItemEntryBase(1037, <ItemEntryModel>{
            "internalName": "SpiC1",
            "slabOrder": 265
        }),
        new ItemEntryBase(1038, <ItemEntryModel>{
            "internalName": "SpiC2",
            "slabOrder": 266
        }),
        new ItemEntryBase(1039, <ItemEntryModel>{
            "internalName": "SpiD1",
            "slabOrder": 267
        }),
        new ItemEntryBase(1040, <ItemEntryModel>{
            "internalName": "SpiD2",
            "slabOrder": 268
        }),
        new ItemEntryBase(1041, <ItemEntryModel>{
            "internalName": "SpiD3",
            "slabOrder": 269
        }),
        new ItemEntryBase(1042, <ItemEntryModel>{
            "internalName": "w7A1",
            "slabOrder": 270
        }),
        new ItemEntryBase(1043, <ItemEntryModel>{
            "internalName": "w7A2",
            "slabOrder": 271
        }),
        new ItemEntryBase(1044, <ItemEntryModel>{
            "internalName": "w7A3",
            "slabOrder": 272
        }),
        new ItemEntryBase(1045, <ItemEntryModel>{
            "internalName": "w7A4",
            "slabOrder": 273
        }),
        new ItemEntryBase(1046, <ItemEntryModel>{
            "internalName": "w7A5",
            "slabOrder": 274
        }),
        new ItemEntryBase(1047, <ItemEntryModel>{
            "internalName": "w7A6",
            "slabOrder": 275
        }),
        new ItemEntryBase(1048, <ItemEntryModel>{
            "internalName": "w7A7",
            "slabOrder": 276
        }),
        new ItemEntryBase(1049, <ItemEntryModel>{
            "internalName": "w7A8",
            "slabOrder": 277
        }),
        new ItemEntryBase(1050, <ItemEntryModel>{
            "internalName": "w7A9",
            "slabOrder": 278
        }),
        new ItemEntryBase(1051, <ItemEntryModel>{
            "internalName": "w7A10",
            "slabOrder": 279
        }),
        new ItemEntryBase(1052, <ItemEntryModel>{
            "internalName": "w7A11",
            "slabOrder": 280
        }),
        new ItemEntryBase(1053, <ItemEntryModel>{
            "internalName": "w7A12",
            "slabOrder": 281
        }),
        new ItemEntryBase(1054, <ItemEntryModel>{
            "internalName": "w7B1",
            "slabOrder": 282
        }),
        new ItemEntryBase(1055, <ItemEntryModel>{
            "internalName": "w7B1b",
            "slabOrder": 283
        }),
        new ItemEntryBase(1056, <ItemEntryModel>{
            "internalName": "w7B2",
            "slabOrder": 284
        }),
        new ItemEntryBase(1057, <ItemEntryModel>{
            "internalName": "w7B3",
            "slabOrder": 285
        }),
        new ItemEntryBase(1058, <ItemEntryModel>{
            "internalName": "w7B4",
            "slabOrder": 286
        }),
        new ItemEntryBase(1059, <ItemEntryModel>{
            "internalName": "w7B5",
            "slabOrder": 287
        }),
        new ItemEntryBase(1060, <ItemEntryModel>{
            "internalName": "w7B6",
            "slabOrder": 288
        }),
        new ItemEntryBase(1061, <ItemEntryModel>{
            "internalName": "w7B7",
            "slabOrder": 289
        }),
        new ItemEntryBase(1062, <ItemEntryModel>{
            "internalName": "w7B8",
            "slabOrder": 290
        }),
        new ItemEntryBase(1063, <ItemEntryModel>{
            "internalName": "w7B9",
            "slabOrder": 291
        }),
        new ItemEntryBase(1064, <ItemEntryModel>{
            "internalName": "w7B10",
            "slabOrder": 292
        }),
        new ItemEntryBase(1065, <ItemEntryModel>{
            "internalName": "w7B11",
            "slabOrder": 293
        }),
        new ItemEntryBase(1066, <ItemEntryModel>{
            "internalName": "w7B11b",
            "slabOrder": 294
        }),
        new ItemEntryBase(1067, <ItemEntryModel>{
            "internalName": "w7B12",
            "slabOrder": 295
        }),
        new ItemEntryBase(1068, <ItemEntryModel>{
            "internalName": "w7B12b",
            "slabOrder": 296
        }),
        new ItemEntryBase(1069, <ItemEntryModel>{
            "internalName": "GemP35",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1070, <ItemEntryModel>{
            "internalName": "ObolHyper0",
            "slabOrder": 1540
        }),
        new ItemEntryBase(1071, <ItemEntryModel>{
            "internalName": "ObolHyper1",
            "slabOrder": 1541
        }),
        new ItemEntryBase(1072, <ItemEntryModel>{
            "internalName": "ObolHyper2",
            "slabOrder": 1542
        }),
        new ItemEntryBase(1073, <ItemEntryModel>{
            "internalName": "ObolHyper3",
            "slabOrder": 1543
        }),
        new ItemEntryBase(1074, <ItemEntryModel>{
            "internalName": "ObolHyperB0",
            "slabOrder": 1544
        }),
        new ItemEntryBase(1075, <ItemEntryModel>{
            "internalName": "ObolHyperB1",
            "slabOrder": 1545
        }),
        new ItemEntryBase(1076, <ItemEntryModel>{
            "internalName": "ObolHyperB2",
            "slabOrder": 1546
        }),
        new ItemEntryBase(1077, <ItemEntryModel>{
            "internalName": "ObolHyperB3",
            "slabOrder": 1547
        }),
        new ItemEntryBase(1078, <ItemEntryModel>{
            "internalName": "ObolBronze0",
            "slabOrder": 1439
        }),
        new ItemEntryBase(1079, <ItemEntryModel>{
            "internalName": "ObolSilver0",
            "slabOrder": 1440
        }),
        new ItemEntryBase(1080, <ItemEntryModel>{
            "internalName": "ObolGold0",
            "slabOrder": 1441
        }),
        new ItemEntryBase(1081, <ItemEntryModel>{
            "internalName": "ObolPlatinum0",
            "slabOrder": 1442
        }),
        new ItemEntryBase(1082, <ItemEntryModel>{
            "internalName": "ObolPink0",
            "slabOrder": 1443
        }),
        new ItemEntryBase(1083, <ItemEntryModel>{
            "internalName": "ObolBronze1",
            "slabOrder": 1444
        }),
        new ItemEntryBase(1084, <ItemEntryModel>{
            "internalName": "ObolSilver1",
            "slabOrder": 1445
        }),
        new ItemEntryBase(1085, <ItemEntryModel>{
            "internalName": "ObolGold1",
            "slabOrder": 1446
        }),
        new ItemEntryBase(1086, <ItemEntryModel>{
            "internalName": "ObolPlatinum1",
            "slabOrder": 1447
        }),
        new ItemEntryBase(1087, <ItemEntryModel>{
            "internalName": "ObolPink1",
            "slabOrder": 1448
        }),
        new ItemEntryBase(1088, <ItemEntryModel>{
            "internalName": "ObolBronze2",
            "slabOrder": 1449
        }),
        new ItemEntryBase(1089, <ItemEntryModel>{
            "internalName": "ObolSilver2",
            "slabOrder": 1450
        }),
        new ItemEntryBase(1090, <ItemEntryModel>{
            "internalName": "ObolGold2",
            "slabOrder": 1451
        }),
        new ItemEntryBase(1091, <ItemEntryModel>{
            "internalName": "ObolPlatinum2",
            "slabOrder": 1452
        }),
        new ItemEntryBase(1092, <ItemEntryModel>{
            "internalName": "ObolPink2",
            "slabOrder": 1453
        }),
        new ItemEntryBase(1093, <ItemEntryModel>{
            "internalName": "ObolBronze3",
            "slabOrder": 1454
        }),
        new ItemEntryBase(1094, <ItemEntryModel>{
            "internalName": "ObolSilver3",
            "slabOrder": 1455
        }),
        new ItemEntryBase(1095, <ItemEntryModel>{
            "internalName": "ObolGold3",
            "slabOrder": 1456
        }),
        new ItemEntryBase(1096, <ItemEntryModel>{
            "internalName": "ObolPlatinum3",
            "slabOrder": 1457
        }),
        new ItemEntryBase(1097, <ItemEntryModel>{
            "internalName": "ObolPink3",
            "slabOrder": 1458
        }),
        new ItemEntryBase(1098, <ItemEntryModel>{
            "internalName": "ObolBronzeDamage",
            "slabOrder": 1459
        }),
        new ItemEntryBase(1099, <ItemEntryModel>{
            "internalName": "ObolSilverDamage",
            "slabOrder": 1460
        }),
        new ItemEntryBase(1100, <ItemEntryModel>{
            "internalName": "ObolGoldDamage",
            "slabOrder": 1461
        }),
        new ItemEntryBase(1101, <ItemEntryModel>{
            "internalName": "ObolPlatinumDamage",
            "slabOrder": 1462
        }),
        new ItemEntryBase(1102, <ItemEntryModel>{
            "internalName": "ObolPinkDamage",
            "slabOrder": 1463
        }),
        new ItemEntryBase(1103, <ItemEntryModel>{
            "internalName": "ObolPlatinumSpeed",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1104, <ItemEntryModel>{
            "internalName": "ObolSilverMoney",
            "slabOrder": 1464
        }),
        new ItemEntryBase(1105, <ItemEntryModel>{
            "internalName": "ObolGoldMoney",
            "slabOrder": 1465
        }),
        new ItemEntryBase(1106, <ItemEntryModel>{
            "internalName": "ObolBronzeMining",
            "slabOrder": 1466
        }),
        new ItemEntryBase(1107, <ItemEntryModel>{
            "internalName": "ObolSilverMining",
            "slabOrder": 1467
        }),
        new ItemEntryBase(1108, <ItemEntryModel>{
            "internalName": "ObolGoldMining",
            "slabOrder": 1468
        }),
        new ItemEntryBase(1109, <ItemEntryModel>{
            "internalName": "ObolPlatinumMining",
            "slabOrder": 1469
        }),
        new ItemEntryBase(1110, <ItemEntryModel>{
            "internalName": "ObolPinkMining",
            "slabOrder": 1470
        }),
        new ItemEntryBase(1111, <ItemEntryModel>{
            "internalName": "ObolBronzeChoppin",
            "slabOrder": 1471
        }),
        new ItemEntryBase(1112, <ItemEntryModel>{
            "internalName": "ObolSilverChoppin",
            "slabOrder": 1472
        }),
        new ItemEntryBase(1113, <ItemEntryModel>{
            "internalName": "ObolGoldChoppin",
            "slabOrder": 1473
        }),
        new ItemEntryBase(1114, <ItemEntryModel>{
            "internalName": "ObolPlatinumChoppin",
            "slabOrder": 1474
        }),
        new ItemEntryBase(1115, <ItemEntryModel>{
            "internalName": "ObolPinkChoppin",
            "slabOrder": 1475
        }),
        new ItemEntryBase(1116, <ItemEntryModel>{
            "internalName": "ObolBronzeFishing",
            "slabOrder": 1476
        }),
        new ItemEntryBase(1117, <ItemEntryModel>{
            "internalName": "ObolSilverFishing",
            "slabOrder": 1477
        }),
        new ItemEntryBase(1118, <ItemEntryModel>{
            "internalName": "ObolGoldFishing",
            "slabOrder": 1478
        }),
        new ItemEntryBase(1119, <ItemEntryModel>{
            "internalName": "ObolPlatinumFishing",
            "slabOrder": 1479
        }),
        new ItemEntryBase(1120, <ItemEntryModel>{
            "internalName": "ObolPinkFishing",
            "slabOrder": 1480
        }),
        new ItemEntryBase(1121, <ItemEntryModel>{
            "internalName": "ObolBronzeCatching",
            "slabOrder": 1481
        }),
        new ItemEntryBase(1122, <ItemEntryModel>{
            "internalName": "ObolSilverCatching",
            "slabOrder": 1482
        }),
        new ItemEntryBase(1123, <ItemEntryModel>{
            "internalName": "ObolGoldCatching",
            "slabOrder": 1483
        }),
        new ItemEntryBase(1124, <ItemEntryModel>{
            "internalName": "ObolPlatinumCatching",
            "slabOrder": 1484
        }),
        new ItemEntryBase(1125, <ItemEntryModel>{
            "internalName": "ObolPinkCatching",
            "slabOrder": 1485
        }),
        new ItemEntryBase(1126, <ItemEntryModel>{
            "internalName": "ObolSilverLuck",
            "slabOrder": 1486
        }),
        new ItemEntryBase(1127, <ItemEntryModel>{
            "internalName": "ObolGoldLuck",
            "slabOrder": 1487
        }),
        new ItemEntryBase(1128, <ItemEntryModel>{
            "internalName": "ObolPlatinumLuck",
            "slabOrder": 1488
        }),
        new ItemEntryBase(1129, <ItemEntryModel>{
            "internalName": "ObolPinkLuck",
            "slabOrder": 1489
        }),
        new ItemEntryBase(1130, <ItemEntryModel>{
            "internalName": "ObolBronzePop",
            "slabOrder": 1490
        }),
        new ItemEntryBase(1131, <ItemEntryModel>{
            "internalName": "ObolSilverPop",
            "slabOrder": 1491
        }),
        new ItemEntryBase(1132, <ItemEntryModel>{
            "internalName": "ObolGoldPop",
            "slabOrder": 1492
        }),
        new ItemEntryBase(1133, <ItemEntryModel>{
            "internalName": "ObolPlatinumPop",
            "slabOrder": 1493
        }),
        new ItemEntryBase(1134, <ItemEntryModel>{
            "internalName": "ObolPinkPop",
            "slabOrder": 1494
        }),
        new ItemEntryBase(1135, <ItemEntryModel>{
            "internalName": "ObolBronzeKill",
            "slabOrder": 1495
        }),
        new ItemEntryBase(1136, <ItemEntryModel>{
            "internalName": "ObolSilverKill",
            "slabOrder": 1496
        }),
        new ItemEntryBase(1137, <ItemEntryModel>{
            "internalName": "ObolGoldKill",
            "slabOrder": 1497
        }),
        new ItemEntryBase(1138, <ItemEntryModel>{
            "internalName": "ObolPlatinumKill",
            "slabOrder": 1498
        }),
        new ItemEntryBase(1139, <ItemEntryModel>{
            "internalName": "ObolPinkKill",
            "slabOrder": 1499
        }),
        new ItemEntryBase(1140, <ItemEntryModel>{
            "internalName": "ObolBronzeEXP",
            "slabOrder": 1500
        }),
        new ItemEntryBase(1141, <ItemEntryModel>{
            "internalName": "ObolSilverEXP",
            "slabOrder": 1501
        }),
        new ItemEntryBase(1142, <ItemEntryModel>{
            "internalName": "ObolGoldEXP",
            "slabOrder": 1502
        }),
        new ItemEntryBase(1143, <ItemEntryModel>{
            "internalName": "ObolPlatinumEXP",
            "slabOrder": 1503
        }),
        new ItemEntryBase(1144, <ItemEntryModel>{
            "internalName": "ObolPinkEXP",
            "slabOrder": 1504
        }),
        new ItemEntryBase(1145, <ItemEntryModel>{
            "internalName": "ObolBronzeCard",
            "slabOrder": 1505
        }),
        new ItemEntryBase(1146, <ItemEntryModel>{
            "internalName": "ObolSilverCard",
            "slabOrder": 1506
        }),
        new ItemEntryBase(1147, <ItemEntryModel>{
            "internalName": "ObolGoldCard",
            "slabOrder": 1507
        }),
        new ItemEntryBase(1148, <ItemEntryModel>{
            "internalName": "ObolPlatinumCard",
            "slabOrder": 1508
        }),
        new ItemEntryBase(1149, <ItemEntryModel>{
            "internalName": "ObolPinkCard",
            "slabOrder": 1509
        }),
        new ItemEntryBase(1150, <ItemEntryModel>{
            "internalName": "ObolBronzeDef",
            "slabOrder": 1510
        }),
        new ItemEntryBase(1151, <ItemEntryModel>{
            "internalName": "ObolSilverDef",
            "slabOrder": 1511
        }),
        new ItemEntryBase(1152, <ItemEntryModel>{
            "internalName": "ObolGoldDef",
            "slabOrder": 1512
        }),
        new ItemEntryBase(1153, <ItemEntryModel>{
            "internalName": "ObolPlatinumDef",
            "slabOrder": 1513
        }),
        new ItemEntryBase(1154, <ItemEntryModel>{
            "internalName": "ObolPinkDef",
            "slabOrder": 1514
        }),
        new ItemEntryBase(1155, <ItemEntryModel>{
            "internalName": "ObolBronzeTrapping",
            "slabOrder": 1515
        }),
        new ItemEntryBase(1156, <ItemEntryModel>{
            "internalName": "ObolSilverTrapping",
            "slabOrder": 1516
        }),
        new ItemEntryBase(1157, <ItemEntryModel>{
            "internalName": "ObolGoldTrapping",
            "slabOrder": 1517
        }),
        new ItemEntryBase(1158, <ItemEntryModel>{
            "internalName": "ObolPlatinumTrapping",
            "slabOrder": 1518
        }),
        new ItemEntryBase(1159, <ItemEntryModel>{
            "internalName": "ObolPinkTrapping",
            "slabOrder": 1519
        }),
        new ItemEntryBase(1160, <ItemEntryModel>{
            "internalName": "ObolBronzeCons",
            "slabOrder": 1520
        }),
        new ItemEntryBase(1161, <ItemEntryModel>{
            "internalName": "ObolSilverCons",
            "slabOrder": 1521
        }),
        new ItemEntryBase(1162, <ItemEntryModel>{
            "internalName": "ObolGoldCons",
            "slabOrder": 1522
        }),
        new ItemEntryBase(1163, <ItemEntryModel>{
            "internalName": "ObolPlatinumCons",
            "slabOrder": 1523
        }),
        new ItemEntryBase(1164, <ItemEntryModel>{
            "internalName": "ObolPinkCons",
            "slabOrder": 1524
        }),
        new ItemEntryBase(1165, <ItemEntryModel>{
            "internalName": "ObolBronzeWorship",
            "slabOrder": 1525
        }),
        new ItemEntryBase(1166, <ItemEntryModel>{
            "internalName": "ObolSilverWorship",
            "slabOrder": 1526
        }),
        new ItemEntryBase(1167, <ItemEntryModel>{
            "internalName": "ObolGoldWorship",
            "slabOrder": 1527
        }),
        new ItemEntryBase(1168, <ItemEntryModel>{
            "internalName": "ObolPlatinumWorship",
            "slabOrder": 1528
        }),
        new ItemEntryBase(1169, <ItemEntryModel>{
            "internalName": "ObolPinkWorship",
            "slabOrder": 1529
        }),
        new ItemEntryBase(1170, <ItemEntryModel>{
            "internalName": "ObolAmarokA",
            "slabOrder": 1531
        }),
        new ItemEntryBase(1171, <ItemEntryModel>{
            "internalName": "ObolEfauntA",
            "slabOrder": 1532
        }),
        new ItemEntryBase(1172, <ItemEntryModel>{
            "internalName": "ObolChizoarA",
            "slabOrder": 1535
        }),
        new ItemEntryBase(1173, <ItemEntryModel>{
            "internalName": "ObolSlush",
            "slabOrder": 1534
        }),
        new ItemEntryBase(1174, <ItemEntryModel>{
            "internalName": "ObolLava",
            "slabOrder": 1537
        }),
        new ItemEntryBase(1175, <ItemEntryModel>{
            "internalName": "ObolTroll",
            "slabOrder": 1536
        }),
        new ItemEntryBase(1176, <ItemEntryModel>{
            "internalName": "ObolFrog",
            "slabOrder": 1530
        }),
        new ItemEntryBase(1177, <ItemEntryModel>{
            "internalName": "ObolKnight",
            "slabOrder": 1533
        }),
        new ItemEntryBase(1178, <ItemEntryModel>{
            "internalName": "ObolKruk",
            "slabOrder": 1538
        }),
        new ItemEntryBase(1179, <ItemEntryModel>{
            "internalName": "ObolEmp",
            "slabOrder": 1539
        }),
        new ItemEntryBase(1180, <ItemEntryModel>{
            "internalName": "MaxCapBagT2",
            "slabOrder": 1343
        }),
        new ItemEntryBase(1181, <ItemEntryModel>{
            "internalName": "MaxCapBag1",
            "slabOrder": 1344
        }),
        new ItemEntryBase(1182, <ItemEntryModel>{
            "internalName": "MaxCapBag2",
            "slabOrder": 1345
        }),
        new ItemEntryBase(1183, <ItemEntryModel>{
            "internalName": "MaxCapBag3",
            "slabOrder": 1346
        }),
        new ItemEntryBase(1184, <ItemEntryModel>{
            "internalName": "MaxCapBag4",
            "slabOrder": 1347
        }),
        new ItemEntryBase(1185, <ItemEntryModel>{
            "internalName": "MaxCapBag5",
            "slabOrder": 1348
        }),
        new ItemEntryBase(1186, <ItemEntryModel>{
            "internalName": "MaxCapBagMi6",
            "slabOrder": 1349
        }),
        new ItemEntryBase(1187, <ItemEntryModel>{
            "internalName": "MaxCapBagMi7",
            "slabOrder": 1350
        }),
        new ItemEntryBase(1188, <ItemEntryModel>{
            "internalName": "MaxCapBagMi8",
            "slabOrder": 1351
        }),
        new ItemEntryBase(1189, <ItemEntryModel>{
            "internalName": "MaxCapBagMi9",
            "slabOrder": 1352
        }),
        new ItemEntryBase(1190, <ItemEntryModel>{
            "internalName": "MaxCapBagMi10",
            "slabOrder": 1353
        }),
        new ItemEntryBase(1191, <ItemEntryModel>{
            "internalName": "MaxCapBagMi11",
            "slabOrder": 1354
        }),
        new ItemEntryBase(1192, <ItemEntryModel>{
            "internalName": "MaxCapBagMi12",
            "slabOrder": 1355
        }),
        new ItemEntryBase(1193, <ItemEntryModel>{
            "internalName": "MaxCapBagT1",
            "slabOrder": 1356
        }),
        new ItemEntryBase(1194, <ItemEntryModel>{
            "internalName": "MaxCapBag7",
            "slabOrder": 1357
        }),
        new ItemEntryBase(1195, <ItemEntryModel>{
            "internalName": "MaxCapBag9",
            "slabOrder": 1358
        }),
        new ItemEntryBase(1196, <ItemEntryModel>{
            "internalName": "MaxCapBagT3",
            "slabOrder": 1359
        }),
        new ItemEntryBase(1197, <ItemEntryModel>{
            "internalName": "MaxCapBagT4",
            "slabOrder": 1360
        }),
        new ItemEntryBase(1198, <ItemEntryModel>{
            "internalName": "MaxCapBagT5",
            "slabOrder": 1361
        }),
        new ItemEntryBase(1199, <ItemEntryModel>{
            "internalName": "MaxCapBagT6",
            "slabOrder": 1362
        }),
        new ItemEntryBase(1200, <ItemEntryModel>{
            "internalName": "MaxCapBagT7",
            "slabOrder": 1363
        }),
        new ItemEntryBase(1201, <ItemEntryModel>{
            "internalName": "MaxCapBagT8",
            "slabOrder": 1364
        }),
        new ItemEntryBase(1202, <ItemEntryModel>{
            "internalName": "MaxCapBagT9",
            "slabOrder": 1365
        }),
        new ItemEntryBase(1203, <ItemEntryModel>{
            "internalName": "MaxCapBagT10",
            "slabOrder": 1366
        }),
        new ItemEntryBase(1204, <ItemEntryModel>{
            "internalName": "MaxCapBagT11",
            "slabOrder": 1367
        }),
        new ItemEntryBase(1205, <ItemEntryModel>{
            "internalName": "MaxCapBagT12",
            "slabOrder": 1368
        }),
        new ItemEntryBase(1206, <ItemEntryModel>{
            "internalName": "MaxCapBag6",
            "slabOrder": 1369
        }),
        new ItemEntryBase(1207, <ItemEntryModel>{
            "internalName": "MaxCapBag8",
            "slabOrder": 1370
        }),
        new ItemEntryBase(1208, <ItemEntryModel>{
            "internalName": "MaxCapBag10",
            "slabOrder": 1371
        }),
        new ItemEntryBase(1209, <ItemEntryModel>{
            "internalName": "MaxCapBagF3",
            "slabOrder": 1372
        }),
        new ItemEntryBase(1210, <ItemEntryModel>{
            "internalName": "MaxCapBagF4",
            "slabOrder": 1373
        }),
        new ItemEntryBase(1211, <ItemEntryModel>{
            "internalName": "MaxCapBagF5",
            "slabOrder": 1374
        }),
        new ItemEntryBase(1212, <ItemEntryModel>{
            "internalName": "MaxCapBagF6",
            "slabOrder": 1375
        }),
        new ItemEntryBase(1213, <ItemEntryModel>{
            "internalName": "MaxCapBagF7",
            "slabOrder": 1376
        }),
        new ItemEntryBase(1214, <ItemEntryModel>{
            "internalName": "MaxCapBagF8",
            "slabOrder": 1377
        }),
        new ItemEntryBase(1215, <ItemEntryModel>{
            "internalName": "MaxCapBagF9",
            "slabOrder": 1378
        }),
        new ItemEntryBase(1216, <ItemEntryModel>{
            "internalName": "MaxCapBagF10",
            "slabOrder": 1379
        }),
        new ItemEntryBase(1217, <ItemEntryModel>{
            "internalName": "MaxCapBagF11",
            "slabOrder": 1380
        }),
        new ItemEntryBase(1218, <ItemEntryModel>{
            "internalName": "MaxCapBagF12",
            "slabOrder": 1381
        }),
        new ItemEntryBase(1219, <ItemEntryModel>{
            "internalName": "MaxCapBagM1",
            "slabOrder": 1382
        }),
        new ItemEntryBase(1220, <ItemEntryModel>{
            "internalName": "MaxCapBagM2",
            "slabOrder": 1383
        }),
        new ItemEntryBase(1221, <ItemEntryModel>{
            "internalName": "MaxCapBagM3",
            "slabOrder": 1384
        }),
        new ItemEntryBase(1222, <ItemEntryModel>{
            "internalName": "MaxCapBagM4",
            "slabOrder": 1385
        }),
        new ItemEntryBase(1223, <ItemEntryModel>{
            "internalName": "MaxCapBagM5",
            "slabOrder": 1386
        }),
        new ItemEntryBase(1224, <ItemEntryModel>{
            "internalName": "MaxCapBagM6",
            "slabOrder": 1387
        }),
        new ItemEntryBase(1225, <ItemEntryModel>{
            "internalName": "MaxCapBagM7",
            "slabOrder": 1388
        }),
        new ItemEntryBase(1226, <ItemEntryModel>{
            "internalName": "MaxCapBagM8",
            "slabOrder": 1389
        }),
        new ItemEntryBase(1227, <ItemEntryModel>{
            "internalName": "MaxCapBagM9",
            "slabOrder": 1390
        }),
        new ItemEntryBase(1228, <ItemEntryModel>{
            "internalName": "MaxCapBagM10",
            "slabOrder": 1391
        }),
        new ItemEntryBase(1229, <ItemEntryModel>{
            "internalName": "MaxCapBagM11",
            "slabOrder": 1392
        }),
        new ItemEntryBase(1230, <ItemEntryModel>{
            "internalName": "MaxCapBagM12",
            "slabOrder": 1393
        }),
        new ItemEntryBase(1231, <ItemEntryModel>{
            "internalName": "MaxCapBagM13",
            "slabOrder": 1394
        }),
        new ItemEntryBase(1232, <ItemEntryModel>{
            "internalName": "MaxCapBagFi0",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1233, <ItemEntryModel>{
            "internalName": "MaxCapBagFi1",
            "slabOrder": 1395
        }),
        new ItemEntryBase(1234, <ItemEntryModel>{
            "internalName": "MaxCapBagFi2",
            "slabOrder": 1396
        }),
        new ItemEntryBase(1235, <ItemEntryModel>{
            "internalName": "MaxCapBagFi3",
            "slabOrder": 1397
        }),
        new ItemEntryBase(1236, <ItemEntryModel>{
            "internalName": "MaxCapBagFi4",
            "slabOrder": 1398
        }),
        new ItemEntryBase(1237, <ItemEntryModel>{
            "internalName": "MaxCapBagFi5",
            "slabOrder": 1399
        }),
        new ItemEntryBase(1238, <ItemEntryModel>{
            "internalName": "MaxCapBagFi6",
            "slabOrder": 1400
        }),
        new ItemEntryBase(1239, <ItemEntryModel>{
            "internalName": "MaxCapBagFi7",
            "slabOrder": 1401
        }),
        new ItemEntryBase(1240, <ItemEntryModel>{
            "internalName": "MaxCapBagFi8",
            "slabOrder": 1402
        }),
        new ItemEntryBase(1241, <ItemEntryModel>{
            "internalName": "MaxCapBagFi9",
            "slabOrder": 1403
        }),
        new ItemEntryBase(1242, <ItemEntryModel>{
            "internalName": "MaxCapBagFi10",
            "slabOrder": 1404
        }),
        new ItemEntryBase(1243, <ItemEntryModel>{
            "internalName": "MaxCapBagFi11",
            "slabOrder": 1405
        }),
        new ItemEntryBase(1244, <ItemEntryModel>{
            "internalName": "MaxCapBagFi12",
            "slabOrder": 1406
        }),
        new ItemEntryBase(1245, <ItemEntryModel>{
            "internalName": "MaxCapBagB0",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1246, <ItemEntryModel>{
            "internalName": "MaxCapBagB1",
            "slabOrder": 1407
        }),
        new ItemEntryBase(1247, <ItemEntryModel>{
            "internalName": "MaxCapBagB2",
            "slabOrder": 1408
        }),
        new ItemEntryBase(1248, <ItemEntryModel>{
            "internalName": "MaxCapBagB3",
            "slabOrder": 1409
        }),
        new ItemEntryBase(1249, <ItemEntryModel>{
            "internalName": "MaxCapBagB4",
            "slabOrder": 1410
        }),
        new ItemEntryBase(1250, <ItemEntryModel>{
            "internalName": "MaxCapBagB5",
            "slabOrder": 1411
        }),
        new ItemEntryBase(1251, <ItemEntryModel>{
            "internalName": "MaxCapBagB6",
            "slabOrder": 1412
        }),
        new ItemEntryBase(1252, <ItemEntryModel>{
            "internalName": "MaxCapBagB7",
            "slabOrder": 1413
        }),
        new ItemEntryBase(1253, <ItemEntryModel>{
            "internalName": "MaxCapBagB8",
            "slabOrder": 1414
        }),
        new ItemEntryBase(1254, <ItemEntryModel>{
            "internalName": "MaxCapBagB9",
            "slabOrder": 1415
        }),
        new ItemEntryBase(1255, <ItemEntryModel>{
            "internalName": "MaxCapBagB10",
            "slabOrder": 1416
        }),
        new ItemEntryBase(1256, <ItemEntryModel>{
            "internalName": "MaxCapBagB11",
            "slabOrder": 1417
        }),
        new ItemEntryBase(1257, <ItemEntryModel>{
            "internalName": "MaxCapBagB12",
            "slabOrder": 1418
        }),
        new ItemEntryBase(1258, <ItemEntryModel>{
            "internalName": "MaxCapBagTr0",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1259, <ItemEntryModel>{
            "internalName": "MaxCapBagTr1",
            "slabOrder": 1419
        }),
        new ItemEntryBase(1260, <ItemEntryModel>{
            "internalName": "MaxCapBagTr2",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1261, <ItemEntryModel>{
            "internalName": "MaxCapBagTr3",
            "slabOrder": 1420
        }),
        new ItemEntryBase(1262, <ItemEntryModel>{
            "internalName": "MaxCapBagTr4",
            "slabOrder": 1421
        }),
        new ItemEntryBase(1263, <ItemEntryModel>{
            "internalName": "MaxCapBagTr5",
            "slabOrder": 1422
        }),
        new ItemEntryBase(1264, <ItemEntryModel>{
            "internalName": "MaxCapBagTr6",
            "slabOrder": 1423
        }),
        new ItemEntryBase(1265, <ItemEntryModel>{
            "internalName": "MaxCapBagTr7",
            "slabOrder": 1424
        }),
        new ItemEntryBase(1266, <ItemEntryModel>{
            "internalName": "MaxCapBagTr8",
            "slabOrder": 1425
        }),
        new ItemEntryBase(1267, <ItemEntryModel>{
            "internalName": "MaxCapBagTr9",
            "slabOrder": 1426
        }),
        new ItemEntryBase(1268, <ItemEntryModel>{
            "internalName": "MaxCapBagTr10",
            "slabOrder": 1427
        }),
        new ItemEntryBase(1269, <ItemEntryModel>{
            "internalName": "MaxCapBagTr11",
            "slabOrder": 1428
        }),
        new ItemEntryBase(1270, <ItemEntryModel>{
            "internalName": "MaxCapBagS0",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1271, <ItemEntryModel>{
            "internalName": "MaxCapBagS1",
            "slabOrder": 1429
        }),
        new ItemEntryBase(1272, <ItemEntryModel>{
            "internalName": "MaxCapBagS2",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1273, <ItemEntryModel>{
            "internalName": "MaxCapBagS3",
            "slabOrder": 1430
        }),
        new ItemEntryBase(1274, <ItemEntryModel>{
            "internalName": "MaxCapBagS4",
            "slabOrder": 1431
        }),
        new ItemEntryBase(1275, <ItemEntryModel>{
            "internalName": "MaxCapBagS5",
            "slabOrder": 1432
        }),
        new ItemEntryBase(1276, <ItemEntryModel>{
            "internalName": "MaxCapBagS6",
            "slabOrder": 1433
        }),
        new ItemEntryBase(1277, <ItemEntryModel>{
            "internalName": "MaxCapBagS7",
            "slabOrder": 1434
        }),
        new ItemEntryBase(1278, <ItemEntryModel>{
            "internalName": "MaxCapBagS8",
            "slabOrder": 1435
        }),
        new ItemEntryBase(1279, <ItemEntryModel>{
            "internalName": "MaxCapBagS9",
            "slabOrder": 1436
        }),
        new ItemEntryBase(1280, <ItemEntryModel>{
            "internalName": "MaxCapBagS10",
            "slabOrder": 1437
        }),
        new ItemEntryBase(1281, <ItemEntryModel>{
            "internalName": "MaxCapBagS11",
            "slabOrder": 1438
        }),
        new ItemEntryBase(1282, <ItemEntryModel>{
            "internalName": "Key1",
            "slabOrder": 976
        }),
        new ItemEntryBase(1283, <ItemEntryModel>{
            "internalName": "Key2",
            "slabOrder": 977
        }),
        new ItemEntryBase(1284, <ItemEntryModel>{
            "internalName": "Key3",
            "slabOrder": 978
        }),
        new ItemEntryBase(1285, <ItemEntryModel>{
            "internalName": "Key4",
            "slabOrder": 979
        }),
        new ItemEntryBase(1286, <ItemEntryModel>{
            "internalName": "Key5",
            "slabOrder": 980
        }),
        new ItemEntryBase(1287, <ItemEntryModel>{
            "internalName": "ObolFrag",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1288, <ItemEntryModel>{
            "internalName": "DoubleAFKtix",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1289, <ItemEntryModel>{
            "internalName": "TixCol",
            "slabOrder": 981
        }),
        new ItemEntryBase(1290, <ItemEntryModel>{
            "internalName": "DeliveryBox",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1291, <ItemEntryModel>{
            "internalName": "SilverPen",
            "slabOrder": 982
        }),
        new ItemEntryBase(1292, <ItemEntryModel>{
            "internalName": "PremiumGem",
            "slabOrder": 983
        }),
        new ItemEntryBase(1293, <ItemEntryModel>{
            "internalName": "TalentPoint1",
            "slabOrder": 984
        }),
        new ItemEntryBase(1294, <ItemEntryModel>{
            "internalName": "TalentPoint2",
            "slabOrder": 985
        }),
        new ItemEntryBase(1295, <ItemEntryModel>{
            "internalName": "TalentPoint3",
            "slabOrder": 986
        }),
        new ItemEntryBase(1296, <ItemEntryModel>{
            "internalName": "TalentPoint4",
            "slabOrder": 987
        }),
        new ItemEntryBase(1297, <ItemEntryModel>{
            "internalName": "TalentPoint5",
            "slabOrder": 988
        }),
        new ItemEntryBase(1298, <ItemEntryModel>{
            "internalName": "TalentPoint6",
            "slabOrder": 989
        }),
        new ItemEntryBase(1299, <ItemEntryModel>{
            "internalName": "Gfoodcoupon",
            "slabOrder": 990
        }),
        new ItemEntryBase(1300, <ItemEntryModel>{
            "internalName": "GfoodcouponS",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1301, <ItemEntryModel>{
            "internalName": "ItemsCoupon1",
            "slabOrder": 991
        }),
        new ItemEntryBase(1302, <ItemEntryModel>{
            "internalName": "ItemsCoupon2",
            "slabOrder": 992
        }),
        new ItemEntryBase(1303, <ItemEntryModel>{
            "internalName": "Quest14",
            "slabOrder": 1142
        }),
        new ItemEntryBase(1304, <ItemEntryModel>{
            "internalName": "Quest15",
            "slabOrder": 1143
        }),
        new ItemEntryBase(1305, <ItemEntryModel>{
            "internalName": "Quest16",
            "slabOrder": 1144
        }),
        new ItemEntryBase(1306, <ItemEntryModel>{
            "internalName": "Quest18",
            "slabOrder": 1145
        }),
        new ItemEntryBase(1307, <ItemEntryModel>{
            "internalName": "Quest19",
            "slabOrder": 1146
        }),
        new ItemEntryBase(1308, <ItemEntryModel>{
            "internalName": "Quest20",
            "slabOrder": 1147
        }),
        new ItemEntryBase(1309, <ItemEntryModel>{
            "internalName": "Quest21",
            "slabOrder": 1148
        }),
        new ItemEntryBase(1310, <ItemEntryModel>{
            "internalName": "Quest22",
            "slabOrder": 1149
        }),
        new ItemEntryBase(1311, <ItemEntryModel>{
            "internalName": "Quest23",
            "slabOrder": 1150
        }),
        new ItemEntryBase(1312, <ItemEntryModel>{
            "internalName": "Quest24",
            "slabOrder": 1151
        }),
        new ItemEntryBase(1313, <ItemEntryModel>{
            "internalName": "Quest25",
            "slabOrder": 1152
        }),
        new ItemEntryBase(1314, <ItemEntryModel>{
            "internalName": "Quest26",
            "slabOrder": 1153
        }),
        new ItemEntryBase(1315, <ItemEntryModel>{
            "internalName": "Quest27",
            "slabOrder": 1154
        }),
        new ItemEntryBase(1316, <ItemEntryModel>{
            "internalName": "Quest28",
            "slabOrder": 1168
        }),
        new ItemEntryBase(1317, <ItemEntryModel>{
            "internalName": "GoldricP1",
            "slabOrder": 1155
        }),
        new ItemEntryBase(1318, <ItemEntryModel>{
            "internalName": "KeyFrag",
            "slabOrder": 1822
        }),
        new ItemEntryBase(1319, <ItemEntryModel>{
            "internalName": "DungCredits1",
            "slabOrder": 1823
        }),
        new ItemEntryBase(1320, <ItemEntryModel>{
            "internalName": "LootDice",
            "slabOrder": 1824
        }),
        new ItemEntryBase(1321, <ItemEntryModel>{
            "internalName": "Tree7D",
            "slabOrder": 1825
        }),
        new ItemEntryBase(1322, <ItemEntryModel>{
            "internalName": "PlatD",
            "slabOrder": 1826
        }),
        new ItemEntryBase(1323, <ItemEntryModel>{
            "internalName": "Fish1D",
            "slabOrder": 1827
        }),
        new ItemEntryBase(1324, <ItemEntryModel>{
            "internalName": "Fish3D",
            "slabOrder": 1828
        }),
        new ItemEntryBase(1325, <ItemEntryModel>{
            "internalName": "Cashb",
            "slabOrder": 1829
        }),
        new ItemEntryBase(1326, <ItemEntryModel>{
            "internalName": "Dung3Ice",
            "slabOrder": 1830
        }),
        new ItemEntryBase(1327, <ItemEntryModel>{
            "internalName": "EquipmentGown0",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1328, <ItemEntryModel>{
            "internalName": "EquipmentGown1",
            "slabOrder": 793
        }),
        new ItemEntryBase(1329, <ItemEntryModel>{
            "internalName": "EquipmentGown2",
            "slabOrder": 794
        }),
        new ItemEntryBase(1330, <ItemEntryModel>{
            "internalName": "EquipmentGown3",
            "slabOrder": 795
        }),
        new ItemEntryBase(1331, <ItemEntryModel>{
            "internalName": "EquipmentGown4",
            "slabOrder": 796
        }),
        new ItemEntryBase(1332, <ItemEntryModel>{
            "internalName": "EquipmentGown5",
            "slabOrder": 797
        }),
        new ItemEntryBase(1333, <ItemEntryModel>{
            "internalName": "EquipmentGown6",
            "slabOrder": 798
        }),
        new ItemEntryBase(1334, <ItemEntryModel>{
            "internalName": "EquipmentGown7",
            "slabOrder": 799
        }),
        new ItemEntryBase(1335, <ItemEntryModel>{
            "internalName": "EquipmentGown8",
            "slabOrder": 800
        }),
        new ItemEntryBase(1336, <ItemEntryModel>{
            "internalName": "EquipmentGown9",
            "slabOrder": 801
        }),
        new ItemEntryBase(1337, <ItemEntryModel>{
            "internalName": "EquipmentKeychain0",
            "slabOrder": 700
        }),
        new ItemEntryBase(1338, <ItemEntryModel>{
            "internalName": "EquipmentKeychain1",
            "slabOrder": 701
        }),
        new ItemEntryBase(1339, <ItemEntryModel>{
            "internalName": "EquipmentKeychain2",
            "slabOrder": 702
        }),
        new ItemEntryBase(1340, <ItemEntryModel>{
            "internalName": "EquipmentKeychain3",
            "slabOrder": 703
        }),
        new ItemEntryBase(1341, <ItemEntryModel>{
            "internalName": "EquipmentKeychain4",
            "slabOrder": 704
        }),
        new ItemEntryBase(1342, <ItemEntryModel>{
            "internalName": "EquipmentKeychain5",
            "slabOrder": 705
        }),
        new ItemEntryBase(1343, <ItemEntryModel>{
            "internalName": "EquipmentKeychain6",
            "slabOrder": 706
        }),
        new ItemEntryBase(1344, <ItemEntryModel>{
            "internalName": "EquipmentKeychain7",
            "slabOrder": 707
        }),
        new ItemEntryBase(1345, <ItemEntryModel>{
            "internalName": "EquipmentKeychain8",
            "slabOrder": 708
        }),
        new ItemEntryBase(1346, <ItemEntryModel>{
            "internalName": "EquipmentKeychain9",
            "slabOrder": 709
        }),
        new ItemEntryBase(1347, <ItemEntryModel>{
            "internalName": "EquipmentKeychain10",
            "slabOrder": 710
        }),
        new ItemEntryBase(1348, <ItemEntryModel>{
            "internalName": "EquipmentKeychain11",
            "slabOrder": 711
        }),
        new ItemEntryBase(1349, <ItemEntryModel>{
            "internalName": "EquipmentKeychain12",
            "slabOrder": 712
        }),
        new ItemEntryBase(1350, <ItemEntryModel>{
            "internalName": "EquipmentKeychain13",
            "slabOrder": 713
        }),
        new ItemEntryBase(1351, <ItemEntryModel>{
            "internalName": "EquipmentKeychain14",
            "slabOrder": 714
        }),
        new ItemEntryBase(1352, <ItemEntryModel>{
            "internalName": "EquipmentKeychain15",
            "slabOrder": 715
        }),
        new ItemEntryBase(1353, <ItemEntryModel>{
            "internalName": "EquipmentKeychain16",
            "slabOrder": 716
        }),
        new ItemEntryBase(1354, <ItemEntryModel>{
            "internalName": "EquipmentKeychain17",
            "slabOrder": 717
        }),
        new ItemEntryBase(1355, <ItemEntryModel>{
            "internalName": "EquipmentKeychain18",
            "slabOrder": 718
        }),
        new ItemEntryBase(1356, <ItemEntryModel>{
            "internalName": "EquipmentKeychain19",
            "slabOrder": 719
        }),
        new ItemEntryBase(1357, <ItemEntryModel>{
            "internalName": "EquipmentKeychain20",
            "slabOrder": 720
        }),
        new ItemEntryBase(1358, <ItemEntryModel>{
            "internalName": "EquipmentKeychain21",
            "slabOrder": 721
        }),
        new ItemEntryBase(1359, <ItemEntryModel>{
            "internalName": "EquipmentKeychain22",
            "slabOrder": 722
        }),
        new ItemEntryBase(1360, <ItemEntryModel>{
            "internalName": "EquipmentKeychain23",
            "slabOrder": 723
        }),
        new ItemEntryBase(1361, <ItemEntryModel>{
            "internalName": "EquipmentKeychain24",
            "slabOrder": 724
        }),
        new ItemEntryBase(1362, <ItemEntryModel>{
            "internalName": "EquipmentKeychain25",
            "slabOrder": 725
        }),
        new ItemEntryBase(1363, <ItemEntryModel>{
            "internalName": "EquipmentKeychain26",
            "slabOrder": 726
        }),
        new ItemEntryBase(1364, <ItemEntryModel>{
            "internalName": "EquipmentKeychain27",
            "slabOrder": 727
        }),
        new ItemEntryBase(1365, <ItemEntryModel>{
            "internalName": "EquipmentKeychain28",
            "slabOrder": 728
        }),
        new ItemEntryBase(1366, <ItemEntryModel>{
            "internalName": "EquipmentKeychain29",
            "slabOrder": 729
        }),
        new ItemEntryBase(1367, <ItemEntryModel>{
            "internalName": "EquipmentTools1",
            "slabOrder": 802
        }),
        new ItemEntryBase(1368, <ItemEntryModel>{
            "internalName": "EquipmentTools2",
            "slabOrder": 803
        }),
        new ItemEntryBase(1369, <ItemEntryModel>{
            "internalName": "EquipmentTools3",
            "slabOrder": 804
        }),
        new ItemEntryBase(1370, <ItemEntryModel>{
            "internalName": "EquipmentTools5",
            "slabOrder": 805
        }),
        new ItemEntryBase(1371, <ItemEntryModel>{
            "internalName": "EquipmentTools6",
            "slabOrder": 806
        }),
        new ItemEntryBase(1372, <ItemEntryModel>{
            "internalName": "EquipmentTools7",
            "slabOrder": 807
        }),
        new ItemEntryBase(1373, <ItemEntryModel>{
            "internalName": "EquipmentTools11",
            "slabOrder": 808
        }),
        new ItemEntryBase(1374, <ItemEntryModel>{
            "internalName": "EquipmentTools8",
            "slabOrder": 809
        }),
        new ItemEntryBase(1375, <ItemEntryModel>{
            "internalName": "EquipmentTools12",
            "slabOrder": 810
        }),
        new ItemEntryBase(1376, <ItemEntryModel>{
            "internalName": "EquipmentTools9",
            "slabOrder": 811
        }),
        new ItemEntryBase(1377, <ItemEntryModel>{
            "internalName": "EquipmentTools14",
            "slabOrder": 812
        }),
        new ItemEntryBase(1378, <ItemEntryModel>{
            "internalName": "EquipmentTools15",
            "slabOrder": 813
        }),
        new ItemEntryBase(1379, <ItemEntryModel>{
            "internalName": "EquipmentTools16",
            "slabOrder": 816
        }),
        new ItemEntryBase(1380, <ItemEntryModel>{
            "internalName": "EquipmentTools17",
            "slabOrder": 817
        }),
        new ItemEntryBase(1381, <ItemEntryModel>{
            "internalName": "EquipmentTools10",
            "slabOrder": 814
        }),
        new ItemEntryBase(1382, <ItemEntryModel>{
            "internalName": "EquipmentTools13",
            "slabOrder": 815
        }),
        new ItemEntryBase(1383, <ItemEntryModel>{
            "internalName": "EquipmentToolsHatchet0",
            "slabOrder": 818
        }),
        new ItemEntryBase(1384, <ItemEntryModel>{
            "internalName": "EquipmentToolsHatchet3",
            "slabOrder": 819
        }),
        new ItemEntryBase(1385, <ItemEntryModel>{
            "internalName": "EquipmentToolsHatchet1",
            "slabOrder": 820
        }),
        new ItemEntryBase(1386, <ItemEntryModel>{
            "internalName": "EquipmentToolsHatchet2b",
            "slabOrder": 821
        }),
        new ItemEntryBase(1387, <ItemEntryModel>{
            "internalName": "EquipmentToolsHatchet2",
            "slabOrder": 822
        }),
        new ItemEntryBase(1388, <ItemEntryModel>{
            "internalName": "EquipmentToolsHatchet4",
            "slabOrder": 823
        }),
        new ItemEntryBase(1389, <ItemEntryModel>{
            "internalName": "EquipmentToolsHatchet5",
            "slabOrder": 824
        }),
        new ItemEntryBase(1390, <ItemEntryModel>{
            "internalName": "EquipmentToolsHatchet7",
            "slabOrder": 825
        }),
        new ItemEntryBase(1391, <ItemEntryModel>{
            "internalName": "EquipmentToolsHatchet6",
            "slabOrder": 826
        }),
        new ItemEntryBase(1392, <ItemEntryModel>{
            "internalName": "EquipmentToolsHatchet8",
            "slabOrder": 827
        }),
        new ItemEntryBase(1393, <ItemEntryModel>{
            "internalName": "EquipmentToolsHatchet9",
            "slabOrder": 828
        }),
        new ItemEntryBase(1394, <ItemEntryModel>{
            "internalName": "EquipmentToolsHatchet12",
            "slabOrder": 829
        }),
        new ItemEntryBase(1395, <ItemEntryModel>{
            "internalName": "EquipmentToolsHatchet10",
            "slabOrder": 830
        }),
        new ItemEntryBase(1396, <ItemEntryModel>{
            "internalName": "EquipmentToolsHatchet11",
            "slabOrder": 831
        }),
        new ItemEntryBase(1397, <ItemEntryModel>{
            "internalName": "EquipmentToolsHatchet13",
            "slabOrder": 832
        }),
        new ItemEntryBase(1398, <ItemEntryModel>{
            "internalName": "EquipmentToolsHatchet14",
            "slabOrder": 833
        }),
        new ItemEntryBase(1399, <ItemEntryModel>{
            "internalName": "FishingRod1",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1400, <ItemEntryModel>{
            "internalName": "FishingRod2",
            "slabOrder": 834
        }),
        new ItemEntryBase(1401, <ItemEntryModel>{
            "internalName": "FishingRod3",
            "slabOrder": 835
        }),
        new ItemEntryBase(1402, <ItemEntryModel>{
            "internalName": "FishingRod4",
            "slabOrder": 836
        }),
        new ItemEntryBase(1403, <ItemEntryModel>{
            "internalName": "FishingRod5",
            "slabOrder": 837
        }),
        new ItemEntryBase(1404, <ItemEntryModel>{
            "internalName": "FishingRod6",
            "slabOrder": 838
        }),
        new ItemEntryBase(1405, <ItemEntryModel>{
            "internalName": "FishingRod7",
            "slabOrder": 839
        }),
        new ItemEntryBase(1406, <ItemEntryModel>{
            "internalName": "FishingRod8",
            "slabOrder": 840
        }),
        new ItemEntryBase(1407, <ItemEntryModel>{
            "internalName": "FishingRod9",
            "slabOrder": 841
        }),
        new ItemEntryBase(1408, <ItemEntryModel>{
            "internalName": "FishingRod10",
            "slabOrder": 842
        }),
        new ItemEntryBase(1409, <ItemEntryModel>{
            "internalName": "FishingRod11",
            "slabOrder": 843
        }),
        new ItemEntryBase(1410, <ItemEntryModel>{
            "internalName": "FishingRod12",
            "slabOrder": 844
        }),
        new ItemEntryBase(1411, <ItemEntryModel>{
            "internalName": "FishingRod13",
            "slabOrder": 845
        }),
        new ItemEntryBase(1412, <ItemEntryModel>{
            "internalName": "FishingRod14",
            "slabOrder": 846
        }),
        new ItemEntryBase(1413, <ItemEntryModel>{
            "internalName": "CatchingNet1",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1414, <ItemEntryModel>{
            "internalName": "CatchingNet2",
            "slabOrder": 847
        }),
        new ItemEntryBase(1415, <ItemEntryModel>{
            "internalName": "CatchingNet3",
            "slabOrder": 848
        }),
        new ItemEntryBase(1416, <ItemEntryModel>{
            "internalName": "CatchingNet4",
            "slabOrder": 849
        }),
        new ItemEntryBase(1417, <ItemEntryModel>{
            "internalName": "CatchingNet5",
            "slabOrder": 850
        }),
        new ItemEntryBase(1418, <ItemEntryModel>{
            "internalName": "CatchingNet6",
            "slabOrder": 851
        }),
        new ItemEntryBase(1419, <ItemEntryModel>{
            "internalName": "CatchingNet7",
            "slabOrder": 852
        }),
        new ItemEntryBase(1420, <ItemEntryModel>{
            "internalName": "CatchingNet8",
            "slabOrder": 853
        }),
        new ItemEntryBase(1421, <ItemEntryModel>{
            "internalName": "CatchingNet9",
            "slabOrder": 854
        }),
        new ItemEntryBase(1422, <ItemEntryModel>{
            "internalName": "CatchingNet10",
            "slabOrder": 855
        }),
        new ItemEntryBase(1423, <ItemEntryModel>{
            "internalName": "CatchingNet11",
            "slabOrder": 856
        }),
        new ItemEntryBase(1424, <ItemEntryModel>{
            "internalName": "CatchingNet12",
            "slabOrder": 857
        }),
        new ItemEntryBase(1425, <ItemEntryModel>{
            "internalName": "CatchingNet13",
            "slabOrder": 858
        }),
        new ItemEntryBase(1426, <ItemEntryModel>{
            "internalName": "CatchingNet14",
            "slabOrder": 859
        }),
        new ItemEntryBase(1427, <ItemEntryModel>{
            "internalName": "TrapBoxSet1",
            "slabOrder": 860
        }),
        new ItemEntryBase(1428, <ItemEntryModel>{
            "internalName": "TrapBoxSet2",
            "slabOrder": 861
        }),
        new ItemEntryBase(1429, <ItemEntryModel>{
            "internalName": "TrapBoxSet3",
            "slabOrder": 862
        }),
        new ItemEntryBase(1430, <ItemEntryModel>{
            "internalName": "TrapBoxSet4",
            "slabOrder": 863
        }),
        new ItemEntryBase(1431, <ItemEntryModel>{
            "internalName": "TrapBoxSet5",
            "slabOrder": 864
        }),
        new ItemEntryBase(1432, <ItemEntryModel>{
            "internalName": "TrapBoxSet6",
            "slabOrder": 865
        }),
        new ItemEntryBase(1433, <ItemEntryModel>{
            "internalName": "TrapBoxSet7",
            "slabOrder": 866
        }),
        new ItemEntryBase(1434, <ItemEntryModel>{
            "internalName": "TrapBoxSet8",
            "slabOrder": 867
        }),
        new ItemEntryBase(1435, <ItemEntryModel>{
            "internalName": "TrapBoxSet9",
            "slabOrder": 868
        }),
        new ItemEntryBase(1436, <ItemEntryModel>{
            "internalName": "TrapBoxSet10",
            "slabOrder": 869
        }),
        new ItemEntryBase(1437, <ItemEntryModel>{
            "internalName": "TrapBoxSet11",
            "slabOrder": 870
        }),
        new ItemEntryBase(1438, <ItemEntryModel>{
            "internalName": "TrapBoxSet12",
            "slabOrder": 871
        }),
        new ItemEntryBase(1439, <ItemEntryModel>{
            "internalName": "WorshipSkull1",
            "slabOrder": 872
        }),
        new ItemEntryBase(1440, <ItemEntryModel>{
            "internalName": "WorshipSkull2",
            "slabOrder": 873
        }),
        new ItemEntryBase(1441, <ItemEntryModel>{
            "internalName": "WorshipSkull3",
            "slabOrder": 874
        }),
        new ItemEntryBase(1442, <ItemEntryModel>{
            "internalName": "WorshipSkull4",
            "slabOrder": 875
        }),
        new ItemEntryBase(1443, <ItemEntryModel>{
            "internalName": "WorshipSkull5",
            "slabOrder": 876
        }),
        new ItemEntryBase(1444, <ItemEntryModel>{
            "internalName": "WorshipSkull6",
            "slabOrder": 877
        }),
        new ItemEntryBase(1445, <ItemEntryModel>{
            "internalName": "WorshipSkull7",
            "slabOrder": 878
        }),
        new ItemEntryBase(1446, <ItemEntryModel>{
            "internalName": "WorshipSkull8",
            "slabOrder": 879
        }),
        new ItemEntryBase(1447, <ItemEntryModel>{
            "internalName": "WorshipSkull9",
            "slabOrder": 880
        }),
        new ItemEntryBase(1448, <ItemEntryModel>{
            "internalName": "WorshipSkull10",
            "slabOrder": 881
        }),
        new ItemEntryBase(1449, <ItemEntryModel>{
            "internalName": "WorshipSkull11",
            "slabOrder": 882
        }),
        new ItemEntryBase(1450, <ItemEntryModel>{
            "internalName": "WorshipSkull12",
            "slabOrder": 883
        }),
        new ItemEntryBase(1451, <ItemEntryModel>{
            "internalName": "WorshipSkull13",
            "slabOrder": 884
        }),
        new ItemEntryBase(1452, <ItemEntryModel>{
            "internalName": "DNAgun0",
            "slabOrder": 885
        }),
        new ItemEntryBase(1453, <ItemEntryModel>{
            "internalName": "DNAgun1",
            "slabOrder": 886
        }),
        new ItemEntryBase(1454, <ItemEntryModel>{
            "internalName": "DNAgun2",
            "slabOrder": 887
        }),
        new ItemEntryBase(1455, <ItemEntryModel>{
            "internalName": "DNAgun3",
            "slabOrder": 888
        }),
        new ItemEntryBase(1456, <ItemEntryModel>{
            "internalName": "FoodHealth1",
            "slabOrder": 889
        }),
        new ItemEntryBase(1457, <ItemEntryModel>{
            "internalName": "FoodHealth3",
            "slabOrder": 890
        }),
        new ItemEntryBase(1458, <ItemEntryModel>{
            "internalName": "FoodHealth2",
            "slabOrder": 891
        }),
        new ItemEntryBase(1459, <ItemEntryModel>{
            "internalName": "Peanut",
            "slabOrder": 892
        }),
        new ItemEntryBase(1460, <ItemEntryModel>{
            "internalName": "FoodHealth4",
            "slabOrder": 896
        }),
        new ItemEntryBase(1461, <ItemEntryModel>{
            "internalName": "FoodHealth6",
            "slabOrder": 897
        }),
        new ItemEntryBase(1462, <ItemEntryModel>{
            "internalName": "FoodHealth7",
            "slabOrder": 898
        }),
        new ItemEntryBase(1463, <ItemEntryModel>{
            "internalName": "FoodHealth10",
            "slabOrder": 899
        }),
        new ItemEntryBase(1464, <ItemEntryModel>{
            "internalName": "FoodHealth9",
            "slabOrder": 900
        }),
        new ItemEntryBase(1465, <ItemEntryModel>{
            "internalName": "FoodHealth11",
            "slabOrder": 901
        }),
        new ItemEntryBase(1466, <ItemEntryModel>{
            "internalName": "FoodHealth13",
            "slabOrder": 902
        }),
        new ItemEntryBase(1467, <ItemEntryModel>{
            "internalName": "FoodHealth12",
            "slabOrder": 903
        }),
        new ItemEntryBase(1468, <ItemEntryModel>{
            "internalName": "FoodHealth14",
            "slabOrder": 904
        }),
        new ItemEntryBase(1469, <ItemEntryModel>{
            "internalName": "FoodHealth15",
            "slabOrder": 905
        }),
        new ItemEntryBase(1470, <ItemEntryModel>{
            "internalName": "FoodHealth16",
            "slabOrder": 906
        }),
        new ItemEntryBase(1471, <ItemEntryModel>{
            "internalName": "FoodHealth17",
            "slabOrder": 907
        }),
        new ItemEntryBase(1472, <ItemEntryModel>{
            "internalName": "FoodHealth18",
            "slabOrder": 908
        }),
        new ItemEntryBase(1473, <ItemEntryModel>{
            "internalName": "FoodHealth19",
            "slabOrder": 909
        }),
        new ItemEntryBase(1474, <ItemEntryModel>{
            "internalName": "FoodHealth5",
            "slabOrder": 893
        }),
        new ItemEntryBase(1475, <ItemEntryModel>{
            "internalName": "FoodHealth8",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1476, <ItemEntryModel>{
            "internalName": "FoodEvent8",
            "slabOrder": 894
        }),
        new ItemEntryBase(1477, <ItemEntryModel>{
            "internalName": "Meatloaf",
            "slabOrder": 895
        }),
        new ItemEntryBase(1478, <ItemEntryModel>{
            "internalName": "FoodPotOr1",
            "slabOrder": 910
        }),
        new ItemEntryBase(1479, <ItemEntryModel>{
            "internalName": "FoodPotOr2",
            "slabOrder": 911
        }),
        new ItemEntryBase(1480, <ItemEntryModel>{
            "internalName": "FoodPotOr3",
            "slabOrder": 912
        }),
        new ItemEntryBase(1481, <ItemEntryModel>{
            "internalName": "FoodPotOr4",
            "slabOrder": 913
        }),
        new ItemEntryBase(1482, <ItemEntryModel>{
            "internalName": "FoodPotRe1",
            "slabOrder": 914
        }),
        new ItemEntryBase(1483, <ItemEntryModel>{
            "internalName": "FoodPotRe2",
            "slabOrder": 915
        }),
        new ItemEntryBase(1484, <ItemEntryModel>{
            "internalName": "FoodPotRe3",
            "slabOrder": 916
        }),
        new ItemEntryBase(1485, <ItemEntryModel>{
            "internalName": "FoodPotRe4",
            "slabOrder": 917
        }),
        new ItemEntryBase(1486, <ItemEntryModel>{
            "internalName": "FoodPotGr1",
            "slabOrder": 918
        }),
        new ItemEntryBase(1487, <ItemEntryModel>{
            "internalName": "FoodPotGr2",
            "slabOrder": 919
        }),
        new ItemEntryBase(1488, <ItemEntryModel>{
            "internalName": "FoodPotGr3",
            "slabOrder": 920
        }),
        new ItemEntryBase(1489, <ItemEntryModel>{
            "internalName": "FoodPotGr4",
            "slabOrder": 921
        }),
        new ItemEntryBase(1490, <ItemEntryModel>{
            "internalName": "FoodEvent7",
            "slabOrder": 922
        }),
        new ItemEntryBase(1491, <ItemEntryModel>{
            "internalName": "FoodPotMana1",
            "slabOrder": 923
        }),
        new ItemEntryBase(1492, <ItemEntryModel>{
            "internalName": "FoodPotMana2",
            "slabOrder": 924
        }),
        new ItemEntryBase(1493, <ItemEntryModel>{
            "internalName": "FoodPotMana3",
            "slabOrder": 925
        }),
        new ItemEntryBase(1494, <ItemEntryModel>{
            "internalName": "FoodPotMana4",
            "slabOrder": 926
        }),
        new ItemEntryBase(1495, <ItemEntryModel>{
            "internalName": "FoodPotYe1",
            "slabOrder": 927
        }),
        new ItemEntryBase(1496, <ItemEntryModel>{
            "internalName": "FoodPotYe2",
            "slabOrder": 928
        }),
        new ItemEntryBase(1497, <ItemEntryModel>{
            "internalName": "FoodPotYe3",
            "slabOrder": 929
        }),
        new ItemEntryBase(1498, <ItemEntryModel>{
            "internalName": "FoodPotYe4",
            "slabOrder": 930
        }),
        new ItemEntryBase(1499, <ItemEntryModel>{
            "internalName": "FoodPotYe5",
            "slabOrder": 931
        }),
        new ItemEntryBase(1500, <ItemEntryModel>{
            "internalName": "FoodEvent6",
            "slabOrder": 932
        }),
        new ItemEntryBase(1501, <ItemEntryModel>{
            "internalName": "Pearl3",
            "slabOrder": 933
        }),
        new ItemEntryBase(1502, <ItemEntryModel>{
            "internalName": "FoodMining1",
            "slabOrder": 934
        }),
        new ItemEntryBase(1503, <ItemEntryModel>{
            "internalName": "FoodEvent1",
            "slabOrder": 935
        }),
        new ItemEntryBase(1504, <ItemEntryModel>{
            "internalName": "Pearl2",
            "slabOrder": 936
        }),
        new ItemEntryBase(1505, <ItemEntryModel>{
            "internalName": "FoodChoppin1",
            "slabOrder": 937
        }),
        new ItemEntryBase(1506, <ItemEntryModel>{
            "internalName": "FoodEvent2",
            "slabOrder": 938
        }),
        new ItemEntryBase(1507, <ItemEntryModel>{
            "internalName": "FoodFish1",
            "slabOrder": 939
        }),
        new ItemEntryBase(1508, <ItemEntryModel>{
            "internalName": "FoodEvent3",
            "slabOrder": 940
        }),
        new ItemEntryBase(1509, <ItemEntryModel>{
            "internalName": "Pearl1",
            "slabOrder": 941
        }),
        new ItemEntryBase(1510, <ItemEntryModel>{
            "internalName": "FoodCatch1",
            "slabOrder": 942
        }),
        new ItemEntryBase(1511, <ItemEntryModel>{
            "internalName": "FoodEvent4",
            "slabOrder": 943
        }),
        new ItemEntryBase(1512, <ItemEntryModel>{
            "internalName": "FoodTrapping1",
            "slabOrder": 944
        }),
        new ItemEntryBase(1513, <ItemEntryModel>{
            "internalName": "FoodWorship1",
            "slabOrder": 945
        }),
        new ItemEntryBase(1514, <ItemEntryModel>{
            "internalName": "Bullet",
            "slabOrder": 946
        }),
        new ItemEntryBase(1515, <ItemEntryModel>{
            "internalName": "BulletB",
            "slabOrder": 947
        }),
        new ItemEntryBase(1516, <ItemEntryModel>{
            "internalName": "Bullet3",
            "slabOrder": 948
        }),
        new ItemEntryBase(1517, <ItemEntryModel>{
            "internalName": "MidnightCookie",
            "slabOrder": 949
        }),
        new ItemEntryBase(1518, <ItemEntryModel>{
            "internalName": "FoodEvent5",
            "slabOrder": 950
        }),
        new ItemEntryBase(1519, <ItemEntryModel>{
            "internalName": "PeanutG",
            "slabOrder": 951
        }),
        new ItemEntryBase(1520, <ItemEntryModel>{
            "internalName": "FoodG1",
            "slabOrder": 952
        }),
        new ItemEntryBase(1521, <ItemEntryModel>{
            "internalName": "FoodG2",
            "slabOrder": 953
        }),
        new ItemEntryBase(1522, <ItemEntryModel>{
            "internalName": "FoodG3",
            "slabOrder": 954
        }),
        new ItemEntryBase(1523, <ItemEntryModel>{
            "internalName": "FoodG4",
            "slabOrder": 955
        }),
        new ItemEntryBase(1524, <ItemEntryModel>{
            "internalName": "FoodG5",
            "slabOrder": 956
        }),
        new ItemEntryBase(1525, <ItemEntryModel>{
            "internalName": "FoodG6",
            "slabOrder": 957
        }),
        new ItemEntryBase(1526, <ItemEntryModel>{
            "internalName": "FoodG7",
            "slabOrder": 958
        }),
        new ItemEntryBase(1527, <ItemEntryModel>{
            "internalName": "FoodG8",
            "slabOrder": 959
        }),
        new ItemEntryBase(1528, <ItemEntryModel>{
            "internalName": "FoodG9",
            "slabOrder": 960
        }),
        new ItemEntryBase(1529, <ItemEntryModel>{
            "internalName": "FoodG10",
            "slabOrder": 961
        }),
        new ItemEntryBase(1530, <ItemEntryModel>{
            "internalName": "FoodG11",
            "slabOrder": 962
        }),
        new ItemEntryBase(1531, <ItemEntryModel>{
            "internalName": "FoodG12",
            "slabOrder": 963
        }),
        new ItemEntryBase(1532, <ItemEntryModel>{
            "internalName": "FoodG13",
            "slabOrder": 964
        }),
        new ItemEntryBase(1533, <ItemEntryModel>{
            "internalName": "FoodG14",
            "slabOrder": 965
        }),
        new ItemEntryBase(1534, <ItemEntryModel>{
            "internalName": "FoodG15",
            "slabOrder": 966
        }),
        new ItemEntryBase(1535, <ItemEntryModel>{
            "internalName": "ButterBar",
            "slabOrder": 967
        }),
        new ItemEntryBase(1536, <ItemEntryModel>{
            "internalName": "rtt0",
            "slabOrder": 968
        }),
        new ItemEntryBase(1537, <ItemEntryModel>{
            "internalName": "ResetFrag",
            "slabOrder": 969
        }),
        new ItemEntryBase(1538, <ItemEntryModel>{
            "internalName": "ResetCompleted",
            "slabOrder": 970
        }),
        new ItemEntryBase(1539, <ItemEntryModel>{
            "internalName": "ResetCompletedS",
            "slabOrder": 971
        }),
        new ItemEntryBase(1540, <ItemEntryModel>{
            "internalName": "ClassSwap",
            "slabOrder": 972
        }),
        new ItemEntryBase(1541, <ItemEntryModel>{
            "internalName": "ClassSwapB",
            "slabOrder": 973
        }),
        new ItemEntryBase(1542, <ItemEntryModel>{
            "internalName": "ClassSwapC",
            "slabOrder": 974
        }),
        new ItemEntryBase(1543, <ItemEntryModel>{
            "internalName": "ResetBox",
            "slabOrder": 975
        }),
        new ItemEntryBase(1544, <ItemEntryModel>{
            "internalName": "Ht",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1545, <ItemEntryModel>{
            "internalName": "StonePremRestore",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1546, <ItemEntryModel>{
            "internalName": "StonePremStatswap",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1547, <ItemEntryModel>{
            "internalName": "ExpBalloon1",
            "slabOrder": 993
        }),
        new ItemEntryBase(1548, <ItemEntryModel>{
            "internalName": "ExpBalloon2",
            "slabOrder": 994
        }),
        new ItemEntryBase(1549, <ItemEntryModel>{
            "internalName": "ExpBalloon3",
            "slabOrder": 995
        }),
        new ItemEntryBase(1550, <ItemEntryModel>{
            "internalName": "JobApplication",
            "slabOrder": 1113
        }),
        new ItemEntryBase(1551, <ItemEntryModel>{
            "internalName": "SmithingHammerChisel",
            "slabOrder": 1114
        }),
        new ItemEntryBase(1552, <ItemEntryModel>{
            "internalName": "SmithingHammerChisel2",
            "slabOrder": 1115
        }),
        new ItemEntryBase(1553, <ItemEntryModel>{
            "internalName": "SmithingHammerChisel3",
            "slabOrder": 1116
        }),
        new ItemEntryBase(1554, <ItemEntryModel>{
            "internalName": "SmithingHammerChisel4",
            "slabOrder": 1117
        }),
        new ItemEntryBase(1555, <ItemEntryModel>{
            "internalName": "BobJoePickle",
            "slabOrder": 1118
        }),
        new ItemEntryBase(1556, <ItemEntryModel>{
            "internalName": "BallJoePickle",
            "slabOrder": 1119
        }),
        new ItemEntryBase(1557, <ItemEntryModel>{
            "internalName": "BoneJoePickle",
            "slabOrder": 1120
        }),
        new ItemEntryBase(1558, <ItemEntryModel>{
            "internalName": "Quest1",
            "slabOrder": 1121
        }),
        new ItemEntryBase(1559, <ItemEntryModel>{
            "internalName": "Crystal1",
            "slabOrder": 1122
        }),
        new ItemEntryBase(1560, <ItemEntryModel>{
            "internalName": "Crystal2",
            "slabOrder": 1123
        }),
        new ItemEntryBase(1561, <ItemEntryModel>{
            "internalName": "Crystal3",
            "slabOrder": 1124
        }),
        new ItemEntryBase(1562, <ItemEntryModel>{
            "internalName": "Crystal4",
            "slabOrder": 1125
        }),
        new ItemEntryBase(1563, <ItemEntryModel>{
            "internalName": "Crystal5",
            "slabOrder": 1126
        }),
        new ItemEntryBase(1564, <ItemEntryModel>{
            "internalName": "Crystal6",
            "slabOrder": 1127
        }),
        new ItemEntryBase(1565, <ItemEntryModel>{
            "internalName": "PeanutS",
            "slabOrder": 1128
        }),
        new ItemEntryBase(1566, <ItemEntryModel>{
            "internalName": "Quest3",
            "slabOrder": 1129
        }),
        new ItemEntryBase(1567, <ItemEntryModel>{
            "internalName": "Quest4",
            "slabOrder": 1130
        }),
        new ItemEntryBase(1568, <ItemEntryModel>{
            "internalName": "Mayo",
            "slabOrder": 1131
        }),
        new ItemEntryBase(1569, <ItemEntryModel>{
            "internalName": "Trash",
            "slabOrder": 1132
        }),
        new ItemEntryBase(1570, <ItemEntryModel>{
            "internalName": "Trash2",
            "slabOrder": 1133
        }),
        new ItemEntryBase(1571, <ItemEntryModel>{
            "internalName": "Trash3",
            "slabOrder": 1134
        }),
        new ItemEntryBase(1572, <ItemEntryModel>{
            "internalName": "Quest5",
            "slabOrder": 1135
        }),
        new ItemEntryBase(1573, <ItemEntryModel>{
            "internalName": "Quest6",
            "slabOrder": 1136
        }),
        new ItemEntryBase(1574, <ItemEntryModel>{
            "internalName": "Quest7",
            "slabOrder": 1137
        }),
        new ItemEntryBase(1575, <ItemEntryModel>{
            "internalName": "Quest8",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1576, <ItemEntryModel>{
            "internalName": "Quest10",
            "slabOrder": 1138
        }),
        new ItemEntryBase(1577, <ItemEntryModel>{
            "internalName": "Quest11",
            "slabOrder": 1139
        }),
        new ItemEntryBase(1578, <ItemEntryModel>{
            "internalName": "Quest12",
            "slabOrder": 1140
        }),
        new ItemEntryBase(1579, <ItemEntryModel>{
            "internalName": "Quest13",
            "slabOrder": 1141
        }),
        new ItemEntryBase(1580, <ItemEntryModel>{
            "internalName": "GoldricP2",
            "slabOrder": 1156
        }),
        new ItemEntryBase(1581, <ItemEntryModel>{
            "internalName": "GoldricP3",
            "slabOrder": 1157
        }),
        new ItemEntryBase(1582, <ItemEntryModel>{
            "internalName": "Quest30",
            "slabOrder": 999
        }),
        new ItemEntryBase(1583, <ItemEntryModel>{
            "internalName": "Quest31",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1584, <ItemEntryModel>{
            "internalName": "Cutter",
            "slabOrder": 1158
        }),
        new ItemEntryBase(1585, <ItemEntryModel>{
            "internalName": "Quest32",
            "slabOrder": 1159
        }),
        new ItemEntryBase(1586, <ItemEntryModel>{
            "internalName": "Quest33",
            "slabOrder": 1160
        }),
        new ItemEntryBase(1587, <ItemEntryModel>{
            "internalName": "Quest34",
            "slabOrder": 1161
        }),
        new ItemEntryBase(1588, <ItemEntryModel>{
            "internalName": "Quest35",
            "slabOrder": 1000
        }),
        new ItemEntryBase(1589, <ItemEntryModel>{
            "internalName": "Quest36",
            "slabOrder": 1001
        }),
        new ItemEntryBase(1590, <ItemEntryModel>{
            "internalName": "Quest37",
            "slabOrder": 1162
        }),
        new ItemEntryBase(1591, <ItemEntryModel>{
            "internalName": "Quest38",
            "slabOrder": 1002
        }),
        new ItemEntryBase(1592, <ItemEntryModel>{
            "internalName": "Quest39",
            "slabOrder": 1003
        }),
        new ItemEntryBase(1593, <ItemEntryModel>{
            "internalName": "Quest40",
            "slabOrder": 1004
        }),
        new ItemEntryBase(1594, <ItemEntryModel>{
            "internalName": "Quest41",
            "slabOrder": 1163
        }),
        new ItemEntryBase(1595, <ItemEntryModel>{
            "internalName": "Quest42",
            "slabOrder": 1005
        }),
        new ItemEntryBase(1596, <ItemEntryModel>{
            "internalName": "Quest43",
            "slabOrder": 1006
        }),
        new ItemEntryBase(1597, <ItemEntryModel>{
            "internalName": "Quest44",
            "slabOrder": 1007
        }),
        new ItemEntryBase(1598, <ItemEntryModel>{
            "internalName": "Quest45",
            "slabOrder": 1164
        }),
        new ItemEntryBase(1599, <ItemEntryModel>{
            "internalName": "Quest46",
            "slabOrder": 1165
        }),
        new ItemEntryBase(1600, <ItemEntryModel>{
            "internalName": "Quest47",
            "slabOrder": 1166
        }),
        new ItemEntryBase(1601, <ItemEntryModel>{
            "internalName": "Quest48",
            "slabOrder": 1167
        }),
        new ItemEntryBase(1602, <ItemEntryModel>{
            "internalName": "Quest49",
            "slabOrder": 1008
        }),
        new ItemEntryBase(1603, <ItemEntryModel>{
            "internalName": "Quest50",
            "slabOrder": 1009
        }),
        new ItemEntryBase(1604, <ItemEntryModel>{
            "internalName": "Quest88",
            "slabOrder": 1030
        }),
        new ItemEntryBase(1605, <ItemEntryModel>{
            "internalName": "Quest51",
            "slabOrder": 1180
        }),
        new ItemEntryBase(1606, <ItemEntryModel>{
            "internalName": "Quest52",
            "slabOrder": 1181
        }),
        new ItemEntryBase(1607, <ItemEntryModel>{
            "internalName": "PalmTreeD",
            "slabOrder": 1182
        }),
        new ItemEntryBase(1608, <ItemEntryModel>{
            "internalName": "Pearl4",
            "slabOrder": 996
        }),
        new ItemEntryBase(1609, <ItemEntryModel>{
            "internalName": "Pearl5",
            "slabOrder": 998
        }),
        new ItemEntryBase(1610, <ItemEntryModel>{
            "internalName": "Pearl6",
            "slabOrder": 997
        }),
        new ItemEntryBase(1611, <ItemEntryModel>{
            "internalName": "Quest53",
            "slabOrder": 1183
        }),
        new ItemEntryBase(1612, <ItemEntryModel>{
            "internalName": "Quest54",
            "slabOrder": 1184
        }),
        new ItemEntryBase(1613, <ItemEntryModel>{
            "internalName": "Quest55",
            "slabOrder": 1185
        }),
        new ItemEntryBase(1614, <ItemEntryModel>{
            "internalName": "Quest56",
            "slabOrder": 1186
        }),
        new ItemEntryBase(1615, <ItemEntryModel>{
            "internalName": "Quest57",
            "slabOrder": 1187
        }),
        new ItemEntryBase(1616, <ItemEntryModel>{
            "internalName": "Quest58",
            "slabOrder": 1188
        }),
        new ItemEntryBase(1617, <ItemEntryModel>{
            "internalName": "Quest59",
            "slabOrder": 1189
        }),
        new ItemEntryBase(1618, <ItemEntryModel>{
            "internalName": "Quest60",
            "slabOrder": 1190
        }),
        new ItemEntryBase(1619, <ItemEntryModel>{
            "internalName": "Quest61",
            "slabOrder": 1191
        }),
        new ItemEntryBase(1620, <ItemEntryModel>{
            "internalName": "Quest62",
            "slabOrder": 1192
        }),
        new ItemEntryBase(1621, <ItemEntryModel>{
            "internalName": "Quest63",
            "slabOrder": 1193
        }),
        new ItemEntryBase(1622, <ItemEntryModel>{
            "internalName": "Quest64",
            "slabOrder": 1194
        }),
        new ItemEntryBase(1623, <ItemEntryModel>{
            "internalName": "Quest65",
            "slabOrder": 1195
        }),
        new ItemEntryBase(1624, <ItemEntryModel>{
            "internalName": "Quest66",
            "slabOrder": 1196
        }),
        new ItemEntryBase(1625, <ItemEntryModel>{
            "internalName": "Quest67",
            "slabOrder": 1197
        }),
        new ItemEntryBase(1626, <ItemEntryModel>{
            "internalName": "Whetstone",
            "slabOrder": 1198
        }),
        new ItemEntryBase(1627, <ItemEntryModel>{
            "internalName": "Quest68",
            "slabOrder": 1199
        }),
        new ItemEntryBase(1628, <ItemEntryModel>{
            "internalName": "Quest69",
            "slabOrder": 1200
        }),
        new ItemEntryBase(1629, <ItemEntryModel>{
            "internalName": "Quest70",
            "slabOrder": 1010
        }),
        new ItemEntryBase(1630, <ItemEntryModel>{
            "internalName": "Quest71",
            "slabOrder": 1011
        }),
        new ItemEntryBase(1631, <ItemEntryModel>{
            "internalName": "Quest72",
            "slabOrder": 1012
        }),
        new ItemEntryBase(1632, <ItemEntryModel>{
            "internalName": "Quest73",
            "slabOrder": 1013
        }),
        new ItemEntryBase(1633, <ItemEntryModel>{
            "internalName": "Quest74",
            "slabOrder": 1201
        }),
        new ItemEntryBase(1634, <ItemEntryModel>{
            "internalName": "Quest75",
            "slabOrder": 1028
        }),
        new ItemEntryBase(1635, <ItemEntryModel>{
            "internalName": "Quest76",
            "slabOrder": 1038
        }),
        new ItemEntryBase(1636, <ItemEntryModel>{
            "internalName": "Quest77",
            "slabOrder": 1039
        }),
        new ItemEntryBase(1637, <ItemEntryModel>{
            "internalName": "Quest78",
            "slabOrder": 1202
        }),
        new ItemEntryBase(1638, <ItemEntryModel>{
            "internalName": "Quest79",
            "slabOrder": 1040
        }),
        new ItemEntryBase(1639, <ItemEntryModel>{
            "internalName": "Quest80",
            "slabOrder": 1041
        }),
        new ItemEntryBase(1640, <ItemEntryModel>{
            "internalName": "Quest81",
            "slabOrder": 1048
        }),
        new ItemEntryBase(1641, <ItemEntryModel>{
            "internalName": "Quest82",
            "slabOrder": 1049
        }),
        new ItemEntryBase(1642, <ItemEntryModel>{
            "internalName": "Quest83",
            "slabOrder": 1204
        }),
        new ItemEntryBase(1643, <ItemEntryModel>{
            "internalName": "Quest84",
            "slabOrder": 1205
        }),
        new ItemEntryBase(1644, <ItemEntryModel>{
            "internalName": "Quest85",
            "slabOrder": 1029
        }),
        new ItemEntryBase(1645, <ItemEntryModel>{
            "internalName": "Quest86",
            "slabOrder": 1171
        }),
        new ItemEntryBase(1646, <ItemEntryModel>{
            "internalName": "Quest87",
            "slabOrder": 1173
        }),
        new ItemEntryBase(1647, <ItemEntryModel>{
            "internalName": "Quest89",
            "slabOrder": 1031
        }),
        new ItemEntryBase(1648, <ItemEntryModel>{
            "internalName": "Quest90",
            "slabOrder": 1014
        }),
        new ItemEntryBase(1649, <ItemEntryModel>{
            "internalName": "Quest91",
            "slabOrder": 1032
        }),
        new ItemEntryBase(1650, <ItemEntryModel>{
            "internalName": "Quest92",
            "slabOrder": 1033
        }),
        new ItemEntryBase(1651, <ItemEntryModel>{
            "internalName": "Quest93",
            "slabOrder": 1174
        }),
        new ItemEntryBase(1652, <ItemEntryModel>{
            "internalName": "Quest94",
            "slabOrder": 1015
        }),
        new ItemEntryBase(1653, <ItemEntryModel>{
            "internalName": "Quest95",
            "slabOrder": 1050
        }),
        new ItemEntryBase(1654, <ItemEntryModel>{
            "internalName": "Quest111",
            "slabOrder": 1051
        }),
        new ItemEntryBase(1655, <ItemEntryModel>{
            "internalName": "Quest96",
            "slabOrder": 1054
        }),
        new ItemEntryBase(1656, <ItemEntryModel>{
            "internalName": "Quest97",
            "slabOrder": 1055
        }),
        new ItemEntryBase(1657, <ItemEntryModel>{
            "internalName": "Quest98",
            "slabOrder": 1175
        }),
        new ItemEntryBase(1658, <ItemEntryModel>{
            "internalName": "Quest99",
            "slabOrder": 1223
        }),
        new ItemEntryBase(1659, <ItemEntryModel>{
            "internalName": "Quest100",
            "slabOrder": 1176
        }),
        new ItemEntryBase(1660, <ItemEntryModel>{
            "internalName": "Quest101",
            "slabOrder": 1056
        }),
        new ItemEntryBase(1661, <ItemEntryModel>{
            "internalName": "Quest102",
            "slabOrder": 1042
        }),
        new ItemEntryBase(1662, <ItemEntryModel>{
            "internalName": "CaveGoldPiece",
            "slabOrder": 1207
        }),
        new ItemEntryBase(1663, <ItemEntryModel>{
            "internalName": "Quest103",
            "slabOrder": 1043
        }),
        new ItemEntryBase(1664, <ItemEntryModel>{
            "internalName": "Quest104",
            "slabOrder": 1172
        }),
        new ItemEntryBase(1665, <ItemEntryModel>{
            "internalName": "Quest105",
            "slabOrder": 1206
        }),
        new ItemEntryBase(1666, <ItemEntryModel>{
            "internalName": "Quest106",
            "slabOrder": 1203
        }),
        new ItemEntryBase(1667, <ItemEntryModel>{
            "internalName": "Quest107",
            "slabOrder": 1177
        }),
        new ItemEntryBase(1668, <ItemEntryModel>{
            "internalName": "Quest108",
            "slabOrder": 1057
        }),
        new ItemEntryBase(1669, <ItemEntryModel>{
            "internalName": "Quest109",
            "slabOrder": 1034
        }),
        new ItemEntryBase(1670, <ItemEntryModel>{
            "internalName": "Quest110",
            "slabOrder": 1240
        }),
        new ItemEntryBase(1671, <ItemEntryModel>{
            "internalName": "Quest113",
            "slabOrder": 1035
        }),
        new ItemEntryBase(1672, <ItemEntryModel>{
            "internalName": "Quest114",
            "slabOrder": 1052
        }),
        new ItemEntryBase(1673, <ItemEntryModel>{
            "internalName": "Quest115",
            "slabOrder": 1058
        }),
        new ItemEntryBase(1674, <ItemEntryModel>{
            "internalName": "Quest117",
            "slabOrder": 1036
        }),
        new ItemEntryBase(1675, <ItemEntryModel>{
            "internalName": "Quest119",
            "slabOrder": 1053
        }),
        new ItemEntryBase(1676, <ItemEntryModel>{
            "internalName": "Quest120",
            "slabOrder": 1037
        }),
        new ItemEntryBase(1677, <ItemEntryModel>{
            "internalName": "Orblet",
            "slabOrder": 1241
        }),
        new ItemEntryBase(1678, <ItemEntryModel>{
            "internalName": "CKsing",
            "slabOrder": 1242
        }),
        new ItemEntryBase(1679, <ItemEntryModel>{
            "internalName": "EquipmentSmithingTabs2",
            "slabOrder": 1325
        }),
        new ItemEntryBase(1680, <ItemEntryModel>{
            "internalName": "EquipmentSmithingTabs3",
            "slabOrder": 1326
        }),
        new ItemEntryBase(1681, <ItemEntryModel>{
            "internalName": "EquipmentSmithingTabs4",
            "slabOrder": 1327
        }),
        new ItemEntryBase(1682, <ItemEntryModel>{
            "internalName": "EquipmentSmithingTabs5",
            "slabOrder": 1328
        }),
        new ItemEntryBase(1683, <ItemEntryModel>{
            "internalName": "EquipmentSmithingTabs6",
            "slabOrder": 1329
        }),
        new ItemEntryBase(1684, <ItemEntryModel>{
            "internalName": "EquipmentSmithingTabs7",
            "slabOrder": 1330
        }),
        new ItemEntryBase(1685, <ItemEntryModel>{
            "internalName": "EquipmentSmithingTabs8",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1686, <ItemEntryModel>{
            "internalName": "EquipmentStatues1",
            "slabOrder": 1293
        }),
        new ItemEntryBase(1687, <ItemEntryModel>{
            "internalName": "EquipmentStatues2",
            "slabOrder": 1294
        }),
        new ItemEntryBase(1688, <ItemEntryModel>{
            "internalName": "EquipmentStatues3",
            "slabOrder": 1295
        }),
        new ItemEntryBase(1689, <ItemEntryModel>{
            "internalName": "EquipmentStatues4",
            "slabOrder": 1296
        }),
        new ItemEntryBase(1690, <ItemEntryModel>{
            "internalName": "EquipmentStatues5",
            "slabOrder": 1297
        }),
        new ItemEntryBase(1691, <ItemEntryModel>{
            "internalName": "EquipmentStatues6",
            "slabOrder": 1298
        }),
        new ItemEntryBase(1692, <ItemEntryModel>{
            "internalName": "EquipmentStatues7",
            "slabOrder": 1299
        }),
        new ItemEntryBase(1693, <ItemEntryModel>{
            "internalName": "EquipmentStatues8",
            "slabOrder": 1300
        }),
        new ItemEntryBase(1694, <ItemEntryModel>{
            "internalName": "EquipmentStatues9",
            "slabOrder": 1301
        }),
        new ItemEntryBase(1695, <ItemEntryModel>{
            "internalName": "EquipmentStatues10",
            "slabOrder": 1302
        }),
        new ItemEntryBase(1696, <ItemEntryModel>{
            "internalName": "EquipmentStatues11",
            "slabOrder": 1303
        }),
        new ItemEntryBase(1697, <ItemEntryModel>{
            "internalName": "EquipmentStatues12",
            "slabOrder": 1304
        }),
        new ItemEntryBase(1698, <ItemEntryModel>{
            "internalName": "EquipmentStatues13",
            "slabOrder": 1305
        }),
        new ItemEntryBase(1699, <ItemEntryModel>{
            "internalName": "EquipmentStatues14",
            "slabOrder": 1306
        }),
        new ItemEntryBase(1700, <ItemEntryModel>{
            "internalName": "EquipmentStatues15",
            "slabOrder": 1307
        }),
        new ItemEntryBase(1701, <ItemEntryModel>{
            "internalName": "EquipmentStatues16",
            "slabOrder": 1308
        }),
        new ItemEntryBase(1702, <ItemEntryModel>{
            "internalName": "EquipmentStatues17",
            "slabOrder": 1309
        }),
        new ItemEntryBase(1703, <ItemEntryModel>{
            "internalName": "EquipmentStatues18",
            "slabOrder": 1310
        }),
        new ItemEntryBase(1704, <ItemEntryModel>{
            "internalName": "EquipmentStatues19",
            "slabOrder": 1311
        }),
        new ItemEntryBase(1705, <ItemEntryModel>{
            "internalName": "EquipmentStatues20",
            "slabOrder": 1312
        }),
        new ItemEntryBase(1706, <ItemEntryModel>{
            "internalName": "EquipmentStatues21",
            "slabOrder": 1313
        }),
        new ItemEntryBase(1707, <ItemEntryModel>{
            "internalName": "EquipmentStatues22",
            "slabOrder": 1314
        }),
        new ItemEntryBase(1708, <ItemEntryModel>{
            "internalName": "EquipmentStatues23",
            "slabOrder": 1315
        }),
        new ItemEntryBase(1709, <ItemEntryModel>{
            "internalName": "EquipmentStatues24",
            "slabOrder": 1316
        }),
        new ItemEntryBase(1710, <ItemEntryModel>{
            "internalName": "EquipmentStatues25",
            "slabOrder": 1317
        }),
        new ItemEntryBase(1711, <ItemEntryModel>{
            "internalName": "EquipmentStatues26",
            "slabOrder": 1318
        }),
        new ItemEntryBase(1712, <ItemEntryModel>{
            "internalName": "EquipmentStatues27",
            "slabOrder": 1319
        }),
        new ItemEntryBase(1713, <ItemEntryModel>{
            "internalName": "EquipmentStatues28",
            "slabOrder": 1320
        }),
        new ItemEntryBase(1714, <ItemEntryModel>{
            "internalName": "EquipmentStatues29",
            "slabOrder": 1321
        }),
        new ItemEntryBase(1715, <ItemEntryModel>{
            "internalName": "EquipmentStatues30",
            "slabOrder": 1322
        }),
        new ItemEntryBase(1716, <ItemEntryModel>{
            "internalName": "EquipmentStatues31",
            "slabOrder": 1323
        }),
        new ItemEntryBase(1717, <ItemEntryModel>{
            "internalName": "EquipmentStatues32",
            "slabOrder": 1324
        }),
        new ItemEntryBase(1718, <ItemEntryModel>{
            "internalName": "SmithingRecipes1",
            "slabOrder": 1331
        }),
        new ItemEntryBase(1719, <ItemEntryModel>{
            "internalName": "SmithingRecipes2",
            "slabOrder": 1332
        }),
        new ItemEntryBase(1720, <ItemEntryModel>{
            "internalName": "SmithingRecipes3",
            "slabOrder": 1333
        }),
        new ItemEntryBase(1721, <ItemEntryModel>{
            "internalName": "SmithingRecipes4",
            "slabOrder": 1334
        }),
        new ItemEntryBase(1722, <ItemEntryModel>{
            "internalName": "SmithingRecipes5",
            "slabOrder": 1335
        }),
        new ItemEntryBase(1723, <ItemEntryModel>{
            "internalName": "SmithingRecipes6",
            "slabOrder": 1336
        }),
        new ItemEntryBase(1724, <ItemEntryModel>{
            "internalName": "SmithingRecipes7",
            "slabOrder": 1337
        }),
        new ItemEntryBase(1725, <ItemEntryModel>{
            "internalName": "TalentBook1",
            "slabOrder": 1338
        }),
        new ItemEntryBase(1726, <ItemEntryModel>{
            "internalName": "TalentBook2",
            "slabOrder": 1339
        }),
        new ItemEntryBase(1727, <ItemEntryModel>{
            "internalName": "TalentBook3",
            "slabOrder": 1340
        }),
        new ItemEntryBase(1728, <ItemEntryModel>{
            "internalName": "TalentBook4",
            "slabOrder": 1341
        }),
        new ItemEntryBase(1729, <ItemEntryModel>{
            "internalName": "TalentBook5",
            "slabOrder": 1342
        }),
        new ItemEntryBase(1730, <ItemEntryModel>{
            "internalName": "ExpSmith1",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1731, <ItemEntryModel>{
            "internalName": "PureWater",
            "slabOrder": 173
        }),
        new ItemEntryBase(1732, <ItemEntryModel>{
            "internalName": "PureWater2",
            "slabOrder": 174
        }),
        new ItemEntryBase(1733, <ItemEntryModel>{
            "internalName": "Island0",
            "slabOrder": 1170
        }),
        new ItemEntryBase(1734, <ItemEntryModel>{
            "internalName": "Island1",
            "slabOrder": 1169
        }),
        new ItemEntryBase(1735, <ItemEntryModel>{
            "internalName": "ClamPearl0",
            "slabOrder": 1178
        }),
        new ItemEntryBase(1736, <ItemEntryModel>{
            "internalName": "ClamPearl1",
            "slabOrder": 1179
        }),
        new ItemEntryBase(1737, <ItemEntryModel>{
            "internalName": "Coral1",
            "slabOrder": 1232
        }),
        new ItemEntryBase(1738, <ItemEntryModel>{
            "internalName": "Coral2",
            "slabOrder": 1233
        }),
        new ItemEntryBase(1739, <ItemEntryModel>{
            "internalName": "Coral3",
            "slabOrder": 1234
        }),
        new ItemEntryBase(1740, <ItemEntryModel>{
            "internalName": "Coral4",
            "slabOrder": 1235
        }),
        new ItemEntryBase(1741, <ItemEntryModel>{
            "internalName": "Coral5",
            "slabOrder": 1236
        }),
        new ItemEntryBase(1742, <ItemEntryModel>{
            "internalName": "Coral6",
            "slabOrder": 1237
        }),
        new ItemEntryBase(1743, <ItemEntryModel>{
            "internalName": "Coral7",
            "slabOrder": 1238
        }),
        new ItemEntryBase(1744, <ItemEntryModel>{
            "internalName": "Coral8",
            "slabOrder": 1239
        }),
        new ItemEntryBase(1745, <ItemEntryModel>{
            "internalName": "Bone0",
            "slabOrder": 1208
        }),
        new ItemEntryBase(1746, <ItemEntryModel>{
            "internalName": "Bone1",
            "slabOrder": 1209
        }),
        new ItemEntryBase(1747, <ItemEntryModel>{
            "internalName": "Bone2",
            "slabOrder": 1210
        }),
        new ItemEntryBase(1748, <ItemEntryModel>{
            "internalName": "Bone3",
            "slabOrder": 1211
        }),
        new ItemEntryBase(1749, <ItemEntryModel>{
            "internalName": "Dust0",
            "slabOrder": 1212
        }),
        new ItemEntryBase(1750, <ItemEntryModel>{
            "internalName": "Dust1",
            "slabOrder": 1213
        }),
        new ItemEntryBase(1751, <ItemEntryModel>{
            "internalName": "Dust2",
            "slabOrder": 1214
        }),
        new ItemEntryBase(1752, <ItemEntryModel>{
            "internalName": "Dust3",
            "slabOrder": 1215
        }),
        new ItemEntryBase(1753, <ItemEntryModel>{
            "internalName": "Dust4",
            "slabOrder": 1216
        }),
        new ItemEntryBase(1754, <ItemEntryModel>{
            "internalName": "WWcoin",
            "slabOrder": 1799
        }),
        new ItemEntryBase(1755, <ItemEntryModel>{
            "internalName": "ArcBallOmega",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1756, <ItemEntryModel>{
            "internalName": "Quest121",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1757, <ItemEntryModel>{
            "internalName": "Tach0",
            "slabOrder": 1217
        }),
        new ItemEntryBase(1758, <ItemEntryModel>{
            "internalName": "Tach1",
            "slabOrder": 1218
        }),
        new ItemEntryBase(1759, <ItemEntryModel>{
            "internalName": "Tach2",
            "slabOrder": 1219
        }),
        new ItemEntryBase(1760, <ItemEntryModel>{
            "internalName": "Tach3",
            "slabOrder": 1220
        }),
        new ItemEntryBase(1761, <ItemEntryModel>{
            "internalName": "Tach4",
            "slabOrder": 1221
        }),
        new ItemEntryBase(1762, <ItemEntryModel>{
            "internalName": "Tach5",
            "slabOrder": 1222
        }),
        new ItemEntryBase(1763, <ItemEntryModel>{
            "internalName": "FoodHealth1d",
            "slabOrder": 1831
        }),
        new ItemEntryBase(1764, <ItemEntryModel>{
            "internalName": "FoodHealth2d",
            "slabOrder": 1832
        }),
        new ItemEntryBase(1765, <ItemEntryModel>{
            "internalName": "FoodHealth3d",
            "slabOrder": 1833
        }),
        new ItemEntryBase(1766, <ItemEntryModel>{
            "internalName": "EquipmentWandsArc0",
            "slabOrder": 1800
        }),
        new ItemEntryBase(1767, <ItemEntryModel>{
            "internalName": "EquipmentRingsArc0",
            "slabOrder": 1801
        }),
        new ItemEntryBase(1768, <ItemEntryModel>{
            "internalName": "EquipmentBowsTempest0",
            "slabOrder": 1779
        }),
        new ItemEntryBase(1769, <ItemEntryModel>{
            "internalName": "EquipmentBowsTempest1",
            "slabOrder": 1780
        }),
        new ItemEntryBase(1770, <ItemEntryModel>{
            "internalName": "EquipmentBowsTempest2",
            "slabOrder": 1781
        }),
        new ItemEntryBase(1771, <ItemEntryModel>{
            "internalName": "EquipmentBowsTempest3",
            "slabOrder": 1782
        }),
        new ItemEntryBase(1772, <ItemEntryModel>{
            "internalName": "EquipmentBowsTempest4",
            "slabOrder": 1783
        }),
        new ItemEntryBase(1773, <ItemEntryModel>{
            "internalName": "EquipmentRingsTempest0",
            "slabOrder": 1784
        }),
        new ItemEntryBase(1774, <ItemEntryModel>{
            "internalName": "EquipmentRingsTempest1",
            "slabOrder": 1785
        }),
        new ItemEntryBase(1775, <ItemEntryModel>{
            "internalName": "EquipmentRingsTempest2",
            "slabOrder": 1786
        }),
        new ItemEntryBase(1776, <ItemEntryModel>{
            "internalName": "EquipmentRingsTempest3",
            "slabOrder": 1787
        }),
        new ItemEntryBase(1777, <ItemEntryModel>{
            "internalName": "EquipmentRingsTempest4",
            "slabOrder": 1788
        }),
        new ItemEntryBase(1778, <ItemEntryModel>{
            "internalName": "EquipmentRingsTempest5",
            "slabOrder": 1789
        }),
        new ItemEntryBase(1779, <ItemEntryModel>{
            "internalName": "EquipmentRingsTempest6",
            "slabOrder": 1790
        }),
        new ItemEntryBase(1780, <ItemEntryModel>{
            "internalName": "EquipmentRingsTempest7",
            "slabOrder": 1791
        }),
        new ItemEntryBase(1781, <ItemEntryModel>{
            "internalName": "EquipmentRingsTempest8",
            "slabOrder": 1792
        }),
        new ItemEntryBase(1782, <ItemEntryModel>{
            "internalName": "StoneTempestR0",
            "slabOrder": 1796
        }),
        new ItemEntryBase(1783, <ItemEntryModel>{
            "internalName": "StoneTempestR1",
            "slabOrder": 1797
        }),
        new ItemEntryBase(1784, <ItemEntryModel>{
            "internalName": "StoneTempestR2",
            "slabOrder": 1798
        }),
        new ItemEntryBase(1785, <ItemEntryModel>{
            "internalName": "StoneTempestB0",
            "slabOrder": 1793
        }),
        new ItemEntryBase(1786, <ItemEntryModel>{
            "internalName": "StoneTempestB1",
            "slabOrder": 1794
        }),
        new ItemEntryBase(1787, <ItemEntryModel>{
            "internalName": "StoneTempestB2",
            "slabOrder": 1795
        }),
        new ItemEntryBase(1788, <ItemEntryModel>{
            "internalName": "DungWeaponPunchA1",
            "slabOrder": 1834
        }),
        new ItemEntryBase(1789, <ItemEntryModel>{
            "internalName": "DungWeaponPunchA2",
            "slabOrder": 1835
        }),
        new ItemEntryBase(1790, <ItemEntryModel>{
            "internalName": "DungWeaponPunchA3",
            "slabOrder": 1836
        }),
        new ItemEntryBase(1791, <ItemEntryModel>{
            "internalName": "DungWeaponPunchA4",
            "slabOrder": 1837
        }),
        new ItemEntryBase(1792, <ItemEntryModel>{
            "internalName": "DungWeaponPunchA5",
            "slabOrder": 1838
        }),
        new ItemEntryBase(1793, <ItemEntryModel>{
            "internalName": "DungWeaponPunchB1",
            "slabOrder": 1839
        }),
        new ItemEntryBase(1794, <ItemEntryModel>{
            "internalName": "DungWeaponPunchB2",
            "slabOrder": 1840
        }),
        new ItemEntryBase(1795, <ItemEntryModel>{
            "internalName": "DungWeaponPunchB3",
            "slabOrder": 1841
        }),
        new ItemEntryBase(1796, <ItemEntryModel>{
            "internalName": "DungWeaponPunchB4",
            "slabOrder": 1842
        }),
        new ItemEntryBase(1797, <ItemEntryModel>{
            "internalName": "DungWeaponPunchB5",
            "slabOrder": 1843
        }),
        new ItemEntryBase(1798, <ItemEntryModel>{
            "internalName": "DungWeaponPunchC1",
            "slabOrder": 1844
        }),
        new ItemEntryBase(1799, <ItemEntryModel>{
            "internalName": "DungWeaponPunchC2",
            "slabOrder": 1845
        }),
        new ItemEntryBase(1800, <ItemEntryModel>{
            "internalName": "DungWeaponPunchC3",
            "slabOrder": 1846
        }),
        new ItemEntryBase(1801, <ItemEntryModel>{
            "internalName": "DungWeaponPunchC4",
            "slabOrder": 1847
        }),
        new ItemEntryBase(1802, <ItemEntryModel>{
            "internalName": "DungWeaponPunchC5",
            "slabOrder": 1848
        }),
        new ItemEntryBase(1803, <ItemEntryModel>{
            "internalName": "DungWeaponPunchD1",
            "slabOrder": 1849
        }),
        new ItemEntryBase(1804, <ItemEntryModel>{
            "internalName": "DungWeaponPunchD2",
            "slabOrder": 1850
        }),
        new ItemEntryBase(1805, <ItemEntryModel>{
            "internalName": "DungWeaponPunchD3",
            "slabOrder": 1851
        }),
        new ItemEntryBase(1806, <ItemEntryModel>{
            "internalName": "DungWeaponPunchD4",
            "slabOrder": 1852
        }),
        new ItemEntryBase(1807, <ItemEntryModel>{
            "internalName": "DungWeaponPunchD5",
            "slabOrder": 1853
        }),
        new ItemEntryBase(1808, <ItemEntryModel>{
            "internalName": "DungWeaponPunchE1",
            "slabOrder": 1854
        }),
        new ItemEntryBase(1809, <ItemEntryModel>{
            "internalName": "DungWeaponPunchE2",
            "slabOrder": 1855
        }),
        new ItemEntryBase(1810, <ItemEntryModel>{
            "internalName": "DungWeaponPunchE3",
            "slabOrder": 1856
        }),
        new ItemEntryBase(1811, <ItemEntryModel>{
            "internalName": "DungWeaponPunchE4",
            "slabOrder": 1857
        }),
        new ItemEntryBase(1812, <ItemEntryModel>{
            "internalName": "DungWeaponPunchE5",
            "slabOrder": 1858
        }),
        new ItemEntryBase(1813, <ItemEntryModel>{
            "internalName": "DungWeaponPunchF1",
            "slabOrder": 1859
        }),
        new ItemEntryBase(1814, <ItemEntryModel>{
            "internalName": "DungWeaponPunchF2",
            "slabOrder": 1860
        }),
        new ItemEntryBase(1815, <ItemEntryModel>{
            "internalName": "DungWeaponPunchF3",
            "slabOrder": 1861
        }),
        new ItemEntryBase(1816, <ItemEntryModel>{
            "internalName": "DungWeaponPunchF4",
            "slabOrder": 1862
        }),
        new ItemEntryBase(1817, <ItemEntryModel>{
            "internalName": "DungWeaponPunchF5",
            "slabOrder": 1863
        }),
        new ItemEntryBase(1818, <ItemEntryModel>{
            "internalName": "DungWeaponSwordA1",
            "slabOrder": 1864
        }),
        new ItemEntryBase(1819, <ItemEntryModel>{
            "internalName": "DungWeaponSwordA2",
            "slabOrder": 1865
        }),
        new ItemEntryBase(1820, <ItemEntryModel>{
            "internalName": "DungWeaponSwordA3",
            "slabOrder": 1866
        }),
        new ItemEntryBase(1821, <ItemEntryModel>{
            "internalName": "DungWeaponSwordA4",
            "slabOrder": 1867
        }),
        new ItemEntryBase(1822, <ItemEntryModel>{
            "internalName": "DungWeaponSwordA5",
            "slabOrder": 1868
        }),
        new ItemEntryBase(1823, <ItemEntryModel>{
            "internalName": "DungWeaponSwordB1",
            "slabOrder": 1869
        }),
        new ItemEntryBase(1824, <ItemEntryModel>{
            "internalName": "DungWeaponSwordB2",
            "slabOrder": 1870
        }),
        new ItemEntryBase(1825, <ItemEntryModel>{
            "internalName": "DungWeaponSwordB3",
            "slabOrder": 1871
        }),
        new ItemEntryBase(1826, <ItemEntryModel>{
            "internalName": "DungWeaponSwordB4",
            "slabOrder": 1872
        }),
        new ItemEntryBase(1827, <ItemEntryModel>{
            "internalName": "DungWeaponSwordB5",
            "slabOrder": 1873
        }),
        new ItemEntryBase(1828, <ItemEntryModel>{
            "internalName": "DungWeaponSwordC1",
            "slabOrder": 1874
        }),
        new ItemEntryBase(1829, <ItemEntryModel>{
            "internalName": "DungWeaponSwordC2",
            "slabOrder": 1875
        }),
        new ItemEntryBase(1830, <ItemEntryModel>{
            "internalName": "DungWeaponSwordC3",
            "slabOrder": 1876
        }),
        new ItemEntryBase(1831, <ItemEntryModel>{
            "internalName": "DungWeaponSwordC4",
            "slabOrder": 1877
        }),
        new ItemEntryBase(1832, <ItemEntryModel>{
            "internalName": "DungWeaponSwordC5",
            "slabOrder": 1878
        }),
        new ItemEntryBase(1833, <ItemEntryModel>{
            "internalName": "DungWeaponSwordD1",
            "slabOrder": 1879
        }),
        new ItemEntryBase(1834, <ItemEntryModel>{
            "internalName": "DungWeaponSwordD2",
            "slabOrder": 1880
        }),
        new ItemEntryBase(1835, <ItemEntryModel>{
            "internalName": "DungWeaponSwordD3",
            "slabOrder": 1881
        }),
        new ItemEntryBase(1836, <ItemEntryModel>{
            "internalName": "DungWeaponSwordD4",
            "slabOrder": 1882
        }),
        new ItemEntryBase(1837, <ItemEntryModel>{
            "internalName": "DungWeaponSwordD5",
            "slabOrder": 1883
        }),
        new ItemEntryBase(1838, <ItemEntryModel>{
            "internalName": "DungWeaponSwordE1",
            "slabOrder": 1884
        }),
        new ItemEntryBase(1839, <ItemEntryModel>{
            "internalName": "DungWeaponSwordE2",
            "slabOrder": 1885
        }),
        new ItemEntryBase(1840, <ItemEntryModel>{
            "internalName": "DungWeaponSwordE3",
            "slabOrder": 1886
        }),
        new ItemEntryBase(1841, <ItemEntryModel>{
            "internalName": "DungWeaponSwordE4",
            "slabOrder": 1887
        }),
        new ItemEntryBase(1842, <ItemEntryModel>{
            "internalName": "DungWeaponSwordE5",
            "slabOrder": 1888
        }),
        new ItemEntryBase(1843, <ItemEntryModel>{
            "internalName": "DungWeaponSwordF1",
            "slabOrder": 1889
        }),
        new ItemEntryBase(1844, <ItemEntryModel>{
            "internalName": "DungWeaponSwordF2",
            "slabOrder": 1890
        }),
        new ItemEntryBase(1845, <ItemEntryModel>{
            "internalName": "DungWeaponSwordF3",
            "slabOrder": 1891
        }),
        new ItemEntryBase(1846, <ItemEntryModel>{
            "internalName": "DungWeaponSwordF4",
            "slabOrder": 1892
        }),
        new ItemEntryBase(1847, <ItemEntryModel>{
            "internalName": "DungWeaponSwordF5",
            "slabOrder": 1893
        }),
        new ItemEntryBase(1848, <ItemEntryModel>{
            "internalName": "DungWeaponBowA1",
            "slabOrder": 1894
        }),
        new ItemEntryBase(1849, <ItemEntryModel>{
            "internalName": "DungWeaponBowA2",
            "slabOrder": 1895
        }),
        new ItemEntryBase(1850, <ItemEntryModel>{
            "internalName": "DungWeaponBowA3",
            "slabOrder": 1896
        }),
        new ItemEntryBase(1851, <ItemEntryModel>{
            "internalName": "DungWeaponBowA4",
            "slabOrder": 1897
        }),
        new ItemEntryBase(1852, <ItemEntryModel>{
            "internalName": "DungWeaponBowA5",
            "slabOrder": 1898
        }),
        new ItemEntryBase(1853, <ItemEntryModel>{
            "internalName": "DungWeaponBowB1",
            "slabOrder": 1899
        }),
        new ItemEntryBase(1854, <ItemEntryModel>{
            "internalName": "DungWeaponBowB2",
            "slabOrder": 1900
        }),
        new ItemEntryBase(1855, <ItemEntryModel>{
            "internalName": "DungWeaponBowB3",
            "slabOrder": 1901
        }),
        new ItemEntryBase(1856, <ItemEntryModel>{
            "internalName": "DungWeaponBowB4",
            "slabOrder": 1902
        }),
        new ItemEntryBase(1857, <ItemEntryModel>{
            "internalName": "DungWeaponBowB5",
            "slabOrder": 1903
        }),
        new ItemEntryBase(1858, <ItemEntryModel>{
            "internalName": "DungWeaponBowC1",
            "slabOrder": 1904
        }),
        new ItemEntryBase(1859, <ItemEntryModel>{
            "internalName": "DungWeaponBowC2",
            "slabOrder": 1905
        }),
        new ItemEntryBase(1860, <ItemEntryModel>{
            "internalName": "DungWeaponBowC3",
            "slabOrder": 1906
        }),
        new ItemEntryBase(1861, <ItemEntryModel>{
            "internalName": "DungWeaponBowC4",
            "slabOrder": 1907
        }),
        new ItemEntryBase(1862, <ItemEntryModel>{
            "internalName": "DungWeaponBowC5",
            "slabOrder": 1908
        }),
        new ItemEntryBase(1863, <ItemEntryModel>{
            "internalName": "DungWeaponBowD1",
            "slabOrder": 1909
        }),
        new ItemEntryBase(1864, <ItemEntryModel>{
            "internalName": "DungWeaponBowD2",
            "slabOrder": 1910
        }),
        new ItemEntryBase(1865, <ItemEntryModel>{
            "internalName": "DungWeaponBowD3",
            "slabOrder": 1911
        }),
        new ItemEntryBase(1866, <ItemEntryModel>{
            "internalName": "DungWeaponBowD4",
            "slabOrder": 1912
        }),
        new ItemEntryBase(1867, <ItemEntryModel>{
            "internalName": "DungWeaponBowD5",
            "slabOrder": 1913
        }),
        new ItemEntryBase(1868, <ItemEntryModel>{
            "internalName": "DungWeaponBowE1",
            "slabOrder": 1914
        }),
        new ItemEntryBase(1869, <ItemEntryModel>{
            "internalName": "DungWeaponBowE2",
            "slabOrder": 1915
        }),
        new ItemEntryBase(1870, <ItemEntryModel>{
            "internalName": "DungWeaponBowE3",
            "slabOrder": 1916
        }),
        new ItemEntryBase(1871, <ItemEntryModel>{
            "internalName": "DungWeaponBowE4",
            "slabOrder": 1917
        }),
        new ItemEntryBase(1872, <ItemEntryModel>{
            "internalName": "DungWeaponBowE5",
            "slabOrder": 1918
        }),
        new ItemEntryBase(1873, <ItemEntryModel>{
            "internalName": "DungWeaponBowF1",
            "slabOrder": 1919
        }),
        new ItemEntryBase(1874, <ItemEntryModel>{
            "internalName": "DungWeaponBowF2",
            "slabOrder": 1920
        }),
        new ItemEntryBase(1875, <ItemEntryModel>{
            "internalName": "DungWeaponBowF3",
            "slabOrder": 1921
        }),
        new ItemEntryBase(1876, <ItemEntryModel>{
            "internalName": "DungWeaponBowF4",
            "slabOrder": 1922
        }),
        new ItemEntryBase(1877, <ItemEntryModel>{
            "internalName": "DungWeaponBowF5",
            "slabOrder": 1923
        }),
        new ItemEntryBase(1878, <ItemEntryModel>{
            "internalName": "DungWeaponWandA1",
            "slabOrder": 1924
        }),
        new ItemEntryBase(1879, <ItemEntryModel>{
            "internalName": "DungWeaponWandA2",
            "slabOrder": 1925
        }),
        new ItemEntryBase(1880, <ItemEntryModel>{
            "internalName": "DungWeaponWandA3",
            "slabOrder": 1926
        }),
        new ItemEntryBase(1881, <ItemEntryModel>{
            "internalName": "DungWeaponWandA4",
            "slabOrder": 1927
        }),
        new ItemEntryBase(1882, <ItemEntryModel>{
            "internalName": "DungWeaponWandA5",
            "slabOrder": 1928
        }),
        new ItemEntryBase(1883, <ItemEntryModel>{
            "internalName": "DungWeaponWandB1",
            "slabOrder": 1929
        }),
        new ItemEntryBase(1884, <ItemEntryModel>{
            "internalName": "DungWeaponWandB2",
            "slabOrder": 1930
        }),
        new ItemEntryBase(1885, <ItemEntryModel>{
            "internalName": "DungWeaponWandB3",
            "slabOrder": 1931
        }),
        new ItemEntryBase(1886, <ItemEntryModel>{
            "internalName": "DungWeaponWandB4",
            "slabOrder": 1932
        }),
        new ItemEntryBase(1887, <ItemEntryModel>{
            "internalName": "DungWeaponWandB5",
            "slabOrder": 1933
        }),
        new ItemEntryBase(1888, <ItemEntryModel>{
            "internalName": "DungWeaponWandC1",
            "slabOrder": 1934
        }),
        new ItemEntryBase(1889, <ItemEntryModel>{
            "internalName": "DungWeaponWandC2",
            "slabOrder": 1935
        }),
        new ItemEntryBase(1890, <ItemEntryModel>{
            "internalName": "DungWeaponWandC3",
            "slabOrder": 1936
        }),
        new ItemEntryBase(1891, <ItemEntryModel>{
            "internalName": "DungWeaponWandC4",
            "slabOrder": 1937
        }),
        new ItemEntryBase(1892, <ItemEntryModel>{
            "internalName": "DungWeaponWandC5",
            "slabOrder": 1938
        }),
        new ItemEntryBase(1893, <ItemEntryModel>{
            "internalName": "DungWeaponWandD1",
            "slabOrder": 1939
        }),
        new ItemEntryBase(1894, <ItemEntryModel>{
            "internalName": "DungWeaponWandD2",
            "slabOrder": 1940
        }),
        new ItemEntryBase(1895, <ItemEntryModel>{
            "internalName": "DungWeaponWandD3",
            "slabOrder": 1941
        }),
        new ItemEntryBase(1896, <ItemEntryModel>{
            "internalName": "DungWeaponWandD4",
            "slabOrder": 1942
        }),
        new ItemEntryBase(1897, <ItemEntryModel>{
            "internalName": "DungWeaponWandD5",
            "slabOrder": 1943
        }),
        new ItemEntryBase(1898, <ItemEntryModel>{
            "internalName": "DungWeaponWandE1",
            "slabOrder": 1944
        }),
        new ItemEntryBase(1899, <ItemEntryModel>{
            "internalName": "DungWeaponWandE2",
            "slabOrder": 1945
        }),
        new ItemEntryBase(1900, <ItemEntryModel>{
            "internalName": "DungWeaponWandE3",
            "slabOrder": 1946
        }),
        new ItemEntryBase(1901, <ItemEntryModel>{
            "internalName": "DungWeaponWandE4",
            "slabOrder": 1947
        }),
        new ItemEntryBase(1902, <ItemEntryModel>{
            "internalName": "DungWeaponWandE5",
            "slabOrder": 1948
        }),
        new ItemEntryBase(1903, <ItemEntryModel>{
            "internalName": "DungWeaponWandF1",
            "slabOrder": 1949
        }),
        new ItemEntryBase(1904, <ItemEntryModel>{
            "internalName": "DungWeaponWandF2",
            "slabOrder": 1950
        }),
        new ItemEntryBase(1905, <ItemEntryModel>{
            "internalName": "DungWeaponWandF3",
            "slabOrder": 1951
        }),
        new ItemEntryBase(1906, <ItemEntryModel>{
            "internalName": "DungWeaponWandF4",
            "slabOrder": 1952
        }),
        new ItemEntryBase(1907, <ItemEntryModel>{
            "internalName": "DungWeaponWandF5",
            "slabOrder": 1953
        }),
        new ItemEntryBase(1908, <ItemEntryModel>{
            "internalName": "DungWeaponSword1",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1909, <ItemEntryModel>{
            "internalName": "DungWeaponWand1",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1910, <ItemEntryModel>{
            "internalName": "DungWeaponBow1",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1911, <ItemEntryModel>{
            "internalName": "DungEquipmentHats0",
            "slabOrder": 1954
        }),
        new ItemEntryBase(1912, <ItemEntryModel>{
            "internalName": "DungEquipmentHats1",
            "slabOrder": 1955
        }),
        new ItemEntryBase(1913, <ItemEntryModel>{
            "internalName": "DungEquipmentHats2",
            "slabOrder": 1956
        }),
        new ItemEntryBase(1914, <ItemEntryModel>{
            "internalName": "DungEquipmentHats3",
            "slabOrder": 1957
        }),
        new ItemEntryBase(1915, <ItemEntryModel>{
            "internalName": "DungEquipmentHats4",
            "slabOrder": 1958
        }),
        new ItemEntryBase(1916, <ItemEntryModel>{
            "internalName": "DungEquipmentShirt0",
            "slabOrder": 1959
        }),
        new ItemEntryBase(1917, <ItemEntryModel>{
            "internalName": "DungEquipmentShirt1",
            "slabOrder": 1960
        }),
        new ItemEntryBase(1918, <ItemEntryModel>{
            "internalName": "DungEquipmentShirt2",
            "slabOrder": 1961
        }),
        new ItemEntryBase(1919, <ItemEntryModel>{
            "internalName": "DungEquipmentShirt3",
            "slabOrder": 1962
        }),
        new ItemEntryBase(1920, <ItemEntryModel>{
            "internalName": "DungEquipmentShirt4",
            "slabOrder": 1963
        }),
        new ItemEntryBase(1921, <ItemEntryModel>{
            "internalName": "DungEquipmentPants0",
            "slabOrder": 1964
        }),
        new ItemEntryBase(1922, <ItemEntryModel>{
            "internalName": "DungEquipmentPants1",
            "slabOrder": 1965
        }),
        new ItemEntryBase(1923, <ItemEntryModel>{
            "internalName": "DungEquipmentPants2",
            "slabOrder": 1966
        }),
        new ItemEntryBase(1924, <ItemEntryModel>{
            "internalName": "DungEquipmentPants3",
            "slabOrder": 1967
        }),
        new ItemEntryBase(1925, <ItemEntryModel>{
            "internalName": "DungEquipmentPants4",
            "slabOrder": 1968
        }),
        new ItemEntryBase(1926, <ItemEntryModel>{
            "internalName": "DungEquipmentShoes0",
            "slabOrder": 1969
        }),
        new ItemEntryBase(1927, <ItemEntryModel>{
            "internalName": "DungEquipmentShoes1",
            "slabOrder": 1970
        }),
        new ItemEntryBase(1928, <ItemEntryModel>{
            "internalName": "DungEquipmentShoes2",
            "slabOrder": 1971
        }),
        new ItemEntryBase(1929, <ItemEntryModel>{
            "internalName": "DungEquipmentShoes3",
            "slabOrder": 1972
        }),
        new ItemEntryBase(1930, <ItemEntryModel>{
            "internalName": "DungEquipmentShoes4",
            "slabOrder": 1973
        }),
        new ItemEntryBase(1931, <ItemEntryModel>{
            "internalName": "DungEquipmentPendant0",
            "slabOrder": 1974
        }),
        new ItemEntryBase(1932, <ItemEntryModel>{
            "internalName": "DungEquipmentPendant1",
            "slabOrder": 1975
        }),
        new ItemEntryBase(1933, <ItemEntryModel>{
            "internalName": "DungEquipmentPendant2",
            "slabOrder": 1976
        }),
        new ItemEntryBase(1934, <ItemEntryModel>{
            "internalName": "DungEquipmentPendant3",
            "slabOrder": 1977
        }),
        new ItemEntryBase(1935, <ItemEntryModel>{
            "internalName": "DungEquipmentPendant4",
            "slabOrder": 1978
        }),
        new ItemEntryBase(1936, <ItemEntryModel>{
            "internalName": "DungEquipmentRings0",
            "slabOrder": 1979
        }),
        new ItemEntryBase(1937, <ItemEntryModel>{
            "internalName": "DungEquipmentRings1",
            "slabOrder": 1980
        }),
        new ItemEntryBase(1938, <ItemEntryModel>{
            "internalName": "DungEquipmentRings2",
            "slabOrder": 1981
        }),
        new ItemEntryBase(1939, <ItemEntryModel>{
            "internalName": "DungEquipmentRings3",
            "slabOrder": 1982
        }),
        new ItemEntryBase(1940, <ItemEntryModel>{
            "internalName": "DungEquipmentRings4",
            "slabOrder": 1983
        }),
        new ItemEntryBase(1941, <ItemEntryModel>{
            "internalName": "GemQ1",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1942, <ItemEntryModel>{
            "internalName": "GemQ2",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1943, <ItemEntryModel>{
            "internalName": "GemQ3",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1944, <ItemEntryModel>{
            "internalName": "GemQ4",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1945, <ItemEntryModel>{
            "internalName": "GemQ5",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1946, <ItemEntryModel>{
            "internalName": "GemQ6",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1947, <ItemEntryModel>{
            "internalName": "GemQ7",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1948, <ItemEntryModel>{
            "internalName": "GemQ8",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1949, <ItemEntryModel>{
            "internalName": "GemQ9",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1950, <ItemEntryModel>{
            "internalName": "GemQ10",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1951, <ItemEntryModel>{
            "internalName": "GemQ11",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1952, <ItemEntryModel>{
            "internalName": "GemQ12",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1953, <ItemEntryModel>{
            "internalName": "GemQ13",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1954, <ItemEntryModel>{
            "internalName": "GemQ14",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1955, <ItemEntryModel>{
            "internalName": "GemQ15",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1956, <ItemEntryModel>{
            "internalName": "GemQ16",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1957, <ItemEntryModel>{
            "internalName": "GemQ17",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1958, <ItemEntryModel>{
            "internalName": "GemP1",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1959, <ItemEntryModel>{
            "internalName": "GemP36",
            "slabOrder": 1045
        }),
        new ItemEntryBase(1960, <ItemEntryModel>{
            "internalName": "GemP37",
            "slabOrder": 1044
        }),
        new ItemEntryBase(1961, <ItemEntryModel>{
            "internalName": "Quest112",
            "slabOrder": 1046
        }),
        new ItemEntryBase(1962, <ItemEntryModel>{
            "internalName": "GemP9",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1963, <ItemEntryModel>{
            "internalName": "GemP10",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1964, <ItemEntryModel>{
            "internalName": "GemP11",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1965, <ItemEntryModel>{
            "internalName": "GemP12",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1966, <ItemEntryModel>{
            "internalName": "GemP13",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1967, <ItemEntryModel>{
            "internalName": "GemP14",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1968, <ItemEntryModel>{
            "internalName": "GemP15",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1969, <ItemEntryModel>{
            "internalName": "GemP16",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1970, <ItemEntryModel>{
            "internalName": "GemP19",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1971, <ItemEntryModel>{
            "internalName": "GemP20",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1972, <ItemEntryModel>{
            "internalName": "GemP21",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1973, <ItemEntryModel>{
            "internalName": "GemP22",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1974, <ItemEntryModel>{
            "internalName": "GemP23",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1975, <ItemEntryModel>{
            "internalName": "GemP24",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1976, <ItemEntryModel>{
            "internalName": "GemP25",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1977, <ItemEntryModel>{
            "internalName": "GemP30",
            "slabOrder": 1047
        }),
        new ItemEntryBase(1978, <ItemEntryModel>{
            "internalName": "HoleGshape0",
            "slabOrder": 1016
        }),
        new ItemEntryBase(1979, <ItemEntryModel>{
            "internalName": "HoleGshape1",
            "slabOrder": 1017
        }),
        new ItemEntryBase(1980, <ItemEntryModel>{
            "internalName": "HoleGshape2",
            "slabOrder": 1018
        }),
        new ItemEntryBase(1981, <ItemEntryModel>{
            "internalName": "HoleGshape3",
            "slabOrder": 1019
        }),
        new ItemEntryBase(1982, <ItemEntryModel>{
            "internalName": "HoleGshape4",
            "slabOrder": 1020
        }),
        new ItemEntryBase(1983, <ItemEntryModel>{
            "internalName": "HoleGshape5",
            "slabOrder": 1021
        }),
        new ItemEntryBase(1984, <ItemEntryModel>{
            "internalName": "HoleGshape6",
            "slabOrder": 1022
        }),
        new ItemEntryBase(1985, <ItemEntryModel>{
            "internalName": "HoleGshape7",
            "slabOrder": 1023
        }),
        new ItemEntryBase(1986, <ItemEntryModel>{
            "internalName": "HoleGshape8",
            "slabOrder": 1024
        }),
        new ItemEntryBase(1987, <ItemEntryModel>{
            "internalName": "HoleGshape9",
            "slabOrder": 1025
        }),
        new ItemEntryBase(1988, <ItemEntryModel>{
            "internalName": "HoleGshape10",
            "slabOrder": 1026
        }),
        new ItemEntryBase(1989, <ItemEntryModel>{
            "internalName": "HoleGshape11",
            "slabOrder": 1027
        }),
        new ItemEntryBase(1990, <ItemEntryModel>{
            "internalName": "Trophy1",
            "slabOrder": 730
        }),
        new ItemEntryBase(1991, <ItemEntryModel>{
            "internalName": "Trophy2",
            "slabOrder": 731
        }),
        new ItemEntryBase(1992, <ItemEntryModel>{
            "internalName": "Trophy3",
            "slabOrder": 732
        }),
        new ItemEntryBase(1993, <ItemEntryModel>{
            "internalName": "Trophy4",
            "slabOrder": undefined
        }),
        new ItemEntryBase(1994, <ItemEntryModel>{
            "internalName": "Trophy5",
            "slabOrder": 733
        }),
        new ItemEntryBase(1995, <ItemEntryModel>{
            "internalName": "Trophy6",
            "slabOrder": 734
        }),
        new ItemEntryBase(1996, <ItemEntryModel>{
            "internalName": "Trophy7",
            "slabOrder": 735
        }),
        new ItemEntryBase(1997, <ItemEntryModel>{
            "internalName": "Trophy8",
            "slabOrder": 736
        }),
        new ItemEntryBase(1998, <ItemEntryModel>{
            "internalName": "Trophy9",
            "slabOrder": 737
        }),
        new ItemEntryBase(1999, <ItemEntryModel>{
            "internalName": "Trophy10",
            "slabOrder": 738
        }),
        new ItemEntryBase(2000, <ItemEntryModel>{
            "internalName": "Trophy11",
            "slabOrder": 739
        }),
        new ItemEntryBase(2001, <ItemEntryModel>{
            "internalName": "Trophy12",
            "slabOrder": 740
        }),
        new ItemEntryBase(2002, <ItemEntryModel>{
            "internalName": "Trophy13",
            "slabOrder": 741
        }),
        new ItemEntryBase(2003, <ItemEntryModel>{
            "internalName": "Trophy14",
            "slabOrder": 742
        }),
        new ItemEntryBase(2004, <ItemEntryModel>{
            "internalName": "Trophy15",
            "slabOrder": 743
        }),
        new ItemEntryBase(2005, <ItemEntryModel>{
            "internalName": "Trophy16",
            "slabOrder": 744
        }),
        new ItemEntryBase(2006, <ItemEntryModel>{
            "internalName": "Trophy17",
            "slabOrder": 745
        }),
        new ItemEntryBase(2007, <ItemEntryModel>{
            "internalName": "Trophy18",
            "slabOrder": 746
        }),
        new ItemEntryBase(2008, <ItemEntryModel>{
            "internalName": "Trophy19",
            "slabOrder": 747
        }),
        new ItemEntryBase(2009, <ItemEntryModel>{
            "internalName": "Trophy20",
            "slabOrder": 748
        }),
        new ItemEntryBase(2010, <ItemEntryModel>{
            "internalName": "Trophy21",
            "slabOrder": 749
        }),
        new ItemEntryBase(2011, <ItemEntryModel>{
            "internalName": "Trophy22",
            "slabOrder": 750
        }),
        new ItemEntryBase(2012, <ItemEntryModel>{
            "internalName": "Trophy23",
            "slabOrder": 751
        }),
        new ItemEntryBase(2013, <ItemEntryModel>{
            "internalName": "Trophy24",
            "slabOrder": 752
        }),
        new ItemEntryBase(2014, <ItemEntryModel>{
            "internalName": "Trophy25",
            "slabOrder": 753
        }),
        new ItemEntryBase(2015, <ItemEntryModel>{
            "internalName": "TrophyReplica0",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2016, <ItemEntryModel>{
            "internalName": "TrophyReplica1",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2017, <ItemEntryModel>{
            "internalName": "TrophyReplica2",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2018, <ItemEntryModel>{
            "internalName": "TrophyReplica3",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2019, <ItemEntryModel>{
            "internalName": "TrophyReplica4",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2020, <ItemEntryModel>{
            "internalName": "TrophyReplica5",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2021, <ItemEntryModel>{
            "internalName": "TrophyReplica6",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2022, <ItemEntryModel>{
            "internalName": "TrophyReplica7",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2023, <ItemEntryModel>{
            "internalName": "TrophyReplica8",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2024, <ItemEntryModel>{
            "internalName": "TrophyReplica9",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2025, <ItemEntryModel>{
            "internalName": "TrophyReplica10",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2026, <ItemEntryModel>{
            "internalName": "TrophyReplica11",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2027, <ItemEntryModel>{
            "internalName": "TrophyReplica12",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2028, <ItemEntryModel>{
            "internalName": "TrophyReplica13",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2029, <ItemEntryModel>{
            "internalName": "TrophyReplica14",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2030, <ItemEntryModel>{
            "internalName": "TrophyReplica15",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2031, <ItemEntryModel>{
            "internalName": "TrophyReplica16",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2032, <ItemEntryModel>{
            "internalName": "TrophyReplica17",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2033, <ItemEntryModel>{
            "internalName": "TrophyReplica18",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2034, <ItemEntryModel>{
            "internalName": "TrophyReplica19",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2035, <ItemEntryModel>{
            "internalName": "TrophyReplica20",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2036, <ItemEntryModel>{
            "internalName": "TrophyReplica21",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2037, <ItemEntryModel>{
            "internalName": "TrophyReplica22",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2038, <ItemEntryModel>{
            "internalName": "TrophyReplica23",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2039, <ItemEntryModel>{
            "internalName": "TrophyReplica24",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2040, <ItemEntryModel>{
            "internalName": "TrophyReplica25",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2041, <ItemEntryModel>{
            "internalName": "EquipmentNametag1",
            "slabOrder": 754
        }),
        new ItemEntryBase(2042, <ItemEntryModel>{
            "internalName": "EquipmentNametag2",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2043, <ItemEntryModel>{
            "internalName": "EquipmentNametag3",
            "slabOrder": 755
        }),
        new ItemEntryBase(2044, <ItemEntryModel>{
            "internalName": "EquipmentNametag4",
            "slabOrder": 756
        }),
        new ItemEntryBase(2045, <ItemEntryModel>{
            "internalName": "EquipmentNametag5",
            "slabOrder": 757
        }),
        new ItemEntryBase(2046, <ItemEntryModel>{
            "internalName": "EquipmentNametag6b",
            "slabOrder": 758
        }),
        new ItemEntryBase(2047, <ItemEntryModel>{
            "internalName": "EquipmentNametag7",
            "slabOrder": 759
        }),
        new ItemEntryBase(2048, <ItemEntryModel>{
            "internalName": "EquipmentNametag8",
            "slabOrder": 760
        }),
        new ItemEntryBase(2049, <ItemEntryModel>{
            "internalName": "EquipmentNametag9",
            "slabOrder": 761
        }),
        new ItemEntryBase(2050, <ItemEntryModel>{
            "internalName": "EquipmentNametag10",
            "slabOrder": 762
        }),
        new ItemEntryBase(2051, <ItemEntryModel>{
            "internalName": "EquipmentNametag11",
            "slabOrder": 763
        }),
        new ItemEntryBase(2052, <ItemEntryModel>{
            "internalName": "EquipmentNametag12",
            "slabOrder": 764
        }),
        new ItemEntryBase(2053, <ItemEntryModel>{
            "internalName": "EquipmentNametag13",
            "slabOrder": 765
        }),
        new ItemEntryBase(2054, <ItemEntryModel>{
            "internalName": "EquipmentNametag14",
            "slabOrder": 766
        }),
        new ItemEntryBase(2055, <ItemEntryModel>{
            "internalName": "EquipmentNametag15",
            "slabOrder": 767
        }),
        new ItemEntryBase(2056, <ItemEntryModel>{
            "internalName": "EquipmentNametag16",
            "slabOrder": 768
        }),
        new ItemEntryBase(2057, <ItemEntryModel>{
            "internalName": "EquipmentNametag17",
            "slabOrder": 769
        }),
        new ItemEntryBase(2058, <ItemEntryModel>{
            "internalName": "EquipmentNametag18",
            "slabOrder": 770
        }),
        new ItemEntryBase(2059, <ItemEntryModel>{
            "internalName": "EquipmentNametag19",
            "slabOrder": 771
        }),
        new ItemEntryBase(2060, <ItemEntryModel>{
            "internalName": "EquipmentNametag20",
            "slabOrder": 772
        }),
        new ItemEntryBase(2061, <ItemEntryModel>{
            "internalName": "EquipmentNametag21",
            "slabOrder": 773
        }),
        new ItemEntryBase(2062, <ItemEntryModel>{
            "internalName": "EquipmentNametag22",
            "slabOrder": 774
        }),
        new ItemEntryBase(2063, <ItemEntryModel>{
            "internalName": "EquipmentNametag23",
            "slabOrder": 775
        }),
        new ItemEntryBase(2064, <ItemEntryModel>{
            "internalName": "EquipmentNametag24",
            "slabOrder": 776
        }),
        new ItemEntryBase(2065, <ItemEntryModel>{
            "internalName": "EquipmentNametag25",
            "slabOrder": 777
        }),
        new ItemEntryBase(2066, <ItemEntryModel>{
            "internalName": "EquipmentNametag26",
            "slabOrder": 778
        }),
        new ItemEntryBase(2067, <ItemEntryModel>{
            "internalName": "EquipmentNametag27",
            "slabOrder": 779
        }),
        new ItemEntryBase(2068, <ItemEntryModel>{
            "internalName": "EquipmentNametag28",
            "slabOrder": 780
        }),
        new ItemEntryBase(2069, <ItemEntryModel>{
            "internalName": "EquipmentNametag29",
            "slabOrder": 781
        }),
        new ItemEntryBase(2070, <ItemEntryModel>{
            "internalName": "EquipmentNametag30",
            "slabOrder": 782
        }),
        new ItemEntryBase(2071, <ItemEntryModel>{
            "internalName": "EquipmentNametag31",
            "slabOrder": 783
        }),
        new ItemEntryBase(2072, <ItemEntryModel>{
            "internalName": "EquipmentNametag32",
            "slabOrder": 784
        }),
        new ItemEntryBase(2073, <ItemEntryModel>{
            "internalName": "EquipmentNametag33",
            "slabOrder": 785
        }),
        new ItemEntryBase(2074, <ItemEntryModel>{
            "internalName": "EquipmentNametag34",
            "slabOrder": 786
        }),
        new ItemEntryBase(2075, <ItemEntryModel>{
            "internalName": "EquipmentNametag35",
            "slabOrder": 787
        }),
        new ItemEntryBase(2076, <ItemEntryModel>{
            "internalName": "EquipmentNametag36",
            "slabOrder": 788
        }),
        new ItemEntryBase(2077, <ItemEntryModel>{
            "internalName": "EquipmentNametag37",
            "slabOrder": 789
        }),
        new ItemEntryBase(2078, <ItemEntryModel>{
            "internalName": "EquipmentNametag41",
            "slabOrder": 790
        }),
        new ItemEntryBase(2079, <ItemEntryModel>{
            "internalName": "EquipmentNametag42",
            "slabOrder": 791
        }),
        new ItemEntryBase(2080, <ItemEntryModel>{
            "internalName": "EquipmentNametag44",
            "slabOrder": 792
        }),
        new ItemEntryBase(2081, <ItemEntryModel>{
            "internalName": "EquipmentNametag45",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2082, <ItemEntryModel>{
            "internalName": "EquipmentNametag46",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2083, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica0",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2084, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica1",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2085, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica2",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2086, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica3",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2087, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica4",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2088, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica5",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2089, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica6",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2090, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica7",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2091, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica8",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2092, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica9",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2093, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica10",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2094, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica11",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2095, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica12",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2096, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica13",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2097, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica14",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2098, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica15",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2099, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica16",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2100, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica17",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2101, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica18",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2102, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica19",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2103, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica20",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2104, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica21",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2105, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica22",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2106, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica23",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2107, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica24",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2108, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica25",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2109, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica26",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2110, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica27",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2111, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica28",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2112, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica29",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2113, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica30",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2114, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica31",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2115, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica32",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2116, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica33",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2117, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica34",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2118, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica35",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2119, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica36",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2120, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica37",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2121, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica38",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2122, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica39",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2123, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica40",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2124, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica41",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2125, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica42",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2126, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica43",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2127, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica44",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2128, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica45",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2129, <ItemEntryModel>{
            "internalName": "EquipmentNametagReplica46",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2130, <ItemEntryModel>{
            "internalName": "EquipmentHats31",
            "slabOrder": 410
        }),
        new ItemEntryBase(2131, <ItemEntryModel>{
            "internalName": "EquipmentHats32",
            "slabOrder": 404
        }),
        new ItemEntryBase(2132, <ItemEntryModel>{
            "internalName": "EquipmentHats33",
            "slabOrder": 391
        }),
        new ItemEntryBase(2133, <ItemEntryModel>{
            "internalName": "EquipmentHats34",
            "slabOrder": 407
        }),
        new ItemEntryBase(2134, <ItemEntryModel>{
            "internalName": "EquipmentHats35",
            "slabOrder": 385
        }),
        new ItemEntryBase(2135, <ItemEntryModel>{
            "internalName": "EquipmentHats36",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2136, <ItemEntryModel>{
            "internalName": "EquipmentHats40",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2137, <ItemEntryModel>{
            "internalName": "EquipmentHats37",
            "slabOrder": 405
        }),
        new ItemEntryBase(2138, <ItemEntryModel>{
            "internalName": "EquipmentHats38",
            "slabOrder": 386
        }),
        new ItemEntryBase(2139, <ItemEntryModel>{
            "internalName": "EquipmentHats46",
            "slabOrder": 389
        }),
        new ItemEntryBase(2140, <ItemEntryModel>{
            "internalName": "EquipmentHats47",
            "slabOrder": 387
        }),
        new ItemEntryBase(2141, <ItemEntryModel>{
            "internalName": "EquipmentHats48",
            "slabOrder": 388
        }),
        new ItemEntryBase(2142, <ItemEntryModel>{
            "internalName": "EquipmentHats49",
            "slabOrder": 392
        }),
        new ItemEntryBase(2143, <ItemEntryModel>{
            "internalName": "EquipmentHats50",
            "slabOrder": 393
        }),
        new ItemEntryBase(2144, <ItemEntryModel>{
            "internalName": "EquipmentHats43",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2145, <ItemEntryModel>{
            "internalName": "EquipmentHats45",
            "slabOrder": 402
        }),
        new ItemEntryBase(2146, <ItemEntryModel>{
            "internalName": "EquipmentHats57",
            "slabOrder": 401
        }),
        new ItemEntryBase(2147, <ItemEntryModel>{
            "internalName": "EquipmentHats62",
            "slabOrder": 403
        }),
        new ItemEntryBase(2148, <ItemEntryModel>{
            "internalName": "EquipmentHats65",
            "slabOrder": 380
        }),
        new ItemEntryBase(2149, <ItemEntryModel>{
            "internalName": "EquipmentHats69",
            "slabOrder": 374
        }),
        new ItemEntryBase(2150, <ItemEntryModel>{
            "internalName": "EquipmentHats80",
            "slabOrder": 381
        }),
        new ItemEntryBase(2151, <ItemEntryModel>{
            "internalName": "EquipmentHats109",
            "slabOrder": 408
        }),
        new ItemEntryBase(2152, <ItemEntryModel>{
            "internalName": "EquipmentHats81",
            "slabOrder": 382
        }),
        new ItemEntryBase(2153, <ItemEntryModel>{
            "internalName": "EquipmentHats82",
            "slabOrder": 383
        }),
        new ItemEntryBase(2154, <ItemEntryModel>{
            "internalName": "EquipmentHats85",
            "slabOrder": 369
        }),
        new ItemEntryBase(2155, <ItemEntryModel>{
            "internalName": "EquipmentHats86",
            "slabOrder": 370
        }),
        new ItemEntryBase(2156, <ItemEntryModel>{
            "internalName": "EquipmentHats87",
            "slabOrder": 371
        }),
        new ItemEntryBase(2157, <ItemEntryModel>{
            "internalName": "EquipmentHats88",
            "slabOrder": 372
        }),
        new ItemEntryBase(2158, <ItemEntryModel>{
            "internalName": "EquipmentHats89",
            "slabOrder": 406
        }),
        new ItemEntryBase(2159, <ItemEntryModel>{
            "internalName": "EquipmentHats90",
            "slabOrder": 435
        }),
        new ItemEntryBase(2160, <ItemEntryModel>{
            "internalName": "EquipmentHats91",
            "slabOrder": 436
        }),
        new ItemEntryBase(2161, <ItemEntryModel>{
            "internalName": "EquipmentHats92",
            "slabOrder": 437
        }),
        new ItemEntryBase(2162, <ItemEntryModel>{
            "internalName": "EquipmentHats93",
            "slabOrder": 438
        }),
        new ItemEntryBase(2163, <ItemEntryModel>{
            "internalName": "EquipmentHats94",
            "slabOrder": 439
        }),
        new ItemEntryBase(2164, <ItemEntryModel>{
            "internalName": "EquipmentHats95",
            "slabOrder": 440
        }),
        new ItemEntryBase(2165, <ItemEntryModel>{
            "internalName": "EquipmentHats96",
            "slabOrder": 441
        }),
        new ItemEntryBase(2166, <ItemEntryModel>{
            "internalName": "EquipmentHats97",
            "slabOrder": 442
        }),
        new ItemEntryBase(2167, <ItemEntryModel>{
            "internalName": "EquipmentHats98",
            "slabOrder": 443
        }),
        new ItemEntryBase(2168, <ItemEntryModel>{
            "internalName": "EquipmentHats99",
            "slabOrder": 444
        }),
        new ItemEntryBase(2169, <ItemEntryModel>{
            "internalName": "EquipmentHats100",
            "slabOrder": 445
        }),
        new ItemEntryBase(2170, <ItemEntryModel>{
            "internalName": "EquipmentHats101",
            "slabOrder": 446
        }),
        new ItemEntryBase(2171, <ItemEntryModel>{
            "internalName": "EquipmentHats102",
            "slabOrder": 447
        }),
        new ItemEntryBase(2172, <ItemEntryModel>{
            "internalName": "EquipmentHats103",
            "slabOrder": 448
        }),
        new ItemEntryBase(2173, <ItemEntryModel>{
            "internalName": "EquipmentHats104",
            "slabOrder": 449
        }),
        new ItemEntryBase(2174, <ItemEntryModel>{
            "internalName": "EquipmentHats110",
            "slabOrder": 394
        }),
        new ItemEntryBase(2175, <ItemEntryModel>{
            "internalName": "EquipmentHats112",
            "slabOrder": 427
        }),
        new ItemEntryBase(2176, <ItemEntryModel>{
            "internalName": "EquipmentHats113",
            "slabOrder": 395
        }),
        new ItemEntryBase(2177, <ItemEntryModel>{
            "internalName": "EquipmentHats114",
            "slabOrder": 398
        }),
        new ItemEntryBase(2178, <ItemEntryModel>{
            "internalName": "EquipmentHats115",
            "slabOrder": 399
        }),
        new ItemEntryBase(2179, <ItemEntryModel>{
            "internalName": "EquipmentHats116",
            "slabOrder": 390
        }),
        new ItemEntryBase(2180, <ItemEntryModel>{
            "internalName": "EquipmentHats117",
            "slabOrder": 396
        }),
        new ItemEntryBase(2181, <ItemEntryModel>{
            "internalName": "EquipmentHats118",
            "slabOrder": 428
        }),
        new ItemEntryBase(2182, <ItemEntryModel>{
            "internalName": "EquipmentHats120",
            "slabOrder": 400
        }),
        new ItemEntryBase(2183, <ItemEntryModel>{
            "internalName": "EquipmentHats121",
            "slabOrder": 376
        }),
        new ItemEntryBase(2184, <ItemEntryModel>{
            "internalName": "EquipmentHats122",
            "slabOrder": 429
        }),
        new ItemEntryBase(2185, <ItemEntryModel>{
            "internalName": "EquipmentHats124",
            "slabOrder": 412
        }),
        new ItemEntryBase(2186, <ItemEntryModel>{
            "internalName": "EquipmentHats125",
            "slabOrder": 413
        }),
        new ItemEntryBase(2187, <ItemEntryModel>{
            "internalName": "EquipmentHats126",
            "slabOrder": 414
        }),
        new ItemEntryBase(2188, <ItemEntryModel>{
            "internalName": "EquipmentHats127",
            "slabOrder": 430
        }),
        new ItemEntryBase(2189, <ItemEntryModel>{
            "internalName": "EquipmentHats128",
            "slabOrder": 416
        }),
        new ItemEntryBase(2190, <ItemEntryModel>{
            "internalName": "EquipmentHats129",
            "slabOrder": 415
        }),
        new ItemEntryBase(2191, <ItemEntryModel>{
            "internalName": "EquipmentHats130",
            "slabOrder": 417
        }),
        new ItemEntryBase(2192, <ItemEntryModel>{
            "internalName": "EquipmentHats131",
            "slabOrder": 418
        }),
        new ItemEntryBase(2193, <ItemEntryModel>{
            "internalName": "EquipmentHats132",
            "slabOrder": 431
        }),
        new ItemEntryBase(2194, <ItemEntryModel>{
            "internalName": "EquipmentHats133",
            "slabOrder": 419
        }),
        new ItemEntryBase(2195, <ItemEntryModel>{
            "internalName": "EquipmentHats134",
            "slabOrder": 420
        }),
        new ItemEntryBase(2196, <ItemEntryModel>{
            "internalName": "EquipmentHats135",
            "slabOrder": 421
        }),
        new ItemEntryBase(2197, <ItemEntryModel>{
            "internalName": "EquipmentHats139",
            "slabOrder": 422
        }),
        new ItemEntryBase(2198, <ItemEntryModel>{
            "internalName": "EquipmentHats140",
            "slabOrder": 432
        }),
        new ItemEntryBase(2199, <ItemEntryModel>{
            "internalName": "EquipmentHats141",
            "slabOrder": 423
        }),
        new ItemEntryBase(2200, <ItemEntryModel>{
            "internalName": "EquipmentHats145",
            "slabOrder": 424
        }),
        new ItemEntryBase(2201, <ItemEntryModel>{
            "internalName": "EquipmentHats146",
            "slabOrder": 425
        }),
        new ItemEntryBase(2202, <ItemEntryModel>{
            "internalName": "EquipmentHats147",
            "slabOrder": 433
        }),
        new ItemEntryBase(2203, <ItemEntryModel>{
            "internalName": "EquipmentHats152",
            "slabOrder": 434
        }),
        new ItemEntryBase(2204, <ItemEntryModel>{
            "internalName": "EquipmentHats153",
            "slabOrder": 426
        }),
        new ItemEntryBase(2205, <ItemEntryModel>{
            "internalName": "EquipmentHats136",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2206, <ItemEntryModel>{
            "internalName": "EquipmentHats137",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2207, <ItemEntryModel>{
            "internalName": "EquipmentHats138",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2208, <ItemEntryModel>{
            "internalName": "EquipmentHats142",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2209, <ItemEntryModel>{
            "internalName": "EquipmentHats143",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2210, <ItemEntryModel>{
            "internalName": "EquipmentHats144",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2211, <ItemEntryModel>{
            "internalName": "EquipmentHats148",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2212, <ItemEntryModel>{
            "internalName": "EquipmentHats149",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2213, <ItemEntryModel>{
            "internalName": "EquipmentHats150",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2214, <ItemEntryModel>{
            "internalName": "EquipmentHats154",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2215, <ItemEntryModel>{
            "internalName": "EquipmentHats155",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2216, <ItemEntryModel>{
            "internalName": "EquipmentHats156",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2217, <ItemEntryModel>{
            "internalName": "RGenh",
            "slabOrder": 1230
        }),
        new ItemEntryBase(2218, <ItemEntryModel>{
            "internalName": "RGenhB",
            "slabOrder": 1231
        }),
        new ItemEntryBase(2219, <ItemEntryModel>{
            "internalName": "RGshard0",
            "slabOrder": 1224
        }),
        new ItemEntryBase(2220, <ItemEntryModel>{
            "internalName": "RGshard1",
            "slabOrder": 1225
        }),
        new ItemEntryBase(2221, <ItemEntryModel>{
            "internalName": "RGshard2",
            "slabOrder": 1226
        }),
        new ItemEntryBase(2222, <ItemEntryModel>{
            "internalName": "RGshard3",
            "slabOrder": 1227
        }),
        new ItemEntryBase(2223, <ItemEntryModel>{
            "internalName": "RGshard4",
            "slabOrder": 1228
        }),
        new ItemEntryBase(2224, <ItemEntryModel>{
            "internalName": "RGshard5",
            "slabOrder": 1229
        }),
        new ItemEntryBase(2225, <ItemEntryModel>{
            "internalName": "RGshard6",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2226, <ItemEntryModel>{
            "internalName": "RGshard7",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2227, <ItemEntryModel>{
            "internalName": "CardsA0",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2228, <ItemEntryModel>{
            "internalName": "CardsA1",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2229, <ItemEntryModel>{
            "internalName": "CardsA2",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2230, <ItemEntryModel>{
            "internalName": "CardsA3",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2231, <ItemEntryModel>{
            "internalName": "CardsA4",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2232, <ItemEntryModel>{
            "internalName": "CardsA5",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2233, <ItemEntryModel>{
            "internalName": "CardsA6",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2234, <ItemEntryModel>{
            "internalName": "CardsA7",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2235, <ItemEntryModel>{
            "internalName": "CardsA8",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2236, <ItemEntryModel>{
            "internalName": "CardsA9",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2237, <ItemEntryModel>{
            "internalName": "CardsA10",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2238, <ItemEntryModel>{
            "internalName": "CardsA11",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2239, <ItemEntryModel>{
            "internalName": "CardsA12",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2240, <ItemEntryModel>{
            "internalName": "CardsA13",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2241, <ItemEntryModel>{
            "internalName": "CardsA14",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2242, <ItemEntryModel>{
            "internalName": "CardsA15",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2243, <ItemEntryModel>{
            "internalName": "CardsA16",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2244, <ItemEntryModel>{
            "internalName": "CardsB1",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2245, <ItemEntryModel>{
            "internalName": "CardsB2",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2246, <ItemEntryModel>{
            "internalName": "CardsB3",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2247, <ItemEntryModel>{
            "internalName": "CardsB4",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2248, <ItemEntryModel>{
            "internalName": "CardsB5",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2249, <ItemEntryModel>{
            "internalName": "CardsB6",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2250, <ItemEntryModel>{
            "internalName": "CardsB7",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2251, <ItemEntryModel>{
            "internalName": "CardsB8",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2252, <ItemEntryModel>{
            "internalName": "CardsB9",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2253, <ItemEntryModel>{
            "internalName": "CardsB10",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2254, <ItemEntryModel>{
            "internalName": "CardsB11",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2255, <ItemEntryModel>{
            "internalName": "CardsB12",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2256, <ItemEntryModel>{
            "internalName": "CardsB13",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2257, <ItemEntryModel>{
            "internalName": "CardsB14",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2258, <ItemEntryModel>{
            "internalName": "CardsC1",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2259, <ItemEntryModel>{
            "internalName": "CardsC2",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2260, <ItemEntryModel>{
            "internalName": "CardsC3",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2261, <ItemEntryModel>{
            "internalName": "CardsC4",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2262, <ItemEntryModel>{
            "internalName": "CardsC5",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2263, <ItemEntryModel>{
            "internalName": "CardsC6",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2264, <ItemEntryModel>{
            "internalName": "CardsC7",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2265, <ItemEntryModel>{
            "internalName": "CardsC8",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2266, <ItemEntryModel>{
            "internalName": "CardsC9",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2267, <ItemEntryModel>{
            "internalName": "CardsC10",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2268, <ItemEntryModel>{
            "internalName": "CardsC11",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2269, <ItemEntryModel>{
            "internalName": "CardsC12",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2270, <ItemEntryModel>{
            "internalName": "CardsC13",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2271, <ItemEntryModel>{
            "internalName": "CardsC14",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2272, <ItemEntryModel>{
            "internalName": "CardsC15",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2273, <ItemEntryModel>{
            "internalName": "CardsC16",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2274, <ItemEntryModel>{
            "internalName": "CardsD1",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2275, <ItemEntryModel>{
            "internalName": "CardsD2",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2276, <ItemEntryModel>{
            "internalName": "CardsD3",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2277, <ItemEntryModel>{
            "internalName": "CardsD4",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2278, <ItemEntryModel>{
            "internalName": "CardsD5",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2279, <ItemEntryModel>{
            "internalName": "CardsD6",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2280, <ItemEntryModel>{
            "internalName": "CardsD7",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2281, <ItemEntryModel>{
            "internalName": "CardsD8",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2282, <ItemEntryModel>{
            "internalName": "CardsD9",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2283, <ItemEntryModel>{
            "internalName": "CardsD10",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2284, <ItemEntryModel>{
            "internalName": "CardsD11",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2285, <ItemEntryModel>{
            "internalName": "CardsD12",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2286, <ItemEntryModel>{
            "internalName": "CardsD13",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2287, <ItemEntryModel>{
            "internalName": "CardsD16",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2288, <ItemEntryModel>{
            "internalName": "CardsD17",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2289, <ItemEntryModel>{
            "internalName": "CardsD18",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2290, <ItemEntryModel>{
            "internalName": "CardsD19",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2291, <ItemEntryModel>{
            "internalName": "CardsD20",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2292, <ItemEntryModel>{
            "internalName": "CardsD21",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2293, <ItemEntryModel>{
            "internalName": "CardsE0",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2294, <ItemEntryModel>{
            "internalName": "CardsE1",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2295, <ItemEntryModel>{
            "internalName": "CardsE2",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2296, <ItemEntryModel>{
            "internalName": "CardsE3",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2297, <ItemEntryModel>{
            "internalName": "CardsE4",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2298, <ItemEntryModel>{
            "internalName": "CardsE5",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2299, <ItemEntryModel>{
            "internalName": "CardsE6",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2300, <ItemEntryModel>{
            "internalName": "CardsE7",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2301, <ItemEntryModel>{
            "internalName": "CardsE8",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2302, <ItemEntryModel>{
            "internalName": "CardsE9",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2303, <ItemEntryModel>{
            "internalName": "CardsE10",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2304, <ItemEntryModel>{
            "internalName": "CardsE11",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2305, <ItemEntryModel>{
            "internalName": "CardsE12",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2306, <ItemEntryModel>{
            "internalName": "CardsE13",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2307, <ItemEntryModel>{
            "internalName": "CardsE14",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2308, <ItemEntryModel>{
            "internalName": "CardsE15",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2309, <ItemEntryModel>{
            "internalName": "CardsF1",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2310, <ItemEntryModel>{
            "internalName": "CardsF2",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2311, <ItemEntryModel>{
            "internalName": "CardsF3",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2312, <ItemEntryModel>{
            "internalName": "CardsF4",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2313, <ItemEntryModel>{
            "internalName": "CardsF5",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2314, <ItemEntryModel>{
            "internalName": "CardsF6",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2315, <ItemEntryModel>{
            "internalName": "CardsF7",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2316, <ItemEntryModel>{
            "internalName": "CardsF8",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2317, <ItemEntryModel>{
            "internalName": "CardsF9",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2318, <ItemEntryModel>{
            "internalName": "CardsF10",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2319, <ItemEntryModel>{
            "internalName": "CardsF11",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2320, <ItemEntryModel>{
            "internalName": "CardsF12",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2321, <ItemEntryModel>{
            "internalName": "CardsF13",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2322, <ItemEntryModel>{
            "internalName": "CardsF14",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2323, <ItemEntryModel>{
            "internalName": "CardsF15",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2324, <ItemEntryModel>{
            "internalName": "CardsF16",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2325, <ItemEntryModel>{
            "internalName": "CardsF17",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2326, <ItemEntryModel>{
            "internalName": "CardsF18",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2327, <ItemEntryModel>{
            "internalName": "CardsF19",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2328, <ItemEntryModel>{
            "internalName": "CardsF20",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2329, <ItemEntryModel>{
            "internalName": "CardsF21",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2330, <ItemEntryModel>{
            "internalName": "CardsF22",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2331, <ItemEntryModel>{
            "internalName": "CardsF23",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2332, <ItemEntryModel>{
            "internalName": "CardsF24",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2333, <ItemEntryModel>{
            "internalName": "CardsF25",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2334, <ItemEntryModel>{
            "internalName": "CardsF26",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2335, <ItemEntryModel>{
            "internalName": "CardsF27",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2336, <ItemEntryModel>{
            "internalName": "CardsF28",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2337, <ItemEntryModel>{
            "internalName": "CardsF29",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2338, <ItemEntryModel>{
            "internalName": "CardsF30",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2339, <ItemEntryModel>{
            "internalName": "CardsF31",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2340, <ItemEntryModel>{
            "internalName": "CardsF32",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2341, <ItemEntryModel>{
            "internalName": "CardsF33",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2342, <ItemEntryModel>{
            "internalName": "CardsF34",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2343, <ItemEntryModel>{
            "internalName": "CardsF35",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2344, <ItemEntryModel>{
            "internalName": "CardsF36",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2345, <ItemEntryModel>{
            "internalName": "CardsF37",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2346, <ItemEntryModel>{
            "internalName": "CardsF38",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2347, <ItemEntryModel>{
            "internalName": "CardsF39",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2348, <ItemEntryModel>{
            "internalName": "CardsF40",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2349, <ItemEntryModel>{
            "internalName": "CardsF41",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2350, <ItemEntryModel>{
            "internalName": "CardsF42",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2351, <ItemEntryModel>{
            "internalName": "CardsF43",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2352, <ItemEntryModel>{
            "internalName": "CardsF44",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2353, <ItemEntryModel>{
            "internalName": "CardsF45",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2354, <ItemEntryModel>{
            "internalName": "CardsF46",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2355, <ItemEntryModel>{
            "internalName": "CardsF47",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2356, <ItemEntryModel>{
            "internalName": "CardsF48",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2357, <ItemEntryModel>{
            "internalName": "CardsF49",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2358, <ItemEntryModel>{
            "internalName": "CardsF50",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2359, <ItemEntryModel>{
            "internalName": "CardsF51",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2360, <ItemEntryModel>{
            "internalName": "CardsG1",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2361, <ItemEntryModel>{
            "internalName": "CardsG2",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2362, <ItemEntryModel>{
            "internalName": "CardsG3",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2363, <ItemEntryModel>{
            "internalName": "CardsG4",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2364, <ItemEntryModel>{
            "internalName": "CardsG5",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2365, <ItemEntryModel>{
            "internalName": "CardsG6",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2366, <ItemEntryModel>{
            "internalName": "CardsG7",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2367, <ItemEntryModel>{
            "internalName": "CardsG8",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2368, <ItemEntryModel>{
            "internalName": "CardsG9",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2369, <ItemEntryModel>{
            "internalName": "CardsG10",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2370, <ItemEntryModel>{
            "internalName": "CardsG11",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2371, <ItemEntryModel>{
            "internalName": "CardsG12",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2372, <ItemEntryModel>{
            "internalName": "CardsG13",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2373, <ItemEntryModel>{
            "internalName": "CardsG14",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2374, <ItemEntryModel>{
            "internalName": "CardsH1",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2375, <ItemEntryModel>{
            "internalName": "CardsH2",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2376, <ItemEntryModel>{
            "internalName": "CardsH3",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2377, <ItemEntryModel>{
            "internalName": "CardsH4",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2378, <ItemEntryModel>{
            "internalName": "CardsH5",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2379, <ItemEntryModel>{
            "internalName": "CardsH6",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2380, <ItemEntryModel>{
            "internalName": "CardsH7",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2381, <ItemEntryModel>{
            "internalName": "CardsH8",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2382, <ItemEntryModel>{
            "internalName": "CardsH9",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2383, <ItemEntryModel>{
            "internalName": "CardsH10",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2384, <ItemEntryModel>{
            "internalName": "CardsH11",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2385, <ItemEntryModel>{
            "internalName": "CardsH12",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2386, <ItemEntryModel>{
            "internalName": "CardsH13",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2387, <ItemEntryModel>{
            "internalName": "CardsH14",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2388, <ItemEntryModel>{
            "internalName": "CardsH15",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2389, <ItemEntryModel>{
            "internalName": "CardsH16",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2390, <ItemEntryModel>{
            "internalName": "CardsH17",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2391, <ItemEntryModel>{
            "internalName": "CardsI1",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2392, <ItemEntryModel>{
            "internalName": "CardsI2",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2393, <ItemEntryModel>{
            "internalName": "CardsI3",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2394, <ItemEntryModel>{
            "internalName": "CardsI4",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2395, <ItemEntryModel>{
            "internalName": "CardsI5",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2396, <ItemEntryModel>{
            "internalName": "CardsI6",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2397, <ItemEntryModel>{
            "internalName": "CardsI7",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2398, <ItemEntryModel>{
            "internalName": "CardsI8",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2399, <ItemEntryModel>{
            "internalName": "CardsI9",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2400, <ItemEntryModel>{
            "internalName": "CardsI10",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2401, <ItemEntryModel>{
            "internalName": "CardsI11",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2402, <ItemEntryModel>{
            "internalName": "CardsI12",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2403, <ItemEntryModel>{
            "internalName": "CardsI13",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2404, <ItemEntryModel>{
            "internalName": "CardsI14",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2405, <ItemEntryModel>{
            "internalName": "CardsI15",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2406, <ItemEntryModel>{
            "internalName": "CardsJ1",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2407, <ItemEntryModel>{
            "internalName": "CardsJ2",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2408, <ItemEntryModel>{
            "internalName": "CardsJ3",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2409, <ItemEntryModel>{
            "internalName": "CardsJ4",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2410, <ItemEntryModel>{
            "internalName": "CardsJ5",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2411, <ItemEntryModel>{
            "internalName": "CardsJ6",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2412, <ItemEntryModel>{
            "internalName": "CardsJ7",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2413, <ItemEntryModel>{
            "internalName": "CardsJ8",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2414, <ItemEntryModel>{
            "internalName": "CardsJ9",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2415, <ItemEntryModel>{
            "internalName": "CardsJ10",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2416, <ItemEntryModel>{
            "internalName": "CardsJ11",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2417, <ItemEntryModel>{
            "internalName": "CardsJ12",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2418, <ItemEntryModel>{
            "internalName": "CardsJ13",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2419, <ItemEntryModel>{
            "internalName": "CardsJ14",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2420, <ItemEntryModel>{
            "internalName": "CardsJ15",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2421, <ItemEntryModel>{
            "internalName": "CardsJ16",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2422, <ItemEntryModel>{
            "internalName": "CardsJ17",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2423, <ItemEntryModel>{
            "internalName": "CardsJ18",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2424, <ItemEntryModel>{
            "internalName": "CardsJ19",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2425, <ItemEntryModel>{
            "internalName": "CardsJ20",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2426, <ItemEntryModel>{
            "internalName": "CardsJ21",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2427, <ItemEntryModel>{
            "internalName": "CardsJ22",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2428, <ItemEntryModel>{
            "internalName": "CardsJ23",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2429, <ItemEntryModel>{
            "internalName": "CardsJ24",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2430, <ItemEntryModel>{
            "internalName": "CardsJ99",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2431, <ItemEntryModel>{
            "internalName": "CardsK1",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2432, <ItemEntryModel>{
            "internalName": "CardsK2",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2433, <ItemEntryModel>{
            "internalName": "CardsK3",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2434, <ItemEntryModel>{
            "internalName": "CardsK4",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2435, <ItemEntryModel>{
            "internalName": "CardsK5",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2436, <ItemEntryModel>{
            "internalName": "CardsK6",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2437, <ItemEntryModel>{
            "internalName": "CardsK7",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2438, <ItemEntryModel>{
            "internalName": "CardsK8",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2439, <ItemEntryModel>{
            "internalName": "CardsK9",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2440, <ItemEntryModel>{
            "internalName": "CardsK10",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2441, <ItemEntryModel>{
            "internalName": "CardsK11",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2442, <ItemEntryModel>{
            "internalName": "CardsK12",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2443, <ItemEntryModel>{
            "internalName": "CardsK13",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2444, <ItemEntryModel>{
            "internalName": "CardsK14",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2445, <ItemEntryModel>{
            "internalName": "CardsX0",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2446, <ItemEntryModel>{
            "internalName": "CardsX1",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2447, <ItemEntryModel>{
            "internalName": "CardsX2",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2448, <ItemEntryModel>{
            "internalName": "CardsX3",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2449, <ItemEntryModel>{
            "internalName": "CardsX4",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2450, <ItemEntryModel>{
            "internalName": "CardsX5",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2451, <ItemEntryModel>{
            "internalName": "CardsX21",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2452, <ItemEntryModel>{
            "internalName": "CardsX22",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2453, <ItemEntryModel>{
            "internalName": "CardsX6",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2454, <ItemEntryModel>{
            "internalName": "CardsX7",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2455, <ItemEntryModel>{
            "internalName": "CardsX8",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2456, <ItemEntryModel>{
            "internalName": "CardsX9",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2457, <ItemEntryModel>{
            "internalName": "CardsX10",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2458, <ItemEntryModel>{
            "internalName": "CardsX11",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2459, <ItemEntryModel>{
            "internalName": "CardsX12",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2460, <ItemEntryModel>{
            "internalName": "CardsX13",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2461, <ItemEntryModel>{
            "internalName": "CardsX14",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2462, <ItemEntryModel>{
            "internalName": "CardsX15",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2463, <ItemEntryModel>{
            "internalName": "CardsX16",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2464, <ItemEntryModel>{
            "internalName": "CardsX17",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2465, <ItemEntryModel>{
            "internalName": "CardsX18",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2466, <ItemEntryModel>{
            "internalName": "CardsX19",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2467, <ItemEntryModel>{
            "internalName": "CardsX20",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2468, <ItemEntryModel>{
            "internalName": "CardsY0",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2469, <ItemEntryModel>{
            "internalName": "CardsY1",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2470, <ItemEntryModel>{
            "internalName": "CardsY2",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2471, <ItemEntryModel>{
            "internalName": "CardsY3",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2472, <ItemEntryModel>{
            "internalName": "CardsY4",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2473, <ItemEntryModel>{
            "internalName": "CardsY5",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2474, <ItemEntryModel>{
            "internalName": "CardsY6",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2475, <ItemEntryModel>{
            "internalName": "CardsY7",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2476, <ItemEntryModel>{
            "internalName": "CardsY8",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2477, <ItemEntryModel>{
            "internalName": "CardsY9",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2478, <ItemEntryModel>{
            "internalName": "CardsY10",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2479, <ItemEntryModel>{
            "internalName": "CardsY11",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2480, <ItemEntryModel>{
            "internalName": "CardsY12",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2481, <ItemEntryModel>{
            "internalName": "CardsY13",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2482, <ItemEntryModel>{
            "internalName": "CardsY14",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2483, <ItemEntryModel>{
            "internalName": "CardsY15",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2484, <ItemEntryModel>{
            "internalName": "CardsY16",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2485, <ItemEntryModel>{
            "internalName": "CardsY17",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2486, <ItemEntryModel>{
            "internalName": "CardsY18",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2487, <ItemEntryModel>{
            "internalName": "CardsY19",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2488, <ItemEntryModel>{
            "internalName": "CardsY20",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2489, <ItemEntryModel>{
            "internalName": "CardsY21",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2490, <ItemEntryModel>{
            "internalName": "CardsY22",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2491, <ItemEntryModel>{
            "internalName": "CardsY23",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2492, <ItemEntryModel>{
            "internalName": "CardsY24",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2493, <ItemEntryModel>{
            "internalName": "CardsY25",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2494, <ItemEntryModel>{
            "internalName": "CardsY26",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2495, <ItemEntryModel>{
            "internalName": "CardsZ0",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2496, <ItemEntryModel>{
            "internalName": "CardsZ1",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2497, <ItemEntryModel>{
            "internalName": "CardsZ2",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2498, <ItemEntryModel>{
            "internalName": "CardsZ3",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2499, <ItemEntryModel>{
            "internalName": "CardsZ4",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2500, <ItemEntryModel>{
            "internalName": "CardsZ5",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2501, <ItemEntryModel>{
            "internalName": "CardsZ6",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2502, <ItemEntryModel>{
            "internalName": "CardsZ7",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2503, <ItemEntryModel>{
            "internalName": "CardsZ8",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2504, <ItemEntryModel>{
            "internalName": "CardsZ9",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2505, <ItemEntryModel>{
            "internalName": "CardsZ10",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2506, <ItemEntryModel>{
            "internalName": "CardsZ11",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2507, <ItemEntryModel>{
            "internalName": "CardsZ12",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2508, <ItemEntryModel>{
            "internalName": "CardsZ13",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2509, <ItemEntryModel>{
            "internalName": "CardsZ14",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2510, <ItemEntryModel>{
            "internalName": "CardsZ15",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2511, <ItemEntryModel>{
            "internalName": "CardsZ16",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2512, <ItemEntryModel>{
            "internalName": "CardsZ17",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2513, <ItemEntryModel>{
            "internalName": "CardsZ18",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2514, <ItemEntryModel>{
            "internalName": "CardsZ19",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2515, <ItemEntryModel>{
            "internalName": "CardsZ20",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2516, <ItemEntryModel>{
            "internalName": "CardsZ21",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2517, <ItemEntryModel>{
            "internalName": "CardsZ22",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2518, <ItemEntryModel>{
            "internalName": "CardsZ23",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2519, <ItemEntryModel>{
            "internalName": "CardsZ24",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2520, <ItemEntryModel>{
            "internalName": "CardsZ25",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2521, <ItemEntryModel>{
            "internalName": "CardsZ26",
            "slabOrder": undefined
        }),
        new ItemEntryBase(2522, <ItemEntryModel>{
            "internalName": "CardsZ27",
            "slabOrder": undefined
        })    
]
}
