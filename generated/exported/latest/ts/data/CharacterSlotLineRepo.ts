import { SlotLineEnum } from '../enum/slotLineEnum';
import { CharacterSlotLineModel } from '../model/characterSlotLineModel';
import { SlotLevelModel } from '../model/slotLevelModel';

export class CharacterSlotLineBase { constructor(public index: number, public data: CharacterSlotLineModel) { } }



export const initCharacterSlotLineRepo = () => {
    return [    
        new CharacterSlotLineBase(0, <CharacterSlotLineModel>{
            "key": SlotLineEnum.TOTAL,
            "levels": [
                {
                    "value": 0
                },
                {
                    "value": 8
                },
                {
                    "value": 30
                },
                {
                    "value": 70
                },
                {
                    "value": 150
                },
                {
                    "value": 300
                },
                {
                    "value": 500
                },
                {
                    "value": 750
                },
                {
                    "value": 1100
                },
                {
                    "value": 1500
                },
                {
                    "value": 5000
                },
                {
                    "value": undefined
                },
                {
                    "value": undefined
                },
                {
                    "value": undefined
                },
                {
                    "value": undefined
                },
                {
                    "value": undefined
                },
                {
                    "value": undefined
                },
                {
                    "value": undefined
                },
                {
                    "value": undefined
                },
                {
                    "value": undefined
                },
                {
                    "value": undefined
                },
                {
                    "value": undefined
                },
                {
                    "value": undefined
                },
                {
                    "value": 6000
                },
                {
                    "value": 7000
                },
                {
                    "value": 8000
                },
                {
                    "value": 9000
                },
                {
                    "value": 10000
                },
                {
                    "value": 12500
                },
                {
                    "value": 15000
                },
                {
                    "value": 25000
                },
                {
                    "value": 50000
                },
                {
                    "value": 75000
                },
                {
                    "value": 100000
                },
                {
                    "value": 150000
                },
                {
                    "value": 200000
                },
                {
                    "value": 500000
                },
                {
                    "value": 1000000
                }
            ]
        }),
        new CharacterSlotLineBase(1, <CharacterSlotLineModel>{
            "key": SlotLineEnum.AVERAGE,
            "levels": [
                {
                    "value": undefined
                },
                {
                    "value": 8
                },
                {
                    "value": 15
                },
                {
                    "value": 24
                },
                {
                    "value": 38
                },
                {
                    "value": 60
                },
                {
                    "value": 84
                },
                {
                    "value": 108
                },
                {
                    "value": 138
                },
                {
                    "value": 167
                },
                {
                    "value": 500
                },
                {
                    "value": undefined
                },
                {
                    "value": undefined
                },
                {
                    "value": undefined
                },
                {
                    "value": undefined
                },
                {
                    "value": undefined
                },
                {
                    "value": undefined
                },
                {
                    "value": undefined
                },
                {
                    "value": undefined
                },
                {
                    "value": undefined
                },
                {
                    "value": undefined
                },
                {
                    "value": undefined
                },
                {
                    "value": undefined
                },
                {
                    "value": 261
                },
                {
                    "value": 292
                },
                {
                    "value": 320
                },
                {
                    "value": 347
                },
                {
                    "value": 371
                },
                {
                    "value": 447
                },
                {
                    "value": 518
                },
                {
                    "value": 834
                },
                {
                    "value": 1613
                },
                {
                    "value": 2344
                },
                {
                    "value": 3031
                },
                {
                    "value": 4412
                },
                {
                    "value": 5715
                },
                {
                    "value": 13889
                },
                {
                    "value": 27028
                }
            ]
        })    
]
}
