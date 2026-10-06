import { SneakingRulesModel } from '../model/sneakingRulesModel';

export class SneakingRulesBase { constructor(public index: number, public data: SneakingRulesModel) { } }



export const initSneakingRulesFacts = () => {
    return [    
        new SneakingRulesBase(0, <SneakingRulesModel>{
            "firstHalf": 50,
            "secondHalf": 900,
            "gemHalf": 1000
        })    
]
}
