import { ScurgeKillModel } from '../model/scurgeKillModel';

export class ScurgeKillBase { constructor(public index: number, public data: ScurgeKillModel) { } }



export const initScurgeKillFacts = () => {
    return [    
        new ScurgeKillBase(0, <ScurgeKillModel>{
            "monster": "w7a6"
        })    
]
}
