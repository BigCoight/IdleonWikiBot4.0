import { GameText } from '../model/gameText';
import { MonumentChestModel } from '../model/monumentChestModel';
import { RuleFormulaModel } from '../model/ruleFormulaModel';

export class MonumentChestBase { constructor(public index: number, public data: MonumentChestModel) { } }



export const initMonumentChestRepo = () => {
    return [    
        new MonumentChestBase(0, <MonumentChestModel>{
            "monument": "Bravery",
            "least": {
                "fact": "monument_chest_levels",
                "rule": "Bravery_ChestLevel",
                "arguments": [],
                "bound": {
                    "roll": 0
                }
            },
            "most": {
                "fact": "monument_chest_levels",
                "rule": "Bravery_ChestLevel",
                "arguments": [],
                "bound": {
                    "roll": 0.999999999999
                }
            },
            "raised": {
                "fact": "monument_chest_levels",
                "rule": "Bravery_ChestBonusLevel",
                "arguments": [],
                "bound": {}
            },
            "bonusLevels": {
                "fact": "monument_bonus_levels",
                "rule": "AllMonuments_BonusLVs",
                "arguments": [],
                "bound": {}
            },
            "companionName": new GameText("Royal Egg"),
            "companionBonus": 100
        }),
        new MonumentChestBase(1, <MonumentChestModel>{
            "monument": "Justice",
            "least": {
                "fact": "monument_chest_levels",
                "rule": "Justice_ChestLevel",
                "arguments": [],
                "bound": {
                    "roll": 0
                }
            },
            "most": {
                "fact": "monument_chest_levels",
                "rule": "Justice_ChestLevel",
                "arguments": [],
                "bound": {
                    "roll": 0.999999999999
                }
            },
            "raised": {
                "fact": "monument_chest_levels",
                "rule": "Justice_ChestBonusLevel",
                "arguments": [],
                "bound": {}
            },
            "bonusLevels": {
                "fact": "monument_bonus_levels",
                "rule": "AllMonuments_BonusLVs",
                "arguments": [],
                "bound": {}
            },
            "companionName": new GameText("Royal Egg"),
            "companionBonus": 100
        }),
        new MonumentChestBase(2, <MonumentChestModel>{
            "monument": "Wisdom",
            "least": {
                "fact": "monument_chest_levels",
                "rule": "Wisdom_ChestLevel",
                "arguments": [],
                "bound": {
                    "roll": 0
                }
            },
            "most": {
                "fact": "monument_chest_levels",
                "rule": "Wisdom_ChestLevel",
                "arguments": [],
                "bound": {
                    "roll": 0.999999999999
                }
            },
            "raised": {
                "fact": "monument_chest_levels",
                "rule": "Wisdom_ChestBonusLevel",
                "arguments": [],
                "bound": {}
            },
            "bonusLevels": {
                "fact": "monument_bonus_levels",
                "rule": "AllMonuments_BonusLVs",
                "arguments": [],
                "bound": {}
            },
            "companionName": new GameText("Royal Egg"),
            "companionBonus": 100
        })    
]
}
