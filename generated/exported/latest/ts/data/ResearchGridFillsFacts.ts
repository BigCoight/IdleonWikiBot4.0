import { MenagerieLegendTalentsModel } from '../model/menagerieLegendTalentsModel';
import { ResearchGridArctisModel } from '../model/researchGridArctisModel';
import { ResearchGridFillsModel } from '../model/researchGridFillsModel';

export class ResearchGridFillsBase { constructor(public index: number, public data: ResearchGridFillsModel) { } }



export const initResearchGridFillsFacts = () => {
    return [    
        new ResearchGridFillsBase(0, <ResearchGridFillsModel>{
            "dollarScales": {
                "31": 25
            },
            "legendTalents": {
                "130": [
                    2,
                    13,
                    3,
                    18,
                    5
                ],
                "131": [
                    9,
                    23,
                    33,
                    1,
                    16
                ],
                "132": [
                    20,
                    31,
                    19,
                    27,
                    8
                ],
                "152": [
                    34,
                    30,
                    29,
                    6,
                    26
                ]
            },
            "arctis": {
                "square": 173,
                "companion": 0,
                "owned": "Arctis nods in approval... all Research Grid bonuses are 1.05x higher",
                "other": "You are now permanently linked to Arctis on all characters.",
                "allBonus": 5
            },
            "menagerieLegendTalents": {
                "unlock": 19,
                "levels": 3,
                "talents": [
                    35,
                    33,
                    36,
                    0,
                    20,
                    31,
                    15,
                    32,
                    6
                ]
            },
            "width": 20,
            "size": 240
        })    
]
}
