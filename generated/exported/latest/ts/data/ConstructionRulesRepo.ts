import { ConstructionRulesModel } from '../model/constructionRulesModel';

export class ConstructionRulesBase { constructor(public index: number, public data: ConstructionRulesModel) { } }



export const initConstructionRulesRepo = () => {
    return [    
        new ConstructionRulesBase(0, <ConstructionRulesModel>{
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
            ]
        })    
]
}
