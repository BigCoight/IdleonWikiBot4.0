import { ForgeCardDropModel } from '../model/forgeCardDropModel';
import { ForgeCardTabModel } from '../model/forgeCardTabModel';

export class ForgeCardDropBase { constructor(public index: number, public data: ForgeCardDropModel) { } }



export const initForgeCardDropRepo = () => {
    return [    
        new ForgeCardDropBase(0, <ForgeCardDropModel>{
            "tabs": [
                {
                    "tab": 1,
                    "firstSlot": 1,
                    "lastSlot": 4,
                    "card": "CardsC16",
                    "roll": 100
                },
                {
                    "tab": 2,
                    "firstSlot": 5,
                    "lastSlot": 8,
                    "card": "CardsD16",
                    "roll": 400
                },
                {
                    "tab": 3,
                    "firstSlot": 9,
                    "lastSlot": 12,
                    "card": "CardsD16",
                    "roll": 100000
                },
                {
                    "tab": 4,
                    "firstSlot": 13,
                    "lastSlot": 16,
                    "card": "CardsD16",
                    "roll": 100000
                }
            ],
            "moreThanBars": 3,
            "exponent": 0.6,
            "bonusRoundedUp": true,
            "bonusPerLevel": 2,
            "bonusDivisor": 100,
            "bonusUpgrade": 5,
            "bonusMaxLevel": 60
        })    
]
}
