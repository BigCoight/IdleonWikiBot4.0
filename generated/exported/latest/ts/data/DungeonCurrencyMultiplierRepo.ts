import { DungeonCurrencyMultiplierModel } from '../model/dungeonCurrencyMultiplierModel';

export class DungeonCurrencyMultiplierBase { constructor(public index: number, public data: DungeonCurrencyMultiplierModel) { } }



export const initDungeonCurrencyMultiplierRepo = () => {
    return [    
        new DungeonCurrencyMultiplierBase(0, <DungeonCurrencyMultiplierModel>{
            "fact": "dungeon_credit_rules",
            "rule": "DungeonCredit_Bonus",
            "arguments": [
                1
            ],
            "bound": {},
            "item": "DungCredits1"
        }),
        new DungeonCurrencyMultiplierBase(1, <DungeonCurrencyMultiplierModel>{
            "fact": "dungeon_credit_rules",
            "rule": "DungeonCredit_Bonus2",
            "arguments": [
                1
            ],
            "bound": {},
            "item": "DungCredits2"
        })    
]
}
