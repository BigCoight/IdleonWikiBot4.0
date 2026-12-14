import { ObservationColourModel } from '../model/observationColourModel';

export class ObservationColourBase { constructor(public index: number, public data: ObservationColourModel) { } }



export const initObservationColourRepo = () => {
    return [    
        new ObservationColourBase(0, <ObservationColourModel>{
            "level": 0,
            "red": 149,
            "green": 148,
            "blue": 148,
            "settled": false
        }),
        new ObservationColourBase(1, <ObservationColourModel>{
            "level": 1,
            "red": 152,
            "green": 116,
            "blue": 99,
            "settled": false
        }),
        new ObservationColourBase(2, <ObservationColourModel>{
            "level": 2,
            "red": 116,
            "green": 187,
            "blue": 207,
            "settled": false
        }),
        new ObservationColourBase(3, <ObservationColourModel>{
            "level": 3,
            "red": 204,
            "green": 167,
            "blue": 93,
            "settled": false
        }),
        new ObservationColourBase(4, <ObservationColourModel>{
            "level": 4,
            "red": 77,
            "green": 115,
            "blue": 239,
            "settled": false
        }),
        new ObservationColourBase(5, <ObservationColourModel>{
            "level": 5,
            "red": 202,
            "green": 47,
            "blue": 225,
            "settled": false
        }),
        new ObservationColourBase(6, <ObservationColourModel>{
            "level": 6,
            "red": 225,
            "green": 47,
            "blue": 47,
            "settled": false
        }),
        new ObservationColourBase(7, <ObservationColourModel>{
            "level": 7,
            "red": 44,
            "green": 151,
            "blue": 69,
            "settled": false
        }),
        new ObservationColourBase(8, <ObservationColourModel>{
            "level": 8,
            "red": 255,
            "green": 138,
            "blue": 195,
            "settled": false
        }),
        new ObservationColourBase(9, <ObservationColourModel>{
            "level": 9,
            "red": 255,
            "green": 137,
            "blue": 46,
            "settled": false
        }),
        new ObservationColourBase(10, <ObservationColourModel>{
            "level": 10,
            "red": 118,
            "green": 104,
            "blue": 121,
            "settled": false
        }),
        new ObservationColourBase(11, <ObservationColourModel>{
            "level": 11,
            "red": 110,
            "green": 96,
            "blue": 113,
            "settled": false
        }),
        new ObservationColourBase(12, <ObservationColourModel>{
            "level": 12,
            "red": 102,
            "green": 88,
            "blue": 105,
            "settled": false
        }),
        new ObservationColourBase(13, <ObservationColourModel>{
            "level": 13,
            "red": 94,
            "green": 80,
            "blue": 97,
            "settled": false
        }),
        new ObservationColourBase(14, <ObservationColourModel>{
            "level": 14,
            "red": 86,
            "green": 72,
            "blue": 89,
            "settled": false
        }),
        new ObservationColourBase(15, <ObservationColourModel>{
            "level": 15,
            "red": 78,
            "green": 64,
            "blue": 81,
            "settled": false
        }),
        new ObservationColourBase(16, <ObservationColourModel>{
            "level": 16,
            "red": 70,
            "green": 56,
            "blue": 73,
            "settled": false
        }),
        new ObservationColourBase(17, <ObservationColourModel>{
            "level": 17,
            "red": 62,
            "green": 48,
            "blue": 65,
            "settled": false
        }),
        new ObservationColourBase(18, <ObservationColourModel>{
            "level": 18,
            "red": 54,
            "green": 40,
            "blue": 57,
            "settled": false
        }),
        new ObservationColourBase(19, <ObservationColourModel>{
            "level": 19,
            "red": 46,
            "green": 32,
            "blue": 49,
            "settled": false
        }),
        new ObservationColourBase(20, <ObservationColourModel>{
            "level": 20,
            "red": 38,
            "green": 24,
            "blue": 41,
            "settled": false
        }),
        new ObservationColourBase(21, <ObservationColourModel>{
            "level": 21,
            "red": 30,
            "green": 16,
            "blue": 33,
            "settled": false
        }),
        new ObservationColourBase(22, <ObservationColourModel>{
            "level": 22,
            "red": 22,
            "green": 8,
            "blue": 25,
            "settled": false
        }),
        new ObservationColourBase(23, <ObservationColourModel>{
            "level": 23,
            "red": 14,
            "green": 0,
            "blue": 17,
            "settled": false
        }),
        new ObservationColourBase(24, <ObservationColourModel>{
            "level": 24,
            "red": 6,
            "green": 0,
            "blue": 9,
            "settled": false
        }),
        new ObservationColourBase(25, <ObservationColourModel>{
            "level": 25,
            "red": 0,
            "green": 0,
            "blue": 1,
            "settled": false
        }),
        new ObservationColourBase(26, <ObservationColourModel>{
            "level": 26,
            "red": 0,
            "green": 0,
            "blue": 0,
            "settled": true
        })    
]
}
