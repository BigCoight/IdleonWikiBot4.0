import { ConstructionRulesRowModel } from '../model/constructionRulesRowModel';

export class ConstructionRulesRowBase { constructor(public index: number, public data: ConstructionRulesRowModel) { } }



export const initConstructionRules = () => {
    return [    
        new ConstructionRulesRowBase(0, <ConstructionRulesRowModel>{
            "cogShelfLevels": [
                0,
                14,
                39,
                69
            ],
            "cogBuildBases": [
                30,
                200,
                1500,
                10000
            ],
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
