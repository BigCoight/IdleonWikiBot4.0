import { ArcadeBucketDrawModel } from '../model/arcadeBucketDrawModel';

export class ArcadeBucketDrawBase { constructor(public index: number, public data: ArcadeBucketDrawModel) { } }



export const initArcadeBucketDrawRepo = () => {
    return [    
        new ArcadeBucketDrawBase(0, <ArcadeBucketDrawModel>{
            "tier": 0,
            "bucket": "White",
            "reward": "a0",
            "chance": 0.25,
            "listed": 0.25,
            "amount": "1"
        }),
        new ArcadeBucketDrawBase(1, <ArcadeBucketDrawModel>{
            "tier": 0,
            "bucket": "White",
            "reward": "a7",
            "chance": 0.333,
            "listed": 0.33299999999999996,
            "amount": "3"
        }),
        new ArcadeBucketDrawBase(2, <ArcadeBucketDrawModel>{
            "tier": 0,
            "bucket": "White",
            "reward": "a8",
            "chance": 0.417,
            "listed": 0.41700000000000004,
            "amount": "50xLV"
        }),
        new ArcadeBucketDrawBase(3, <ArcadeBucketDrawModel>{
            "tier": 1,
            "bucket": "Copper",
            "reward": "a1",
            "chance": 0.3,
            "listed": 0.3,
            "amount": "1"
        }),
        new ArcadeBucketDrawBase(4, <ArcadeBucketDrawModel>{
            "tier": 1,
            "bucket": "Copper",
            "reward": "a7",
            "chance": 0.4,
            "listed": 0.4,
            "amount": "6"
        }),
        new ArcadeBucketDrawBase(5, <ArcadeBucketDrawModel>{
            "tier": 1,
            "bucket": "Copper",
            "reward": "a9",
            "chance": 0.122,
            "listed": 0.122,
            "amount": "1"
        }),
        new ArcadeBucketDrawBase(6, <ArcadeBucketDrawModel>{
            "tier": 1,
            "bucket": "Copper",
            "reward": "a10",
            "chance": 0.014,
            "listed": 0.013999999999999999,
            "amount": "1"
        }),
        new ArcadeBucketDrawBase(7, <ArcadeBucketDrawModel>{
            "tier": 1,
            "bucket": "Copper",
            "reward": "a15",
            "chance": 0.044,
            "listed": 0.044000000000000004,
            "amount": "1"
        }),
        new ArcadeBucketDrawBase(8, <ArcadeBucketDrawModel>{
            "tier": 1,
            "bucket": "Copper",
            "reward": "a16",
            "chance": 0.12,
            "listed": 0.12,
            "amount": "1"
        }),
        new ArcadeBucketDrawBase(9, <ArcadeBucketDrawModel>{
            "tier": 2,
            "bucket": "Silver",
            "reward": "a2",
            "chance": 0.31,
            "listed": 0.31,
            "amount": "1"
        }),
        new ArcadeBucketDrawBase(10, <ArcadeBucketDrawModel>{
            "tier": 2,
            "bucket": "Silver",
            "reward": "a7",
            "chance": 0.2,
            "listed": 0.2,
            "amount": "12"
        }),
        new ArcadeBucketDrawBase(11, <ArcadeBucketDrawModel>{
            "tier": 2,
            "bucket": "Silver",
            "reward": "a9",
            "chance": 0.04,
            "listed": 0.04,
            "amount": "3"
        }),
        new ArcadeBucketDrawBase(12, <ArcadeBucketDrawModel>{
            "tier": 2,
            "bucket": "Silver",
            "reward": "a11",
            "chance": 0.01,
            "listed": 0.01,
            "amount": "1"
        }),
        new ArcadeBucketDrawBase(13, <ArcadeBucketDrawModel>{
            "tier": 2,
            "bucket": "Silver",
            "reward": "a17",
            "chance": 0.04,
            "listed": 0.04,
            "amount": "1"
        }),
        new ArcadeBucketDrawBase(14, <ArcadeBucketDrawModel>{
            "tier": 2,
            "bucket": "Silver",
            "reward": "a16",
            "chance": 0.165,
            "listed": 0.165,
            "amount": "4"
        }),
        new ArcadeBucketDrawBase(15, <ArcadeBucketDrawModel>{
            "tier": 2,
            "bucket": "Silver",
            "reward": "a4",
            "chance": 0.08,
            "listed": 0.08,
            "amount": "1"
        }),
        new ArcadeBucketDrawBase(16, <ArcadeBucketDrawModel>{
            "tier": 2,
            "bucket": "Silver",
            "reward": "a5",
            "chance": 0.155,
            "listed": 0.155,
            "amount": "8"
        }),
        new ArcadeBucketDrawBase(17, <ArcadeBucketDrawModel>{
            "tier": 3,
            "bucket": "Gold",
            "reward": "a3",
            "chance": 0.33,
            "listed": 0.33,
            "amount": "1"
        }),
        new ArcadeBucketDrawBase(18, <ArcadeBucketDrawModel>{
            "tier": 3,
            "bucket": "Gold",
            "reward": "a7",
            "chance": 0.18,
            "listed": 0.18,
            "amount": "75"
        }),
        new ArcadeBucketDrawBase(19, <ArcadeBucketDrawModel>{
            "tier": 3,
            "bucket": "Gold",
            "reward": "a12",
            "chance": 0.01,
            "listed": 0.01,
            "amount": "1"
        }),
        new ArcadeBucketDrawBase(20, <ArcadeBucketDrawModel>{
            "tier": 3,
            "bucket": "Gold",
            "reward": "a20",
            "chance": 0.033,
            "listed": 0.033,
            "amount": "1"
        }),
        new ArcadeBucketDrawBase(21, <ArcadeBucketDrawModel>{
            "tier": 3,
            "bucket": "Gold",
            "reward": "a19",
            "chance": 0.0009,
            "listed": 0.001,
            "amount": "1"
        }),
        new ArcadeBucketDrawBase(22, <ArcadeBucketDrawModel>{
            "tier": 3,
            "bucket": "Gold",
            "reward": "a16",
            "chance": 0.1661,
            "listed": 0.166,
            "amount": "16"
        }),
        new ArcadeBucketDrawBase(23, <ArcadeBucketDrawModel>{
            "tier": 3,
            "bucket": "Gold",
            "reward": "a4",
            "chance": 0.12,
            "listed": 0.12,
            "amount": "1"
        }),
        new ArcadeBucketDrawBase(24, <ArcadeBucketDrawModel>{
            "tier": 3,
            "bucket": "Gold",
            "reward": "a5",
            "chance": 0.16,
            "listed": 0.16,
            "amount": "20"
        }),
        new ArcadeBucketDrawBase(25, <ArcadeBucketDrawModel>{
            "tier": 4,
            "bucket": "Dementia",
            "reward": "a7",
            "chance": 0.25,
            "listed": 0.25,
            "amount": "200"
        }),
        new ArcadeBucketDrawBase(26, <ArcadeBucketDrawModel>{
            "tier": 4,
            "bucket": "Dementia",
            "reward": "a18",
            "chance": 0.06,
            "listed": 0.06,
            "amount": "1"
        }),
        new ArcadeBucketDrawBase(27, <ArcadeBucketDrawModel>{
            "tier": 4,
            "bucket": "Dementia",
            "reward": "a13",
            "chance": 0.02,
            "listed": 0.02,
            "amount": "1"
        }),
        new ArcadeBucketDrawBase(28, <ArcadeBucketDrawModel>{
            "tier": 4,
            "bucket": "Dementia",
            "reward": "a21",
            "chance": 0.08,
            "listed": 0.08,
            "amount": "1"
        }),
        new ArcadeBucketDrawBase(29, <ArcadeBucketDrawModel>{
            "tier": 4,
            "bucket": "Dementia",
            "reward": "a23",
            "chance": 0.05,
            "listed": 0.05,
            "amount": "1"
        }),
        new ArcadeBucketDrawBase(30, <ArcadeBucketDrawModel>{
            "tier": 4,
            "bucket": "Dementia",
            "reward": "a16",
            "chance": 0.18,
            "listed": 0.18,
            "amount": "50"
        }),
        new ArcadeBucketDrawBase(31, <ArcadeBucketDrawModel>{
            "tier": 4,
            "bucket": "Dementia",
            "reward": "a27",
            "chance": 0.01,
            "listed": undefined,
            "amount": undefined
        }),
        new ArcadeBucketDrawBase(32, <ArcadeBucketDrawModel>{
            "tier": 4,
            "bucket": "Dementia",
            "reward": "a4",
            "chance": 0.17,
            "listed": 0.18,
            "amount": "1"
        }),
        new ArcadeBucketDrawBase(33, <ArcadeBucketDrawModel>{
            "tier": 4,
            "bucket": "Dementia",
            "reward": "a5",
            "chance": 0.18,
            "listed": 0.18,
            "amount": "40"
        }),
        new ArcadeBucketDrawBase(34, <ArcadeBucketDrawModel>{
            "tier": 5,
            "bucket": "Dreadlo",
            "reward": "a7",
            "chance": 0.2,
            "listed": 0.2,
            "amount": "500"
        }),
        new ArcadeBucketDrawBase(35, <ArcadeBucketDrawModel>{
            "tier": 5,
            "bucket": "Dreadlo",
            "reward": "a14",
            "chance": 0.07,
            "listed": 0.07,
            "amount": "1"
        }),
        new ArcadeBucketDrawBase(36, <ArcadeBucketDrawModel>{
            "tier": 5,
            "bucket": "Dreadlo",
            "reward": "a16",
            "chance": 0.17,
            "listed": 0.17,
            "amount": "250"
        }),
        new ArcadeBucketDrawBase(37, <ArcadeBucketDrawModel>{
            "tier": 5,
            "bucket": "Dreadlo",
            "reward": "a5",
            "chance": 0.35,
            "listed": 0.35,
            "amount": "100"
        }),
        new ArcadeBucketDrawBase(38, <ArcadeBucketDrawModel>{
            "tier": 5,
            "bucket": "Dreadlo",
            "reward": "a24",
            "chance": 0.08,
            "listed": 0.08,
            "amount": "1"
        }),
        new ArcadeBucketDrawBase(39, <ArcadeBucketDrawModel>{
            "tier": 5,
            "bucket": "Dreadlo",
            "reward": "a22",
            "chance": 0.02,
            "listed": 0.02,
            "amount": "1"
        }),
        new ArcadeBucketDrawBase(40, <ArcadeBucketDrawModel>{
            "tier": 5,
            "bucket": "Dreadlo",
            "reward": "a25",
            "chance": 0.08,
            "listed": 0.08,
            "amount": "3"
        }),
        new ArcadeBucketDrawBase(41, <ArcadeBucketDrawModel>{
            "tier": 5,
            "bucket": "Dreadlo",
            "reward": "a26",
            "chance": 0.03,
            "listed": 0.03,
            "amount": "1"
        }),
        new ArcadeBucketDrawBase(42, <ArcadeBucketDrawModel>{
            "tier": 6,
            "bucket": "Godshard (Jackpot)",
            "reward": "a16",
            "chance": 1,
            "listed": 1,
            "amount": "2000"
        }),
        new ArcadeBucketDrawBase(43, <ArcadeBucketDrawModel>{
            "tier": 6,
            "bucket": "Godshard (Jackpot)",
            "reward": "a7",
            "chance": 1,
            "listed": 1,
            "amount": "3000"
        }),
        new ArcadeBucketDrawBase(44, <ArcadeBucketDrawModel>{
            "tier": 6,
            "bucket": "Godshard (Jackpot)",
            "reward": "a5",
            "chance": 1,
            "listed": 1,
            "amount": "250"
        })    
]
}
