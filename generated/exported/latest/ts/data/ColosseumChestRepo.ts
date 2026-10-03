import { ColosseumChestModel } from '../model/colosseumChestModel';

export class ColosseumChestBase { constructor(public index: number, public data: ColosseumChestModel) { } }



export const initColosseumChestRepo = () => {
    return [    
        new ColosseumChestBase(0, <ColosseumChestModel>{
            "colosseum": "Dewdrop",
            "chest": "ChestA",
            "order": 0,
            "score": 0
        }),
        new ColosseumChestBase(1, <ColosseumChestModel>{
            "colosseum": "Dewdrop",
            "chest": "ChestA",
            "order": 1,
            "score": 10000
        }),
        new ColosseumChestBase(2, <ColosseumChestModel>{
            "colosseum": "Dewdrop",
            "chest": "ChestA",
            "order": 2,
            "score": 320000
        }),
        new ColosseumChestBase(3, <ColosseumChestModel>{
            "colosseum": "Dewdrop",
            "chest": "ChestB",
            "order": 0,
            "score": 10000
        }),
        new ColosseumChestBase(4, <ColosseumChestModel>{
            "colosseum": "Dewdrop",
            "chest": "ChestB",
            "order": 1,
            "score": 160000
        }),
        new ColosseumChestBase(5, <ColosseumChestModel>{
            "colosseum": "Dewdrop",
            "chest": "ChestC",
            "order": 0,
            "score": 50000
        }),
        new ColosseumChestBase(6, <ColosseumChestModel>{
            "colosseum": "Dewdrop",
            "chest": "ChestC",
            "order": 1,
            "score": 200000
        }),
        new ColosseumChestBase(7, <ColosseumChestModel>{
            "colosseum": "Dewdrop",
            "chest": "ChestC",
            "order": 2,
            "score": 450000
        }),
        new ColosseumChestBase(8, <ColosseumChestModel>{
            "colosseum": "Sandstone",
            "chest": "ChestA",
            "order": 0,
            "score": 0
        }),
        new ColosseumChestBase(9, <ColosseumChestModel>{
            "colosseum": "Sandstone",
            "chest": "ChestA",
            "order": 1,
            "score": 25000
        }),
        new ColosseumChestBase(10, <ColosseumChestModel>{
            "colosseum": "Sandstone",
            "chest": "ChestA",
            "order": 2,
            "score": 800000
        }),
        new ColosseumChestBase(11, <ColosseumChestModel>{
            "colosseum": "Sandstone",
            "chest": "ChestB",
            "order": 0,
            "score": 60000
        }),
        new ColosseumChestBase(12, <ColosseumChestModel>{
            "colosseum": "Sandstone",
            "chest": "ChestB",
            "order": 1,
            "score": 960000
        }),
        new ColosseumChestBase(13, <ColosseumChestModel>{
            "colosseum": "Sandstone",
            "chest": "ChestC",
            "order": 0,
            "score": 125000
        }),
        new ColosseumChestBase(14, <ColosseumChestModel>{
            "colosseum": "Sandstone",
            "chest": "ChestC",
            "order": 1,
            "score": 500000
        }),
        new ColosseumChestBase(15, <ColosseumChestModel>{
            "colosseum": "Sandstone",
            "chest": "ChestC",
            "order": 2,
            "score": 1125000
        }),
        new ColosseumChestBase(16, <ColosseumChestModel>{
            "colosseum": "Chillsnap",
            "chest": "ChestA",
            "order": 0,
            "score": 0
        }),
        new ColosseumChestBase(17, <ColosseumChestModel>{
            "colosseum": "Chillsnap",
            "chest": "ChestA",
            "order": 1,
            "score": 50000
        }),
        new ColosseumChestBase(18, <ColosseumChestModel>{
            "colosseum": "Chillsnap",
            "chest": "ChestA",
            "order": 2,
            "score": 1600000
        }),
        new ColosseumChestBase(19, <ColosseumChestModel>{
            "colosseum": "Chillsnap",
            "chest": "ChestB",
            "order": 0,
            "score": 125000
        }),
        new ColosseumChestBase(20, <ColosseumChestModel>{
            "colosseum": "Chillsnap",
            "chest": "ChestB",
            "order": 1,
            "score": 2000000
        }),
        new ColosseumChestBase(21, <ColosseumChestModel>{
            "colosseum": "Chillsnap",
            "chest": "ChestC",
            "order": 0,
            "score": 300000
        }),
        new ColosseumChestBase(22, <ColosseumChestModel>{
            "colosseum": "Chillsnap",
            "chest": "ChestC",
            "order": 1,
            "score": 1200000
        }),
        new ColosseumChestBase(23, <ColosseumChestModel>{
            "colosseum": "Chillsnap",
            "chest": "ChestC",
            "order": 2,
            "score": 2700000
        }),
        new ColosseumChestBase(24, <ColosseumChestModel>{
            "colosseum": "Astro",
            "chest": "ChestA",
            "order": 0,
            "score": 0
        }),
        new ColosseumChestBase(25, <ColosseumChestModel>{
            "colosseum": "Astro",
            "chest": "ChestA",
            "order": 1,
            "score": 125000
        }),
        new ColosseumChestBase(26, <ColosseumChestModel>{
            "colosseum": "Astro",
            "chest": "ChestA",
            "order": 2,
            "score": 4000000
        }),
        new ColosseumChestBase(27, <ColosseumChestModel>{
            "colosseum": "Astro",
            "chest": "ChestB",
            "order": 0,
            "score": 325000
        }),
        new ColosseumChestBase(28, <ColosseumChestModel>{
            "colosseum": "Astro",
            "chest": "ChestB",
            "order": 1,
            "score": 5200000
        }),
        new ColosseumChestBase(29, <ColosseumChestModel>{
            "colosseum": "Astro",
            "chest": "ChestC",
            "order": 0,
            "score": 650000
        }),
        new ColosseumChestBase(30, <ColosseumChestModel>{
            "colosseum": "Astro",
            "chest": "ChestC",
            "order": 1,
            "score": 2600000
        }),
        new ColosseumChestBase(31, <ColosseumChestModel>{
            "colosseum": "Astro",
            "chest": "ChestC",
            "order": 2,
            "score": 5850000
        }),
        new ColosseumChestBase(32, <ColosseumChestModel>{
            "colosseum": "Molten",
            "chest": "ChestA",
            "order": 0,
            "score": 0
        }),
        new ColosseumChestBase(33, <ColosseumChestModel>{
            "colosseum": "Molten",
            "chest": "ChestA",
            "order": 1,
            "score": 800000
        }),
        new ColosseumChestBase(34, <ColosseumChestModel>{
            "colosseum": "Molten",
            "chest": "ChestA",
            "order": 2,
            "score": 25600000
        }),
        new ColosseumChestBase(35, <ColosseumChestModel>{
            "colosseum": "Molten",
            "chest": "ChestB",
            "order": 0,
            "score": 3000000
        }),
        new ColosseumChestBase(36, <ColosseumChestModel>{
            "colosseum": "Molten",
            "chest": "ChestB",
            "order": 1,
            "score": 48000000
        }),
        new ColosseumChestBase(37, <ColosseumChestModel>{
            "colosseum": "Molten",
            "chest": "ChestC",
            "order": 0,
            "score": 7000000
        }),
        new ColosseumChestBase(38, <ColosseumChestModel>{
            "colosseum": "Molten",
            "chest": "ChestC",
            "order": 1,
            "score": 28000000
        }),
        new ColosseumChestBase(39, <ColosseumChestModel>{
            "colosseum": "Molten",
            "chest": "ChestC",
            "order": 2,
            "score": 63000000
        }),
        new ColosseumChestBase(40, <ColosseumChestModel>{
            "colosseum": "Whimsical",
            "chest": "ChestA",
            "order": 0,
            "score": 0
        }),
        new ColosseumChestBase(41, <ColosseumChestModel>{
            "colosseum": "Whimsical",
            "chest": "ChestA",
            "order": 1,
            "score": 5000000
        }),
        new ColosseumChestBase(42, <ColosseumChestModel>{
            "colosseum": "Whimsical",
            "chest": "ChestA",
            "order": 2,
            "score": 160000000
        }),
        new ColosseumChestBase(43, <ColosseumChestModel>{
            "colosseum": "Whimsical",
            "chest": "ChestB",
            "order": 0,
            "score": 20000000
        }),
        new ColosseumChestBase(44, <ColosseumChestModel>{
            "colosseum": "Whimsical",
            "chest": "ChestB",
            "order": 1,
            "score": 320000000
        }),
        new ColosseumChestBase(45, <ColosseumChestModel>{
            "colosseum": "Whimsical",
            "chest": "ChestC",
            "order": 0,
            "score": 40000000
        }),
        new ColosseumChestBase(46, <ColosseumChestModel>{
            "colosseum": "Whimsical",
            "chest": "ChestC",
            "order": 1,
            "score": 160000000
        }),
        new ColosseumChestBase(47, <ColosseumChestModel>{
            "colosseum": "Whimsical",
            "chest": "ChestC",
            "order": 2,
            "score": 360000000
        })    
]
}
