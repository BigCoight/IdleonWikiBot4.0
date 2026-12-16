import { GameText } from '../model/gameText';
import { ShowdownBonusModel } from '../model/showdownBonusModel';
import { ShowdownRewardModel } from '../model/showdownRewardModel';
import { ShowdownsModel } from '../model/showdownsModel';

export class ShowdownsBase { constructor(public index: number, public data: ShowdownsModel) { } }



export const initShowdownsRepo = () => {
    return [    
        new ShowdownsBase(0, <ShowdownsModel>{
            "base": 135000000000000,
            "ratio": 1.52,
            "cycle": 48,
            "rewards": [
                {
                    "text": "}x Ninja Stealth",
                    "value": 30
                },
                {
                    "text": "}x Deathbringer Extra Bones",
                    "value": 5
                },
                {
                    "text": "}x Ninja Stealth",
                    "value": 30
                },
                {
                    "text": "$% cheaper Farming Upgrades",
                    "value": 20
                },
                {
                    "text": "}x Deathbringer Extra Bones",
                    "value": 5
                },
                {
                    "text": "}x Windwalker Extra Dust",
                    "value": 5
                },
                {
                    "text": "}x Ninja Stealth",
                    "value": 30
                },
                {
                    "text": "$% cheaper Farming Upgrades",
                    "value": 20
                },
                {
                    "text": "}x Windwalker Extra Dust",
                    "value": 5
                },
                {
                    "text": "+{ Opals",
                    "value": 1
                },
                {
                    "text": "}x Deathbringer Extra Bones",
                    "value": 5
                },
                {
                    "text": "}x Ninja Stealth",
                    "value": 30
                },
                {
                    "text": "$% cheaper Farming Upgrades",
                    "value": 20
                },
                {
                    "text": "}x Windwalker Extra Dust",
                    "value": 5
                },
                {
                    "text": "+{% Equinox Bar Fill Rate",
                    "value": 15
                },
                {
                    "text": "}x Ninja Stealth",
                    "value": 30
                },
                {
                    "text": "}x Deathbringer Extra Bones",
                    "value": 5
                },
                {
                    "text": "$% cheaper Farming Upgrades",
                    "value": 20
                },
                {
                    "text": "}x Windwalker Extra Dust",
                    "value": 5
                },
                {
                    "text": "}x Ninja Stealth",
                    "value": 30
                },
                {
                    "text": "}x Arcane Cultist Extra Tachyons",
                    "value": 5
                },
                {
                    "text": "+{% Equinox Bar Fill Rate",
                    "value": 15
                },
                {
                    "text": "}x Windwalker Extra Dust",
                    "value": 5
                },
                {
                    "text": "$% cheaper Farming Upgrades",
                    "value": 20
                },
                {
                    "text": "}x Gaming Bit gain",
                    "value": 50
                },
                {
                    "text": "}x Ninja Stealth",
                    "value": 30
                },
                {
                    "text": "}x Deathbringer Extra Bones",
                    "value": 5
                },
                {
                    "text": "+{ Opals",
                    "value": 1
                },
                {
                    "text": "+{% Equinox Bar Fill Rate",
                    "value": 15
                },
                {
                    "text": "}x Windwalker Extra Dust",
                    "value": 5
                },
                {
                    "text": "+{% Drop Rate",
                    "value": 10
                },
                {
                    "text": "}x Summoning Winner Bonuses",
                    "value": 1
                },
                {
                    "text": "}x Ninja Stealth",
                    "value": 30
                },
                {
                    "text": "}x Gaming Bit gain",
                    "value": 50
                },
                {
                    "text": "}x Arcane Cultist Extra Tachyons",
                    "value": 5
                },
                {
                    "text": "+{% something World 7ish",
                    "value": 5
                },
                {
                    "text": "$% cheaper Farming Upgrades",
                    "value": 20
                },
                {
                    "text": "}x Deathbringer Extra Bones",
                    "value": 5
                },
                {
                    "text": "}x Gaming Bit gain",
                    "value": 50
                },
                {
                    "text": "+{% something World 7ish",
                    "value": 5
                },
                {
                    "text": "}x Windwalker Extra Dust",
                    "value": 5
                },
                {
                    "text": "+{% Equinox Bar Fill Rate",
                    "value": 15
                },
                {
                    "text": "}x Gaming Bit gain",
                    "value": 50
                },
                {
                    "text": "}x Arcane Cultist Extra Tachyons",
                    "value": 5
                },
                {
                    "text": "}x Ninja Stealth",
                    "value": 30
                },
                {
                    "text": "$% cheaper Farming Upgrades",
                    "value": 20
                },
                {
                    "text": "+{% Drop Rate",
                    "value": 10
                },
                {
                    "text": "}x Deathbringer Extra Bones",
                    "value": 5
                }
            ],
            "bonuses": [
                {
                    "text": new GameText("}x_Ninja_Stealth"),
                    "perCycle": 9,
                    "curve": {
                        "curve": {
                            "kind": "add",
                            "per": 30,
                            "base": 0,
                            "every": 0,
                            "x1": 0,
                            "x2": 0,
                            "round": "",
                            "formula": ""
                        },
                        "counter": "award",
                        "offset": 0
                    }
                },
                {
                    "text": new GameText("}x_Deathbringer_Extra_Bones"),
                    "perCycle": 7,
                    "curve": {
                        "curve": {
                            "kind": "add",
                            "per": 5,
                            "base": 0,
                            "every": 0,
                            "x1": 0,
                            "x2": 0,
                            "round": "",
                            "formula": ""
                        },
                        "counter": "award",
                        "offset": 0
                    }
                },
                {
                    "text": new GameText("$%_cheaper_Farming_Upgrades"),
                    "perCycle": 7,
                    "curve": {
                        "curve": {
                            "kind": "add",
                            "per": 20,
                            "base": 0,
                            "every": 0,
                            "x1": 0,
                            "x2": 0,
                            "round": "",
                            "formula": ""
                        },
                        "counter": "award",
                        "offset": 0
                    }
                },
                {
                    "text": new GameText("+{_Opals"),
                    "perCycle": 2,
                    "curve": {
                        "curve": {
                            "kind": "add",
                            "per": 1,
                            "base": 0,
                            "every": 0,
                            "x1": 0,
                            "x2": 0,
                            "round": "",
                            "formula": ""
                        },
                        "counter": "award",
                        "offset": 0
                    }
                },
                {
                    "text": new GameText("}x_Windwalker_Extra_Dust"),
                    "perCycle": 7,
                    "curve": {
                        "curve": {
                            "kind": "add",
                            "per": 5,
                            "base": 0,
                            "every": 0,
                            "x1": 0,
                            "x2": 0,
                            "round": "",
                            "formula": ""
                        },
                        "counter": "award",
                        "offset": 0
                    }
                },
                {
                    "text": new GameText("+{%_Equinox_Bar_Fill_Rate"),
                    "perCycle": 4,
                    "curve": {
                        "curve": {
                            "kind": "add",
                            "per": 15,
                            "base": 0,
                            "every": 0,
                            "x1": 0,
                            "x2": 0,
                            "round": "",
                            "formula": ""
                        },
                        "counter": "award",
                        "offset": 0
                    }
                },
                {
                    "text": new GameText("}x_Arcane_Cultist_Extra_Tachyons"),
                    "perCycle": 3,
                    "curve": {
                        "curve": {
                            "kind": "add",
                            "per": 5,
                            "base": 0,
                            "every": 0,
                            "x1": 0,
                            "x2": 0,
                            "round": "",
                            "formula": ""
                        },
                        "counter": "award",
                        "offset": 0
                    }
                },
                {
                    "text": new GameText("}x_Gaming_Bit_gain"),
                    "perCycle": 4,
                    "curve": {
                        "curve": {
                            "kind": "add",
                            "per": 50,
                            "base": 0,
                            "every": 0,
                            "x1": 0,
                            "x2": 0,
                            "round": "",
                            "formula": ""
                        },
                        "counter": "award",
                        "offset": 0
                    }
                },
                {
                    "text": new GameText("}x_Summoning_Winner_Bonuses"),
                    "perCycle": 1,
                    "curve": {
                        "curve": {
                            "kind": "add",
                            "per": 1,
                            "base": 0,
                            "every": 0,
                            "x1": 0,
                            "x2": 0,
                            "round": "",
                            "formula": ""
                        },
                        "counter": "award",
                        "offset": 0
                    }
                },
                {
                    "text": new GameText("+{%_something_World_7ish"),
                    "perCycle": 1,
                    "curve": {
                        "curve": {
                            "kind": "add",
                            "per": 5,
                            "base": 0,
                            "every": 0,
                            "x1": 0,
                            "x2": 0,
                            "round": "",
                            "formula": ""
                        },
                        "counter": "award",
                        "offset": 0
                    }
                },
                {
                    "text": new GameText("+{%_something_World_7ish"),
                    "perCycle": 1,
                    "curve": {
                        "curve": {
                            "kind": "add",
                            "per": 5,
                            "base": 0,
                            "every": 0,
                            "x1": 0,
                            "x2": 0,
                            "round": "",
                            "formula": ""
                        },
                        "counter": "award",
                        "offset": 0
                    }
                },
                {
                    "text": new GameText("+{%_Drop_Rate"),
                    "perCycle": 2,
                    "curve": {
                        "curve": {
                            "kind": "add",
                            "per": 10,
                            "base": 0,
                            "every": 0,
                            "x1": 0,
                            "x2": 0,
                            "round": "",
                            "formula": ""
                        },
                        "counter": "award",
                        "offset": 0
                    }
                }
            ]
        })    
]
}
