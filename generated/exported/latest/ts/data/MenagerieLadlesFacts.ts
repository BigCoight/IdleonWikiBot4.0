import { MenagerieLadlesModel } from '../model/menagerieLadlesModel';

export class MenagerieLadlesBase { constructor(public index: number, public data: MenagerieLadlesModel) { } }



export const initMenagerieLadlesFacts = () => {
    return [    
        new MenagerieLadlesBase(0, <MenagerieLadlesModel>{
            "seconds": 3600
        })    
]
}
