import { ArcadeBucketRewardRepoRowModel } from '../model/arcadeBucketRewardRepoRowModel';
import { ArcadeBucketRowModel } from '../model/arcadeBucketRowModel';

export class ArcadeBucketRowBase { constructor(public index: number, public data: ArcadeBucketRowModel) { } }



export const initArcadeBucketRepo = () => {
    return [    
        new ArcadeBucketRowBase(0, <ArcadeBucketRowModel>{
            "tier": 0,
            "rewards": [
                {
                    "tier": 0,
                    "reward": "a0",
                    "chance": 0.25,
                    "amount": "1",
                    "panelChance": 25,
                    "grant": {
                        "id": "a0",
                        "items": [],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": "d0"
                    }
                },
                {
                    "tier": 0,
                    "reward": "a7",
                    "chance": 0.333,
                    "amount": "3",
                    "panelChance": 33.3,
                    "grant": {
                        "id": "a7",
                        "items": [],
                        "upper": undefined,
                        "slots": [
                            75
                        ],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 0,
                    "reward": "a8",
                    "chance": 0.417,
                    "amount": "50xLV",
                    "panelChance": 41.7,
                    "grant": {
                        "id": "a8",
                        "items": [],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [],
                        "gems": false,
                        "money": true,
                        "placed": undefined,
                        "portal": undefined
                    }
                }
            ],
            "name": "White"
        }),
        new ArcadeBucketRowBase(1, <ArcadeBucketRowModel>{
            "tier": 1,
            "rewards": [
                {
                    "tier": 1,
                    "reward": "a1",
                    "chance": 0.3,
                    "amount": "1",
                    "panelChance": 30,
                    "grant": {
                        "id": "a1",
                        "items": [],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": "d1"
                    }
                },
                {
                    "tier": 1,
                    "reward": "a7",
                    "chance": 0.4,
                    "amount": "6",
                    "panelChance": 40,
                    "grant": {
                        "id": "a7",
                        "items": [],
                        "upper": undefined,
                        "slots": [
                            75
                        ],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 1,
                    "reward": "a9",
                    "chance": 0.122,
                    "amount": "1",
                    "panelChance": 12.2,
                    "grant": {
                        "id": "a9",
                        "items": [],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [
                            "ObolFragments"
                        ],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 1,
                    "reward": "a10",
                    "chance": 0.014,
                    "amount": "1",
                    "panelChance": 1.4,
                    "grant": {
                        "id": "a10",
                        "items": [
                            {
                                "item": "Timecandy1",
                                "qty": 1,
                                "below": undefined,
                                "chance": undefined
                            }
                        ],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 1,
                    "reward": "a15",
                    "chance": 0.044,
                    "amount": "1",
                    "panelChance": 4.4,
                    "grant": {
                        "id": "a15",
                        "items": [
                            {
                                "item": "Gfoodcoupon",
                                "qty": 1,
                                "below": undefined,
                                "chance": undefined
                            }
                        ],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 1,
                    "reward": "a16",
                    "chance": 0.12,
                    "amount": "1",
                    "panelChance": 12,
                    "grant": {
                        "id": "a16",
                        "items": [],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [],
                        "gems": true,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                }
            ],
            "name": "Copper"
        }),
        new ArcadeBucketRowBase(2, <ArcadeBucketRowModel>{
            "tier": 2,
            "rewards": [
                {
                    "tier": 2,
                    "reward": "a2",
                    "chance": 0.31,
                    "amount": "1",
                    "panelChance": 31,
                    "grant": {
                        "id": "a2",
                        "items": [],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": "d2"
                    }
                },
                {
                    "tier": 2,
                    "reward": "a7",
                    "chance": 0.2,
                    "amount": "12",
                    "panelChance": 20,
                    "grant": {
                        "id": "a7",
                        "items": [],
                        "upper": undefined,
                        "slots": [
                            75
                        ],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 2,
                    "reward": "a9",
                    "chance": 0.04,
                    "amount": "3",
                    "panelChance": 4,
                    "grant": {
                        "id": "a9",
                        "items": [],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [
                            "ObolFragments"
                        ],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 2,
                    "reward": "a11",
                    "chance": 0.01,
                    "amount": "1",
                    "panelChance": 1,
                    "grant": {
                        "id": "a11",
                        "items": [
                            {
                                "item": "Timecandy2",
                                "qty": 1,
                                "below": undefined,
                                "chance": undefined
                            }
                        ],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 2,
                    "reward": "a17",
                    "chance": 0.04,
                    "amount": "1",
                    "panelChance": 4,
                    "grant": {
                        "id": "a17",
                        "items": [
                            {
                                "item": "ItemsCoupon1",
                                "qty": 1,
                                "below": undefined,
                                "chance": undefined
                            }
                        ],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 2,
                    "reward": "a16",
                    "chance": 0.165,
                    "amount": "4",
                    "panelChance": 16.5,
                    "grant": {
                        "id": "a16",
                        "items": [],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [],
                        "gems": true,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 2,
                    "reward": "a4",
                    "chance": 0.08,
                    "amount": "1",
                    "panelChance": 8,
                    "grant": {
                        "id": "a4",
                        "items": [],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": "PachiDice",
                        "portal": undefined
                    }
                },
                {
                    "tier": 2,
                    "reward": "a5",
                    "chance": 0.155,
                    "amount": "8",
                    "panelChance": 15.5,
                    "grant": {
                        "id": "a5",
                        "items": [],
                        "upper": undefined,
                        "slots": [
                            74
                        ],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                }
            ],
            "name": "Silver"
        }),
        new ArcadeBucketRowBase(3, <ArcadeBucketRowModel>{
            "tier": 3,
            "rewards": [
                {
                    "tier": 3,
                    "reward": "a3",
                    "chance": 0.33,
                    "amount": "1",
                    "panelChance": 33,
                    "grant": {
                        "id": "a3",
                        "items": [],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": "d3"
                    }
                },
                {
                    "tier": 3,
                    "reward": "a7",
                    "chance": 0.18,
                    "amount": "75",
                    "panelChance": 18,
                    "grant": {
                        "id": "a7",
                        "items": [],
                        "upper": undefined,
                        "slots": [
                            75
                        ],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 3,
                    "reward": "a12",
                    "chance": 0.01,
                    "amount": "1",
                    "panelChance": 1,
                    "grant": {
                        "id": "a12",
                        "items": [
                            {
                                "item": "Timecandy3",
                                "qty": 1,
                                "below": undefined,
                                "chance": undefined
                            }
                        ],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 3,
                    "reward": "a20",
                    "chance": 0.033,
                    "amount": "1",
                    "panelChance": 3.3,
                    "grant": {
                        "id": "a20",
                        "items": [
                            {
                                "item": "ExpBalloon2",
                                "qty": 2,
                                "below": undefined,
                                "chance": undefined
                            }
                        ],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 3,
                    "reward": "a19",
                    "chance": 0.0009,
                    "amount": "1",
                    "panelChance": 0.1,
                    "grant": {
                        "id": "a19",
                        "items": [
                            {
                                "item": "StampC4",
                                "qty": 1,
                                "below": undefined,
                                "chance": 0.08
                            },
                            {
                                "item": "StampC5",
                                "qty": 1,
                                "below": undefined,
                                "chance": 0.2
                            },
                            {
                                "item": "StampC8",
                                "qty": 1,
                                "below": undefined,
                                "chance": undefined
                            }
                        ],
                        "upper": 0.5539,
                        "slots": [],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 3,
                    "reward": "a16",
                    "chance": 0.1661,
                    "amount": "16",
                    "panelChance": 16.6,
                    "grant": {
                        "id": "a16",
                        "items": [],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [],
                        "gems": true,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 3,
                    "reward": "a4",
                    "chance": 0.12,
                    "amount": "1",
                    "panelChance": 12,
                    "grant": {
                        "id": "a4",
                        "items": [],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": "PachiDice",
                        "portal": undefined
                    }
                },
                {
                    "tier": 3,
                    "reward": "a5",
                    "chance": 0.16,
                    "amount": "20",
                    "panelChance": 16,
                    "grant": {
                        "id": "a5",
                        "items": [],
                        "upper": undefined,
                        "slots": [
                            74
                        ],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                }
            ],
            "name": "Gold"
        }),
        new ArcadeBucketRowBase(4, <ArcadeBucketRowModel>{
            "tier": 4,
            "rewards": [
                {
                    "tier": 4,
                    "reward": "a7",
                    "chance": 0.25,
                    "amount": "200",
                    "panelChance": 25,
                    "grant": {
                        "id": "a7",
                        "items": [],
                        "upper": undefined,
                        "slots": [
                            75
                        ],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 4,
                    "reward": "a18",
                    "chance": 0.06,
                    "amount": "1",
                    "panelChance": 6,
                    "grant": {
                        "id": "a18",
                        "items": [
                            {
                                "item": "ItemsCoupon2",
                                "qty": 1,
                                "below": undefined,
                                "chance": undefined
                            }
                        ],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 4,
                    "reward": "a13",
                    "chance": 0.02,
                    "amount": "1",
                    "panelChance": 2,
                    "grant": {
                        "id": "a13",
                        "items": [
                            {
                                "item": "Timecandy4",
                                "qty": 1,
                                "below": undefined,
                                "chance": undefined
                            }
                        ],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 4,
                    "reward": "a21",
                    "chance": 0.08,
                    "amount": "1",
                    "panelChance": 8,
                    "grant": {
                        "id": "a21",
                        "items": [
                            {
                                "item": "StonePremSTR",
                                "qty": 1,
                                "below": 0.35,
                                "chance": undefined
                            },
                            {
                                "item": "StonePremWIS",
                                "qty": 1,
                                "below": 0.37,
                                "chance": undefined
                            },
                            {
                                "item": "StonePremAGI",
                                "qty": 1,
                                "below": 0.39,
                                "chance": undefined
                            },
                            {
                                "item": "StonePremLUK",
                                "qty": 1,
                                "below": undefined,
                                "chance": undefined
                            }
                        ],
                        "upper": 0.41,
                        "slots": [],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 4,
                    "reward": "a23",
                    "chance": 0.05,
                    "amount": "1",
                    "panelChance": 5,
                    "grant": {
                        "id": "a23",
                        "items": [
                            {
                                "item": "GemP9",
                                "qty": 1,
                                "below": undefined,
                                "chance": undefined
                            }
                        ],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 4,
                    "reward": "a16",
                    "chance": 0.18,
                    "amount": "50",
                    "panelChance": 18,
                    "grant": {
                        "id": "a16",
                        "items": [],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [],
                        "gems": true,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 4,
                    "reward": "a27",
                    "chance": 0.01,
                    "amount": undefined,
                    "panelChance": undefined,
                    "grant": {
                        "id": "a27",
                        "items": [
                            {
                                "item": "BallJoePickle",
                                "qty": 1,
                                "below": undefined,
                                "chance": undefined
                            }
                        ],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 4,
                    "reward": "a4",
                    "chance": 0.17,
                    "amount": "1",
                    "panelChance": 18,
                    "grant": {
                        "id": "a4",
                        "items": [],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": "PachiDice",
                        "portal": undefined
                    }
                },
                {
                    "tier": 4,
                    "reward": "a5",
                    "chance": 0.18,
                    "amount": "40",
                    "panelChance": 18,
                    "grant": {
                        "id": "a5",
                        "items": [],
                        "upper": undefined,
                        "slots": [
                            74
                        ],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                }
            ],
            "name": "Dementia"
        }),
        new ArcadeBucketRowBase(5, <ArcadeBucketRowModel>{
            "tier": 5,
            "rewards": [
                {
                    "tier": 5,
                    "reward": "a7",
                    "chance": 0.2,
                    "amount": "500",
                    "panelChance": 20,
                    "grant": {
                        "id": "a7",
                        "items": [],
                        "upper": undefined,
                        "slots": [
                            75
                        ],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 5,
                    "reward": "a14",
                    "chance": 0.07,
                    "amount": "1",
                    "panelChance": 7,
                    "grant": {
                        "id": "a14",
                        "items": [
                            {
                                "item": "Timecandy6",
                                "qty": 1,
                                "below": undefined,
                                "chance": undefined
                            }
                        ],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 5,
                    "reward": "a16",
                    "chance": 0.17,
                    "amount": "250",
                    "panelChance": 17,
                    "grant": {
                        "id": "a16",
                        "items": [],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [],
                        "gems": true,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 5,
                    "reward": "a5",
                    "chance": 0.35,
                    "amount": "100",
                    "panelChance": 35,
                    "grant": {
                        "id": "a5",
                        "items": [],
                        "upper": undefined,
                        "slots": [
                            74
                        ],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 5,
                    "reward": "a24",
                    "chance": 0.08,
                    "amount": "1",
                    "panelChance": 8,
                    "grant": {
                        "id": "a24",
                        "items": [
                            {
                                "item": "GemP10",
                                "qty": 1,
                                "below": undefined,
                                "chance": undefined
                            }
                        ],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 5,
                    "reward": "a22",
                    "chance": 0.02,
                    "amount": "1",
                    "panelChance": 2,
                    "grant": {
                        "id": "a22",
                        "items": [
                            {
                                "item": "EquipmentHats65",
                                "qty": 1,
                                "below": undefined,
                                "chance": undefined
                            }
                        ],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 5,
                    "reward": "a25",
                    "chance": 0.08,
                    "amount": "3",
                    "panelChance": 8,
                    "grant": {
                        "id": "a25",
                        "items": [
                            {
                                "item": "ExpBalloon3",
                                "qty": 3,
                                "below": undefined,
                                "chance": undefined
                            }
                        ],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 5,
                    "reward": "a26",
                    "chance": 0.03,
                    "amount": "1",
                    "panelChance": 3,
                    "grant": {
                        "id": "a26",
                        "items": [
                            {
                                "item": "CardPack2",
                                "qty": 1,
                                "below": 0.99,
                                "chance": undefined
                            },
                            {
                                "item": "CardPack3",
                                "qty": 1,
                                "below": undefined,
                                "chance": undefined
                            }
                        ],
                        "upper": 1,
                        "slots": [],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                }
            ],
            "name": "Dreadlo"
        }),
        new ArcadeBucketRowBase(6, <ArcadeBucketRowModel>{
            "tier": 6,
            "rewards": [
                {
                    "tier": 6,
                    "reward": "a16",
                    "chance": 1,
                    "amount": "2000",
                    "panelChance": 100,
                    "grant": {
                        "id": "a16",
                        "items": [],
                        "upper": undefined,
                        "slots": [],
                        "currencies": [],
                        "gems": true,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 6,
                    "reward": "a7",
                    "chance": 1,
                    "amount": "3000",
                    "panelChance": 100,
                    "grant": {
                        "id": "a7",
                        "items": [],
                        "upper": undefined,
                        "slots": [
                            75
                        ],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                },
                {
                    "tier": 6,
                    "reward": "a5",
                    "chance": 1,
                    "amount": "250",
                    "panelChance": 100,
                    "grant": {
                        "id": "a5",
                        "items": [],
                        "upper": undefined,
                        "slots": [
                            74
                        ],
                        "currencies": [],
                        "gems": false,
                        "money": false,
                        "placed": undefined,
                        "portal": undefined
                    }
                }
            ],
            "name": "Godshard (Jackpot)"
        })    
]
}
