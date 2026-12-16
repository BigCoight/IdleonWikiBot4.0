import { TomeBonusRuleModel } from '../model/tomeBonusRuleModel';
import { TomeEpilogueShapeModel } from '../model/tomeEpilogueShapeModel';
import { TomeRulesModel } from '../model/tomeRulesModel';

export class TomeRulesBase { constructor(public index: number, public data: TomeRulesModel) { } }



export const initTomeRulesFacts = () => {
    return [    
        new TomeRulesBase(0, <TomeRulesModel>{
            "bonuses": [
                {
                    "bonus": 0,
                    "coefficient": 10,
                    "fromPoints": 0,
                    "step": 100,
                    "power": 0.7,
                    "slot": undefined,
                    "upgrade": undefined,
                    "bubble": undefined,
                    "beside": undefined,
                    "label": 0
                },
                {
                    "bonus": 1,
                    "coefficient": 4,
                    "fromPoints": 4000,
                    "step": 100,
                    "power": 0.7,
                    "slot": 196,
                    "upgrade": undefined,
                    "bubble": undefined,
                    "beside": undefined,
                    "label": 1
                },
                {
                    "bonus": 2,
                    "coefficient": 2,
                    "fromPoints": 8000,
                    "step": 100,
                    "power": 0.7,
                    "slot": 197,
                    "upgrade": undefined,
                    "bubble": undefined,
                    "beside": undefined,
                    "label": 2
                },
                {
                    "bonus": 3,
                    "coefficient": undefined,
                    "fromPoints": 0,
                    "step": undefined,
                    "power": undefined,
                    "slot": undefined,
                    "upgrade": undefined,
                    "bubble": "W8",
                    "beside": undefined,
                    "label": 3
                },
                {
                    "bonus": 4,
                    "coefficient": undefined,
                    "fromPoints": 0,
                    "step": undefined,
                    "power": undefined,
                    "slot": undefined,
                    "upgrade": undefined,
                    "bubble": "A9",
                    "beside": undefined,
                    "label": 4
                },
                {
                    "bonus": 5,
                    "coefficient": undefined,
                    "fromPoints": 0,
                    "step": undefined,
                    "power": undefined,
                    "slot": undefined,
                    "upgrade": undefined,
                    "bubble": "M9",
                    "beside": undefined,
                    "label": 5
                },
                {
                    "bonus": 6,
                    "coefficient": 4,
                    "fromPoints": 0,
                    "step": 1000,
                    "power": 0.4,
                    "slot": undefined,
                    "upgrade": 0,
                    "bubble": undefined,
                    "beside": 0,
                    "label": 0
                },
                {
                    "bonus": 7,
                    "coefficient": 3,
                    "fromPoints": 0,
                    "step": 1000,
                    "power": 0.3,
                    "slot": undefined,
                    "upgrade": 27,
                    "bubble": undefined,
                    "beside": 2,
                    "label": 2
                }
            ],
            "epilogue": {
                "step": 100,
                "power": 0.7,
                "half": 25
            },
            "nametagResetSeconds": 2628000
        })    
]
}
