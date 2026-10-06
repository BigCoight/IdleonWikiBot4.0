import { MsaBonusModel } from '../model/msaBonusModel';

export class MsaBonusBase { constructor(public index: number, public data: MsaBonusModel) { } }



export const initMsaBonusFacts = () => {
    return [    
        new MsaBonusBase(0, <MsaBonusModel>{
            "index": 0,
            "gate": "superbit",
            "gateIndex": 7,
            "perTenWaves": 1,
            "wavesBefore": 0
        }),
        new MsaBonusBase(1, <MsaBonusModel>{
            "index": 1,
            "gate": "superbit",
            "gateIndex": 13,
            "perTenWaves": 13,
            "wavesBefore": 0
        }),
        new MsaBonusBase(2, <MsaBonusModel>{
            "index": 2,
            "gate": "superbit",
            "gateIndex": 3,
            "perTenWaves": 1,
            "wavesBefore": 0
        }),
        new MsaBonusBase(3, <MsaBonusModel>{
            "index": 3,
            "gate": "superbit",
            "gateIndex": 20,
            "perTenWaves": 50,
            "wavesBefore": 0
        }),
        new MsaBonusBase(4, <MsaBonusModel>{
            "index": 4,
            "gate": "superbit",
            "gateIndex": 11,
            "perTenWaves": 1.12,
            "wavesBefore": 0
        }),
        new MsaBonusBase(5, <MsaBonusModel>{
            "index": 5,
            "gate": "superbit",
            "gateIndex": 16,
            "perTenWaves": 1,
            "wavesBefore": 0
        }),
        new MsaBonusBase(6, <MsaBonusModel>{
            "index": 6,
            "gate": "emporium",
            "gateIndex": 12,
            "perTenWaves": 1.75,
            "wavesBefore": 0
        }),
        new MsaBonusBase(7, <MsaBonusModel>{
            "index": 7,
            "gate": "emporium",
            "gateIndex": 13,
            "perTenWaves": 2,
            "wavesBefore": 0
        }),
        new MsaBonusBase(8, <MsaBonusModel>{
            "index": 8,
            "gate": "emporium",
            "gateIndex": 14,
            "perTenWaves": 1.5,
            "wavesBefore": 0
        }),
        new MsaBonusBase(9, <MsaBonusModel>{
            "index": 9,
            "gate": "superbit",
            "gateIndex": 27,
            "perTenWaves": 2.5,
            "wavesBefore": 300
        }),
        new MsaBonusBase(10, <MsaBonusModel>{
            "index": 10,
            "gate": "superbit",
            "gateIndex": 44,
            "perTenWaves": 0.3,
            "wavesBefore": 300
        })    
]
}
