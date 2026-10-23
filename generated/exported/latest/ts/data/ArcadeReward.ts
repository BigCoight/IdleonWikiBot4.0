import { ArcadeRewardRowModel } from '../model/arcadeRewardRowModel';

export class ArcadeRewardRowBase { constructor(public index: number, public data: ArcadeRewardRowModel) { } }



export const initArcadeReward = () => {
    return [    
        new ArcadeRewardRowBase(0, <ArcadeRewardRowModel>{
            "tier": 0,
            "bucket": "White",
            "reward": "a0",
            "chance": 0.25,
            "listed": 0.25,
            "amount": "1",
            "rewardChance": 25
        }),
        new ArcadeRewardRowBase(1, <ArcadeRewardRowModel>{
            "tier": 0,
            "bucket": "White",
            "reward": "a7",
            "chance": 0.333,
            "listed": 0.33299999999999996,
            "amount": "3",
            "rewardChance": 33.3
        }),
        new ArcadeRewardRowBase(2, <ArcadeRewardRowModel>{
            "tier": 0,
            "bucket": "White",
            "reward": "a8",
            "chance": 0.417,
            "listed": 0.41700000000000004,
            "amount": "50xLV",
            "rewardChance": 41.7
        }),
        new ArcadeRewardRowBase(3, <ArcadeRewardRowModel>{
            "tier": 1,
            "bucket": "Copper",
            "reward": "a1",
            "chance": 0.3,
            "listed": 0.3,
            "amount": "1",
            "rewardChance": 30
        }),
        new ArcadeRewardRowBase(4, <ArcadeRewardRowModel>{
            "tier": 1,
            "bucket": "Copper",
            "reward": "a7",
            "chance": 0.4,
            "listed": 0.4,
            "amount": "6",
            "rewardChance": 40
        }),
        new ArcadeRewardRowBase(5, <ArcadeRewardRowModel>{
            "tier": 1,
            "bucket": "Copper",
            "reward": "a9",
            "chance": 0.122,
            "listed": 0.122,
            "amount": "1",
            "rewardChance": 12.2
        }),
        new ArcadeRewardRowBase(6, <ArcadeRewardRowModel>{
            "tier": 1,
            "bucket": "Copper",
            "reward": "a10",
            "chance": 0.014,
            "listed": 0.013999999999999999,
            "amount": "1",
            "rewardChance": 1.4
        }),
        new ArcadeRewardRowBase(7, <ArcadeRewardRowModel>{
            "tier": 1,
            "bucket": "Copper",
            "reward": "a15",
            "chance": 0.044,
            "listed": 0.044000000000000004,
            "amount": "1",
            "rewardChance": 4.4
        }),
        new ArcadeRewardRowBase(8, <ArcadeRewardRowModel>{
            "tier": 1,
            "bucket": "Copper",
            "reward": "a16",
            "chance": 0.12,
            "listed": 0.12,
            "amount": "1",
            "rewardChance": 12
        }),
        new ArcadeRewardRowBase(9, <ArcadeRewardRowModel>{
            "tier": 2,
            "bucket": "Silver",
            "reward": "a2",
            "chance": 0.31,
            "listed": 0.31,
            "amount": "1",
            "rewardChance": 31
        }),
        new ArcadeRewardRowBase(10, <ArcadeRewardRowModel>{
            "tier": 2,
            "bucket": "Silver",
            "reward": "a7",
            "chance": 0.2,
            "listed": 0.2,
            "amount": "12",
            "rewardChance": 20
        }),
        new ArcadeRewardRowBase(11, <ArcadeRewardRowModel>{
            "tier": 2,
            "bucket": "Silver",
            "reward": "a9",
            "chance": 0.04,
            "listed": 0.04,
            "amount": "3",
            "rewardChance": 4
        }),
        new ArcadeRewardRowBase(12, <ArcadeRewardRowModel>{
            "tier": 2,
            "bucket": "Silver",
            "reward": "a11",
            "chance": 0.01,
            "listed": 0.01,
            "amount": "1",
            "rewardChance": 1
        }),
        new ArcadeRewardRowBase(13, <ArcadeRewardRowModel>{
            "tier": 2,
            "bucket": "Silver",
            "reward": "a17",
            "chance": 0.04,
            "listed": 0.04,
            "amount": "1",
            "rewardChance": 4
        }),
        new ArcadeRewardRowBase(14, <ArcadeRewardRowModel>{
            "tier": 2,
            "bucket": "Silver",
            "reward": "a16",
            "chance": 0.165,
            "listed": 0.165,
            "amount": "4",
            "rewardChance": 16.5
        }),
        new ArcadeRewardRowBase(15, <ArcadeRewardRowModel>{
            "tier": 2,
            "bucket": "Silver",
            "reward": "a4",
            "chance": 0.08,
            "listed": 0.08,
            "amount": "1",
            "rewardChance": 8
        }),
        new ArcadeRewardRowBase(16, <ArcadeRewardRowModel>{
            "tier": 2,
            "bucket": "Silver",
            "reward": "a5",
            "chance": 0.155,
            "listed": 0.155,
            "amount": "8",
            "rewardChance": 15.5
        }),
        new ArcadeRewardRowBase(17, <ArcadeRewardRowModel>{
            "tier": 3,
            "bucket": "Gold",
            "reward": "a3",
            "chance": 0.33,
            "listed": 0.33,
            "amount": "1",
            "rewardChance": 33
        }),
        new ArcadeRewardRowBase(18, <ArcadeRewardRowModel>{
            "tier": 3,
            "bucket": "Gold",
            "reward": "a7",
            "chance": 0.18,
            "listed": 0.18,
            "amount": "75",
            "rewardChance": 18
        }),
        new ArcadeRewardRowBase(19, <ArcadeRewardRowModel>{
            "tier": 3,
            "bucket": "Gold",
            "reward": "a12",
            "chance": 0.01,
            "listed": 0.01,
            "amount": "1",
            "rewardChance": 1
        }),
        new ArcadeRewardRowBase(20, <ArcadeRewardRowModel>{
            "tier": 3,
            "bucket": "Gold",
            "reward": "a20",
            "chance": 0.033,
            "listed": 0.033,
            "amount": "1",
            "rewardChance": 3.3
        }),
        new ArcadeRewardRowBase(21, <ArcadeRewardRowModel>{
            "tier": 3,
            "bucket": "Gold",
            "reward": "a19",
            "chance": 0.0009,
            "listed": 0.001,
            "amount": "1",
            "rewardChance": 0.1
        }),
        new ArcadeRewardRowBase(22, <ArcadeRewardRowModel>{
            "tier": 3,
            "bucket": "Gold",
            "reward": "a16",
            "chance": 0.1661,
            "listed": 0.166,
            "amount": "16",
            "rewardChance": 16.6
        }),
        new ArcadeRewardRowBase(23, <ArcadeRewardRowModel>{
            "tier": 3,
            "bucket": "Gold",
            "reward": "a4",
            "chance": 0.12,
            "listed": 0.12,
            "amount": "1",
            "rewardChance": 12
        }),
        new ArcadeRewardRowBase(24, <ArcadeRewardRowModel>{
            "tier": 3,
            "bucket": "Gold",
            "reward": "a5",
            "chance": 0.16,
            "listed": 0.16,
            "amount": "20",
            "rewardChance": 16
        }),
        new ArcadeRewardRowBase(25, <ArcadeRewardRowModel>{
            "tier": 4,
            "bucket": "Dementia",
            "reward": "a7",
            "chance": 0.25,
            "listed": 0.25,
            "amount": "200",
            "rewardChance": 25
        }),
        new ArcadeRewardRowBase(26, <ArcadeRewardRowModel>{
            "tier": 4,
            "bucket": "Dementia",
            "reward": "a18",
            "chance": 0.06,
            "listed": 0.06,
            "amount": "1",
            "rewardChance": 6
        }),
        new ArcadeRewardRowBase(27, <ArcadeRewardRowModel>{
            "tier": 4,
            "bucket": "Dementia",
            "reward": "a13",
            "chance": 0.02,
            "listed": 0.02,
            "amount": "1",
            "rewardChance": 2
        }),
        new ArcadeRewardRowBase(28, <ArcadeRewardRowModel>{
            "tier": 4,
            "bucket": "Dementia",
            "reward": "a21",
            "chance": 0.08,
            "listed": 0.08,
            "amount": "1",
            "rewardChance": 8
        }),
        new ArcadeRewardRowBase(29, <ArcadeRewardRowModel>{
            "tier": 4,
            "bucket": "Dementia",
            "reward": "a23",
            "chance": 0.05,
            "listed": 0.05,
            "amount": "1",
            "rewardChance": 5
        }),
        new ArcadeRewardRowBase(30, <ArcadeRewardRowModel>{
            "tier": 4,
            "bucket": "Dementia",
            "reward": "a16",
            "chance": 0.18,
            "listed": 0.18,
            "amount": "50",
            "rewardChance": 18
        }),
        new ArcadeRewardRowBase(31, <ArcadeRewardRowModel>{
            "tier": 4,
            "bucket": "Dementia",
            "reward": "a27",
            "chance": 0.01,
            "listed": undefined,
            "amount": undefined,
            "rewardChance": undefined
        }),
        new ArcadeRewardRowBase(32, <ArcadeRewardRowModel>{
            "tier": 4,
            "bucket": "Dementia",
            "reward": "a4",
            "chance": 0.17,
            "listed": 0.18,
            "amount": "1",
            "rewardChance": 18
        }),
        new ArcadeRewardRowBase(33, <ArcadeRewardRowModel>{
            "tier": 4,
            "bucket": "Dementia",
            "reward": "a5",
            "chance": 0.18,
            "listed": 0.18,
            "amount": "40",
            "rewardChance": 18
        }),
        new ArcadeRewardRowBase(34, <ArcadeRewardRowModel>{
            "tier": 5,
            "bucket": "Dreadlo",
            "reward": "a7",
            "chance": 0.2,
            "listed": 0.2,
            "amount": "500",
            "rewardChance": 20
        }),
        new ArcadeRewardRowBase(35, <ArcadeRewardRowModel>{
            "tier": 5,
            "bucket": "Dreadlo",
            "reward": "a14",
            "chance": 0.07,
            "listed": 0.07,
            "amount": "1",
            "rewardChance": 7
        }),
        new ArcadeRewardRowBase(36, <ArcadeRewardRowModel>{
            "tier": 5,
            "bucket": "Dreadlo",
            "reward": "a16",
            "chance": 0.17,
            "listed": 0.17,
            "amount": "250",
            "rewardChance": 17
        }),
        new ArcadeRewardRowBase(37, <ArcadeRewardRowModel>{
            "tier": 5,
            "bucket": "Dreadlo",
            "reward": "a5",
            "chance": 0.35,
            "listed": 0.35,
            "amount": "100",
            "rewardChance": 35
        }),
        new ArcadeRewardRowBase(38, <ArcadeRewardRowModel>{
            "tier": 5,
            "bucket": "Dreadlo",
            "reward": "a24",
            "chance": 0.08,
            "listed": 0.08,
            "amount": "1",
            "rewardChance": 8
        }),
        new ArcadeRewardRowBase(39, <ArcadeRewardRowModel>{
            "tier": 5,
            "bucket": "Dreadlo",
            "reward": "a22",
            "chance": 0.02,
            "listed": 0.02,
            "amount": "1",
            "rewardChance": 2
        }),
        new ArcadeRewardRowBase(40, <ArcadeRewardRowModel>{
            "tier": 5,
            "bucket": "Dreadlo",
            "reward": "a25",
            "chance": 0.08,
            "listed": 0.08,
            "amount": "3",
            "rewardChance": 8
        }),
        new ArcadeRewardRowBase(41, <ArcadeRewardRowModel>{
            "tier": 5,
            "bucket": "Dreadlo",
            "reward": "a26",
            "chance": 0.03,
            "listed": 0.03,
            "amount": "1",
            "rewardChance": 3
        }),
        new ArcadeRewardRowBase(42, <ArcadeRewardRowModel>{
            "tier": 6,
            "bucket": "Godshard (Jackpot)",
            "reward": "a16",
            "chance": 1,
            "listed": 1,
            "amount": "2000",
            "rewardChance": 100
        }),
        new ArcadeRewardRowBase(43, <ArcadeRewardRowModel>{
            "tier": 6,
            "bucket": "Godshard (Jackpot)",
            "reward": "a7",
            "chance": 1,
            "listed": 1,
            "amount": "3000",
            "rewardChance": 100
        }),
        new ArcadeRewardRowBase(44, <ArcadeRewardRowModel>{
            "tier": 6,
            "bucket": "Godshard (Jackpot)",
            "reward": "a5",
            "chance": 1,
            "listed": 1,
            "amount": "250",
            "rewardChance": 100
        })    
]
}
