import { JellyPlotModel } from '../model/jellyPlotModel';

export class JellyPlotBase { constructor(public index: number, public data: JellyPlotModel) { } }



export const initJellyPlotRepo = () => {
    return [    
        new JellyPlotBase(0, <JellyPlotModel>{
            "number": 1,
            "firstSlot": 0,
            "across": 5,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(1, <JellyPlotModel>{
            "number": 2,
            "firstSlot": 5,
            "across": 4,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(2, <JellyPlotModel>{
            "number": 3,
            "firstSlot": 9,
            "across": 4,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(3, <JellyPlotModel>{
            "number": 4,
            "firstSlot": 13,
            "across": 3,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(4, <JellyPlotModel>{
            "number": 5,
            "firstSlot": 16,
            "across": 2,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(5, <JellyPlotModel>{
            "number": 6,
            "firstSlot": 18,
            "across": 5,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(6, <JellyPlotModel>{
            "number": 7,
            "firstSlot": 23,
            "across": 4,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(7, <JellyPlotModel>{
            "number": 8,
            "firstSlot": 27,
            "across": 4,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(8, <JellyPlotModel>{
            "number": 9,
            "firstSlot": 31,
            "across": 3,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(9, <JellyPlotModel>{
            "number": 10,
            "firstSlot": 34,
            "across": 2,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(10, <JellyPlotModel>{
            "number": 11,
            "firstSlot": 36,
            "across": 5,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(11, <JellyPlotModel>{
            "number": 12,
            "firstSlot": 41,
            "across": 4,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(12, <JellyPlotModel>{
            "number": 13,
            "firstSlot": 45,
            "across": 4,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(13, <JellyPlotModel>{
            "number": 14,
            "firstSlot": 49,
            "across": 3,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(14, <JellyPlotModel>{
            "number": 15,
            "firstSlot": 52,
            "across": 2,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(15, <JellyPlotModel>{
            "number": 16,
            "firstSlot": 54,
            "across": 7,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(16, <JellyPlotModel>{
            "number": 17,
            "firstSlot": 65,
            "across": 2,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(17, <JellyPlotModel>{
            "number": 18,
            "firstSlot": 67,
            "across": 1,
            "down": 4,
            "width": 18
        }),
        new JellyPlotBase(18, <JellyPlotModel>{
            "number": 19,
            "firstSlot": 68,
            "across": 4,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(19, <JellyPlotModel>{
            "number": 20,
            "firstSlot": 72,
            "across": 3,
            "down": 2,
            "width": 18
        }),
        new JellyPlotBase(20, <JellyPlotModel>{
            "number": 21,
            "firstSlot": 83,
            "across": 2,
            "down": 2,
            "width": 18
        }),
        new JellyPlotBase(21, <JellyPlotModel>{
            "number": 22,
            "firstSlot": 86,
            "across": 2,
            "down": 2,
            "width": 18
        }),
        new JellyPlotBase(22, <JellyPlotModel>{
            "number": 23,
            "firstSlot": 88,
            "across": 2,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(23, <JellyPlotModel>{
            "number": 24,
            "firstSlot": 106,
            "across": 2,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(24, <JellyPlotModel>{
            "number": 25,
            "firstSlot": 108,
            "across": 7,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(25, <JellyPlotModel>{
            "number": 26,
            "firstSlot": 119,
            "across": 2,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(26, <JellyPlotModel>{
            "number": 27,
            "firstSlot": 122,
            "across": 4,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(27, <JellyPlotModel>{
            "number": 28,
            "firstSlot": 126,
            "across": 5,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(28, <JellyPlotModel>{
            "number": 29,
            "firstSlot": 131,
            "across": 5,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(29, <JellyPlotModel>{
            "number": 30,
            "firstSlot": 136,
            "across": 4,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(30, <JellyPlotModel>{
            "number": 31,
            "firstSlot": 140,
            "across": 1,
            "down": 3,
            "width": 18
        }),
        new JellyPlotBase(31, <JellyPlotModel>{
            "number": 32,
            "firstSlot": 141,
            "across": 1,
            "down": 3,
            "width": 18
        }),
        new JellyPlotBase(32, <JellyPlotModel>{
            "number": 33,
            "firstSlot": 142,
            "across": 1,
            "down": 3,
            "width": 18
        }),
        new JellyPlotBase(33, <JellyPlotModel>{
            "number": 34,
            "firstSlot": 143,
            "across": 1,
            "down": 3,
            "width": 18
        }),
        new JellyPlotBase(34, <JellyPlotModel>{
            "number": 35,
            "firstSlot": 144,
            "across": 5,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(35, <JellyPlotModel>{
            "number": 36,
            "firstSlot": 149,
            "across": 5,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(36, <JellyPlotModel>{
            "number": 37,
            "firstSlot": 154,
            "across": 4,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(37, <JellyPlotModel>{
            "number": 38,
            "firstSlot": 162,
            "across": 5,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(38, <JellyPlotModel>{
            "number": 39,
            "firstSlot": 167,
            "across": 5,
            "down": 1,
            "width": 18
        }),
        new JellyPlotBase(39, <JellyPlotModel>{
            "number": 40,
            "firstSlot": 172,
            "across": 4,
            "down": 1,
            "width": 18
        })    
]
}
