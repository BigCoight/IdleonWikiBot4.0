import { PostOfficeBoxCapModel } from '../model/postOfficeBoxCapModel';

export class PostOfficeBoxCapBase { constructor(public index: number, public data: PostOfficeBoxCapModel) { } }



export const initPostOfficeBoxCapRepo = () => {
    return [    
        new PostOfficeBoxCapBase(0, <PostOfficeBoxCapModel>{
            "box": "Civil War Memory Box",
            "mostBoxes": 400,
            "atMost": [
                400,
                8.478260869565217,
                6
            ]
        }),
        new PostOfficeBoxCapBase(1, <PostOfficeBoxCapModel>{
            "box": "Locally Sourced Organs",
            "mostBoxes": 400,
            "atMost": [
                201,
                37.5,
                18
            ]
        }),
        new PostOfficeBoxCapBase(2, <PostOfficeBoxCapModel>{
            "box": "Magician Starterpack",
            "mostBoxes": 400,
            "atMost": [
                134,
                37.5,
                10.2
            ]
        }),
        new PostOfficeBoxCapBase(3, <PostOfficeBoxCapModel>{
            "box": "Box of Unwanted Stats",
            "mostBoxes": 400,
            "atMost": [
                100,
                112.5,
                18.51063829787234
            ]
        }),
        new PostOfficeBoxCapBase(4, <PostOfficeBoxCapModel>{
            "box": "Dwarven Supplies",
            "mostBoxes": 400,
            "atMost": [
                33.333333333333336,
                28.571428571428573,
                9.473684210526315
            ]
        }),
        new PostOfficeBoxCapBase(5, <PostOfficeBoxCapModel>{
            "box": "Blacksmith Box",
            "mostBoxes": 400,
            "atMost": [
                33.333333333333336,
                48.91304347826087,
                20
            ]
        }),
        new PostOfficeBoxCapBase(6, <PostOfficeBoxCapModel>{
            "box": "Taped Up Timber",
            "mostBoxes": 400,
            "atMost": [
                33.333333333333336,
                28.571428571428573,
                9.473684210526315
            ]
        }),
        new PostOfficeBoxCapBase(7, <PostOfficeBoxCapModel>{
            "box": "Carepack From Mum",
            "mostBoxes": 400,
            "atMost": [
                15.333333333333334,
                19.565217391304348,
                18
            ]
        }),
        new PostOfficeBoxCapBase(8, <PostOfficeBoxCapModel>{
            "box": "Sealed Fishheads",
            "mostBoxes": 400,
            "atMost": [
                33.333333333333336,
                28.571428571428573,
                9.473684210526315
            ]
        }),
        new PostOfficeBoxCapBase(9, <PostOfficeBoxCapModel>{
            "box": "Potion Package",
            "mostBoxes": 400,
            "atMost": [
                46.666666666666664,
                42.857142857142854,
                30
            ]
        }),
        new PostOfficeBoxCapBase(10, <PostOfficeBoxCapModel>{
            "box": "Bug Hunting Supplies",
            "mostBoxes": 400,
            "atMost": [
                33.333333333333336,
                28.571428571428573,
                9.473684210526315
            ]
        }),
        new PostOfficeBoxCapBase(11, <PostOfficeBoxCapModel>{
            "box": "Non Predatory Loot Box",
            "mostBoxes": 400,
            "atMost": [
                33.333333333333336,
                93.75,
                39
            ]
        }),
        new PostOfficeBoxCapBase(12, <PostOfficeBoxCapModel>{
            "box": "Deaths Storage Unit",
            "mostBoxes": 400,
            "atMost": [
                14.666666666666666,
                10.714285714285714,
                9
            ]
        }),
        new PostOfficeBoxCapBase(13, <PostOfficeBoxCapModel>{
            "box": "Utilitarian Capsule",
            "mostBoxes": 400,
            "atMost": [
                3.3333333333333335,
                9.782608695652174,
                23.4
            ]
        }),
        new PostOfficeBoxCapBase(14, <PostOfficeBoxCapModel>{
            "box": "Lazzzy Lootcrate",
            "mostBoxes": 400,
            "atMost": [
                20,
                22.82608695652174,
                21
            ]
        }),
        new PostOfficeBoxCapBase(15, <PostOfficeBoxCapModel>{
            "box": "Science Spare Parts",
            "mostBoxes": 400,
            "atMost": [
                1600,
                28.571428571428573,
                18
            ]
        }),
        new PostOfficeBoxCapBase(16, <PostOfficeBoxCapModel>{
            "box": "Trapping Lockbox",
            "mostBoxes": 400,
            "atMost": [
                33.333333333333336,
                32.608695652173914,
                27
            ]
        }),
        new PostOfficeBoxCapBase(17, <PostOfficeBoxCapModel>{
            "box": "Construction Container",
            "mostBoxes": 400,
            "atMost": [
                100,
                48.91304347826087,
                150
            ]
        }),
        new PostOfficeBoxCapBase(18, <PostOfficeBoxCapModel>{
            "box": "Crate of the Creator",
            "mostBoxes": 400,
            "atMost": [
                33.333333333333336,
                130.43478260869566,
                54
            ]
        }),
        new PostOfficeBoxCapBase(19, <PostOfficeBoxCapModel>{
            "box": "Chefs Essentials",
            "mostBoxes": 400,
            "atMost": [
                1600,
                39.130434782608695,
                52.8
            ]
        }),
        new PostOfficeBoxCapBase(20, <PostOfficeBoxCapModel>{
            "box": "Myriad Crate",
            "mostBoxes": 100000,
            "atMost": [
                333.3333333333333,
                833.1943286071727,
                83.29156223893067
            ]
        }),
        new PostOfficeBoxCapBase(21, <PostOfficeBoxCapModel>{
            "box": "Scurvy C'arr'ate",
            "mostBoxes": 800,
            "atMost": [
                5.333333333333333,
                150,
                15
            ]
        }),
        new PostOfficeBoxCapBase(22, <PostOfficeBoxCapModel>{
            "box": "Box of Gosh",
            "mostBoxes": 800,
            "atMost": [
                50,
                150,
                18
            ]
        }),
        new PostOfficeBoxCapBase(23, <PostOfficeBoxCapModel>{
            "box": "Gaming Lootcrate",
            "mostBoxes": 800,
            "atMost": [
                9.333333333333334,
                150,
                15
            ]
        })    
]
}
