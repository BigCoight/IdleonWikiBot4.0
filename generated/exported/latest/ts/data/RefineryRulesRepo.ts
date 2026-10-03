import { RefineryRulesModel } from '../model/refineryRulesModel';

export class RefineryRulesBase { constructor(public index: number, public data: RefineryRulesModel) { } }



export const initRefineryRulesRepo = () => {
    return [    
        new RefineryRulesBase(0, <RefineryRulesModel>{
            "powerCaps": [
                50,
                50,
                200,
                800,
                3000,
                8000,
                14000,
                20000,
                30000,
                40000,
                50000,
                65000,
                80000,
                100000,
                200000,
                300000,
                400000,
                500000,
                600000,
                700000,
                800000,
                900000,
                1000000,
                1000000,
                1000000,
                1000000
            ]
        })    
]
}
