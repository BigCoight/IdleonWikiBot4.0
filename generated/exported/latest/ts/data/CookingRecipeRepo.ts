import { CookingRecipeComboModel } from '../model/cookingRecipeComboModel';
import { CookingRecipeModel } from '../model/cookingRecipeModel';

export class CookingRecipeBase { constructor(public index: number, public data: CookingRecipeModel) { } }



export const initCookingRecipeRepo = () => {
    return [    
        new CookingRecipeBase(0, <CookingRecipeModel>{
            "meal": 0,
            "bestLuck": {
                "spices": [
                    0
                ],
                "fire": 20,
                "chance": 1
            },
            "bestFire": {
                "spices": [
                    0
                ],
                "fire": 20,
                "chance": 1
            },
            "earliest": {
                "spices": [
                    0
                ],
                "fire": 20,
                "chance": 1
            }
        }),
        new CookingRecipeBase(1, <CookingRecipeModel>{
            "meal": 1,
            "bestLuck": {
                "spices": [
                    1
                ],
                "fire": 80,
                "chance": 0.8
            },
            "bestFire": {
                "spices": [
                    1
                ],
                "fire": 80,
                "chance": 0.8
            },
            "earliest": {
                "spices": [
                    1
                ],
                "fire": 80,
                "chance": 0.8
            }
        }),
        new CookingRecipeBase(2, <CookingRecipeModel>{
            "meal": 2,
            "bestLuck": {
                "spices": [
                    2
                ],
                "fire": 180,
                "chance": 0.8
            },
            "bestFire": {
                "spices": [
                    0,
                    1
                ],
                "fire": 80,
                "chance": 0.095
            },
            "earliest": {
                "spices": [
                    0,
                    1
                ],
                "fire": 80,
                "chance": 0.095
            }
        }),
        new CookingRecipeBase(3, <CookingRecipeModel>{
            "meal": 3,
            "bestLuck": {
                "spices": [
                    1,
                    18
                ],
                "fire": 104000000000,
                "chance": 0.8
            },
            "bestFire": {
                "spices": [
                    1
                ],
                "fire": 80,
                "chance": 0.2
            },
            "earliest": {
                "spices": [
                    1
                ],
                "fire": 80,
                "chance": 0.2
            }
        }),
        new CookingRecipeBase(4, <CookingRecipeModel>{
            "meal": 4,
            "bestLuck": {
                "spices": [
                    4
                ],
                "fire": 1000,
                "chance": 0.8
            },
            "bestFire": {
                "spices": [
                    1,
                    2
                ],
                "fire": 180,
                "chance": 0.18000000000000002
            },
            "earliest": {
                "spices": [
                    1,
                    2
                ],
                "fire": 180,
                "chance": 0.18000000000000002
            }
        }),
        new CookingRecipeBase(5, <CookingRecipeModel>{
            "meal": 5,
            "bestLuck": {
                "spices": [
                    2,
                    17
                ],
                "fire": 28000000000,
                "chance": 0.8
            },
            "bestFire": {
                "spices": [
                    2
                ],
                "fire": 180,
                "chance": 0.2
            },
            "earliest": {
                "spices": [
                    2
                ],
                "fire": 180,
                "chance": 0.2
            }
        }),
        new CookingRecipeBase(6, <CookingRecipeModel>{
            "meal": 6,
            "bestLuck": {
                "spices": [
                    6
                ],
                "fire": 6000,
                "chance": 0.8
            },
            "bestFire": {
                "spices": [
                    2,
                    3
                ],
                "fire": 500,
                "chance": 0.18000000000000002
            },
            "earliest": {
                "spices": [
                    2,
                    3
                ],
                "fire": 500,
                "chance": 0.18000000000000002
            }
        }),
        new CookingRecipeBase(7, <CookingRecipeModel>{
            "meal": 7,
            "bestLuck": {
                "spices": [
                    7
                ],
                "fire": 25000,
                "chance": 0.8
            },
            "bestFire": {
                "spices": [
                    1,
                    2,
                    3
                ],
                "fire": 500,
                "chance": 0.049
            },
            "earliest": {
                "spices": [
                    1,
                    2,
                    3
                ],
                "fire": 500,
                "chance": 0.049
            }
        }),
        new CookingRecipeBase(8, <CookingRecipeModel>{
            "meal": 8,
            "bestLuck": {
                "spices": [
                    3
                ],
                "fire": 500,
                "chance": 1
            },
            "bestFire": {
                "spices": [
                    3
                ],
                "fire": 500,
                "chance": 1
            },
            "earliest": {
                "spices": [
                    3
                ],
                "fire": 500,
                "chance": 1
            }
        }),
        new CookingRecipeBase(9, <CookingRecipeModel>{
            "meal": 9,
            "bestLuck": {
                "spices": [
                    9
                ],
                "fire": 150000,
                "chance": 0.8
            },
            "bestFire": {
                "spices": [
                    2,
                    3,
                    4
                ],
                "fire": 1000,
                "chance": 0.095
            },
            "earliest": {
                "spices": [
                    2,
                    3,
                    4
                ],
                "fire": 1000,
                "chance": 0.095
            }
        }),
        new CookingRecipeBase(10, <CookingRecipeModel>{
            "meal": 10,
            "bestLuck": {
                "spices": [
                    4,
                    15
                ],
                "fire": 2500000000,
                "chance": 0.8
            },
            "bestFire": {
                "spices": [
                    4
                ],
                "fire": 1000,
                "chance": 0.2
            },
            "earliest": {
                "spices": [
                    4
                ],
                "fire": 1000,
                "chance": 0.2
            }
        }),
        new CookingRecipeBase(11, <CookingRecipeModel>{
            "meal": 11,
            "bestLuck": {
                "spices": [
                    11
                ],
                "fire": 6000000,
                "chance": 0.8
            },
            "bestFire": {
                "spices": [
                    1,
                    2,
                    3,
                    4
                ],
                "fire": 1400,
                "chance": 0.01
            },
            "earliest": {
                "spices": [
                    1,
                    2,
                    3,
                    4
                ],
                "fire": 1400,
                "chance": 0.01
            }
        }),
        new CookingRecipeBase(12, <CookingRecipeModel>{
            "meal": 12,
            "bestLuck": {
                "spices": [
                    12
                ],
                "fire": 16000000,
                "chance": 0.8
            },
            "bestFire": {
                "spices": [
                    2,
                    4,
                    5
                ],
                "fire": 2800,
                "chance": 0.049
            },
            "earliest": {
                "spices": [
                    2,
                    4,
                    5
                ],
                "fire": 2800,
                "chance": 0.049
            }
        }),
        new CookingRecipeBase(13, <CookingRecipeModel>{
            "meal": 13,
            "bestLuck": {
                "spices": [
                    5
                ],
                "fire": 2800,
                "chance": 1
            },
            "bestFire": {
                "spices": [
                    5
                ],
                "fire": 2800,
                "chance": 1
            },
            "earliest": {
                "spices": [
                    5
                ],
                "fire": 2800,
                "chance": 1
            }
        }),
        new CookingRecipeBase(14, <CookingRecipeModel>{
            "meal": 14,
            "bestLuck": {
                "spices": [
                    14
                ],
                "fire": 600000000,
                "chance": 0.8
            },
            "bestFire": {
                "spices": [
                    2,
                    3,
                    4,
                    5
                ],
                "fire": 4000,
                "chance": 0.02
            },
            "earliest": {
                "spices": [
                    2,
                    3,
                    4,
                    5
                ],
                "fire": 4000,
                "chance": 0.02
            }
        }),
        new CookingRecipeBase(15, <CookingRecipeModel>{
            "meal": 15,
            "bestLuck": {
                "spices": [
                    6,
                    13
                ],
                "fire": 80000000,
                "chance": 0.8
            },
            "bestFire": {
                "spices": [
                    6
                ],
                "fire": 6000,
                "chance": 0.2
            },
            "earliest": {
                "spices": [
                    6
                ],
                "fire": 6000,
                "chance": 0.2
            }
        }),
        new CookingRecipeBase(16, <CookingRecipeModel>{
            "meal": 16,
            "bestLuck": {
                "spices": [
                    16
                ],
                "fire": 14000000000,
                "chance": 0.8
            },
            "bestFire": {
                "spices": [
                    4,
                    5,
                    6
                ],
                "fire": 8000,
                "chance": 0.02
            },
            "earliest": {
                "spices": [
                    4,
                    5,
                    6
                ],
                "fire": 8000,
                "chance": 0.02
            }
        }),
        new CookingRecipeBase(17, <CookingRecipeModel>{
            "meal": 17,
            "bestLuck": {
                "spices": [
                    17
                ],
                "fire": 28000000000,
                "chance": 0.8
            },
            "bestFire": {
                "spices": [
                    1,
                    4,
                    5,
                    6
                ],
                "fire": 10000,
                "chance": 0.01
            },
            "earliest": {
                "spices": [
                    3,
                    4,
                    5,
                    6
                ],
                "fire": 16000,
                "chance": 0.0198
            }
        }),
        new CookingRecipeBase(18, <CookingRecipeModel>{
            "meal": 18,
            "bestLuck": {
                "spices": [
                    18
                ],
                "fire": 104000000000,
                "chance": 0.8
            },
            "bestFire": {
                "spices": [
                    3,
                    4,
                    5,
                    6
                ],
                "fire": 16000,
                "chance": 0.01
            },
            "earliest": {
                "spices": [
                    3,
                    4,
                    5,
                    6
                ],
                "fire": 16000,
                "chance": 0.01
            }
        }),
        new CookingRecipeBase(19, <CookingRecipeModel>{
            "meal": 19,
            "bestLuck": {
                "spices": [
                    7,
                    12
                ],
                "fire": 16000000,
                "chance": 0.8
            },
            "bestFire": {
                "spices": [
                    7
                ],
                "fire": 25000,
                "chance": 0.2
            },
            "earliest": {
                "spices": [
                    7
                ],
                "fire": 25000,
                "chance": 0.2
            }
        }),
        new CookingRecipeBase(20, <CookingRecipeModel>{
            "meal": 20,
            "bestLuck": {
                "spices": [
                    8
                ],
                "fire": 40000,
                "chance": 1
            },
            "bestFire": {
                "spices": [
                    8
                ],
                "fire": 40000,
                "chance": 1
            },
            "earliest": {
                "spices": [
                    8
                ],
                "fire": 40000,
                "chance": 1
            }
        }),
        new CookingRecipeBase(21, <CookingRecipeModel>{
            "meal": 21,
            "bestLuck": {
                "spices": [
                    21
                ],
                "fire": 3400000000000,
                "chance": 0.8
            },
            "bestFire": {
                "spices": [
                    5,
                    7,
                    8
                ],
                "fire": 70000,
                "chance": 0.05
            },
            "earliest": {
                "spices": [
                    2,
                    5,
                    6,
                    7
                ],
                "fire": 70000,
                "chance": 0.02
            }
        }),
        new CookingRecipeBase(22, <CookingRecipeModel>{
            "meal": 22,
            "bestLuck": {
                "spices": [
                    22
                ],
                "fire": 180000000000000,
                "chance": 0.8
            },
            "bestFire": {
                "spices": [
                    6,
                    7,
                    8
                ],
                "fire": 100000,
                "chance": 0.02
            },
            "earliest": {
                "spices": [
                    3,
                    5,
                    6,
                    7
                ],
                "fire": 100000,
                "chance": 0.01
            }
        }),
        new CookingRecipeBase(23, <CookingRecipeModel>{
            "meal": 23,
            "bestLuck": {
                "spices": [
                    9,
                    10
                ],
                "fire": 1000000,
                "chance": 0.8
            },
            "bestFire": {
                "spices": [
                    9
                ],
                "fire": 150000,
                "chance": 0.2
            },
            "earliest": {
                "spices": [
                    9
                ],
                "fire": 150000,
                "chance": 0.2
            }
        }),
        new CookingRecipeBase(24, <CookingRecipeModel>{
            "meal": 24,
            "bestLuck": {
                "spices": [
                    24
                ],
                "fire": 3.90625e+22,
                "chance": 0.8
            },
            "bestFire": {
                "spices": [
                    6,
                    8,
                    9
                ],
                "fire": 220000,
                "chance": 0.02
            },
            "earliest": {
                "spices": [
                    3,
                    6,
                    7,
                    8
                ],
                "fire": 400000,
                "chance": 0.0198
            }
        }),
        new CookingRecipeBase(25, <CookingRecipeModel>{
            "meal": 25,
            "bestLuck": {
                "spices": [
                    25
                ],
                "fire": 6.103515625e+26,
                "chance": 0.8
            },
            "bestFire": {
                "spices": [
                    7,
                    8,
                    9
                ],
                "fire": 400000,
                "chance": 0.02
            },
            "earliest": {
                "spices": [
                    5,
                    6,
                    7,
                    8
                ],
                "fire": 600000,
                "chance": 0.0198
            }
        }),
        new CookingRecipeBase(26, <CookingRecipeModel>{
            "meal": 26,
            "bestLuck": {
                "spices": [
                    12,
                    14
                ],
                "fire": 600000000,
                "chance": 0.7200000000000001
            },
            "bestFire": {
                "spices": [
                    5,
                    6,
                    7,
                    8
                ],
                "fire": 600000,
                "chance": 0.01
            },
            "earliest": {
                "spices": [
                    5,
                    6,
                    7,
                    8
                ],
                "fire": 600000,
                "chance": 0.01
            }
        }),
        new CookingRecipeBase(27, <CookingRecipeModel>{
            "meal": 27,
            "bestLuck": {
                "spices": [
                    10
                ],
                "fire": 1000000,
                "chance": 1
            },
            "bestFire": {
                "spices": [
                    10
                ],
                "fire": 1000000,
                "chance": 1
            },
            "earliest": {
                "spices": [
                    10
                ],
                "fire": 1000000,
                "chance": 1
            }
        }),
        new CookingRecipeBase(28, <CookingRecipeModel>{
            "meal": 28,
            "bestLuck": {
                "spices": [
                    13,
                    14
                ],
                "fire": 600000000,
                "chance": 0.7200000000000001
            },
            "bestFire": {
                "spices": [
                    8,
                    9,
                    10
                ],
                "fire": 1500000,
                "chance": 0.02
            },
            "earliest": {
                "spices": [
                    4,
                    7,
                    8,
                    9
                ],
                "fire": 2000000,
                "chance": 0.0198
            }
        }),
        new CookingRecipeBase(29, <CookingRecipeModel>{
            "meal": 29,
            "bestLuck": {
                "spices": [
                    14,
                    15
                ],
                "fire": 2500000000,
                "chance": 0.684
            },
            "bestFire": {
                "spices": [
                    4,
                    7,
                    8,
                    9
                ],
                "fire": 2000000,
                "chance": 0.01
            },
            "earliest": {
                "spices": [
                    6,
                    7,
                    8,
                    9
                ],
                "fire": 3000000,
                "chance": 0.0198
            }
        }),
        new CookingRecipeBase(30, <CookingRecipeModel>{
            "meal": 30,
            "bestLuck": {
                "spices": [
                    14,
                    16
                ],
                "fire": 14000000000,
                "chance": 0.7200000000000001
            },
            "bestFire": {
                "spices": [
                    6,
                    7,
                    8,
                    9
                ],
                "fire": 3000000,
                "chance": 0.01
            },
            "earliest": {
                "spices": [
                    6,
                    7,
                    8,
                    9
                ],
                "fire": 3000000,
                "chance": 0.01
            }
        }),
        new CookingRecipeBase(31, <CookingRecipeModel>{
            "meal": 31,
            "bestLuck": {
                "spices": [
                    11,
                    20
                ],
                "fire": 1400000000000,
                "chance": 0.7200000000000001
            },
            "bestFire": {
                "spices": [
                    11
                ],
                "fire": 6000000,
                "chance": 0.2
            },
            "earliest": {
                "spices": [
                    11
                ],
                "fire": 6000000,
                "chance": 0.2
            }
        }),
        new CookingRecipeBase(32, <CookingRecipeModel>{
            "meal": 32,
            "bestLuck": {
                "spices": [
                    15,
                    16
                ],
                "fire": 14000000000,
                "chance": 0.7200000000000001
            },
            "bestFire": {
                "spices": [
                    5,
                    8,
                    9,
                    10
                ],
                "fire": 10000000,
                "chance": 0.02
            },
            "earliest": {
                "spices": [
                    5,
                    8,
                    9,
                    10
                ],
                "fire": 10000000,
                "chance": 0.02
            }
        }),
        new CookingRecipeBase(33, <CookingRecipeModel>{
            "meal": 33,
            "bestLuck": {
                "spices": [
                    12,
                    21
                ],
                "fire": 3400000000000,
                "chance": 0.7200000000000001
            },
            "bestFire": {
                "spices": [
                    12
                ],
                "fire": 16000000,
                "chance": 0.2
            },
            "earliest": {
                "spices": [
                    12
                ],
                "fire": 16000000,
                "chance": 0.2
            }
        }),
        new CookingRecipeBase(34, <CookingRecipeModel>{
            "meal": 34,
            "bestLuck": {
                "spices": [
                    16,
                    17
                ],
                "fire": 28000000000,
                "chance": 0.7200000000000001
            },
            "bestFire": {
                "spices": [
                    10,
                    11,
                    12
                ],
                "fire": 24000000,
                "chance": 0.02
            },
            "earliest": {
                "spices": [
                    7,
                    8,
                    9,
                    10
                ],
                "fire": 40000000,
                "chance": 0.0198
            }
        }),
        new CookingRecipeBase(35, <CookingRecipeModel>{
            "meal": 35,
            "bestLuck": {
                "spices": [
                    17,
                    18
                ],
                "fire": 104000000000,
                "chance": 0.684
            },
            "bestFire": {
                "spices": [
                    7,
                    8,
                    9,
                    10
                ],
                "fire": 40000000,
                "chance": 0.01
            },
            "earliest": {
                "spices": [
                    7,
                    8,
                    9,
                    10
                ],
                "fire": 40000000,
                "chance": 0.01
            }
        }),
        new CookingRecipeBase(36, <CookingRecipeModel>{
            "meal": 36,
            "bestLuck": {
                "spices": [
                    17,
                    19
                ],
                "fire": 450000000000,
                "chance": 0.7200000000000001
            },
            "bestFire": {
                "spices": [
                    6,
                    9,
                    10,
                    11
                ],
                "fire": 60000000,
                "chance": 0.01
            },
            "earliest": {
                "spices": [
                    7,
                    9,
                    10,
                    11
                ],
                "fire": 180000000,
                "chance": 0.0198
            }
        }),
        new CookingRecipeBase(37, <CookingRecipeModel>{
            "meal": 37,
            "bestLuck": {
                "spices": [
                    13
                ],
                "fire": 80000000,
                "chance": 1
            },
            "bestFire": {
                "spices": [
                    13
                ],
                "fire": 80000000,
                "chance": 1
            },
            "earliest": {
                "spices": [
                    13
                ],
                "fire": 80000000,
                "chance": 1
            }
        }),
        new CookingRecipeBase(38, <CookingRecipeModel>{
            "meal": 38,
            "bestLuck": {
                "spices": [
                    18,
                    19
                ],
                "fire": 450000000000,
                "chance": 0.7200000000000001
            },
            "bestFire": {
                "spices": [
                    7,
                    9,
                    10,
                    11
                ],
                "fire": 180000000,
                "chance": 0.01
            },
            "earliest": {
                "spices": [
                    8,
                    9,
                    10,
                    11
                ],
                "fire": 270000000,
                "chance": 0.0198
            }
        }),
        new CookingRecipeBase(39, <CookingRecipeModel>{
            "meal": 39,
            "bestLuck": {
                "spices": [
                    19,
                    20
                ],
                "fire": 1400000000000,
                "chance": 0.684
            },
            "bestFire": {
                "spices": [
                    8,
                    9,
                    10,
                    11
                ],
                "fire": 270000000,
                "chance": 0.01
            },
            "earliest": {
                "spices": [
                    8,
                    9,
                    10,
                    11
                ],
                "fire": 270000000,
                "chance": 0.01
            }
        }),
        new CookingRecipeBase(40, <CookingRecipeModel>{
            "meal": 40,
            "bestLuck": {
                "spices": [
                    19,
                    21
                ],
                "fire": 3400000000000,
                "chance": 0.7200000000000001
            },
            "bestFire": {
                "spices": [
                    7,
                    10,
                    11,
                    12
                ],
                "fire": 400000000,
                "chance": 0.01
            },
            "earliest": {
                "spices": [
                    8,
                    10,
                    11,
                    12
                ],
                "fire": 1000000000,
                "chance": 0.0198
            }
        }),
        new CookingRecipeBase(41, <CookingRecipeModel>{
            "meal": 41,
            "bestLuck": {
                "spices": [
                    14,
                    17,
                    18
                ],
                "fire": 104000000000,
                "chance": 0.684
            },
            "bestFire": {
                "spices": [
                    14
                ],
                "fire": 600000000,
                "chance": 0.2
            },
            "earliest": {
                "spices": [
                    14
                ],
                "fire": 600000000,
                "chance": 0.2
            }
        }),
        new CookingRecipeBase(42, <CookingRecipeModel>{
            "meal": 42,
            "bestLuck": {
                "spices": [
                    20,
                    21
                ],
                "fire": 3400000000000,
                "chance": 0.7200000000000001
            },
            "bestFire": {
                "spices": [
                    8,
                    10,
                    11,
                    12
                ],
                "fire": 1000000000,
                "chance": 0.01
            },
            "earliest": {
                "spices": [
                    9,
                    10,
                    11,
                    12
                ],
                "fire": 1400000000,
                "chance": 0.0198
            }
        }),
        new CookingRecipeBase(43, <CookingRecipeModel>{
            "meal": 43,
            "bestLuck": {
                "spices": [
                    21,
                    22
                ],
                "fire": 180000000000000,
                "chance": 0.684
            },
            "bestFire": {
                "spices": [
                    9,
                    10,
                    11,
                    12
                ],
                "fire": 1400000000,
                "chance": 0.01
            },
            "earliest": {
                "spices": [
                    9,
                    10,
                    11,
                    12
                ],
                "fire": 1400000000,
                "chance": 0.01
            }
        }),
        new CookingRecipeBase(44, <CookingRecipeModel>{
            "meal": 44,
            "bestLuck": {
                "spices": [
                    21,
                    23
                ],
                "fire": 1e+17,
                "chance": 0.7200000000000001
            },
            "bestFire": {
                "spices": [
                    8,
                    11,
                    12,
                    13
                ],
                "fire": 1800000000,
                "chance": 0.01
            },
            "earliest": {
                "spices": [
                    9,
                    11,
                    12,
                    13
                ],
                "fire": 3400000000,
                "chance": 0.0198
            }
        }),
        new CookingRecipeBase(45, <CookingRecipeModel>{
            "meal": 45,
            "bestLuck": {
                "spices": [
                    15
                ],
                "fire": 2500000000,
                "chance": 1
            },
            "bestFire": {
                "spices": [
                    15
                ],
                "fire": 2500000000,
                "chance": 1
            },
            "earliest": {
                "spices": [
                    15
                ],
                "fire": 2500000000,
                "chance": 1
            }
        }),
        new CookingRecipeBase(46, <CookingRecipeModel>{
            "meal": 46,
            "bestLuck": {
                "spices": [
                    22,
                    23
                ],
                "fire": 1e+17,
                "chance": 0.7200000000000001
            },
            "bestFire": {
                "spices": [
                    9,
                    11,
                    12,
                    13
                ],
                "fire": 3400000000,
                "chance": 0.01
            },
            "earliest": {
                "spices": [
                    10,
                    11,
                    12,
                    13
                ],
                "fire": 8000000000,
                "chance": 0.0198
            }
        }),
        new CookingRecipeBase(47, <CookingRecipeModel>{
            "meal": 47,
            "bestLuck": {
                "spices": [
                    23,
                    24
                ],
                "fire": 3.90625e+22,
                "chance": 0.7200000000000001
            },
            "bestFire": {
                "spices": [
                    10,
                    11,
                    12,
                    13
                ],
                "fire": 8000000000,
                "chance": 0.01
            },
            "earliest": {
                "spices": [
                    10,
                    11,
                    12,
                    13
                ],
                "fire": 8000000000,
                "chance": 0.01
            }
        }),
        new CookingRecipeBase(48, <CookingRecipeModel>{
            "meal": 48,
            "bestLuck": {
                "spices": [
                    16,
                    17,
                    18
                ],
                "fire": 104000000000,
                "chance": 0.67032
            },
            "bestFire": {
                "spices": [
                    16
                ],
                "fire": 14000000000,
                "chance": 0.2
            },
            "earliest": {
                "spices": [
                    16
                ],
                "fire": 14000000000,
                "chance": 0.2
            }
        }),
        new CookingRecipeBase(49, <CookingRecipeModel>{
            "meal": 49,
            "bestLuck": {
                "spices": [
                    23,
                    25
                ],
                "fire": 6.103515625e+26,
                "chance": 0.7200000000000001
            },
            "bestFire": {
                "spices": [
                    10,
                    12,
                    13,
                    14
                ],
                "fire": 20000000000,
                "chance": 0.02
            },
            "earliest": {
                "spices": [
                    10,
                    12,
                    13,
                    14
                ],
                "fire": 20000000000,
                "chance": 0.02
            }
        }),
        new CookingRecipeBase(50, <CookingRecipeModel>{
            "meal": 50,
            "bestLuck": {
                "spices": [
                    17,
                    18,
                    19
                ],
                "fire": 450000000000,
                "chance": 0.67032
            },
            "bestFire": {
                "spices": [
                    17
                ],
                "fire": 28000000000,
                "chance": 0.2
            },
            "earliest": {
                "spices": [
                    17
                ],
                "fire": 28000000000,
                "chance": 0.2
            }
        }),
        new CookingRecipeBase(51, <CookingRecipeModel>{
            "meal": 51,
            "bestLuck": {
                "spices": [
                    14,
                    18,
                    19
                ],
                "fire": 450000000000,
                "chance": 0.16758
            },
            "bestFire": {
                "spices": [
                    11,
                    12,
                    13,
                    14
                ],
                "fire": 40000000000,
                "chance": 0.01
            },
            "earliest": {
                "spices": [
                    11,
                    12,
                    13,
                    14
                ],
                "fire": 40000000000,
                "chance": 0.01
            }
        }),
        new CookingRecipeBase(52, <CookingRecipeModel>{
            "meal": 52,
            "bestLuck": {
                "spices": [
                    16,
                    18,
                    19
                ],
                "fire": 450000000000,
                "chance": 0.16758
            },
            "bestFire": {
                "spices": [
                    9,
                    13,
                    14,
                    15
                ],
                "fire": 64000000000,
                "chance": 0.01
            },
            "earliest": {
                "spices": [
                    11,
                    13,
                    14,
                    15
                ],
                "fire": 180000000000,
                "chance": 0.0198
            }
        }),
        new CookingRecipeBase(53, <CookingRecipeModel>{
            "meal": 53,
            "bestLuck": {
                "spices": [
                    18,
                    19,
                    20
                ],
                "fire": 1400000000000,
                "chance": 0.67032
            },
            "bestFire": {
                "spices": [
                    18
                ],
                "fire": 104000000000,
                "chance": 0.2
            },
            "earliest": {
                "spices": [
                    18
                ],
                "fire": 104000000000,
                "chance": 0.2
            }
        }),
        new CookingRecipeBase(54, <CookingRecipeModel>{
            "meal": 54,
            "bestLuck": {
                "spices": [
                    19,
                    20,
                    21
                ],
                "fire": 3400000000000,
                "chance": 0.67032
            },
            "bestFire": {
                "spices": [
                    11,
                    13,
                    14,
                    15
                ],
                "fire": 180000000000,
                "chance": 0.01
            },
            "earliest": {
                "spices": [
                    12,
                    13,
                    14,
                    15
                ],
                "fire": 260000000000,
                "chance": 0.0198
            }
        }),
        new CookingRecipeBase(55, <CookingRecipeModel>{
            "meal": 55,
            "bestLuck": {
                "spices": [
                    19,
                    20,
                    21
                ],
                "fire": 3400000000000,
                "chance": 0.16758
            },
            "bestFire": {
                "spices": [
                    12,
                    13,
                    14,
                    15
                ],
                "fire": 260000000000,
                "chance": 0.01
            },
            "earliest": {
                "spices": [
                    12,
                    13,
                    14,
                    15
                ],
                "fire": 260000000000,
                "chance": 0.01
            }
        }),
        new CookingRecipeBase(56, <CookingRecipeModel>{
            "meal": 56,
            "bestLuck": {
                "spices": [
                    19
                ],
                "fire": 450000000000,
                "chance": 1
            },
            "bestFire": {
                "spices": [
                    19
                ],
                "fire": 450000000000,
                "chance": 1
            },
            "earliest": {
                "spices": [
                    19
                ],
                "fire": 450000000000,
                "chance": 1
            }
        }),
        new CookingRecipeBase(57, <CookingRecipeModel>{
            "meal": 57,
            "bestLuck": {
                "spices": [
                    22,
                    24,
                    25
                ],
                "fire": 6.103515625e+26,
                "chance": 0.684
            },
            "bestFire": {
                "spices": [
                    14,
                    18,
                    19,
                    20
                ],
                "fire": 1400000000000,
                "chance": 0.049
            },
            "earliest": {
                "spices": [
                    14,
                    18,
                    19,
                    20
                ],
                "fire": 1400000000000,
                "chance": 0.049
            }
        }),
        new CookingRecipeBase(58, <CookingRecipeModel>{
            "meal": 58,
            "bestLuck": {
                "spices": [
                    20
                ],
                "fire": 1400000000000,
                "chance": 1
            },
            "bestFire": {
                "spices": [
                    20
                ],
                "fire": 1400000000000,
                "chance": 1
            },
            "earliest": {
                "spices": [
                    20
                ],
                "fire": 1400000000000,
                "chance": 1
            }
        }),
        new CookingRecipeBase(59, <CookingRecipeModel>{
            "meal": 59,
            "bestLuck": {
                "spices": [
                    7,
                    21,
                    22,
                    23
                ],
                "fire": 1e+17,
                "chance": 0.16758
            },
            "bestFire": {
                "spices": [
                    16,
                    18,
                    19,
                    20
                ],
                "fire": 2000000000000,
                "chance": 0.02
            },
            "earliest": {
                "spices": [
                    16,
                    18,
                    19,
                    20
                ],
                "fire": 2000000000000,
                "chance": 0.02
            }
        }),
        new CookingRecipeBase(60, <CookingRecipeModel>{
            "meal": 60,
            "bestLuck": {
                "spices": [
                    21,
                    22,
                    23,
                    25
                ],
                "fire": 6.103515625e+26,
                "chance": 0.6636168
            },
            "bestFire": {
                "spices": [
                    21
                ],
                "fire": 3400000000000,
                "chance": 0.2
            },
            "earliest": {
                "spices": [
                    21
                ],
                "fire": 3400000000000,
                "chance": 0.2
            }
        }),
        new CookingRecipeBase(61, <CookingRecipeModel>{
            "meal": 61,
            "bestLuck": {
                "spices": [
                    6,
                    22,
                    23,
                    24
                ],
                "fire": 3.90625e+22,
                "chance": 0.1659042
            },
            "bestFire": {
                "spices": [
                    17,
                    18,
                    19,
                    20
                ],
                "fire": 12000000000000,
                "chance": 0.01
            },
            "earliest": {
                "spices": [
                    17,
                    18,
                    19,
                    20
                ],
                "fire": 12000000000000,
                "chance": 0.01
            }
        }),
        new CookingRecipeBase(62, <CookingRecipeModel>{
            "meal": 62,
            "bestLuck": {
                "spices": [
                    8,
                    22,
                    23,
                    24
                ],
                "fire": 3.90625e+22,
                "chance": 0.1659042
            },
            "bestFire": {
                "spices": [
                    15,
                    19,
                    20,
                    21
                ],
                "fire": 70000000000000,
                "chance": 0.01
            },
            "earliest": {
                "spices": [
                    17,
                    19,
                    20,
                    21
                ],
                "fire": 1600000000000000,
                "chance": 0.0198
            }
        }),
        new CookingRecipeBase(63, <CookingRecipeModel>{
            "meal": 63,
            "bestLuck": {
                "spices": [
                    22,
                    23,
                    24,
                    25
                ],
                "fire": 6.103515625e+26,
                "chance": 0.6636168
            },
            "bestFire": {
                "spices": [
                    22
                ],
                "fire": 180000000000000,
                "chance": 0.2
            },
            "earliest": {
                "spices": [
                    22
                ],
                "fire": 180000000000000,
                "chance": 0.2
            }
        }),
        new CookingRecipeBase(64, <CookingRecipeModel>{
            "meal": 64,
            "bestLuck": {
                "spices": [
                    6,
                    23,
                    24,
                    25
                ],
                "fire": 6.103515625e+26,
                "chance": 0.1659042
            },
            "bestFire": {
                "spices": [
                    17,
                    19,
                    20,
                    21
                ],
                "fire": 1600000000000000,
                "chance": 0.01
            },
            "earliest": {
                "spices": [
                    18,
                    19,
                    20,
                    21
                ],
                "fire": 1.2e+16,
                "chance": 0.0198
            }
        }),
        new CookingRecipeBase(65, <CookingRecipeModel>{
            "meal": 65,
            "bestLuck": {
                "spices": [
                    16,
                    23,
                    24,
                    25
                ],
                "fire": 6.103515625e+26,
                "chance": 0.1659042
            },
            "bestFire": {
                "spices": [
                    18,
                    19,
                    20,
                    21
                ],
                "fire": 1.2e+16,
                "chance": 0.01
            },
            "earliest": {
                "spices": [
                    18,
                    19,
                    20,
                    21
                ],
                "fire": 1.2e+16,
                "chance": 0.01
            }
        }),
        new CookingRecipeBase(66, <CookingRecipeModel>{
            "meal": 66,
            "bestLuck": {
                "spices": [
                    23
                ],
                "fire": 1e+17,
                "chance": 1
            },
            "bestFire": {
                "spices": [
                    23
                ],
                "fire": 1e+17,
                "chance": 1
            },
            "earliest": {
                "spices": [
                    23
                ],
                "fire": 1e+17,
                "chance": 1
            }
        }),
        new CookingRecipeBase(67, <CookingRecipeModel>{
            "meal": 67,
            "bestLuck": {
                "spices": [
                    17,
                    23,
                    24,
                    25
                ],
                "fire": 6.103515625e+26,
                "chance": 0.092169
            },
            "bestFire": {
                "spices": [
                    20,
                    22,
                    23,
                    24
                ],
                "fire": 3.90625e+22,
                "chance": 0.04851
            },
            "earliest": {
                "spices": [
                    20,
                    22,
                    23,
                    24
                ],
                "fire": 3.90625e+22,
                "chance": 0.04851
            }
        }),
        new CookingRecipeBase(68, <CookingRecipeModel>{
            "meal": 68,
            "bestLuck": {
                "spices": [
                    19,
                    23,
                    24,
                    25
                ],
                "fire": 6.103515625e+26,
                "chance": 0.092169
            },
            "bestFire": {
                "spices": [
                    20,
                    22,
                    23,
                    24
                ],
                "fire": 3.90625e+22,
                "chance": 0.0198
            },
            "earliest": {
                "spices": [
                    20,
                    22,
                    23,
                    24
                ],
                "fire": 3.90625e+22,
                "chance": 0.0198
            }
        }),
        new CookingRecipeBase(69, <CookingRecipeModel>{
            "meal": 69,
            "bestLuck": {
                "spices": [
                    20,
                    23,
                    24,
                    25
                ],
                "fire": 6.103515625e+26,
                "chance": 0.092169
            },
            "bestFire": {
                "spices": [
                    21,
                    22,
                    23,
                    24
                ],
                "fire": 3.90625e+22,
                "chance": 0.00996
            },
            "earliest": {
                "spices": [
                    21,
                    22,
                    23,
                    24
                ],
                "fire": 3.90625e+22,
                "chance": 0.00996
            }
        }),
        new CookingRecipeBase(70, <CookingRecipeModel>{
            "meal": 70,
            "bestLuck": {
                "spices": [
                    24
                ],
                "fire": 3.90625e+22,
                "chance": 0.2
            },
            "bestFire": {
                "spices": [
                    24
                ],
                "fire": 3.90625e+22,
                "chance": 0.2
            },
            "earliest": {
                "spices": [
                    24
                ],
                "fire": 3.90625e+22,
                "chance": 0.2
            }
        }),
        new CookingRecipeBase(71, <CookingRecipeModel>{
            "meal": 71,
            "bestLuck": {
                "spices": [
                    21,
                    23,
                    24,
                    25
                ],
                "fire": 6.103515625e+26,
                "chance": 0.04851
            },
            "bestFire": {
                "spices": [
                    21,
                    23,
                    24,
                    25
                ],
                "fire": 6.103515625e+26,
                "chance": 0.04851
            },
            "earliest": {
                "spices": [
                    21,
                    23,
                    24,
                    25
                ],
                "fire": 6.103515625e+26,
                "chance": 0.04851
            }
        }),
        new CookingRecipeBase(72, <CookingRecipeModel>{
            "meal": 72,
            "bestLuck": {
                "spices": [
                    21,
                    23,
                    24,
                    25
                ],
                "fire": 6.103515625e+26,
                "chance": 0.0198
            },
            "bestFire": {
                "spices": [
                    21,
                    23,
                    24,
                    25
                ],
                "fire": 6.103515625e+26,
                "chance": 0.0198
            },
            "earliest": {
                "spices": [
                    21,
                    23,
                    24,
                    25
                ],
                "fire": 6.103515625e+26,
                "chance": 0.0198
            }
        }),
        new CookingRecipeBase(73, <CookingRecipeModel>{
            "meal": 73,
            "bestLuck": {
                "spices": [
                    25
                ],
                "fire": 6.103515625e+26,
                "chance": 0.2
            },
            "bestFire": {
                "spices": [
                    25
                ],
                "fire": 6.103515625e+26,
                "chance": 0.2
            },
            "earliest": {
                "spices": [
                    25
                ],
                "fire": 6.103515625e+26,
                "chance": 0.2
            }
        })    
]
}
