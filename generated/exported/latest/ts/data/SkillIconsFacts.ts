import { SkillIconsModel } from '../model/skillIconsModel';

export class SkillIconsBase { constructor(public index: number, public data: SkillIconsModel) { } }



export const initSkillIconsFacts = () => {
    return [    
        new SkillIconsBase(0, <SkillIconsModel>{
            "offset": 41
        })    
]
}
