import { JewelRulesModel } from '../model/jewelRulesModel';

export class JewelRulesBase { constructor(public index: number, public data: JewelRulesModel) { } }



export const initJewelRulesFacts = () => {
    return [    
        new JewelRulesBase(0, <JewelRulesModel>{
            "node": 8,
            "exempt": [
                19
            ]
        })    
]
}
