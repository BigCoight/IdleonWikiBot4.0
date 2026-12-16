import { BraverySwordModel } from '../model/braverySwordModel';
import { GameText } from '../model/gameText';
import { RuleFormulaModel } from '../model/ruleFormulaModel';
import { RulePriceModel } from '../model/rulePriceModel';
import { SchematicModel } from '../model/schematicModel';

export class BraverySwordBase { constructor(public index: number, public data: BraverySwordModel) { } }



export const initBraverySwordRepo = () => {
    return [    
        new BraverySwordBase(0, <BraverySwordModel>{
            "most": {
                "fact": "bravery_sword_rules",
                "rule": "Bravery_MaxDMG",
                "arguments": [
                    0,
                    0
                ],
                "bound": {}
            },
            "least": {
                "fact": "bravery_sword_rules",
                "rule": "Bravery_MinDMG",
                "arguments": [
                    0,
                    0
                ],
                "bound": {}
            },
            "study": {
                "fact": "bravery_study",
                "rule": "StudyBolaiaBonuses",
                "arguments": [
                    3,
                    0
                ],
                "input": "L",
                "named": undefined,
                "page": {}
            },
            "story": {
                "index": 24,
                "name": new GameText("The_Story_Changes_Over_Time..."),
                "bonus": 1
            },
            "reroll": {
                "index": 40,
                "name": new GameText("Reroll_Keeper"),
                "bonus": 10
            }
        })    
]
}
