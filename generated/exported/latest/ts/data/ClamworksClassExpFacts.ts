import { ClamworksClassExpModel } from '../model/clamworksClassExpModel';

export class ClamworksClassExpBase { constructor(public index: number, public data: ClamworksClassExpModel) { } }



export const initClamworksClassExpFacts = () => {
    return [    
        new ClamworksClassExpBase(0, <ClamworksClassExpModel>{
            "per": 5,
            "above": 8
        })    
]
}
