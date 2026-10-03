import { BubbaFillsModel } from '../model/bubbaFillsModel';

export class BubbaFillsBase { constructor(public index: number, public data: BubbaFillsModel) { } }



export const initBubbaFillsRepo = () => {
    return [    
        new BubbaFillsBase(0, <BubbaFillsModel>{
            "patsCap": 3,
            "happinessMost": 2,
            "happinessHalf": 200,
            "discounts": [
                4,
                18,
                26
            ],
            "smokeMeatMultipliers": [
                2,
                3,
                4,
                6,
                10
            ]
        })    
]
}
