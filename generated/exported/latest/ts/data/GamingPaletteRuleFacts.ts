import { GamingPaletteRuleModel } from '../model/gamingPaletteRuleModel';

export class GamingPaletteRuleBase { constructor(public index: number, public data: GamingPaletteRuleModel) { } }



export const initGamingPaletteRuleFacts = () => {
    return [    
        new GamingPaletteRuleBase(0, <GamingPaletteRuleModel>{
            "decayHalf": 25,
            "scaleLess": 0.05,
            "scaleLeast": 1.2
        })    
]
}
