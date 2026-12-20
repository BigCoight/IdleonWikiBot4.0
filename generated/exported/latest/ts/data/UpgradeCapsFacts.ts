import { DoublerModel } from '../model/doublerModel';
import { OwnCapModel } from '../model/ownCapModel';
import { UpgradeCapModel } from '../model/upgradeCapModel';
import { UpgradeCapsModel } from '../model/upgradeCapsModel';

export class UpgradeCapsBase { constructor(public index: number, public data: UpgradeCapsModel) { } }



export const initUpgradeCapsFacts = () => {
    return [    
        new UpgradeCapsBase(0, <UpgradeCapsModel>{
            "caps": [
                {
                    "bound": "min",
                    "cap": 8,
                    "rule": {
                        "inputs": [],
                        "expression": "p._customBlock_JellyOperation(\"UpgradeQTY\",0,0)+(p._customBlock_JellyOperation(\"UpgradeQTY\",1,0)+(p._customBlock_JellyOperation(\"UpgradeQTY\",2,0)+(p._customBlock_JellyOperation(\"UpgradeQTY\",3,0)+(p._customBlock_JellyOperation(\"UpgradeQTY\",4,0)+(p._customBlock_JellyOperation(\"UpgradeQTY\",5,0)+(p._customBlock_JellyOperation(\"UpgradeQTY\",6,0)+p._customBlock_JellyOperation(\"UpgradeQTY\",7,0)))))))"
                    },
                    "calls": [
                        {
                            "block": "JellyOperation",
                            "key": "UpgradeQTY",
                            "number": 0
                        },
                        {
                            "block": "JellyOperation",
                            "key": "UpgradeQTY",
                            "number": 1
                        },
                        {
                            "block": "JellyOperation",
                            "key": "UpgradeQTY",
                            "number": 2
                        },
                        {
                            "block": "JellyOperation",
                            "key": "UpgradeQTY",
                            "number": 3
                        },
                        {
                            "block": "JellyOperation",
                            "key": "UpgradeQTY",
                            "number": 4
                        },
                        {
                            "block": "JellyOperation",
                            "key": "UpgradeQTY",
                            "number": 5
                        },
                        {
                            "block": "JellyOperation",
                            "key": "UpgradeQTY",
                            "number": 6
                        },
                        {
                            "block": "JellyOperation",
                            "key": "UpgradeQTY",
                            "number": 7
                        }
                    ],
                    "others": []
                },
                {
                    "bound": "min",
                    "cap": 0.82,
                    "rule": {
                        "inputs": [],
                        "expression": "m._customBlock_GamingStatType(\"SaveSprinkler\",0,0)+m._customBlock_GamingStatType(\"PaletteBonus\",16,0)/100"
                    },
                    "calls": [
                        {
                            "block": "GamingStatType",
                            "key": "PaletteBonus",
                            "number": 16
                        }
                    ],
                    "others": [
                        {
                            "block": "GamingStatType",
                            "key": "SaveSprinkler",
                            "number": 0
                        }
                    ]
                },
                {
                    "bound": "min",
                    "cap": 0.75,
                    "rule": {
                        "inputs": [],
                        "expression": "(m._customBlock_GamingStatType(\"ImportItemBonus\",5,0)+m._customBlock_GamingStatType(\"PaletteBonus\",9,0))/100"
                    },
                    "calls": [
                        {
                            "block": "GamingStatType",
                            "key": "PaletteBonus",
                            "number": 9
                        }
                    ],
                    "others": [
                        {
                            "block": "GamingStatType",
                            "key": "ImportItemBonus",
                            "number": 5
                        }
                    ]
                },
                {
                    "bound": "min",
                    "cap": 5,
                    "rule": {
                        "inputs": [],
                        "expression": "2+(m._customBlock_ArcaneType(\"ArcaneUpgBonus\",45,0)+(q._customBlock_ArcadeBonus(54)+(m._customBlock_SushiStuff(\"RoG_BonusQTY\",23,0)+p._customBlock_JellyOperation(\"RoG_BonusQTY\",36,0))+(m._customBlock_Thingies(\"HaveW6Trophy\",0,0)+(m._customBlock_GamingStatType(\"PaletteBonus\",28,0)+(.2*q._customBlock_Labb(\"TotalPurpleSigils\",\"0\",0,0)+m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",48,0)))))+(m._customBlock_Thingies(\"LegendPTS_bonus\",36,0)+50*m._customBlock_Companions(88)))/100"
                    },
                    "calls": [
                        {
                            "block": "GamingStatType",
                            "key": "PaletteBonus",
                            "number": 28
                        },
                        {
                            "block": "FarmingStuffs",
                            "key": "ExoticBonusQTY",
                            "number": 48
                        }
                    ],
                    "others": [
                        {
                            "block": "ArcaneType",
                            "key": "ArcaneUpgBonus",
                            "number": 45
                        },
                        {
                            "block": "SushiStuff",
                            "key": "RoG_BonusQTY",
                            "number": 23
                        },
                        {
                            "block": "JellyOperation",
                            "key": "RoG_BonusQTY",
                            "number": 36
                        },
                        {
                            "block": "Thingies",
                            "key": "HaveW6Trophy",
                            "number": 0
                        },
                        {
                            "block": "Labb",
                            "key": "TotalPurpleSigils",
                            "number": undefined
                        },
                        {
                            "block": "Thingies",
                            "key": "LegendPTS_bonus",
                            "number": 36
                        }
                    ]
                },
                {
                    "bound": "min",
                    "cap": 0.1,
                    "rule": {
                        "inputs": [],
                        "expression": ".06666666666666667*(1+m._customBlock_Minehead(\"UpgradeQTY\",15,0)/100)"
                    },
                    "calls": [
                        {
                            "block": "Minehead",
                            "key": "UpgradeQTY",
                            "number": 15
                        }
                    ],
                    "others": []
                },
                {
                    "bound": "min",
                    "cap": 0.6,
                    "rule": {
                        "inputs": [],
                        "expression": "(m._customBlock_SushiStuff(\"UpgradeQTY\",21,0)+(m._customBlock_SushiStuff(\"KnowledgeBonusTOT\",5,0)+m._customBlock_ResearchStuff(\"Grid_Bonus\",188,0)))/100"
                    },
                    "calls": [
                        {
                            "block": "SushiStuff",
                            "key": "UpgradeQTY",
                            "number": 21
                        }
                    ],
                    "others": [
                        {
                            "block": "SushiStuff",
                            "key": "KnowledgeBonusTOT",
                            "number": 5
                        },
                        {
                            "block": "ResearchStuff",
                            "key": "Grid_Bonus",
                            "number": 188
                        }
                    ]
                },
                {
                    "bound": "min",
                    "cap": 1,
                    "rule": {
                        "inputs": [],
                        "expression": "m._customBlock_SushiStuff(\"UpgradeQTY\",24,0)"
                    },
                    "calls": [
                        {
                            "block": "SushiStuff",
                            "key": "UpgradeQTY",
                            "number": 24
                        }
                    ],
                    "others": []
                },
                {
                    "bound": "min",
                    "cap": 1,
                    "rule": {
                        "inputs": [],
                        "expression": "m._customBlock_SushiStuff(\"UpgradeQTY\",25,0)"
                    },
                    "calls": [
                        {
                            "block": "SushiStuff",
                            "key": "UpgradeQTY",
                            "number": 25
                        }
                    ],
                    "others": []
                },
                {
                    "bound": "min",
                    "cap": 1,
                    "rule": {
                        "inputs": [],
                        "expression": "m._customBlock_SushiStuff(\"UpgradeQTY\",26,0)"
                    },
                    "calls": [
                        {
                            "block": "SushiStuff",
                            "key": "UpgradeQTY",
                            "number": 26
                        }
                    ],
                    "others": []
                },
                {
                    "bound": "min",
                    "cap": 1,
                    "rule": {
                        "inputs": [],
                        "expression": "m._customBlock_SushiStuff(\"UpgradeQTY\",27,0)"
                    },
                    "calls": [
                        {
                            "block": "SushiStuff",
                            "key": "UpgradeQTY",
                            "number": 27
                        }
                    ],
                    "others": []
                },
                {
                    "bound": "min",
                    "cap": 0.5,
                    "rule": {
                        "inputs": [],
                        "expression": "m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",39,0)/100"
                    },
                    "calls": [
                        {
                            "block": "FarmingStuffs",
                            "key": "ExoticBonusQTY",
                            "number": 39
                        }
                    ],
                    "others": []
                },
                {
                    "bound": "min",
                    "cap": 1,
                    "rule": {
                        "inputs": [],
                        "expression": "Math.floor((m._customBlock_Minehead(\"UpgradeQTY\",1,0)+1)/9)"
                    },
                    "calls": [
                        {
                            "block": "Minehead",
                            "key": "UpgradeQTY",
                            "number": 1
                        }
                    ],
                    "others": []
                },
                {
                    "bound": "min",
                    "cap": 1,
                    "rule": {
                        "inputs": [],
                        "expression": "Math.floor(m._customBlock_Minehead(\"UpgradeQTY\",1,0)/9)"
                    },
                    "calls": [
                        {
                            "block": "Minehead",
                            "key": "UpgradeQTY",
                            "number": 1
                        }
                    ],
                    "others": []
                },
                {
                    "bound": "min",
                    "cap": 12,
                    "rule": {
                        "inputs": [],
                        "expression": "m._customBlock_Minehead(\"UpgradeQTY\",3,0)/150"
                    },
                    "calls": [
                        {
                            "block": "Minehead",
                            "key": "UpgradeQTY",
                            "number": 3
                        }
                    ],
                    "others": []
                },
                {
                    "bound": "min",
                    "cap": 0.06,
                    "rule": {
                        "inputs": [],
                        "expression": "m._customBlock_Minehead(\"UpgradeQTY\",3,0)/2e3"
                    },
                    "calls": [
                        {
                            "block": "Minehead",
                            "key": "UpgradeQTY",
                            "number": 3
                        }
                    ],
                    "others": []
                },
                {
                    "bound": "min",
                    "cap": 0.5,
                    "rule": {
                        "inputs": [],
                        "expression": "m._customBlock_Minehead(\"UpgradeQTY\",3,0)/(m._customBlock_Minehead(\"UpgradeQTY\",3,0)+1500)*.5"
                    },
                    "calls": [
                        {
                            "block": "Minehead",
                            "key": "UpgradeQTY",
                            "number": 3
                        },
                        {
                            "block": "Minehead",
                            "key": "UpgradeQTY",
                            "number": 3
                        }
                    ],
                    "others": []
                },
                {
                    "bound": "min",
                    "cap": 3,
                    "rule": {
                        "inputs": [],
                        "expression": "m._customBlock_Minehead(\"UpgradeQTY\",13,0)/400"
                    },
                    "calls": [
                        {
                            "block": "Minehead",
                            "key": "UpgradeQTY",
                            "number": 13
                        }
                    ],
                    "others": []
                },
                {
                    "bound": "min",
                    "cap": 0.07,
                    "rule": {
                        "inputs": [],
                        "expression": "m._customBlock_Minehead(\"UpgradeQTY\",13,0)/2e3"
                    },
                    "calls": [
                        {
                            "block": "Minehead",
                            "key": "UpgradeQTY",
                            "number": 13
                        }
                    ],
                    "others": []
                },
                {
                    "bound": "min",
                    "cap": 3,
                    "rule": {
                        "inputs": [],
                        "expression": "m._customBlock_Minehead(\"UpgradeQTY\",18,0)/400"
                    },
                    "calls": [
                        {
                            "block": "Minehead",
                            "key": "UpgradeQTY",
                            "number": 18
                        }
                    ],
                    "others": []
                },
                {
                    "bound": "min",
                    "cap": 0.06,
                    "rule": {
                        "inputs": [],
                        "expression": "m._customBlock_Minehead(\"UpgradeQTY\",18,0)/2e3"
                    },
                    "calls": [
                        {
                            "block": "Minehead",
                            "key": "UpgradeQTY",
                            "number": 18
                        }
                    ],
                    "others": []
                },
                {
                    "bound": "min",
                    "cap": 3,
                    "rule": {
                        "inputs": [],
                        "expression": "Math.floor(c.randomFloat()+m._customBlock_GamingStatType(\"PaletteBonus\",33,0)/100)"
                    },
                    "calls": [
                        {
                            "block": "GamingStatType",
                            "key": "PaletteBonus",
                            "number": 33
                        }
                    ],
                    "others": []
                },
                {
                    "bound": "min",
                    "cap": 1,
                    "rule": {
                        "inputs": [],
                        "expression": "Math.floor(c.randomFloat()+(m._customBlock_GamingStatType(\"PaletteBonus\",17,0)+m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",46,0))/100)"
                    },
                    "calls": [
                        {
                            "block": "GamingStatType",
                            "key": "PaletteBonus",
                            "number": 17
                        },
                        {
                            "block": "FarmingStuffs",
                            "key": "ExoticBonusQTY",
                            "number": 46
                        }
                    ],
                    "others": []
                },
                {
                    "bound": "max",
                    "cap": 0.1,
                    "rule": {
                        "inputs": [],
                        "expression": "Math.pow(w._customBlock_SkillStats(\"LaboratoryEfficiency\")/(10*c.asNumber(a.engine.getGameAttribute(\"MonsterDefinitionsGET\").h.Laboratory.h.Defence)),.25)*w._customBlock_SkillStats(\"AllSkillxpMULTI\")*(1+m._customBlock_Companions(16))*(1+m._customBlock_Thingies(\"LegendPTS_bonus\",15,0)/100)*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",43,0)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h[\"15b\"])+v._customBlock_CardBonusREAL(79)+(p._customBlock_chipBonuses(\"labexp\")+q._customBlock_Labb(\"BubonicGreen\",\"0\",a.engine.getGameAttribute(\"GetPlayersUsernames\").indexOf(a.engine.getGameAttribute(\"UserInfo\")[0]),0)+k._customBlock_GetTalentNumber(1,538)+(q._customBlock_MainframeBonus(102)+(p._customBlock_MealBonus(\"Lexp\")+(k._customBlock_StampBonusOfTypeX(\"LabExp\")+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.LabXP)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.LabXpACTIVE)+(Math.min(100,4*q._customBlock_Labb(\"BonusLineWidth\",\"0\",a.engine.getGameAttribute(\"GetPlayersUsernames\").indexOf(a.engine.getGameAttribute(\"UserInfo\")[0]),0))+(v._customBlock_EtcBonuses(\"65\")+(q._customBlock_Labb(\"SigilBonus\",\"Blank\",19,0)+(25*m._customBlock_RiftStuff(\"RiftSkillBonus,11\",0)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.StarSigns.h[60])+(q._customBlock_ArcadeBonus(29)+(m._customBlock_Summoning(\"VotingBonusz\",31,0)+(m._customBlock_Holes(\"LampBonuses\",0,2)+(m._customBlock_Summoning(\"VaultUpgBonus\",55,0)+(m._customBlock_GetSetBonus(\"MAGMA_SET\",\"Bonus\",0,0)+m._customBlock_GamingStatType(\"PaletteBonus\",27,0))))))))))))))))))/100)"
                    },
                    "calls": [
                        {
                            "block": "GamingStatType",
                            "key": "PaletteBonus",
                            "number": 27
                        }
                    ],
                    "others": [
                        {
                            "block": "SkillStats",
                            "key": "LaboratoryEfficiency",
                            "number": undefined
                        },
                        {
                            "block": "SkillStats",
                            "key": "AllSkillxpMULTI",
                            "number": undefined
                        },
                        {
                            "block": "Thingies",
                            "key": "LegendPTS_bonus",
                            "number": 15
                        },
                        {
                            "block": "SushiStuff",
                            "key": "RoG_BonusQTY",
                            "number": 43
                        },
                        {
                            "block": "chipBonuses",
                            "key": "labexp",
                            "number": undefined
                        },
                        {
                            "block": "Labb",
                            "key": "BubonicGreen",
                            "number": undefined
                        },
                        {
                            "block": "MealBonus",
                            "key": "Lexp",
                            "number": undefined
                        },
                        {
                            "block": "StampBonusOfTypeX",
                            "key": "LabExp",
                            "number": undefined
                        },
                        {
                            "block": "Labb",
                            "key": "BonusLineWidth",
                            "number": undefined
                        },
                        {
                            "block": "EtcBonuses",
                            "key": "65",
                            "number": undefined
                        },
                        {
                            "block": "Labb",
                            "key": "SigilBonus",
                            "number": undefined
                        },
                        {
                            "block": "RiftStuff",
                            "key": "RiftSkillBonus,11",
                            "number": 0
                        },
                        {
                            "block": "Summoning",
                            "key": "VotingBonusz",
                            "number": 31
                        },
                        {
                            "block": "Holes",
                            "key": "LampBonuses",
                            "number": 0
                        },
                        {
                            "block": "Summoning",
                            "key": "VaultUpgBonus",
                            "number": 55
                        },
                        {
                            "block": "GetSetBonus",
                            "key": "MAGMA_SET",
                            "number": undefined
                        }
                    ]
                },
                {
                    "bound": "max",
                    "cap": 0.1,
                    "rule": {
                        "inputs": [],
                        "expression": "Math.floor(Math.max(Math.pow(w._customBlock_SkillStats(\"LaboratoryEfficiency\")/(10*c.asNumber(a.engine.getGameAttribute(\"MonsterDefinitionsGET\").h.Laboratory.h.Defence)),.25+w._customBlock_ArbitraryCode(\"LaboratoryProwess\")),1))*w._customBlock_SkillStats(\"AllSkillxpMULTI\")*(1+m._customBlock_Companions(16))*(1+m._customBlock_Thingies(\"LegendPTS_bonus\",15,0)/100)*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",43,0)/100)*(1+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.BoxRewards.h[\"15b\"])+v._customBlock_CardBonusREAL(79)+(p._customBlock_chipBonuses(\"labexp\")+q._customBlock_Labb(\"BubonicGreen\",\"0\",a.engine.getGameAttribute(\"GetPlayersUsernames\").indexOf(a.engine.getGameAttribute(\"UserInfo\")[0]),0)+(k._customBlock_GetTalentNumber(1,538)+k._customBlock_GetTalentNumber(1,464))+(q._customBlock_MainframeBonus(102)+(p._customBlock_MealBonus(\"Lexp\")+(k._customBlock_StampBonusOfTypeX(\"LabExp\")+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.LabXP)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchBubbles.h.LabXpACTIVE)+(Math.min(100,4*q._customBlock_Labb(\"BonusLineWidth\",\"0\",a.engine.getGameAttribute(\"GetPlayersUsernames\").indexOf(a.engine.getGameAttribute(\"UserInfo\")[0]),0))+(v._customBlock_EtcBonuses(\"65\")+(q._customBlock_Labb(\"SigilBonus\",\"Blank\",19,0)+(25*m._customBlock_RiftStuff(\"RiftSkillBonus,11\",0)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.StarSigns.h[60])+(q._customBlock_ArcadeBonus(29)+(m._customBlock_Summoning(\"VotingBonusz\",31,0)+(m._customBlock_Holes(\"LampBonuses\",0,2)+(m._customBlock_Summoning(\"VaultUpgBonus\",55,0)+(m._customBlock_GetSetBonus(\"MAGMA_SET\",\"Bonus\",0,0)+m._customBlock_GamingStatType(\"PaletteBonus\",27,0))))))))))))))))))/100)"
                    },
                    "calls": [
                        {
                            "block": "GamingStatType",
                            "key": "PaletteBonus",
                            "number": 27
                        }
                    ],
                    "others": [
                        {
                            "block": "SkillStats",
                            "key": "LaboratoryEfficiency",
                            "number": undefined
                        },
                        {
                            "block": "ArbitraryCode",
                            "key": "LaboratoryProwess",
                            "number": undefined
                        },
                        {
                            "block": "SkillStats",
                            "key": "AllSkillxpMULTI",
                            "number": undefined
                        },
                        {
                            "block": "Thingies",
                            "key": "LegendPTS_bonus",
                            "number": 15
                        },
                        {
                            "block": "SushiStuff",
                            "key": "RoG_BonusQTY",
                            "number": 43
                        },
                        {
                            "block": "chipBonuses",
                            "key": "labexp",
                            "number": undefined
                        },
                        {
                            "block": "Labb",
                            "key": "BubonicGreen",
                            "number": undefined
                        },
                        {
                            "block": "MealBonus",
                            "key": "Lexp",
                            "number": undefined
                        },
                        {
                            "block": "StampBonusOfTypeX",
                            "key": "LabExp",
                            "number": undefined
                        },
                        {
                            "block": "Labb",
                            "key": "BonusLineWidth",
                            "number": undefined
                        },
                        {
                            "block": "EtcBonuses",
                            "key": "65",
                            "number": undefined
                        },
                        {
                            "block": "Labb",
                            "key": "SigilBonus",
                            "number": undefined
                        },
                        {
                            "block": "RiftStuff",
                            "key": "RiftSkillBonus,11",
                            "number": 0
                        },
                        {
                            "block": "Summoning",
                            "key": "VotingBonusz",
                            "number": 31
                        },
                        {
                            "block": "Holes",
                            "key": "LampBonuses",
                            "number": 0
                        },
                        {
                            "block": "Summoning",
                            "key": "VaultUpgBonus",
                            "number": 55
                        },
                        {
                            "block": "GetSetBonus",
                            "key": "MAGMA_SET",
                            "number": undefined
                        }
                    ]
                },
                {
                    "bound": "max",
                    "cap": 50,
                    "rule": {
                        "inputs": [],
                        "expression": "k._customBlock_GetTalentNumber(1,310)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.TrapOvision)+(m._customBlock_Windwalker(\"CompassBonus\",42,0)+(m._customBlock_AtomCollider(\"AtomBonuses\",11,0)*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[363])+(m._customBlock_GetSetBonus(\"DEMENTIA_SET\",\"Bonus\",0,0)+m._customBlock_GamingStatType(\"PaletteBonus\",12,0)))))"
                    },
                    "calls": [
                        {
                            "block": "GamingStatType",
                            "key": "PaletteBonus",
                            "number": 12
                        }
                    ],
                    "others": [
                        {
                            "block": "Windwalker",
                            "key": "CompassBonus",
                            "number": 42
                        },
                        {
                            "block": "AtomCollider",
                            "key": "AtomBonuses",
                            "number": 11
                        },
                        {
                            "block": "GetSetBonus",
                            "key": "DEMENTIA_SET",
                            "number": undefined
                        }
                    ]
                },
                {
                    "bound": "max",
                    "cap": 50,
                    "rule": {
                        "inputs": [
                            "i"
                        ],
                        "expression": "Math.max(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.TrappingDNcm),q._customBlock_getbonus2(1,310,i)+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h.TrapOvision)+(m._customBlock_Windwalker(\"CompassBonus\",42,0)+(m._customBlock_AtomCollider(\"AtomBonuses\",11,0)*c.asNumber(a.engine.getGameAttribute(\"OptionsListAccount\")[363])+(m._customBlock_GetSetBonus(\"DEMENTIA_SET\",\"Bonus\",0,0)+m._customBlock_GamingStatType(\"PaletteBonus\",12,0))))))"
                    },
                    "calls": [
                        {
                            "block": "GamingStatType",
                            "key": "PaletteBonus",
                            "number": 12
                        }
                    ],
                    "others": [
                        {
                            "block": "Windwalker",
                            "key": "CompassBonus",
                            "number": 42
                        },
                        {
                            "block": "AtomCollider",
                            "key": "AtomBonuses",
                            "number": 11
                        },
                        {
                            "block": "GetSetBonus",
                            "key": "DEMENTIA_SET",
                            "number": undefined
                        }
                    ]
                },
                {
                    "bound": "max",
                    "cap": 1,
                    "rule": {
                        "inputs": [
                            "i"
                        ],
                        "expression": "(1+(m._customBlock_Sailing(\"ArtifactBonus\",3,0)+(m._customBlock_CaptBonusCalc(3,c.asNumber(a.engine.getGameAttribute(\"Boats\")[0|i][0]))+(q._customBlock_Breeding(\"ShinyBonusS\",\"Nah\",21,-1)+(20*m._customBlock_RandomEvent(\"FractalIslandBonus\",3,999)+(p._customBlock_GetBribeBonus(\"34\")+(25*Math.min(30,c.asNumber(a.engine.getGameAttribute(\"NONdummies\")[60]))+(q._customBlock_ArcadeBonus(32)+q._customBlock_ArcadeBonus(66)+(m._customBlock_Holes(\"B_UPG\",55,0)+(m._customBlock_FarmingStuffs(\"StickerBonus\",2,99)+(m._customBlock_ResearchStuff(\"Grid_Bonus\",109,0)+m._customBlock_Summoning(\"VaultUpgBonus\",63,0)))))))))))/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.StarSigns.h[61])/100)*(1+m._customBlock_FarmingStuffs(\"StickerBonus\",2,100)/100)*p._customBlock_MenagerieStuff(\"NightmarinerBon\",0,0)*Math.max(1,Math.min(2,1+2*m._customBlock_Companions(154))+m._customBlock_CompLV2(154))*Math.max(1,m._customBlock_RandomEvent(\"KillroyBonuses\",0,0))*(1+m._customBlock_Minehead(\"Button_Bonuses\",3,0)/100)*(1+m._customBlock_ResearchStuff(\"Grid_Bonus\",106,0)/100)*(1+c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.AlchVials.h[\"6turtle\"])/100)*Math.max(1,Math.pow(1.5,m._customBlock_Stuff2(\"PurpleChestSlugsOwned\",0,0)))*(1+m._customBlock_SushiStuff(\"RoG_BonusQTY\",7,0)/100)*(1+m._customBlock_Summoning(\"WinBonus\",3,0)/100)*(1+p._customBlock_JellyOperation(\"RoG_BonusQTY\",19,0)/100)*m._customBlock_Sailing(\"DaveyJonesBonus\",i,0)*(1+q._customBlock_MainframeBonus(14)/100)*(1+m._customBlock_Thingies(\"LoreEpiBon\",3,0)/100)*(1+m._customBlock_Ninja(\"PristineBon\",2,0)/100)*(1+m._customBlock_Summoning(\"VotingBonusz\",20,0)/100)*(1+m._customBlock_Companions(43))*Math.max(1,m._customBlock_Companions(56)/5)*(1+m._customBlock_Holes(\"MonumentROGbonuses\",1,2)/100)*(1+m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",45,0)/100)*(1+p._customBlock_OreMunch(\"UpgBonus\",0,2)/100)*(1+m._customBlock_GamingStatType(\"PaletteBonus\",5,0)/100)*Math.max(1,Math.pow(1.02,a.engine.getGameAttribute(\"Spelunk\")[6].length)*m._customBlock_GamingStatType(\"SuperBitType\",26,0))"
                    },
                    "calls": [
                        {
                            "block": "FarmingStuffs",
                            "key": "ExoticBonusQTY",
                            "number": 45
                        },
                        {
                            "block": "GamingStatType",
                            "key": "PaletteBonus",
                            "number": 5
                        }
                    ],
                    "others": [
                        {
                            "block": "Sailing",
                            "key": "ArtifactBonus",
                            "number": 3
                        },
                        {
                            "block": "Breeding",
                            "key": "ShinyBonusS",
                            "number": undefined
                        },
                        {
                            "block": "RandomEvent",
                            "key": "FractalIslandBonus",
                            "number": 3
                        },
                        {
                            "block": "GetBribeBonus",
                            "key": "34",
                            "number": undefined
                        },
                        {
                            "block": "Holes",
                            "key": "B_UPG",
                            "number": 55
                        },
                        {
                            "block": "FarmingStuffs",
                            "key": "StickerBonus",
                            "number": 2
                        },
                        {
                            "block": "ResearchStuff",
                            "key": "Grid_Bonus",
                            "number": 109
                        },
                        {
                            "block": "Summoning",
                            "key": "VaultUpgBonus",
                            "number": 63
                        },
                        {
                            "block": "FarmingStuffs",
                            "key": "StickerBonus",
                            "number": 2
                        },
                        {
                            "block": "MenagerieStuff",
                            "key": "NightmarinerBon",
                            "number": 0
                        },
                        {
                            "block": "RandomEvent",
                            "key": "KillroyBonuses",
                            "number": 0
                        },
                        {
                            "block": "Minehead",
                            "key": "Button_Bonuses",
                            "number": 3
                        },
                        {
                            "block": "ResearchStuff",
                            "key": "Grid_Bonus",
                            "number": 106
                        },
                        {
                            "block": "Stuff2",
                            "key": "PurpleChestSlugsOwned",
                            "number": 0
                        },
                        {
                            "block": "SushiStuff",
                            "key": "RoG_BonusQTY",
                            "number": 7
                        },
                        {
                            "block": "Summoning",
                            "key": "WinBonus",
                            "number": 3
                        },
                        {
                            "block": "JellyOperation",
                            "key": "RoG_BonusQTY",
                            "number": 19
                        },
                        {
                            "block": "Sailing",
                            "key": "DaveyJonesBonus",
                            "number": undefined
                        },
                        {
                            "block": "Thingies",
                            "key": "LoreEpiBon",
                            "number": 3
                        },
                        {
                            "block": "Ninja",
                            "key": "PristineBon",
                            "number": 2
                        },
                        {
                            "block": "Summoning",
                            "key": "VotingBonusz",
                            "number": 20
                        },
                        {
                            "block": "Holes",
                            "key": "MonumentROGbonuses",
                            "number": 1
                        },
                        {
                            "block": "OreMunch",
                            "key": "UpgBonus",
                            "number": 0
                        },
                        {
                            "block": "GamingStatType",
                            "key": "SuperBitType",
                            "number": 26
                        }
                    ]
                },
                {
                    "bound": "max",
                    "cap": 0.1,
                    "rule": {
                        "inputs": [],
                        "expression": "1-m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",34,0)/100"
                    },
                    "calls": [
                        {
                            "block": "FarmingStuffs",
                            "key": "ExoticBonusQTY",
                            "number": 34
                        }
                    ],
                    "others": []
                },
                {
                    "bound": "max",
                    "cap": 0.1,
                    "rule": {
                        "inputs": [],
                        "expression": "1-m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",35,0)/100"
                    },
                    "calls": [
                        {
                            "block": "FarmingStuffs",
                            "key": "ExoticBonusQTY",
                            "number": 35
                        }
                    ],
                    "others": []
                },
                {
                    "bound": "max",
                    "cap": 0.1,
                    "rule": {
                        "inputs": [],
                        "expression": "1-m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",36,0)/100"
                    },
                    "calls": [
                        {
                            "block": "FarmingStuffs",
                            "key": "ExoticBonusQTY",
                            "number": 36
                        }
                    ],
                    "others": []
                },
                {
                    "bound": "max",
                    "cap": 0.1,
                    "rule": {
                        "inputs": [],
                        "expression": "1-m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",37,0)/100"
                    },
                    "calls": [
                        {
                            "block": "FarmingStuffs",
                            "key": "ExoticBonusQTY",
                            "number": 37
                        }
                    ],
                    "others": []
                },
                {
                    "bound": "max",
                    "cap": 1,
                    "rule": {
                        "inputs": [],
                        "expression": "Math.floor(1+(c.randomFloat()+(m._customBlock_FarmingStuffs(\"BasketUpgQTY\",0,5)+(m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",28,0)+m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",29,0)))/100))"
                    },
                    "calls": [
                        {
                            "block": "FarmingStuffs",
                            "key": "ExoticBonusQTY",
                            "number": 28
                        },
                        {
                            "block": "FarmingStuffs",
                            "key": "ExoticBonusQTY",
                            "number": 29
                        }
                    ],
                    "others": [
                        {
                            "block": "FarmingStuffs",
                            "key": "BasketUpgQTY",
                            "number": 0
                        }
                    ]
                },
                {
                    "bound": "max",
                    "cap": 1,
                    "rule": {
                        "inputs": [],
                        "expression": "m._customBlock_Holes(\"GambitBonuses\",14,0)/100+(1+(25*m._customBlock_RiftStuff(\"RiftSkillBonus,18\",0)+(m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",47,0)+(v._customBlock_CardBonusREAL(97)+(m._customBlock_Spelunk(\"ChapterBonus\",1,1)+m._customBlock_Spelunk(\"ChapterBonus\",6,0)+m._customBlock_Spelunk(\"ChapterBonus\",3,1)))))/100)*(1+(q._customBlock_ArcadeBonus(56)+m._customBlock_Spelunk(\"ShopUpgBonus\",59,0))/100)*Math.max(1,m._customBlock_RandomEvent(\"KillroyBonuses\",5,0))*w._customBlock_SkillStats(\"AllSkillxpMULTI\")*(1+(m._customBlock_Spelunk(\"ShopUpgBonus\",45,0)+p._customBlock_GoldFoodBonuses(\"SpelunkEXPz\")+(c.asNumber(a.engine.getGameAttribute(\"DNSM\").h.MealBonusesS.h.SplkExp)+(k._customBlock_StampBonusOfTypeX(\"spelunkxp\")+w._customBlock_ArbitraryCode(\"StatueBonusGiven30\"))))/100)*(1+w._customBlock_SkillStats(\"AllSkillxpz\")/10/100)*Math.max(1,q._customBlock_getbonus2(2,236,-1))*(1+Math.min(1,m._customBlock_GetSetBonus(\"PREHISTORIC_SET\",\"Bonus\",0,0)/100))"
                    },
                    "calls": [
                        {
                            "block": "FarmingStuffs",
                            "key": "ExoticBonusQTY",
                            "number": 47
                        }
                    ],
                    "others": [
                        {
                            "block": "Holes",
                            "key": "GambitBonuses",
                            "number": 14
                        },
                        {
                            "block": "RiftStuff",
                            "key": "RiftSkillBonus,18",
                            "number": 0
                        },
                        {
                            "block": "Spelunk",
                            "key": "ChapterBonus",
                            "number": 1
                        },
                        {
                            "block": "Spelunk",
                            "key": "ChapterBonus",
                            "number": 6
                        },
                        {
                            "block": "Spelunk",
                            "key": "ChapterBonus",
                            "number": 3
                        },
                        {
                            "block": "Spelunk",
                            "key": "ShopUpgBonus",
                            "number": 59
                        },
                        {
                            "block": "RandomEvent",
                            "key": "KillroyBonuses",
                            "number": 5
                        },
                        {
                            "block": "SkillStats",
                            "key": "AllSkillxpMULTI",
                            "number": undefined
                        },
                        {
                            "block": "Spelunk",
                            "key": "ShopUpgBonus",
                            "number": 45
                        },
                        {
                            "block": "GoldFoodBonuses",
                            "key": "SpelunkEXPz",
                            "number": undefined
                        },
                        {
                            "block": "StampBonusOfTypeX",
                            "key": "spelunkxp",
                            "number": undefined
                        },
                        {
                            "block": "ArbitraryCode",
                            "key": "StatueBonusGiven30",
                            "number": undefined
                        },
                        {
                            "block": "SkillStats",
                            "key": "AllSkillxpz",
                            "number": undefined
                        },
                        {
                            "block": "GetSetBonus",
                            "key": "PREHISTORIC_SET",
                            "number": undefined
                        }
                    ]
                },
                {
                    "bound": "max",
                    "cap": 0,
                    "rule": {
                        "inputs": [],
                        "expression": "Math.min(1,Math.floor(c.randomFloat()+(m._customBlock_GamingStatType(\"PaletteBonus\",17,0)+m._customBlock_FarmingStuffs(\"ExoticBonusQTY\",46,0))/100))"
                    },
                    "calls": [
                        {
                            "block": "GamingStatType",
                            "key": "PaletteBonus",
                            "number": 17
                        },
                        {
                            "block": "FarmingStuffs",
                            "key": "ExoticBonusQTY",
                            "number": 46
                        }
                    ],
                    "others": []
                }
            ],
            "own": [
                {
                    "block": "FarmingStuffs",
                    "key": "ExoticBonusQTY",
                    "number": 39,
                    "cap": 50
                }
            ],
            "doublers": {
                "GamingStatType.PaletteBonus": {
                    "list": 49,
                    "times": 4
                },
                "Minehead.UpgradeQTY": {
                    "list": 51,
                    "times": 2
                },
                "SushiStuff.UpgradeQTY": {
                    "list": 52,
                    "times": 2
                },
                "JellyOperation.UpgradeQTY": {
                    "list": 53,
                    "times": 2
                }
            }
        })    
]
}
