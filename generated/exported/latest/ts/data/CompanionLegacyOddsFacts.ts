import { CompanionLegacyOddsModel } from '../model/companionLegacyOddsModel';

export class CompanionLegacyOddsBase { constructor(public index: number, public data: CompanionLegacyOddsModel) { } }



export const initCompanionLegacyOddsFacts = () => {
    return [    
        new CompanionLegacyOddsBase(0, <CompanionLegacyOddsModel>{
            "weights": [
                350,
                100,
                40,
                40,
                9,
                9,
                9,
                6.62,
                6.62,
                6.62,
                6.62
            ],
            "multipliers": [
                1,
                1.25,
                1.6,
                2,
                3
            ]
        })    
]
}
