import { LevelCurveModel } from '../model/levelCurveModel';
import { MsaBonusModel } from '../model/msaBonusModel';

export class MsaBonusBase { constructor(public index: number, public data: MsaBonusModel) { } }



export const initMsaBonusFacts = () => {
    return [    
        new MsaBonusBase(0, <MsaBonusModel>{
            "bonusCurve": {
                "kind": "formula",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": "floor(L / 10)"
            },
            "index": 0,
            "gate": "superbit",
            "gateIndex": 7,
            "perTenWaves": 1,
            "wavesBefore": 0,
            "text": "",
            "stated": undefined
        }),
        new MsaBonusBase(1, <MsaBonusModel>{
            "bonusCurve": {
                "kind": "formula",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": "13 * floor(L / 10)"
            },
            "index": 1,
            "gate": "superbit",
            "gateIndex": 13,
            "perTenWaves": 13,
            "wavesBefore": 0,
            "text": "MSA now gives +{% bonus Meal Cooking speed",
            "stated": 10
        }),
        new MsaBonusBase(2, <MsaBonusModel>{
            "bonusCurve": {
                "kind": "formula",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": "floor(L / 10)"
            },
            "index": 2,
            "gate": "superbit",
            "gateIndex": 3,
            "perTenWaves": 1,
            "wavesBefore": 0,
            "text": "MSA now gives +{% bonus Sailing Speed",
            "stated": undefined
        }),
        new MsaBonusBase(3, <MsaBonusModel>{
            "bonusCurve": {
                "kind": "formula",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": "50 * floor(L / 10)"
            },
            "index": 3,
            "gate": "superbit",
            "gateIndex": 20,
            "perTenWaves": 50,
            "wavesBefore": 0,
            "text": "MSA now gives +{% Bits for Gaming",
            "stated": undefined
        }),
        new MsaBonusBase(4, <MsaBonusModel>{
            "bonusCurve": {
                "kind": "formula",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": "1.12 * floor(L / 10)"
            },
            "index": 4,
            "gate": "superbit",
            "gateIndex": 11,
            "perTenWaves": 1.12,
            "wavesBefore": 0,
            "text": "MSA now gives +{% bonus Class EXP",
            "stated": 1
        }),
        new MsaBonusBase(5, <MsaBonusModel>{
            "bonusCurve": {
                "kind": "formula",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": "floor(L / 10)"
            },
            "index": 5,
            "gate": "superbit",
            "gateIndex": 16,
            "perTenWaves": 1,
            "wavesBefore": 0,
            "text": "MSA now gives +{% bonus Skill Exp",
            "stated": undefined
        }),
        new MsaBonusBase(6, <MsaBonusModel>{
            "bonusCurve": {
                "kind": "formula",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": "1.75 * floor(L / 10)"
            },
            "index": 6,
            "gate": "emporium",
            "gateIndex": 12,
            "perTenWaves": 1.75,
            "wavesBefore": 0,
            "text": "",
            "stated": undefined
        }),
        new MsaBonusBase(7, <MsaBonusModel>{
            "bonusCurve": {
                "kind": "formula",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": "2 * floor(L / 10)"
            },
            "index": 7,
            "gate": "emporium",
            "gateIndex": 13,
            "perTenWaves": 2,
            "wavesBefore": 0,
            "text": "",
            "stated": undefined
        }),
        new MsaBonusBase(8, <MsaBonusModel>{
            "bonusCurve": {
                "kind": "formula",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": "1.5 * floor(L / 10)"
            },
            "index": 8,
            "gate": "emporium",
            "gateIndex": 14,
            "perTenWaves": 1.5,
            "wavesBefore": 0,
            "text": "",
            "stated": undefined
        }),
        new MsaBonusBase(9, <MsaBonusModel>{
            "bonusCurve": {
                "kind": "formula",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": "2.5 * max(0, floor((L - 300) / 10))"
            },
            "index": 9,
            "gate": "superbit",
            "gateIndex": 27,
            "perTenWaves": 2.5,
            "wavesBefore": 300,
            "text": "MSA now gives +{% Spelunking POW",
            "stated": undefined
        }),
        new MsaBonusBase(10, <MsaBonusModel>{
            "bonusCurve": {
                "kind": "formula",
                "per": 0,
                "base": 0,
                "every": 0,
                "x1": 0,
                "x2": 0,
                "round": "",
                "formula": "0.3 * max(0, floor((L - 300) / 10))"
            },
            "index": 10,
            "gate": "superbit",
            "gateIndex": 44,
            "perTenWaves": 0.3,
            "wavesBefore": 300,
            "text": "MSA now gives +{% Research EXP",
            "stated": undefined
        })    
]
}
