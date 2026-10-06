import { OutpostCommandRankModel } from '../model/outpostCommandRankModel';

export class OutpostCommandRankBase { constructor(public index: number, public data: OutpostCommandRankModel) { } }



export const initOutpostCommandRankFacts = () => {
    return [    
        new OutpostCommandRankBase(0, <OutpostCommandRankModel>{
            "upgrade": 73,
            "rank": 1,
            "adds": "Worker",
            "cycle": 4,
            "glorifiedAdds": "Worker"
        }),
        new OutpostCommandRankBase(1, <OutpostCommandRankModel>{
            "upgrade": 73,
            "rank": 2,
            "adds": "Trader",
            "cycle": 4,
            "glorifiedAdds": "Worker"
        }),
        new OutpostCommandRankBase(2, <OutpostCommandRankModel>{
            "upgrade": 73,
            "rank": 3,
            "adds": "Guard",
            "cycle": 4,
            "glorifiedAdds": "Worker"
        }),
        new OutpostCommandRankBase(3, <OutpostCommandRankModel>{
            "upgrade": 73,
            "rank": 4,
            "adds": "Surveyor",
            "cycle": 4,
            "glorifiedAdds": "Worker"
        }),
        new OutpostCommandRankBase(4, <OutpostCommandRankModel>{
            "upgrade": 73,
            "rank": 5,
            "adds": "Worker",
            "cycle": 4,
            "glorifiedAdds": "Worker"
        }),
        new OutpostCommandRankBase(5, <OutpostCommandRankModel>{
            "upgrade": 73,
            "rank": 6,
            "adds": "Trader",
            "cycle": 4,
            "glorifiedAdds": "Worker"
        }),
        new OutpostCommandRankBase(6, <OutpostCommandRankModel>{
            "upgrade": 73,
            "rank": 7,
            "adds": "Guard",
            "cycle": 4,
            "glorifiedAdds": "Worker"
        }),
        new OutpostCommandRankBase(7, <OutpostCommandRankModel>{
            "upgrade": 73,
            "rank": 8,
            "adds": "Surveyor",
            "cycle": 4,
            "glorifiedAdds": "Worker"
        })    
]
}
