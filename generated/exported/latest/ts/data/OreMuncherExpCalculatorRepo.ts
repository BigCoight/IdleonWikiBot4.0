import { OreMuncherExpFormulaModel } from '../model/oreMuncherExpFormulaModel';
import { RuleFormulaModel } from '../model/ruleFormulaModel';

export class OreMuncherExpFormulaBase { constructor(public index: number, public data: OreMuncherExpFormulaModel) { } }



export const initOreMuncherExpCalculatorRepo = () => {
    return [    
        new OreMuncherExpFormulaBase(0, <OreMuncherExpFormulaModel>{
            "exp": {
                "fact": "ore_munch_rules",
                "rule": "ExpReq",
                "arguments": [
                    0,
                    0
                ],
                "bound": {}
            }
        })    
]
}
