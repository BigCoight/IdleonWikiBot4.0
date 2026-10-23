import { AlchemyGiftBandModel } from '../model/alchemyGiftBandModel';
import { AlchemyRulesRowModel } from '../model/alchemyRulesRowModel';

export class AlchemyRulesRowBase { constructor(public index: number, public data: AlchemyRulesRowModel) { } }



export const initAlchemyRules = () => {
    return [    
        new AlchemyRulesRowBase(0, <AlchemyRulesRowModel>{
            "unlockFixed": [
                0.01,
                0.15,
                0.75,
                5,
                20
            ],
            "unlockScale": 3,
            "unlockShift": 3,
            "unlockPower": 2.2,
            "unlockGrowth": 1.3,
            "vialLiquidPerLevel": 3,
            "vialDice": 100,
            "vialMaxLevel": 13,
            "bands": [
                {
                    "below": 0.0003,
                    "items": [
                        "EquipmentHats21"
                    ],
                    "pick": undefined,
                    "per": undefined,
                    "bands": undefined,
                    "otherwise": undefined,
                    "belowThen": undefined,
                    "classLevelAbove": 30,
                    "skillLevelBelow": undefined,
                    "skill": undefined,
                    "stampUnowned": undefined,
                    "giftsBelow": undefined
                },
                {
                    "below": 0.32,
                    "items": [
                        "PremiumGem"
                    ],
                    "pick": undefined,
                    "per": undefined,
                    "bands": undefined,
                    "otherwise": undefined,
                    "belowThen": 0.35,
                    "classLevelAbove": undefined,
                    "skillLevelBelow": 20,
                    "skill": undefined,
                    "stampUnowned": undefined,
                    "giftsBelow": undefined
                },
                {
                    "below": 0.36,
                    "items": [
                        "ExpBalloon1"
                    ],
                    "pick": undefined,
                    "per": undefined,
                    "bands": undefined,
                    "otherwise": undefined,
                    "belowThen": undefined,
                    "classLevelAbove": undefined,
                    "skillLevelBelow": undefined,
                    "skill": undefined,
                    "stampUnowned": undefined,
                    "giftsBelow": undefined
                },
                {
                    "below": 0.4037,
                    "items": [],
                    "pick": undefined,
                    "per": undefined,
                    "bands": [
                        {
                            "below": 0.39,
                            "items": [
                                "Timecandy1"
                            ],
                            "pick": undefined,
                            "per": undefined,
                            "bands": undefined,
                            "otherwise": undefined,
                            "belowThen": undefined,
                            "classLevelAbove": undefined,
                            "skillLevelBelow": undefined,
                            "skill": undefined,
                            "stampUnowned": undefined,
                            "giftsBelow": undefined
                        },
                        {
                            "below": 0.4,
                            "items": [
                                "Timecandy2"
                            ],
                            "pick": undefined,
                            "per": undefined,
                            "bands": undefined,
                            "otherwise": undefined,
                            "belowThen": undefined,
                            "classLevelAbove": undefined,
                            "skillLevelBelow": undefined,
                            "skill": undefined,
                            "stampUnowned": undefined,
                            "giftsBelow": undefined
                        },
                        {
                            "below": 0.403,
                            "items": [
                                "Timecandy3"
                            ],
                            "pick": undefined,
                            "per": undefined,
                            "bands": undefined,
                            "otherwise": undefined,
                            "belowThen": undefined,
                            "classLevelAbove": undefined,
                            "skillLevelBelow": undefined,
                            "skill": undefined,
                            "stampUnowned": undefined,
                            "giftsBelow": undefined
                        },
                        {
                            "below": 0.4035,
                            "items": [
                                "Timecandy4"
                            ],
                            "pick": undefined,
                            "per": undefined,
                            "bands": undefined,
                            "otherwise": undefined,
                            "belowThen": undefined,
                            "classLevelAbove": undefined,
                            "skillLevelBelow": undefined,
                            "skill": undefined,
                            "stampUnowned": undefined,
                            "giftsBelow": undefined
                        },
                        {
                            "below": undefined,
                            "items": [
                                "Timecandy5"
                            ],
                            "pick": undefined,
                            "per": undefined,
                            "bands": undefined,
                            "otherwise": undefined,
                            "belowThen": undefined,
                            "classLevelAbove": undefined,
                            "skillLevelBelow": undefined,
                            "skill": undefined,
                            "stampUnowned": undefined,
                            "giftsBelow": undefined
                        }
                    ],
                    "otherwise": [
                        "PremiumGem"
                    ],
                    "belowThen": undefined,
                    "classLevelAbove": undefined,
                    "skillLevelBelow": undefined,
                    "skill": undefined,
                    "stampUnowned": undefined,
                    "giftsBelow": 100
                },
                {
                    "below": 0.411,
                    "items": [
                        "Line6"
                    ],
                    "pick": undefined,
                    "per": undefined,
                    "bands": undefined,
                    "otherwise": undefined,
                    "belowThen": undefined,
                    "classLevelAbove": undefined,
                    "skillLevelBelow": undefined,
                    "skill": 4,
                    "stampUnowned": undefined,
                    "giftsBelow": undefined
                },
                {
                    "below": 0.6,
                    "items": [
                        "EquipmentStatues1",
                        "EquipmentStatues2",
                        "EquipmentStatues3",
                        "EquipmentStatues4",
                        "EquipmentStatues5",
                        "EquipmentStatues6",
                        "EquipmentStatues7",
                        "EquipmentStatues8"
                    ],
                    "pick": "random",
                    "per": undefined,
                    "bands": undefined,
                    "otherwise": undefined,
                    "belowThen": undefined,
                    "classLevelAbove": undefined,
                    "skillLevelBelow": undefined,
                    "skill": undefined,
                    "stampUnowned": undefined,
                    "giftsBelow": undefined
                },
                {
                    "below": 0.605,
                    "items": [
                        "StampA23"
                    ],
                    "pick": undefined,
                    "per": undefined,
                    "bands": undefined,
                    "otherwise": undefined,
                    "belowThen": undefined,
                    "classLevelAbove": undefined,
                    "skillLevelBelow": undefined,
                    "skill": undefined,
                    "stampUnowned": [
                        0,
                        22
                    ],
                    "giftsBelow": undefined
                },
                {
                    "below": 0.615,
                    "items": [
                        "StoneZ1"
                    ],
                    "pick": undefined,
                    "per": undefined,
                    "bands": undefined,
                    "otherwise": undefined,
                    "belowThen": undefined,
                    "classLevelAbove": undefined,
                    "skillLevelBelow": undefined,
                    "skill": undefined,
                    "stampUnowned": undefined,
                    "giftsBelow": 100
                },
                {
                    "below": 0.75,
                    "items": [
                        "FoodPotYe1",
                        "FoodPotYe2",
                        "FoodPotYe3"
                    ],
                    "pick": "class_level",
                    "per": 33,
                    "bands": undefined,
                    "otherwise": undefined,
                    "belowThen": undefined,
                    "classLevelAbove": undefined,
                    "skillLevelBelow": undefined,
                    "skill": undefined,
                    "stampUnowned": undefined,
                    "giftsBelow": undefined
                },
                {
                    "below": 0.753,
                    "items": [
                        "StampC9"
                    ],
                    "pick": undefined,
                    "per": undefined,
                    "bands": undefined,
                    "otherwise": undefined,
                    "belowThen": undefined,
                    "classLevelAbove": undefined,
                    "skillLevelBelow": undefined,
                    "skill": undefined,
                    "stampUnowned": [
                        2,
                        8
                    ],
                    "giftsBelow": undefined
                },
                {
                    "below": undefined,
                    "items": [
                        "Quest25"
                    ],
                    "pick": undefined,
                    "per": undefined,
                    "bands": undefined,
                    "otherwise": undefined,
                    "belowThen": undefined,
                    "classLevelAbove": undefined,
                    "skillLevelBelow": undefined,
                    "skill": undefined,
                    "stampUnowned": undefined,
                    "giftsBelow": undefined
                }
            ],
            "whileQuest": "Goldric4",
            "also": "Quest26"
        })    
]
}
