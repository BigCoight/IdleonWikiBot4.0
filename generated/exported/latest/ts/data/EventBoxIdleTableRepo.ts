import { BoxMilestoneModel } from '../model/boxMilestoneModel';
import { BoxOnceModel } from '../model/boxOnceModel';
import { BoxOpeningModel } from '../model/boxOpeningModel';
import { BoxOverrideModel } from '../model/boxOverrideModel';
import { BoxRareRuleModel } from '../model/boxRareRuleModel';
import { BoxRowModel } from '../model/boxRowModel';
import { BoxSpawnCountModel } from '../model/boxSpawnCountModel';
import { BoxSpawnModel } from '../model/boxSpawnModel';
import { EventBoxTableModel } from '../model/eventBoxTableModel';
import { SpawnedStatModel } from '../model/spawnedStatModel';

export class EventBoxTableBase { constructor(public index: number, public data: EventBoxTableModel) { } }



export const initEventBoxIdleTableRepo = () => {
    return [    
        new EventBoxTableBase(0, <EventBoxTableModel>{
            "box": "Quest49",
            "refused": undefined,
            "milestones": [
                {
                    "items": [
                        "EquipmentNametag21"
                    ],
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "start": 500,
                    "to": 799,
                    "once": true
                }
            ],
            "rows": [
                {
                    "items": [
                        "PremiumGem"
                    ],
                    "chance": 0.1919191919191919,
                    "amount": {
                        "quantity": undefined,
                        "low": 5,
                        "high": 9
                    },
                    "byCount": [
                        {
                            "counts": [
                                {
                                    "start": 1,
                                    "after": undefined,
                                    "to": 499
                                }
                            ],
                            "amount": {
                                "quantity": undefined,
                                "low": 5,
                                "high": 9
                            }
                        },
                        {
                            "counts": [
                                {
                                    "start": undefined,
                                    "after": 500,
                                    "to": undefined
                                }
                            ],
                            "amount": {
                                "quantity": undefined,
                                "low": 3,
                                "high": 5
                            }
                        }
                    ]
                },
                {
                    "items": [
                        "FoodG13"
                    ],
                    "chance": 0.10101010101010101,
                    "amount": {
                        "quantity": undefined,
                        "low": 1,
                        "high": 3
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy1"
                    ],
                    "chance": 0.15151515151515152,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy2"
                    ],
                    "chance": 0.050505050505050504,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy3"
                    ],
                    "chance": 0.04040404040404041,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy4"
                    ],
                    "chance": 0.010101010101010102,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy5"
                    ],
                    "chance": 0.005050505050505051,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Quest71"
                    ],
                    "chance": 0.027272727272727303,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats63"
                    ],
                    "chance": 0.0010101010101009526,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats46"
                    ],
                    "chance": 0.0010101010101010244,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats120"
                    ],
                    "chance": 0.0010101010101010244,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats110"
                    ],
                    "chance": 0.0010101010101010244,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentNametag8"
                    ],
                    "chance": 0.00020202020202016182,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats121"
                    ],
                    "chance": 0.0018181818181818154,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats139"
                    ],
                    "chance": 0.002020202020202049,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Gfoodcoupon"
                    ],
                    "chance": 0.06060606060606061,
                    "amount": {
                        "quantity": 2,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Quest50"
                    ],
                    "chance": 0.050505050505050504,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Pearl1",
                        "Pearl2",
                        "Pearl3"
                    ],
                    "chance": 0.10101010101010101,
                    "amount": {
                        "quantity": 10,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Pearl4",
                        "Pearl5"
                    ],
                    "chance": 0.020202020202020204,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "FoodG1",
                        "FoodG2",
                        "FoodG3",
                        "FoodG4",
                        "FoodG5",
                        "FoodG6"
                    ],
                    "chance": 0.10101010101010101,
                    "amount": {
                        "quantity": undefined,
                        "low": 3,
                        "high": 5
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "StoneAeB"
                    ],
                    "chance": 0.030303030303030304,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "CardsY11",
                        "CardsY12"
                    ],
                    "chance": 0.030303030303030304,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "StoneWeb"
                    ],
                    "chance": 0.020202020202020204,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                }
            ],
            "opening": [],
            "rare": undefined,
            "once": [],
            "onceWhileEvent": false,
            "override": undefined,
            "spawns": [],
            "spawned": {},
            "spawnCounts": []
        }),
        new EventBoxTableBase(1, <EventBoxTableModel>{
            "box": "Quest50",
            "refused": undefined,
            "milestones": [],
            "rows": [],
            "opening": [
                {
                    "scene": "Colosseum",
                    "map": undefined
                },
                {
                    "scene": undefined,
                    "map": 73
                },
                {
                    "scene": undefined,
                    "map": 166
                },
                {
                    "scene": undefined,
                    "map": 306
                }
            ],
            "rare": undefined,
            "once": [],
            "onceWhileEvent": false,
            "override": undefined,
            "spawns": [
                {
                    "monster": "crabcakeB",
                    "chance": 0.5
                },
                {
                    "monster": "shovelY",
                    "chance": 0.5
                }
            ],
            "spawned": {
                "hp": {
                    "add": 0,
                    "mul": 1,
                    "power": 2.4
                },
                "exp": {
                    "add": 0,
                    "mul": 3.5,
                    "power": 1.15
                }
            },
            "spawnCounts": []
        }),
        new EventBoxTableBase(2, <EventBoxTableModel>{
            "box": "Quest43",
            "refused": undefined,
            "milestones": [],
            "rows": [],
            "opening": [
                {
                    "scene": "Colosseum",
                    "map": undefined
                },
                {
                    "scene": undefined,
                    "map": 73
                },
                {
                    "scene": undefined,
                    "map": 166
                },
                {
                    "scene": undefined,
                    "map": 306
                }
            ],
            "rare": undefined,
            "once": [],
            "onceWhileEvent": false,
            "override": undefined,
            "spawns": [
                {
                    "monster": "sheepB",
                    "chance": 0.37
                },
                {
                    "monster": "snakeY",
                    "chance": 0.63
                }
            ],
            "spawned": {
                "hp": {
                    "add": 0,
                    "mul": 1,
                    "power": 2.4
                },
                "exp": {
                    "add": 0,
                    "mul": 3.5,
                    "power": 1.15
                }
            },
            "spawnCounts": []
        }),
        new EventBoxTableBase(3, <EventBoxTableModel>{
            "box": "Quest44",
            "refused": undefined,
            "milestones": [],
            "rows": [],
            "opening": [
                {
                    "scene": "Colosseum",
                    "map": undefined
                },
                {
                    "scene": undefined,
                    "map": 73
                },
                {
                    "scene": undefined,
                    "map": 166
                },
                {
                    "scene": undefined,
                    "map": 306
                }
            ],
            "rare": undefined,
            "once": [],
            "onceWhileEvent": false,
            "override": undefined,
            "spawns": [
                {
                    "monster": "mushG",
                    "chance": 0.37
                },
                {
                    "monster": "babayaga",
                    "chance": 0.21
                },
                {
                    "monster": "babaHour",
                    "chance": 0.12
                },
                {
                    "monster": "poopBig",
                    "chance": 0.17
                },
                {
                    "monster": "mini3a",
                    "chance": 0.03
                },
                {
                    "monster": "babaMummy",
                    "chance": 0.1
                }
            ],
            "spawned": {},
            "spawnCounts": []
        }),
        new EventBoxTableBase(4, <EventBoxTableModel>{
            "box": "Quest39",
            "refused": undefined,
            "milestones": [],
            "rows": [],
            "opening": [
                {
                    "scene": "Colosseum",
                    "map": undefined
                },
                {
                    "scene": undefined,
                    "map": 73
                },
                {
                    "scene": undefined,
                    "map": 42
                },
                {
                    "scene": undefined,
                    "map": 102
                },
                {
                    "scene": undefined,
                    "map": 41
                },
                {
                    "scene": undefined,
                    "map": 72
                },
                {
                    "scene": undefined,
                    "map": 306
                },
                {
                    "scene": undefined,
                    "map": 166
                }
            ],
            "rare": undefined,
            "once": [],
            "onceWhileEvent": false,
            "override": undefined,
            "spawns": [
                {
                    "monster": "slimeR",
                    "chance": 1
                }
            ],
            "spawned": {
                "hp": {
                    "add": 0,
                    "mul": 1,
                    "power": 2.4
                },
                "exp": {
                    "add": 0,
                    "mul": 3.5,
                    "power": 1.15
                }
            },
            "spawnCounts": []
        }),
        new EventBoxTableBase(5, <EventBoxTableModel>{
            "box": "Quest40",
            "refused": undefined,
            "milestones": [
                {
                    "items": [
                        "EquipmentNametag32"
                    ],
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "start": 500,
                    "to": 500,
                    "once": false
                }
            ],
            "rows": [
                {
                    "items": [
                        "PremiumGem"
                    ],
                    "chance": 0.18811881188118812,
                    "amount": {
                        "quantity": undefined,
                        "low": 7,
                        "high": 11
                    },
                    "byCount": [
                        {
                            "counts": [
                                {
                                    "start": 1,
                                    "after": undefined,
                                    "to": 499
                                }
                            ],
                            "amount": {
                                "quantity": undefined,
                                "low": 7,
                                "high": 11
                            }
                        },
                        {
                            "counts": [
                                {
                                    "start": undefined,
                                    "after": 500,
                                    "to": undefined
                                }
                            ],
                            "amount": {
                                "quantity": undefined,
                                "low": 2,
                                "high": 4
                            }
                        }
                    ]
                },
                {
                    "items": [
                        "Pearl2"
                    ],
                    "chance": 0.06930693069306931,
                    "amount": {
                        "quantity": 25,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Pearl1"
                    ],
                    "chance": 0.07920792079207921,
                    "amount": {
                        "quantity": 25,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy1"
                    ],
                    "chance": 0.1188118811881188,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy2"
                    ],
                    "chance": 0.039603960396039604,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy3"
                    ],
                    "chance": 0.034653465346534656,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy4"
                    ],
                    "chance": 0.0069306930693069585,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy5"
                    ],
                    "chance": 0.002970297029702942,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats51"
                    ],
                    "chance": 0.0009900990099010042,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats128"
                    ],
                    "chance": 0.0009900990099010042,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats129"
                    ],
                    "chance": 0.0009900990099009337,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats47"
                    ],
                    "chance": 0.0009900990099010042,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats48"
                    ],
                    "chance": 0.0009900990099010042,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Pearl4"
                    ],
                    "chance": 0.10891089108910891,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Pearl6"
                    ],
                    "chance": 0.009900990099009901,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Pearl6"
                    ],
                    "chance": 0.12871287128712872,
                    "amount": {
                        "quantity": 10,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Quest71"
                    ],
                    "chance": 0.009900990099009901,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "FoodEvent5",
                        "FoodEvent6",
                        "FoodEvent7",
                        "FoodEvent8"
                    ],
                    "chance": 0.10891089108910891,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "CardsY4"
                    ],
                    "chance": 0.019801980198019802,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "CardsY15"
                    ],
                    "chance": 0.0297029702970297,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "CardsY5"
                    ],
                    "chance": 0.039603960396039604,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                }
            ],
            "opening": [],
            "rare": undefined,
            "once": [],
            "onceWhileEvent": false,
            "override": undefined,
            "spawns": [],
            "spawned": {},
            "spawnCounts": []
        }),
        new EventBoxTableBase(6, <EventBoxTableModel>{
            "box": "Quest70",
            "refused": undefined,
            "milestones": [],
            "rows": [
                {
                    "items": [
                        "PremiumGem"
                    ],
                    "chance": 0.4444444444444444,
                    "amount": {
                        "quantity": 2,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Quest71"
                    ],
                    "chance": 0.1717171717171717,
                    "amount": {
                        "quantity": 2,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy1"
                    ],
                    "chance": 0.09090909090909091,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy3"
                    ],
                    "chance": 0.0707070707070707,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy2"
                    ],
                    "chance": 0.04040404040404041,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Pearl4"
                    ],
                    "chance": 0.04040404040404041,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Pearl5"
                    ],
                    "chance": 0.04040404040404041,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "StoneWeb"
                    ],
                    "chance": 0.015151515151515152,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "StoneT1eb"
                    ],
                    "chance": 0.030303030303030304,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "StoneAeB"
                    ],
                    "chance": 0.05555555555555555,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                }
            ],
            "opening": [],
            "rare": undefined,
            "once": [],
            "onceWhileEvent": false,
            "override": undefined,
            "spawns": [],
            "spawned": {},
            "spawnCounts": []
        }),
        new EventBoxTableBase(7, <EventBoxTableModel>{
            "box": "Quest64",
            "refused": undefined,
            "milestones": [],
            "rows": [
                {
                    "items": [
                        "CardsY0",
                        "CardsY1",
                        "CardsY2"
                    ],
                    "chance": 0.16161616161616163,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "CardsY14"
                    ],
                    "chance": 0.06060606060606061,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Pearl4"
                    ],
                    "chance": 0.20202020202020202,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "StoneHelm1b"
                    ],
                    "chance": 0.1111111111111111,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "StoneT1e"
                    ],
                    "chance": 0.1111111111111111,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "FoodEvent1"
                    ],
                    "chance": 0.06060606060606061,
                    "amount": {
                        "quantity": 25,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "FoodEvent2"
                    ],
                    "chance": 0.06060606060606061,
                    "amount": {
                        "quantity": 25,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "FoodEvent3"
                    ],
                    "chance": 0.06060606060606061,
                    "amount": {
                        "quantity": 25,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "FoodEvent4"
                    ],
                    "chance": 0.06060606060606061,
                    "amount": {
                        "quantity": 25,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "PremiumGem"
                    ],
                    "chance": 0.1111111111111111,
                    "amount": {
                        "quantity": 5,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                }
            ],
            "opening": [],
            "rare": undefined,
            "once": [],
            "onceWhileEvent": false,
            "override": undefined,
            "spawns": [],
            "spawned": {},
            "spawnCounts": []
        }),
        new EventBoxTableBase(8, <EventBoxTableModel>{
            "box": "Quest75",
            "refused": undefined,
            "milestones": [
                {
                    "items": [
                        "EquipmentNametag5"
                    ],
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "start": 500,
                    "to": 599,
                    "once": true
                }
            ],
            "rows": [
                {
                    "items": [
                        "PremiumGem"
                    ],
                    "chance": 0.1919191919191919,
                    "amount": {
                        "quantity": undefined,
                        "low": 3,
                        "high": 5
                    },
                    "byCount": [
                        {
                            "counts": [
                                {
                                    "start": 1,
                                    "after": undefined,
                                    "to": 400
                                }
                            ],
                            "amount": {
                                "quantity": undefined,
                                "low": 7,
                                "high": 9
                            }
                        },
                        {
                            "counts": [
                                {
                                    "start": 401,
                                    "after": undefined,
                                    "to": 499
                                }
                            ],
                            "amount": {
                                "quantity": undefined,
                                "low": 4,
                                "high": 6
                            }
                        },
                        {
                            "counts": [
                                {
                                    "start": undefined,
                                    "after": 500,
                                    "to": undefined
                                }
                            ],
                            "amount": {
                                "quantity": undefined,
                                "low": 3,
                                "high": 5
                            }
                        }
                    ]
                },
                {
                    "items": [
                        "Pearl1",
                        "Pearl2",
                        "Pearl3"
                    ],
                    "chance": 0.10101010101010101,
                    "amount": {
                        "quantity": 25,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy1"
                    ],
                    "chance": 0.15151515151515152,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy2"
                    ],
                    "chance": 0.050505050505050504,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy3"
                    ],
                    "chance": 0.04040404040404041,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy4"
                    ],
                    "chance": 0.010101010101010102,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy5"
                    ],
                    "chance": 0.005050505050505051,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Pearl4"
                    ],
                    "chance": 0.09595959595959595,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Pearl5"
                    ],
                    "chance": 0.04040404040404041,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "ResetCompleted"
                    ],
                    "chance": 0.0010101010101009526,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "ResetCompletedS"
                    ],
                    "chance": 0.0010101010101010962,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "ResetBox"
                    ],
                    "chance": 0.0010101010101009526,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "ClassSwap"
                    ],
                    "chance": 0.0010101010101010962,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats56"
                    ],
                    "chance": 0.0010101010101009526,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats32"
                    ],
                    "chance": 0.0010101010101009526,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats38"
                    ],
                    "chance": 0.0010101010101010962,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "FoodEvent2"
                    ],
                    "chance": 0.013131313131313103,
                    "amount": {
                        "quantity": 25,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "FoodEvent4"
                    ],
                    "chance": 0.020202020202020204,
                    "amount": {
                        "quantity": 25,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "FoodG1",
                        "FoodG2",
                        "FoodG3",
                        "FoodG4",
                        "FoodG5"
                    ],
                    "chance": 0.1919191919191919,
                    "amount": {
                        "quantity": undefined,
                        "low": 3,
                        "high": 5
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "CardsY0",
                        "CardsY1",
                        "CardsY2",
                        "CardsY3",
                        "CardsY4",
                        "CardsY5"
                    ],
                    "chance": 0.050505050505050504,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "CardsY16"
                    ],
                    "chance": 0.015151515151515152,
                    "amount": {
                        "quantity": 2,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "CardsY17"
                    ],
                    "chance": 0.015151515151515152,
                    "amount": {
                        "quantity": 2,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                }
            ],
            "opening": [],
            "rare": undefined,
            "once": [],
            "onceWhileEvent": false,
            "override": undefined,
            "spawns": [],
            "spawned": {},
            "spawnCounts": []
        }),
        new EventBoxTableBase(9, <EventBoxTableModel>{
            "box": "Quest79",
            "refused": undefined,
            "milestones": [
                {
                    "items": [
                        "EquipmentHats145"
                    ],
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "start": 500,
                    "to": 599,
                    "once": true
                }
            ],
            "rows": [
                {
                    "items": [
                        "PremiumGem"
                    ],
                    "chance": 0.1919191919191919,
                    "amount": {
                        "quantity": undefined,
                        "low": 2,
                        "high": 5
                    },
                    "byCount": [
                        {
                            "counts": [
                                {
                                    "start": 1,
                                    "after": undefined,
                                    "to": 250
                                }
                            ],
                            "amount": {
                                "quantity": undefined,
                                "low": 15,
                                "high": 20
                            }
                        },
                        {
                            "counts": [
                                {
                                    "start": 251,
                                    "after": undefined,
                                    "to": 499
                                }
                            ],
                            "amount": {
                                "quantity": undefined,
                                "low": 4,
                                "high": 6
                            }
                        },
                        {
                            "counts": [
                                {
                                    "start": undefined,
                                    "after": 500,
                                    "to": undefined
                                }
                            ],
                            "amount": {
                                "quantity": undefined,
                                "low": 2,
                                "high": 5
                            }
                        }
                    ]
                },
                {
                    "items": [
                        "Pearl1",
                        "Pearl2",
                        "Pearl3"
                    ],
                    "chance": 0.050505050505050504,
                    "amount": {
                        "quantity": 25,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Gfoodcoupon"
                    ],
                    "chance": 0.06060606060606061,
                    "amount": {
                        "quantity": 5,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy1"
                    ],
                    "chance": 0.1414141414141414,
                    "amount": {
                        "quantity": undefined,
                        "low": 1,
                        "high": 2
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy2"
                    ],
                    "chance": 0.050505050505050504,
                    "amount": {
                        "quantity": undefined,
                        "low": 1,
                        "high": 2
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy3"
                    ],
                    "chance": 0.04040404040404041,
                    "amount": {
                        "quantity": undefined,
                        "low": 1,
                        "high": 2
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy4"
                    ],
                    "chance": 0.010101010101010102,
                    "amount": {
                        "quantity": undefined,
                        "low": 1,
                        "high": 2
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy5"
                    ],
                    "chance": 0.005050505050505051,
                    "amount": {
                        "quantity": undefined,
                        "low": 1,
                        "high": 2
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Pearl4"
                    ],
                    "chance": 0.09595959595959595,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Pearl5"
                    ],
                    "chance": 0.04040404040404041,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "ResetCompleted"
                    ],
                    "chance": 0.0010101010101009526,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "ResetCompletedS"
                    ],
                    "chance": 0.0010101010101010962,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "ResetBox"
                    ],
                    "chance": 0.0010101010101009526,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "ClassSwap"
                    ],
                    "chance": 0.0010101010101010962,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats146"
                    ],
                    "chance": 0.0010101010101009526,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats85"
                    ],
                    "chance": 0.0010101010101009526,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats87"
                    ],
                    "chance": 0.0010101010101010962,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats86"
                    ],
                    "chance": 0.0010101010101009526,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats88"
                    ],
                    "chance": 0.0010101010101010962,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats36"
                    ],
                    "chance": 0.0005050505050504763,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "CardsY25"
                    ],
                    "chance": 0.10151515151515149,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "ExpBalloon1"
                    ],
                    "chance": 0.10101010101010101,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "ExpBalloon2"
                    ],
                    "chance": 0.010101010101010102,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "ExpBalloon3"
                    ],
                    "chance": 0.010101010101010102,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "CardsY18"
                    ],
                    "chance": 0.08080808080808081,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                }
            ],
            "opening": [],
            "rare": undefined,
            "once": [],
            "onceWhileEvent": false,
            "override": undefined,
            "spawns": [],
            "spawned": {},
            "spawnCounts": []
        }),
        new EventBoxTableBase(10, <EventBoxTableModel>{
            "box": "Quest85",
            "refused": undefined,
            "milestones": [
                {
                    "items": [
                        "EquipmentNametag35"
                    ],
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "start": 500,
                    "to": 599,
                    "once": true
                }
            ],
            "rows": [
                {
                    "items": [
                        "PremiumGem"
                    ],
                    "chance": 0.1919191919191919,
                    "amount": {
                        "quantity": undefined,
                        "low": 1,
                        "high": 3
                    },
                    "byCount": [
                        {
                            "counts": [
                                {
                                    "start": 1,
                                    "after": undefined,
                                    "to": 499
                                }
                            ],
                            "amount": {
                                "quantity": undefined,
                                "low": 1,
                                "high": 15
                            }
                        },
                        {
                            "counts": [
                                {
                                    "start": undefined,
                                    "after": 500,
                                    "to": undefined
                                }
                            ],
                            "amount": {
                                "quantity": undefined,
                                "low": 1,
                                "high": 3
                            }
                        }
                    ]
                },
                {
                    "items": [
                        "FoodG13"
                    ],
                    "chance": 0.10101010101010101,
                    "amount": {
                        "quantity": undefined,
                        "low": 1,
                        "high": 5
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy6"
                    ],
                    "chance": 0.0010101010101010244,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy1"
                    ],
                    "chance": 0.1505050505050505,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy2"
                    ],
                    "chance": 0.06060606060606061,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy3"
                    ],
                    "chance": 0.03535353535353535,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy4"
                    ],
                    "chance": 0.0070707070707071,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy5"
                    ],
                    "chance": 0.0030303030303030017,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "ExpBalloon1",
                        "ExpBalloon2",
                        "ExpBalloon3"
                    ],
                    "chance": 0.026262626262626276,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats135"
                    ],
                    "chance": 0.0010101010101010244,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats108"
                    ],
                    "chance": 0.0010101010101009526,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats133"
                    ],
                    "chance": 0.0010101010101010244,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats134"
                    ],
                    "chance": 0.0010101010101010244,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats117"
                    ],
                    "chance": 0.0010101010101010244,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats115"
                    ],
                    "chance": 0.0010101010101010244,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats116"
                    ],
                    "chance": 0.0010101010101009526,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats109"
                    ],
                    "chance": 0.0010101010101010244,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats80"
                    ],
                    "chance": 0.0010101010101010244,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Gfoodcoupon"
                    ],
                    "chance": 0.06060606060606061,
                    "amount": {
                        "quantity": 2,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "FoodEvent4"
                    ],
                    "chance": 0.050505050505050504,
                    "amount": {
                        "quantity": 10,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "FoodEvent2"
                    ],
                    "chance": 0.050505050505050504,
                    "amount": {
                        "quantity": 10,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Pearl1"
                    ],
                    "chance": 0.050505050505050504,
                    "amount": {
                        "quantity": 10,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Pearl4",
                        "Pearl5"
                    ],
                    "chance": 0.020202020202020204,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "CardsY19"
                    ],
                    "chance": 0.030303030303030304,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "CardsY24"
                    ],
                    "chance": 0.0707070707070707,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "CardsY6",
                        "CardsY7",
                        "CardsY8",
                        "CardsY9"
                    ],
                    "chance": 0.045454545454545456,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "CardsY24"
                    ],
                    "chance": 0.03535353535353535,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                }
            ],
            "opening": [],
            "rare": undefined,
            "once": [],
            "onceWhileEvent": false,
            "override": undefined,
            "spawns": [],
            "spawned": {},
            "spawnCounts": []
        }),
        new EventBoxTableBase(11, <EventBoxTableModel>{
            "box": "Quest91",
            "refused": undefined,
            "milestones": [],
            "rows": [
                {
                    "items": [
                        "Quest89"
                    ],
                    "chance": 0.1717171717171717,
                    "amount": {
                        "quantity": 2,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Quest89"
                    ],
                    "chance": 0.47474747474747475,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy5"
                    ],
                    "chance": 0.08080808080808081,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy6"
                    ],
                    "chance": 0.020202020202020204,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy9"
                    ],
                    "chance": 0.050505050505050504,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "ExpBalloon2"
                    ],
                    "chance": 0.050505050505050504,
                    "amount": {
                        "quantity": 4,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "ExpBalloon3"
                    ],
                    "chance": 0.050505050505050504,
                    "amount": {
                        "quantity": 3,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy9"
                    ],
                    "chance": 0.06060606060606061,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy9"
                    ],
                    "chance": 0.010101010101010102,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy9"
                    ],
                    "chance": 0.010101010101010102,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy9"
                    ],
                    "chance": 0.010101010101010102,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy9"
                    ],
                    "chance": 0.010101010101010102,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                }
            ],
            "opening": [],
            "rare": undefined,
            "once": [],
            "onceWhileEvent": false,
            "override": undefined,
            "spawns": [],
            "spawned": {},
            "spawnCounts": []
        }),
        new EventBoxTableBase(12, <EventBoxTableModel>{
            "box": "Quest92",
            "refused": undefined,
            "milestones": [],
            "rows": [
                {
                    "items": [
                        "Quest91"
                    ],
                    "chance": 0.0019191919191919207,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "PremiumGem"
                    ],
                    "chance": 0.18999999999999997,
                    "amount": {
                        "quantity": undefined,
                        "low": 1,
                        "high": 3
                    },
                    "byCount": [
                        {
                            "counts": [
                                {
                                    "start": 1,
                                    "after": undefined,
                                    "to": 300
                                }
                            ],
                            "amount": {
                                "quantity": undefined,
                                "low": 8,
                                "high": 12
                            }
                        },
                        {
                            "counts": [
                                {
                                    "start": 301,
                                    "after": undefined,
                                    "to": 600
                                }
                            ],
                            "amount": {
                                "quantity": undefined,
                                "low": 3,
                                "high": 4
                            }
                        },
                        {
                            "counts": [
                                {
                                    "start": 601,
                                    "after": undefined,
                                    "to": undefined
                                }
                            ],
                            "amount": {
                                "quantity": undefined,
                                "low": 1,
                                "high": 3
                            }
                        }
                    ]
                },
                {
                    "items": [
                        "Quest91"
                    ],
                    "chance": 0.00031986531986532006,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "FoodG13"
                    ],
                    "chance": 0.03166666666666666,
                    "amount": {
                        "quantity": undefined,
                        "low": 1,
                        "high": 3
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Quest91"
                    ],
                    "chance": 0.0015993265993266006,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "FoodG1",
                        "FoodG2",
                        "FoodG3",
                        "FoodG4"
                    ],
                    "chance": 0.15833333333333333,
                    "amount": {
                        "quantity": undefined,
                        "low": 1,
                        "high": 3
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Quest91"
                    ],
                    "chance": 0.00090909090909091,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy1"
                    ],
                    "chance": 0.09,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Quest91"
                    ],
                    "chance": 0.000454545454545455,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy2"
                    ],
                    "chance": 0.045,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Quest91"
                    ],
                    "chance": 0.0002020202020202022,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy3"
                    ],
                    "chance": 0.02,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Quest91"
                    ],
                    "chance": 7.070707070707106e-05,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy4"
                    ],
                    "chance": 0.007000000000000029,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Quest91"
                    ],
                    "chance": 3.0303030303030045e-05,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy5"
                    ],
                    "chance": 0.0029999999999999714,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Quest91"
                    ],
                    "chance": 0.00025252525252525274,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "ExpBalloon1"
                    ],
                    "chance": 0.024999999999999998,
                    "amount": {
                        "quantity": 2,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Quest91"
                    ],
                    "chance": 1.0101010101010254e-05,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats109"
                    ],
                    "chance": 0.0010000000000000141,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Quest91"
                    ],
                    "chance": 2.020202020201979e-05,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Ht"
                    ],
                    "chance": 0.0019999999999999575,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Quest91"
                    ],
                    "chance": 1.0101010101010254e-05,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "ResetCompletedS"
                    ],
                    "chance": 0.0010000000000000141,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Quest91"
                    ],
                    "chance": 1.0101010101010254e-05,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats111"
                    ],
                    "chance": 0.0010000000000000141,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Quest91"
                    ],
                    "chance": 1.0101010101010254e-05,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats85"
                    ],
                    "chance": 0.0010000000000000141,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Quest91"
                    ],
                    "chance": 2.020202020201979e-05,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentNametag14"
                    ],
                    "chance": 0.0019999999999999575,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": [
                        {
                            "counts": [
                                {
                                    "start": 1,
                                    "after": undefined,
                                    "to": 1399
                                }
                            ],
                            "amount": {
                                "quantity": 1,
                                "low": undefined,
                                "high": undefined
                            }
                        }
                    ]
                },
                {
                    "items": [
                        "Gfoodcoupon"
                    ],
                    "chance": 0.0019999999999999575,
                    "amount": {
                        "quantity": 2,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": [
                        {
                            "counts": [
                                {
                                    "start": 1400,
                                    "after": undefined,
                                    "to": undefined
                                }
                            ],
                            "amount": {
                                "quantity": 2,
                                "low": undefined,
                                "high": undefined
                            }
                        }
                    ]
                },
                {
                    "items": [
                        "Quest91"
                    ],
                    "chance": 0.0006262626262626271,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Gfoodcoupon"
                    ],
                    "chance": 0.06200000000000003,
                    "amount": {
                        "quantity": 2,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Quest91"
                    ],
                    "chance": 0.0005050505050505055,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Gfoodcoupon"
                    ],
                    "chance": 0.049999999999999996,
                    "amount": {
                        "quantity": 5,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Quest91"
                    ],
                    "chance": 0.001010101010101011,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "CardsY0",
                        "CardsY1",
                        "CardsY2"
                    ],
                    "chance": 0.09999999999999999,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Quest91"
                    ],
                    "chance": 0.0002020202020202022,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "CardsY14"
                    ],
                    "chance": 0.02,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Quest91"
                    ],
                    "chance": 0.001010101010101011,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "FoodEvent1",
                        "FoodEvent2",
                        "FoodEvent3",
                        "FoodEvent4"
                    ],
                    "chance": 0.09999999999999999,
                    "amount": {
                        "quantity": undefined,
                        "low": 5,
                        "high": 10
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Quest91"
                    ],
                    "chance": 0.0003030303030303033,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "StoneHelm1b"
                    ],
                    "chance": 0.03,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Quest91"
                    ],
                    "chance": 0.0003030303030303033,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "StoneT1e"
                    ],
                    "chance": 0.03,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Quest91"
                    ],
                    "chance": 0.0002020202020202022,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "StoneZ4"
                    ],
                    "chance": 0.02,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                }
            ],
            "opening": [],
            "rare": undefined,
            "once": [],
            "onceWhileEvent": false,
            "override": undefined,
            "spawns": [],
            "spawned": {},
            "spawnCounts": []
        }),
        new EventBoxTableBase(13, <EventBoxTableModel>{
            "box": "Quest88",
            "refused": undefined,
            "milestones": [],
            "rows": [
                {
                    "items": [
                        "Quest89"
                    ],
                    "chance": 1,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                }
            ],
            "opening": [],
            "rare": undefined,
            "once": [],
            "onceWhileEvent": false,
            "override": undefined,
            "spawns": [],
            "spawned": {},
            "spawnCounts": []
        }),
        new EventBoxTableBase(14, <EventBoxTableModel>{
            "box": "Quest109",
            "refused": undefined,
            "milestones": [
                {
                    "items": [
                        "EquipmentNametag9"
                    ],
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "start": 400,
                    "to": 799,
                    "once": true
                }
            ],
            "rows": [
                {
                    "items": [
                        "PremiumGem"
                    ],
                    "chance": 0.1919191919191919,
                    "amount": {
                        "quantity": undefined,
                        "low": 1,
                        "high": 2
                    },
                    "byCount": [
                        {
                            "counts": [
                                {
                                    "start": 1,
                                    "after": undefined,
                                    "to": 100
                                }
                            ],
                            "amount": {
                                "quantity": undefined,
                                "low": 12,
                                "high": 15
                            }
                        },
                        {
                            "counts": [
                                {
                                    "start": 101,
                                    "after": undefined,
                                    "to": 399
                                }
                            ],
                            "amount": {
                                "quantity": undefined,
                                "low": 3,
                                "high": 4
                            }
                        },
                        {
                            "counts": [
                                {
                                    "start": undefined,
                                    "after": 400,
                                    "to": undefined
                                }
                            ],
                            "amount": {
                                "quantity": undefined,
                                "low": 1,
                                "high": 2
                            }
                        }
                    ]
                },
                {
                    "items": [
                        "Gfoodcoupon"
                    ],
                    "chance": 0.35353535353535354,
                    "amount": {
                        "quantity": undefined,
                        "low": 1,
                        "high": 3
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy1"
                    ],
                    "chance": 0.010101010101010102,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy2"
                    ],
                    "chance": 0.006060606060606075,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy3"
                    ],
                    "chance": 0.0020202020202019773,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy4"
                    ],
                    "chance": 0.0010101010101010244,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy5"
                    ],
                    "chance": 0.0010101010101010244,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "ExpBalloon1"
                    ],
                    "chance": 0.030303030303030304,
                    "amount": {
                        "quantity": 2,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats141"
                    ],
                    "chance": 0.0010101010101010244,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats117"
                    ],
                    "chance": 0.0010101010101010244,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentNametag12"
                    ],
                    "chance": 0.0010101010101009526,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats46"
                    ],
                    "chance": 0.0010101010101010244,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats37"
                    ],
                    "chance": 0.0010101010101010244,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Gfoodcoupon"
                    ],
                    "chance": 0.045454545454545456,
                    "amount": {
                        "quantity": 2,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Gfoodcoupon"
                    ],
                    "chance": 0.050505050505050504,
                    "amount": {
                        "quantity": 5,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "CardsY0",
                        "CardsY1",
                        "CardsY2",
                        "CardsY3",
                        "CardsY4",
                        "CardsY5",
                        "CardsY6"
                    ],
                    "chance": 0.10101010101010101,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "CardsY18"
                    ],
                    "chance": 0.020202020202020204,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "CardsY20"
                    ],
                    "chance": 0.0707070707070707,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Gfoodcoupon"
                    ],
                    "chance": 0.1111111111111111,
                    "amount": {
                        "quantity": 3,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                }
            ],
            "opening": [],
            "rare": undefined,
            "once": [],
            "onceWhileEvent": false,
            "override": undefined,
            "spawns": [],
            "spawned": {},
            "spawnCounts": []
        }),
        new EventBoxTableBase(15, <EventBoxTableModel>{
            "box": "Quest113",
            "refused": undefined,
            "milestones": [
                {
                    "items": [
                        "EquipmentNametag31"
                    ],
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "start": 500,
                    "to": 799,
                    "once": true
                }
            ],
            "rows": [
                {
                    "items": [
                        "PremiumGem"
                    ],
                    "chance": 0.1919191919191919,
                    "amount": {
                        "quantity": undefined,
                        "low": 1,
                        "high": 3
                    },
                    "byCount": [
                        {
                            "counts": [
                                {
                                    "start": 1,
                                    "after": undefined,
                                    "to": 150
                                }
                            ],
                            "amount": {
                                "quantity": undefined,
                                "low": 15,
                                "high": 20
                            }
                        },
                        {
                            "counts": [
                                {
                                    "start": 151,
                                    "after": undefined,
                                    "to": 499
                                }
                            ],
                            "amount": {
                                "quantity": undefined,
                                "low": 3,
                                "high": 4
                            }
                        },
                        {
                            "counts": [
                                {
                                    "start": undefined,
                                    "after": 500,
                                    "to": undefined
                                }
                            ],
                            "amount": {
                                "quantity": undefined,
                                "low": 1,
                                "high": 3
                            }
                        }
                    ]
                },
                {
                    "items": [
                        "FoodEvent1",
                        "FoodEvent2",
                        "FoodEvent3",
                        "FoodEvent4"
                    ],
                    "chance": 0.010101010101010102,
                    "amount": {
                        "quantity": undefined,
                        "low": 5,
                        "high": 20
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "GfoodcouponS"
                    ],
                    "chance": 0.3434343434343434,
                    "amount": {
                        "quantity": undefined,
                        "low": 5,
                        "high": 50
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy1"
                    ],
                    "chance": 0.010101010101010102,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy2"
                    ],
                    "chance": 0.006060606060606075,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy3"
                    ],
                    "chance": 0.0020202020202019773,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy4"
                    ],
                    "chance": 0.0010101010101010244,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy5"
                    ],
                    "chance": 0.0010101010101010244,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "ExpBalloon3"
                    ],
                    "chance": 0.030303030303030304,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentNametag11"
                    ],
                    "chance": 0.0005050505050504763,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentNametag14"
                    ],
                    "chance": 0.0005050505050505481,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats124"
                    ],
                    "chance": 0.0010101010101010244,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats125"
                    ],
                    "chance": 0.0010101010101009526,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats126"
                    ],
                    "chance": 0.0010101010101010244,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats129"
                    ],
                    "chance": 0.0010101010101010244,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats111"
                    ],
                    "chance": 0.0010101010101010244,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats153"
                    ],
                    "chance": 0.0010101010101010244,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Gfoodcoupon"
                    ],
                    "chance": 0.04343434343434341,
                    "amount": {
                        "quantity": 2,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Gfoodcoupon"
                    ],
                    "chance": 0.10101010101010101,
                    "amount": {
                        "quantity": 5,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "CardsY1",
                        "CardsY2"
                    ],
                    "chance": 0.050505050505050504,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "CardsY21"
                    ],
                    "chance": 0.030303030303030304,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "CardsY26"
                    ],
                    "chance": 0.06060606060606061,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Gfoodcoupon"
                    ],
                    "chance": 0.1111111111111111,
                    "amount": {
                        "quantity": 3,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                }
            ],
            "opening": [],
            "rare": undefined,
            "once": [],
            "onceWhileEvent": false,
            "override": undefined,
            "spawns": [],
            "spawned": {},
            "spawnCounts": []
        }),
        new EventBoxTableBase(16, <EventBoxTableModel>{
            "box": "Quest117",
            "refused": undefined,
            "milestones": [
                {
                    "items": [
                        "EquipmentNametag34"
                    ],
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "start": 500,
                    "to": 500,
                    "once": false
                }
            ],
            "rows": [
                {
                    "items": [
                        "PremiumGem"
                    ],
                    "chance": 0.18811881188118812,
                    "amount": {
                        "quantity": undefined,
                        "low": 8,
                        "high": 11
                    },
                    "byCount": [
                        {
                            "counts": [
                                {
                                    "start": 1,
                                    "after": undefined,
                                    "to": 499
                                }
                            ],
                            "amount": {
                                "quantity": undefined,
                                "low": 8,
                                "high": 11
                            }
                        },
                        {
                            "counts": [
                                {
                                    "start": undefined,
                                    "after": 500,
                                    "to": undefined
                                }
                            ],
                            "amount": {
                                "quantity": undefined,
                                "low": 2,
                                "high": 3
                            }
                        }
                    ]
                },
                {
                    "items": [
                        "Quest112"
                    ],
                    "chance": 0.10891089108910891,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Quest76"
                    ],
                    "chance": 0.0049504950495049506,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy1"
                    ],
                    "chance": 0.15346534653465346,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy2"
                    ],
                    "chance": 0.039603960396039604,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy3"
                    ],
                    "chance": 0.034653465346534656,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy4"
                    ],
                    "chance": 0.0069306930693069585,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy5"
                    ],
                    "chance": 0.002970297029702942,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats50"
                    ],
                    "chance": 0.0009900990099010042,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats96"
                    ],
                    "chance": 0.0009900990099010042,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats130"
                    ],
                    "chance": 0.0009900990099009337,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats131"
                    ],
                    "chance": 0.0009900990099010042,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "EquipmentHats87"
                    ],
                    "chance": 0.0009900990099010042,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Pearl4"
                    ],
                    "chance": 0.10891089108910891,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Pearl6"
                    ],
                    "chance": 0.009900990099009901,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Pearl6"
                    ],
                    "chance": 0.12871287128712872,
                    "amount": {
                        "quantity": 10,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Quest71"
                    ],
                    "chance": 0.009900990099009901,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "FoodG1",
                        "FoodG2",
                        "FoodG3",
                        "FoodG4",
                        "FoodG5",
                        "FoodG6"
                    ],
                    "chance": 0.10891089108910891,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "CardsY22"
                    ],
                    "chance": 0.0297029702970297,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "CardsY23"
                    ],
                    "chance": 0.0594059405940594,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                }
            ],
            "opening": [],
            "rare": undefined,
            "once": [],
            "onceWhileEvent": false,
            "override": undefined,
            "spawns": [],
            "spawned": {},
            "spawnCounts": []
        }),
        new EventBoxTableBase(17, <EventBoxTableModel>{
            "box": "Quest42",
            "refused": undefined,
            "milestones": [],
            "rows": [
                {
                    "items": [
                        "Quest43"
                    ],
                    "chance": 0.47474747474747475,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Quest44"
                    ],
                    "chance": 0.09090909090909091,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Pearl4"
                    ],
                    "chance": 0.050505050505050504,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "PremiumGem"
                    ],
                    "chance": 0.15151515151515152,
                    "amount": {
                        "quantity": 4,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "CardsY8"
                    ],
                    "chance": 0.045454545454545456,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "CardsY9"
                    ],
                    "chance": 0.045454545454545456,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy1"
                    ],
                    "chance": 0.030303030303030304,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "Timecandy2"
                    ],
                    "chance": 0.010101010101010102,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "StoneWe"
                    ],
                    "chance": 0.015151515151515152,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "StoneTe"
                    ],
                    "chance": 0.045454545454545456,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                },
                {
                    "items": [
                        "StoneAe"
                    ],
                    "chance": 0.04040404040404041,
                    "amount": {
                        "quantity": 1,
                        "low": undefined,
                        "high": undefined
                    },
                    "byCount": []
                }
            ],
            "opening": [],
            "rare": undefined,
            "once": [],
            "onceWhileEvent": false,
            "override": undefined,
            "spawns": [],
            "spawned": {},
            "spawnCounts": []
        }),
        new EventBoxTableBase(18, <EventBoxTableModel>{
            "box": "CardPack6",
            "refused": "CardPack6 leaf 0: a condition other than the counter: ['3!=u']",
            "milestones": [],
            "rows": [],
            "opening": [],
            "rare": undefined,
            "once": [],
            "onceWhileEvent": false,
            "override": undefined,
            "spawns": [],
            "spawned": {},
            "spawnCounts": []
        }),
        new EventBoxTableBase(19, <EventBoxTableModel>{
            "box": "CardPack7",
            "refused": "CardPack7 leaf 0: a condition other than the counter: ['3!=u']",
            "milestones": [],
            "rows": [],
            "opening": [],
            "rare": undefined,
            "once": [],
            "onceWhileEvent": false,
            "override": undefined,
            "spawns": [],
            "spawned": {},
            "spawnCounts": []
        })    
]
}
