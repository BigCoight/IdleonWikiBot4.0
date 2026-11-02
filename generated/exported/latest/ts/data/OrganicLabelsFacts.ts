import { OrganicLabelsModel } from '../model/organicLabelsModel';

export class OrganicLabelsBase { constructor(public index: number, public data: OrganicLabelsModel) { } }



export const initOrganicLabelsFacts = () => {
    return [    
        new OrganicLabelsBase(0, <OrganicLabelsModel>{
            "list": 50,
            "bonus": 2,
            "levels": 1.5
        })    
]
}
