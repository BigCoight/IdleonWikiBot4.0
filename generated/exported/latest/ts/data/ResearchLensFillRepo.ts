import { ResearchLensFillModel } from '../model/researchLensFillModel';

export class ResearchLensFillBase { constructor(public index: number, public data: ResearchLensFillModel) { } }



export const initResearchLensFillRepo = () => {
    return [    
        new ResearchLensFillBase(0, <ResearchLensFillModel>{
            "index": 2,
            "value": 30
        })    
]
}
