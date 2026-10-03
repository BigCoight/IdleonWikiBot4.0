import { BeanstalkFoodModel } from '../model/beanstalkFoodModel';

export class BeanstalkFoodBase { constructor(public index: number, public data: BeanstalkFoodModel) { } }



export const initBeanstalkFoodRepo = () => {
    return [    
        new BeanstalkFoodBase(0, <BeanstalkFoodModel>{
            "place": 0,
            "item": "PeanutG",
            "effect": "Increases Mining Efficiency by [%.",
            "stacks": [
                10000,
                100000,
                1000000
            ],
            "bonuses": [
                17.215201343144223,
                25.02331077083636,
                34.23352243467944
            ]
        }),
        new BeanstalkFoodBase(1, <BeanstalkFoodModel>{
            "place": 1,
            "item": "ButterBar",
            "effect": "Increases your Base Accuracy by [. And tastes great!",
            "stacks": [
                10000,
                100000,
                1000000
            ],
            "bonuses": [
                34.430402686288446,
                50.04662154167272,
                68.46704486935889
            ]
        }),
        new BeanstalkFoodBase(2, <BeanstalkFoodModel>{
            "place": 2,
            "item": "FoodG1",
            "effect": "Increases your Max Health by [%.",
            "stacks": [
                10000,
                100000,
                1000000
            ],
            "bonuses": [
                17.215201343144223,
                25.02331077083636,
                34.23352243467944
            ]
        }),
        new BeanstalkFoodBase(3, <BeanstalkFoodModel>{
            "place": 3,
            "item": "FoodG2",
            "effect": "Increases Total Damage to all monsters by [%.",
            "stacks": [
                10000,
                100000,
                1000000
            ],
            "bonuses": [
                11.476800895429482,
                16.682207180557572,
                22.82234828978629
            ]
        }),
        new BeanstalkFoodBase(4, <BeanstalkFoodModel>{
            "place": 4,
            "item": "FoodG3",
            "effect": "Increases your Total Defence by [%.",
            "stacks": [
                10000,
                100000,
                1000000
            ],
            "bonuses": [
                17.215201343144223,
                25.02331077083636,
                34.23352243467944
            ]
        }),
        new BeanstalkFoodBase(5, <BeanstalkFoodModel>{
            "place": 5,
            "item": "FoodG4",
            "effect": "Increases Base Damage Dealt to all monsters by [.",
            "stacks": [
                10000,
                100000,
                1000000
            ],
            "bonuses": [
                229.53601790858966,
                333.6441436111515,
                456.4469657957258
            ]
        }),
        new BeanstalkFoodBase(6, <BeanstalkFoodModel>{
            "place": 6,
            "item": "FoodG5",
            "effect": "Increases Skill EXP earned from all skills by [%.",
            "stacks": [
                10000,
                100000,
                1000000
            ],
            "bonuses": [
                10.329120805886534,
                15.013986462501817,
                20.540113460807664
            ]
        }),
        new BeanstalkFoodBase(7, <BeanstalkFoodModel>{
            "place": 7,
            "item": "FoodG6",
            "effect": "Boosts coins dropped by mobs by [%.",
            "stacks": [
                10000,
                100000,
                1000000
            ],
            "bonuses": [
                17.215201343144223,
                25.02331077083636,
                34.23352243467944
            ]
        }),
        new BeanstalkFoodBase(8, <BeanstalkFoodModel>{
            "place": 8,
            "item": "FoodG7",
            "effect": "Increases Fishing Efficiency by [%.",
            "stacks": [
                10000,
                100000,
                1000000
            ],
            "bonuses": [
                22.953601790858965,
                33.364414361115145,
                45.64469657957258
            ]
        }),
        new BeanstalkFoodBase(9, <BeanstalkFoodModel>{
            "place": 9,
            "item": "FoodG8",
            "effect": "Claiming AFK gains levels up shrines [% faster.",
            "stacks": [
                10000,
                100000,
                1000000
            ],
            "bonuses": [
                11.476800895429482,
                16.682207180557572,
                22.82234828978629
            ]
        }),
        new BeanstalkFoodBase(10, <BeanstalkFoodModel>{
            "place": 10,
            "item": "FoodG9",
            "effect": "STR AGI WIS and LUK all increased by [%.",
            "stacks": [
                10000,
                100000,
                1000000
            ],
            "bonuses": [
                5.738400447714741,
                8.341103590278786,
                11.411174144893145
            ]
        }),
        new BeanstalkFoodBase(11, <BeanstalkFoodModel>{
            "place": 11,
            "item": "FoodG10",
            "effect": "Claiming AFK gives Sailing AFK time [% chance.",
            "stacks": [
                10000,
                100000,
                1000000
            ],
            "bonuses": [
                13.198321029743905,
                19.18453825764121,
                26.24570053325424
            ]
        }),
        new BeanstalkFoodBase(12, <BeanstalkFoodModel>{
            "place": 12,
            "item": "FoodG11",
            "effect": "Increases Class EXP gain by [%.",
            "stacks": [
                10000,
                100000,
                1000000
            ],
            "bonuses": [
                22.953601790858965,
                33.364414361115145,
                45.64469657957258
            ]
        }),
        new BeanstalkFoodBase(13, <BeanstalkFoodModel>{
            "place": 13,
            "item": "FoodG12",
            "effect": "Increases all AFK Gains rate by [%.",
            "stacks": [
                10000,
                100000,
                1000000
            ],
            "bonuses": [
                2.295360179085897,
                3.336441436111515,
                4.564469657957258
            ]
        }),
        new BeanstalkFoodBase(14, <BeanstalkFoodModel>{
            "place": 14,
            "item": "FoodG13",
            "effect": "Increases Drop Rate by [%.",
            "stacks": [
                10000,
                100000,
                1000000
            ],
            "bonuses": [
                4.590720358171794,
                6.67288287222303,
                9.128939315914517
            ]
        }),
        new BeanstalkFoodBase(15, <BeanstalkFoodModel>{
            "place": 15,
            "item": "FoodG14",
            "effect": "Increases Spelunking EXP gain by [%.",
            "stacks": [
                10000,
                100000,
                1000000
            ],
            "bonuses": [
                0.5738400447714742,
                0.8341103590278788,
                1.1411174144893146
            ]
        }),
        new BeanstalkFoodBase(16, <BeanstalkFoodModel>{
            "place": 16,
            "item": "FoodG15",
            "effect": "Increases Joe Momma by [%.",
            "stacks": [
                10000,
                100000,
                1000000
            ],
            "bonuses": [
                1.1476800895429484,
                1.6682207180557576,
                2.282234828978629
            ]
        })    
]
}
