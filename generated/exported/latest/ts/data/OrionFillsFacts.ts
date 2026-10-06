import { OrionFillsModel } from '../model/orionFillsModel';

export class OrionFillsBase { constructor(public index: number, public data: OrionFillsModel) { } }



export const initOrionFillsFacts = () => {
    return [    
        new OrionFillsBase(0, <OrionFillsModel>{
            "perLevel": [
                1,
                0,
                5,
                10,
                0,
                5,
                1,
                20,
                0
            ],
            "discountPerLevel": 10,
            "restartBase": 3
        })    
]
}
