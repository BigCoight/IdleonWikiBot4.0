import { GamingCrownsModel } from '../model/gamingCrownsModel';

export class GamingCrownsBase { constructor(public index: number, public data: GamingCrownsModel) { } }



export const initGamingCrownFacts = () => {
    return [    
        new GamingCrownsBase(0, <GamingCrownsModel>{
            "rowRolls": 9,
            "rowChance": 0.348,
            "columnRolls": 9,
            "columnChance": 0.9,
            "displayGrowth": 1.111
        })    
]
}
