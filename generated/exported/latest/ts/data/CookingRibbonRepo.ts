import { CookingRibbonModel } from '../model/cookingRibbonModel';

export class CookingRibbonBase { constructor(public index: number, public data: CookingRibbonModel) { } }



export const initCookingRibbonRepo = () => {
    return [    
        new CookingRibbonBase(0, <CookingRibbonModel>{
            "rank": 1,
            "base": 1.05,
            "withEmperor": 1.05,
            "withEquinox": 1.05,
            "withBoth": 1.05,
            "withAll": 1.05,
            "rankOnes": 1
        }),
        new CookingRibbonBase(1, <CookingRibbonModel>{
            "rank": 2,
            "base": 1.1400000000000001,
            "withEmperor": 1.1400000000000001,
            "withEquinox": 1.1400000000000001,
            "withBoth": 1.1400000000000001,
            "withAll": 1.1400000000000001,
            "rankOnes": 2
        }),
        new CookingRibbonBase(2, <CookingRibbonModel>{
            "rank": 3,
            "base": 1.19,
            "withEmperor": 1.19,
            "withEquinox": 1.19,
            "withBoth": 1.19,
            "withAll": 1.19,
            "rankOnes": 4
        }),
        new CookingRibbonBase(3, <CookingRibbonModel>{
            "rank": 4,
            "base": 1.28,
            "withEmperor": 1.33,
            "withEquinox": 1.28,
            "withBoth": 1.33,
            "withAll": 1.33,
            "rankOnes": 8
        }),
        new CookingRibbonBase(4, <CookingRibbonModel>{
            "rank": 5,
            "base": 1.46,
            "withEmperor": 1.51,
            "withEquinox": 1.46,
            "withBoth": 1.51,
            "withAll": 1.51,
            "rankOnes": 16
        }),
        new CookingRibbonBase(5, <CookingRibbonModel>{
            "rank": 6,
            "base": 1.6099999999999999,
            "withEmperor": 1.6600000000000001,
            "withEquinox": 1.6099999999999999,
            "withBoth": 1.6600000000000001,
            "withAll": 1.6600000000000001,
            "rankOnes": 32
        }),
        new CookingRibbonBase(6, <CookingRibbonModel>{
            "rank": 7,
            "base": 1.6600000000000001,
            "withEmperor": 1.71,
            "withEquinox": 1.6600000000000001,
            "withBoth": 1.71,
            "withAll": 1.71,
            "rankOnes": 64
        }),
        new CookingRibbonBase(7, <CookingRibbonModel>{
            "rank": 8,
            "base": 1.8199999999999998,
            "withEmperor": 1.92,
            "withEquinox": 1.8199999999999998,
            "withBoth": 1.92,
            "withAll": 1.92,
            "rankOnes": 128
        }),
        new CookingRibbonBase(8, <CookingRibbonModel>{
            "rank": 9,
            "base": 1.87,
            "withEmperor": 1.97,
            "withEquinox": 1.87,
            "withBoth": 1.97,
            "withAll": 1.97,
            "rankOnes": 256
        }),
        new CookingRibbonBase(9, <CookingRibbonModel>{
            "rank": 10,
            "base": 2.35,
            "withEmperor": 2.45,
            "withEquinox": 2.3600000000000003,
            "withBoth": 2.46,
            "withAll": 2.46,
            "rankOnes": 512
        }),
        new CookingRibbonBase(10, <CookingRibbonModel>{
            "rank": 11,
            "base": 2.4,
            "withEmperor": 2.5,
            "withEquinox": 2.41,
            "withBoth": 2.51,
            "withAll": 2.51,
            "rankOnes": 1024
        }),
        new CookingRibbonBase(11, <CookingRibbonModel>{
            "rank": 12,
            "base": 2.62,
            "withEmperor": 2.77,
            "withEquinox": 2.63,
            "withBoth": 2.7800000000000002,
            "withAll": 2.7800000000000002,
            "rankOnes": 2048
        }),
        new CookingRibbonBase(12, <CookingRibbonModel>{
            "rank": 13,
            "base": 2.67,
            "withEmperor": 2.8200000000000003,
            "withEquinox": 2.6799999999999997,
            "withBoth": 2.83,
            "withAll": 2.83,
            "rankOnes": 4096
        }),
        new CookingRibbonBase(13, <CookingRibbonModel>{
            "rank": 14,
            "base": 2.8899999999999997,
            "withEmperor": 3.04,
            "withEquinox": 2.9,
            "withBoth": 3.05,
            "withAll": 3.05,
            "rankOnes": 8192
        }),
        new CookingRibbonBase(14, <CookingRibbonModel>{
            "rank": 15,
            "base": 3.39,
            "withEmperor": 3.54,
            "withEquinox": 3.4,
            "withBoth": 3.55,
            "withAll": 3.55,
            "rankOnes": 16384
        }),
        new CookingRibbonBase(15, <CookingRibbonModel>{
            "rank": 16,
            "base": 3.68,
            "withEmperor": 3.88,
            "withEquinox": 3.69,
            "withBoth": 3.89,
            "withAll": 3.89,
            "rankOnes": 32768
        }),
        new CookingRibbonBase(16, <CookingRibbonModel>{
            "rank": 17,
            "base": 3.73,
            "withEmperor": 3.93,
            "withEquinox": 3.74,
            "withBoth": 3.94,
            "withAll": 3.94,
            "rankOnes": 65536
        }),
        new CookingRibbonBase(17, <CookingRibbonModel>{
            "rank": 18,
            "base": 4.01,
            "withEmperor": 4.21,
            "withEquinox": 4.02,
            "withBoth": 4.220000000000001,
            "withAll": 4.220000000000001,
            "rankOnes": 131072
        }),
        new CookingRibbonBase(18, <CookingRibbonModel>{
            "rank": 19,
            "base": 4.0600000000000005,
            "withEmperor": 4.26,
            "withEquinox": 4.07,
            "withBoth": 4.27,
            "withAll": 4.27,
            "rankOnes": 262144
        }),
        new CookingRibbonBase(19, <CookingRibbonModel>{
            "rank": 20,
            "base": 5,
            "withEmperor": 5.25,
            "withEquinox": 5.02,
            "withBoth": 5.27,
            "withAll": 5.32,
            "rankOnes": 524288
        }),
        new CookingRibbonBase(20, <CookingRibbonModel>{
            "rank": 21,
            "base": 5.05,
            "withEmperor": 5.3,
            "withEquinox": 5.07,
            "withBoth": 5.32,
            "withAll": 5.37,
            "rankOnes": 1048576
        }),
        new CookingRibbonBase(21, <CookingRibbonModel>{
            "rank": 22,
            "base": 5.4,
            "withEmperor": 5.65,
            "withEquinox": 5.42,
            "withBoth": 5.67,
            "withAll": 5.72,
            "rankOnes": 2097152
        }),
        new CookingRibbonBase(22, <CookingRibbonModel>{
            "rank": 23,
            "base": 5.45,
            "withEmperor": 5.7,
            "withEquinox": 5.47,
            "withBoth": 5.72,
            "withAll": 5.77,
            "rankOnes": 4194304
        }),
        new CookingRibbonBase(23, <CookingRibbonModel>{
            "rank": 24,
            "base": 5.8,
            "withEmperor": 6.1,
            "withEquinox": 5.82,
            "withBoth": 6.12,
            "withAll": 6.17,
            "rankOnes": 8388608
        }),
        new CookingRibbonBase(24, <CookingRibbonModel>{
            "rank": 25,
            "base": 6.63,
            "withEmperor": 6.93,
            "withEquinox": 6.65,
            "withBoth": 6.95,
            "withAll": 7,
            "rankOnes": 16777216
        })    
]
}
