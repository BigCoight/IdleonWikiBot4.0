import { AutoElixirWhenEnum } from '../enum/autoElixirWhenEnum';
import { AutoFlagSourceEnum } from '../enum/autoFlagSourceEnum';
import { GameText } from '../model/gameText';
import { SpelunkingAutoElixirModel } from '../model/spelunkingAutoElixirModel';
import { SpelunkingRulesRowModel } from '../model/spelunkingRulesRowModel';

export class SpelunkingRulesRowBase { constructor(public index: number, public data: SpelunkingRulesRowModel) { } }



export const initSpelunkingRules = () => {
    return [    
        new SpelunkingRulesRowBase(0, <SpelunkingRulesRowModel>{
            "characterSlots": [
                3,
                4,
                5,
                6,
                7,
                8,
                9,
                10,
                10,
                10,
                11,
                11,
                12,
                12,
                12
            ],
            "runBonusTexts": [
                new GameText("$%_Stamina_Returned"),
                new GameText("NA"),
                new GameText("Stamina_Shield_Active"),
                new GameText("$%_Bonus_Amber"),
                new GameText("$x_Total_POW"),
                new GameText("$_Booms_Left"),
                new GameText("$%_Chance_for_2x_Amber"),
                new GameText("Shadower_Mach_$"),
                new GameText("NA"),
                new GameText("5x_Grand_Discoveries"),
                new GameText("$"),
                new GameText("NA"),
                new GameText("$x_Extra_Amber")
            ],
            "shopUpgrade": "Auto Button",
            "gemPurchase": "SUPER AUTO MODE",
            "maxTier": 4,
            "tutorialSteps": 15,
            "fullClearOption": 538,
            "updateMs": 10,
            "stepBase": 1,
            "extraStepEvery": 4,
            "actsBelow": -35,
            "afterElixir": -15,
            "afterHole": 130,
            "spotTries": 25,
            "gridCells": 144,
            "reachList": 10,
            "costList": 12,
            "elixirs": [
                {
                    "elixir": 1,
                    "when": AutoElixirWhenEnum.INACTIVE,
                    "source": undefined,
                    "notWhile": undefined,
                    "fraction": undefined,
                    "chance": undefined,
                    "cells": undefined,
                    "decayBase": undefined,
                    "decayPercent": undefined
                },
                {
                    "elixir": 2,
                    "when": AutoElixirWhenEnum.FLAG,
                    "source": AutoFlagSourceEnum.NEW_DEPTH,
                    "notWhile": undefined,
                    "fraction": undefined,
                    "chance": undefined,
                    "cells": undefined,
                    "decayBase": undefined,
                    "decayPercent": undefined
                },
                {
                    "elixir": 3,
                    "when": AutoElixirWhenEnum.INACTIVE,
                    "source": undefined,
                    "notWhile": undefined,
                    "fraction": undefined,
                    "chance": undefined,
                    "cells": undefined,
                    "decayBase": undefined,
                    "decayPercent": undefined
                },
                {
                    "elixir": 4,
                    "when": AutoElixirWhenEnum.STAMINA,
                    "source": undefined,
                    "notWhile": undefined,
                    "fraction": 0.6,
                    "chance": undefined,
                    "cells": undefined,
                    "decayBase": undefined,
                    "decayPercent": undefined
                },
                {
                    "elixir": 5,
                    "when": AutoElixirWhenEnum.DECAYED,
                    "source": AutoFlagSourceEnum.FAILED_POW,
                    "notWhile": undefined,
                    "fraction": undefined,
                    "chance": undefined,
                    "cells": undefined,
                    "decayBase": 5,
                    "decayPercent": 20
                },
                {
                    "elixir": 6,
                    "when": AutoElixirWhenEnum.FLAG,
                    "source": AutoFlagSourceEnum.NEW_DEPTH_CHANCE,
                    "notWhile": undefined,
                    "fraction": undefined,
                    "chance": 0.007,
                    "cells": 144,
                    "decayBase": undefined,
                    "decayPercent": undefined
                },
                {
                    "elixir": 7,
                    "when": AutoElixirWhenEnum.ALWAYS,
                    "source": undefined,
                    "notWhile": undefined,
                    "fraction": undefined,
                    "chance": undefined,
                    "cells": undefined,
                    "decayBase": undefined,
                    "decayPercent": undefined
                },
                {
                    "elixir": 8,
                    "when": AutoElixirWhenEnum.ALWAYS,
                    "source": undefined,
                    "notWhile": undefined,
                    "fraction": undefined,
                    "chance": undefined,
                    "cells": undefined,
                    "decayBase": undefined,
                    "decayPercent": undefined
                },
                {
                    "elixir": 9,
                    "when": AutoElixirWhenEnum.FLAG,
                    "source": AutoFlagSourceEnum.NEW_DEPTH,
                    "notWhile": 6,
                    "fraction": undefined,
                    "chance": undefined,
                    "cells": undefined,
                    "decayBase": undefined,
                    "decayPercent": undefined
                }
            ]
        })    
]
}
