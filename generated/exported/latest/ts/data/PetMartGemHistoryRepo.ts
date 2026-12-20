import { MultiplierFromEnum } from '../enum/multiplierFromEnum';
import { PetMartGemDayModel } from '../model/petMartGemDayModel';

export class PetMartGemDayBase { constructor(public index: number, public data: PetMartGemDayModel) { } }



export const initPetMartGemHistoryRepo = () => {
    return [    
        new PetMartGemDayBase(0, <PetMartGemDayModel>{
            "shopDay": 1,
            "date": "2026-02-18",
            "gems": 21,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(1, <PetMartGemDayModel>{
            "shopDay": 2,
            "date": "2026-02-19",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(2, <PetMartGemDayModel>{
            "shopDay": 3,
            "date": "2026-02-20",
            "gems": 11,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(3, <PetMartGemDayModel>{
            "shopDay": 4,
            "date": "2026-02-21",
            "gems": 29,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(4, <PetMartGemDayModel>{
            "shopDay": 5,
            "date": "2026-02-22",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(5, <PetMartGemDayModel>{
            "shopDay": 6,
            "date": "2026-02-23",
            "gems": 10,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(6, <PetMartGemDayModel>{
            "shopDay": 7,
            "date": "2026-02-24",
            "gems": 17,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(7, <PetMartGemDayModel>{
            "shopDay": 8,
            "date": "2026-02-25",
            "gems": 17,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(8, <PetMartGemDayModel>{
            "shopDay": 9,
            "date": "2026-02-26",
            "gems": 56,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(9, <PetMartGemDayModel>{
            "shopDay": 10,
            "date": "2026-02-27",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(10, <PetMartGemDayModel>{
            "shopDay": 11,
            "date": "2026-02-28",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(11, <PetMartGemDayModel>{
            "shopDay": 12,
            "date": "2026-03-01",
            "gems": 12,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(12, <PetMartGemDayModel>{
            "shopDay": 13,
            "date": "2026-03-02",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(13, <PetMartGemDayModel>{
            "shopDay": 14,
            "date": "2026-03-03",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(14, <PetMartGemDayModel>{
            "shopDay": 15,
            "date": "2026-03-04",
            "gems": 12,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(15, <PetMartGemDayModel>{
            "shopDay": 16,
            "date": "2026-03-05",
            "gems": 43,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(16, <PetMartGemDayModel>{
            "shopDay": 17,
            "date": "2026-03-06",
            "gems": 106,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(17, <PetMartGemDayModel>{
            "shopDay": 18,
            "date": "2026-03-07",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(18, <PetMartGemDayModel>{
            "shopDay": 19,
            "date": "2026-03-08",
            "gems": 22,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(19, <PetMartGemDayModel>{
            "shopDay": 20,
            "date": "2026-03-09",
            "gems": 12,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(20, <PetMartGemDayModel>{
            "shopDay": 21,
            "date": "2026-03-10",
            "gems": 12,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(21, <PetMartGemDayModel>{
            "shopDay": 22,
            "date": "2026-03-11",
            "gems": 41,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(22, <PetMartGemDayModel>{
            "shopDay": 23,
            "date": "2026-03-12",
            "gems": 10,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(23, <PetMartGemDayModel>{
            "shopDay": 24,
            "date": "2026-03-13",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(24, <PetMartGemDayModel>{
            "shopDay": 25,
            "date": "2026-03-14",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(25, <PetMartGemDayModel>{
            "shopDay": 26,
            "date": "2026-03-15",
            "gems": 12,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(26, <PetMartGemDayModel>{
            "shopDay": 27,
            "date": "2026-03-16",
            "gems": 19,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(27, <PetMartGemDayModel>{
            "shopDay": 28,
            "date": "2026-03-17",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(28, <PetMartGemDayModel>{
            "shopDay": 29,
            "date": "2026-03-18",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(29, <PetMartGemDayModel>{
            "shopDay": 30,
            "date": "2026-03-19",
            "gems": 45,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(30, <PetMartGemDayModel>{
            "shopDay": 31,
            "date": "2026-03-20",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(31, <PetMartGemDayModel>{
            "shopDay": 32,
            "date": "2026-03-21",
            "gems": 16,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(32, <PetMartGemDayModel>{
            "shopDay": 33,
            "date": "2026-03-22",
            "gems": 12,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(33, <PetMartGemDayModel>{
            "shopDay": 34,
            "date": "2026-03-23",
            "gems": 115,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(34, <PetMartGemDayModel>{
            "shopDay": 35,
            "date": "2026-03-24",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(35, <PetMartGemDayModel>{
            "shopDay": 36,
            "date": "2026-03-25",
            "gems": 89,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(36, <PetMartGemDayModel>{
            "shopDay": 37,
            "date": "2026-03-26",
            "gems": 11,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(37, <PetMartGemDayModel>{
            "shopDay": 38,
            "date": "2026-03-27",
            "gems": 10,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(38, <PetMartGemDayModel>{
            "shopDay": 39,
            "date": "2026-03-28",
            "gems": 11,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(39, <PetMartGemDayModel>{
            "shopDay": 40,
            "date": "2026-03-29",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(40, <PetMartGemDayModel>{
            "shopDay": 41,
            "date": "2026-03-30",
            "gems": 12,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(41, <PetMartGemDayModel>{
            "shopDay": 42,
            "date": "2026-03-31",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(42, <PetMartGemDayModel>{
            "shopDay": 43,
            "date": "2026-04-01",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(43, <PetMartGemDayModel>{
            "shopDay": 44,
            "date": "2026-04-02",
            "gems": 16,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(44, <PetMartGemDayModel>{
            "shopDay": 45,
            "date": "2026-04-03",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(45, <PetMartGemDayModel>{
            "shopDay": 46,
            "date": "2026-04-04",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(46, <PetMartGemDayModel>{
            "shopDay": 47,
            "date": "2026-04-05",
            "gems": 79,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(47, <PetMartGemDayModel>{
            "shopDay": 48,
            "date": "2026-04-06",
            "gems": 16,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(48, <PetMartGemDayModel>{
            "shopDay": 49,
            "date": "2026-04-07",
            "gems": 63,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(49, <PetMartGemDayModel>{
            "shopDay": 50,
            "date": "2026-04-08",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(50, <PetMartGemDayModel>{
            "shopDay": 51,
            "date": "2026-04-09",
            "gems": 33,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(51, <PetMartGemDayModel>{
            "shopDay": 52,
            "date": "2026-04-10",
            "gems": 12,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(52, <PetMartGemDayModel>{
            "shopDay": 53,
            "date": "2026-04-11",
            "gems": 16,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(53, <PetMartGemDayModel>{
            "shopDay": 54,
            "date": "2026-04-12",
            "gems": 12,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(54, <PetMartGemDayModel>{
            "shopDay": 55,
            "date": "2026-04-13",
            "gems": 17,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(55, <PetMartGemDayModel>{
            "shopDay": 56,
            "date": "2026-04-14",
            "gems": 10,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(56, <PetMartGemDayModel>{
            "shopDay": 57,
            "date": "2026-04-15",
            "gems": 19,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(57, <PetMartGemDayModel>{
            "shopDay": 58,
            "date": "2026-04-16",
            "gems": 16,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(58, <PetMartGemDayModel>{
            "shopDay": 59,
            "date": "2026-04-17",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(59, <PetMartGemDayModel>{
            "shopDay": 60,
            "date": "2026-04-18",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(60, <PetMartGemDayModel>{
            "shopDay": 61,
            "date": "2026-04-19",
            "gems": 11,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(61, <PetMartGemDayModel>{
            "shopDay": 62,
            "date": "2026-04-20",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(62, <PetMartGemDayModel>{
            "shopDay": 63,
            "date": "2026-04-21",
            "gems": 11,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(63, <PetMartGemDayModel>{
            "shopDay": 64,
            "date": "2026-04-22",
            "gems": 17,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(64, <PetMartGemDayModel>{
            "shopDay": 65,
            "date": "2026-04-23",
            "gems": 12,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(65, <PetMartGemDayModel>{
            "shopDay": 66,
            "date": "2026-04-24",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(66, <PetMartGemDayModel>{
            "shopDay": 67,
            "date": "2026-04-25",
            "gems": 17,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(67, <PetMartGemDayModel>{
            "shopDay": 68,
            "date": "2026-04-26",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(68, <PetMartGemDayModel>{
            "shopDay": 69,
            "date": "2026-04-27",
            "gems": 17,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(69, <PetMartGemDayModel>{
            "shopDay": 70,
            "date": "2026-04-28",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(70, <PetMartGemDayModel>{
            "shopDay": 71,
            "date": "2026-04-29",
            "gems": 11,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(71, <PetMartGemDayModel>{
            "shopDay": 72,
            "date": "2026-04-30",
            "gems": 111,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(72, <PetMartGemDayModel>{
            "shopDay": 73,
            "date": "2026-05-01",
            "gems": 11,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(73, <PetMartGemDayModel>{
            "shopDay": 74,
            "date": "2026-05-02",
            "gems": 16,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(74, <PetMartGemDayModel>{
            "shopDay": 75,
            "date": "2026-05-03",
            "gems": 62,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(75, <PetMartGemDayModel>{
            "shopDay": 76,
            "date": "2026-05-04",
            "gems": 12,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(76, <PetMartGemDayModel>{
            "shopDay": 77,
            "date": "2026-05-05",
            "gems": 11,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(77, <PetMartGemDayModel>{
            "shopDay": 78,
            "date": "2026-05-06",
            "gems": 16,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(78, <PetMartGemDayModel>{
            "shopDay": 79,
            "date": "2026-05-07",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(79, <PetMartGemDayModel>{
            "shopDay": 80,
            "date": "2026-05-08",
            "gems": 12,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(80, <PetMartGemDayModel>{
            "shopDay": 81,
            "date": "2026-05-09",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(81, <PetMartGemDayModel>{
            "shopDay": 82,
            "date": "2026-05-10",
            "gems": 130,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(82, <PetMartGemDayModel>{
            "shopDay": 83,
            "date": "2026-05-11",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(83, <PetMartGemDayModel>{
            "shopDay": 84,
            "date": "2026-05-12",
            "gems": 20,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(84, <PetMartGemDayModel>{
            "shopDay": 85,
            "date": "2026-05-13",
            "gems": 16,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(85, <PetMartGemDayModel>{
            "shopDay": 86,
            "date": "2026-05-14",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(86, <PetMartGemDayModel>{
            "shopDay": 87,
            "date": "2026-05-15",
            "gems": 50,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(87, <PetMartGemDayModel>{
            "shopDay": 88,
            "date": "2026-05-16",
            "gems": 140,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(88, <PetMartGemDayModel>{
            "shopDay": 89,
            "date": "2026-05-17",
            "gems": 12,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(89, <PetMartGemDayModel>{
            "shopDay": 90,
            "date": "2026-05-18",
            "gems": 85,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(90, <PetMartGemDayModel>{
            "shopDay": 91,
            "date": "2026-05-19",
            "gems": 19,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(91, <PetMartGemDayModel>{
            "shopDay": 92,
            "date": "2026-05-20",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(92, <PetMartGemDayModel>{
            "shopDay": 93,
            "date": "2026-05-21",
            "gems": 104,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(93, <PetMartGemDayModel>{
            "shopDay": 94,
            "date": "2026-05-22",
            "gems": 11,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(94, <PetMartGemDayModel>{
            "shopDay": 95,
            "date": "2026-05-23",
            "gems": 11,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(95, <PetMartGemDayModel>{
            "shopDay": 96,
            "date": "2026-05-24",
            "gems": 16,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(96, <PetMartGemDayModel>{
            "shopDay": 97,
            "date": "2026-05-25",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(97, <PetMartGemDayModel>{
            "shopDay": 98,
            "date": "2026-05-26",
            "gems": 19,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(98, <PetMartGemDayModel>{
            "shopDay": 99,
            "date": "2026-05-27",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(99, <PetMartGemDayModel>{
            "shopDay": 100,
            "date": "2026-05-28",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(100, <PetMartGemDayModel>{
            "shopDay": 101,
            "date": "2026-05-29",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(101, <PetMartGemDayModel>{
            "shopDay": 102,
            "date": "2026-05-30",
            "gems": 86,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(102, <PetMartGemDayModel>{
            "shopDay": 103,
            "date": "2026-05-31",
            "gems": 10,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(103, <PetMartGemDayModel>{
            "shopDay": 104,
            "date": "2026-06-01",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(104, <PetMartGemDayModel>{
            "shopDay": 105,
            "date": "2026-06-02",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(105, <PetMartGemDayModel>{
            "shopDay": 106,
            "date": "2026-06-03",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(106, <PetMartGemDayModel>{
            "shopDay": 107,
            "date": "2026-06-04",
            "gems": 126,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(107, <PetMartGemDayModel>{
            "shopDay": 108,
            "date": "2026-06-05",
            "gems": 23,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(108, <PetMartGemDayModel>{
            "shopDay": 109,
            "date": "2026-06-06",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(109, <PetMartGemDayModel>{
            "shopDay": 110,
            "date": "2026-06-07",
            "gems": 127,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(110, <PetMartGemDayModel>{
            "shopDay": 111,
            "date": "2026-06-08",
            "gems": 10,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(111, <PetMartGemDayModel>{
            "shopDay": 112,
            "date": "2026-06-09",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(112, <PetMartGemDayModel>{
            "shopDay": 113,
            "date": "2026-06-10",
            "gems": 20,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(113, <PetMartGemDayModel>{
            "shopDay": 114,
            "date": "2026-06-11",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(114, <PetMartGemDayModel>{
            "shopDay": 115,
            "date": "2026-06-12",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(115, <PetMartGemDayModel>{
            "shopDay": 116,
            "date": "2026-06-13",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(116, <PetMartGemDayModel>{
            "shopDay": 117,
            "date": "2026-06-14",
            "gems": 25,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(117, <PetMartGemDayModel>{
            "shopDay": 118,
            "date": "2026-06-15",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(118, <PetMartGemDayModel>{
            "shopDay": 119,
            "date": "2026-06-16",
            "gems": 21,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(119, <PetMartGemDayModel>{
            "shopDay": 120,
            "date": "2026-06-17",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(120, <PetMartGemDayModel>{
            "shopDay": 121,
            "date": "2026-06-18",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(121, <PetMartGemDayModel>{
            "shopDay": 122,
            "date": "2026-06-19",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(122, <PetMartGemDayModel>{
            "shopDay": 123,
            "date": "2026-06-20",
            "gems": 17,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(123, <PetMartGemDayModel>{
            "shopDay": 124,
            "date": "2026-06-21",
            "gems": 10,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(124, <PetMartGemDayModel>{
            "shopDay": 125,
            "date": "2026-06-22",
            "gems": 32,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(125, <PetMartGemDayModel>{
            "shopDay": 126,
            "date": "2026-06-23",
            "gems": 132,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(126, <PetMartGemDayModel>{
            "shopDay": 127,
            "date": "2026-06-24",
            "gems": 57,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(127, <PetMartGemDayModel>{
            "shopDay": 128,
            "date": "2026-06-25",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(128, <PetMartGemDayModel>{
            "shopDay": 129,
            "date": "2026-06-26",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(129, <PetMartGemDayModel>{
            "shopDay": 130,
            "date": "2026-06-27",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(130, <PetMartGemDayModel>{
            "shopDay": 131,
            "date": "2026-06-28",
            "gems": 17,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(131, <PetMartGemDayModel>{
            "shopDay": 132,
            "date": "2026-06-29",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(132, <PetMartGemDayModel>{
            "shopDay": 133,
            "date": "2026-06-30",
            "gems": 16,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(133, <PetMartGemDayModel>{
            "shopDay": 134,
            "date": "2026-07-01",
            "gems": 11,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(134, <PetMartGemDayModel>{
            "shopDay": 135,
            "date": "2026-07-02",
            "gems": 97,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(135, <PetMartGemDayModel>{
            "shopDay": 136,
            "date": "2026-07-03",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(136, <PetMartGemDayModel>{
            "shopDay": 137,
            "date": "2026-07-04",
            "gems": 101,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(137, <PetMartGemDayModel>{
            "shopDay": 138,
            "date": "2026-07-05",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(138, <PetMartGemDayModel>{
            "shopDay": 139,
            "date": "2026-07-06",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(139, <PetMartGemDayModel>{
            "shopDay": 140,
            "date": "2026-07-07",
            "gems": 105,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(140, <PetMartGemDayModel>{
            "shopDay": 141,
            "date": "2026-07-08",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(141, <PetMartGemDayModel>{
            "shopDay": 142,
            "date": "2026-07-09",
            "gems": 24,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(142, <PetMartGemDayModel>{
            "shopDay": 143,
            "date": "2026-07-10",
            "gems": 19,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(143, <PetMartGemDayModel>{
            "shopDay": 144,
            "date": "2026-07-11",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(144, <PetMartGemDayModel>{
            "shopDay": 145,
            "date": "2026-07-12",
            "gems": 11,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(145, <PetMartGemDayModel>{
            "shopDay": 146,
            "date": "2026-07-13",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(146, <PetMartGemDayModel>{
            "shopDay": 147,
            "date": "2026-07-14",
            "gems": 33,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(147, <PetMartGemDayModel>{
            "shopDay": 148,
            "date": "2026-07-15",
            "gems": 16,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(148, <PetMartGemDayModel>{
            "shopDay": 149,
            "date": "2026-07-16",
            "gems": 19,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(149, <PetMartGemDayModel>{
            "shopDay": 150,
            "date": "2026-07-17",
            "gems": 12,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(150, <PetMartGemDayModel>{
            "shopDay": 151,
            "date": "2026-07-18",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(151, <PetMartGemDayModel>{
            "shopDay": 152,
            "date": "2026-07-19",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(152, <PetMartGemDayModel>{
            "shopDay": 153,
            "date": "2026-07-20",
            "gems": 20,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(153, <PetMartGemDayModel>{
            "shopDay": 154,
            "date": "2026-07-21",
            "gems": 12,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(154, <PetMartGemDayModel>{
            "shopDay": 155,
            "date": "2026-07-22",
            "gems": 75,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(155, <PetMartGemDayModel>{
            "shopDay": 156,
            "date": "2026-07-23",
            "gems": 17,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(156, <PetMartGemDayModel>{
            "shopDay": 157,
            "date": "2026-07-24",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(157, <PetMartGemDayModel>{
            "shopDay": 158,
            "date": "2026-07-25",
            "gems": 112,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(158, <PetMartGemDayModel>{
            "shopDay": 159,
            "date": "2026-07-26",
            "gems": 70,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(159, <PetMartGemDayModel>{
            "shopDay": 160,
            "date": "2026-07-27",
            "gems": 11,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(160, <PetMartGemDayModel>{
            "shopDay": 161,
            "date": "2026-07-28",
            "gems": 25,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(161, <PetMartGemDayModel>{
            "shopDay": 162,
            "date": "2026-07-29",
            "gems": 16,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(162, <PetMartGemDayModel>{
            "shopDay": 163,
            "date": "2026-07-30",
            "gems": 24,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(163, <PetMartGemDayModel>{
            "shopDay": 164,
            "date": "2026-07-31",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(164, <PetMartGemDayModel>{
            "shopDay": 165,
            "date": "2026-08-01",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(165, <PetMartGemDayModel>{
            "shopDay": 166,
            "date": "2026-08-02",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(166, <PetMartGemDayModel>{
            "shopDay": 167,
            "date": "2026-08-03",
            "gems": 63,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(167, <PetMartGemDayModel>{
            "shopDay": 168,
            "date": "2026-08-04",
            "gems": 82,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(168, <PetMartGemDayModel>{
            "shopDay": 169,
            "date": "2026-08-05",
            "gems": 39,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(169, <PetMartGemDayModel>{
            "shopDay": 170,
            "date": "2026-08-06",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(170, <PetMartGemDayModel>{
            "shopDay": 171,
            "date": "2026-08-07",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(171, <PetMartGemDayModel>{
            "shopDay": 172,
            "date": "2026-08-08",
            "gems": 85,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(172, <PetMartGemDayModel>{
            "shopDay": 173,
            "date": "2026-08-09",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(173, <PetMartGemDayModel>{
            "shopDay": 174,
            "date": "2026-08-10",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(174, <PetMartGemDayModel>{
            "shopDay": 175,
            "date": "2026-08-11",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(175, <PetMartGemDayModel>{
            "shopDay": 176,
            "date": "2026-08-12",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(176, <PetMartGemDayModel>{
            "shopDay": 177,
            "date": "2026-08-13",
            "gems": 19,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(177, <PetMartGemDayModel>{
            "shopDay": 178,
            "date": "2026-08-14",
            "gems": 98,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(178, <PetMartGemDayModel>{
            "shopDay": 179,
            "date": "2026-08-15",
            "gems": 16,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(179, <PetMartGemDayModel>{
            "shopDay": 180,
            "date": "2026-08-16",
            "gems": 111,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(180, <PetMartGemDayModel>{
            "shopDay": 181,
            "date": "2026-08-17",
            "gems": 25,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(181, <PetMartGemDayModel>{
            "shopDay": 182,
            "date": "2026-08-18",
            "gems": 16,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(182, <PetMartGemDayModel>{
            "shopDay": 183,
            "date": "2026-08-19",
            "gems": 12,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(183, <PetMartGemDayModel>{
            "shopDay": 184,
            "date": "2026-08-20",
            "gems": 62,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(184, <PetMartGemDayModel>{
            "shopDay": 185,
            "date": "2026-08-21",
            "gems": 38,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(185, <PetMartGemDayModel>{
            "shopDay": 186,
            "date": "2026-08-22",
            "gems": 133,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(186, <PetMartGemDayModel>{
            "shopDay": 187,
            "date": "2026-08-23",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(187, <PetMartGemDayModel>{
            "shopDay": 188,
            "date": "2026-08-24",
            "gems": 10,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(188, <PetMartGemDayModel>{
            "shopDay": 189,
            "date": "2026-08-25",
            "gems": 26,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(189, <PetMartGemDayModel>{
            "shopDay": 190,
            "date": "2026-08-26",
            "gems": 68,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(190, <PetMartGemDayModel>{
            "shopDay": 191,
            "date": "2026-08-27",
            "gems": 39,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(191, <PetMartGemDayModel>{
            "shopDay": 192,
            "date": "2026-08-28",
            "gems": 16,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(192, <PetMartGemDayModel>{
            "shopDay": 193,
            "date": "2026-08-29",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(193, <PetMartGemDayModel>{
            "shopDay": 194,
            "date": "2026-08-30",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(194, <PetMartGemDayModel>{
            "shopDay": 195,
            "date": "2026-08-31",
            "gems": 17,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(195, <PetMartGemDayModel>{
            "shopDay": 196,
            "date": "2026-09-01",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(196, <PetMartGemDayModel>{
            "shopDay": 197,
            "date": "2026-09-02",
            "gems": 136,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(197, <PetMartGemDayModel>{
            "shopDay": 198,
            "date": "2026-09-03",
            "gems": 11,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(198, <PetMartGemDayModel>{
            "shopDay": 199,
            "date": "2026-09-04",
            "gems": 12,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(199, <PetMartGemDayModel>{
            "shopDay": 200,
            "date": "2026-09-05",
            "gems": 16,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(200, <PetMartGemDayModel>{
            "shopDay": 201,
            "date": "2026-09-06",
            "gems": 19,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(201, <PetMartGemDayModel>{
            "shopDay": 202,
            "date": "2026-09-07",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(202, <PetMartGemDayModel>{
            "shopDay": 203,
            "date": "2026-09-08",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(203, <PetMartGemDayModel>{
            "shopDay": 204,
            "date": "2026-09-09",
            "gems": 16,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(204, <PetMartGemDayModel>{
            "shopDay": 205,
            "date": "2026-09-10",
            "gems": 21,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(205, <PetMartGemDayModel>{
            "shopDay": 206,
            "date": "2026-09-11",
            "gems": 11,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(206, <PetMartGemDayModel>{
            "shopDay": 207,
            "date": "2026-09-12",
            "gems": 17,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(207, <PetMartGemDayModel>{
            "shopDay": 208,
            "date": "2026-09-13",
            "gems": 73,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(208, <PetMartGemDayModel>{
            "shopDay": 209,
            "date": "2026-09-14",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(209, <PetMartGemDayModel>{
            "shopDay": 210,
            "date": "2026-09-15",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(210, <PetMartGemDayModel>{
            "shopDay": 211,
            "date": "2026-09-16",
            "gems": 102,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(211, <PetMartGemDayModel>{
            "shopDay": 212,
            "date": "2026-09-17",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(212, <PetMartGemDayModel>{
            "shopDay": 213,
            "date": "2026-09-18",
            "gems": 17,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(213, <PetMartGemDayModel>{
            "shopDay": 214,
            "date": "2026-09-19",
            "gems": 28,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(214, <PetMartGemDayModel>{
            "shopDay": 215,
            "date": "2026-09-20",
            "gems": 10,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(215, <PetMartGemDayModel>{
            "shopDay": 216,
            "date": "2026-09-21",
            "gems": 11,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(216, <PetMartGemDayModel>{
            "shopDay": 217,
            "date": "2026-09-22",
            "gems": 22,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(217, <PetMartGemDayModel>{
            "shopDay": 218,
            "date": "2026-09-23",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(218, <PetMartGemDayModel>{
            "shopDay": 219,
            "date": "2026-09-24",
            "gems": 16,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(219, <PetMartGemDayModel>{
            "shopDay": 220,
            "date": "2026-09-25",
            "gems": 49,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(220, <PetMartGemDayModel>{
            "shopDay": 221,
            "date": "2026-09-26",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(221, <PetMartGemDayModel>{
            "shopDay": 222,
            "date": "2026-09-27",
            "gems": 21,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(222, <PetMartGemDayModel>{
            "shopDay": 223,
            "date": "2026-09-28",
            "gems": 10,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(223, <PetMartGemDayModel>{
            "shopDay": 224,
            "date": "2026-09-29",
            "gems": 49,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(224, <PetMartGemDayModel>{
            "shopDay": 225,
            "date": "2026-09-30",
            "gems": 10,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(225, <PetMartGemDayModel>{
            "shopDay": 226,
            "date": "2026-10-01",
            "gems": 11,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(226, <PetMartGemDayModel>{
            "shopDay": 227,
            "date": "2026-10-02",
            "gems": 12,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(227, <PetMartGemDayModel>{
            "shopDay": 228,
            "date": "2026-10-03",
            "gems": 30,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(228, <PetMartGemDayModel>{
            "shopDay": 229,
            "date": "2026-10-04",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(229, <PetMartGemDayModel>{
            "shopDay": 230,
            "date": "2026-10-05",
            "gems": 10,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(230, <PetMartGemDayModel>{
            "shopDay": 231,
            "date": "2026-10-06",
            "gems": 21,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(231, <PetMartGemDayModel>{
            "shopDay": 232,
            "date": "2026-10-07",
            "gems": 47,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(232, <PetMartGemDayModel>{
            "shopDay": 233,
            "date": "2026-10-08",
            "gems": 12,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(233, <PetMartGemDayModel>{
            "shopDay": 234,
            "date": "2026-10-09",
            "gems": 67,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(234, <PetMartGemDayModel>{
            "shopDay": 235,
            "date": "2026-10-10",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(235, <PetMartGemDayModel>{
            "shopDay": 236,
            "date": "2026-10-11",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(236, <PetMartGemDayModel>{
            "shopDay": 237,
            "date": "2026-10-12",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(237, <PetMartGemDayModel>{
            "shopDay": 238,
            "date": "2026-10-13",
            "gems": 12,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(238, <PetMartGemDayModel>{
            "shopDay": 239,
            "date": "2026-10-14",
            "gems": 12,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(239, <PetMartGemDayModel>{
            "shopDay": 240,
            "date": "2026-10-15",
            "gems": 95,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(240, <PetMartGemDayModel>{
            "shopDay": 241,
            "date": "2026-10-16",
            "gems": 70,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(241, <PetMartGemDayModel>{
            "shopDay": 242,
            "date": "2026-10-17",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(242, <PetMartGemDayModel>{
            "shopDay": 243,
            "date": "2026-10-18",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(243, <PetMartGemDayModel>{
            "shopDay": 244,
            "date": "2026-10-19",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(244, <PetMartGemDayModel>{
            "shopDay": 245,
            "date": "2026-10-20",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(245, <PetMartGemDayModel>{
            "shopDay": 246,
            "date": "2026-10-21",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(246, <PetMartGemDayModel>{
            "shopDay": 247,
            "date": "2026-10-22",
            "gems": 65,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(247, <PetMartGemDayModel>{
            "shopDay": 248,
            "date": "2026-10-23",
            "gems": 11,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(248, <PetMartGemDayModel>{
            "shopDay": 249,
            "date": "2026-10-24",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(249, <PetMartGemDayModel>{
            "shopDay": 250,
            "date": "2026-10-25",
            "gems": 26,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(250, <PetMartGemDayModel>{
            "shopDay": 251,
            "date": "2026-10-26",
            "gems": 16,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(251, <PetMartGemDayModel>{
            "shopDay": 252,
            "date": "2026-10-27",
            "gems": 16,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(252, <PetMartGemDayModel>{
            "shopDay": 253,
            "date": "2026-10-28",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(253, <PetMartGemDayModel>{
            "shopDay": 254,
            "date": "2026-10-29",
            "gems": 12,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(254, <PetMartGemDayModel>{
            "shopDay": 255,
            "date": "2026-10-30",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(255, <PetMartGemDayModel>{
            "shopDay": 256,
            "date": "2026-10-31",
            "gems": 30,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(256, <PetMartGemDayModel>{
            "shopDay": 257,
            "date": "2026-11-01",
            "gems": 50,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(257, <PetMartGemDayModel>{
            "shopDay": 258,
            "date": "2026-11-02",
            "gems": 12,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.CURRENT
        }),
        new PetMartGemDayBase(258, <PetMartGemDayModel>{
            "shopDay": 259,
            "date": "2026-11-03",
            "gems": 22,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(259, <PetMartGemDayModel>{
            "shopDay": 260,
            "date": "2026-11-04",
            "gems": 22,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(260, <PetMartGemDayModel>{
            "shopDay": 261,
            "date": "2026-11-05",
            "gems": 19,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(261, <PetMartGemDayModel>{
            "shopDay": 262,
            "date": "2026-11-06",
            "gems": 70,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(262, <PetMartGemDayModel>{
            "shopDay": 263,
            "date": "2026-11-07",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(263, <PetMartGemDayModel>{
            "shopDay": 264,
            "date": "2026-11-08",
            "gems": 70,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(264, <PetMartGemDayModel>{
            "shopDay": 265,
            "date": "2026-11-09",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(265, <PetMartGemDayModel>{
            "shopDay": 266,
            "date": "2026-11-10",
            "gems": 20,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(266, <PetMartGemDayModel>{
            "shopDay": 267,
            "date": "2026-11-11",
            "gems": 12,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(267, <PetMartGemDayModel>{
            "shopDay": 268,
            "date": "2026-11-12",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(268, <PetMartGemDayModel>{
            "shopDay": 269,
            "date": "2026-11-13",
            "gems": 12,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(269, <PetMartGemDayModel>{
            "shopDay": 270,
            "date": "2026-11-14",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(270, <PetMartGemDayModel>{
            "shopDay": 271,
            "date": "2026-11-15",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(271, <PetMartGemDayModel>{
            "shopDay": 272,
            "date": "2026-11-16",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(272, <PetMartGemDayModel>{
            "shopDay": 273,
            "date": "2026-11-17",
            "gems": 79,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(273, <PetMartGemDayModel>{
            "shopDay": 274,
            "date": "2026-11-18",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(274, <PetMartGemDayModel>{
            "shopDay": 275,
            "date": "2026-11-19",
            "gems": 13,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(275, <PetMartGemDayModel>{
            "shopDay": 276,
            "date": "2026-11-20",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(276, <PetMartGemDayModel>{
            "shopDay": 277,
            "date": "2026-11-21",
            "gems": 11,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(277, <PetMartGemDayModel>{
            "shopDay": 278,
            "date": "2026-11-22",
            "gems": 77,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(278, <PetMartGemDayModel>{
            "shopDay": 279,
            "date": "2026-11-23",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(279, <PetMartGemDayModel>{
            "shopDay": 280,
            "date": "2026-11-24",
            "gems": 10,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(280, <PetMartGemDayModel>{
            "shopDay": 281,
            "date": "2026-11-25",
            "gems": 26,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(281, <PetMartGemDayModel>{
            "shopDay": 282,
            "date": "2026-11-26",
            "gems": 20,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(282, <PetMartGemDayModel>{
            "shopDay": 283,
            "date": "2026-11-27",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(283, <PetMartGemDayModel>{
            "shopDay": 284,
            "date": "2026-11-28",
            "gems": 34,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(284, <PetMartGemDayModel>{
            "shopDay": 285,
            "date": "2026-11-29",
            "gems": 14,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(285, <PetMartGemDayModel>{
            "shopDay": 286,
            "date": "2026-11-30",
            "gems": 73,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(286, <PetMartGemDayModel>{
            "shopDay": 287,
            "date": "2026-12-01",
            "gems": 10,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(287, <PetMartGemDayModel>{
            "shopDay": 288,
            "date": "2026-12-02",
            "gems": 25,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(288, <PetMartGemDayModel>{
            "shopDay": 289,
            "date": "2026-12-03",
            "gems": 18,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(289, <PetMartGemDayModel>{
            "shopDay": 290,
            "date": "2026-12-04",
            "gems": 45,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(290, <PetMartGemDayModel>{
            "shopDay": 291,
            "date": "2026-12-05",
            "gems": 17,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(291, <PetMartGemDayModel>{
            "shopDay": 292,
            "date": "2026-12-06",
            "gems": 33,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(292, <PetMartGemDayModel>{
            "shopDay": 293,
            "date": "2026-12-07",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(293, <PetMartGemDayModel>{
            "shopDay": 294,
            "date": "2026-12-08",
            "gems": 96,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(294, <PetMartGemDayModel>{
            "shopDay": 295,
            "date": "2026-12-09",
            "gems": 58,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(295, <PetMartGemDayModel>{
            "shopDay": 296,
            "date": "2026-12-10",
            "gems": 139,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(296, <PetMartGemDayModel>{
            "shopDay": 297,
            "date": "2026-12-11",
            "gems": 10,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(297, <PetMartGemDayModel>{
            "shopDay": 298,
            "date": "2026-12-12",
            "gems": 10,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(298, <PetMartGemDayModel>{
            "shopDay": 299,
            "date": "2026-12-13",
            "gems": 11,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(299, <PetMartGemDayModel>{
            "shopDay": 300,
            "date": "2026-12-14",
            "gems": 115,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(300, <PetMartGemDayModel>{
            "shopDay": 301,
            "date": "2026-12-15",
            "gems": 10,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(301, <PetMartGemDayModel>{
            "shopDay": 302,
            "date": "2026-12-16",
            "gems": 16,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(302, <PetMartGemDayModel>{
            "shopDay": 303,
            "date": "2026-12-17",
            "gems": 15,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        }),
        new PetMartGemDayBase(303, <PetMartGemDayModel>{
            "shopDay": 304,
            "date": "2026-12-18",
            "gems": 31,
            "multiplier": 1,
            "multiplierFrom": MultiplierFromEnum.RECORDED
        })    
]
}
