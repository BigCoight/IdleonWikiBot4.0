import { WorshipWaveModel } from '../model/worshipWaveModel';

export class WorshipWaveBase { constructor(public index: number, public data: WorshipWaveModel) { } }



export const initWorshipWaveRepo = () => {
    return [    
        new WorshipWaveBase(0, <WorshipWaveModel>{
            "trial": 0,
            "wave": 0,
            "count": 2,
            "rank": 0,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(1, <WorshipWaveModel>{
            "trial": 0,
            "wave": 1,
            "count": 5,
            "rank": 0,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(2, <WorshipWaveModel>{
            "trial": 0,
            "wave": 2,
            "count": 10,
            "rank": 0,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(3, <WorshipWaveModel>{
            "trial": 0,
            "wave": 3,
            "count": 2,
            "rank": 0,
            "size": 2,
            "colour": 1
        }),
        new WorshipWaveBase(4, <WorshipWaveModel>{
            "trial": 0,
            "wave": 4,
            "count": 1,
            "rank": 0,
            "size": 3,
            "colour": 0
        }),
        new WorshipWaveBase(5, <WorshipWaveModel>{
            "trial": 0,
            "wave": 5,
            "count": 2,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(6, <WorshipWaveModel>{
            "trial": 0,
            "wave": 6,
            "count": 18,
            "rank": 0,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(7, <WorshipWaveModel>{
            "trial": 0,
            "wave": 7,
            "count": 3,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(8, <WorshipWaveModel>{
            "trial": 0,
            "wave": 8,
            "count": 9,
            "rank": 0,
            "size": 2,
            "colour": 1
        }),
        new WorshipWaveBase(9, <WorshipWaveModel>{
            "trial": 0,
            "wave": 9,
            "count": 2,
            "rank": 1,
            "size": 3,
            "colour": 0
        }),
        new WorshipWaveBase(10, <WorshipWaveModel>{
            "trial": 0,
            "wave": 10,
            "count": 25,
            "rank": 0,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(11, <WorshipWaveModel>{
            "trial": 0,
            "wave": 11,
            "count": 13,
            "rank": 1,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(12, <WorshipWaveModel>{
            "trial": 0,
            "wave": 12,
            "count": 8,
            "rank": 1,
            "size": 2,
            "colour": 3
        }),
        new WorshipWaveBase(13, <WorshipWaveModel>{
            "trial": 0,
            "wave": 13,
            "count": 4,
            "rank": 1,
            "size": 3,
            "colour": 0
        }),
        new WorshipWaveBase(14, <WorshipWaveModel>{
            "trial": 0,
            "wave": 14,
            "count": 11,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(15, <WorshipWaveModel>{
            "trial": 0,
            "wave": 15,
            "count": 2,
            "rank": 2,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(16, <WorshipWaveModel>{
            "trial": 0,
            "wave": 16,
            "count": 30,
            "rank": 1,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(17, <WorshipWaveModel>{
            "trial": 0,
            "wave": 17,
            "count": 20,
            "rank": 1,
            "size": 2,
            "colour": 1
        }),
        new WorshipWaveBase(18, <WorshipWaveModel>{
            "trial": 0,
            "wave": 18,
            "count": 32,
            "rank": 1,
            "size": 1,
            "colour": 1
        }),
        new WorshipWaveBase(19, <WorshipWaveModel>{
            "trial": 0,
            "wave": 19,
            "count": 2,
            "rank": 2,
            "size": 3,
            "colour": 1
        }),
        new WorshipWaveBase(20, <WorshipWaveModel>{
            "trial": 0,
            "wave": 20,
            "count": 5,
            "rank": 2,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(21, <WorshipWaveModel>{
            "trial": 0,
            "wave": 21,
            "count": 20,
            "rank": 1,
            "size": 1,
            "colour": 3
        }),
        new WorshipWaveBase(22, <WorshipWaveModel>{
            "trial": 0,
            "wave": 22,
            "count": 10,
            "rank": 1,
            "size": 2,
            "colour": 1
        }),
        new WorshipWaveBase(23, <WorshipWaveModel>{
            "trial": 0,
            "wave": 23,
            "count": 3,
            "rank": 2,
            "size": 3,
            "colour": 3
        }),
        new WorshipWaveBase(24, <WorshipWaveModel>{
            "trial": 0,
            "wave": 24,
            "count": 10,
            "rank": 2,
            "size": 2,
            "colour": 1
        }),
        new WorshipWaveBase(25, <WorshipWaveModel>{
            "trial": 0,
            "wave": 25,
            "count": 14,
            "rank": 2,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(26, <WorshipWaveModel>{
            "trial": 0,
            "wave": 26,
            "count": 30,
            "rank": 1,
            "size": 2,
            "colour": 3
        }),
        new WorshipWaveBase(27, <WorshipWaveModel>{
            "trial": 0,
            "wave": 27,
            "count": 40,
            "rank": 2,
            "size": 1,
            "colour": 1
        }),
        new WorshipWaveBase(28, <WorshipWaveModel>{
            "trial": 0,
            "wave": 28,
            "count": 4,
            "rank": 2,
            "size": 3,
            "colour": 0
        }),
        new WorshipWaveBase(29, <WorshipWaveModel>{
            "trial": 0,
            "wave": 29,
            "count": 1,
            "rank": 2,
            "size": 4,
            "colour": 3
        }),
        new WorshipWaveBase(30, <WorshipWaveModel>{
            "trial": 1,
            "wave": 0,
            "count": 2,
            "rank": 0,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(31, <WorshipWaveModel>{
            "trial": 1,
            "wave": 1,
            "count": 5,
            "rank": 0,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(32, <WorshipWaveModel>{
            "trial": 1,
            "wave": 2,
            "count": 8,
            "rank": 0,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(33, <WorshipWaveModel>{
            "trial": 1,
            "wave": 3,
            "count": 2,
            "rank": 0,
            "size": 2,
            "colour": 1
        }),
        new WorshipWaveBase(34, <WorshipWaveModel>{
            "trial": 1,
            "wave": 4,
            "count": 1,
            "rank": 0,
            "size": 3,
            "colour": 0
        }),
        new WorshipWaveBase(35, <WorshipWaveModel>{
            "trial": 1,
            "wave": 5,
            "count": 2,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(36, <WorshipWaveModel>{
            "trial": 1,
            "wave": 6,
            "count": 14,
            "rank": 0,
            "size": 1,
            "colour": 1
        }),
        new WorshipWaveBase(37, <WorshipWaveModel>{
            "trial": 1,
            "wave": 7,
            "count": 3,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(38, <WorshipWaveModel>{
            "trial": 1,
            "wave": 8,
            "count": 18,
            "rank": 0,
            "size": 1,
            "colour": 1
        }),
        new WorshipWaveBase(39, <WorshipWaveModel>{
            "trial": 1,
            "wave": 9,
            "count": 2,
            "rank": 1,
            "size": 3,
            "colour": 2
        }),
        new WorshipWaveBase(40, <WorshipWaveModel>{
            "trial": 1,
            "wave": 10,
            "count": 25,
            "rank": 0,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(41, <WorshipWaveModel>{
            "trial": 1,
            "wave": 11,
            "count": 13,
            "rank": 1,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(42, <WorshipWaveModel>{
            "trial": 1,
            "wave": 12,
            "count": 7,
            "rank": 1,
            "size": 2,
            "colour": 3
        }),
        new WorshipWaveBase(43, <WorshipWaveModel>{
            "trial": 1,
            "wave": 13,
            "count": 3,
            "rank": 1,
            "size": 3,
            "colour": 0
        }),
        new WorshipWaveBase(44, <WorshipWaveModel>{
            "trial": 1,
            "wave": 14,
            "count": 10,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(45, <WorshipWaveModel>{
            "trial": 1,
            "wave": 15,
            "count": 1,
            "rank": 2,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(46, <WorshipWaveModel>{
            "trial": 1,
            "wave": 16,
            "count": 30,
            "rank": 1,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(47, <WorshipWaveModel>{
            "trial": 1,
            "wave": 17,
            "count": 20,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(48, <WorshipWaveModel>{
            "trial": 1,
            "wave": 18,
            "count": 25,
            "rank": 1,
            "size": 1,
            "colour": 1
        }),
        new WorshipWaveBase(49, <WorshipWaveModel>{
            "trial": 1,
            "wave": 19,
            "count": 5,
            "rank": 2,
            "size": 3,
            "colour": 1
        }),
        new WorshipWaveBase(50, <WorshipWaveModel>{
            "trial": 1,
            "wave": 20,
            "count": 5,
            "rank": 2,
            "size": 2,
            "colour": 2
        }),
        new WorshipWaveBase(51, <WorshipWaveModel>{
            "trial": 1,
            "wave": 21,
            "count": 20,
            "rank": 1,
            "size": 1,
            "colour": 3
        }),
        new WorshipWaveBase(52, <WorshipWaveModel>{
            "trial": 1,
            "wave": 22,
            "count": 10,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(53, <WorshipWaveModel>{
            "trial": 1,
            "wave": 23,
            "count": 3,
            "rank": 2,
            "size": 3,
            "colour": 3
        }),
        new WorshipWaveBase(54, <WorshipWaveModel>{
            "trial": 1,
            "wave": 24,
            "count": 10,
            "rank": 2,
            "size": 2,
            "colour": 2
        }),
        new WorshipWaveBase(55, <WorshipWaveModel>{
            "trial": 1,
            "wave": 25,
            "count": 14,
            "rank": 2,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(56, <WorshipWaveModel>{
            "trial": 1,
            "wave": 26,
            "count": 30,
            "rank": 1,
            "size": 2,
            "colour": 2
        }),
        new WorshipWaveBase(57, <WorshipWaveModel>{
            "trial": 1,
            "wave": 27,
            "count": 35,
            "rank": 2,
            "size": 1,
            "colour": 1
        }),
        new WorshipWaveBase(58, <WorshipWaveModel>{
            "trial": 1,
            "wave": 28,
            "count": 3,
            "rank": 2,
            "size": 3,
            "colour": 0
        }),
        new WorshipWaveBase(59, <WorshipWaveModel>{
            "trial": 1,
            "wave": 29,
            "count": 1,
            "rank": 3,
            "size": 4,
            "colour": 2
        }),
        new WorshipWaveBase(60, <WorshipWaveModel>{
            "trial": 2,
            "wave": 0,
            "count": 4,
            "rank": 0,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(61, <WorshipWaveModel>{
            "trial": 2,
            "wave": 1,
            "count": 6,
            "rank": 0,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(62, <WorshipWaveModel>{
            "trial": 2,
            "wave": 2,
            "count": 10,
            "rank": 0,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(63, <WorshipWaveModel>{
            "trial": 2,
            "wave": 3,
            "count": 2,
            "rank": 0,
            "size": 2,
            "colour": 1
        }),
        new WorshipWaveBase(64, <WorshipWaveModel>{
            "trial": 2,
            "wave": 4,
            "count": 7,
            "rank": 0,
            "size": 2,
            "colour": 4
        }),
        new WorshipWaveBase(65, <WorshipWaveModel>{
            "trial": 2,
            "wave": 5,
            "count": 2,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(66, <WorshipWaveModel>{
            "trial": 2,
            "wave": 6,
            "count": 18,
            "rank": 0,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(67, <WorshipWaveModel>{
            "trial": 2,
            "wave": 7,
            "count": 3,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(68, <WorshipWaveModel>{
            "trial": 2,
            "wave": 8,
            "count": 8,
            "rank": 0,
            "size": 2,
            "colour": 1
        }),
        new WorshipWaveBase(69, <WorshipWaveModel>{
            "trial": 2,
            "wave": 9,
            "count": 2,
            "rank": 1,
            "size": 3,
            "colour": 2
        }),
        new WorshipWaveBase(70, <WorshipWaveModel>{
            "trial": 2,
            "wave": 10,
            "count": 25,
            "rank": 0,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(71, <WorshipWaveModel>{
            "trial": 2,
            "wave": 11,
            "count": 13,
            "rank": 1,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(72, <WorshipWaveModel>{
            "trial": 2,
            "wave": 12,
            "count": 7,
            "rank": 1,
            "size": 2,
            "colour": 3
        }),
        new WorshipWaveBase(73, <WorshipWaveModel>{
            "trial": 2,
            "wave": 13,
            "count": 3,
            "rank": 1,
            "size": 3,
            "colour": 0
        }),
        new WorshipWaveBase(74, <WorshipWaveModel>{
            "trial": 2,
            "wave": 14,
            "count": 10,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(75, <WorshipWaveModel>{
            "trial": 2,
            "wave": 15,
            "count": 1,
            "rank": 2,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(76, <WorshipWaveModel>{
            "trial": 2,
            "wave": 16,
            "count": 30,
            "rank": 1,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(77, <WorshipWaveModel>{
            "trial": 2,
            "wave": 17,
            "count": 20,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(78, <WorshipWaveModel>{
            "trial": 2,
            "wave": 18,
            "count": 25,
            "rank": 1,
            "size": 1,
            "colour": 1
        }),
        new WorshipWaveBase(79, <WorshipWaveModel>{
            "trial": 2,
            "wave": 19,
            "count": 1,
            "rank": 2,
            "size": 4,
            "colour": 1
        }),
        new WorshipWaveBase(80, <WorshipWaveModel>{
            "trial": 2,
            "wave": 20,
            "count": 5,
            "rank": 2,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(81, <WorshipWaveModel>{
            "trial": 2,
            "wave": 21,
            "count": 20,
            "rank": 1,
            "size": 1,
            "colour": 3
        }),
        new WorshipWaveBase(82, <WorshipWaveModel>{
            "trial": 2,
            "wave": 22,
            "count": 10,
            "rank": 1,
            "size": 2,
            "colour": 4
        }),
        new WorshipWaveBase(83, <WorshipWaveModel>{
            "trial": 2,
            "wave": 23,
            "count": 3,
            "rank": 2,
            "size": 3,
            "colour": 3
        }),
        new WorshipWaveBase(84, <WorshipWaveModel>{
            "trial": 2,
            "wave": 24,
            "count": 10,
            "rank": 2,
            "size": 2,
            "colour": 1
        }),
        new WorshipWaveBase(85, <WorshipWaveModel>{
            "trial": 2,
            "wave": 25,
            "count": 14,
            "rank": 2,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(86, <WorshipWaveModel>{
            "trial": 2,
            "wave": 26,
            "count": 30,
            "rank": 1,
            "size": 2,
            "colour": 2
        }),
        new WorshipWaveBase(87, <WorshipWaveModel>{
            "trial": 2,
            "wave": 27,
            "count": 35,
            "rank": 2,
            "size": 1,
            "colour": 1
        }),
        new WorshipWaveBase(88, <WorshipWaveModel>{
            "trial": 2,
            "wave": 28,
            "count": 3,
            "rank": 2,
            "size": 3,
            "colour": 0
        }),
        new WorshipWaveBase(89, <WorshipWaveModel>{
            "trial": 2,
            "wave": 29,
            "count": 1,
            "rank": 3,
            "size": 4,
            "colour": 3
        }),
        new WorshipWaveBase(90, <WorshipWaveModel>{
            "trial": 3,
            "wave": 0,
            "count": 3,
            "rank": 0,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(91, <WorshipWaveModel>{
            "trial": 3,
            "wave": 1,
            "count": 8,
            "rank": 0,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(92, <WorshipWaveModel>{
            "trial": 3,
            "wave": 2,
            "count": 5,
            "rank": 0,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(93, <WorshipWaveModel>{
            "trial": 3,
            "wave": 3,
            "count": 10,
            "rank": 0,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(94, <WorshipWaveModel>{
            "trial": 3,
            "wave": 4,
            "count": 3,
            "rank": 0,
            "size": 3,
            "colour": 5
        }),
        new WorshipWaveBase(95, <WorshipWaveModel>{
            "trial": 3,
            "wave": 5,
            "count": 2,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(96, <WorshipWaveModel>{
            "trial": 3,
            "wave": 6,
            "count": 16,
            "rank": 0,
            "size": 1,
            "colour": 4
        }),
        new WorshipWaveBase(97, <WorshipWaveModel>{
            "trial": 3,
            "wave": 7,
            "count": 2,
            "rank": 1,
            "size": 2,
            "colour": 5
        }),
        new WorshipWaveBase(98, <WorshipWaveModel>{
            "trial": 3,
            "wave": 8,
            "count": 8,
            "rank": 0,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(99, <WorshipWaveModel>{
            "trial": 3,
            "wave": 9,
            "count": 12,
            "rank": 1,
            "size": 1,
            "colour": 5
        }),
        new WorshipWaveBase(100, <WorshipWaveModel>{
            "trial": 3,
            "wave": 10,
            "count": 25,
            "rank": 0,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(101, <WorshipWaveModel>{
            "trial": 3,
            "wave": 11,
            "count": 13,
            "rank": 1,
            "size": 1,
            "colour": 4
        }),
        new WorshipWaveBase(102, <WorshipWaveModel>{
            "trial": 3,
            "wave": 12,
            "count": 7,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(103, <WorshipWaveModel>{
            "trial": 3,
            "wave": 13,
            "count": 3,
            "rank": 1,
            "size": 3,
            "colour": 3
        }),
        new WorshipWaveBase(104, <WorshipWaveModel>{
            "trial": 3,
            "wave": 14,
            "count": 10,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(105, <WorshipWaveModel>{
            "trial": 3,
            "wave": 15,
            "count": 1,
            "rank": 2,
            "size": 2,
            "colour": 5
        }),
        new WorshipWaveBase(106, <WorshipWaveModel>{
            "trial": 3,
            "wave": 16,
            "count": 40,
            "rank": 0,
            "size": 1,
            "colour": 4
        }),
        new WorshipWaveBase(107, <WorshipWaveModel>{
            "trial": 3,
            "wave": 17,
            "count": 6,
            "rank": 1,
            "size": 3,
            "colour": 5
        }),
        new WorshipWaveBase(108, <WorshipWaveModel>{
            "trial": 3,
            "wave": 18,
            "count": 25,
            "rank": 1,
            "size": 1,
            "colour": 4
        }),
        new WorshipWaveBase(109, <WorshipWaveModel>{
            "trial": 3,
            "wave": 19,
            "count": 1,
            "rank": 2,
            "size": 4,
            "colour": 3
        }),
        new WorshipWaveBase(110, <WorshipWaveModel>{
            "trial": 3,
            "wave": 20,
            "count": 5,
            "rank": 2,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(111, <WorshipWaveModel>{
            "trial": 3,
            "wave": 21,
            "count": 20,
            "rank": 1,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(112, <WorshipWaveModel>{
            "trial": 3,
            "wave": 22,
            "count": 10,
            "rank": 1,
            "size": 2,
            "colour": 4
        }),
        new WorshipWaveBase(113, <WorshipWaveModel>{
            "trial": 3,
            "wave": 23,
            "count": 3,
            "rank": 2,
            "size": 3,
            "colour": 4
        }),
        new WorshipWaveBase(114, <WorshipWaveModel>{
            "trial": 3,
            "wave": 24,
            "count": 27,
            "rank": 1,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(115, <WorshipWaveModel>{
            "trial": 3,
            "wave": 25,
            "count": 12,
            "rank": 2,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(116, <WorshipWaveModel>{
            "trial": 3,
            "wave": 26,
            "count": 35,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(117, <WorshipWaveModel>{
            "trial": 3,
            "wave": 27,
            "count": 20,
            "rank": 2,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(118, <WorshipWaveModel>{
            "trial": 3,
            "wave": 28,
            "count": 70,
            "rank": 1,
            "size": 1,
            "colour": 4
        }),
        new WorshipWaveBase(119, <WorshipWaveModel>{
            "trial": 3,
            "wave": 29,
            "count": 1,
            "rank": 3,
            "size": 4,
            "colour": 5
        }),
        new WorshipWaveBase(120, <WorshipWaveModel>{
            "trial": 4,
            "wave": 0,
            "count": 3,
            "rank": 0,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(121, <WorshipWaveModel>{
            "trial": 4,
            "wave": 1,
            "count": 8,
            "rank": 0,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(122, <WorshipWaveModel>{
            "trial": 4,
            "wave": 2,
            "count": 5,
            "rank": 0,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(123, <WorshipWaveModel>{
            "trial": 4,
            "wave": 3,
            "count": 10,
            "rank": 0,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(124, <WorshipWaveModel>{
            "trial": 4,
            "wave": 4,
            "count": 3,
            "rank": 0,
            "size": 3,
            "colour": 5
        }),
        new WorshipWaveBase(125, <WorshipWaveModel>{
            "trial": 4,
            "wave": 5,
            "count": 2,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(126, <WorshipWaveModel>{
            "trial": 4,
            "wave": 6,
            "count": 16,
            "rank": 0,
            "size": 1,
            "colour": 4
        }),
        new WorshipWaveBase(127, <WorshipWaveModel>{
            "trial": 4,
            "wave": 7,
            "count": 2,
            "rank": 1,
            "size": 2,
            "colour": 5
        }),
        new WorshipWaveBase(128, <WorshipWaveModel>{
            "trial": 4,
            "wave": 8,
            "count": 8,
            "rank": 0,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(129, <WorshipWaveModel>{
            "trial": 4,
            "wave": 9,
            "count": 12,
            "rank": 1,
            "size": 1,
            "colour": 5
        }),
        new WorshipWaveBase(130, <WorshipWaveModel>{
            "trial": 4,
            "wave": 10,
            "count": 25,
            "rank": 0,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(131, <WorshipWaveModel>{
            "trial": 4,
            "wave": 11,
            "count": 13,
            "rank": 1,
            "size": 1,
            "colour": 4
        }),
        new WorshipWaveBase(132, <WorshipWaveModel>{
            "trial": 4,
            "wave": 12,
            "count": 7,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(133, <WorshipWaveModel>{
            "trial": 4,
            "wave": 13,
            "count": 3,
            "rank": 1,
            "size": 3,
            "colour": 3
        }),
        new WorshipWaveBase(134, <WorshipWaveModel>{
            "trial": 4,
            "wave": 14,
            "count": 10,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(135, <WorshipWaveModel>{
            "trial": 4,
            "wave": 15,
            "count": 1,
            "rank": 2,
            "size": 2,
            "colour": 5
        }),
        new WorshipWaveBase(136, <WorshipWaveModel>{
            "trial": 4,
            "wave": 16,
            "count": 40,
            "rank": 0,
            "size": 1,
            "colour": 4
        }),
        new WorshipWaveBase(137, <WorshipWaveModel>{
            "trial": 4,
            "wave": 17,
            "count": 6,
            "rank": 1,
            "size": 3,
            "colour": 5
        }),
        new WorshipWaveBase(138, <WorshipWaveModel>{
            "trial": 4,
            "wave": 18,
            "count": 25,
            "rank": 1,
            "size": 1,
            "colour": 4
        }),
        new WorshipWaveBase(139, <WorshipWaveModel>{
            "trial": 4,
            "wave": 19,
            "count": 1,
            "rank": 2,
            "size": 4,
            "colour": 3
        }),
        new WorshipWaveBase(140, <WorshipWaveModel>{
            "trial": 4,
            "wave": 20,
            "count": 5,
            "rank": 2,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(141, <WorshipWaveModel>{
            "trial": 4,
            "wave": 21,
            "count": 20,
            "rank": 1,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(142, <WorshipWaveModel>{
            "trial": 4,
            "wave": 22,
            "count": 10,
            "rank": 1,
            "size": 2,
            "colour": 4
        }),
        new WorshipWaveBase(143, <WorshipWaveModel>{
            "trial": 4,
            "wave": 23,
            "count": 3,
            "rank": 2,
            "size": 3,
            "colour": 4
        }),
        new WorshipWaveBase(144, <WorshipWaveModel>{
            "trial": 4,
            "wave": 24,
            "count": 27,
            "rank": 1,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(145, <WorshipWaveModel>{
            "trial": 4,
            "wave": 25,
            "count": 12,
            "rank": 2,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(146, <WorshipWaveModel>{
            "trial": 4,
            "wave": 26,
            "count": 35,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(147, <WorshipWaveModel>{
            "trial": 4,
            "wave": 27,
            "count": 20,
            "rank": 2,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(148, <WorshipWaveModel>{
            "trial": 4,
            "wave": 28,
            "count": 70,
            "rank": 1,
            "size": 1,
            "colour": 4
        }),
        new WorshipWaveBase(149, <WorshipWaveModel>{
            "trial": 4,
            "wave": 29,
            "count": 1,
            "rank": 3,
            "size": 4,
            "colour": 5
        }),
        new WorshipWaveBase(150, <WorshipWaveModel>{
            "trial": 5,
            "wave": 0,
            "count": 2,
            "rank": 0,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(151, <WorshipWaveModel>{
            "trial": 5,
            "wave": 1,
            "count": 5,
            "rank": 0,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(152, <WorshipWaveModel>{
            "trial": 5,
            "wave": 2,
            "count": 3,
            "rank": 0,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(153, <WorshipWaveModel>{
            "trial": 5,
            "wave": 3,
            "count": 6,
            "rank": 0,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(154, <WorshipWaveModel>{
            "trial": 5,
            "wave": 4,
            "count": 2,
            "rank": 0,
            "size": 3,
            "colour": 5
        }),
        new WorshipWaveBase(155, <WorshipWaveModel>{
            "trial": 5,
            "wave": 5,
            "count": 2,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(156, <WorshipWaveModel>{
            "trial": 5,
            "wave": 6,
            "count": 10,
            "rank": 0,
            "size": 1,
            "colour": 4
        }),
        new WorshipWaveBase(157, <WorshipWaveModel>{
            "trial": 5,
            "wave": 7,
            "count": 1,
            "rank": 1,
            "size": 2,
            "colour": 5
        }),
        new WorshipWaveBase(158, <WorshipWaveModel>{
            "trial": 5,
            "wave": 8,
            "count": 6,
            "rank": 0,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(159, <WorshipWaveModel>{
            "trial": 5,
            "wave": 9,
            "count": 8,
            "rank": 1,
            "size": 1,
            "colour": 5
        }),
        new WorshipWaveBase(160, <WorshipWaveModel>{
            "trial": 5,
            "wave": 10,
            "count": 18,
            "rank": 0,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(161, <WorshipWaveModel>{
            "trial": 5,
            "wave": 11,
            "count": 10,
            "rank": 1,
            "size": 1,
            "colour": 4
        }),
        new WorshipWaveBase(162, <WorshipWaveModel>{
            "trial": 5,
            "wave": 12,
            "count": 6,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(163, <WorshipWaveModel>{
            "trial": 5,
            "wave": 13,
            "count": 2,
            "rank": 1,
            "size": 3,
            "colour": 3
        }),
        new WorshipWaveBase(164, <WorshipWaveModel>{
            "trial": 5,
            "wave": 14,
            "count": 10,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(165, <WorshipWaveModel>{
            "trial": 5,
            "wave": 15,
            "count": 1,
            "rank": 2,
            "size": 2,
            "colour": 5
        }),
        new WorshipWaveBase(166, <WorshipWaveModel>{
            "trial": 5,
            "wave": 16,
            "count": 30,
            "rank": 0,
            "size": 1,
            "colour": 4
        }),
        new WorshipWaveBase(167, <WorshipWaveModel>{
            "trial": 5,
            "wave": 17,
            "count": 6,
            "rank": 1,
            "size": 3,
            "colour": 5
        }),
        new WorshipWaveBase(168, <WorshipWaveModel>{
            "trial": 5,
            "wave": 18,
            "count": 25,
            "rank": 1,
            "size": 1,
            "colour": 4
        }),
        new WorshipWaveBase(169, <WorshipWaveModel>{
            "trial": 5,
            "wave": 19,
            "count": 1,
            "rank": 2,
            "size": 4,
            "colour": 3
        }),
        new WorshipWaveBase(170, <WorshipWaveModel>{
            "trial": 5,
            "wave": 20,
            "count": 5,
            "rank": 2,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(171, <WorshipWaveModel>{
            "trial": 5,
            "wave": 21,
            "count": 20,
            "rank": 1,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(172, <WorshipWaveModel>{
            "trial": 5,
            "wave": 22,
            "count": 10,
            "rank": 1,
            "size": 2,
            "colour": 4
        }),
        new WorshipWaveBase(173, <WorshipWaveModel>{
            "trial": 5,
            "wave": 23,
            "count": 3,
            "rank": 2,
            "size": 3,
            "colour": 4
        }),
        new WorshipWaveBase(174, <WorshipWaveModel>{
            "trial": 5,
            "wave": 24,
            "count": 27,
            "rank": 1,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(175, <WorshipWaveModel>{
            "trial": 5,
            "wave": 25,
            "count": 12,
            "rank": 2,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(176, <WorshipWaveModel>{
            "trial": 5,
            "wave": 26,
            "count": 35,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(177, <WorshipWaveModel>{
            "trial": 5,
            "wave": 27,
            "count": 20,
            "rank": 2,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(178, <WorshipWaveModel>{
            "trial": 5,
            "wave": 28,
            "count": 70,
            "rank": 1,
            "size": 1,
            "colour": 4
        }),
        new WorshipWaveBase(179, <WorshipWaveModel>{
            "trial": 5,
            "wave": 29,
            "count": 1,
            "rank": 3,
            "size": 4,
            "colour": 5
        }),
        new WorshipWaveBase(180, <WorshipWaveModel>{
            "trial": 6,
            "wave": 0,
            "count": 3,
            "rank": 0,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(181, <WorshipWaveModel>{
            "trial": 6,
            "wave": 1,
            "count": 8,
            "rank": 0,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(182, <WorshipWaveModel>{
            "trial": 6,
            "wave": 2,
            "count": 5,
            "rank": 0,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(183, <WorshipWaveModel>{
            "trial": 6,
            "wave": 3,
            "count": 10,
            "rank": 0,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(184, <WorshipWaveModel>{
            "trial": 6,
            "wave": 4,
            "count": 3,
            "rank": 0,
            "size": 3,
            "colour": 5
        }),
        new WorshipWaveBase(185, <WorshipWaveModel>{
            "trial": 6,
            "wave": 5,
            "count": 2,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(186, <WorshipWaveModel>{
            "trial": 6,
            "wave": 6,
            "count": 16,
            "rank": 0,
            "size": 1,
            "colour": 1
        }),
        new WorshipWaveBase(187, <WorshipWaveModel>{
            "trial": 6,
            "wave": 7,
            "count": 2,
            "rank": 1,
            "size": 2,
            "colour": 5
        }),
        new WorshipWaveBase(188, <WorshipWaveModel>{
            "trial": 6,
            "wave": 8,
            "count": 8,
            "rank": 0,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(189, <WorshipWaveModel>{
            "trial": 6,
            "wave": 9,
            "count": 12,
            "rank": 1,
            "size": 1,
            "colour": 5
        }),
        new WorshipWaveBase(190, <WorshipWaveModel>{
            "trial": 6,
            "wave": 10,
            "count": 25,
            "rank": 0,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(191, <WorshipWaveModel>{
            "trial": 6,
            "wave": 11,
            "count": 13,
            "rank": 1,
            "size": 1,
            "colour": 1
        }),
        new WorshipWaveBase(192, <WorshipWaveModel>{
            "trial": 6,
            "wave": 12,
            "count": 7,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(193, <WorshipWaveModel>{
            "trial": 6,
            "wave": 13,
            "count": 3,
            "rank": 1,
            "size": 3,
            "colour": 3
        }),
        new WorshipWaveBase(194, <WorshipWaveModel>{
            "trial": 6,
            "wave": 14,
            "count": 10,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(195, <WorshipWaveModel>{
            "trial": 6,
            "wave": 15,
            "count": 1,
            "rank": 2,
            "size": 2,
            "colour": 5
        }),
        new WorshipWaveBase(196, <WorshipWaveModel>{
            "trial": 6,
            "wave": 16,
            "count": 40,
            "rank": 0,
            "size": 1,
            "colour": 1
        }),
        new WorshipWaveBase(197, <WorshipWaveModel>{
            "trial": 6,
            "wave": 17,
            "count": 6,
            "rank": 1,
            "size": 3,
            "colour": 5
        }),
        new WorshipWaveBase(198, <WorshipWaveModel>{
            "trial": 6,
            "wave": 18,
            "count": 25,
            "rank": 1,
            "size": 1,
            "colour": 1
        }),
        new WorshipWaveBase(199, <WorshipWaveModel>{
            "trial": 6,
            "wave": 19,
            "count": 1,
            "rank": 2,
            "size": 4,
            "colour": 3
        }),
        new WorshipWaveBase(200, <WorshipWaveModel>{
            "trial": 6,
            "wave": 20,
            "count": 5,
            "rank": 2,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(201, <WorshipWaveModel>{
            "trial": 6,
            "wave": 21,
            "count": 20,
            "rank": 1,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(202, <WorshipWaveModel>{
            "trial": 6,
            "wave": 22,
            "count": 10,
            "rank": 1,
            "size": 2,
            "colour": 1
        }),
        new WorshipWaveBase(203, <WorshipWaveModel>{
            "trial": 6,
            "wave": 23,
            "count": 3,
            "rank": 2,
            "size": 3,
            "colour": 4
        }),
        new WorshipWaveBase(204, <WorshipWaveModel>{
            "trial": 6,
            "wave": 24,
            "count": 27,
            "rank": 1,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(205, <WorshipWaveModel>{
            "trial": 6,
            "wave": 25,
            "count": 12,
            "rank": 2,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(206, <WorshipWaveModel>{
            "trial": 6,
            "wave": 26,
            "count": 35,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(207, <WorshipWaveModel>{
            "trial": 6,
            "wave": 27,
            "count": 20,
            "rank": 2,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(208, <WorshipWaveModel>{
            "trial": 6,
            "wave": 28,
            "count": 70,
            "rank": 1,
            "size": 1,
            "colour": 1
        }),
        new WorshipWaveBase(209, <WorshipWaveModel>{
            "trial": 6,
            "wave": 29,
            "count": 1,
            "rank": 3,
            "size": 4,
            "colour": 5
        }),
        new WorshipWaveBase(210, <WorshipWaveModel>{
            "trial": 7,
            "wave": 0,
            "count": 2,
            "rank": 0,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(211, <WorshipWaveModel>{
            "trial": 7,
            "wave": 1,
            "count": 5,
            "rank": 0,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(212, <WorshipWaveModel>{
            "trial": 7,
            "wave": 2,
            "count": 10,
            "rank": 0,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(213, <WorshipWaveModel>{
            "trial": 7,
            "wave": 3,
            "count": 2,
            "rank": 0,
            "size": 2,
            "colour": 1
        }),
        new WorshipWaveBase(214, <WorshipWaveModel>{
            "trial": 7,
            "wave": 4,
            "count": 1,
            "rank": 0,
            "size": 3,
            "colour": 0
        }),
        new WorshipWaveBase(215, <WorshipWaveModel>{
            "trial": 7,
            "wave": 5,
            "count": 2,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(216, <WorshipWaveModel>{
            "trial": 7,
            "wave": 6,
            "count": 18,
            "rank": 0,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(217, <WorshipWaveModel>{
            "trial": 7,
            "wave": 7,
            "count": 3,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(218, <WorshipWaveModel>{
            "trial": 7,
            "wave": 8,
            "count": 9,
            "rank": 0,
            "size": 2,
            "colour": 1
        }),
        new WorshipWaveBase(219, <WorshipWaveModel>{
            "trial": 7,
            "wave": 9,
            "count": 2,
            "rank": 1,
            "size": 3,
            "colour": 0
        }),
        new WorshipWaveBase(220, <WorshipWaveModel>{
            "trial": 7,
            "wave": 10,
            "count": 25,
            "rank": 0,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(221, <WorshipWaveModel>{
            "trial": 7,
            "wave": 11,
            "count": 13,
            "rank": 1,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(222, <WorshipWaveModel>{
            "trial": 7,
            "wave": 12,
            "count": 8,
            "rank": 1,
            "size": 2,
            "colour": 3
        }),
        new WorshipWaveBase(223, <WorshipWaveModel>{
            "trial": 7,
            "wave": 13,
            "count": 4,
            "rank": 1,
            "size": 3,
            "colour": 0
        }),
        new WorshipWaveBase(224, <WorshipWaveModel>{
            "trial": 7,
            "wave": 14,
            "count": 11,
            "rank": 1,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(225, <WorshipWaveModel>{
            "trial": 7,
            "wave": 15,
            "count": 2,
            "rank": 2,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(226, <WorshipWaveModel>{
            "trial": 7,
            "wave": 16,
            "count": 30,
            "rank": 1,
            "size": 1,
            "colour": 0
        }),
        new WorshipWaveBase(227, <WorshipWaveModel>{
            "trial": 7,
            "wave": 17,
            "count": 20,
            "rank": 1,
            "size": 2,
            "colour": 1
        }),
        new WorshipWaveBase(228, <WorshipWaveModel>{
            "trial": 7,
            "wave": 18,
            "count": 32,
            "rank": 1,
            "size": 1,
            "colour": 1
        }),
        new WorshipWaveBase(229, <WorshipWaveModel>{
            "trial": 7,
            "wave": 19,
            "count": 2,
            "rank": 2,
            "size": 3,
            "colour": 1
        }),
        new WorshipWaveBase(230, <WorshipWaveModel>{
            "trial": 7,
            "wave": 20,
            "count": 5,
            "rank": 2,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(231, <WorshipWaveModel>{
            "trial": 7,
            "wave": 21,
            "count": 20,
            "rank": 1,
            "size": 1,
            "colour": 3
        }),
        new WorshipWaveBase(232, <WorshipWaveModel>{
            "trial": 7,
            "wave": 22,
            "count": 10,
            "rank": 1,
            "size": 2,
            "colour": 1
        }),
        new WorshipWaveBase(233, <WorshipWaveModel>{
            "trial": 7,
            "wave": 23,
            "count": 3,
            "rank": 2,
            "size": 3,
            "colour": 3
        }),
        new WorshipWaveBase(234, <WorshipWaveModel>{
            "trial": 7,
            "wave": 24,
            "count": 10,
            "rank": 2,
            "size": 2,
            "colour": 1
        }),
        new WorshipWaveBase(235, <WorshipWaveModel>{
            "trial": 7,
            "wave": 25,
            "count": 14,
            "rank": 2,
            "size": 2,
            "colour": 0
        }),
        new WorshipWaveBase(236, <WorshipWaveModel>{
            "trial": 7,
            "wave": 26,
            "count": 30,
            "rank": 1,
            "size": 2,
            "colour": 3
        }),
        new WorshipWaveBase(237, <WorshipWaveModel>{
            "trial": 7,
            "wave": 27,
            "count": 40,
            "rank": 2,
            "size": 1,
            "colour": 1
        }),
        new WorshipWaveBase(238, <WorshipWaveModel>{
            "trial": 7,
            "wave": 28,
            "count": 4,
            "rank": 2,
            "size": 3,
            "colour": 0
        }),
        new WorshipWaveBase(239, <WorshipWaveModel>{
            "trial": 7,
            "wave": 29,
            "count": 1,
            "rank": 2,
            "size": 4,
            "colour": 3
        })    
]
}
