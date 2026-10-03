import { LabBoardSpotModel } from '../model/labBoardSpotModel';

export class LabBoardSpotBase { constructor(public index: number, public data: LabBoardSpotModel) { } }



export const initLabBoardSpotRepo = () => {
    return [    
        new LabBoardSpotBase(0, <LabBoardSpotModel>{
            "kind": "node",
            "number": 0,
            "name": "Animal Farm",
            "x": 91,
            "y": 295,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(1, <LabBoardSpotModel>{
            "kind": "node",
            "number": 1,
            "name": "Wired In",
            "x": 250,
            "y": 252,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(2, <LabBoardSpotModel>{
            "kind": "node",
            "number": 2,
            "name": "Gilded Cyclical Tubing",
            "x": 356,
            "y": 89,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(3, <LabBoardSpotModel>{
            "kind": "node",
            "number": 3,
            "name": "No Bubble Left Behind",
            "x": 450,
            "y": 162,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(4, <LabBoardSpotModel>{
            "kind": "node",
            "number": 4,
            "name": "Killer's Brightside",
            "x": 538,
            "y": 304,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(5, <LabBoardSpotModel>{
            "kind": "node",
            "number": 5,
            "name": "Shrine World Tour",
            "x": 651,
            "y": 142,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(6, <LabBoardSpotModel>{
            "kind": "node",
            "number": 6,
            "name": "Viaduct of the Gods",
            "x": 753,
            "y": 55,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(7, <LabBoardSpotModel>{
            "kind": "node",
            "number": 7,
            "name": "Certified Stamp Book",
            "x": 824,
            "y": 319,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(8, <LabBoardSpotModel>{
            "kind": "node",
            "number": 8,
            "name": "Spelunker Obol",
            "x": 945,
            "y": 268,
            "range": 80,
            "fixed": true
        }),
        new LabBoardSpotBase(9, <LabBoardSpotModel>{
            "kind": "node",
            "number": 9,
            "name": "Fungi Finger Pocketer",
            "x": 990,
            "y": 90,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(10, <LabBoardSpotModel>{
            "kind": "node",
            "number": 10,
            "name": "My 1st Chemistry Set",
            "x": 1177,
            "y": 105,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(11, <LabBoardSpotModel>{
            "kind": "node",
            "number": 11,
            "name": "Unadulterated Banking Fury",
            "x": 1300,
            "y": 322,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(12, <LabBoardSpotModel>{
            "kind": "node",
            "number": 12,
            "name": "Sigils of Olden Alchemy",
            "x": 400,
            "y": 332,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(13, <LabBoardSpotModel>{
            "kind": "node",
            "number": 13,
            "name": "Viral Connection",
            "x": 1430,
            "y": 207,
            "range": 80,
            "fixed": true
        }),
        new LabBoardSpotBase(14, <LabBoardSpotModel>{
            "kind": "node",
            "number": 14,
            "name": "Artifact Attraction",
            "x": 1530,
            "y": 47,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(15, <LabBoardSpotModel>{
            "kind": "node",
            "number": 15,
            "name": "Slab Sovereignty",
            "x": 1630,
            "y": 307,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(16, <LabBoardSpotModel>{
            "kind": "node",
            "number": 16,
            "name": "Spiritual Growth",
            "x": 1790,
            "y": 192,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(17, <LabBoardSpotModel>{
            "kind": "node",
            "number": 17,
            "name": "Depot Studies PhD",
            "x": 1950,
            "y": 137,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(18, <LabBoardSpotModel>{
            "kind": "jewel",
            "number": 0,
            "name": "Amethyst Rhinestone",
            "x": 76,
            "y": 76,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(19, <LabBoardSpotModel>{
            "kind": "jewel",
            "number": 1,
            "name": "Purple Navette",
            "x": 164,
            "y": 354,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(20, <LabBoardSpotModel>{
            "kind": "jewel",
            "number": 2,
            "name": "Purple Rhombol",
            "x": 163,
            "y": 160,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(21, <LabBoardSpotModel>{
            "kind": "jewel",
            "number": 3,
            "name": "Sapphire Rhinestone",
            "x": 246,
            "y": 52,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(22, <LabBoardSpotModel>{
            "kind": "jewel",
            "number": 4,
            "name": "Sapphire Navette",
            "x": 277,
            "y": 336,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(23, <LabBoardSpotModel>{
            "kind": "jewel",
            "number": 5,
            "name": "Sapphire Rhombol",
            "x": 470,
            "y": 236,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(24, <LabBoardSpotModel>{
            "kind": "jewel",
            "number": 6,
            "name": "Sapphire Pyramite",
            "x": 490,
            "y": 54,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(25, <LabBoardSpotModel>{
            "kind": "jewel",
            "number": 7,
            "name": "Pyrite Rhinestone",
            "x": 552,
            "y": 105,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(26, <LabBoardSpotModel>{
            "kind": "jewel",
            "number": 8,
            "name": "Pyrite Navette",
            "x": 646,
            "y": 349,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(27, <LabBoardSpotModel>{
            "kind": "jewel",
            "number": 9,
            "name": "Pyrite Rhombol",
            "x": 680,
            "y": 261,
            "range": 80,
            "fixed": true
        }),
        new LabBoardSpotBase(28, <LabBoardSpotModel>{
            "kind": "jewel",
            "number": 10,
            "name": "Pyrite Pyramite",
            "x": 847,
            "y": 47,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(29, <LabBoardSpotModel>{
            "kind": "jewel",
            "number": 11,
            "name": "Emerald Rhinestone",
            "x": 998,
            "y": 346,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(30, <LabBoardSpotModel>{
            "kind": "jewel",
            "number": 12,
            "name": "Emerald Navette",
            "x": 1079,
            "y": 175,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(31, <LabBoardSpotModel>{
            "kind": "jewel",
            "number": 13,
            "name": "Emerald Rhombol",
            "x": 1085,
            "y": 63,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(32, <LabBoardSpotModel>{
            "kind": "jewel",
            "number": 14,
            "name": "Emerald Pyramite",
            "x": 1167,
            "y": 332,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(33, <LabBoardSpotModel>{
            "kind": "jewel",
            "number": 15,
            "name": "Emerald Ulthurite",
            "x": 1300,
            "y": 150,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(34, <LabBoardSpotModel>{
            "kind": "jewel",
            "number": 16,
            "name": "Black Diamond Rhinestone",
            "x": 1365,
            "y": 42,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(35, <LabBoardSpotModel>{
            "kind": "jewel",
            "number": 17,
            "name": "Black Diamond Ulthurite",
            "x": 1389,
            "y": 350,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(36, <LabBoardSpotModel>{
            "kind": "jewel",
            "number": 18,
            "name": "Pure Opal Rhinestone",
            "x": 1619,
            "y": 145,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(37, <LabBoardSpotModel>{
            "kind": "jewel",
            "number": 19,
            "name": "Pure Opal Navette",
            "x": 1846,
            "y": 352,
            "range": 80,
            "fixed": true
        }),
        new LabBoardSpotBase(38, <LabBoardSpotModel>{
            "kind": "jewel",
            "number": 20,
            "name": "Pure Opal Rhombol",
            "x": 2040,
            "y": 38,
            "range": 80,
            "fixed": false
        }),
        new LabBoardSpotBase(39, <LabBoardSpotModel>{
            "kind": "jewel",
            "number": 21,
            "name": "Deadly Wrath Jewel",
            "x": 1815,
            "y": 38,
            "range": 100,
            "fixed": true
        }),
        new LabBoardSpotBase(40, <LabBoardSpotModel>{
            "kind": "jewel",
            "number": 22,
            "name": "North Winds Jewel",
            "x": 1728,
            "y": 363,
            "range": 100,
            "fixed": true
        }),
        new LabBoardSpotBase(41, <LabBoardSpotModel>{
            "kind": "jewel",
            "number": 23,
            "name": "Eternal Energy Jewel",
            "x": 2042,
            "y": 352,
            "range": 100,
            "fixed": true
        })    
]
}
