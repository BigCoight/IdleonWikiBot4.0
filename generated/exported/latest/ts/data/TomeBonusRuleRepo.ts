import { TomeBonusRuleModel } from '../model/tomeBonusRuleModel';

export class TomeBonusRuleBase { constructor(public index: number, public data: TomeBonusRuleModel) { } }



export const initTomeBonusRuleRepo = () => {
    return [    
        new TomeBonusRuleBase(0, <TomeBonusRuleModel>{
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
        }),
        new TomeBonusRuleBase(1, <TomeBonusRuleModel>{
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
        }),
        new TomeBonusRuleBase(2, <TomeBonusRuleModel>{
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
        }),
        new TomeBonusRuleBase(3, <TomeBonusRuleModel>{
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
        }),
        new TomeBonusRuleBase(4, <TomeBonusRuleModel>{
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
        }),
        new TomeBonusRuleBase(5, <TomeBonusRuleModel>{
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
        }),
        new TomeBonusRuleBase(6, <TomeBonusRuleModel>{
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
        }),
        new TomeBonusRuleBase(7, <TomeBonusRuleModel>{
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
        })    
]
}
