import { NamedIndexModel } from '../model/namedIndexModel';

export class NamedIndexBase { constructor(public index: number, public data: NamedIndexModel) { } }



export const initObolRarityRepo = () => {
    return [    
        new NamedIndexBase(0, <NamedIndexModel>{
            "index": 0,
            "name": "Bronze"
        }),
        new NamedIndexBase(1, <NamedIndexModel>{
            "index": 1,
            "name": "Silver"
        }),
        new NamedIndexBase(2, <NamedIndexModel>{
            "index": 2,
            "name": "Gold"
        }),
        new NamedIndexBase(3, <NamedIndexModel>{
            "index": 3,
            "name": "Platinum"
        }),
        new NamedIndexBase(4, <NamedIndexModel>{
            "index": 4,
            "name": "Pink"
        }),
        new NamedIndexBase(5, <NamedIndexModel>{
            "index": 5,
            "name": "Void"
        })    
]
}
