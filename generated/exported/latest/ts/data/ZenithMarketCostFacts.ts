import { ZenithMarketCostModel } from '../model/zenithMarketCostModel';

export class ZenithMarketCostBase { constructor(public index: number, public data: ZenithMarketCostModel) { } }



export const initZenithMarketCostFacts = () => {
    return [    
        new ZenithMarketCostBase(0, <ZenithMarketCostModel>{
            "baseColumn": 1,
            "growthColumn": 2,
            "floorBelow": 1000000
        })    
]
}
