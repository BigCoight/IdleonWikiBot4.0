import { MarbleDropsModel } from '../model/marbleDropsModel';

export class MarbleDropsBase { constructor(public index: number, public data: MarbleDropsModel) { } }



export const initMarbleDropsFacts = () => {
    return [    
        new MarbleDropsBase(0, <MarbleDropsModel>{
            "mapSpan": 50,
            "early": 100,
            "itemStem": "RGshard",
            "scale": 1
        })    
]
}
