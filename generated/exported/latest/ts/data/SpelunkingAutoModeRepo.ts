import { AutoElixirWhenEnum } from '../enum/autoElixirWhenEnum';
import { AutoFlagSourceEnum } from '../enum/autoFlagSourceEnum';
import { SpelunkingAutoElixirModel } from '../model/spelunkingAutoElixirModel';
import { SpelunkingAutoModeModel } from '../model/spelunkingAutoModeModel';

export class SpelunkingAutoModeBase { constructor(public index: number, public data: SpelunkingAutoModeModel) { } }



export const initSpelunkingAutoModeRepo = () => {
    return [    
        new SpelunkingAutoModeBase(0, <SpelunkingAutoModeModel>{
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
