import { MaxLevelRuleModel } from '../model/maxLevelRuleModel';
import { MaxLevelRulesModel } from '../model/maxLevelRulesModel';
import { TowerMaxModel } from '../model/towerMaxModel';
import { VaultMaxModel } from '../model/vaultMaxModel';

export class MaxLevelRulesBase { constructor(public index: number, public data: MaxLevelRulesModel) { } }



export const initMaxLevelRulesFacts = () => {
    return [    
        new MaxLevelRulesBase(0, <MaxLevelRulesModel>{
            "rules": {
                "AtomCollider.AtomMaxLv": {
                    "base": 20,
                    "sources": [
                        {
                            "block": "GamingStatType",
                            "bonus": "SuperBitType",
                            "number": 23,
                            "times": 10,
                            "cap": undefined
                        },
                        {
                            "block": "Windwalker",
                            "bonus": "CompassBonus",
                            "number": 53,
                            "times": 1,
                            "cap": undefined
                        },
                        {
                            "block": "Summoning",
                            "bonus": "EventShopOwned",
                            "number": 28,
                            "times": 20,
                            "cap": undefined
                        },
                        {
                            "block": "MenagerieStuff",
                            "bonus": "BoostQTY",
                            "number": 17,
                            "times": 1,
                            "cap": undefined
                        }
                    ],
                    "exempt": [],
                    "every": undefined,
                    "row": undefined
                },
                "CookingR.CookingMealMaxLVlol": {
                    "base": 30,
                    "sources": [
                        {
                            "block": "Sailing",
                            "bonus": "ArtifactBonus",
                            "number": 17,
                            "times": 1,
                            "cap": undefined
                        },
                        {
                            "block": "Ninja",
                            "bonus": "EmporiumBonus",
                            "number": 20,
                            "times": 10,
                            "cap": undefined
                        },
                        {
                            "block": "Ninja",
                            "bonus": "EmporiumBonus",
                            "number": 21,
                            "times": 10,
                            "cap": undefined
                        },
                        {
                            "block": "Spelunk",
                            "bonus": "DoWeHaveLoreN1",
                            "number": 5,
                            "times": 30,
                            "cap": undefined
                        },
                        {
                            "block": "Summoning",
                            "bonus": "GrimoireUpgBonus",
                            "number": 26,
                            "times": 1,
                            "cap": 20
                        },
                        {
                            "block": "MenagerieStuff",
                            "bonus": "UnlockOwned",
                            "number": 20,
                            "times": 10,
                            "cap": undefined
                        }
                    ],
                    "exempt": [],
                    "every": undefined,
                    "row": undefined
                },
                "Divinity.BlessingMaxLV": {
                    "base": 100,
                    "sources": [
                        {
                            "block": "Thingies",
                            "bonus": "CoralKidUpgBonus",
                            "number": 1,
                            "times": 1,
                            "cap": undefined
                        },
                        {
                            "block": "Minehead",
                            "bonus": "BonusQTY",
                            "number": 9,
                            "times": 1,
                            "cap": undefined
                        },
                        {
                            "block": "Summoning",
                            "bonus": "VaultUpgBonus",
                            "number": 76,
                            "times": 1,
                            "cap": undefined
                        },
                        {
                            "block": "JellyOperation",
                            "bonus": "RoG_BonusQTY",
                            "number": 49,
                            "times": 1,
                            "cap": undefined
                        },
                        {
                            "block": "JellyOperation",
                            "bonus": "RoG_BonusQTY",
                            "number": 63,
                            "times": 1,
                            "cap": undefined
                        }
                    ],
                    "exempt": [],
                    "every": undefined,
                    "row": undefined
                },
                "FarmingStuffs.LandRank5thColumnMaxLV": {
                    "base": 1,
                    "sources": [
                        {
                            "block": "Summoning",
                            "bonus": "GrimoireUpgBonus",
                            "number": 9,
                            "times": 1,
                            "cap": undefined
                        },
                        {
                            "block": "FarmingStuffs",
                            "bonus": "ExoticBonusQTY",
                            "number": 15,
                            "times": 1,
                            "cap": undefined
                        },
                        {
                            "block": "Thingies",
                            "bonus": "LegendPTS_bonus",
                            "number": 3,
                            "times": 1,
                            "cap": undefined
                        }
                    ],
                    "exempt": [],
                    "every": 5,
                    "row": undefined
                },
                "GamingStatType.MaxSnailLV": {
                    "base": 25,
                    "sources": [
                        {
                            "block": "GamingStatType",
                            "bonus": "SuperBitType",
                            "number": 29,
                            "times": 10,
                            "cap": undefined
                        },
                        {
                            "block": "GamingStatType",
                            "bonus": "SuperBitType",
                            "number": 30,
                            "times": 5,
                            "cap": undefined
                        },
                        {
                            "block": "GamingStatType",
                            "bonus": "SuperBitType",
                            "number": 40,
                            "times": 10,
                            "cap": undefined
                        }
                    ],
                    "exempt": [],
                    "every": undefined,
                    "row": undefined
                },
                "FarmingStuffs.ExoticPurchasesAllowed": {
                    "base": 4,
                    "sources": [
                        {
                            "block": "Minehead",
                            "bonus": "BonusQTY",
                            "number": 8,
                            "times": 1,
                            "cap": undefined
                        },
                        {
                            "block": "Summoning",
                            "bonus": "EventShopOwned",
                            "number": 43,
                            "times": 8,
                            "cap": undefined
                        },
                        {
                            "block": "SushiStuff",
                            "bonus": "RoG_BonusQTY",
                            "number": 33,
                            "times": 1,
                            "cap": undefined
                        },
                        {
                            "block": "Dreamstuff",
                            "bonus": "CloudBonus",
                            "number": 66,
                            "times": 3,
                            "cap": undefined
                        },
                        {
                            "block": "JellyOperation",
                            "bonus": "RoG_BonusQTY",
                            "number": 34,
                            "times": 1,
                            "cap": undefined
                        }
                    ],
                    "exempt": [],
                    "every": undefined,
                    "row": undefined
                },
                "Holes2.Gambit_SummoningDoublersLeft": {
                    "base": 0,
                    "sources": [
                        {
                            "block": "Holes",
                            "bonus": "GambitBonuses",
                            "number": 0,
                            "times": 1,
                            "cap": undefined
                        },
                        {
                            "block": "Summoning",
                            "bonus": "EventShopOwned",
                            "number": 15,
                            "times": 10,
                            "cap": undefined
                        }
                    ],
                    "exempt": [],
                    "every": undefined,
                    "row": undefined
                },
                "FarmingStuffs.MarketMaxLV": {
                    "base": undefined,
                    "sources": [
                        {
                            "block": "ResearchStuff",
                            "bonus": "Grid_Bonus",
                            "number": 171,
                            "times": 1,
                            "cap": undefined
                        }
                    ],
                    "exempt": [
                        {
                            "market": undefined,
                            "upgrade": 0
                        },
                        {
                            "market": 1,
                            "upgrade": 5
                        }
                    ],
                    "every": 8,
                    "row": undefined
                }
            },
            "vault": {
                "grid": 169,
                "shop": 40,
                "bundle": "bon_u",
                "bundleAdds": 10,
                "least": 2
            },
            "towers": [
                {
                    "base": 50,
                    "sources": [
                        {
                            "atom": 5,
                            "times": 2
                        },
                        {
                            "mastery": 6,
                            "line": 6,
                            "adds": 30
                        },
                        {
                            "block": "Holes",
                            "bonus": "GambitBonuses",
                            "number": 9,
                            "times": 100
                        }
                    ]
                },
                {
                    "base": 101,
                    "sources": [
                        {
                            "mastery": 4,
                            "line": 3,
                            "adds": 100
                        }
                    ]
                },
                {
                    "base": 15,
                    "sources": [
                        {
                            "mastery": 3,
                            "line": 1,
                            "adds": 35
                        }
                    ]
                },
                {
                    "base": 100,
                    "sources": [
                        {
                            "mastery": 5,
                            "line": 5,
                            "adds": 100
                        },
                        {
                            "block": "SushiStuff",
                            "bonus": "RoG_BonusQTY",
                            "number": 58,
                            "times": 1
                        },
                        {
                            "block": "MenagerieStuff",
                            "bonus": "BoostQTY",
                            "number": 5,
                            "times": 1
                        },
                        {
                            "later": 100,
                            "from": 18,
                            "store": 4,
                            "currency": 6
                        }
                    ]
                }
            ]
        })    
]
}
