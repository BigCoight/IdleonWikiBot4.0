import { WorshipTotemModel } from '../model/worshipTotemModel';

export class WorshipTotemBase { constructor(public index: number, public data: WorshipTotemModel) { } }



export const initWorshipRepo = () => {
    return [    
        new WorshipTotemBase(0, <WorshipTotemModel>{
            "index": 0,
            "mapIndex": 26,
            "x1": 3,
            "x2": 130,
            "monster": "goblinG",
            "x3": 0,
            "x4": 170,
            "x5": 570,
            "x6": 25,
            "x7": 60,
            "x8": 1
        }),
        new WorshipTotemBase(1, <WorshipTotemModel>{
            "index": 1,
            "mapIndex": 63,
            "x1": 5,
            "x2": 70,
            "monster": "moonman",
            "x3": 21,
            "x4": 42,
            "x5": 357,
            "x6": 40,
            "x7": 250,
            "x8": 10
        }),
        new WorshipTotemBase(2, <WorshipTotemModel>{
            "index": 2,
            "mapIndex": 30,
            "x1": 9,
            "x2": 40,
            "monster": "acorn",
            "x3": 38,
            "x4": 655,
            "x5": 200,
            "x6": 60,
            "x7": 1000,
            "x8": 30
        }),
        new WorshipTotemBase(3, <WorshipTotemModel>{
            "index": 3,
            "mapIndex": 107,
            "x1": 15,
            "x2": 190,
            "monster": "snowball",
            "x3": 56,
            "x4": 42,
            "x5": 357,
            "x6": 90,
            "x7": 3000,
            "x8": 40
        }),
        new WorshipTotemBase(4, <WorshipTotemModel>{
            "index": 4,
            "mapIndex": 155,
            "x1": 30,
            "x2": 300,
            "monster": "w4b2",
            "x3": 74,
            "x4": 2,
            "x5": 493,
            "x6": 120,
            "x7": 8000,
            "x8": 50
        }),
        new WorshipTotemBase(5, <WorshipTotemModel>{
            "index": 5,
            "mapIndex": 208,
            "x1": 55,
            "x2": 45,
            "monster": "w5b3",
            "x3": 91,
            "x4": 158,
            "x5": 362,
            "x6": 250,
            "x7": 20000,
            "x8": 60
        }),
        new WorshipTotemBase(6, <WorshipTotemModel>{
            "index": 6,
            "mapIndex": 259,
            "x1": 120,
            "x2": 65,
            "monster": "w6b4",
            "x3": 108,
            "x4": 53,
            "x5": 842,
            "x6": 500,
            "x7": 150000,
            "x8": 80
        }),
        new WorshipTotemBase(7, <WorshipTotemModel>{
            "index": 7,
            "mapIndex": 308,
            "x1": 250,
            "x2": 210,
            "monster": "w7a8",
            "x3": 126,
            "x4": 109,
            "x5": 508,
            "x6": 1000,
            "x7": 2500000,
            "x8": 100
        })    
]
}
