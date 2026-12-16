import { BossDifficultyModel } from '../model/bossDifficultyModel';
import { BossEntryModel } from '../model/bossEntryModel';
import { BossHitModel } from '../model/bossHitModel';
import { KeyItemModel } from '../model/keyItemModel';

export class BossEntryBase { constructor(public index: number, public data: BossEntryModel) { } }



export const initBossEntryRepo = () => {
    return [    
        new BossEntryBase(0, <BossEntryModel>{
            "boss": "wolf",
            "area": "End Of The Road",
            "world": "Blunder Hills",
            "keyItem": {
                "item": "Key1",
                "name": "Key1"
            },
            "rolls": 3,
            "hit": undefined,
            "difficulties": [
                {
                    "id": "wolfA",
                    "healthTimes": undefined,
                    "keys": 1,
                    "attacks": [
                        {
                            "damage": 50,
                            "defence0": 40.66
                        },
                        {
                            "damage": 70,
                            "defence0": 61.42
                        },
                        {
                            "damage": 50,
                            "defence0": 40.66
                        },
                        {
                            "damage": 35,
                            "defence0": 26.12
                        },
                        {
                            "damage": 100,
                            "defence0": 94.54
                        },
                        {
                            "damage": 150,
                            "defence0": 152.99
                        },
                        {
                            "damage": 90,
                            "defence0": 83.29
                        }
                    ],
                    "card": {
                        "chance": 0.04
                    }
                },
                {
                    "id": "wolfB",
                    "healthTimes": undefined,
                    "keys": 5,
                    "attacks": [
                        {
                            "damage": 650,
                            "defence0": 784.24
                        },
                        {
                            "damage": 1500,
                            "defence0": 1833.28
                        },
                        {
                            "damage": 800,
                            "defence0": 973.57
                        },
                        {
                            "damage": 675,
                            "defence0": 815.91
                        },
                        {
                            "damage": 1500,
                            "defence0": 1833.28
                        },
                        {
                            "damage": 3000,
                            "defence0": 3563.92
                        },
                        {
                            "damage": 1000,
                            "defence0": 1223.25
                        }
                    ],
                    "card": {
                        "chance": 0.02
                    }
                },
                {
                    "id": "wolfC",
                    "healthTimes": undefined,
                    "keys": 30,
                    "attacks": [
                        {
                            "damage": 3650,
                            "defence0": 4278.72
                        },
                        {
                            "damage": 5500,
                            "defence0": 6230.67
                        },
                        {
                            "damage": 3800,
                            "defence0": 4441.26
                        },
                        {
                            "damage": 3675,
                            "defence0": 4305.87
                        },
                        {
                            "damage": 5500,
                            "defence0": 6230.67
                        },
                        {
                            "damage": 8000,
                            "defence0": 8726.66
                        },
                        {
                            "damage": 5000,
                            "defence0": 5713.51
                        }
                    ],
                    "card": {
                        "chance": 0.02
                    }
                }
            ]
        }),
        new BossEntryBase(1, <BossEntryModel>{
            "boss": "Boss2",
            "area": "Efaunt's Tomb",
            "world": "Yum-Yum Desert",
            "keyItem": {
                "item": "Key2",
                "name": "Key2"
            },
            "rolls": 3,
            "hit": undefined,
            "difficulties": [
                {
                    "id": "Boss2A",
                    "healthTimes": undefined,
                    "keys": 1,
                    "attacks": [
                        {
                            "damage": 1250,
                            "defence0": 1530.74
                        },
                        {
                            "damage": 300,
                            "defence0": 338.92
                        },
                        {
                            "damage": 350,
                            "defence0": 402.33
                        },
                        {
                            "damage": 450,
                            "defence0": 529.74
                        },
                        {
                            "damage": 5000,
                            "defence0": 5713.51
                        },
                        {
                            "damage": 10000,
                            "defence0": 10638.14
                        },
                        {
                            "damage": 400,
                            "defence0": 465.98
                        }
                    ],
                    "card": {
                        "chance": 0.025
                    }
                },
                {
                    "id": "Boss2B",
                    "healthTimes": undefined,
                    "keys": 5,
                    "attacks": [
                        {
                            "damage": 1800,
                            "defence0": 2190.3
                        },
                        {
                            "damage": 4000,
                            "defence0": 4656.67
                        },
                        {
                            "damage": 2000,
                            "defence0": 2424.95
                        },
                        {
                            "damage": 1500,
                            "defence0": 1833.28
                        },
                        {
                            "damage": 2500,
                            "defence0": 3001.06
                        },
                        {
                            "damage": 5000,
                            "defence0": 5713.51
                        },
                        {
                            "damage": 3300,
                            "defence0": 3896.03
                        }
                    ],
                    "card": {
                        "chance": 0.016
                    }
                },
                {
                    "id": "Boss2C",
                    "healthTimes": undefined,
                    "keys": 40,
                    "attacks": [
                        {
                            "damage": 18000,
                            "defence0": 17785.9
                        },
                        {
                            "damage": 40000,
                            "defence0": 35242.31
                        },
                        {
                            "damage": 20000,
                            "defence0": 19482.01
                        },
                        {
                            "damage": 15000,
                            "defence0": 15181.57
                        },
                        {
                            "damage": 25000,
                            "defence0": 23605.67
                        },
                        {
                            "damage": 50000,
                            "defence0": 42563.6
                        },
                        {
                            "damage": 33000,
                            "defence0": 29927.31
                        }
                    ],
                    "card": {
                        "chance": 0.02
                    }
                }
            ]
        }),
        new BossEntryBase(2, <BossEntryModel>{
            "boss": "Boss3",
            "area": "Chizoar's Cavern",
            "world": "Frostbite Tundra",
            "keyItem": {
                "item": "Key3",
                "name": "Key3"
            },
            "rolls": 3,
            "hit": undefined,
            "difficulties": [
                {
                    "id": "Boss3A",
                    "healthTimes": undefined,
                    "keys": 1,
                    "attacks": [
                        {
                            "damage": 3200,
                            "defence0": 3785.77
                        },
                        {
                            "damage": 3600,
                            "defence0": 4224.35
                        },
                        {
                            "damage": 2500,
                            "defence0": 3001.06
                        },
                        {
                            "damage": 2100,
                            "defence0": 2541.34
                        },
                        {
                            "damage": 3500,
                            "defence0": 4115.32
                        }
                    ],
                    "card": {
                        "chance": 0.007
                    }
                },
                {
                    "id": "Boss3B",
                    "healthTimes": undefined,
                    "keys": 5,
                    "attacks": [
                        {
                            "damage": 6000,
                            "defence0": 6741.2
                        },
                        {
                            "damage": 9000,
                            "defence0": 9690.54
                        },
                        {
                            "damage": 5000,
                            "defence0": 5713.51
                        },
                        {
                            "damage": 4000,
                            "defence0": 4656.67
                        },
                        {
                            "damage": 6000,
                            "defence0": 6741.2
                        }
                    ],
                    "card": {
                        "chance": 0.004
                    }
                },
                {
                    "id": "Boss3C",
                    "healthTimes": undefined,
                    "keys": 50,
                    "attacks": [
                        {
                            "damage": 18000,
                            "defence0": 17785.9
                        },
                        {
                            "damage": 40000,
                            "defence0": 35242.31
                        },
                        {
                            "damage": 20000,
                            "defence0": 19482.01
                        },
                        {
                            "damage": 15000,
                            "defence0": 15181.57
                        },
                        {
                            "damage": 25000,
                            "defence0": 23605.67
                        },
                        {
                            "damage": 50000,
                            "defence0": 42563.6
                        },
                        {
                            "damage": 33000,
                            "defence0": 29927.31
                        }
                    ],
                    "card": {
                        "chance": 0.002
                    }
                }
            ]
        }),
        new BossEntryBase(3, <BossEntryModel>{
            "boss": "Boss4",
            "area": "Enclave a la Troll",
            "world": "Hyperion Nebula",
            "keyItem": {
                "item": "Key4",
                "name": "Key4"
            },
            "rolls": 3,
            "hit": {
                "kind": "round",
                "id": undefined,
                "damage": undefined,
                "defence0": undefined,
                "seconds": undefined,
                "heal": undefined,
                "share": undefined,
                "cap": undefined
            },
            "difficulties": [
                {
                    "id": "Boss4A",
                    "healthTimes": undefined,
                    "keys": 1,
                    "attacks": [],
                    "card": {
                        "chance": 0.004
                    }
                },
                {
                    "id": "Boss4B",
                    "healthTimes": undefined,
                    "keys": 5,
                    "attacks": [],
                    "card": {
                        "chance": 0.002
                    }
                },
                {
                    "id": "Boss4C",
                    "healthTimes": undefined,
                    "keys": 60,
                    "attacks": [],
                    "card": {
                        "chance": 0.003
                    }
                }
            ]
        }),
        new BossEntryBase(4, <BossEntryModel>{
            "boss": "Boss5",
            "area": "KattleKruk's Volcano",
            "world": "Smolderin' Plateau",
            "keyItem": {
                "item": "Key5",
                "name": "Key5"
            },
            "rolls": 3,
            "hit": {
                "kind": "minions",
                "id": "w5b6",
                "damage": 25000,
                "defence0": 23605.67,
                "seconds": 15,
                "heal": [
                    1.5,
                    2,
                    2
                ],
                "share": undefined,
                "cap": undefined
            },
            "difficulties": [
                {
                    "id": "Boss5A",
                    "healthTimes": 100,
                    "keys": 1,
                    "attacks": [],
                    "card": {
                        "chance": 0.0008
                    }
                },
                {
                    "id": "Boss5B",
                    "healthTimes": 2500,
                    "keys": 5,
                    "attacks": [],
                    "card": {
                        "chance": 0.0008
                    }
                },
                {
                    "id": "Boss5C",
                    "healthTimes": 1000000,
                    "keys": 70,
                    "attacks": [],
                    "card": {
                        "chance": 0.0008
                    }
                }
            ]
        }),
        new BossEntryBase(5, <BossEntryModel>{
            "boss": "Boss6",
            "area": "Emperor's Castle",
            "world": "Spirited Valley",
            "keyItem": undefined,
            "rolls": 3,
            "hit": {
                "kind": "share",
                "id": undefined,
                "damage": undefined,
                "defence0": undefined,
                "seconds": undefined,
                "heal": 0.02,
                "share": 0.1,
                "cap": 9999999
            },
            "difficulties": [
                {
                    "id": "Boss6A",
                    "healthTimes": undefined,
                    "keys": undefined,
                    "attacks": [],
                    "card": {
                        "chance": 0.001
                    }
                }
            ]
        })    
]
}
