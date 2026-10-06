import { ObolRerollStepModel } from '../model/obolRerollStepModel';

export class ObolRerollStepBase { constructor(public index: number, public data: ObolRerollStepModel) { } }



export const initObolRerollStepFacts = () => {
    return [    
        new ObolRerollStepBase(0, <ObolRerollStepModel>{
            "order": 0,
            "stat": "Weapon_Power",
            "oddsLow": 0,
            "oddsHigh": 10,
            "skips": [
                "CIRCLE_OBOL",
                "SQUARE_OBOL"
            ],
            "needs": "",
            "low": -1,
            "high": "1"
        }),
        new ObolRerollStepBase(1, <ObolRerollStepModel>{
            "order": 1,
            "stat": "STR",
            "oddsLow": 0,
            "oddsHigh": 4,
            "skips": [],
            "needs": "",
            "low": -1,
            "high": "1+ID"
        }),
        new ObolRerollStepBase(2, <ObolRerollStepModel>{
            "order": 2,
            "stat": "AGI",
            "oddsLow": 0,
            "oddsHigh": 3,
            "skips": [],
            "needs": "",
            "low": -1,
            "high": "1+ID"
        }),
        new ObolRerollStepBase(3, <ObolRerollStepModel>{
            "order": 3,
            "stat": "WIS",
            "oddsLow": 0,
            "oddsHigh": 2,
            "skips": [],
            "needs": "",
            "low": -1,
            "high": "1+ID"
        }),
        new ObolRerollStepBase(4, <ObolRerollStepModel>{
            "order": 4,
            "stat": "LUK",
            "oddsLow": 0,
            "oddsHigh": 2,
            "skips": [],
            "needs": "",
            "low": -1,
            "high": "1+ID"
        }),
        new ObolRerollStepBase(5, <ObolRerollStepModel>{
            "order": 5,
            "stat": "UQ2val",
            "oddsLow": 1,
            "oddsHigh": 2,
            "skips": [],
            "needs": "UQ2txt",
            "low": -1,
            "high": "1"
        }),
        new ObolRerollStepBase(6, <ObolRerollStepModel>{
            "order": 6,
            "stat": "UQ1val",
            "oddsLow": undefined,
            "oddsHigh": undefined,
            "skips": [],
            "needs": "UQ1txt",
            "low": -1,
            "high": "1"
        })    
]
}
