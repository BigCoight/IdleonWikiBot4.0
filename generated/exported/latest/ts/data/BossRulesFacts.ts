import { BossFightModel } from '../model/bossFightModel';
import { BossKillModel } from '../model/bossKillModel';
import { BossRulesModel } from '../model/bossRulesModel';
import { EmperorHitModel } from '../model/emperorHitModel';
import { MinionHealModel } from '../model/minionHealModel';
import { WorldBossSpawnModel } from '../model/worldBossSpawnModel';

export class BossRulesBase { constructor(public index: number, public data: BossRulesModel) { } }



export const initBossRulesFacts = () => {
    return [    
        new BossRulesBase(0, <BossRulesModel>{
            "fights": [
                {
                    "boss": 0,
                    "map": 29,
                    "health": {
                        "kind": "row",
                        "times": [],
                        "thingy": undefined,
                        "base": undefined,
                        "ratio": undefined,
                        "counter": undefined
                    },
                    "damageRow": 0,
                    "difficulties": 3
                },
                {
                    "boss": 1,
                    "map": 66,
                    "health": {
                        "kind": "row",
                        "times": [],
                        "thingy": undefined,
                        "base": undefined,
                        "ratio": undefined,
                        "counter": undefined
                    },
                    "damageRow": 1,
                    "difficulties": 3
                },
                {
                    "boss": 2,
                    "map": 114,
                    "health": {
                        "kind": "row",
                        "times": [],
                        "thingy": undefined,
                        "base": undefined,
                        "ratio": undefined,
                        "counter": undefined
                    },
                    "damageRow": 2,
                    "difficulties": 3
                },
                {
                    "boss": 3,
                    "map": 165,
                    "health": {
                        "kind": "row",
                        "times": [],
                        "thingy": undefined,
                        "base": undefined,
                        "ratio": undefined,
                        "counter": undefined
                    },
                    "damageRow": 2,
                    "difficulties": 3
                },
                {
                    "boss": 4,
                    "map": 214,
                    "health": {
                        "kind": "row_times",
                        "times": [
                            100,
                            2500,
                            1000000
                        ],
                        "thingy": undefined,
                        "base": undefined,
                        "ratio": undefined,
                        "counter": undefined
                    },
                    "damageRow": 2,
                    "difficulties": 3
                },
                {
                    "boss": 5,
                    "map": 266,
                    "health": {
                        "kind": "showdowns",
                        "times": [],
                        "thingy": "Boss6HP",
                        "base": 135000000000000,
                        "ratio": 1.52,
                        "counter": 369
                    },
                    "damageRow": 2,
                    "difficulties": 1
                }
            ],
            "emperorHit": {
                "maxHpDivisor": 10,
                "cap": 9999999,
                "heal": 0.02
            },
            "minionHeal": {
                "monster": "w5b6",
                "map": 214,
                "boss": 4,
                "delay": 15000,
                "percent": [
                    1.5,
                    2,
                    2
                ]
            },
            "roundEndsOnMap": 165,
            "kills": [
                {
                    "monsters": [
                        "wolfA",
                        "wolfB",
                        "wolfC"
                    ],
                    "rolls": 3,
                    "splices": [
                        {
                            "item": "Crystal1",
                            "quantity": 1,
                            "merit": undefined,
                            "below": undefined
                        },
                        {
                            "item": "PremiumGem",
                            "quantity": 1,
                            "merit": {
                                "world": 1,
                                "index": 4,
                                "per": 12,
                                "offset": 0
                            },
                            "below": {
                                "counter": 195,
                                "limit": 600
                            }
                        },
                        {
                            "item": "PremiumGem",
                            "quantity": 1,
                            "merit": {
                                "world": 1,
                                "index": 4,
                                "per": 12,
                                "offset": 0.85
                            },
                            "below": {
                                "counter": 195,
                                "limit": 600
                            }
                        },
                        {
                            "item": "Key1",
                            "quantity": 1,
                            "merit": {
                                "world": 0,
                                "index": 4,
                                "per": 25,
                                "offset": 0
                            },
                            "below": undefined
                        }
                    ]
                },
                {
                    "monsters": [
                        "Boss2A",
                        "Boss2B",
                        "Boss2C"
                    ],
                    "rolls": 3,
                    "splices": [
                        {
                            "item": "Crystal2",
                            "quantity": 1,
                            "merit": undefined,
                            "below": undefined
                        },
                        {
                            "item": "PremiumGem",
                            "quantity": 1,
                            "merit": {
                                "world": 1,
                                "index": 4,
                                "per": 12,
                                "offset": 0
                            },
                            "below": {
                                "counter": 195,
                                "limit": 600
                            }
                        },
                        {
                            "item": "PremiumGem",
                            "quantity": 1,
                            "merit": {
                                "world": 1,
                                "index": 4,
                                "per": 12,
                                "offset": 0.85
                            },
                            "below": {
                                "counter": 195,
                                "limit": 600
                            }
                        },
                        {
                            "item": "Key2",
                            "quantity": 1,
                            "merit": {
                                "world": 0,
                                "index": 4,
                                "per": 25,
                                "offset": 0
                            },
                            "below": undefined
                        }
                    ]
                },
                {
                    "monsters": [
                        "Boss3A",
                        "Boss3B",
                        "Boss3C"
                    ],
                    "rolls": 3,
                    "splices": [
                        {
                            "item": "Crystal3",
                            "quantity": 1,
                            "merit": undefined,
                            "below": undefined
                        },
                        {
                            "item": "PremiumGem",
                            "quantity": 1,
                            "merit": {
                                "world": 1,
                                "index": 4,
                                "per": 12,
                                "offset": 0
                            },
                            "below": {
                                "counter": 195,
                                "limit": 600
                            }
                        },
                        {
                            "item": "PremiumGem",
                            "quantity": 1,
                            "merit": {
                                "world": 1,
                                "index": 4,
                                "per": 12,
                                "offset": 0.85
                            },
                            "below": {
                                "counter": 195,
                                "limit": 600
                            }
                        },
                        {
                            "item": "Key3",
                            "quantity": 1,
                            "merit": {
                                "world": 0,
                                "index": 4,
                                "per": 25,
                                "offset": 0
                            },
                            "below": undefined
                        }
                    ]
                },
                {
                    "monsters": [
                        "Boss4A",
                        "Boss4B",
                        "Boss4C"
                    ],
                    "rolls": 3,
                    "splices": [
                        {
                            "item": "Crystal4",
                            "quantity": 1,
                            "merit": undefined,
                            "below": undefined
                        },
                        {
                            "item": "PremiumGem",
                            "quantity": 1,
                            "merit": {
                                "world": 1,
                                "index": 4,
                                "per": 12,
                                "offset": 0
                            },
                            "below": {
                                "counter": 195,
                                "limit": 600
                            }
                        },
                        {
                            "item": "PremiumGem",
                            "quantity": 1,
                            "merit": {
                                "world": 1,
                                "index": 4,
                                "per": 12,
                                "offset": 0.85
                            },
                            "below": {
                                "counter": 195,
                                "limit": 600
                            }
                        },
                        {
                            "item": "Key4",
                            "quantity": 1,
                            "merit": {
                                "world": 0,
                                "index": 4,
                                "per": 25,
                                "offset": 0
                            },
                            "below": undefined
                        }
                    ]
                },
                {
                    "monsters": [
                        "Boss5A",
                        "Boss5B",
                        "Boss5C"
                    ],
                    "rolls": 3,
                    "splices": [
                        {
                            "item": "Crystal5",
                            "quantity": 1,
                            "merit": undefined,
                            "below": undefined
                        },
                        {
                            "item": "PremiumGem",
                            "quantity": 1,
                            "merit": {
                                "world": 1,
                                "index": 4,
                                "per": 12,
                                "offset": 0
                            },
                            "below": {
                                "counter": 195,
                                "limit": 600
                            }
                        },
                        {
                            "item": "PremiumGem",
                            "quantity": 1,
                            "merit": {
                                "world": 1,
                                "index": 4,
                                "per": 12,
                                "offset": 0.85
                            },
                            "below": {
                                "counter": 195,
                                "limit": 600
                            }
                        },
                        {
                            "item": "Key5",
                            "quantity": 1,
                            "merit": {
                                "world": 0,
                                "index": 4,
                                "per": 25,
                                "offset": 0
                            },
                            "below": undefined
                        }
                    ]
                },
                {
                    "monsters": [
                        "Boss6"
                    ],
                    "rolls": 3,
                    "splices": [
                        {
                            "item": "Crystal6",
                            "quantity": 1,
                            "merit": undefined,
                            "below": undefined
                        },
                        {
                            "item": "PremiumGem",
                            "quantity": 1,
                            "merit": {
                                "world": 1,
                                "index": 4,
                                "per": 12,
                                "offset": 0
                            },
                            "below": {
                                "counter": 195,
                                "limit": 600
                            }
                        },
                        {
                            "item": "PremiumGem",
                            "quantity": 1,
                            "merit": {
                                "world": 1,
                                "index": 4,
                                "per": 12,
                                "offset": 0.85
                            },
                            "below": {
                                "counter": 195,
                                "limit": 600
                            }
                        }
                    ]
                }
            ],
            "spawns": [
                {
                    "monster": "mini4a",
                    "counter": 98,
                    "offset": 3,
                    "power": 0.5,
                    "cap": 8
                },
                {
                    "monster": "mini3a",
                    "counter": 96,
                    "offset": 3,
                    "power": 0.55,
                    "cap": 10
                },
                {
                    "monster": "mini6a",
                    "counter": 226,
                    "offset": 3,
                    "power": 0.5,
                    "cap": 6
                },
                {
                    "monster": "mini5a",
                    "counter": 225,
                    "offset": 3,
                    "power": 0.5,
                    "cap": 6
                }
            ]
        })    
]
}
