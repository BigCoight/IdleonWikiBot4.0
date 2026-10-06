import { CompanionOddsModel } from '../model/companionOddsModel';

export class CompanionOddsBase { constructor(public index: number, public data: CompanionOddsModel) { } }



export const initCompanionOddsFacts = () => {
    return [    
        new CompanionOddsBase(0, <CompanionOddsModel>{
            "tier": 0,
            "thresholds": [
                0.002,
                0.01,
                0.05,
                0.2
            ]
        }),
        new CompanionOddsBase(1, <CompanionOddsModel>{
            "tier": 1,
            "thresholds": [
                0.006,
                0.02,
                0.1,
                0.35
            ]
        }),
        new CompanionOddsBase(2, <CompanionOddsModel>{
            "tier": 2,
            "thresholds": [
                0.014,
                0.039,
                0.219,
                0.62
            ]
        }),
        new CompanionOddsBase(3, <CompanionOddsModel>{
            "tier": 3,
            "thresholds": [
                0.03,
                0.075,
                0.315,
                0.88
            ]
        })    
]
}
