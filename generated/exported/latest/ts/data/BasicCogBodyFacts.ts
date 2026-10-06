import { BasicCogBodyModel } from '../model/basicCogBodyModel';

export class BasicCogBodyBase { constructor(public index: number, public data: BasicCogBodyModel) { } }



export const initBasicCogBodyFacts = () => {
    return [    
        new BasicCogBodyBase(0, <BasicCogBodyModel>{
            "code": "A00",
            "name": "Cog",
            "rank": undefined
        }),
        new BasicCogBodyBase(1, <BasicCogBodyModel>{
            "code": "A0",
            "name": "Cog",
            "rank": 0
        }),
        new BasicCogBodyBase(2, <BasicCogBodyModel>{
            "code": "A1",
            "name": "Average",
            "rank": 1
        }),
        new BasicCogBodyBase(3, <BasicCogBodyModel>{
            "code": "A2",
            "name": "Spur",
            "rank": 2
        }),
        new BasicCogBodyBase(4, <BasicCogBodyModel>{
            "code": "A3",
            "name": "Stacked",
            "rank": 3
        }),
        new BasicCogBodyBase(5, <BasicCogBodyModel>{
            "code": "A4",
            "name": "Deckered",
            "rank": 4
        }),
        new BasicCogBodyBase(6, <BasicCogBodyModel>{
            "code": "B0",
            "name": "Double",
            "rank": 0
        }),
        new BasicCogBodyBase(7, <BasicCogBodyModel>{
            "code": "B1",
            "name": "Trips",
            "rank": 1
        }),
        new BasicCogBodyBase(8, <BasicCogBodyModel>{
            "code": "B2",
            "name": "Trabble",
            "rank": 2
        }),
        new BasicCogBodyBase(9, <BasicCogBodyModel>{
            "code": "B3",
            "name": "Quad",
            "rank": 3
        }),
        new BasicCogBodyBase(10, <BasicCogBodyModel>{
            "code": "B4",
            "name": "Penta",
            "rank": 4
        })    
]
}
