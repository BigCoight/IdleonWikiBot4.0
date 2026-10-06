import { AlchemyRulesModel } from '../model/alchemyRulesModel';

export class AlchemyRulesBase { constructor(public index: number, public data: AlchemyRulesModel) { } }



export const initAlchemyRulesFacts = () => {
    return [    
        new AlchemyRulesBase(0, <AlchemyRulesModel>{
            "unlockFixed": [
                0.01,
                0.15,
                0.75,
                5,
                20
            ],
            "unlockScale": 3,
            "unlockShift": 3,
            "unlockPower": 2.2,
            "unlockGrowth": 1.3,
            "vialLiquidPerLevel": 3,
            "vialDice": 100,
            "vialMaxLevel": 13
        })    
]
}
