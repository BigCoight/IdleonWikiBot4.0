import { SourceKindEnum } from '../enum/sourceKindEnum';
import { TimelySourceModel } from '../model/timelySourceModel';

export class TimelySourceBase { constructor(public index: number, public data: TimelySourceModel) { } }



export const initTimelySourceRepo = () => {
    return [    
        new TimelySourceBase(0, <TimelySourceModel>{
            "item": "Quest50",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2021",
                "Summer Break 2023",
                "Summer Break 2024",
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.050505050505050504,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(1, <TimelySourceModel>{
            "item": "PremiumGem",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2021",
                "Summer Break 2023",
                "Summer Break 2024",
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.1919191919191919,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(2, <TimelySourceModel>{
            "item": "CardsY11",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2021",
                "Summer Break 2023",
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.015151515151515152,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(3, <TimelySourceModel>{
            "item": "CardsY12",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2021",
                "Summer Break 2023",
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.015151515151515152,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(4, <TimelySourceModel>{
            "item": "Timecandy1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2021",
                "Summer Break 2023",
                "Summer Break 2024",
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.15151515151515152,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(5, <TimelySourceModel>{
            "item": "Timecandy2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2021",
                "Summer Break 2023",
                "Summer Break 2024",
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.050505050505050504,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(6, <TimelySourceModel>{
            "item": "StoneWeb",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2021",
                "Summer Break 2024",
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.020202020202020204,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(7, <TimelySourceModel>{
            "item": "StoneT1eb",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2021",
                "Summer Break 2023",
                "Summer Break 2024",
                "Summer Break 2025"
            ],
            "chance": 0.025252525252525252,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(8, <TimelySourceModel>{
            "item": "StoneAeB",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2021",
                "Summer Break 2023",
                "Summer Break 2024",
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.030303030303030304,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(9, <TimelySourceModel>{
            "item": "CardsY0",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2021"
            ],
            "chance": undefined,
            "quantity": 5,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(10, <TimelySourceModel>{
            "item": "CardsY1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2021"
            ],
            "chance": undefined,
            "quantity": 5,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(11, <TimelySourceModel>{
            "item": "CardsY2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2021"
            ],
            "chance": undefined,
            "quantity": 5,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(12, <TimelySourceModel>{
            "item": "CardsY3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2021"
            ],
            "chance": undefined,
            "quantity": 5,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(13, <TimelySourceModel>{
            "item": "CardsY4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2021"
            ],
            "chance": undefined,
            "quantity": 5,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(14, <TimelySourceModel>{
            "item": "CardsY5",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2021"
            ],
            "chance": undefined,
            "quantity": 5,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(15, <TimelySourceModel>{
            "item": "CardsY6",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2021"
            ],
            "chance": undefined,
            "quantity": 5,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(16, <TimelySourceModel>{
            "item": "CardsY7",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2021"
            ],
            "chance": undefined,
            "quantity": 5,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(17, <TimelySourceModel>{
            "item": "CardsY8",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2021"
            ],
            "chance": undefined,
            "quantity": 5,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(18, <TimelySourceModel>{
            "item": "CardsY9",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2021"
            ],
            "chance": undefined,
            "quantity": 5,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(19, <TimelySourceModel>{
            "item": "EquipmentHats63",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2021",
                "Summer Break 2023",
                "Summer Break 2024",
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.0010101010101009526,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(20, <TimelySourceModel>{
            "item": "Pearl4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest50",
            "name": "",
            "when": [
                "Summer Break 2021"
            ],
            "chance": 0.050505050505050504,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(21, <TimelySourceModel>{
            "item": "Pearl3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest50",
            "name": "",
            "when": [
                "Summer Break 2021"
            ],
            "chance": 0.24242424242424243,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(22, <TimelySourceModel>{
            "item": "Pearl2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest50",
            "name": "",
            "when": [
                "Summer Break 2021"
            ],
            "chance": 0.40404040404040403,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(23, <TimelySourceModel>{
            "item": "Pearl1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest50",
            "name": "",
            "when": [
                "Summer Break 2021"
            ],
            "chance": 0.303030303030303,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(24, <TimelySourceModel>{
            "item": "CardsY0",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest64",
            "name": "",
            "when": [
                "Giftmas 2021"
            ],
            "chance": 0.05387205387205388,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(25, <TimelySourceModel>{
            "item": "CardsY1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest64",
            "name": "",
            "when": [
                "Giftmas 2021"
            ],
            "chance": 0.05387205387205388,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(26, <TimelySourceModel>{
            "item": "CardsY2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest64",
            "name": "",
            "when": [
                "Giftmas 2021"
            ],
            "chance": 0.05387205387205388,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(27, <TimelySourceModel>{
            "item": "CardsY14",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest64",
            "name": "",
            "when": [
                "Giftmas 2021"
            ],
            "chance": 0.06060606060606061,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(28, <TimelySourceModel>{
            "item": "Pearl4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest64",
            "name": "",
            "when": [
                "Giftmas 2021"
            ],
            "chance": 0.20202020202020202,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(29, <TimelySourceModel>{
            "item": "StoneHelm1b",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest64",
            "name": "",
            "when": [
                "Giftmas 2021"
            ],
            "chance": 0.1111111111111111,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(30, <TimelySourceModel>{
            "item": "StoneT1e",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest64",
            "name": "",
            "when": [
                "Giftmas 2021"
            ],
            "chance": 0.1111111111111111,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(31, <TimelySourceModel>{
            "item": "FoodEvent1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest64",
            "name": "",
            "when": [
                "Giftmas 2021"
            ],
            "chance": 0.06060606060606061,
            "quantity": 25,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(32, <TimelySourceModel>{
            "item": "FoodEvent2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest64",
            "name": "",
            "when": [
                "Giftmas 2021"
            ],
            "chance": 0.06060606060606061,
            "quantity": 25,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(33, <TimelySourceModel>{
            "item": "FoodEvent3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest64",
            "name": "",
            "when": [
                "Giftmas 2021"
            ],
            "chance": 0.06060606060606061,
            "quantity": 25,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(34, <TimelySourceModel>{
            "item": "FoodEvent4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest64",
            "name": "",
            "when": [
                "Giftmas 2021"
            ],
            "chance": 0.06060606060606061,
            "quantity": 25,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(35, <TimelySourceModel>{
            "item": "PremiumGem",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest64",
            "name": "",
            "when": [
                "Giftmas 2021"
            ],
            "chance": 0.1111111111111111,
            "quantity": 5,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(36, <TimelySourceModel>{
            "item": "Quest43",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest42",
            "name": "",
            "when": [
                "Easter 2021",
                "Easter 2022",
                "Current Build 2026"
            ],
            "chance": 0.47474747474747475,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(37, <TimelySourceModel>{
            "item": "Quest44",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest42",
            "name": "",
            "when": [
                "Easter 2021",
                "Easter 2022",
                "Current Build 2026"
            ],
            "chance": 0.09090909090909091,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(38, <TimelySourceModel>{
            "item": "PremiumGem",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest42",
            "name": "",
            "when": [
                "Easter 2021",
                "Easter 2022",
                "Current Build 2026"
            ],
            "chance": 0.15151515151515152,
            "quantity": 4,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(39, <TimelySourceModel>{
            "item": "CardsY8",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest42",
            "name": "",
            "when": [
                "Easter 2021",
                "Easter 2022",
                "Current Build 2026"
            ],
            "chance": 0.045454545454545456,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(40, <TimelySourceModel>{
            "item": "CardsY9",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest42",
            "name": "",
            "when": [
                "Easter 2021",
                "Easter 2022",
                "Current Build 2026"
            ],
            "chance": 0.045454545454545456,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(41, <TimelySourceModel>{
            "item": "Timecandy1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest42",
            "name": "",
            "when": [
                "Easter 2021",
                "Easter 2022",
                "Current Build 2026"
            ],
            "chance": 0.030303030303030304,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(42, <TimelySourceModel>{
            "item": "Timecandy2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest42",
            "name": "",
            "when": [
                "Easter 2021",
                "Easter 2022",
                "Current Build 2026"
            ],
            "chance": 0.010101010101010102,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(43, <TimelySourceModel>{
            "item": "StoneWe",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest42",
            "name": "",
            "when": [
                "Easter 2021",
                "Easter 2022",
                "Current Build 2026"
            ],
            "chance": 0.015151515151515152,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(44, <TimelySourceModel>{
            "item": "StoneTe",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest42",
            "name": "",
            "when": [
                "Easter 2021",
                "Easter 2022",
                "Current Build 2026"
            ],
            "chance": 0.045454545454545456,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(45, <TimelySourceModel>{
            "item": "StoneAe",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest42",
            "name": "",
            "when": [
                "Easter 2021",
                "Easter 2022",
                "Current Build 2026"
            ],
            "chance": 0.04040404040404041,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(46, <TimelySourceModel>{
            "item": "EquipmentHats56",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest42",
            "name": "",
            "when": [
                "Easter 2021",
                "Easter 2022"
            ],
            "chance": undefined,
            "quantity": undefined,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(47, <TimelySourceModel>{
            "item": "Pearl4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest42",
            "name": "",
            "when": [
                "Easter 2022",
                "Current Build 2026"
            ],
            "chance": 0.050505050505050504,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(48, <TimelySourceModel>{
            "item": "PremiumGem",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.1919191919191919,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(49, <TimelySourceModel>{
            "item": "Pearl1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.03367003367003367,
            "quantity": 25,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(50, <TimelySourceModel>{
            "item": "Pearl2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.03367003367003367,
            "quantity": 25,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(51, <TimelySourceModel>{
            "item": "Pearl3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.03367003367003367,
            "quantity": 25,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(52, <TimelySourceModel>{
            "item": "Timecandy1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.15151515151515152,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(53, <TimelySourceModel>{
            "item": "Timecandy2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.050505050505050504,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(54, <TimelySourceModel>{
            "item": "Timecandy3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.04040404040404041,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(55, <TimelySourceModel>{
            "item": "Timecandy4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.010101010101010102,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(56, <TimelySourceModel>{
            "item": "Timecandy5",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.005050505050505051,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(57, <TimelySourceModel>{
            "item": "Pearl4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.09595959595959595,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(58, <TimelySourceModel>{
            "item": "Pearl5",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.04040404040404041,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(59, <TimelySourceModel>{
            "item": "ResetCompleted",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.0010101010101009526,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(60, <TimelySourceModel>{
            "item": "ResetCompletedS",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.0010101010101010962,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(61, <TimelySourceModel>{
            "item": "ResetBox",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.0010101010101009526,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(62, <TimelySourceModel>{
            "item": "ClassSwap",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.0010101010101010962,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(63, <TimelySourceModel>{
            "item": "EquipmentHats56",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.0010101010101009526,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(64, <TimelySourceModel>{
            "item": "EquipmentHats32",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.0010101010101009526,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(65, <TimelySourceModel>{
            "item": "EquipmentHats38",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.0010101010101010962,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(66, <TimelySourceModel>{
            "item": "FoodEvent2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.013131313131313103,
            "quantity": 25,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(67, <TimelySourceModel>{
            "item": "FoodEvent4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.020202020202020204,
            "quantity": 25,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(68, <TimelySourceModel>{
            "item": "FoodG1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.03838383838383838,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(69, <TimelySourceModel>{
            "item": "FoodG2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.03838383838383838,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(70, <TimelySourceModel>{
            "item": "FoodG3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.03838383838383838,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(71, <TimelySourceModel>{
            "item": "FoodG4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.03838383838383838,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(72, <TimelySourceModel>{
            "item": "FoodG5",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.03838383838383838,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(73, <TimelySourceModel>{
            "item": "CardsY0",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.008417508417508417,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(74, <TimelySourceModel>{
            "item": "CardsY1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.008417508417508417,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(75, <TimelySourceModel>{
            "item": "CardsY2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.008417508417508417,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(76, <TimelySourceModel>{
            "item": "CardsY3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.008417508417508417,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(77, <TimelySourceModel>{
            "item": "CardsY4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.008417508417508417,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(78, <TimelySourceModel>{
            "item": "CardsY5",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.008417508417508417,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(79, <TimelySourceModel>{
            "item": "CardsY16",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.015151515151515152,
            "quantity": 2,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(80, <TimelySourceModel>{
            "item": "CardsY17",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": 0.015151515151515152,
            "quantity": 2,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(81, <TimelySourceModel>{
            "item": "EquipmentNametag5",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest75",
            "name": "",
            "when": [
                "Spring Splendor 2023"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(82, <TimelySourceModel>{
            "item": "PremiumGem",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest70",
            "name": "",
            "when": [
                "iOS Release 2022"
            ],
            "chance": 0.44488888888888883,
            "quantity": 2,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(83, <TimelySourceModel>{
            "item": "Quest71",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest70",
            "name": "",
            "when": [
                "iOS Release 2022"
            ],
            "chance": 0.17188888888888887,
            "quantity": 2,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(84, <TimelySourceModel>{
            "item": "Timecandy1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest70",
            "name": "",
            "when": [
                "iOS Release 2022"
            ],
            "chance": 0.09100000000000001,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(85, <TimelySourceModel>{
            "item": "Timecandy3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest70",
            "name": "",
            "when": [
                "iOS Release 2022"
            ],
            "chance": 0.07077777777777777,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(86, <TimelySourceModel>{
            "item": "Timecandy2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest70",
            "name": "",
            "when": [
                "iOS Release 2022"
            ],
            "chance": 0.04044444444444445,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(87, <TimelySourceModel>{
            "item": "Pearl4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest70",
            "name": "",
            "when": [
                "iOS Release 2022"
            ],
            "chance": 0.04044444444444445,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(88, <TimelySourceModel>{
            "item": "Pearl5",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest70",
            "name": "",
            "when": [
                "iOS Release 2022"
            ],
            "chance": 0.04044444444444445,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(89, <TimelySourceModel>{
            "item": "StoneWeb",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest70",
            "name": "",
            "when": [
                "iOS Release 2022"
            ],
            "chance": 0.015166666666666667,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(90, <TimelySourceModel>{
            "item": "StoneT1eb",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest70",
            "name": "",
            "when": [
                "iOS Release 2022"
            ],
            "chance": 0.030333333333333334,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(91, <TimelySourceModel>{
            "item": "StoneAeB",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest70",
            "name": "",
            "when": [
                "iOS Release 2022"
            ],
            "chance": 0.055611111111111104,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(92, <TimelySourceModel>{
            "item": "CardsY0",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest70",
            "name": "",
            "when": [
                "iOS Release 2022"
            ],
            "chance": undefined,
            "quantity": 5,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(93, <TimelySourceModel>{
            "item": "CardsY1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest70",
            "name": "",
            "when": [
                "iOS Release 2022"
            ],
            "chance": undefined,
            "quantity": 5,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(94, <TimelySourceModel>{
            "item": "CardsY2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest70",
            "name": "",
            "when": [
                "iOS Release 2022"
            ],
            "chance": undefined,
            "quantity": 5,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(95, <TimelySourceModel>{
            "item": "CardsY3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest70",
            "name": "",
            "when": [
                "iOS Release 2022"
            ],
            "chance": undefined,
            "quantity": 5,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(96, <TimelySourceModel>{
            "item": "CardsY4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest70",
            "name": "",
            "when": [
                "iOS Release 2022"
            ],
            "chance": undefined,
            "quantity": 5,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(97, <TimelySourceModel>{
            "item": "CardsY5",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest70",
            "name": "",
            "when": [
                "iOS Release 2022"
            ],
            "chance": undefined,
            "quantity": 5,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(98, <TimelySourceModel>{
            "item": "CardsY6",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest70",
            "name": "",
            "when": [
                "iOS Release 2022"
            ],
            "chance": undefined,
            "quantity": 5,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(99, <TimelySourceModel>{
            "item": "CardsY7",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest70",
            "name": "",
            "when": [
                "iOS Release 2022"
            ],
            "chance": undefined,
            "quantity": 5,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(100, <TimelySourceModel>{
            "item": "CardsY8",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest70",
            "name": "",
            "when": [
                "iOS Release 2022"
            ],
            "chance": undefined,
            "quantity": 5,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(101, <TimelySourceModel>{
            "item": "CardsY9",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest70",
            "name": "",
            "when": [
                "iOS Release 2022"
            ],
            "chance": undefined,
            "quantity": 5,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(102, <TimelySourceModel>{
            "item": "EquipmentHats75",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest70",
            "name": "",
            "when": [
                "iOS Release 2022"
            ],
            "chance": undefined,
            "quantity": undefined,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(103, <TimelySourceModel>{
            "item": "Pearl1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2023",
                "Summer Break 2024",
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.03367003367003367,
            "quantity": 10,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(104, <TimelySourceModel>{
            "item": "Pearl2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2023",
                "Summer Break 2024",
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.03367003367003367,
            "quantity": 10,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(105, <TimelySourceModel>{
            "item": "Pearl3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2023",
                "Summer Break 2024",
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.03367003367003367,
            "quantity": 10,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(106, <TimelySourceModel>{
            "item": "Timecandy3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2023",
                "Summer Break 2024",
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.04040404040404041,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(107, <TimelySourceModel>{
            "item": "Timecandy4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2023",
                "Summer Break 2024",
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.010101010101010102,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(108, <TimelySourceModel>{
            "item": "Timecandy5",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2023",
                "Summer Break 2024",
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.005050505050505051,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(109, <TimelySourceModel>{
            "item": "Pearl4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2023",
                "Summer Break 2024",
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.010101010101010102,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(110, <TimelySourceModel>{
            "item": "Pearl5",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2023",
                "Summer Break 2024",
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.010101010101010102,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(111, <TimelySourceModel>{
            "item": "ResetCompleted",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2023"
            ],
            "chance": 0.0010101010101009526,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(112, <TimelySourceModel>{
            "item": "ResetCompletedS",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2023",
                "Summer Break 2024"
            ],
            "chance": 0.0010000000000000141,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(113, <TimelySourceModel>{
            "item": "ResetBox",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2023"
            ],
            "chance": 0.0010101010101009526,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(114, <TimelySourceModel>{
            "item": "ClassSwap",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2023"
            ],
            "chance": 0.0010101010101010962,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(115, <TimelySourceModel>{
            "item": "EquipmentHats47",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2023"
            ],
            "chance": 0.0010101010101009526,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(116, <TimelySourceModel>{
            "item": "EquipmentHats37",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2023"
            ],
            "chance": 0.0010101010101009526,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(117, <TimelySourceModel>{
            "item": "FoodG1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2023",
                "Summer Break 2024",
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.016835016835016835,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(118, <TimelySourceModel>{
            "item": "FoodG2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2023",
                "Summer Break 2024",
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.016835016835016835,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(119, <TimelySourceModel>{
            "item": "FoodG3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2023",
                "Summer Break 2024",
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.016835016835016835,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(120, <TimelySourceModel>{
            "item": "FoodG4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2023",
                "Summer Break 2024",
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.016835016835016835,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(121, <TimelySourceModel>{
            "item": "FoodG5",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2023",
                "Summer Break 2024",
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.016835016835016835,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(122, <TimelySourceModel>{
            "item": "EquipmentNametag8",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2023",
                "Summer Break 2024",
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.00020202020202016182,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(123, <TimelySourceModel>{
            "item": "PremiumGem",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Falloween 2023",
                "Halloween 2026"
            ],
            "chance": 0.1919191919191919,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(124, <TimelySourceModel>{
            "item": "Pearl1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Falloween 2023",
                "Halloween 2026"
            ],
            "chance": 0.016835016835016835,
            "quantity": 25,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(125, <TimelySourceModel>{
            "item": "Pearl2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Falloween 2023",
                "Halloween 2026"
            ],
            "chance": 0.016835016835016835,
            "quantity": 25,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(126, <TimelySourceModel>{
            "item": "Pearl3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Falloween 2023",
                "Halloween 2026"
            ],
            "chance": 0.016835016835016835,
            "quantity": 25,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(127, <TimelySourceModel>{
            "item": "Gfoodcoupon",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Falloween 2023",
                "Halloween 2026"
            ],
            "chance": 0.06060606060606061,
            "quantity": 5,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(128, <TimelySourceModel>{
            "item": "Timecandy1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Falloween 2023",
                "Halloween 2026"
            ],
            "chance": 0.1414141414141414,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(129, <TimelySourceModel>{
            "item": "Timecandy2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Falloween 2023",
                "Halloween 2026"
            ],
            "chance": 0.050505050505050504,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(130, <TimelySourceModel>{
            "item": "Timecandy3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Falloween 2023",
                "Halloween 2026"
            ],
            "chance": 0.04040404040404041,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(131, <TimelySourceModel>{
            "item": "Timecandy4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Falloween 2023",
                "Halloween 2026"
            ],
            "chance": 0.010101010101010102,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(132, <TimelySourceModel>{
            "item": "Timecandy5",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Falloween 2023",
                "Halloween 2026"
            ],
            "chance": 0.005050505050505051,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(133, <TimelySourceModel>{
            "item": "Pearl4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Falloween 2023",
                "Halloween 2026"
            ],
            "chance": 0.09595959595959595,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(134, <TimelySourceModel>{
            "item": "Pearl5",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Falloween 2023",
                "Halloween 2026"
            ],
            "chance": 0.04040404040404041,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(135, <TimelySourceModel>{
            "item": "ResetCompleted",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Falloween 2023",
                "Halloween 2026"
            ],
            "chance": 0.0010101010101009526,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(136, <TimelySourceModel>{
            "item": "ResetCompletedS",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Falloween 2023",
                "Halloween 2026"
            ],
            "chance": 0.0010101010101010962,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(137, <TimelySourceModel>{
            "item": "ResetBox",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Falloween 2023",
                "Halloween 2026"
            ],
            "chance": 0.0010101010101009526,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(138, <TimelySourceModel>{
            "item": "ClassSwap",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Falloween 2023",
                "Halloween 2026"
            ],
            "chance": 0.0010101010101010962,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(139, <TimelySourceModel>{
            "item": "EquipmentHats31",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Falloween 2023"
            ],
            "chance": 0.0007070707070706382,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(140, <TimelySourceModel>{
            "item": "EquipmentHats32",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Falloween 2023"
            ],
            "chance": 0.0007070707070707817,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(141, <TimelySourceModel>{
            "item": "EquipmentHats85",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Falloween 2023",
                "Halloween 2026"
            ],
            "chance": 0.0010101010101009526,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(142, <TimelySourceModel>{
            "item": "EquipmentHats86",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Falloween 2023",
                "Halloween 2026"
            ],
            "chance": 0.0010101010101009526,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(143, <TimelySourceModel>{
            "item": "EquipmentHats87",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Falloween 2023",
                "Halloween 2026"
            ],
            "chance": 0.0010101010101010962,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(144, <TimelySourceModel>{
            "item": "EquipmentHats88",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Falloween 2023",
                "Halloween 2026"
            ],
            "chance": 0.0010101010101010962,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(145, <TimelySourceModel>{
            "item": "ExpBalloon1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Falloween 2023",
                "Halloween 2026"
            ],
            "chance": 0.10101010101010101,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(146, <TimelySourceModel>{
            "item": "ExpBalloon2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Falloween 2023",
                "Halloween 2026"
            ],
            "chance": 0.010101010101010102,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(147, <TimelySourceModel>{
            "item": "ExpBalloon3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Falloween 2023",
                "Halloween 2026"
            ],
            "chance": 0.010101010101010102,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(148, <TimelySourceModel>{
            "item": "CardsY18",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Falloween 2023",
                "Halloween 2026"
            ],
            "chance": 0.08080808080808081,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(149, <TimelySourceModel>{
            "item": "EquipmentNametag9",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Falloween 2023"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(150, <TimelySourceModel>{
            "item": "PremiumGem",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025",
                "Anniversary 2026"
            ],
            "chance": 0.1919191919191919,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(151, <TimelySourceModel>{
            "item": "FoodG13",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025",
                "Anniversary 2026"
            ],
            "chance": 0.10101010101010101,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(152, <TimelySourceModel>{
            "item": "Timecandy6",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025",
                "Anniversary 2026"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(153, <TimelySourceModel>{
            "item": "Timecandy1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025",
                "Anniversary 2026"
            ],
            "chance": 0.1505050505050505,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(154, <TimelySourceModel>{
            "item": "Timecandy2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025",
                "Anniversary 2026"
            ],
            "chance": 0.06060606060606061,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(155, <TimelySourceModel>{
            "item": "Timecandy3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025",
                "Anniversary 2026"
            ],
            "chance": 0.03535353535353535,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(156, <TimelySourceModel>{
            "item": "Timecandy4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025",
                "Anniversary 2026"
            ],
            "chance": 0.0070707070707071,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(157, <TimelySourceModel>{
            "item": "Timecandy5",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025",
                "Anniversary 2026"
            ],
            "chance": 0.0030303030303030017,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(158, <TimelySourceModel>{
            "item": "Quest76",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024"
            ],
            "chance": 0.025252525252525252,
            "quantity": 3,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(159, <TimelySourceModel>{
            "item": "EquipmentHats108",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2026"
            ],
            "chance": 0.0010101010101009526,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(160, <TimelySourceModel>{
            "item": "Ht",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025"
            ],
            "chance": 0.0030303030303030017,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(161, <TimelySourceModel>{
            "item": "ResetCompletedS",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(162, <TimelySourceModel>{
            "item": "EquipmentHats75",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(163, <TimelySourceModel>{
            "item": "EquipmentHats37",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024"
            ],
            "chance": 0.0010101010101009526,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(164, <TimelySourceModel>{
            "item": "EquipmentHats33",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(165, <TimelySourceModel>{
            "item": "EquipmentHats34",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(166, <TimelySourceModel>{
            "item": "EquipmentHats51",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(167, <TimelySourceModel>{
            "item": "EquipmentHats49",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(168, <TimelySourceModel>{
            "item": "EquipmentHats46",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024"
            ],
            "chance": 0.0010101010101009526,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(169, <TimelySourceModel>{
            "item": "Gfoodcoupon",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025",
                "Anniversary 2026"
            ],
            "chance": 0.06060606060606061,
            "quantity": 2,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(170, <TimelySourceModel>{
            "item": "FoodEvent4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025",
                "Anniversary 2026"
            ],
            "chance": 0.050505050505050504,
            "quantity": 10,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(171, <TimelySourceModel>{
            "item": "FoodEvent2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025",
                "Anniversary 2026"
            ],
            "chance": 0.050505050505050504,
            "quantity": 10,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(172, <TimelySourceModel>{
            "item": "Pearl1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025",
                "Anniversary 2026"
            ],
            "chance": 0.050505050505050504,
            "quantity": 10,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(173, <TimelySourceModel>{
            "item": "Pearl4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025",
                "Anniversary 2026"
            ],
            "chance": 0.010101010101010102,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(174, <TimelySourceModel>{
            "item": "Pearl5",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025",
                "Anniversary 2026"
            ],
            "chance": 0.010101010101010102,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(175, <TimelySourceModel>{
            "item": "FoodG1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025"
            ],
            "chance": 0.018518518518518517,
            "quantity": undefined,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(176, <TimelySourceModel>{
            "item": "FoodG2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025"
            ],
            "chance": 0.018518518518518517,
            "quantity": undefined,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(177, <TimelySourceModel>{
            "item": "FoodG3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025"
            ],
            "chance": 0.018518518518518517,
            "quantity": undefined,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(178, <TimelySourceModel>{
            "item": "FoodG4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025"
            ],
            "chance": 0.018518518518518517,
            "quantity": undefined,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(179, <TimelySourceModel>{
            "item": "FoodG5",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025"
            ],
            "chance": 0.018518518518518517,
            "quantity": undefined,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(180, <TimelySourceModel>{
            "item": "FoodG6",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025"
            ],
            "chance": 0.018518518518518517,
            "quantity": undefined,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(181, <TimelySourceModel>{
            "item": "CardsY6",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025",
                "Anniversary 2026"
            ],
            "chance": 0.011363636363636364,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(182, <TimelySourceModel>{
            "item": "CardsY7",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025",
                "Anniversary 2026"
            ],
            "chance": 0.011363636363636364,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(183, <TimelySourceModel>{
            "item": "CardsY8",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025",
                "Anniversary 2026"
            ],
            "chance": 0.011363636363636364,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(184, <TimelySourceModel>{
            "item": "CardsY9",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025",
                "Anniversary 2026"
            ],
            "chance": 0.011363636363636364,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(185, <TimelySourceModel>{
            "item": "CardsY10",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025"
            ],
            "chance": 0.004419191919191919,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(186, <TimelySourceModel>{
            "item": "CardsY11",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025"
            ],
            "chance": 0.004419191919191919,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(187, <TimelySourceModel>{
            "item": "CardsY12",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025"
            ],
            "chance": 0.004419191919191919,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(188, <TimelySourceModel>{
            "item": "CardsY13",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024",
                "Anniversary 2025"
            ],
            "chance": 0.004419191919191919,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(189, <TimelySourceModel>{
            "item": "CardsY16",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024"
            ],
            "chance": 0.015151515151515152,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(190, <TimelySourceModel>{
            "item": "CardsY17",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024"
            ],
            "chance": 0.015151515151515152,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(191, <TimelySourceModel>{
            "item": "EquipmentNametag10",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2024"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(192, <TimelySourceModel>{
            "item": "Quest88",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2024",
                "Summer Break 2025"
            ],
            "chance": 0.010101010101010102,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(193, <TimelySourceModel>{
            "item": "FoodG13",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2024",
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.10101010101010101,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(194, <TimelySourceModel>{
            "item": "Quest76",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2024"
            ],
            "chance": 0.024999999999999998,
            "quantity": 2,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(195, <TimelySourceModel>{
            "item": "Ht",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2024",
                "Summer Break 2025"
            ],
            "chance": 0.0020202020202019773,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(196, <TimelySourceModel>{
            "item": "EquipmentHats48",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2024"
            ],
            "chance": 0.0010000000000000141,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(197, <TimelySourceModel>{
            "item": "EquipmentHats110",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2024",
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(198, <TimelySourceModel>{
            "item": "Gfoodcoupon",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2024",
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.06060606060606061,
            "quantity": 2,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(199, <TimelySourceModel>{
            "item": "FoodG6",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2024",
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.016835016835016835,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(200, <TimelySourceModel>{
            "item": "Quest89",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest88",
            "name": "",
            "when": [
                "Summer Break 2024",
                "Summer Break 2025",
                "Summer Break 2026",
                "Current Build 2026"
            ],
            "chance": 1,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(201, <TimelySourceModel>{
            "item": "Timecandy5",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest88",
            "name": "",
            "when": [
                "Summer Break 2024"
            ],
            "chance": 0.08080808080808081,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(202, <TimelySourceModel>{
            "item": "Timecandy6",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest88",
            "name": "",
            "when": [
                "Summer Break 2024"
            ],
            "chance": 0.020202020202020204,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(203, <TimelySourceModel>{
            "item": "Timecandy9",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest88",
            "name": "",
            "when": [
                "Summer Break 2024"
            ],
            "chance": 0.050505050505050504,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(204, <TimelySourceModel>{
            "item": "ExpBalloon2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest88",
            "name": "",
            "when": [
                "Summer Break 2024"
            ],
            "chance": 0.050505050505050504,
            "quantity": 4,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(205, <TimelySourceModel>{
            "item": "ExpBalloon3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest88",
            "name": "",
            "when": [
                "Summer Break 2024"
            ],
            "chance": 0.050505050505050504,
            "quantity": 3,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(206, <TimelySourceModel>{
            "item": "EquipmentRingsChat1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest88",
            "name": "",
            "when": [
                "Summer Break 2024"
            ],
            "chance": 0.010101010101010102,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(207, <TimelySourceModel>{
            "item": "EquipmentRingsChat2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest88",
            "name": "",
            "when": [
                "Summer Break 2024"
            ],
            "chance": 0.010101010101010102,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(208, <TimelySourceModel>{
            "item": "EquipmentRingsChat3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest88",
            "name": "",
            "when": [
                "Summer Break 2024"
            ],
            "chance": 0.010101010101010102,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(209, <TimelySourceModel>{
            "item": "EquipmentRingsChat4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest88",
            "name": "",
            "when": [
                "Summer Break 2024"
            ],
            "chance": 0.010101010101010102,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(210, <TimelySourceModel>{
            "item": "EquipmentRingsChat5",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest88",
            "name": "",
            "when": [
                "Summer Break 2024"
            ],
            "chance": 0.010101010101010102,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(211, <TimelySourceModel>{
            "item": "EquipmentRingsChat6",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest88",
            "name": "",
            "when": [
                "Summer Break 2024"
            ],
            "chance": 0.010101010101010102,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(212, <TimelySourceModel>{
            "item": "EquipmentNametag12",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest88",
            "name": "",
            "when": [
                "Summer Break 2024"
            ],
            "chance": 0.010101010101010102,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(213, <TimelySourceModel>{
            "item": "EquipmentNametag5",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest88",
            "name": "",
            "when": [
                "Summer Break 2024"
            ],
            "chance": 0.010101010101010102,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(214, <TimelySourceModel>{
            "item": "EquipmentNametag11",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest88",
            "name": "",
            "when": [
                "Summer Break 2024"
            ],
            "chance": 0.010101010101010102,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(215, <TimelySourceModel>{
            "item": "EquipmentHats75",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest88",
            "name": "",
            "when": [
                "Summer Break 2024"
            ],
            "chance": 0.010101010101010102,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(216, <TimelySourceModel>{
            "item": "Quest91",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.0019191919191919207,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(217, <TimelySourceModel>{
            "item": "PremiumGem",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.18999999999999997,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(218, <TimelySourceModel>{
            "item": "FoodG13",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.03166666666666666,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(219, <TimelySourceModel>{
            "item": "FoodG1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.03958333333333333,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(220, <TimelySourceModel>{
            "item": "FoodG2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.03958333333333333,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(221, <TimelySourceModel>{
            "item": "FoodG3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.03958333333333333,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(222, <TimelySourceModel>{
            "item": "FoodG4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.03958333333333333,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(223, <TimelySourceModel>{
            "item": "Timecandy1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.09,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(224, <TimelySourceModel>{
            "item": "Timecandy2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.045,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(225, <TimelySourceModel>{
            "item": "Timecandy3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.02,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(226, <TimelySourceModel>{
            "item": "Timecandy4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.007000000000000029,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(227, <TimelySourceModel>{
            "item": "Timecandy5",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.0029999999999999714,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(228, <TimelySourceModel>{
            "item": "ExpBalloon1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.024999999999999998,
            "quantity": 2,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(229, <TimelySourceModel>{
            "item": "EquipmentHats109",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.0010000000000000141,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(230, <TimelySourceModel>{
            "item": "Ht",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.0019999999999999575,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(231, <TimelySourceModel>{
            "item": "ResetCompletedS",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.0010000000000000141,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(232, <TimelySourceModel>{
            "item": "EquipmentHats111",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.0010000000000000141,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(233, <TimelySourceModel>{
            "item": "EquipmentHats85",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.0010000000000000141,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(234, <TimelySourceModel>{
            "item": "EquipmentNametag14",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.0019999999999999575,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(235, <TimelySourceModel>{
            "item": "Gfoodcoupon",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.0019999999999999575,
            "quantity": 2,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(236, <TimelySourceModel>{
            "item": "CardsY0",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.03333333333333333,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(237, <TimelySourceModel>{
            "item": "CardsY1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.03333333333333333,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(238, <TimelySourceModel>{
            "item": "CardsY2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.03333333333333333,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(239, <TimelySourceModel>{
            "item": "CardsY14",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.02,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(240, <TimelySourceModel>{
            "item": "FoodEvent1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.024999999999999998,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(241, <TimelySourceModel>{
            "item": "FoodEvent2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.024999999999999998,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(242, <TimelySourceModel>{
            "item": "FoodEvent3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.024999999999999998,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(243, <TimelySourceModel>{
            "item": "FoodEvent4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.024999999999999998,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(244, <TimelySourceModel>{
            "item": "StoneHelm1b",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.03,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(245, <TimelySourceModel>{
            "item": "StoneT1e",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.03,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(246, <TimelySourceModel>{
            "item": "StoneZ4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest92",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.02,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(247, <TimelySourceModel>{
            "item": "Quest89",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest91",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.1717171717171717,
            "quantity": 2,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(248, <TimelySourceModel>{
            "item": "Timecandy5",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest91",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.08080808080808081,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(249, <TimelySourceModel>{
            "item": "Timecandy6",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest91",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.020202020202020204,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(250, <TimelySourceModel>{
            "item": "Timecandy9",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest91",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.050505050505050504,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(251, <TimelySourceModel>{
            "item": "ExpBalloon2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest91",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.050505050505050504,
            "quantity": 4,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(252, <TimelySourceModel>{
            "item": "ExpBalloon3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest91",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.050505050505050504,
            "quantity": 3,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(253, <TimelySourceModel>{
            "item": "EquipmentNametag15",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.011388888888888952,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(254, <TimelySourceModel>{
            "item": "InvStorageH",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Giftmas 2024"
            ],
            "chance": 0.03722222222222216,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(255, <TimelySourceModel>{
            "item": "Pearl5",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Giftmas 2024",
                "Valenslimes Day 2025",
                "Anniversary 2025"
            ],
            "chance": 0.3215,
            "quantity": 3,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(256, <TimelySourceModel>{
            "item": "PremiumGem",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest40",
            "name": "",
            "when": [
                "Valenslimes Day 2025",
                "Valenslimes Day 2026"
            ],
            "chance": 0.18811881188118812,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(257, <TimelySourceModel>{
            "item": "Pearl2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest40",
            "name": "",
            "when": [
                "Valenslimes Day 2025",
                "Valenslimes Day 2026"
            ],
            "chance": 0.06930693069306931,
            "quantity": 25,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(258, <TimelySourceModel>{
            "item": "Pearl1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest40",
            "name": "",
            "when": [
                "Valenslimes Day 2025",
                "Valenslimes Day 2026"
            ],
            "chance": 0.07920792079207921,
            "quantity": 25,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(259, <TimelySourceModel>{
            "item": "Timecandy1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest40",
            "name": "",
            "when": [
                "Valenslimes Day 2025",
                "Valenslimes Day 2026"
            ],
            "chance": 0.1188118811881188,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(260, <TimelySourceModel>{
            "item": "Timecandy2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest40",
            "name": "",
            "when": [
                "Valenslimes Day 2025",
                "Valenslimes Day 2026"
            ],
            "chance": 0.039603960396039604,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(261, <TimelySourceModel>{
            "item": "Timecandy3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest40",
            "name": "",
            "when": [
                "Valenslimes Day 2025",
                "Valenslimes Day 2026"
            ],
            "chance": 0.034653465346534656,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(262, <TimelySourceModel>{
            "item": "Timecandy4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest40",
            "name": "",
            "when": [
                "Valenslimes Day 2025",
                "Valenslimes Day 2026"
            ],
            "chance": 0.0069306930693069585,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(263, <TimelySourceModel>{
            "item": "Timecandy5",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest40",
            "name": "",
            "when": [
                "Valenslimes Day 2025",
                "Valenslimes Day 2026"
            ],
            "chance": 0.002970297029702942,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(264, <TimelySourceModel>{
            "item": "EquipmentHats51",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest40",
            "name": "",
            "when": [
                "Valenslimes Day 2025",
                "Valenslimes Day 2026"
            ],
            "chance": 0.0009900990099010042,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(265, <TimelySourceModel>{
            "item": "EquipmentHats113",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest40",
            "name": "",
            "when": [
                "Valenslimes Day 2025"
            ],
            "chance": 0.0009900990099010042,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(266, <TimelySourceModel>{
            "item": "EquipmentHatsBeg1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest40",
            "name": "",
            "when": [
                "Valenslimes Day 2025"
            ],
            "chance": 0.0009900990099009337,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(267, <TimelySourceModel>{
            "item": "EquipmentHats47",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest40",
            "name": "",
            "when": [
                "Valenslimes Day 2025",
                "Valenslimes Day 2026"
            ],
            "chance": 0.0009900990099010042,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(268, <TimelySourceModel>{
            "item": "EquipmentHats34",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest40",
            "name": "",
            "when": [
                "Valenslimes Day 2025"
            ],
            "chance": 0.0009900990099010042,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(269, <TimelySourceModel>{
            "item": "Pearl4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest40",
            "name": "",
            "when": [
                "Valenslimes Day 2025",
                "Valenslimes Day 2026"
            ],
            "chance": 0.10891089108910891,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(270, <TimelySourceModel>{
            "item": "Pearl6",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest40",
            "name": "",
            "when": [
                "Valenslimes Day 2025",
                "Valenslimes Day 2026"
            ],
            "chance": 0.009900990099009901,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(271, <TimelySourceModel>{
            "item": "Quest39",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest40",
            "name": "",
            "when": [
                "Valenslimes Day 2025"
            ],
            "chance": 0.12871287128712872,
            "quantity": 10,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(272, <TimelySourceModel>{
            "item": "Quest71",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest40",
            "name": "",
            "when": [
                "Valenslimes Day 2025",
                "Valenslimes Day 2026"
            ],
            "chance": 0.009900990099009901,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(273, <TimelySourceModel>{
            "item": "FoodEvent5",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest40",
            "name": "",
            "when": [
                "Valenslimes Day 2025",
                "Valenslimes Day 2026"
            ],
            "chance": 0.027227722772277228,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(274, <TimelySourceModel>{
            "item": "FoodEvent6",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest40",
            "name": "",
            "when": [
                "Valenslimes Day 2025",
                "Valenslimes Day 2026"
            ],
            "chance": 0.027227722772277228,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(275, <TimelySourceModel>{
            "item": "FoodEvent7",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest40",
            "name": "",
            "when": [
                "Valenslimes Day 2025",
                "Valenslimes Day 2026"
            ],
            "chance": 0.027227722772277228,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(276, <TimelySourceModel>{
            "item": "FoodEvent8",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest40",
            "name": "",
            "when": [
                "Valenslimes Day 2025",
                "Valenslimes Day 2026"
            ],
            "chance": 0.027227722772277228,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(277, <TimelySourceModel>{
            "item": "CardsY4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest40",
            "name": "",
            "when": [
                "Valenslimes Day 2025",
                "Valenslimes Day 2026"
            ],
            "chance": 0.019801980198019802,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(278, <TimelySourceModel>{
            "item": "CardsY15",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest40",
            "name": "",
            "when": [
                "Valenslimes Day 2025",
                "Valenslimes Day 2026"
            ],
            "chance": 0.0297029702970297,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(279, <TimelySourceModel>{
            "item": "CardsY5",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest40",
            "name": "",
            "when": [
                "Valenslimes Day 2025",
                "Valenslimes Day 2026"
            ],
            "chance": 0.039603960396039604,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(280, <TimelySourceModel>{
            "item": "EquipmentCape8",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest40",
            "name": "",
            "when": [
                "Valenslimes Day 2025"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(281, <TimelySourceModel>{
            "item": "EquipmentNametag16",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Valenslimes Day 2025",
                "Valenslimes Day 2026"
            ],
            "chance": 0.01962,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(282, <TimelySourceModel>{
            "item": "InvStorageL",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Valenslimes Day 2025"
            ],
            "chance": 0.06086111111111118,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(283, <TimelySourceModel>{
            "item": "Timecandy1",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Valenslimes Day 2025",
                "Anniversary 2025"
            ],
            "chance": 0.47069000000000005,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(284, <TimelySourceModel>{
            "item": "ExpBalloon2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2025",
                "Anniversary 2026"
            ],
            "chance": 0.008754208754208759,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(285, <TimelySourceModel>{
            "item": "EquipmentHats115",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2025",
                "Anniversary 2026"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(286, <TimelySourceModel>{
            "item": "EquipmentHats24",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2025"
            ],
            "chance": 0.0010101010101009526,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(287, <TimelySourceModel>{
            "item": "EquipmentHats47",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2025"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(288, <TimelySourceModel>{
            "item": "EquipmentHats117",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2025",
                "Anniversary 2026"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(289, <TimelySourceModel>{
            "item": "EquipmentHats116",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2025",
                "Anniversary 2026"
            ],
            "chance": 0.0010101010101009526,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(290, <TimelySourceModel>{
            "item": "CardsY19",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2025",
                "Anniversary 2026"
            ],
            "chance": 0.030303030303030304,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(291, <TimelySourceModel>{
            "item": "EquipmentNametag18",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2025"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(292, <TimelySourceModel>{
            "item": "EquipmentNametag17",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Anniversary 2025"
            ],
            "chance": 0.01803,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(293, <TimelySourceModel>{
            "item": "InvBag112",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Anniversary 2025"
            ],
            "chance": 0.02452,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(294, <TimelySourceModel>{
            "item": "Quest71",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.027272727272727303,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(295, <TimelySourceModel>{
            "item": "EquipmentHats46",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(296, <TimelySourceModel>{
            "item": "EquipmentHats120",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(297, <TimelySourceModel>{
            "item": "EquipmentHats121",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": 0.0018181818181818154,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(298, <TimelySourceModel>{
            "item": "EquipmentNametag21",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2025",
                "Summer Break 2026"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(299, <TimelySourceModel>{
            "item": "EquipmentNametag20",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Summer Break 2025"
            ],
            "chance": 0.011080000000000001,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(300, <TimelySourceModel>{
            "item": "InvStorageZ",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Summer Break 2025"
            ],
            "chance": 0.01712,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(301, <TimelySourceModel>{
            "item": "GemP36",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Summer Break 2025"
            ],
            "chance": 0.053540000000000004,
            "quantity": 30,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(302, <TimelySourceModel>{
            "item": "Gfoodcoupon",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Summer Break 2025",
                "Giftmas 2026"
            ],
            "chance": 0.33,
            "quantity": 200,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(303, <TimelySourceModel>{
            "item": "PremiumGem",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest109",
            "name": "",
            "when": [
                "Cropfall 2025",
                "Cropfall 2026"
            ],
            "chance": 0.1919191919191919,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(304, <TimelySourceModel>{
            "item": "Gfoodcoupon",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest109",
            "name": "",
            "when": [
                "Cropfall 2025",
                "Cropfall 2026"
            ],
            "chance": 0.35353535353535354,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(305, <TimelySourceModel>{
            "item": "Timecandy1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest109",
            "name": "",
            "when": [
                "Cropfall 2025",
                "Cropfall 2026"
            ],
            "chance": 0.010101010101010102,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(306, <TimelySourceModel>{
            "item": "Timecandy2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest109",
            "name": "",
            "when": [
                "Cropfall 2025",
                "Cropfall 2026"
            ],
            "chance": 0.006060606060606075,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(307, <TimelySourceModel>{
            "item": "Timecandy3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest109",
            "name": "",
            "when": [
                "Cropfall 2025",
                "Cropfall 2026"
            ],
            "chance": 0.0020202020202019773,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(308, <TimelySourceModel>{
            "item": "Timecandy4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest109",
            "name": "",
            "when": [
                "Cropfall 2025",
                "Cropfall 2026"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(309, <TimelySourceModel>{
            "item": "Timecandy5",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest109",
            "name": "",
            "when": [
                "Cropfall 2025",
                "Cropfall 2026"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(310, <TimelySourceModel>{
            "item": "ExpBalloon1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest109",
            "name": "",
            "when": [
                "Cropfall 2025",
                "Cropfall 2026"
            ],
            "chance": 0.030303030303030304,
            "quantity": 2,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(311, <TimelySourceModel>{
            "item": "EquipmentHats86",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest109",
            "name": "",
            "when": [
                "Cropfall 2025"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(312, <TimelySourceModel>{
            "item": "EquipmentHats117",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest109",
            "name": "",
            "when": [
                "Cropfall 2025",
                "Cropfall 2026"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(313, <TimelySourceModel>{
            "item": "EquipmentNametag12",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest109",
            "name": "",
            "when": [
                "Cropfall 2025",
                "Cropfall 2026"
            ],
            "chance": 0.0010101010101009526,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(314, <TimelySourceModel>{
            "item": "EquipmentNametag9",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest109",
            "name": "",
            "when": [
                "Cropfall 2025",
                "Cropfall 2026"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(315, <TimelySourceModel>{
            "item": "EquipmentHats73",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest109",
            "name": "",
            "when": [
                "Cropfall 2025"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(316, <TimelySourceModel>{
            "item": "CardsY0",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest109",
            "name": "",
            "when": [
                "Cropfall 2025",
                "Cropfall 2026"
            ],
            "chance": 0.01443001443001443,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(317, <TimelySourceModel>{
            "item": "CardsY1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest109",
            "name": "",
            "when": [
                "Cropfall 2025",
                "Cropfall 2026"
            ],
            "chance": 0.01443001443001443,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(318, <TimelySourceModel>{
            "item": "CardsY2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest109",
            "name": "",
            "when": [
                "Cropfall 2025",
                "Cropfall 2026"
            ],
            "chance": 0.01443001443001443,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(319, <TimelySourceModel>{
            "item": "CardsY3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest109",
            "name": "",
            "when": [
                "Cropfall 2025",
                "Cropfall 2026"
            ],
            "chance": 0.01443001443001443,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(320, <TimelySourceModel>{
            "item": "CardsY4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest109",
            "name": "",
            "when": [
                "Cropfall 2025",
                "Cropfall 2026"
            ],
            "chance": 0.01443001443001443,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(321, <TimelySourceModel>{
            "item": "CardsY5",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest109",
            "name": "",
            "when": [
                "Cropfall 2025",
                "Cropfall 2026"
            ],
            "chance": 0.01443001443001443,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(322, <TimelySourceModel>{
            "item": "CardsY6",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest109",
            "name": "",
            "when": [
                "Cropfall 2025",
                "Cropfall 2026"
            ],
            "chance": 0.01443001443001443,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(323, <TimelySourceModel>{
            "item": "CardsY18",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest109",
            "name": "",
            "when": [
                "Cropfall 2025",
                "Cropfall 2026"
            ],
            "chance": 0.020202020202020204,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(324, <TimelySourceModel>{
            "item": "CardsY20",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest109",
            "name": "",
            "when": [
                "Cropfall 2025",
                "Cropfall 2026"
            ],
            "chance": 0.0707070707070707,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(325, <TimelySourceModel>{
            "item": "EquipmentNametag30",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Cropfall 2025"
            ],
            "chance": 0.017,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(326, <TimelySourceModel>{
            "item": "GemP37",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Cropfall 2025"
            ],
            "chance": 0.0574,
            "quantity": 30,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(327, <TimelySourceModel>{
            "item": "PremiumGem",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2025",
                "Giftmas 2026"
            ],
            "chance": 0.1919191919191919,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(328, <TimelySourceModel>{
            "item": "GfoodcouponS",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2025",
                "Giftmas 2026"
            ],
            "chance": 0.3434343434343434,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(329, <TimelySourceModel>{
            "item": "Timecandy1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2025",
                "Giftmas 2026"
            ],
            "chance": 0.010101010101010102,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(330, <TimelySourceModel>{
            "item": "Timecandy2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2025",
                "Giftmas 2026"
            ],
            "chance": 0.006060606060606075,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(331, <TimelySourceModel>{
            "item": "Timecandy3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2025",
                "Giftmas 2026"
            ],
            "chance": 0.0020202020202019773,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(332, <TimelySourceModel>{
            "item": "Timecandy4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2025",
                "Giftmas 2026"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(333, <TimelySourceModel>{
            "item": "Timecandy5",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2025",
                "Giftmas 2026"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(334, <TimelySourceModel>{
            "item": "ExpBalloon3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2025",
                "Giftmas 2026"
            ],
            "chance": 0.030303030303030304,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(335, <TimelySourceModel>{
            "item": "EquipmentNametag11",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2025",
                "Giftmas 2026"
            ],
            "chance": 0.0005050505050504763,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(336, <TimelySourceModel>{
            "item": "EquipmentNametag14",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2025",
                "Giftmas 2026"
            ],
            "chance": 0.0005050505050505481,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(337, <TimelySourceModel>{
            "item": "EquipmentHats125",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2025",
                "Giftmas 2026"
            ],
            "chance": 0.0010101010101009526,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(338, <TimelySourceModel>{
            "item": "EquipmentHats126",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2025",
                "Giftmas 2026"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(339, <TimelySourceModel>{
            "item": "EquipmentHats42",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2025"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(340, <TimelySourceModel>{
            "item": "EquipmentHats88",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2025"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(341, <TimelySourceModel>{
            "item": "EquipmentHats85",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2025"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(342, <TimelySourceModel>{
            "item": "EquipmentHats111",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2025",
                "Giftmas 2026"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(343, <TimelySourceModel>{
            "item": "Gfoodcoupon",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2025",
                "Giftmas 2026"
            ],
            "chance": 0.04343434343434341,
            "quantity": 2,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(344, <TimelySourceModel>{
            "item": "CardsY0",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2025"
            ],
            "chance": 0.03367003367003367,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(345, <TimelySourceModel>{
            "item": "CardsY1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2025",
                "Giftmas 2026"
            ],
            "chance": 0.025252525252525252,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(346, <TimelySourceModel>{
            "item": "CardsY2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2025",
                "Giftmas 2026"
            ],
            "chance": 0.025252525252525252,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(347, <TimelySourceModel>{
            "item": "CardsY21",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2025",
                "Giftmas 2026"
            ],
            "chance": 0.030303030303030304,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(348, <TimelySourceModel>{
            "item": "EquipmentNametag15",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2025"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(349, <TimelySourceModel>{
            "item": "EquipmentNametag31",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Giftmas 2025"
            ],
            "chance": 0.025,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(350, <TimelySourceModel>{
            "item": "EquipmentHats124",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Giftmas 2025"
            ],
            "chance": 0.0265,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(351, <TimelySourceModel>{
            "item": "GfoodcouponS",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Giftmas 2025",
                "Goldrush 2026",
                "Cropfall 2026"
            ],
            "chance": 0.32918,
            "quantity": 2500,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(352, <TimelySourceModel>{
            "item": "Quest112",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Giftmas 2025",
                "Cropfall 2026"
            ],
            "chance": 0.2205,
            "quantity": 12,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(353, <TimelySourceModel>{
            "item": "EquipmentHats128",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest40",
            "name": "",
            "when": [
                "Valenslimes Day 2026"
            ],
            "chance": 0.0009900990099010042,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(354, <TimelySourceModel>{
            "item": "EquipmentHats129",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest40",
            "name": "",
            "when": [
                "Valenslimes Day 2026"
            ],
            "chance": 0.0009900990099009337,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(355, <TimelySourceModel>{
            "item": "EquipmentHats48",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest40",
            "name": "",
            "when": [
                "Valenslimes Day 2026"
            ],
            "chance": 0.0009900990099010042,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(356, <TimelySourceModel>{
            "item": "EquipmentNametag32",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest40",
            "name": "",
            "when": [
                "Valenslimes Day 2026"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(357, <TimelySourceModel>{
            "item": "EquipmentNametag32",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Valenslimes Day 2026"
            ],
            "chance": 0.029740000000000003,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(358, <TimelySourceModel>{
            "item": "PremiumGem",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest117",
            "name": "",
            "when": [
                "Goldrush 2026"
            ],
            "chance": 0.18811881188118812,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(359, <TimelySourceModel>{
            "item": "Quest112",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest117",
            "name": "",
            "when": [
                "Goldrush 2026"
            ],
            "chance": 0.10891089108910891,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(360, <TimelySourceModel>{
            "item": "Quest76",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest117",
            "name": "",
            "when": [
                "Goldrush 2026"
            ],
            "chance": 0.0049504950495049506,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(361, <TimelySourceModel>{
            "item": "Timecandy1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest117",
            "name": "",
            "when": [
                "Goldrush 2026"
            ],
            "chance": 0.15346534653465346,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(362, <TimelySourceModel>{
            "item": "Timecandy2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest117",
            "name": "",
            "when": [
                "Goldrush 2026"
            ],
            "chance": 0.039603960396039604,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(363, <TimelySourceModel>{
            "item": "Timecandy3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest117",
            "name": "",
            "when": [
                "Goldrush 2026"
            ],
            "chance": 0.034653465346534656,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(364, <TimelySourceModel>{
            "item": "Timecandy4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest117",
            "name": "",
            "when": [
                "Goldrush 2026"
            ],
            "chance": 0.0069306930693069585,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(365, <TimelySourceModel>{
            "item": "Timecandy5",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest117",
            "name": "",
            "when": [
                "Goldrush 2026"
            ],
            "chance": 0.002970297029702942,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(366, <TimelySourceModel>{
            "item": "EquipmentHats50",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest117",
            "name": "",
            "when": [
                "Goldrush 2026"
            ],
            "chance": 0.0009900990099010042,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(367, <TimelySourceModel>{
            "item": "EquipmentHats96",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest117",
            "name": "",
            "when": [
                "Goldrush 2026"
            ],
            "chance": 0.0009900990099010042,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(368, <TimelySourceModel>{
            "item": "EquipmentHats130",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest117",
            "name": "",
            "when": [
                "Goldrush 2026"
            ],
            "chance": 0.0009900990099009337,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(369, <TimelySourceModel>{
            "item": "EquipmentHats131",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest117",
            "name": "",
            "when": [
                "Goldrush 2026"
            ],
            "chance": 0.0009900990099010042,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(370, <TimelySourceModel>{
            "item": "EquipmentHats87",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest117",
            "name": "",
            "when": [
                "Goldrush 2026"
            ],
            "chance": 0.0009900990099010042,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(371, <TimelySourceModel>{
            "item": "Pearl4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest117",
            "name": "",
            "when": [
                "Goldrush 2026"
            ],
            "chance": 0.10891089108910891,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(372, <TimelySourceModel>{
            "item": "Pearl6",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest117",
            "name": "",
            "when": [
                "Goldrush 2026"
            ],
            "chance": 0.009900990099009901,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(373, <TimelySourceModel>{
            "item": "Quest71",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest117",
            "name": "",
            "when": [
                "Goldrush 2026"
            ],
            "chance": 0.009900990099009901,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(374, <TimelySourceModel>{
            "item": "FoodG1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest117",
            "name": "",
            "when": [
                "Goldrush 2026"
            ],
            "chance": 0.018151815181518153,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(375, <TimelySourceModel>{
            "item": "FoodG2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest117",
            "name": "",
            "when": [
                "Goldrush 2026"
            ],
            "chance": 0.018151815181518153,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(376, <TimelySourceModel>{
            "item": "FoodG3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest117",
            "name": "",
            "when": [
                "Goldrush 2026"
            ],
            "chance": 0.018151815181518153,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(377, <TimelySourceModel>{
            "item": "FoodG4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest117",
            "name": "",
            "when": [
                "Goldrush 2026"
            ],
            "chance": 0.018151815181518153,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(378, <TimelySourceModel>{
            "item": "FoodG5",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest117",
            "name": "",
            "when": [
                "Goldrush 2026"
            ],
            "chance": 0.018151815181518153,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(379, <TimelySourceModel>{
            "item": "FoodG6",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest117",
            "name": "",
            "when": [
                "Goldrush 2026"
            ],
            "chance": 0.018151815181518153,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(380, <TimelySourceModel>{
            "item": "CardsY22",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest117",
            "name": "",
            "when": [
                "Goldrush 2026"
            ],
            "chance": 0.0297029702970297,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(381, <TimelySourceModel>{
            "item": "CardsY23",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest117",
            "name": "",
            "when": [
                "Goldrush 2026"
            ],
            "chance": 0.0594059405940594,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(382, <TimelySourceModel>{
            "item": "EquipmentNametag34",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest117",
            "name": "",
            "when": [
                "Goldrush 2026"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(383, <TimelySourceModel>{
            "item": "EquipmentNametag33",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Goldrush 2026"
            ],
            "chance": 0.01804,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(384, <TimelySourceModel>{
            "item": "EquipmentNametag34",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Goldrush 2026"
            ],
            "chance": 0.0336,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(385, <TimelySourceModel>{
            "item": "ExpBalloon1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2026"
            ],
            "chance": 0.008754208754208759,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(386, <TimelySourceModel>{
            "item": "ExpBalloon3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2026"
            ],
            "chance": 0.008754208754208759,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(387, <TimelySourceModel>{
            "item": "EquipmentHats135",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2026"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(388, <TimelySourceModel>{
            "item": "EquipmentHats133",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2026"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(389, <TimelySourceModel>{
            "item": "EquipmentHats134",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2026"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(390, <TimelySourceModel>{
            "item": "EquipmentHats109",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2026"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(391, <TimelySourceModel>{
            "item": "EquipmentHats80",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2026"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(392, <TimelySourceModel>{
            "item": "CardsY24",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2026"
            ],
            "chance": 0.0707070707070707,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(393, <TimelySourceModel>{
            "item": "EquipmentNametag35",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest85",
            "name": "",
            "when": [
                "Anniversary 2026"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(394, <TimelySourceModel>{
            "item": "EquipmentNametag36",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Anniversary 2026"
            ],
            "chance": 0.02037,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(395, <TimelySourceModel>{
            "item": "EquipmentNametag35",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Anniversary 2026"
            ],
            "chance": 0.03015,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(396, <TimelySourceModel>{
            "item": "EquipmentNametag18",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Anniversary 2026"
            ],
            "chance": 0.10007999999999999,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(397, <TimelySourceModel>{
            "item": "EquipmentNametag10",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Anniversary 2026"
            ],
            "chance": 0.17336,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(398, <TimelySourceModel>{
            "item": "EquipmentHats139",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest49",
            "name": "",
            "when": [
                "Summer Break 2026"
            ],
            "chance": 0.002020202020202049,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(399, <TimelySourceModel>{
            "item": "EquipmentNametag41",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Summer Break 2026"
            ],
            "chance": 0.01776,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(400, <TimelySourceModel>{
            "item": "EquipmentNametag21",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Summer Break 2026"
            ],
            "chance": 0.03306,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(401, <TimelySourceModel>{
            "item": "Quest120",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Summer Break 2026",
                "Cropfall 2026",
                "Halloween 2026"
            ],
            "chance": 0.08002000000000001,
            "quantity": 2,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(402, <TimelySourceModel>{
            "item": "EquipmentHats141",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest109",
            "name": "",
            "when": [
                "Cropfall 2026"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(403, <TimelySourceModel>{
            "item": "EquipmentHats46",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest109",
            "name": "",
            "when": [
                "Cropfall 2026"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(404, <TimelySourceModel>{
            "item": "EquipmentHats37",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest109",
            "name": "",
            "when": [
                "Cropfall 2026"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(405, <TimelySourceModel>{
            "item": "EquipmentNametag42",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Cropfall 2026"
            ],
            "chance": 0.01318,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(406, <TimelySourceModel>{
            "item": "EquipmentHats146",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Halloween 2026"
            ],
            "chance": 0.0010101010101009526,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(407, <TimelySourceModel>{
            "item": "EquipmentHats36",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Halloween 2026"
            ],
            "chance": 0.0005050505050504763,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(408, <TimelySourceModel>{
            "item": "CardsY25",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Halloween 2026"
            ],
            "chance": 0.10151515151515149,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(409, <TimelySourceModel>{
            "item": "EquipmentHats145",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest79",
            "name": "",
            "when": [
                "Halloween 2026"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(410, <TimelySourceModel>{
            "item": "EquipmentNametag44",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Halloween 2026"
            ],
            "chance": 0.0151,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(411, <TimelySourceModel>{
            "item": "Quest115",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Halloween 2026"
            ],
            "chance": 0.0151,
            "quantity": 10,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(412, <TimelySourceModel>{
            "item": "EquipmentNametag9",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Halloween 2026"
            ],
            "chance": 0.02706,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(413, <TimelySourceModel>{
            "item": "FoodEvent1",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2026"
            ],
            "chance": 0.0025252525252525255,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(414, <TimelySourceModel>{
            "item": "FoodEvent2",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2026"
            ],
            "chance": 0.0025252525252525255,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(415, <TimelySourceModel>{
            "item": "FoodEvent3",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2026"
            ],
            "chance": 0.0025252525252525255,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(416, <TimelySourceModel>{
            "item": "FoodEvent4",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2026"
            ],
            "chance": 0.0025252525252525255,
            "quantity": undefined,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(417, <TimelySourceModel>{
            "item": "EquipmentHats124",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2026"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(418, <TimelySourceModel>{
            "item": "EquipmentHats129",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2026"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(419, <TimelySourceModel>{
            "item": "EquipmentHats153",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2026"
            ],
            "chance": 0.0010101010101010244,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(420, <TimelySourceModel>{
            "item": "CardsY26",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2026"
            ],
            "chance": 0.06060606060606061,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(421, <TimelySourceModel>{
            "item": "EquipmentNametag31",
            "kind": SourceKindEnum.EventBox,
            "reference": "Quest113",
            "name": "",
            "when": [
                "Giftmas 2026"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(422, <TimelySourceModel>{
            "item": "EquipmentNametag46",
            "kind": SourceKindEnum.EventMinigame,
            "reference": "",
            "name": "",
            "when": [
                "Giftmas 2026"
            ],
            "chance": 0.021,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(423, <TimelySourceModel>{
            "item": "EquipmentCape0",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "RANDOM CAPE",
            "when": [
                "2022-07-11",
                "2023-01-30",
                "2023-09-16",
                "2024-03-01",
                "2024-05-10"
            ],
            "chance": undefined,
            "quantity": undefined,
            "available": false,
            "runtime": true
        }),
        new TimelySourceBase(424, <TimelySourceModel>{
            "item": "EquipmentKeychain20",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "DAMAGE NAMETAG",
            "when": [
                "2022-07-11",
                "2024-06-08"
            ],
            "chance": undefined,
            "quantity": undefined,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(425, <TimelySourceModel>{
            "item": "Timecandy9",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "COSMIC TIME CANDY",
            "when": [
                "2022-07-11",
                "2023-01-10",
                "2023-02-10",
                "2023-03-03",
                "2023-04-28",
                "2023-06-30",
                "2023-09-16",
                "2024-02-16",
                "2024-03-15",
                "2024-05-10",
                "2024-06-08",
                "2024-06-20",
                "2024-08-10",
                "2024-11-14",
                "2024-11-28",
                "2025-03-21",
                "2025-04-22",
                "2025-06-07",
                "2025-06-23",
                "2025-11-23",
                "2026-02-20",
                "2026-08-25"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(426, <TimelySourceModel>{
            "item": "GemP19",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "RANDOM BOSS OBOL",
            "when": [
                "2022-09-15",
                "2023-02-23"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": true
        }),
        new TimelySourceBase(427, <TimelySourceModel>{
            "item": "EquipmentKeychain26",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "IDLE KEYCHAINS",
            "when": [
                "2022-09-15",
                "2024-11-14"
            ],
            "chance": undefined,
            "quantity": undefined,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(428, <TimelySourceModel>{
            "item": "EquipmentRings33",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "WORLD 2 KILL RING",
            "when": [
                "2023-01-10",
                "2024-02-16"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(429, <TimelySourceModel>{
            "item": "EquipmentRings31",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "WORLD 3 KILL RING",
            "when": [
                "2023-01-10",
                "2023-08-06",
                "2024-02-16",
                "2024-03-15",
                "2024-06-08",
                "2026-10-16"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(430, <TimelySourceModel>{
            "item": "EquipmentRings32",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "WORLD 4 KILL RING",
            "when": [
                "2023-01-10",
                "2023-02-23",
                "2023-03-31",
                "2023-06-30",
                "2024-02-16",
                "2024-05-10",
                "2025-04-22",
                "2026-10-16"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(431, <TimelySourceModel>{
            "item": "EquipmentPendant28",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "CRESCENT MOON PENDANT",
            "when": [
                "2023-01-10",
                "2023-04-28",
                "2023-08-06",
                "2024-02-16",
                "2024-11-28"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(432, <TimelySourceModel>{
            "item": "ObolHyper0",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "RANDOM HYPER OBOL",
            "when": [
                "2023-01-30",
                "2023-02-10"
            ],
            "chance": undefined,
            "quantity": undefined,
            "available": false,
            "runtime": true
        }),
        new TimelySourceBase(433, <TimelySourceModel>{
            "item": "Timecandy6",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "72 HOUR CANDY MAYBE",
            "when": [
                "2023-01-30",
                "2024-03-01",
                "2024-11-07",
                "2025-02-15",
                "2025-05-29",
                "2026-03-29"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(434, <TimelySourceModel>{
            "item": "Timecandy5",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "FREEBIE CANDY",
            "when": [
                "2023-02-10"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(435, <TimelySourceModel>{
            "item": "Quest40",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "RESEARCH PAPERS",
            "when": [
                "2023-02-10",
                "2023-02-23",
                "2026-02-26"
            ],
            "chance": undefined,
            "quantity": 50,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(436, <TimelySourceModel>{
            "item": "EquipmentHats81",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "SIEGE CAPTAIN HAT",
            "when": [
                "2023-02-10",
                "2023-06-30",
                "2024-11-28",
                "2025-11-29"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(437, <TimelySourceModel>{
            "item": "EquipmentHats80",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "CORGI HAT",
            "when": [
                "2023-02-10",
                "2024-03-15"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(438, <TimelySourceModel>{
            "item": "EquipmentHats33",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "PAPER BAG HAT",
            "when": [
                "2023-02-10"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(439, <TimelySourceModel>{
            "item": "Pearl6",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "DIVINITY PEARL",
            "when": [
                "2023-02-23",
                "2023-03-31",
                "2024-11-07"
            ],
            "chance": undefined,
            "quantity": 5,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(440, <TimelySourceModel>{
            "item": "EquipmentHats82",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "ELEMENTAL SORCERER HAT",
            "when": [
                "2023-03-03",
                "2023-08-06",
                "2024-06-20",
                "2024-11-28",
                "2025-11-29"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(441, <TimelySourceModel>{
            "item": "EquipmentKeychain11",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "DROP RATE KEYCHAIN",
            "when": [
                "2023-03-03",
                "2024-11-28",
                "2026-09-18"
            ],
            "chance": undefined,
            "quantity": undefined,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(442, <TimelySourceModel>{
            "item": "CardPack5",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "GALAXY CARD PACK",
            "when": [
                "2023-03-03"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(443, <TimelySourceModel>{
            "item": "CardPack6",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "SMOLDERIN CARD PACK",
            "when": [
                "2023-03-03",
                "2023-06-30",
                "2024-11-28"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(444, <TimelySourceModel>{
            "item": "EquipmentRingsChat9",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "HONK CHAT RING",
            "when": [
                "2023-03-03",
                "2023-04-28",
                "2024-11-28"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(445, <TimelySourceModel>{
            "item": "Pearl5",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "HOLY PEARL",
            "when": [
                "2023-03-31",
                "2023-08-06"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(446, <TimelySourceModel>{
            "item": "GemP25",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "RANDOM HYPER OBOL",
            "when": [
                "2023-03-31",
                "2023-06-30",
                "2023-09-16",
                "2024-02-16",
                "2024-05-10",
                "2024-06-20",
                "2024-11-07",
                "2025-03-21",
                "2025-06-07",
                "2025-06-23",
                "2026-02-20"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": true
        }),
        new TimelySourceBase(447, <TimelySourceModel>{
            "item": "Quest72",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "BOTTLED WIND",
            "when": [
                "2023-03-31"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(448, <TimelySourceModel>{
            "item": "GemP16",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "DUNGEON DICE",
            "when": [
                "2023-03-31"
            ],
            "chance": undefined,
            "quantity": 5,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(449, <TimelySourceModel>{
            "item": "EquipmentHats34",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "PURPLE PARASITE",
            "when": [
                "2023-03-31"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(450, <TimelySourceModel>{
            "item": "ClassSwapB",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "ELITE CLASS SWAP",
            "when": [
                "2023-04-28",
                "2023-09-16",
                "2024-03-15",
                "2024-06-20",
                "2024-11-07",
                "2025-02-15",
                "2025-05-29",
                "2025-06-23"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(451, <TimelySourceModel>{
            "item": "ExpBalloon3",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "LARGE EXP BALLOON",
            "when": [
                "2023-04-28",
                "2023-09-16"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(452, <TimelySourceModel>{
            "item": "GemQ17",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "4 STAR CARDIFIER",
            "when": [
                "2023-04-28",
                "2024-03-15"
            ],
            "chance": undefined,
            "quantity": undefined,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(453, <TimelySourceModel>{
            "item": "EquipmentRingsChat3",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "MONEY TALKS CHAT RING",
            "when": [
                "2023-04-28",
                "2024-03-01",
                "2025-07-06"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(454, <TimelySourceModel>{
            "item": "EquipmentKeychain22",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "MOB RESPAWN KEYCHAIN",
            "when": [
                "2023-06-30"
            ],
            "chance": undefined,
            "quantity": undefined,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(455, <TimelySourceModel>{
            "item": "Ht",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "HAT PREMIUMIFIER",
            "when": [
                "2023-06-30"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(456, <TimelySourceModel>{
            "item": "Island1",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "ISLAND BOTTLES",
            "when": [
                "2023-08-06"
            ],
            "chance": undefined,
            "quantity": undefined,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(457, <TimelySourceModel>{
            "item": "GemP12",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "FREE BALLS",
            "when": [
                "2023-08-06",
                "2025-05-29"
            ],
            "chance": undefined,
            "quantity": undefined,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(458, <TimelySourceModel>{
            "item": "EquipmentRingsChat5",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "BUBBLE CHAT RING",
            "when": [
                "2023-08-06"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(459, <TimelySourceModel>{
            "item": "EquipmentHats49",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "THE CLASSIC",
            "when": [
                "2023-09-16"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(460, <TimelySourceModel>{
            "item": "Quest79",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "FALLOWEEN TREATS",
            "when": [
                "2023-10-21"
            ],
            "chance": undefined,
            "quantity": 50,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(461, <TimelySourceModel>{
            "item": "GemP13",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "BIGGY ARCADE BALLS",
            "when": [
                "2023-10-21",
                "2024-03-01",
                "2025-05-29"
            ],
            "chance": undefined,
            "quantity": undefined,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(462, <TimelySourceModel>{
            "item": "EquipmentHats89",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "BORZOI TOPPER",
            "when": [
                "2023-10-21"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(463, <TimelySourceModel>{
            "item": "Quest77",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "HELPFUL POCKETWATCH",
            "when": [
                "2023-10-21",
                "2024-03-01",
                "2024-06-20",
                "2025-11-06"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(464, <TimelySourceModel>{
            "item": "Quest76",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "SILVER POCKETWATCH",
            "when": [
                "2023-10-21"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(465, <TimelySourceModel>{
            "item": "EquipmentRings34",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "WORLD 5 KILL RING",
            "when": [
                "2024-02-16",
                "2024-03-15",
                "2024-11-14",
                "2025-01-19",
                "2025-04-22",
                "2026-10-16"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(466, <TimelySourceModel>{
            "item": "EquipmentNametag3",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "BALLING NAMETAG",
            "when": [
                "2024-03-01",
                "2024-06-08",
                "2024-11-14",
                "2025-11-06",
                "2026-02-20",
                "2026-06-15"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(467, <TimelySourceModel>{
            "item": "GemP11",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "FREE BALLS",
            "when": [
                "2024-03-01"
            ],
            "chance": undefined,
            "quantity": undefined,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(468, <TimelySourceModel>{
            "item": "GemP35",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "SQUARE HYPER OBOL",
            "when": [
                "2024-03-15",
                "2024-06-08",
                "2024-08-10",
                "2025-01-19",
                "2025-03-21",
                "2025-06-23",
                "2025-11-23",
                "2026-09-18"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(469, <TimelySourceModel>{
            "item": "EquipmentPendant31",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "DEATHBLOSSOM PENDANT",
            "when": [
                "2024-05-10",
                "2024-11-07",
                "2025-01-19",
                "2025-03-21",
                "2026-02-20",
                "2026-06-21"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(470, <TimelySourceModel>{
            "item": "GemP36",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "2 HOURS OF FISH",
            "when": [
                "2024-06-08",
                "2024-06-20",
                "2024-08-10"
            ],
            "chance": undefined,
            "quantity": undefined,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(471, <TimelySourceModel>{
            "item": "EquipmentNametag12",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "MEGAFEATHER NAMETAG",
            "when": [
                "2024-06-08",
                "2025-11-06",
                "2026-03-17",
                "2026-10-21"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": true,
            "runtime": false
        }),
        new TimelySourceBase(472, <TimelySourceModel>{
            "item": "CardPack7",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "SPIRIT CARD PACK",
            "when": [
                "2024-06-20",
                "2025-06-07"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(473, <TimelySourceModel>{
            "item": "Quest88",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "GOLDEN OYSTER",
            "when": [
                "2024-08-10"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(474, <TimelySourceModel>{
            "item": "Quest49",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "SUMMER COOLER",
            "when": [
                "2024-08-10",
                "2026-06-21"
            ],
            "chance": undefined,
            "quantity": 50,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(475, <TimelySourceModel>{
            "item": "CardPack4",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "DUNGEON CARD PACK",
            "when": [
                "2024-08-10"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(476, <TimelySourceModel>{
            "item": "GemP37",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "2 HOURS OF FEATHERS",
            "when": [
                "2024-08-10"
            ],
            "chance": undefined,
            "quantity": undefined,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(477, <TimelySourceModel>{
            "item": "Quest90",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "2 HOUR LANTERN",
            "when": [
                "2024-11-07",
                "2024-11-28",
                "2025-03-12",
                "2026-04-24",
                "2026-06-15"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(478, <TimelySourceModel>{
            "item": "EquipmentHats112",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "DEATHBRINGER HOOD",
            "when": [
                "2025-01-19",
                "2025-07-06",
                "2025-11-29"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(479, <TimelySourceModel>{
            "item": "EquipmentPendant33",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "EMERALD BLING PENDANT",
            "when": [
                "2025-02-15",
                "2025-06-07",
                "2025-07-06",
                "2026-09-18"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(480, <TimelySourceModel>{
            "item": "EquipmentCape9",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "GIANT VIOLET CAPE",
            "when": [
                "2025-02-15",
                "2026-02-26"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(481, <TimelySourceModel>{
            "item": "EquipmentCape10",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "GIANT STARFLOWER CAPE",
            "when": [
                "2025-02-15"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(482, <TimelySourceModel>{
            "item": "EquipmentHats118",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "WINDWALKER HOOD",
            "when": [
                "2025-04-22",
                "2025-07-06",
                "2025-11-29",
                "2026-06-15"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(483, <TimelySourceModel>{
            "item": "Quest96",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "FREEBIE",
            "when": [
                "2025-04-22"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(484, <TimelySourceModel>{
            "item": "EquipmentRings37",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "WORLD 6 KILLS RING",
            "when": [
                "2025-05-29",
                "2025-11-23",
                "2026-02-20",
                "2026-08-25",
                "2026-10-16"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(485, <TimelySourceModel>{
            "item": "ClassSwapC",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "COMPLETE CLASS REDO",
            "when": [
                "2025-06-07"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(486, <TimelySourceModel>{
            "item": "EquipmentStatues30",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "INSTA ONYX STATUE",
            "when": [
                "2025-06-07",
                "2025-11-23"
            ],
            "chance": undefined,
            "quantity": 20000,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(487, <TimelySourceModel>{
            "item": "EquipmentHats122",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "ARCANIST CROWN",
            "when": [
                "2025-06-23",
                "2025-11-29",
                "2026-06-21",
                "2026-09-18"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(488, <TimelySourceModel>{
            "item": "Quest101",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "ARCANE ROCK",
            "when": [
                "2025-06-23"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(489, <TimelySourceModel>{
            "item": "Quest108",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "STAMINA BATTERY",
            "when": [
                "2025-11-06",
                "2026-10-16"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(490, <TimelySourceModel>{
            "item": "EquipmentPendant6",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "BLUBBERY ICECREAM",
            "when": [
                "2025-11-23"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(491, <TimelySourceModel>{
            "item": "EquipmentHats35",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "DIAMOND HORNS",
            "when": [
                "2025-11-23",
                "2026-06-21",
                "2026-10-16"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(492, <TimelySourceModel>{
            "item": "EquipmentHats40",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "PARDONED TURKEY HAT",
            "when": [
                "2025-11-29"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(493, <TimelySourceModel>{
            "item": "EquipmentHats55",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "STEAM CAP",
            "when": [
                "2025-11-29"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(494, <TimelySourceModel>{
            "item": "EquipmentHats75",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "APPLE LAUNCH HAT",
            "when": [
                "2025-11-29"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(495, <TimelySourceModel>{
            "item": "Quest115",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "RESEARCH PAPERS",
            "when": [
                "2026-02-20",
                "2026-06-15",
                "2026-10-16"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(496, <TimelySourceModel>{
            "item": "EquipmentCape8",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "GIANT ROSE CAPE",
            "when": [
                "2026-02-26"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(497, <TimelySourceModel>{
            "item": "EquipmentNametag10",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "3RD ANNI NAMETAG",
            "when": [
                "2026-02-26"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(498, <TimelySourceModel>{
            "item": "EquipmentHats46",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "STRAWBERRY HAT",
            "when": [
                "2026-02-26"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(499, <TimelySourceModel>{
            "item": "EquipmentHats103",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "DAINTY BRIM HAT",
            "when": [
                "2026-02-26"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(500, <TimelySourceModel>{
            "item": "EquipmentHats115",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "CELEBRATE MANE HAT",
            "when": [
                "2026-02-26"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(501, <TimelySourceModel>{
            "item": "EquipmentNametag11",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "NIGHTSHADE NAMETAG",
            "when": [
                "2026-02-26"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(502, <TimelySourceModel>{
            "item": "Quest117",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "EDIBLE COINS",
            "when": [
                "2026-03-17"
            ],
            "chance": undefined,
            "quantity": 50,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(503, <TimelySourceModel>{
            "item": "EquipmentNametag19",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "AETHERMOON NAMETAG",
            "when": [
                "2026-03-17"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(504, <TimelySourceModel>{
            "item": "EquipmentNametag5",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "SPRING FLOWERS NAMETAG",
            "when": [
                "2026-03-17"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(505, <TimelySourceModel>{
            "item": "InvStorageZ",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "STORAGE CHEST",
            "when": [
                "2026-06-21"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(506, <TimelySourceModel>{
            "item": "EquipmentNametag8",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "SUMMER SHOVEL NAMETAG",
            "when": [
                "2026-06-21"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(507, <TimelySourceModel>{
            "item": "EquipmentHats140",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "LEGION COMMANDER HAT",
            "when": [
                "2026-08-25"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        }),
        new TimelySourceBase(508, <TimelySourceModel>{
            "item": "EquipmentNametag13",
            "kind": SourceKindEnum.LimitedSpecial,
            "reference": "",
            "name": "TIMELESS NAMETAG",
            "when": [
                "2026-10-16"
            ],
            "chance": undefined,
            "quantity": 1,
            "available": false,
            "runtime": false
        })    
]
}
